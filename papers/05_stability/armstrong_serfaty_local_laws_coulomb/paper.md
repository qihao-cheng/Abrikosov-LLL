---
title: "Local laws and rigidity for Coulomb gases at any temperature"
author: ["Scott Armstrong", "Sylvia Serfaty"]
---

Scott Armstrong · Sylvia Serfaty

[原版 PDF](source.pdf) · [全部论文](../../../library.md)

> [!abstract] Abstract
> We study Coulomb gases in any dimension $\mathrm{d} \geq 2$ and in a broad temperature regime. We prove local laws on the energy, separation and number of points down to the microscopic scale. These yield the existence of limiting point processes after extraction generalizing the Ginibre point process for arbitrary temperature and dimension. The local laws come together with a quantitative expansion of the free energy with a new explicit error rate in the case of a uniform background density. These estimates have explicit temperature dependence, allowing to treat regimes of very large or very small temperature, and exhibit a new minimal lengthscale for rigidity and screening depending on the temperature. They apply as well to energy minimizers (formally zero temperature). The method is based on a bootstrap on scales and reveals the additivity of the energy modulo surface terms, via the introduction of subadditive and superadditive approximate energies.

> [!note]- Original contents · PDF page numbers
> - 1. Introduction ..... 1
> - 2. Additional definitions ..... 15
> - 3. Preliminary results ..... 21
> - 4. Comparison of Neumann and Dirichlet problems by screening ..... 29
> - 5. Main bootstrap and first conclusions ..... 40
> - 6. Leveraging on the local laws: free energy estimates ..... 45
> - 7. The Large Deviations Principle: the proof of Theorem 3 ..... 52
> - 8. The case of energy minimizers ..... 56
> - Appendix A. Estimates on Green functions ..... 59
> - Appendix B. Auxiliary results on the energies ..... 62
> - Appendix C. Proof of the screening result ..... 69
> - References ..... 76

## 1. Introduction

### 1.1. Statement of the problems

We are interested in the $N$-point canonical Gibbs measure for a d-dimensional Coulomb gas $(\mathrm{d} \geq 2)$ at inverse temperature $\beta$, in a confining potential $V$, defined by

$$
d \mathbb{P}_{N, \beta}\left(X_{N}\right)=\frac{1}{Z_{N, \beta}} \exp \left(-\beta N^{\frac{2}{\mathrm{~d}}-1} \mathcal{H}_{N}\left(X_{N}\right)\right) d X_{N},
$$

> [!note]- Source note
> Date: November 16, 2021. 2010 Mathematics Subject Classification. 82B05, 60G55, 60F10, 49S05. Key words and phrases. Coulomb gas, local laws, large deviations principle, point process, Gibbs measure, rigidity.

where $X_{N}=\left(x_{1}, \ldots, x_{N}\right) \in\left(\mathbb{R}^{d}\right)^{N}$ and the Hamiltonian $\mathcal{H}_{N}\left(X_{N}\right)$, which represents the energy of the system in state $X_{N}$, is defined by

$$
\mathcal{H}_{N}\left(X_{N}\right):=\frac{1}{2} \sum_{1 \leq i \neq j \leq N} \mathrm{~g}\left(x_{i}-x_{j}\right)+N \sum_{i=1}^{N} V\left(x_{i}\right),
$$

where

$$
\mathrm{g}(x):= \begin{cases}-\log |x| & \text { if } \mathrm{d}=2, \\ |x|^{2-\mathrm{d}} & \text { if } \mathrm{d} \geq 3 .\end{cases}
$$

Thus $\mathcal{H}_{N}\left(X_{N}\right)$ is the sum of the pairwise repulsive Coulomb interaction between the particles and the total potential energy of the particles due to the confining potential $V$, the intensity of which is of order $N$. The normalizing constant $Z_{N, \beta}$ in the definition (1.1), called the partition function, is given by

$$
Z_{N, \beta}:=\int_{\left(\mathbb{R}^{d}\right)^{N}} \exp \left(-\beta N^{\frac{2}{d}-1} \mathcal{H}_{N}\left(X_{N}\right)\right) d X_{N} .
$$

We have chosen particular units of measuring the inverse temperature by writing $\beta N^{\frac{2}{\mathrm{~d}}-1}$ instead of $\beta$. As seen in \[LS1\], this turns out to be a natural choice due to scaling considerations as our $\beta$ corresponds to the effective inverse temperature governing the microscopic scale behavior. This choice does not reduce the generality of our results since, as we will see, our estimates are explicit in their dependence on $\beta$ and $N$, which allows to let $\beta$ depend on $N$.

This Coulomb gas model, also called a "one-component plasma," is a standard ensemble of statistical mechanics which has attracted much attention in the physics literature: see for instance \[Ma, AJ, CDR, SM, Ki, MS\] and references therein. Its study in the two-dimensional case is more developed, thanks in particular to its connection with Random Matrix Theory (see \[Dy, Me, Fo\]): when $\beta=2$ and $V(x)=|x|^{2}$, the $\mathbb{P}_{N, \beta}$ in (1.1) is the law of the (complex) eigenvalues of the Ginibre ensemble of $N \times N$ matrices with normal Gaussian i.i.d. entries \[Gin\]. Several additional motivations come from quantum mechanics, in particular via the plasma analogy for the fractional quantum Hall effect \[Gir, STG, La\]. For all of these aspects one may consult to \[Fo\]. The Coulomb case with $\mathrm{d}=3$, which can be seen as a toy model for matter, has been studied in \[JLM, LiLe, LN\]. The theory of higher-dimensional Coulomb systems is much less well-developed.

In such Coulomb systems, if $\beta$ is not too small and if $V$ grows fast enough at infinity, then the empirical measure

$$
\widehat{\mu}_{N}:=\frac{1}{N} \sum_{i=1}^{N} \delta_{x_{i}}
$$

converges, as $N \rightarrow \infty$, to a deterministic equilibrium measure $\mu_{V}$ with compact support, which can be identified as the unique minimizer among probability measures of the quantity

$$
\mathcal{E}(\mu)=\frac{1}{2} \int_{\mathbb{R}^{d} \times \mathbb{R}^{d}} \mathrm{~g}(x-y) d \mu(x) d \mu(y)+\int_{\mathbb{R}^{d}} V(x) d \mu(x) .
$$

See for instance \[Se1, Chap. 2\] for the statement of such a result. As the length scale of $\operatorname{supp} \mu_{V}$ is of order 1 (it is independent of $N$ ), we will call this the macroscopic scale, while the typical interparticle distance is of order $N^{-\frac{1}{\mathrm{~d}}}$, we will call this the microscopic scale, or microscale. Intermediate length scales will be called mesoscales.

In this paper, we work with a deterministic correction to the equilibrium measure which we call the thermal equilibrium measure, which is appropriate for all temperatures and defined as the probability density $\mu_{\theta}$ minimizing

$$
\mathcal{E}_{\theta}(\mu):=\mathcal{E}(\mu)+\frac{1}{\theta} \int_{\mathbb{R}^{d}} \mu \log \mu
$$

where we set

$$
\theta:=\beta N^{\frac{2}{d}} .
$$

Let us point out that here and in all the paper we use alternatively the notation $\mu$ both for the measure and for its density. By contrast with $\mu_{V}, \mu_{\theta}$ is positive and regular in the whole of $\mathbb{R}^{\mathrm{d}}$ with exponentially decaying tails. In fact the quantity $\theta=\beta N^{\frac{2}{\mathrm{~d}}}$ corresponds to the inverse temperature that governs the macroscopic distribution of the particles. The precise dependence of $\mu_{\theta}$ on $\theta$ is studied in \[ASe\] where it is shown that when $\theta \rightarrow \infty$, then $\mu_{\theta}$ converges to $\mu_{V}$, with quantitative estimates (see below).

The measure $\mu_{\theta}$ is well-known to be the limiting density of the point distribution in the regime in which $\theta$ is fixed independently of $N$ and we send $N \rightarrow \infty$, that is, for $\beta \simeq N^{-\frac{2}{d}}$; see for instance \[Ki, MS, CLMP, BodG\]. In this paper we show that $\mu_{\theta}$ is also a more precise description of the distribution of points, compared to the standard equilibrium measure, even in the case $\theta \gg 1$. This allows us to obtain more precise quantitative results valid for the full range of $\beta$ and $N$ and, in particular, in the regime of very small $\beta$.

One of the important goals in the study of Coulomb systems is to show concentration around the (thermal) equilibrium measure and estimates on the so-called linear statistics

$$
\int_{\mathbb{R}^{d}} \varphi\left(\sum_{i=1}^{N} \delta_{x_{i}}-N \mu_{\theta}\right)
$$

for (not necessarily smooth) test functions $\varphi$ which may be supported in microscopic sized balls. The study of random variables such as (1.8) allows us to quantify the weak convergence of the empirical measure $\widehat{\mu}_{N}$ to the deterministic thermal equilibrium measure $\mu_{\theta}$. In particular, we can obtain estimates on the number of points in microscopic balls (local laws). If the fluctuations of (1.8) are much smaller than for a Poisson point cloud, one speaks of rigidity or hyperuniformity (see \[To\]).

In this paper, we prove explicit controls on these quantities, which then yield the existence of limiting point processes along subsequences of properly rescaled configurations. While we cannot rule out the possibility of several point processes arising as limits of different subsequences, we are able for the first time to show their existence by controlling the number of points in microscopic boxes. This also provides solutions to a number of widely used hierarchies and sum rules on correlation functions, in this important case of Coulomb interactions (see discussion below the statement of Corollary 1.1).

A second goal of this paper is to give an expansion in $N$ for $N \gg 1$ of the free energy $-\frac{1}{\beta} \log Z_{N, \beta}$, which we will complete in the Neumann jellium case here (note that the mere existence of an order $N$ term, in other words, a thermodynamic limit, has been known since \[LN\]). This opens the way to obtaining in the companion paper \[Se3\] an explicit error rate for the free energy expansion in the general case (in which $\mu_{V}$ or $\mu_{\theta}$ are not necessarily constant). This result is crucial to obtain, for the first time in \[Se3\], a Central Limit Theorem for the fluctuations of the type (1.8) in dimensions $\mathrm{d} \geq 3$ (such a result was obtained in dimension 2 in \[LS2, BBNY2\], but the method requires a more precise rate to be applicable in higher dimension). The third motivation is to formulate a local Large Deviations Principle (LDP) with microscopic averages for the limiting point processes, analogous to results of \[LS1, Le2\].

Such questions have recently attracted attention in two dimensions \[BBNY1, BBNY2, Le2, RV, AHM, LS2, CHM\], and to a much lesser extent in higher dimension: concentration bounds were given in \[RS, CHM, GaZ1\], free energy expansions in \[LS1\], and rigidity was described in \[Ch\] (in dimension 2) and \[GS\] (in general dimension) for a "hierarchical" Coulomb gas model (that is, a version of the model with a simplified interaction which essentially makes renormalization arguments easier), with estimates for the number variance in a set and for smooth linear statistics. Of course, much more is known in the well studied related problem of the one-dimensional log gas or $\beta$-ensemble, see \[Jo, BEY1, BEY2, Shch, BorG1, BorG2, SS3, BLS, BL, LLW\]. However, as far as we know none of these works consider the regime of large temperature.

The program we carry out in this paper was already partly accomplished in dimension 2 in \[Le2, BBNY1\], with local free energy expansions and local laws valid down to mesoscales $\ell \geq N^{-\alpha}$ with $\alpha<\frac{1}{2}$, via a bootsrap on the scales. The high-level approach of the proof is the same in particular as the one of \[Le2\], however by revisiting it thoroughly we bring in the following novelties:

- -  We treat arbitrary dimension $\mathrm{d} \geq 2$.

- -  We unveil the importance of the thermal equilibrium measure, even for large $\theta$ and notice the existence of two effective temperatures, one that governs the macroscopic distribution of the points $(\theta)$ and one that governs their microscopic behavior $(\beta)$.

- -  The local laws are for the first time valid down to the microscale, giving for the first time access to the proof of existence of limiting point processes.

- -  The local laws are obtained with quantitative bounds in probability (exponential moments), and not just with high probability as in previous works.

- -  We obtain estimates with an explicit dependence in $\beta$, as well as $N$, allowing to consider very small or very large temperature regimes. These estimates reveal a new $\beta$-dependent minimal length scale $\rho_{\beta}$ down to which the local laws hold. We prove that for $\mathrm{d}=2,3,4$ this lengthscale is $\sim N^{-\frac{1}{\mathrm{~d}}} \max \left(1, \beta^{-\frac{1}{2}}\right)$ which we believe to be optimal.

- -  We give an explicit rate of convergence for the free energy expansion in the constant background case.

- -  We introduce new sub- and superadditive energy quantities. It is by using estimates on their additivity defect, which are obtained by a bootstrap or renormalization-type argument, that we are able to quantify the convergence rate of the free energy and prove our main results.

- -  We revisit the "screening procedure" used in previous papers, turning it into a truly probabilistic procedure and tuning it in order to get explicit and optimal quantitative estimates. We optimize the screening lengthscale during the bootstrap procedure, showing it can be made as small as the minimal lengthscale $\rho_{\beta}$.

### 1.2. Statement of main results

In all the paper we assume that

$$
\int_{\mathbb{R}^{d}} \exp (-\min (1, \theta) V)<\infty,
$$

and that

$$
V+\mathrm{g} \rightarrow+\infty \quad \text { as }|x| \rightarrow \infty,
$$

which ensures the existence of $\mu_{V}$ and $\mu_{\theta}$ (see \[ASe\]). The local laws are more easily stated at the level of the "blown-up configurations": for any $\left(x_{1}, \ldots, x_{N}\right)$ we let $x_{i}^{\prime}=N^{\frac{1}{\mathrm{~d}}} x_{i}$ and we also let $\mu=\mu_{\theta}^{\prime}$ be the push-forward of $\mu_{\theta}$ under this rescaling, i.e. the measure with density $\mu_{\theta}^{\prime}(x)=\mu_{\theta}\left(N^{-\frac{1}{\mathrm{~d}}} x\right)$. The local laws are proven in the "bulk" of $\mu_{\theta}$. After a suitable "splitting" that removes the constant leading order term (see Section 2.1) we are led to computing local laws with respect to a generic background $\mu$, hence our choice of notation here.

In dimension $\mathrm{d} \geq 3$, we will not use any property of $\mu$ besides the fact that it is bounded above and below in a set $\Sigma$. In dimension $\mathrm{d}=2$, we will use the same fact and only three additional ones:

- -  $\mu$ has sufficiently small tails, in the form of the assumption

  

$$
\mu\left(\Sigma^{c}\right) \leq \frac{C N}{\log N} \text { for some constant } C>0 .
$$

  We comment after Theorem 2 on what is known in that respect, in particular the assumption is true if $\beta$ is not too small;

- -  $\mu$ satisfies

  

$$
\iint_{\mathbb{R}^{2} \times \mathbb{R}^{2}} \mathrm{~g}(x-y) d \mu(x) d \mu(y) \geq-C N^{2} \log N,
$$

  which holds with $C=\frac{1}{2}$ as an immediate consequence of the fact that $\mathcal{E}\left(\mu_{\theta}\right)$ is finite and the rescaling;

- -  $\mu$ satisfies

  

$$
\int_{U} \log z d \mu(z)<\infty,
$$

  which is also true here since since $\mathcal{E}\left(\mu_{\theta}\right)<\infty$ implies $\int_{\mathbb{R}^{d}} V d \mu_{\theta}<\infty$ which in view of (1.10) implies it.

Throughout the paper, $C$ denote a constant which only depend on d, upper and lower bounds on $\mu$ and the constants in (1.11)-(1.12) and may vary in each occurrence.

As we will see, the dependence of our estimates in $\beta$ for $\beta$ small is a bit different in dimension 2 than in higher dimensions. This is a manifestation of the fact that the Poisson point process has (or at least is expected to have) infinite Coulomb energy in dimension 2 (see \[Le1\] for a discussion). Reflecting this, throughout the paper, we will use the notation

$$
\chi(\beta)= \begin{cases}1 & \text { if } d \geq 3 \\ 1+\max (-\log \beta, 0) & \text { if } d=2,\end{cases}
$$

and emphasize that $\chi(\beta)=1$ unless $\mathrm{d}=2$ and $\beta$ is small. In all our formulas, we will have terms which appear only in dimension d , we denote them with a $\mathbf{1}_{\mathrm{d}}$. The precise meaning of the next-order energy $\mathrm{F}^{\square}(x)$ localized in a cube $\square_{R}(x)$ of center $x$ and radius $R$ is alluded to below and defined precisely in Section 2.

Theorem 1 (Local laws). Assume $\mu$ defined above satisfies $0<m \leq \mu \leq \Lambda$ in a set $\Sigma$, and in dimension $\mathrm{d}=2$ assume also (1.11), (1.12), and (1.13). There exists a constant $C>0$ depending only on $\mathrm{d}, m, \Lambda$ and in dimension 2 the constants of (1.11) and (1.12), such that the following holds. There exists $\rho_{\beta}$ of the form

$$
\rho_{\beta}=C \max \left(1, \beta^{-\frac{1}{2}} \chi(\beta)^{\frac{1}{2}}, \beta^{\frac{1}{d-2}-1} \mathbf{1}_{d \geq 5}\right)
$$

such that if $\square_{R}(x)$ is a cube of size $R \geq \rho_{\beta}$ centered at $x$, with

$$
\operatorname{dist}\left(\square_{R}(x), \partial \Sigma\right) \geq C \max \left(\left(\frac{N^{\frac{1}{\mathrm{~d}}}}{\max \left(1, \beta^{-\frac{1}{2}} \chi(\beta)^{\frac{1}{2}}\right)}\right)^{-\frac{2}{3}} N^{\frac{1}{\mathrm{~d}}}, N^{\frac{1}{\mathrm{~d}+2}}\right),
$$

we have

- (1)  (Control of energy)

  

$$
\left|\log \mathbb{E}_{\mathbb{P}_{N, \beta}}\left(\exp \left(\frac{1}{2} \beta \mathrm{~F}^{\square_{R}(x)}\right)\right)\right| \leq C \beta \chi(\beta) R^{\mathrm{d}}
$$

- (2)  (Control of fluctuations) Letting $D$ denote $\int_{\square_{R}(x)}\left(\sum_{i=1}^{N} \delta_{x_{i}^{\prime}}-d \mu\right)$ we have

  

$$
\left|\log \mathbb{E}_{\mathbb{P}_{N, \beta}}\left(\exp \left(\frac{\beta}{C} R^{2(1-\mathrm{d})} \rho_{\beta}^{\mathrm{d}-1} D^{2}\right)\right)\right| \leq C \beta \chi(\beta) \rho_{\beta}^{\mathrm{d}}
$$

  and

  

$$
\left|\log \mathbb{E}_{\mathbb{P}_{N, \beta}}\left(\exp \left(\frac{\beta}{C} \frac{D^{2}}{R^{\mathrm{d}-2}} \min \left(1, \frac{|D|}{R^{\mathrm{d}}}\right)\right)\right)\right| \leq C \beta \chi(\beta) R^{\mathrm{d}} .
$$

- (3)  (Control of linear statistics) If $\varphi$ is a 1-Lipschitz function supported in $\square_{R}(x)$, then

  

$$
\left|\log \mathbb{E}_{\mathbb{P}_{N, \beta}}\left(\exp \frac{\beta}{C R^{\mathrm{d}}}\left(\int_{\mathbb{R}^{\mathrm{d}}} \varphi\left(\sum_{i=1}^{N} \delta_{x_{i}^{\prime}}-\mu\right)\right)^{2}\right)\right| \leq C \beta \chi(\beta) R^{\mathrm{d}}\|\nabla \varphi\|_{L^{\infty}}^{2} .
$$

- (4)  (Minimal distance control) For any point $x_{i}^{\prime}$ of the blown-up configuration satisfying the relation (1.16), denoting

  

$$
\mathrm{r}_{i}=\min \left(\min _{j \neq i}\left|x_{i}^{\prime}-x_{j}^{\prime}\right|, \frac{1}{4}\right)
$$

  we have

  

$$
\left|\log \mathbb{E}_{\mathbb{P}_{N, \beta}}\left(\exp \left(\frac{\beta}{2} \mathrm{~g}\left(\mathrm{r}_{i}\right)\right)\right)\right| \leq C \beta \chi(\beta) \rho_{\beta}^{\mathrm{d}} .
$$

Comments on the assumptions. The equilibrium measure $\mu_{V}$ is caracterized by the fact that there exists a constant $c$ such that $\mathrm{g} * \mu_{V}+V-c$ is zero in the support of $\mu_{V}$ and nonnegative outside. In \[ASe\] it is proven that if (1.9) and (1.10) hold, and if in addition

$$
\Delta V \geq \alpha>0 \text { in a neighborhood of } \operatorname{supp} \mu_{V}
$$

and the potential $\mathrm{g} * \mu_{V}+V-c$ is bounded below by a positive constant uniformly away from the support of $\mu_{V}$, then for $x \in \operatorname{supp} \mu_{V}$ we have $\mu_{V}(x) \geq m>0$. In particular, we can take $\Sigma$ to be the blown-up of $\operatorname{supp} \mu_{V}$ and the assumption $\mu_{\theta}^{\prime} \geq m>0$ holds in $\Sigma$. We note that if $V$ is more regular \[ASe\] also provides an explicit expansion of $\mu_{\theta}-\mu_{V}$ of the form

$$
\mu_{\theta} \simeq \mu_{V}+\frac{1}{\mathrm{c}_{\mathrm{d}} \theta} \Delta \log \Delta V+\frac{1}{\mathrm{c}_{\mathrm{d}} \theta^{2}} \Delta\left(\frac{\Delta \log \Delta V}{\Delta V}\right)+\ldots \quad \text { in } \quad \operatorname{supp} \mu_{V},
$$

see \[ASe\] for precise results. It is also proven in \[ASe\] that under the previous stated assumptions, we will have

$$
\mu_{\theta}^{\prime}\left(\Sigma^{c}\right) \leq \frac{C N}{\sqrt{\theta}}
$$

hence in dimension 2 the extra assumption (1.11) is verified as soon as

$$
\beta \geq \frac{\log ^{2} N}{N} .
$$

In view of (1.23) one may also substitute $\mu$ by $\mu_{V}^{\prime}=\mu_{V}\left(N^{-\frac{1}{\mathrm{~d}}} x\right)$ in the local laws above while making only a small error.

If $\theta$ is fixed then the lower bound $\mu_{\theta}^{\prime} \geq m>0$ is true on any compact subset of $\mathbb{R}^{d}$. If $\theta \ll 1$ then $\mu_{\theta} \rightarrow 0$ pointwise as the measure $\mu_{\theta}$ spreads to infinity, and one needs to give a stronger weight to the confining potential to confine the system, effectively making the interaction weaker and the points more independent, thus this is a situation that needs to be studied separately (see for instance \[RSY\] for a discussion of such a "thermal regime" in a radial situation).

Comments on the results. We note that we can always reduce to $m=1$ by scaling in space and then obtain the explicit dependence on $m$ of all the constants by a rescaling of the quantities.

An application of Markov’s inequality easily allows to estimate the probability of deviations from these laws. For instance, the probability that the number of points in a cube deviates by more than $o\left(R^{\mathrm{d}}\right)$ from $N \int_{\square_{R}} \mu_{\theta}$ is very small, and (1.18) provides a bound on the variance of the number of points in $\square_{R}$ by $C \rho_{\beta} R^{2(\mathrm{~d}-1)}$. We note that (1.18) is stronger than even the results of \[BBNY1, Le2\] in dimension 2. The relation (1.20) can be improved using more involved techniques if $\varphi$ is assumed to be more regular, this was shown in dimension 2 in \[BBNY1, LS2, BBNY2\] and this is the object of \[Se3\] in higher dimension.

A closely related setup to our Coulomb gas is that of the jellium model (see for instance \[LLS, LewLi\] and references therein) which is defined as follows. We are given $N=R^{\mathrm{d}}$ points constrained to be in a cube of size $R$ denoted by $\square_{R}:=\left(-\frac{1}{2} R, \frac{1}{2} R\right)^{\mathrm{d}}$, neutralized by a uniform background of unit density, which has a law given by the Gibbs measure

$$
d \mathbb{Q}_{N, \beta}\left(X_{N}\right)=\frac{1}{Z_{R, \beta}^{\mathrm{jel}}} \exp \left(-\beta H_{N}^{\mathrm{jel}}\left(X_{N}\right)\right) d X_{N}
$$

where

$$
H^{\mathrm{jel}}\left(X_{N}\right)=\iint_{\mathbb{R}^{\mathrm{d}} \times \mathbb{R}^{d} \backslash \triangle} \mathrm{~g}(x-y) d\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mathbf{1}_{\square_{R}}\right)(x) d\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mathbf{1}_{\square_{R}}\right)(y),
$$

the set $\triangle:=\left\{(x, x): x \in \mathbb{R}^{\mathrm{d}}\right\}$ denotes the diagonal in $\mathbb{R}^{\mathrm{d}} \times \mathbb{R}^{\mathrm{d}}$ and $\mathbf{1}_{S}$ the indicator of a set $S$. This perspective is related to the analysis in the present paper: we consider a variant of (1.25) with g replaced by the Neumann Green function of the cube $\square_{R}$, the partition function of which we denote by $\mathrm{K}\left(\square_{R}\right)$ (see Theorem 2, below). As a byproduct of our analysis (we just apply the arguments verbatim with $\mu=\mathbf{1}_{\square_{R}}$ and replacing $\mathbb{P}_{N, \beta}$ by $\mathbb{Q}_{N, \beta}$ ), we thereby obtain analogous quantitative local laws and free energy expansions for $\mathbb{Q}_{N, \beta}$ as we do for $\mathbb{P}_{N, \beta}$.

The minimal lengthscale and the temperature dependence. One of the main difficulties in handling the possibly large temperature regime is to obtain the factor $\beta \chi(\beta)$ instead of 1 in the right-hand side of these estimates when $\beta$ is small. This is made possible by the use of the thermal equilibrium measure instead of the usual equilibrium measure.

The other main difficulty is to get the local laws down to the minimal scale $\rho_{\beta}$ of (1.15). We believe that the lengthscale $\max \left(1, \beta^{-\frac{1}{2}} \chi(\beta)^{\frac{1}{2}}\right)$ is optimal in all dimension (or optimal up to the logarithmic correction in dimension $\mathrm{d}=2$ ). The conjectured scenario is that the Coulomb gas ressembles a Poisson process for lengthscales smaller than $\beta^{-\frac{1}{2}} N^{-\frac{1}{d}}$ and becomes rigid (in the sense that the number of points in cubes become constrained by the size of the cube) only at lengthscales larger than $\beta^{-\frac{1}{2}} N^{-\frac{1}{\mathrm{~d}}}$ as evidenced by Theorem 1. If $\mathrm{d} \geq 5$ the additional condition in (1.15) makes the result most likely suboptimal, and is a limitation of the method due to boundary effects.

We are able to see the minimal lengthscale $\beta^{-\frac{1}{2}}$ (viewed at the blown-up level) arise in our proof because when implementing the bootstrap procedure, we control the (free) energy errors by $\beta \widetilde{\ell} R^{\mathrm{d}-1}$ while controlling at the same time the volume errors by $R^{\mathrm{d}-1} / \widetilde{\ell}$ (we believe these errors to be optimal), where $\widetilde{\ell}$ is the lengthscale that we need to screen the configurations. Optimizing the total error

$$
\beta \widetilde{\ell} R^{\mathrm{d}-1}+\frac{R^{\mathrm{d}-1}}{\widetilde{\ell}}
$$

leads to $\widetilde{\ell}=\beta^{-\frac{1}{2}}$, and since we always need to keep $\widetilde{\ell}<R$, the bootstrap terminates exactly for $R$ and $\widetilde{\ell}$ of order $\beta^{-\frac{1}{2}}$. This way we can say that the configurations can effectively be screened with screening lengthscale $\beta^{-\frac{1}{2}}$ and down to that scale.

Note that the maximal size of a set $\Sigma$ in which $\mu=\mu_{\theta}^{\prime}$ is bounded below by a positive constant independent of $N$ is (of order) $N^{\frac{1}{\mathrm{~d}}}$, hence the results of the theorem are nonempty if and only if $\rho_{\beta} \ll N^{\frac{1}{\mathrm{~d}}}$ which is equivalent in dimension $3 \leq \mathrm{d} \leq 5$ to $\theta \gg 1$ (we expect the same to be true if $\mathrm{d} \geq 5$ ). In the case $\mathrm{d}=2$ the results are nonempty if and only if $\beta \gg \frac{\log N}{N}$. Note that as soon as $\theta \geq \theta_{0}>0$, the third item in (1.16) can be absorbed into the first one, up to a constant depending on $\theta_{0}$.

As mentioned above, the effective temperature at the macroscale is $\theta$ which gives rise to a natural lengthscale for variations of the macroscopic density $\mu_{\theta}$ of $\theta^{-\frac{1}{2}}=\beta^{-\frac{1}{2}} N^{-\frac{1}{\mathrm{~d}}}$. This strikingly coincides with the minimal lengthscale for microscopic ridigity $\rho_{\beta}$.

It remains to understand more precisely what happens when $\theta$ is fixed or $\theta \rightarrow 0$. In the latter regime it would be more appropriate to strengthen the confinement, thus weakening the interaction.

The fact that (1.18) gives a bound on all the moments of the number of points in a compact set centered at $x$ satisfying (1.16) immediately yields the following statement.

**Corollary 1.1** (Limiting point processes). Under the same assumptions as in Theorem 1, for every $\beta>0$ fixed independently of $N$ and every point $x \in \Sigma$ with

$$
\operatorname{dist}(x, \partial \Sigma) \geq C N^{\frac{1}{\mathrm{~d}+2}},
$$

the law of the point configuration $\left\{x_{1}^{\prime}-x, \ldots, x_{N}^{\prime}-x\right\}$ converges as $N \rightarrow \infty$, up to extraction of a subsequence, to a limiting point process with simple points and finite correlation functions of all order.

This is the first time that the existence of a limit point process is shown besides the particular determinantal case of $\beta=2$ in $\mathrm{d}=2$, for which the limit process is known to be the Ginibre point process, with an explicit correlation kernel. These processes can thus be thought of as $\beta$-Ginibre processes, at least in dimension $\mathrm{d}=2$. We expect that they should satisfy a variational characterization as in Corollary 1.2.

In the 70’s there was a large statistical mechanics literature (see \[GLM1, GLM2, Ma\] and references therein) on sum rules and various relations for correlation functions of interacting particle systems, in particular Kirkwood-Salzbourg, BBGKY, KMS, DLR equations. These can be shown to be equivalent relations in the case of regular interaction kernels but in the case of singular interactions like the Coulomb one, the existence of solutions to these hierarchies was not known. Corollary 1.1 takes a small step toward putting these ideas on firmer ground by showing, up to a subsequence, the existence of limiting point processes.

Our next main result gives a quantitative estimate of $\log \mathrm{K}\left(\square_{R}\right)$ in the particular variant of the Neumann jellium mentioned after (1.25). Observe that the error term in (1.29), below, is negligible as soon as $R \gg \rho_{\beta}$. Extending this to varying background measures is one of the main objects of \[Se3\].

Theorem 2 (Free energy expansion, Neumann jellium case). There exists a function $f_{\mathrm{d}}$ : $(0, \infty) \rightarrow \mathbb{R}$ and a constant $C>0$ depending only on d such that

$$
\begin{gathered}
-C \leq f_{\mathrm{d}}(\beta) \leq C \chi(\beta) \\
f_{\mathrm{d}} \text { is locally Lipschitz in }(0, \infty) \text { with }\left|f_{\mathrm{d}}^{\prime}(\beta)\right| \leq \frac{C \chi(\beta)}{\beta},
\end{gathered}
$$

and such that if $R^{\mathrm{d}}$ is an integer we have

$$
\frac{\log \mathrm{K}\left(\square_{R}\right)}{\beta R^{\mathrm{d}}}=-f_{\mathrm{d}}(\beta)+O\left(\chi(\beta) \frac{\rho_{\beta}}{R}+\frac{\beta^{-\frac{1}{\mathrm{~d}}} \chi(\beta)^{1-\frac{1}{\mathrm{~d}}}}{R} \log ^{\frac{1}{\mathrm{~d}}} \frac{R}{\rho_{\beta}}\right)
$$

where $\rho_{\beta}$ is as in Theorem 1 and the $O$ depends only on d . The function $f_{\mathrm{d}}$ which depends only on $\beta$ (and d ) already implicitly appears in \[LS1\] (combine relations (1.16) and (1.18) in \[LS1\]) where it is given a variational interpretation :

$$
f_{\mathrm{d}}(\beta)=\min _{P}\left(\frac{1}{2} \widetilde{\mathbb{W}}(P)+\frac{1}{\beta} \operatorname{ent}\left[P \mid \boldsymbol{\Pi}^{1}\right]\right)
$$

where the minimum is taken over stationary point processes $P$ of intensity 1, $\widetilde{\mathbb{W}}(P)$ is the average with respect to $P$ of the "Coulomb renormalized energy" (per unit volume) for an infinite point configuration with uniform background 1 (see for instance \[RS, Se1\], it is the $\widetilde{\mathbb{W}}(\cdot, 1)$ of \[LS1\]), and ent $\left[P \mid \boldsymbol{\Pi}^{1}\right]$ is the specific relative entropy (see \[FV\]) of the point process $P$ with respect to the Poisson point process of intensity 1. Dimension $\mathrm{d}=2$ is particular since it is the only one where $f_{\mathrm{d}}$ is not expected to be bounded as $\beta \rightarrow 0$, in fact we expect the bound we have in $|\log \beta|$ to be optimal and to reflect the fact that the Poisson point process should have infinite Coulomb energy $\widetilde{\mathbb{W}}$ in dimension 2, in contrast with dimension $\mathrm{d} \geq 3$ where its energy is always finite as shown in \[Le1\]. Note that the formula (1.30) implies that $f_{\mathrm{d}}$ is a convex function of $\frac{1}{\beta}$.

The error term in $1 / R$ in (1.29) corresponds exactly to a surface term. Such an error agrees with the predictions on the next order term that are found in the physics literature in dimension $\mathrm{d}=2$ \[Sha, CFRW\], which are made for a gas with quadratic confinement hence constant equilibrium measure, and which find a next order term in $\sqrt{N}$ for $N$ points ( $\sqrt{N}$ corresponds to $R$ in dimension 2).

Once these results are proven, we briefly explain how one can deduce a "local" large deviations principle, generalizing the macroscopic scale LDP of \[LS1\] and the two-dimension mesoscale LDP of \[Le2\] to arbitrary dimension and down to the smallest (microscopic) scale. More precisely, given $x_{0}$ in $\operatorname{supp} \mu_{V}$, for a configuration $X_{N}$, defining its blown up version to be $X_{N}^{\prime}=N^{\frac{1}{\mathrm{~d}}} X_{N}$ we define the "local empirical field" averaged in a cube of microscopic scale size $R$ around $x_{0} \in \operatorname{supp} \mu_{V}$ by

$$
i_{N}^{x_{0}, R}\left(X_{N}\right):=\int_{\square_{R}\left(N^{1 / \mathrm{d}} x_{0}\right)} \delta_{\left.T_{x} X_{N}^{\prime}\right|_{\square_{R}\left(N^{1 / \mathrm{d}} x_{0}\right)}} d x
$$

where $T_{x}$ is the translation by $x$ and $\left.\right|_{\square_{R}\left(N^{1 / \mathrm{d}} x_{0}\right)}$ denotes the restriction of the configuration to $\square_{R}\left(N^{1 / \mathrm{d}} x_{0}\right)$. In other words we look at a spatial average of the (deterministic) point process formed by the configuration. We denote by $\mathfrak{P}_{N, \beta}^{x_{0}, R}$ the push-forward of $\mathbb{P}_{N, \beta}$ by $i_{N}^{x_{0}, R}$. Finally we introduce the rate function of \[LS1\] which is defined over the set of stationary point processes of intensity $m$ (equipped with the topology of weak convergence) by

$$
\mathcal{F}_{\beta}^{m}(P):=\frac{\beta}{2} \widetilde{\mathbb{W}}^{m}(P)+\operatorname{ent}\left[P \mid \Pi^{m}\right]
$$

where $\widetilde{\mathbb{W}}^{m}$ is the renormalized energy, precisely defined in this context in \[LS1\] (and originating in \[SS1, SS2, RS\]) ${ }^{1}, \Pi^{m}$ is the (law of the) Poisson process of intensity $m$ over $\mathbb{R}^{d}$, and ent is the specific relative entropy. We also have

$$
\min \mathcal{F}_{\beta}^{m}=\beta m^{2-\frac{2}{\mathrm{~d}}} f_{\mathrm{d}}\left(\beta m^{1-\frac{2}{\mathrm{~d}}}\right)-\left(\frac{\beta}{4} m \log m\right) \mathbf{1}_{\mathrm{d}=2}+m \log m
$$

where $f_{\mathrm{d}}$ is as in the previous theorem, this is the scaled version of (1.30), and as already seen in \[LS1\], if $\mathrm{d} \geq 3$ an effective temperature $\beta m^{1-\frac{2}{\mathrm{~d}}}$ depending on the density of points appears here (as well as every time the density dependence is kept explicit).

We recall that in minimizing (1.32) there is a competition (depending on $\beta$ ) between the energy term $\widetilde{\mathbb{W}}^{m}$ which prefers ordered configurations (energy-minimizing configurations are expected to be crystalline in low enough dimensions) and the relative entropy term which favors disorder and configurations that are more Poissonnian. The choice of temperature scaling that we made in (1.1) is precisely the one for which these two competing effects are of comparable strength for fixed $\beta$.

Theorem 3 (Local large deviations principle). Assume that, on its support, the equilibrium measure $\mu_{V}$ is bounded below and belongs to $C^{0, \kappa}$ for some $\kappa>0$. Assume that $N^{\frac{1}{\mathrm{~d}}} \gg R \gg \rho_{\beta}$ as $N \rightarrow \infty$ and $x_{0} \in \operatorname{supp} \mu_{V}$ satisfies, for some $C>0$ depending only on d and $\mu_{V}$,

$$
\begin{aligned}
& \operatorname{dist}\left(x_{0}, \partial \operatorname{supp} \mu_{V}\right) \\
& \quad \geq C \max \left(\left(\frac{N^{\frac{1}{\mathrm{~d}}}}{\max \left(1, \beta^{-\frac{1}{2}} \chi(\beta)^{\frac{1}{2}}\right)}\right)^{-\frac{2}{3}}, N^{\frac{1}{\mathrm{~d}+2}-\frac{1}{\mathrm{~d}}}\right)+\frac{C}{\sqrt{\theta}} .
\end{aligned}
$$

Then we have the following:

> [!note]- Source note
> ${ }^{1}$ it corresponds to the notation $\widetilde{\mathbb{W}}(\cdot, m)$ in \[LS1\].

- -  If $\beta$ is independent of $N$, the sequence $\left\{\mathfrak{P}_{N, \beta}^{x_{0}, R}\right\}_{N}$ satisfies a LDP at speed $R^{\mathrm{d}}$ with rate function $\mathcal{F}_{\beta}^{\mu_{V}\left(x_{0}\right)}-\min \mathcal{F}_{\beta}^{\mu_{V}\left(x_{0}\right)}$.

- -  If $\beta \rightarrow 0$ as $N \rightarrow \infty$, then $\left\{\mathfrak{P}_{N, \beta}^{x_{0}, R}\right\}_{N}$ satisfies a LDP at speed $R^{\mathrm{d}}$ with rate function $\operatorname{ent}\left[P \mid \Pi^{m}\right]$.

- -  If $\beta \rightarrow \infty$ as $N \rightarrow \infty$, then $\left\{\mathfrak{P}_{N, \beta}^{x_{0}, R}\right\}_{N}$ satisfies a LDP at speed $\beta R^{\mathrm{d}}$ with rate function $\frac{1}{2}\left(\widetilde{\mathbb{W}}^{\mu_{V}}\left(x_{0}\right)-\min \widetilde{\mathbb{W}}^{\mu_{V}\left(x_{0}\right)}\right)$.

By Theorem 3, we recover for microscopic averages what was proven in \[LS1\] for limits of macroscopic averages and in \[Le2\] for mesoscopic averages in dimension 2, and extend it to general $\beta$. We note that the regime with $R \simeq N^{\frac{1}{\mathrm{~d}}}$ was treated in \[LS1\] for fixed $\beta$ and can be extended without difficulty to the present setting of general $\beta$. It is for simplicity that we present results only for mesoscopic and microscopic averages (i.e., by taking that assumption that $N^{\frac{1}{\mathrm{~d}}} \gg R \gg \rho_{\beta}$ ).

**Corollary 1.2**. Under the assumptions of Theorem 3, we have the following:

- -  If $\beta$ is independent of $N$, the point processes defined as subsequential limits of the push forward of $\mathbb{P}_{N, \beta}$ by the map $i_{N}^{x_{0}, R}$ of (1.31) must, after rescaling by $\mu_{V}\left(x_{0}\right)^{\frac{1}{\mathrm{~d}}}$ and for almost every $x_{0}$, achieve the minimum in (1.30) among stationary point processes of intensity 1.

- -  If $\beta$ → 0, they must be equal to the Poisson point process of intensity 1.

- -  If $\beta \rightarrow \infty$, they must minimize $\widetilde{\mathbb{W}}^{1}$ among stationary point processes of intensity 1.

Note that the point processes considered here are not exactly the same as those of Corollary 1.1 since they are obtained by first averaging over cubes. Their stationarity is a simple consequence of that averaging (see \[LS1\] for a proof). Unfortunately we do not know whether a minimizer for (1.30) is unique (uniqueness has however been very recently proven for the 1-dimensional log gas analogue in \[EHL\]), it may very well not be, in particular if a phase transition happens at inverse temperature $\beta$. If it were, then this would provide the existence of a unique possible limit point process along the whole sequence $N \rightarrow \infty$.

Our results apply as well to minimizers of $\mathcal{H}_{N}$ (formally the case $\beta=\infty$ ), they then improve on the results obtained in two dimensions in \[AOC\] and \[RNS\], and their generalization to higher dimension in \[PRN\]. It shows (as for the related problem in \[ACO\]) that the rate of convergence of the next-order energy is in $\frac{1}{R}$, and gives equidistribution of points and energy down to the microscales, see Theorem 4 in Section 8 for a precise statement.

### 1.3. Method of proof

As in \[BBNY1, Le2\] and as first introduced in this context in \[RNS\], the method relies on a renormalization procedure, namely a bootstrap on the length scales which couples the free energy expansion and the local law information: local laws at large (macroscopic scales) are used as a first input, and allow to get a first expansion of the free energy, which in turn yields local laws at a smaller scale, and then a better rate in the free energy expansion, etc, until one reaches the minimal scale $\rho_{\beta}$.

The starting point of our approach is, as in the previous papers \[SS2, RS, PS, LS1\], the "electric" reformulation of the energy $\mathcal{H}_{N}$, i.e. its rewriting in terms of the (suitably renormalized) Dirichlet energy of the Coulomb (or electric) potential generated by the points and the background $\mu_{\theta}$, which really leverages on the Coulomb nature of the interaction and the fact that the Coulomb kernel is, up to a multiplicative factor, the fundamental solution to a local differential operator, the Laplacian. More precisely, we will see that after removing some fixed leading order term from $\mathcal{H}_{N}$, we reduce to

$$
d \mathbb{P}_{N, \beta}\left(X_{N}\right)=\frac{1}{N^{N} \mathrm{~K}\left(\mathbb{R}^{\mathrm{d}}\right)} \exp \left(-\beta \mathrm{F}\left(X_{N}\right)\right) d \mu^{\otimes N}\left(X_{N}\right)
$$

where $\mathrm{K}\left(\mathbb{R}^{\mathrm{d}}\right)$ is the normalization constant and F is a "next-order energy" of the form

$$
\mathrm{F}\left(X_{N}\right)=\frac{1}{2 \mathrm{c}_{\mathrm{d}}} \int_{\mathbb{R}^{\mathrm{d}}}|\nabla u|^{2}
$$

where

$$
u=\mathrm{g} *\left(\sum_{i=1}^{N} \delta_{x_{i}^{\prime}}-\mu_{\theta}^{\prime}\right)
$$

is the solution of

$$
-\Delta u=\mathrm{c}_{\mathrm{d}}\left(\sum_{i=1}^{N} \delta_{x_{i}^{\prime}}-\mu_{\theta}^{\prime}\right),
$$

where $\mathrm{c}_{\mathrm{d}}$ is such that $-\Delta \mathrm{g}=\mathrm{c}_{\mathrm{d}} \delta_{0}$. Here $x_{i}^{\prime}=N^{\frac{1}{\mathrm{~d}}} x_{i}$ and $\mu=\mu_{\theta}^{\prime}(\cdot)=\mu_{\theta}\left(N^{\frac{1}{\mathrm{~d}}} \cdot\right)$ represent the blown-up system, and in (1.35) the integral needs to be understood in a "renormalized" sense, see Section 2 for more precise definitions. The quantity $\mathrm{F}^{\square_{R}}$ encountered in Theorem 2 is then the analogue of $\int_{\square_{R}}|\nabla u|^{2}$ here.

Our improvement of the scaling of the error in the free energy expansion is based on the idea of quantifying the additivity of the energy over subregions of the main domain. In the Coulomb gas setting, the additivity of the energy-once expressed in terms of the Coulomb potential-was already observed and used crucially in \[SS1, SS2, LS1\]. It was proven via a screening procedure inspired by the work of \[ACO\] on a related problem and introduced in the Coulomb context in \[SS1\], then improved in \[RS, PS\], which yielded non explicit error terms. In fact, this is the reason why the results of \[Le2\] were limited to two dimensions.

In this paper, we combine the screening procedure with the idea of using two different convergent quantities to quantify the additivity error in the free energy: the first quantity denoted $\mathrm{F}\left(X_{N}, \square_{R}\right)$ is the equivalent of (1.35) with (1.36) solved over the cube with zero Neumann boundary condition, while the second one denoted $\mathrm{G}\left(X_{N}, \square_{R}\right)$, which is smaller, is the equivalent of (1.35) where (1.36) is solved over the cube $\square_{R}$ with zero Dirichlet boundary condition. The true energy is naturally bounded below by G and above by F, and we will obtain quantitative bounds on it indirectly, by estimating the difference between G and F. These quantities are the analogues of those used in \[ACO\] for the study of energy minimizers of a related problem. This idea of using two quantities which converge monotonically (after dividing by the volume) to the same limit was already present in \[ACO\] and is related to a classical technique for estimating eigenvalues of the Laplacian under various boundary conditions that goes by the name Dirichlet-Neumann bracketing. A similar idea also arose in a different context in the works \[ASm, AKM1\] on quantitative stochastic homogenization, and the central idea in these works of quantifying the additivity of the energy by a bootstrap (or renormalization) argument inspired the strategy of the present paper (see \[AKM2\] and references therein for more on these developments). The main difference here from previous works is that we must apply such ideas in a probabilistic setting, in the context of a Gibbs measure, rather than a deterministic variational problem.

This requires us to revisit and significantly revise the previous screening construction of \[SS1, RS, PS\]. We simplify it, optimize it and turn it into a probabilistic procedure by sampling the screening points from a given Gibbs measure instead of constructing them by hand. This allows to reduce the energy and volume errors to surface terms as explained in (1.26), which is crucial when treating the regime of small $\beta$. In particular compared to \[LS1\] we dispense with the use of several parameters which needed to be sent to 0 with no explicit rates for the convergences. This is made possible by a new truncation approach borrowed from \[LSZ, LS2\] and improved here. The precisely quantified screening error allows to estimate the additivity error of the free energies associated to (a variant of G) and F. As in \[ACO, ASm\], in view of their monotonicity one then naturally obtains a rate of convergence to the limit.

Let us now give a more precise glimpse into the bootstrap argument used to prove the central estimate, which is (1.17). We denote $\mathrm{K}(U)$ or $\mathrm{K}^{\beta}(U)$ the partition function associated to the energy F in the set $U \subseteq \mathbb{R}^{\mathrm{d}}$. We start by proving a first bound of the form

$$
|\log \mathrm{K}(U)| \leq C \beta \chi(\beta)|U|
$$

(modulo some additional error terms in dimension $\mathrm{d} \geq 5$ ). The upper bound holds thanks to the general lower bound $\mathrm{F}\left(X_{N}\right) \geq-C N$ where $N$ is the number of points, equal to $\mu(U)$ (see Lemma 3.7). The lower bound holds thanks to a Jensen argument inspired by \[GaZ2\] (see Proposition 3.8). Combining the lower bound for $\beta$ and the upper bound for $\beta / 2$ we obtain that the local law (1.17) holds at the largest scale $N^{\frac{1}{\mathrm{~d}}}$. The result for smaller scales is then proved by a bootstrap: assuming it is true down to scale $2 R$, we try to prove that it is true down to scale $R$, as long as $R \geq \rho_{\beta}$. Let us consider a hyperrectangle $\Omega \subseteq \Sigma$ of sidelengths comparable to $R$, such that $\mu(\Omega)$ is an integer, and let us denote $\mathrm{n}=\mu(\Omega)$.

For any configuration $X_{N}$ of points in $\mathbb{R}^{\mathrm{d}}$, let us denote by $n$ the number of points it has in $\Omega$. To control the left hand side of (1.17), we start by using (1.34) to write that

$$
\begin{aligned}
& \mathbb{E}_{\mathbb{P}_{N, \beta}}\left(\exp \left(\frac{1}{2} \beta \mathrm{~F}^{\Omega}\left(X_{N}\right)\right)\right) \\
& \quad \leq \frac{\int_{\left(\mathbb{R}^{d}\right)^{N}} \exp \left(-\frac{1}{2} \beta \mathrm{~F}^{\Omega}\left(X_{N}\right)\right) \exp \left(-\beta \mathrm{F}^{\Omega^{c}}\left(X_{N}\right)\right) d \mu\left(x_{1}\right) \ldots d \mu\left(x_{N}\right)}{\int_{\left(\mathbb{R}^{d}\right)^{N}} \exp \left(-\beta \mathrm{F}\left(X_{N}\right)\right) d \mu\left(x_{1}\right) \ldots d \mu\left(x_{N}\right)} .
\end{aligned}
$$

We wish to bound from above the numerator and bound from below the denominator. To bound the numerator from above we use the comparison between Neumann-based and Dirichlet-based energies which easily yields

$$
\mathrm{F}^{\Omega}\left(X_{N}\right) \geq \mathrm{G}^{\Omega}\left(\left.X_{N}\right|_{\Omega}\right) \geq \mathrm{G}\left(\left.X_{N}\right|_{\Omega}, \Omega\right) \quad \mathrm{F}^{\Omega^{c}}\left(X_{N}\right) \geq \mathrm{G}^{\Omega^{c}}\left(\left.X_{N}\right|_{\Omega^{c}}\right) \geq \mathrm{G}\left(\left.X_{N}\right|_{\Omega^{c}}, \Omega^{c}\right)
$$

hence separating the integral according to the value of $n$, we find

$$
\begin{aligned}
\int_{\left(\mathbb{R}^{d}\right)^{N}} & \exp \left(-\frac{1}{2} \beta \mathrm{G}^{\Omega}\left(X_{N}\right)\right) \exp \left(-\beta \mathrm{G}^{\Omega^{c}}\left(X_{N}\right)\right) d \mu\left(x_{1}\right) \ldots d \mu\left(x_{N}\right) \\
\leq & \sum_{n=0}^{N}\binom{N}{n} \int_{\Omega^{n}} \exp \left(-\frac{1}{2} \beta \mathrm{G}\left(X_{n}, \Omega\right)\right) d \mu^{\otimes n}\left(X_{n}\right) \\
& \times \int_{\left(\Omega^{c}\right)^{N-n}} \exp \left(-\beta \mathrm{G}\left(X_{N-n}, \Omega^{c}\right)\right) d \mu^{\otimes(N-n)}\left(X_{N-n}\right)
\end{aligned}
$$

On the other hand for the denominator we may use the subadditivity of F, which translates into a superadditivity of the associated partition function, to write that

$$
\begin{aligned}
& \int_{\left(\mathbb{R}^{d}\right)^{N}} \exp \left(-\beta \mathrm{F}\left(X_{N}\right)\right) d \mu\left(x_{1}\right) \ldots \mu\left(x_{N}\right) \\
& \geq\binom{ N}{\mathrm{n}} \int_{\Omega^{\mathrm{n}}} \exp \left(-\beta \mathrm{F}\left(X_{\mathrm{n}}, \Omega\right)\right) d \mu^{\otimes \mathrm{n}}\left(X_{\mathrm{n}}\right) \int_{\left(\Omega^{c}\right)^{N-\mathrm{n}}} \exp \left(-\beta \mathrm{F}\left(X_{N-\mathrm{n}}, \Omega^{c}\right)\right) d \mu^{\otimes(N-\mathrm{n})}\left(X_{N-\mathrm{n}}\right) .
\end{aligned}
$$

We can expect the sum above to concentrate near $n \simeq \mathrm{n}$, because other terms correspond to a large discrepancy in the number of points in $\Omega$, which we can show leads to a large energy in $\Omega$. Reducing to such terms, in order to bound the left-hand side of (1.38) the next step is to bound from above the Dirichlet energy associated to G in terms of that associated to F. That is, we show that we may replace G with F in the right-hand side of (1.39), up to a suitably small error. Then there only remains $\mathrm{K}^{\beta / 2}(\Omega) / \mathrm{K}^{\beta}(\Omega)$ in the right-hand side of (1.38), for which we have the desired bound (in $C \beta \chi(\beta) R^{\mathrm{d}}$ ) thanks to (1.37). The core of the work is thus to prove that

$$
\int_{\Omega^{n}} \exp \left(-\beta \mathrm{G}\left(X_{n}, \Omega\right)\right) d \mu^{\otimes n}\left(X_{n}\right) \leq \int_{\Omega^{\mathrm{n}}} \exp \left(-\beta \mathrm{F}\left(X_{\mathrm{n}}, \Omega\right)\right) d \mu^{\otimes \mathrm{n}}\left(X_{\mathrm{n}}\right)
$$

and the same in $\Omega^{c}$, up to a small error. This is accomplished thanks to the configuration-by-configuration screening procedure, which replaces each configuration $X_{n}$ of $n$ points by a configuration $X_{\mathrm{n}}$ of the correct number of points n that coincides with $X_{n}$ except on a thin boundary layer. The energy and volume errors associated to the procedure it are kept as the small surface errors mentioned in (1.26) by using the fact that the local laws hold at the slightly larger scale $2 R$ which provides good energy controls.

The local law (1.17) also allows to show the additivity of the free energy itself, up to the surface error terms in $\beta R^{\mathrm{d}-1}$ (roughly) for a cube of size $R$. As in \[ACO, AKM1\], this is the best that one can hope with such a method. This implies the existence of the order $N$ term in the free energy expansion as in \[LiLe, LN\], except now with an explicit convergence rate. In that sense, what we prove is a quantitative thermodynamic limit. Note that an expansion up to order $N$ of the free energy with the variational interpretation (1.30) for the order $N$ coefficient and an error $o(N)$, was already obtained in all dimensions in \[LS1\], it came as a corollary of the LDP. In the two-dimensional case, an error term of $N^{1-\varepsilon}$ for some small (explicit) $\varepsilon>0$ was obtained in \[BBNY2\] by a Yukawa approximation argument.

In \[PS, LS1\], we treated Riesz interactions and one-dimensional logarithmic interactions as well as Coulomb interactions (with the important motivation of log gases). This introduced some (not only notational) complications because Riesz kernels are kernels of nonlocal operators and a dimension extension is needed. This is why we leave the generalization to Riesz and one-dimensional log gases to future work.

### 1.4. Outline of the paper

The paper is organized as follows. In Section 2 we introduce the precise definitions of the sub and superadditive energies, the appropriate renormalizations (whose specifics are new), and of the corresponding partition functions. In Section 3 we give some preliminary results, including the sub and superadditivity of the energies, a priori bounds on the energies and partition functions. Estimates showing how the energies control the fluctuations of the configurations and adapted from previous work are gathered in Appendix B. In Section 4 we give the main newly optimized result of the screening procedure, that allows to bound from above the additivity error. The proof of the screening itself is postponed to Appendix C. Section 5 is the core of the proof that accomplishes the bootstrap procedure: starting from the a priori bounds on the largest scale, it shows how the screening allows to obtain energy controls on smaller and smaller scales. In Section 6 we investigate the consequences of the bootstrap procedure and deduce from the local laws the proof of the almost additivity of the free energy hence the free energy expansion with a rate, in the uniform background case. In Section 7 we describe the proof of the LDP result of Theorem 3. Finally in Section 8 we adapt our results to the case of energy minimizers to obtain Theorem 4.

Acknowledgements. We thank Thomas Leblé for helpful discussions and comments. The first author was supported by NSF grant DMS-1700329 and a grant of the NYU-PSL Global Alliance. The second author was supported by NSF grant DMS-1700278 and by a Simons Investigator grant.

## 2. Additional definitions

### 2.1. Splitting formula and rescaling

We adapt here the splitting formula, introduced in \[SS1, RS\]. It is an exact formula that allows to separate the leading order term in the energy from the next order term, already giving the leading order coefficient in the free energy expansion. Here we provide a new formula by expanding the energy around the thermal equilibrium measure $N \mu_{\theta}$, yielding more exact results and allowing to prove the local laws even when the temperature gets large.

We recall that $\theta=\beta N^{\frac{2}{\mathrm{~d}}}$ and that the thermal equilibrium measure $\mu_{\theta}$ minimizing (1.6) satisfies

$$
\mathrm{g} * \mu_{\theta}+V+\frac{1}{\theta} \log \mu_{\theta}=C \quad \text { in } \mathbb{R}^{\mathrm{d}}
$$

where $C$ is a constant. We then define

$$
\zeta_{\theta}:=-\frac{1}{\theta} \log \mu_{\theta} .
$$

**Lemma 2.1** (Splitting formula with the thermal equilibrium measure). For any configuration $X_{N} \in\left(\mathbb{R}^{\mathrm{d}}\right)^{N}$, we have

$$
\begin{aligned}
\mathcal{H}_{N}\left(X_{N}\right)=N^{2} \mathcal{E}_{\theta}\left(\mu_{\theta}\right) & +N \sum_{i=1}^{N} \zeta_{\theta}\left(x_{i}\right) \\
& +\frac{1}{2} \iint_{\triangle^{c}} \mathrm{~g}(x-y) d\left(\sum_{i=1}^{N} \delta_{x_{i}}-N \mu_{\theta}\right)(x) d\left(\sum_{i=1}^{N} \delta_{x_{i}}-N \mu_{\theta}\right)(y)
\end{aligned}
$$

where $\mathcal{E}$ is as in (1.5), $\zeta_{\theta}$ as in (2.2) and △ denotes the diagonal in $\mathbb{R}^{\mathrm{d}} \times \mathbb{R}^{\mathrm{d}}$.

> [!proof]- Proof
> It suffices to rewrite $\mathcal{H}_{N}\left(X_{N}\right)$ as
>
> $$
> \mathcal{H}_{N}\left(X_{N}\right)=\iint_{\triangle^{c}} \mathrm{~g}(x-y) d\left(\sum_{i=1}^{N} \delta_{x_{i}}\right)(x) d\left(\sum_{i=1}^{N} \delta_{x_{i}}\right)(y)+N \int_{\mathbb{R}^{d}} V(x) d\left(\sum_{i=1}^{N} \delta_{x_{i}}\right)(x),
> $$
>
> expand the integral after writing $\sum_{i=1}^{N} \delta_{x_{i}}=N \mu_{\theta}+\left(\sum_{i=1}^{N} \delta_{x_{i}}-N \mu_{\theta}\right)$ and use (2.1). $\square$



Let us point out that as mentioned in the introduction, from this formula we see $-\frac{1}{\theta} \log \mu_{\theta}$ appearing as an effective confining potential (in place of $\zeta$ in the previous splitting formula of \[SS3, RS\]). We next rescale the coordinates by setting $X_{N}^{\prime}$ to be the configuration $\left(N^{\frac{1}{\mathrm{~d}}} x_{1}, \ldots, N^{\frac{1}{\mathrm{~d}}} x_{N}\right)$. The blown-up thermal equilibrium measure is $\mu_{\theta}^{\prime}(x)=\mu_{\theta}\left(x N^{-\frac{1}{\mathrm{~d}}}\right)$, it is a measure of mass $N$ which slowly varies. We also define the rescaling of $\zeta_{\theta}$ to be $\zeta_{\theta}^{\prime}(x)=N^{\frac{2}{\mathrm{~d}}} \zeta_{\theta}\left(x N^{-\frac{1}{\mathrm{~d}}}\right)$. By definition (2.2) we thus have

$$
\zeta_{\theta}^{\prime}(x)=-\frac{1}{\beta} \log \mu_{\theta}^{\prime}(x) .
$$

We also have the following scaling relation

$$
\begin{aligned}
& \iint_{\triangle^{c}} \mathrm{~g}(x-y) d\left(\sum_{i=1}^{N} \delta_{x_{i}}-N \mu_{\theta}\right)(x) d\left(\sum_{i=1}^{N} \delta_{x_{i}}-N \mu_{\theta}\right)(y) \\
& =N^{1-\frac{2}{\mathrm{~d}}} \iint_{\triangle^{c}} \mathrm{~g}(x-y) d\left(\sum_{i=1}^{N} \delta_{x_{i}^{\prime}}-\mu_{\theta}^{\prime}\right)(x) d\left(\sum_{i=1}^{N} \delta_{x_{i}^{\prime}}-\mu_{\theta}^{\prime}\right)(y)-\left(\frac{N}{2} \log N\right) \mathbf{1}_{\mathrm{d}=2} .
\end{aligned}
$$

We may now define for any point configuration $X_{N}$ and density $\mu$, the next-order energy to be

$$
\mathrm{F}\left(X_{N}, \mu\right):=\frac{1}{2} \iint_{\triangle^{c}} \mathrm{~g}(x-y) d\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mu\right)(x) d\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mu\right)(y),
$$

and the next-order partition function to be

$$
\mathrm{K}(\mu):=N^{-N} \int_{\left(\mathbb{R}^{d}\right)^{N}} \exp \left(-\beta \mathrm{F}\left(X_{N}, \mu\right)\right) d \mu^{\otimes N}\left(X_{N}\right)
$$

Inserting (2.3), (2.4) and (2.5) into (1.4), and using the change of variables $X_{N}^{\prime}=N^{\frac{1}{d}} X_{N}$ and (1.6), we directly find

$$
Z_{N, \beta}=\exp \left(-\beta N^{1+\frac{2}{\mathrm{~d}}} \mathcal{E}_{\theta}\left(\mu_{\theta}\right)+\left(\frac{\beta}{4} N \log N\right) \mathbf{1}_{\mathrm{d}=2}\right) \mathrm{K}\left(\mu_{\theta}^{\prime}\right) .
$$

Note that a main difference with using the previous splitting formula is that here no effective confining potential term remains, and the reduced partition functions are defined with integrations against $\mu^{\otimes N}$ instead of the Lebesgue measure, which makes handling the entropy terms much more convenient.

From now on we will thus be interested in expanding the logarithm of partition functions of the type (2.7) for generic densities $\mu$ such that $\int_{\mathbb{R}^{\mathrm{d}}} d \mu=N$.

### 2.2. Electric formulation and truncations

We now focus on reexpressing $\mathrm{F}\left(X_{N}, \mu\right)$ in "electric form", i.e via the electric (or Coulomb) potential generated by the points. This is the crucial ingredient that exploits the Coulomb nature of the interaction and makes the energy additive. We rely here on a rewriting via truncations as in \[RS, PS\] but using as in \[LSZ, LS2\] the nearest neighbor distance as a specific truncation distance so that no error term is created. This technical improvement is crucial and in particular allows to dispense with the "regularization procedure" of \[LS1\].

We consider the potential $h$ created by the configuration $X_{N}$ and the background $\mu$, defined by

$$
h(x):=\int_{\mathbb{R}^{\mathrm{d}}} \mathrm{~g}(x-y) d\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mu\right)(y) .
$$

Since g is (up to the constant $\mathrm{c}_{\mathrm{d}}$ ), the fundamental solution to Laplace’s equation in dimension d, we have

$$
-\Delta h=c_{d}\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mu\right) .
$$

We note that $h$ tends to 0 at infinity because $\int \mu=N$ and the "system" formed by the positive charges at $x_{i}$ and the negative background charge $N \mu$ is neutral. We would like to formally rewrite $\mathrm{F}\left(X_{N}, \mu\right)$ defined in (2.6) as $\int|\nabla h|^{2}$, however this is not correct due to the singularities of $h$ at the points $x_{i}$ which make the integral diverge. This is why we use a truncation procedure which allows to give a renormalized meaning to this integral.

For any number $\eta>0$, we denote

$$
\mathbf{f}_{\eta}(x):=(\mathrm{g}(x)-\mathrm{g}(\eta))_{+},
$$

where $(\cdot)_{+}$denotes the positive part of a number, and point out that $\mathbf{f}_{\eta}$ is supported in $B(0, \eta)$. This is a truncation of the Coulomb kernel. We also denote by $\delta_{x}^{(\eta)}$ the uniform measure of mass 1 supported on $\partial B(x, \eta)$, which is a smearing of the Dirac mass at $x$ on the sphere of radius $\eta$. We notice that

$$
\mathbf{f}_{\eta}=\mathrm{g} *\left(\delta_{0}-\delta_{0}^{(\eta)}\right)
$$

so that

$$
-\Delta \mathbf{f}_{\eta}=\mathrm{c}_{\mathrm{d}}\left(\delta_{0}-\delta_{0}^{(\eta)}\right) .
$$

For any $\vec{\eta}=\left(\eta_{1}, \ldots, \eta_{N}\right) \in \mathbb{R}^{N}$, and any function $h$ satisfying a relation of the form

$$
-\Delta h=c_{d}\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mu\right)
$$

we then define the truncated potential

$$
h_{\vec{\eta}}=h-\sum_{i=1}^{N} \mathbf{f}_{\eta_{i}}\left(x-x_{i}\right) .
$$

We note that in view of (2.13) the function $h_{\vec{\eta}}$ then satisfies

$$
-\Delta h_{\vec{\eta}}=\mathrm{c}_{\mathrm{d}}\left(\sum_{i=1}^{N} \delta_{x_{i}}^{\left(\eta_{i}\right)}-\mu\right) .
$$

We then define a particular choice of truncation parameters: if $X_{N}=\left(x_{1}, \ldots, x_{N}\right)$ is a $N$-tuple of points in $\mathbb{R}^{\mathrm{d}}$ we denote for all $i=1, \ldots, N$,

$$
\mathrm{r}_{i}:=\frac{1}{4} \min \left(\min _{j \neq i}\left|x_{i}-x_{j}\right|, 1\right)
$$

which we will think of as the nearest-neighbor distance for $x_{i}$. The following is proven in \[LS2, Prop. 2.3\] and \[Se2, Prop 3.3\] (here we just need to rescale it).

**Lemma 2.2**. Let $X_{N}$ be in $\left(\mathbb{R}^{\mathbf{d}}\right)^{N}$. If $\left(\eta_{1}, \ldots, \eta_{N}\right)$ is such that $0<\eta_{i} \leq \mathrm{r}_{i}$ for each $i=$ $1, \ldots, N$, we have

$$
\mathrm{F}\left(X_{N}, \mu\right)=\frac{1}{2 \mathrm{c}_{\mathrm{d}}}\left(\int_{\mathbb{R}^{\mathrm{d}}}\left|\nabla h_{\vec{\eta}}\right|^{2}-\mathrm{c}_{\mathrm{d}} \sum_{i=1}^{N} \mathrm{~g}\left(\eta_{i}\right)\right)-\sum_{i=1}^{N} \int_{\mathbb{R}^{\mathrm{d}}} \mathbf{f}_{\eta_{i}}\left(x-x_{i}\right) d \mu(x),
$$

where $h$ is as in (2.9). This shows in particular that the expression in the right-hand side is independent of the truncation parameter, as soon as it is small enough. Choosing $\eta_{i}=\mathrm{r}_{i}$ thus yields an exact (electric) representation for F. In Appendix B we provide monotonicity results which show that taking truncation parameters $\eta_{i}$ larger than $\mathrm{r}_{i}$ can only decrease the value of the right-hand side of (2.18).

### 2.3. Dirichlet and Neumann local problems

We now introduce new local versions of these problems, that will serve to define the sub and super additive energy approximations. Let us consider $U$ a subset of $\mathbb{R}^{\mathrm{d}}$ with piecewise $C^{1}$ boundary, bounded or unbounded. Most often, $U$ will be $\mathbb{R}^{\mathrm{d}}$ or a hyperrectangle or the complement of a hyperrectangle. Although $N$ originally denoted the number of points in $\mathbb{R}^{\mathrm{d}}$ and defined the blown-up scale at which we are working, when ambiguous we will also use the notation $N$ to denote the total number of points a system has in a generic set $U$, which may not be the whole space.

The main quantity we will use is one obtained by solving a relation of the type (2.14) with a zero Neumann boundary condition. We need to introduce a new modified version of the minimal distance to make the energy subadditive: we let

$$
\widehat{\mathrm{r}}_{i}:=\frac{1}{4} \min \left(\min _{x_{j} \in U, j \neq i}\left|x_{i}-x_{j}\right|, \operatorname{dist}\left(x_{i}, \partial U\right), 1\right) .
$$

In order to have an energy which is always bounded from below, we need to add some energy to points that approach the boundary. To that effect we define

$$
\mathrm{h}\left(x_{i}\right):=\left(\mathrm{g}\left(\frac{1}{4} \operatorname{dist}\left(x_{i}, \partial U\right)\right)-\mathrm{g}\left(\frac{1}{4}\right)\right)_{+} .
$$

If $\mu(U)=N$, an integer, for a configuration $X_{N}$ of points in $U$, we now define

$$
\mathrm{F}\left(X_{N}, \mu, U\right):=\frac{1}{2 \mathrm{c}_{\mathrm{d}}}\left(\int_{U}\left|\nabla u_{\widehat{\mathrm{r}}}\right|^{2}-\mathrm{c}_{\mathrm{d}} \sum_{i=1}^{N} \mathrm{~g}\left(\widehat{\mathrm{r}}_{i}\right)\right)-\sum_{i=1}^{N} \int_{U} \mathrm{f}_{\widehat{\mathrm{r}}_{i}}\left(x-x_{i}\right) d \mu(x)+\sum_{i=1}^{N} \mathrm{~h}\left(x_{i}\right)
$$

where $u$ solves

$$
\begin{cases}-\Delta u=\mathrm{c}_{\mathrm{d}}\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mu\right) & \text { in } U \\ \frac{\partial u}{\partial \nu}=0 & \text { on } \partial U .\end{cases}
$$

Note that under the condition $\mu(U)=N$ the solution of (2.22) exists and is unique up to addition of a constant. Unless ambiguous, we will denote $\mathrm{F}\left(X_{N}, U\right)$ instead of $\mathrm{F}\left(X_{N}, \mu, U\right)$. We note that from (2.18), $\mathrm{F}\left(\cdot, \mathbb{R}^{\mathrm{d}}\right)$ coincides with F defined in (2.6).

We will use a localized version of this energy: if $u$ solves (2.22) and $\Omega$ is a strict (closed) subset of $U$, we define

$$
\widetilde{\mathrm{r}}_{i}:=\frac{1}{4} \begin{cases}\min \left(\min _{x_{j} \in \Omega, j \neq i}\left|x_{i}-x_{j}\right|, \operatorname{dist}\left(x_{i}, \partial U \cap \Omega\right), 1\right) & \text { if } \operatorname{dist}\left(x_{i}, \partial \Omega \backslash \partial U\right) \geq \frac{1}{2}, \\ \min \left(1, \operatorname{dist}\left(x_{i}, \partial U \cap \Omega\right)\right) & \text { otherwise }\end{cases}
$$

and

$$
\begin{aligned}
& \mathrm{F}^{\Omega}\left(X_{N}, U\right) \\
& \quad:=\frac{1}{2 \mathrm{c}_{\mathrm{d}}}\left(\int_{\Omega}\left|\nabla u_{\widetilde{\mathrm{r}}}\right|^{2}-\mathrm{c}_{\mathrm{d}} \sum_{i, x_{i} \in \Omega} \mathrm{~g}\left(\widetilde{\mathrm{r}}_{i}\right)\right)-\sum_{i, x_{i} \in \Omega} \int_{U} \mathrm{f}_{\widetilde{r}_{i}}\left(x-x_{i}\right) d \mu(x)+\sum_{i, x_{i} \in \Omega} \mathrm{~h}\left(x_{i}\right)
\end{aligned}
$$

We will also use the following variant of $\widetilde{\mathrm{r}}_{i}$ which only differs near $\partial \Omega \backslash \partial U$ :

$$
\widetilde{\widetilde{r}}_{i}:=\frac{1}{4} \begin{cases}\min \left(\min _{x_{j} \in \Omega, j \neq i}\left|x_{i}-x_{j}\right|, \operatorname{dist}\left(x_{i}, \partial U \cap \Omega\right), 1\right) & \text { if } \operatorname{dist}\left(x_{i}, \partial \Omega \backslash \partial U\right) \geq 1, \\ \min \left(1, \operatorname{dist}\left(x_{i}, \partial U \cap \Omega\right)\right) & \text { otherwise. }\end{cases}
$$

Let us point out that when $\Omega=U$ then $\widetilde{\mathrm{r}}_{i}=\widetilde{\widetilde{\mathrm{r}}}_{i}=\widehat{\mathrm{r}}_{i}$. Our second quantity is obtained by minimizing the energy with respect to all possible functions $u$ compatible with the points in the sense of satisfying (2.14), it naturally leads to a Dirichlet problem and to a superadditive energy. For a configuration $X_{N}$ of points in $U$, imitating (2.18) we define the energy relative to the set $U$ as

$$
\mathrm{G}\left(X_{N}, \mu, U\right):=\frac{1}{2 \mathrm{c}_{\mathrm{d}}}\left(\int_{U}\left|\nabla v_{\breve{\mathrm{r}}}\right|^{2}-\mathrm{c}_{\mathrm{d}} \sum_{i=1}^{N} \mathrm{~g}\left(\widetilde{\mathrm{r}}_{i}\right)\right)-\sum_{i=1}^{N} \int_{U} \mathrm{f}_{\widetilde{\mathrm{r}}_{i}}\left(x-x_{i}\right) d \mu(x)
$$

where $\widetilde{\mathrm{r}}$ is as in (2.23) with $\varnothing$ in place of $U$ and $U$ in place of $\Omega$, and

$$
\begin{cases}-\Delta v=\mathrm{c}_{\mathrm{d}}\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mu\right) & \text { in } U \\ v_{\breve{r}}=0 & \text { on } \partial U .\end{cases}
$$

We will often omit (unless ambiguous) the dependence in $\mu$ in the notation and simply write $\mathrm{G}\left(X_{N}, U\right)$. Using standard variational arguments, we may check that we have

$$
\begin{aligned}
\mathrm{G}\left(X_{N}, U\right)=\min \left\{\frac{1}{2 \mathrm{c}_{\mathrm{d}}}\left(\int_{U}\left|\nabla u_{\breve{r}}\right|^{2}-\mathrm{c}_{\mathrm{d}} \sum_{i=1}^{N} \mathrm{~g}\left(\widetilde{\mathrm{r}}_{i}\right)\right)\right. & -\sum_{i=1}^{N} \int_{U} \mathrm{f}_{\widetilde{r}_{i}}\left(x-x_{i}\right) d \mu(x): \\
& \left.-\Delta u=\mathrm{c}_{\mathrm{d}}\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mu\right) \text { in } U\right\} .
\end{aligned}
$$

We will not use G very much but rather a variant (mixed version of the energy), for $\Omega$ a subset of $U$ that may touch $\partial U$. For $X_{N}$ a configuration of $N$ points in $\Omega \cap U$, imitating the definition of G we set

$$
\mathrm{H}_{U}\left(X_{N}, \Omega\right):=\frac{1}{2 \mathrm{c}_{\mathrm{d}}}\left(\int_{\Omega \cap U}\left|\nabla w_{\breve{\mathrm{r}}}\right|^{2}-\mathrm{c}_{\mathrm{d}} \sum_{i=1}^{N} \mathrm{~g}\left(\widetilde{\mathrm{r}}_{i}\right)\right)-\sum_{i=1}^{N} \int_{\Omega \cap U} \mathbf{f}_{\widetilde{r}_{i}}\left(x-x_{i}\right) d \mu(x),
$$

where $\widetilde{\mathrm{r}}$ is as in (2.23) and

$$
\begin{cases}-\Delta w=\mathrm{c}_{\mathrm{d}}\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mu\right) & \text { in } \Omega \cap U \\ \frac{\partial w}{\partial \nu}=0 & \text { on } \partial U \cap \Omega \\ w_{\breve{\Upsilon}}=0 & \text { on } \partial(\Omega \cap U) \backslash \partial U .\end{cases}
$$

We can check that

$$
\begin{aligned}
=\min & \left\{\frac{1}{2 \mathrm{c}_{\mathrm{d}}}\left(\int_{\Omega \cap U}\left|\nabla w_{\breve{r}}\right|^{2}-\mathrm{c}_{\mathrm{d}} \sum_{i=1}^{N} \mathrm{~g}\left(\widetilde{\mathrm{r}}_{i}\right)\right)-\sum_{i=1}^{N} \int_{\Omega \cap U} \mathrm{f}_{\widetilde{r}_{i}}\left(x-x_{i}\right) d \mu(x):\right. \\
& \left.-\Delta w=\mathrm{c}_{\mathrm{d}}\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mu\right) \text { in } U \cap \Omega, \quad \frac{\partial w}{\partial \nu}=0 \text { on } \partial U \cap \Omega\right\}
\end{aligned}
$$

We then define a localized version: if $\omega$ is a subset of $\Omega$,

$$
\mathrm{H}_{U}^{\omega}\left(X_{N}, \Omega\right):=\frac{1}{2 \mathrm{c}_{\mathrm{d}}}\left(\int_{\omega \cap U}\left|\nabla w_{\breve{\mathrm{r}}}\right|^{2}-\mathrm{c}_{\mathrm{d}} \sum_{i, x_{i} \in \omega} \mathrm{~g}\left(\widetilde{\mathrm{r}}_{i}\right)\right)-\sum_{i, x_{i} \in \omega} \int_{\Omega \cap U} \mathrm{f}_{\widetilde{\mathrm{r}}_{i}}\left(x-x_{i}\right) d \mu(x),
$$

where $\widetilde{\mathrm{r}}_{i}$ is now relative to $\partial \omega$. We note that if $U=\mathbb{R}^{\mathrm{d}}$ or if $\Omega$ is a strict subset of $U, \mathrm{H}_{U}$ coincides with G.

### 2.4. Partition functions

We next define a partition function relative to $U$. If $\mu(U)=N$, then we define

$$
\mathrm{K}(U, \mu):=N^{-N} \int_{U^{N}} \exp \left(-\beta \mathrm{F}\left(X_{N}, \mu, U\right)\right) d \mu^{\otimes N}\left(X_{N}\right) .
$$

We also define the associated Gibbs measure by

$$
\mathbf{Q}(U, \mu):=\frac{1}{N^{N} \mathrm{~K}(U, \mu)} \exp \left(-\beta \mathrm{F}\left(X_{N}, \mu, U\right)\right) d \mu^{\otimes N}\left(X_{N}\right) .
$$

We may also consider in the same way (although we will not give details)

$$
\mathrm{P}_{N}(U, \mu):=\frac{1}{N^{N} \mathrm{~L}_{N}(U, \mu)} \exp \left(-\beta \mathrm{G}\left(X_{N}, \mu, U\right)\right) d \mu^{\otimes N}\left(X_{N}\right) .
$$

We will assume without loss of generality that the points in $X_{N}$ never intersect the boundary of the considered cubes, which is legitimate since this would correspond to a zero-measure set in the integrals defining K. As above, we will simply denote (unless ambiguous) these quantities by $\mathrm{K}(U)$ and $\mathrm{Q}(U)$. We note that $\mathrm{K}\left(\mathbb{R}^{d}, \mu\right)$ coincides with $\mathrm{K}(\mu)$ defined in (2.7), and that in view of the splitting formula (2.3) and (2.8), $\mathrm{Q}\left(\mathbb{R}^{\mathrm{d}}\right)$ coincides with the original Gibbs measure $\mathbb{P}_{N, \beta}$ defined in (1.1).

## 3. Preliminary results

### 3.1. Partitioning into hyperrectangles with quantized mass

We will use throughout the paper the following definition.

**Definition 3.1**. For any $R$ we let $\mathcal{Q}_{R}$ be the set of hyperrectangles $Q$ whose sidelengths belong to $[R, 2 R]$ and which are such that $\mu(Q)$ is an integer.

**Lemma 3.2**. Assume $\mu \geq m>0$ in a set $U$. There exists a constant $R_{0}>0$ depending only on d and $m$ such that given any $R>R_{0}$ there exists a collection $\mathcal{K}_{R}$ of closed hyperrectangles with disjoint interiors belonging to $\mathcal{Q}_{R}$, and such that

$$
\{x \in U: d(x, \partial U) \leq R\} \subseteq U \backslash \bigcup_{K \in \mathcal{K}_{R}} K \subseteq\{x \in U: d(x, \partial U) \leq 2 R\} .
$$

Moreover, if $U$ is a hyperrectangle, we can require that $\bigcup_{K \in \mathcal{K}_{R}} K=U$.

> [!proof]- Proof
> The proof can easily be adapted from \[SS2, Lemma 7.5\]. $\square$



### 3.2. Sub and superadditivity

Here, we show that F is subadditive, as desired (one can also easily check that G is superadditive). We will use various results on the monotonicity of the energy with respect to the truncation parameter, which are stated and proven in Appendix B. In the rest of the paper, when talking about "disjoint union of two sets", we mean the union of the closures of two sets whose interiors are disjoint.

**Lemma 3.3**. For any configuration $X_{N}$ defined in $U$ with $N=\mu(U)$, if $\Omega$ is a subset of $U$ and $\omega$ a subset of $\Omega$, we have

$$
\mathrm{F}^{\Omega}\left(X_{N}, U\right) \geq \mathrm{H}_{U}\left(\left.X_{N}\right|_{\Omega}, \Omega\right) \quad \mathrm{H}_{U}^{\omega}\left(X_{N}, \Omega\right) \geq \mathrm{H}_{U}^{\omega}\left(\left.X_{N}\right|_{\omega}, \omega\right) .
$$

and if $\omega$ is the disjoint union of $\omega_{1}$ and $\omega_{2}$,

$$
\mathrm{H}_{U}^{\omega}\left(X_{N}, \Omega\right) \geq \mathrm{H}_{U}^{\omega_{1}}\left(X_{N}, \Omega\right)+\mathrm{H}_{U}^{\omega_{2}}\left(X_{N}, \Omega\right) .
$$

> [!proof]- Proof
> Let us first change $\widetilde{\mathrm{r}}_{i}$ relative to $\omega$ into $\widetilde{\mathrm{r}}_{i}$ relative to $\omega_{1}$ for $x_{i} \in \omega_{1}$ respectively $\widetilde{\mathrm{r}}_{i}$ relative to $\omega_{2}$ for $x_{i} \in \omega_{2}$. This increases these truncation parameters, hence in view of Lemma B.1, it may only decrease the computed value of $\mathrm{H}_{U}$. Splitting the obtained integral into two pieces we deduce that
>
> $$
> \begin{aligned}
> \mathrm{H}_{U}^{\omega}\left(X_{N}, \Omega\right) \geq \frac{1}{2 \mathrm{c}_{\mathrm{d}}} & \left(\int_{\omega_{1}}\left|\nabla w_{\breve{r}_{i}}\right|^{2}-\mathrm{c}_{\mathrm{d}} \sum_{i, x_{i} \in \omega_{1}} \mathrm{~g}\left(\widetilde{r}_{i}\right)\right)-\sum_{i, x_{i} \in \omega_{1}} \int_{\Omega \cap U} \mathbf{f}_{\widetilde{r}_{i}}\left(x-x_{i}\right) d \mu(x) \\
> & \quad+\frac{1}{2 \mathrm{c}_{\mathrm{d}}}\left(\int_{\omega_{2}}\left|\nabla w_{\widetilde{r}_{i}}\right|^{2}-\mathrm{c}_{\mathrm{d}} \sum_{i, x_{i} \in \omega_{2}} \mathrm{~g}\left(\widetilde{r}_{i}\right)\right)-\sum_{i, x_{i} \in \omega_{2}} \int_{\Omega \cap U} \mathbf{f}_{\widetilde{r}_{i}}\left(x-x_{i}\right) d \mu(x),
> \end{aligned}
> $$
>
> where $w$ is as in (2.30) and the $\widetilde{\mathrm{r}}_{i}$ are those relative to $\omega_{1}$, resp. $\omega_{2}$. It follows that (3.3) holds. The first item of (3.2) is a consequence of the minimality property (2.31). The second item is proven by using the minimality property (2.31). $\square$



As already observed and used in \[SS1, SS2, RS, PS, LS1\], solving Neumann problems allows to get subadditive energy estimates over subcubes by using the following lemma (whose proof we omit) which exploits that the Neumann electric field is the $L^{2}$ projection of any compatible electric field onto gradients.

**Lemma 3.4** (Projection lemma). Assume that $U$ is a compact subset of $\mathbb{R}^{\mathrm{d}}$ with piecewise $C^{1}$ boundary. Assume $E$ is a vector-field satisfying a relation of the form

$$
\left\{\begin{array}{lr}
-\operatorname{div} E=\mathrm{c}_{\mathrm{d}}\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mu\right) & \text { in } U \\
E \cdot \nu=0 & \text { on } \partial U,
\end{array}\right.
$$

and $u$ solves

$$
\left\{\begin{array}{lr}
-\Delta u=c_{d}\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mu\right) & \text { in } U \\
\frac{\partial u}{\partial \nu}=0 & \text { on } \partial U .
\end{array}\right.
$$

Then

$$
\int_{U}\left|\nabla u_{\breve{r}}\right|^{2} \leq \int_{U}\left|E-\sum_{i=1}^{N} \nabla \mathbf{f}_{\breve{r}_{i}}\left(\cdot-x_{i}\right)\right|^{2} .
$$

We now check that the energies F is sub-additive, as desired. One can check that G is superadditive as a consequence of (3.3).

**Lemma 3.5** (Sub and superadditivity). Assume $U$ is the union of two sets $U_{1}, U_{2}$ with disjoint interiors and piecewise $C^{1}$ boundaries. If $X_{N}$ is a configuration in $U_{1}$ and $Y_{N^{\prime}}$ a configuration in $U_{2}$ with $\mu\left(U_{1}\right)=N, \mu\left(U_{2}\right)=N^{\prime}$, then

$$
\mathrm{F}\left(X_{N} \cup Y_{N^{\prime}}, U\right) \leq \mathrm{F}\left(X_{N}, U_{1}\right)+\mathrm{F}\left(Y_{N^{\prime}}, U_{2}\right) .
$$

> [!proof]- Proof
> For (3.5), let $u$ and $u^{\prime}$ be the solutions to the Neumann problems associated with the definition of F in (2.21) and set $E=\nabla u, E^{\prime}=\nabla u^{\prime}$. We have
>
> $$
> -\operatorname{div} E=\mathrm{c}_{\mathrm{d}}\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mu\right) \text { in } U_{1} \quad-\operatorname{div} E^{\prime}=\mathrm{c}_{\mathrm{d}}\left(\sum_{i=1}^{N^{\prime}} \delta_{y_{i}}-\mu\right) \text { in } U_{2} .
> $$
>
> We may now define $E^{0}=E \mathbf{1}_{U_{1}}+E^{\prime} \mathbf{1}_{U_{2}}$ and note that it satisfies
>
> $$
> \begin{cases}-\operatorname{div} E^{0}=\mathrm{c}_{\mathrm{d}}\left(\sum_{p \in X_{N} \cup Y_{N^{\prime}}} \delta_{p}-\mu\right) & \text { in } U \\ E^{0} \cdot \nu=0 & \text { on } \partial U\end{cases}
> $$
>
> Indeed, no divergence is created across $\partial U_{1} \cap \partial U_{2}$ thanks to the vanishing normal components on both sides. The result then follows from Lemma 3.4. $\square$



The subadditivity property has the following counterpart for the partition functions.

**Lemma 3.6**. Assume $U$ is partitioned into $p$ disjoint sets $Q_{i}, i \in[1, p]$ which are such that $\mu\left(Q_{i}\right)=N_{i}$ with $N_{i}$ integer. We have

$$
\mathrm{K}(U) \geq \frac{N!N^{-N}}{N_{1}!\ldots N_{p}!N_{1}^{-N_{1}} \ldots N_{p}^{-N_{p}}} \prod_{i=1}^{p} \mathrm{~K}\left(Q_{i}\right) .
$$

> [!proof]- Proof
> It suffices to partition the phase space into sets of the form $\left\{x_{i_{1}}, \ldots, x_{i_{N_{j}}} \in Q_{j}\right\}$ for each $j=1, \ldots, p$, then to use (3.5), noting that the number of ways to distribute $N$ points in the $p$ sets with $N_{i}$ points in each set is $\frac{N!}{N_{1}!\ldots N_{p}!}$. $\square$



### 3.3. Preliminary energy and free energy controls

We start with a rough bound on F which yields an upper bound for K.

**Lemma 3.7** (Upper bound for $\mathrm{K}(U)$ ). Assume $\mu(U)=N$, then we have for any $X_{N}$,

$$
\mathrm{F}\left(X_{N}, U\right) \geq-C N,
$$

and

$$
\log \mathrm{K}(U) \leq C \beta N,
$$

where $C>0$ depends only on d and $\Lambda$.

> [!proof]- Proof
> The relation (3.9) is a consequence of (B.8) and (3.10) follows directly. $\square$



Obtaining a lower bounds is a much more delicate task. For that we use an argument inspired by \[GaZ2\]. We have the following a priori lower bound, in which the logarithmic correction $\chi(\beta)$ (in dimension 2, for $\beta$ small) appears for the first time. At this point we need to distinguish between the number of points a configuration has in a generic set $U$, that we will denote $\bar{N}$, and the number of points in the original problem, denoted $N$, which corresponds to $\mu\left(\mathbb{R}^{\mathrm{d}}\right)$ and also dictated the blow-up lengthscale $N^{-\frac{1}{\mathrm{~d}}}$.

**Proposition 3.8**. Assume $U$ is either $\mathbb{R}^{\mathrm{d}}$ or a finite disjoint union of hyperrectangles with parallel sides belonging to $\mathcal{Q}_{R}$ for some $R \geq \max \left(1, \beta^{-\frac{1}{\mathrm{~d}}}\right)$ all included in $\Sigma$, or the complement of such a set. Let $\mu$ be a density such that $0<m \leq \mu \leq \Lambda$ in the set $\Sigma$ and satisfying (1.13). Assume $\mu(U)=\bar{N}$ is an integer. If $\mathrm{d}=2$ assume in addition (if $U$ is unbounded) that

$$
\mu\left(\Sigma^{c} \cap U\right) \leq C \frac{\bar{N}}{\log N}
$$

and

$$
\iint_{U^{2}} \mathrm{~g}(x-y) d \mu(x) d \mu(y) \geq-C \bar{N}^{2} \log N .
$$

There exists $C>0$, depending only on $m, \mathrm{~d}$ and $\Lambda$ and the constants in (3.11) and (3.12), such that

$$
\log \mathrm{K}(U) \geq-C \begin{cases}\beta \chi(\beta) \bar{N} & \text { in } \mathrm{d}=2, \\ \beta \bar{N}+|\partial U| \min \left(\beta^{\frac{1}{\mathrm{~d}-2}}, 1\right) & \text { in } \mathrm{d} \geq 3 .\end{cases}
$$

We note that (3.12) is automatically satisfied by scaling with $C=\frac{1}{2}$ if $\mu$ is the blown-up of $\mu_{\theta}$ by $N^{\frac{1}{\mathrm{~d}}}$.

> [!proof]- Proof
> Step 1: the case of the whole space. In the whole space with $\mu(U)=\mu\left(\mathbb{R}^{\mathrm{d}}\right)=N$ we have
>
> $$
> \mathrm{F}\left(X_{N}, \mathbb{R}^{\mathrm{d}}\right)=\frac{1}{2} \iint_{\triangle^{c}} \mathrm{~g}(x-y) d\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mu\right)(x) d\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mu\right)(y) .
> $$
>
> Starting from (2.33) we have
>
> $$
> \mathrm{K}\left(\mathbb{R}^{\mathrm{d}}\right)=N^{-N} \int_{\left(\mathbb{R}^{\mathrm{d}}\right)^{N}} \exp \left(-\beta \mathrm{F}\left(X_{N}, \mathbb{R}^{\mathrm{d}}\right)\right) d \mu^{\otimes N}\left(X_{N}\right)
> $$
>
> Using Jensen’s inequality as inspired by \[GaZ2\], we may then write
>
> $$
> \log \mathrm{K}\left(\mathbb{R}^{d}\right) \geq-\frac{\beta}{N^{N}} \int_{\left(\mathbb{R}^{d}\right)^{N}} \mathrm{~F}\left(X_{N}, \mathbb{R}^{d}\right) d \mu^{\otimes N}\left(X_{N}\right) .
> $$
>
> We next insert the result of (3.14) to obtain
>
> $$
> \begin{array}{rl}
> \int_{\left(\mathbb{R}^{\mathbb{d}^{d}}\right)^{N}} & \mathrm{~F}\left(X_{N}, \mathbb{R}^{\mathrm{d}}\right) d \mu^{\otimes N} \\
> = & \frac{1}{2} \int_{\left(\mathbb{R}^{\mathrm{d}}\right)^{N}}\left(\sum_{i \neq j} \mathrm{~g}\left(x_{i}-x_{j}\right)-2 \sum_{i=1}^{N} \int_{\mathbb{R}^{\mathrm{d}}} \mathrm{~g}\left(x_{i}-y\right) d \mu(y)\right. \\
> & \left.\quad+\iint_{\mathbb{R}^{\mathrm{d}} \times \mathbb{R}^{\mathrm{d}}} \mathrm{~g}(x-y) d \mu(x) d \mu(y)\right) d \mu^{\otimes N}\left(X_{N}\right) \\
> = & \frac{1}{2}\left(N(N-1) N^{N-2}-2 N N^{N-1}+N N^{N-1}\right) \iint_{\left(\mathbb{R}^{\mathrm{d}}\right)^{2}} \mathrm{~g}(x-y) d \mu(x) d \mu(y) \\
> = & -\frac{1}{2} N^{N-1} \iint_{\left(\mathbb{R}^{\mathrm{d}}\right)^{2}} \mathrm{~g}(x-y) d \mu(x) d \mu(y)
> \end{array}
> $$
>
> It follows that
>
> $$
> \log \mathrm{K}\left(\mathbb{R}^{\mathrm{d}}\right) \geq \frac{\beta}{2 N} \iint_{\left(\mathbb{R}^{\mathrm{d}}\right)^{2}} \mathrm{~g}(x-y) d \mu(x) d \mu(y) .
> $$
>
> If $\mathrm{d} \geq 3, \mathrm{~g} \geq 0$ hence this yields $\log \mathrm{K}\left(\mathbb{R}^{\mathrm{d}}\right) \geq 0$, which implies the desired result. If $\mathrm{d}=2$, this yields $\log \mathrm{K}\left(\mathbb{R}^{2}\right) \geq-\beta N \log N$, which is unsufficient if $\beta$ is not very small. We will improve this below. Step 2: The case of a more general domain. Substep 2.1: setting up the Green function. Let $U$ be a general domain with piecewise $C^{1}$ boundary such that $\mu(U)=\bar{N}$ an integer. We note that the assumption on $U$ implies that $\partial U$ is a bounded set.
>
> Denote $\widehat{U}:=\{x \in U: \operatorname{dist}(x, \partial U) \leq 1\}$ and let $\bar{\mu}$ be defined in $\widehat{U}$ by
>
> $$
> \bar{\mu}(x):= \begin{cases}\mu(x) \exp (-\beta M \mathrm{~h}(x)) & \text { if } \beta \leq 1, \\ 0 & \text { if } \beta>1,\end{cases}
> $$
>
> where h is as in (2.20) and $M>0$ is a constant to be selected below. Below (in Substep 2.3) we will extend the definition of $\bar{\mu}$ to the rest of $U$ in such a way that it remains bounded, that $\mu=\bar{\mu}$ on $\{x \in U: \operatorname{dist}(x, \partial U)>2\}$, and that $\bar{\mu}(U)=\mu(U)=\bar{N}$.
>
> First we claim that we have
>
> $$
> \begin{aligned}
> \mathrm{F}\left(X_{\bar{N}}, U\right)=\frac{1}{2} \iint_{\triangle^{c}} G_{U}(x, y) d\left(\sum_{i=1}^{\bar{N}} \delta_{x_{i}}-\mu\right)(x) d\left(\sum_{i=1}^{\bar{N}} \delta_{x_{i}}\right. & -\mu)(y) \\
> & +\frac{1}{2} \sum_{i=1}^{\bar{N}} H_{U}\left(x_{i}\right)+\sum_{i=1}^{\bar{N}} \mathrm{~h}\left(x_{i}\right)
> \end{aligned}
> $$
>
> where $G_{U}$ is the Neumann Green kernel of $U$, characterized as the solution of
>
> $$
> \begin{cases}-\Delta G_{U}(x, y)=\mathrm{c}_{\mathrm{d}}\left(\delta_{y}(x)-\frac{1}{\bar{\mu}(U)} \bar{\mu}\right) & \text { in } U, \\ -\frac{\partial G_{U}}{\partial \nu}=0 & \text { on } \partial U,\end{cases}
> $$
>
> and
>
> $$
> H_{U}(x):=\lim _{y \rightarrow x} G_{U}(x, y)-\mathrm{g}(x-y) .
> $$
>
> We check that $G_{U}$ and thus $H_{U}$ exist and are well-defined up to an additive constants. First, under our assumptions we claim that $v=\mathrm{g} *\left(\delta_{y}-\frac{1}{\bar{\mu}(U)} \bar{\mu}\right)$ is well-defined. Indeed, in dimension $\mathrm{d} \geq 3$ the convolution of g with $\bar{\mu}$ is well-defined (since $\bar{\mu} \in \cap_{p} L^{p}$ ) and is in $L^{p}$ by the Hardy-Littlewood Sobolev inequality. In dimension $\mathrm{d}=2$ we need that $\int_{U} \mathrm{~g}(x-z) d \bar{\mu}(z)<\infty$. If $U$ is bounded then this is immediate from the boundedness of $\mu$ and $\bar{\mu}$. If $U$ is unbounded, since $\bar{\mu}$ and $\mu$ differ only near $\partial U$ which is bounded, it follows from (1.13). Secondly, we may solve for $w=G_{U}-v$ which satisfies
>
> $$
> \begin{cases}-\Delta w=0 & \text { in } U \\ \frac{\partial w}{\partial \nu}=-\frac{\partial v}{\partial \nu} & \text { on } \partial U\end{cases}
> $$
>
> which can be done variationally since $\partial U$ is bounded. We may now observe that $u:=\int_{U} G_{U}(x, y) d f(y)$ is solution to
>
> $$
> \begin{cases}-\Delta u=\mathrm{c}_{\mathrm{d}}\left(f-\frac{\bar{\mu}}{\bar{\mu}(U)} \int_{U} f\right) & \text { in } U \\ \frac{\partial u}{\partial \nu}=0 & \text { on } \partial U .\end{cases}
> $$
>
> The function $u$ of (2.22) is thus equal to $\int_{U} G_{U}(x, y) d\left(\sum_{i=1}^{\bar{N}} \delta_{x_{i}}-\mu\right)(y)$. To obtain the claim (3.17) it then suffices to integrate by parts from the formula (2.21) similarly as in (2.18). Substep 2.2: lower bound. Starting from (2.33) we have in both cases $\beta \geq 1$ or $\beta \leq 1$,
>
> $$
> \mathrm{K}(U) \geq \bar{N}^{-\bar{N}} \int_{U^{\bar{N}}} \exp \left(-\beta \mathrm{F}\left(X_{\bar{N}}, U\right)-\sum_{i=1}^{\bar{N}} \log \frac{\bar{\mu}}{\mu}\left(x_{i}\right)\right) d \bar{\mu}^{\otimes \bar{N}}\left(X_{\bar{N}}\right),
> $$
>
> with the convention that $\bar{\mu} \log \bar{\mu}=0$ when $\bar{\mu}=0$. Using Jensen’s inequality, we may then write
>
> $$
> \log \mathrm{K}(U) \geq \frac{1}{\bar{N}^{\bar{N}}} \int_{U^{\bar{N}}}\left(-\beta \mathrm{F}\left(X_{\bar{N}}, U\right)-\sum_{i=1}^{\bar{N}} \log \frac{\bar{\mu}}{\mu}\left(x_{i}\right)\right) d \bar{\mu}^{\otimes \bar{N}}\left(X_{\bar{N}}\right)
> $$
>
> We next insert the result of (3.17) to find
>
> $$
> \begin{aligned}
> & \int_{U^{\bar{N}}}\left(\mathrm{~F}\left(X_{\bar{N}}, U\right)+\frac{1}{\beta} \sum_{i=1}^{\bar{N}} \log \frac{\bar{\mu}}{\mu}\left(x_{i}\right)\right) d \bar{\mu}^{\otimes \bar{N}}\left(X_{\bar{N}}\right) \\
> & =\frac{1}{2} \int_{U^{\bar{N}}}\left(\sum_{i \neq j} G_{U}\left(x_{i}, x_{j}\right)-2 \sum_{i=1}^{\bar{N}} \int_{U} G_{U}\left(x_{i}, y\right) d \mu(y)+\iint_{U^{2}} G_{U} d \mu d \mu\right) d \bar{\mu}^{\otimes \bar{N}}\left(X_{\bar{N}}\right) \\
> & \quad+\int_{U^{\bar{N}}}\left(\frac{1}{2} \sum_{i=1}^{\bar{N}} H_{U}\left(x_{i}\right)+\sum_{i=1}^{\bar{N}} \mathrm{~h}\left(x_{i}\right)+\frac{1}{\beta} \sum_{i=1}^{\bar{N}} \log \frac{\bar{\mu}}{\mu}\left(x_{i}\right)\right) d \bar{\mu}^{\otimes \bar{N}}\left(X_{\bar{N}}\right) \\
> & =\frac{1}{2} \bar{N}(\bar{N}-1) \bar{N}^{\bar{N}-2} \iint_{U^{2}} G_{U}(x, y) d \bar{\mu}(x) d \bar{\mu}(y)-\bar{N}^{\bar{N}} \iint_{U^{2}} G_{U}(x, y) d \bar{\mu}(x) d \mu(y) \\
> & \quad+\frac{1}{2} \bar{N}^{\bar{N}} \iint_{U^{2}} G_{U}(x, y) d \mu(x) d \mu(y)+\frac{1}{2} \bar{N}^{\bar{N}} \int_{U}\left(H_{U}(x)+\frac{2}{\beta} \log \frac{\bar{\mu}}{\mu}(x)+2 \mathrm{~h}(x)\right) d \bar{\mu}(x) \\
> & =\frac{1}{2} \bar{N}^{\bar{N}}\left[\iint_{U^{2}} G_{U}(x, y) d(\mu-\bar{\mu})(x) d(\mu-\bar{\mu})(y)-\frac{1}{\bar{N}} \iint_{U^{2}} G_{U}(x, y) d \bar{\mu} d \bar{\mu}\right. \\
> & \left.\quad+\int_{U}\left(H_{U}+\frac{2}{\beta} \log \frac{\bar{\mu}}{\mu}+2 \mathrm{~h}\right) d \bar{\mu}\right] .
> \end{aligned}
> $$
>
> It follows that
>
> $$
> \begin{gathered}
> \log \mathrm{K}(U) \geq-\beta \frac{1}{2}\left[\iint_{U^{2}} G_{U}(x, y) d(\mu-\bar{\mu})(x) d(\mu-\bar{\mu})(y)-\bar{N}^{-1} \iint_{U^{2}} G_{U}(x, y) d \bar{\mu}(x) d \bar{\mu}(y)\right. \\
> \left.+\int_{U}\left(H_{U}+\frac{2}{\beta} \log \frac{\bar{\mu}}{\mu}+2 \mathrm{~h}\right) d \bar{\mu}\right]
> \end{gathered}
> $$
>
> Substep 2.3: discussion of the three terms and end of the definition of $\bar{\mu}$. We now give an upper bound for the three terms in the right-hand side. We observe that by definition (3.16) bounding $\int\left(2 \log \frac{\bar{\mu}}{\mu}+2 \beta \mathrm{~h}\right) d \bar{\mu}$ involves evaluating $\int \beta \mathrm{g}(r) \exp (-C \beta(\mathrm{~g}(r)-C)) d r$, while bounding $\int|\mu-\bar{\mu}|$ involves evaluating $\int|\exp (-C \beta(\mathrm{~g}(r)-C))-1| d r$, where $r$ is the distance to $\partial U$.
>
> With explicit computations using the expression for g and a change of variables we observe that
>
> $$
> \int_{0}^{1} \beta \mathrm{~g}(r) \exp (-\beta \mathrm{g}(r)) d r \leq C \begin{cases}\min \left(1, \beta^{\frac{1}{\mathrm{~d}-2}}\right) & \text { if } \mathrm{d} \geq 3 \\ \min (1, \beta) & \text { if } \mathrm{d}=2\end{cases}
> $$
>
> and
>
> $$
> \int_{0}^{1}|\exp (-\beta \mathrm{g}(r))-1| d r \leq C \begin{cases}\min \left(1, \beta^{\frac{1}{\mathrm{~d}-2}}\right) & \text { if } \mathrm{d} \geq 3 \\ \min (1, \beta) & \text { if } \mathrm{d}=2\end{cases}
> $$
>
> Thus we find
>
> $$
> \int_{\widehat{U}}|\mu-\bar{\mu}|+\int_{\widehat{U}}\left(\log \frac{\bar{\mu}}{\mu}+\beta \mathbf{h}(x)\right) d \bar{\mu} \leq C \mu(\widehat{U}) \begin{cases}\min \left(1, \beta^{\frac{1}{\mathrm{~d}-2}}\right) & \text { if } \mathrm{d} \geq 3 \\ \min (1, \beta) & \text { if } \mathrm{d}=2\end{cases}
> $$
>
> We next claim that we can distribute $\bar{\mu}-\mu$ in $\{x \in U, \operatorname{dist}(x, \partial U) \leq 2\} \backslash \widehat{U}$ so that
>
> $$
> \iint_{U^{2}} G_{U}(x, y) d(\mu-\bar{\mu})(x) d(\mu-\bar{\mu})(y) \leq C \mu(\widehat{U})
> $$
>
> and
>
> $$
> \int_{U} \log \frac{\bar{\mu}}{\mu} d \bar{\mu} \leq C \mu(\widehat{U}) \begin{cases}\min \left(1, \beta^{\frac{1}{\mathrm{~d}-2}}\right) & \text { if } \mathrm{d} \geq 3 \\ \min (1, \beta) & \text { if } \mathrm{d}=2\end{cases}
> $$
>
> This will allow us to extend $\bar{\mu}-\mu$ by 0 in $\{x \in U, \operatorname{dist}(x, \partial U) \geq 2\}$ in such a way that $\bar{\mu}(U)=\mu(U)$ and $\bar{\mu} \leq C$. This is accomplished by partitioning $\{x \in U, \operatorname{dist}(x, \partial U) \leq 2\}$ into disjoint cells $\mathcal{C}_{i}$ of bounded size, and then design $\bar{\mu}$ in $\mathcal{C}_{i}$ so that $\bar{\mu}$ remains bounded by a constant depending only on $\mathrm{d}, m$ and $\Lambda$, and $\int_{\mathcal{C}_{i}} \mu-\bar{\mu}=0$. We may then solve for $-\Delta u_{i}=\mu-\bar{\mu}$ with zero Neumann data on the boundary of each cell $\mathcal{C}_{i}$. Letting $E=\sum_{i} \mathbf{1}_{\mathcal{C}_{i}} \nabla u_{i}$ we have that $-\operatorname{div} E=\mu-\bar{\mu}$ in $U$ and $E \cdot \nu=0$ on $\partial U$. Then, by $L^{2}$ projection argument as in Lemma 3.4 we find that
>
> $$
> \iint_{U^{2}} G_{U}(x, y) d(\mu-\bar{\mu})(x) d(\mu-\bar{\mu})(y) \leq \int_{U}|E|^{2} \leq \sum_{i} \int_{\mathcal{C}_{i}}\left|\nabla u_{i}\right|^{2},
> $$
>
> and this is bounded by a constant times the number of cells, which is proportional to $|\partial U|$, hence equivalently to $\mu(\widehat{U})$ since $\mu$ is bounded below in $\Sigma$ and $\partial U$ must be included in $\Sigma$ by assumption. This proves (3.24) and (3.25) is bounded by the number of cells times the bound of (3.21).
>
> We then apply Proposition A. 1 of the appendix with the measure $\frac{\bar{\mu}}{\bar{\mu}(U)}$, up to adding a constant to $G_{U}$ (hence subtracting it from $H_{U}$, which has a null total effect in the above right-hand side) we have
>
> $$
> \int_{U} G_{U}(x, y) d x=0
> $$
>
> and
>
> $$
> H_{U}(x) \leq-\bar{N}^{-1} \int_{U} \mathrm{~g}(x-z) d \bar{\mu}(z)+C \max (\mathrm{~g}(\operatorname{dist}(x, \partial U)), 1) .
> $$
>
> We then deduce that in view of (3.16), we have
>
> $$
> H_{U}+\frac{2}{\beta} \log \frac{\bar{\mu}}{\mu}+\mathrm{h} \leq-\bar{N}^{-1} \int_{U} \mathrm{~g}(x-z) d \bar{\mu}(z)+C \max (\mathrm{~g}(\operatorname{dist}(x, \partial U)), 1)-2 M \mathrm{~h}+\mathrm{h} \text { in } \widehat{U} .
> $$
>
> In $U \widehat{U}$, since dist $(x, \partial U) \geq 1$, thanks to (3.27), we have instead
>
> $$
> H_{U}+\mathrm{h} \leq-\bar{N}^{-1} \int_{U} \mathrm{~g}(x-z) d \bar{\mu}(z)+C
> $$
>
> Choosing $M$ so that $2 M-1=C$ with $C$ the same constant as in (3.27), and using (3.25), we deduce that
>
> $$
> \begin{aligned}
> & \int_{U}\left(H_{U}+\frac{2}{\beta} \log \frac{\bar{\mu}}{\mu}+\mathrm{h}\right) d \bar{\mu} \\
> & \quad \leq-\bar{N}^{-1} \iint_{U^{2}} \mathrm{~g}(x-y) d \bar{\mu}(x) d \bar{\mu}(y)+C \bar{N}+C \mu(\widehat{U}) \begin{cases}\frac{1}{\beta} \min \left(1, \beta^{\frac{1}{\mathrm{~d}-2}}\right) & \text { if } \mathrm{d} \geq 3, \\
> \frac{1}{\beta} \min (1, \beta) & \text { if } \mathrm{d}=2 .\end{cases}
> \end{aligned}
> $$
>
> In view of (3.19), we have that $\int_{U} G_{U}(x, y) d \bar{\mu}(y)=c s t$, while $\iint_{U^{2}} G_{U}(x, y) d \bar{\mu}(y) d x=0$ from (3.26), hence $c s t=0$. It follows that
>
> $$
> \iint_{U^{2}} G_{U} d \bar{\mu}(x) d \bar{\mu}(y)=0 .
> $$
>
> Finally
>
> $$
> \bar{N}^{-1} \iint_{U^{2}} \mathrm{~g}(x-y) d \bar{\mu}(x) d \bar{\mu}(y) \geq \begin{cases}0 & \text { if } \mathrm{d} \geq 3, \\ -C \bar{N}(\log R+1) & \text { if } \mathrm{d}=2, U=Q_{R}, \\ -C \bar{N} \log N & \text { otherwise. }\end{cases}
> $$
>
> Inserting this and (3.29), (3.28) and (3.24) into (3.20) and using (3.12) we conclude that, for a constant $C>0$ depending only on $\mathrm{d}, m$, and $\Lambda$,
>
> $$
> \log \mathrm{K}(U) \geq-C \mu(\widehat{U})\left\{\begin{array}{lll}
> \min \left(1, \beta^{\frac{1}{\mathrm{~d}-2}}\right) & \text { if } \mathrm{d} \geq 3, \\
> \min (1, \beta) & \text { if } \mathrm{d}=2
> \end{array}-C \beta \begin{cases}0 & \text { if } \mathrm{d} \geq 3, \\
> \bar{N}(\log R+1) & \text { if } \mathrm{d}=2, U=Q_{R} \\
> \bar{N} \log N & \text { if } \mathrm{d}=2, U \text { unbounded. }\end{cases}\right.
> $$
>
> In the case $\mathrm{d} \geq 3$ this completes the proof. We next treat the case of a cube in $\mathrm{d}=2$ by a superadditivity argument. Substep 2.4: the superadditivity argument. Let us now partition $U=Q_{R}$ into $p$ hyperrectangles in $\mathcal{Q}_{r}$ with $r=\max \left(1, \beta^{-\frac{1}{2}}\right)$. Note that this scale is roughly equal to $\rho_{\beta}$, the minimal lengthscale at temperature $\beta$, see (1.15). For each hyperrectangle, we have from (3.30) a $\log \mathrm{K}$ bounded below by $-C r^{\mathrm{d}-1} \min (1, \beta)-C \beta r^{\mathrm{d}}(1+\log r)$.
>
> Using (3.8) and Stirling’s formula (the $\log \left(N!N^{-N}\right)$ cancels with $\sum_{i} \log \left(N_{i}!N_{i}^{-N_{i}}\right)$ up to order $\log N$ ) and since $p=O(\beta \bar{N})$ we thus get
>
> $$
> \begin{aligned}
> \log \mathrm{K}(U) & \geq-C p \log r^{\mathrm{d}}-C p+p\left(-C \min (1, \beta) r^{\mathrm{d}-1}-C \beta r^{\mathrm{d}}(1+\log r)\right) \\
> & \geq \begin{cases}-C \bar{N} \beta(1+|\log \beta|) & \text { if } \beta \leq 1 \\
> -C \beta \bar{N} & \text { if } \beta>1 .\end{cases}
> \end{aligned}
> $$
>
> In view of (1.14), we thus conclude as desired that
>
> $$
> \log \mathrm{K}(U) \geq-C \beta \chi(\beta) \bar{N} .
> $$
>
> This completes the proof in the case $\mathrm{d}=2$ and $U$ is a cube. We can check that the same argument works as well for other nondegenerate Lipschitz cells. Step 3: the case of general $U$. We split $\Sigma \cap U$ (which is a set which a Lipschitz boundary) into nondegenerate cells $Q_{i}$ of size $\min \left(1, \beta^{-\frac{1}{2}}\right)$ with $\mu\left(Q_{i}\right)$ integer. The same superadditivity argument as in the last step provides the bound
>
> $$
> \log \mathrm{K}(\Sigma \cap U) \geq-C \beta \chi(\beta) \mu(\Sigma \cap U) \geq-C \beta \chi(\beta) \bar{N} .
> $$
>
> On the other hand we may insert (3.11) into (3.30) to get $\log \mathrm{K}\left(\Sigma^{c} \cap U\right) \geq-C \beta \bar{N}$. Another application of the superadditivity (3.8) relative to $\Sigma \cap U$ and $\Sigma^{c} \cap U$ concludes the proof of (3.13). $\square$



Thanks to the a priori bounds (3.10) and (3.13), we deduce a first control on the exponential moments of the energy. (In the rest of the paper, we highlight when needed the dependence in $\beta$ of the partition functions, as a superscript.)

**Corollary 3.9**. Assume $U$ and $\mu$ are as in Proposition 3.8, and $\mu(U)=\bar{N}$. There exists a constant $C>0$ depending only on $\mathrm{d}, m, \Lambda$ and the constants in (3.11) and (3.12) such that

$$
\log \mathbb{E}_{\mathrm{Q}(U)}\left(\exp \left(\frac{\beta}{2} \mathrm{~F}\left(X_{\bar{N}}, U\right)\right)\right) \leq \log \frac{\mathrm{K}^{\beta / 2}(U)}{\mathrm{K}^{\beta}(U)} \leq C \beta \chi(\beta) \bar{N}+C|\partial U| \min \left(\beta^{\frac{1}{\mathrm{~d}-2}}, 1\right) .
$$

## 4. Comparison of Neumann and Dirichlet problems by screening

The screening procedure first introduced in \[SS1\] using ideas of \[ACO\] consists in taking a configuration $X_{n}$ in a set whose energy H or G is known and modifying it near the boundary of the set to produce some configurations $Y_{\mathrm{n}}$ with a corrected number of points for which the energy F is controlled by $\mathrm{H}\left(X_{n}\right)$ plus a small, well quantified, error. It has been improved over the years, and we here provide for the first time a result with optimal errors. An informal description of the method as well as the proof of the following main result, are postponed to Appendix C.

In the following result, two lengthscales $\ell$ and $\widetilde{\ell}$ will appear, $\widetilde{\ell}$ represents the distance over which one needs to look for a good contour by a mean value argument, then $\ell$ represents the distance needed to screen the configuration away from that good contour. The screening will only be possible if that distance is large enough compared to the boundary energy. In other words, only configurations with well controlled boundary energy are "screenable".

For any given configuration, the set $\mathcal{O}$ (like "old") represents the interior set in which the configuration and the associated field are left unchanged, while in the complement denoted $\mathcal{N}$ (like "new"), the configuration is discarded and replaced by an arbitrary configuration with the correct number of points. Because we are dealing with statistical mechanics, we need not only to construct one screened configuration, but a whole family of them in order to retrieve a sufficient volume of configurations. A new feature here is to sample the new points of the screened configuration according to a Coulomb Gibbs measure in the set $\mathcal{N}$ (this done in Proposition 4.2).

By abuse of notation we will also write $Q_{R+t}$ to denote the $t$-neighborhood of $Q_{R}$ if $t \geq 0$, and the set $\left\{x \in Q_{R}, \operatorname{dist}\left(x, \partial Q_{R}\right) \geq|t|\right\}$ if $t \leq 0$.

We have to perform two variants of the screening: an "outer screening" when $\Omega=Q_{R}$ and an "inner screening" when $\Omega=U \backslash Q_{R}$. Both are entirely parallel. The main result is the following

**Proposition 4.1** (Screening). Assume $U$ is either $\mathbb{R}^{\mathrm{d}}$ or a finite disjoint union of hyperrectangles with parallel sides belonging to $\mathcal{Q}_{R}$ for some $R \geq \max \left(1, \beta^{-\frac{1}{\mathrm{~d}}}\right)$ all included in $\Sigma$, or the complement of such a set. Assume $\mu$ is a density satisfying $0<m \leq \mu \leq \Lambda$ in $\Omega=Q_{R} \cap U$ (outer case), resp. $\Omega=U \backslash Q_{R}$ (inner case) where $Q_{R}$ is a hyperrectangle of sidelengths in $[R, 2 R]$ with sides parallel to those of $U$, and such that $\mu(\Omega)=\mathrm{n}$, an integer. There exists $C>5$ depending only on $\mathrm{d}, m$ and $\Lambda$ such that the following holds. Let $\ell$ and $\widetilde{\ell}$ be such that $R \geq \tilde{\ell} \geq \ell \geq C$ and in the inner case also assume $Q_{R} \cap U \subseteq\{x \in U, \operatorname{dist}(x, \partial \Sigma \cap U) \geq \tilde{\ell}\}$.

Let $X_{n}$ be a configuration of points in $\Omega$ and let $u$ solve

$$
\begin{cases}-\Delta u=\mathrm{c}_{\mathrm{d}}\left(\sum_{i=1}^{n} \delta_{x_{i}}-\mu\right) & \text { in } \Omega \\ \frac{\partial u}{\partial \nu}=0 & \text { on } \partial U \cap \Omega .\end{cases}
$$

We denote if $\Omega=Q_{R} \cap U$

$$
S\left(X_{n}\right)=\int_{\left(Q_{R-\tilde{\ell}} \mid Q_{R-2 \tilde{\ell}}\right) \cap U}\left|\nabla u_{\widetilde{\mathfrak{r}}}\right|^{2} \quad S^{\prime}\left(X_{n}\right)=\sup _{x} \int_{\left(Q_{R-\tilde{\ell}} \backslash Q_{R-2 \tilde{\ell}}\right) \cap \square_{\tilde{\ell}}(x) \cap U}\left|\nabla u_{\widetilde{\mathfrak{r}}}\right|^{2},
$$

respectively if $\Omega=U \backslash Q_{R}$,

$$
S\left(X_{n}\right)=\int_{\left(Q_{R+2 \tilde{\ell}} \mid Q_{R+\tilde{\ell}}\right) \cap U}\left|\nabla u_{\widetilde{\mathfrak{r}}}\right|^{2} \quad S^{\prime}\left(X_{n}\right)=\sup _{x} \int_{\left(\left(Q_{R+2 \tilde{\ell}} \mid Q_{R+\tilde{\ell}}\right) \cap \square_{\tilde{\ell}}(x)\right) \cap U}\left|\nabla u_{\widetilde{\mathfrak{r}}}\right|^{2},
$$

where $\widetilde{\mathrm{r}}$ is defined as in (2.25). Assume the screenability condition

$$
\ell^{\mathrm{d}+1}>C \min \left(S^{\prime}\left(X_{n}\right), \frac{S\left(X_{n}\right)}{\tilde{\ell}}\right) .
$$

There exists a $T \in[\widetilde{\ell}, 2 \widetilde{\ell}]$, a set $\mathcal{O}$ such that $Q_{R-T-1} \cap U \subseteq \mathcal{O} \subseteq Q_{R-T+1} \cap U$ (resp. $U \backslash Q_{R-T+1} \subseteq \mathcal{O} \subseteq U \backslash Q_{R-T-1}$ ), a subset $I_{\partial} \subseteq\{1, \ldots, n\}$ and a positive measure $\widetilde{\mu}$ in $\mathcal{N}:=$ $\Omega \backslash \mathcal{O}$ (all depending on $X_{n}$ ) such that the following holds:

- -  $n_{\mathcal{O}}$ being the number of points of $X_{n}$ such that $B\left(x_{i}, \widetilde{\mathrm{r}}_{i}\right)$ intersects $\mathcal{O}$, we have

  

$$
\begin{gathered}
\widetilde{\mu}(\mathcal{N})=\mathrm{n}-n_{\mathcal{O}}, \quad|\mu(\mathcal{N})-\widetilde{\mu}(\mathcal{N})| \leq C\left(R^{\mathrm{d}-1}+\frac{S\left(X_{n}\right)}{\widetilde{\ell}}\right) \\
\|\mu-\widetilde{\mu}\|_{L^{\infty}(\mathcal{N})} \leq \frac{m}{2}, \quad \int_{\mathcal{N}}(\widetilde{\mu}-\mu)^{2} \leq C \frac{S\left(X_{n}\right)}{\ell \widetilde{\ell}}
\end{gathered}
$$

- -  we have $\# I_{\partial} \leq C \frac{S\left(X_{n}\right)}{\widehat{\ell}}$

- -  for any configuration $Z_{\mathrm{n}-n_{\mathcal{O}}}$ of $\mathrm{n}-n_{\mathcal{O}}$ points in $\mathcal{N}$, the configuration $Y_{\mathrm{n}}$ in $\Omega$ made by the union of the points $x_{i}$ of $X_{n}$ such that $B\left(x_{i}, \widetilde{r}_{i}\right)$ intersects $\mathcal{O}$ and the points $z_{i}$ of $Z_{\mathrm{n}-n_{\mathcal{O}}}$ satisfies

  

$$
\begin{aligned}
\mathrm{F}\left(Y_{\mathrm{n}}, \Omega\right) \leq & \mathrm{H}_{U}\left(X_{n}, \Omega\right) \\
& +C\left(\frac{\ell S\left(X_{n}\right)}{\widetilde{\ell}}+R^{\mathrm{d}-1} \widetilde{\ell}+\mathrm{F}\left(Z_{\mathrm{n}-n_{\mathcal{O}}}, \widetilde{\mu}, \mathcal{N}\right)+|\mathrm{n}-n|+\sum_{(i, j) \in J} \mathrm{~g}\left(x_{i}-z_{j}\right)\right)
\end{aligned}
$$

  where the index set $J=J\left(X_{n}\right)$ in the sum is given by

  

$$
J:=\left\{(i, j) \in I_{\partial} \times\left\{1, \ldots, \mathrm{n}-n_{\mathcal{O}}\right\}:\left|x_{i}-z_{j}\right| \leq \widetilde{r}_{i}\right\} .
$$

Once this result is established one may tune the parameters $\ell, \widetilde{\ell}$ to obtain the best results. For instance, at the beginning we may only know that $\int_{Q_{R}}\left|\nabla u_{\mathrm{r}}\right|^{2}$ is bounded by $O\left(R^{\mathrm{d}}\right)$, we then bound $S\left(X_{n}\right)$ and $S^{\prime}\left(X_{n}\right)$ by $O\left(R^{\mathrm{d}}\right)$, optimize the right-hand side of (4.7) and choose $\ell \leq \tilde{\ell}$ satisfying the constraints and obtain

$$
\mathrm{F}\left(Y_{\mathrm{n}}, \Omega\right) \leq \mathrm{H}_{U}\left(X_{n}, \Omega\right)+C\left(R^{\mathrm{d}-\sigma}+|n-\mathrm{n}|\right),
$$

for some $\sigma>0$, i.e. we get an error which is smaller than the order of the energy. The error $|n-\mathrm{n}|$ can be controlled via the energy on a slightly larger domain, and shown to be negligible as well.

At the end of the bootstrap argument, we will know that the energy and points are well distributed down to say, scale $C$. This means that we then know that (for good configurations) $S^{\prime}\left(X_{n}\right)$ is controlled by $\widetilde{\ell}^{\mathrm{d}}$ and $S\left(X_{n}\right)$ by $R^{\mathrm{d}-1} \widetilde{\ell}$. The condition (4.4) is then automatically satisfied and we can thus take $\ell=C, \widetilde{\ell}=C$, and we may also control $n-\mathrm{n}$ by $O\left(R^{\mathrm{d}-1}\right)$ to obtain a bound

$$
\mathrm{F}\left(Y_{\mathrm{n}}, \Omega\right) \leq \mathrm{H}_{U}\left(X_{n}, \Omega\right)+C R^{\mathrm{d}-1}
$$

i.e. with an error only proportional to the surface, the best one can hope to achieve by this approach.

The above proposition is sufficient when studying energy minimizers, but when studying Gibbs measures, we actually need to show that given a set of configurations with well-controlled energy, we may screen them and sample new points in $\mathcal{N}$ to obtain a set with large enough volume in which (4.7) holds. This is possible and yields comparison of partition functions (reduced to screenable configurations) as stated in the following.

**Proposition 4.2**. With the same assumptions and notation as in the previous proposition. Assume in addition that $\widetilde{\ell} \geq \beta^{-\frac{1}{2}}$ if $\mathrm{d}=2$. Let us define the set $\mathcal{D}_{s, z}$ to be

$$
\mathcal{D}_{s, z}=\left\{X_{n} \in \Omega^{n}, S\left(X_{n}\right) \leq s \text { and } S^{\prime}\left(X_{n}\right) \leq z\right\}
$$

where $S, S^{\prime}$ are as in (4.2), resp. (4.3). For any number $s$ such that

$$
\ell^{\mathrm{d}+1}>C \min \left(\frac{s}{\tilde{\ell}}, z\right),
$$

and

$$
s<c \tilde{\ell}^{2} R^{\mathrm{d}-1}
$$

for some $c>0$ small enough (depending only on $\mathrm{d}, m, \Lambda$ ), there exists $\alpha, \alpha^{\prime}$ satisfying

$$
\left|\frac{\alpha^{\prime}}{\alpha}-1\right| \leq C\left(\frac{1}{\tilde{\ell}}+\frac{s}{\widetilde{\ell}^{2} R^{\mathrm{d}-1}}\right), \quad \frac{1}{C} \widetilde{\ell} R^{\mathrm{d}-1} \leq \alpha \leq C \tilde{\ell} R^{\mathrm{d}-1}
$$

such that letting

$$
\varepsilon_{e}:=C\left(\frac{s \ell}{\tilde{\ell}}+R^{\mathrm{d}-1} \tilde{\ell} \chi(\beta)+|n-\mathrm{n}|\right)
$$

and

$$
\varepsilon_{v}:=C \frac{s}{\ell \widetilde{\ell}}+\alpha-\alpha^{\prime}+(\mathrm{n}-n-\alpha) \log \frac{\alpha}{\alpha^{\prime}}-\left(\alpha+n-\mathrm{n}+\frac{1}{2}\right) \log \left(1+\frac{n-\mathrm{n}}{\alpha}\right)+\frac{1}{2} \log \frac{n}{\mathrm{n}}
$$

we have

$$
n^{-n} \int_{\mathcal{D}_{s, z}} \exp \left(-\beta \mathbf{H}_{U}\left(X_{n}, \Omega\right)\right) d \mu^{\otimes n}\left(X_{n}\right) \leq C \mathrm{~K}(\Omega) \exp \left(\beta \varepsilon_{e}+\varepsilon_{v}\right) .
$$

Here the quantity $\varepsilon_{e}$ corresponds to the energy error while $\varepsilon_{v}$ corresponds to the volume error. We want the volume errors to be bounded by $O(\beta)$ times the volume, which is more difficult to obtain when $\beta$ is small.

> [!proof]- Proof
> For each $X_{n} \in \mathcal{D}_{s, z}$ with $s, z$ satisfying (4.10), the screening construction of Proposition 4.1 can be applied, providing a number $n_{\mathcal{O}}\left(X_{n}\right)$ and a set $\mathcal{O}\left(X_{n}\right)$ (we emphasize here for a moment their dependence on $X_{n}$ ). When screening we delete $n-n_{\mathcal{O}}$ points in the configuration, those that fell outside of $\mathcal{O}$, there are $\binom{n}{n_{\mathcal{O}}}$ ways of choosing the indices of the points that get deleted. In terms of volume of configurations, this loses at most $\mu(\mathcal{N})^{n-n_{\mathcal{O}}}$ volume. In addition we glue each $\left.X_{n}\right|_{\mathcal{O}}$ with $\mathrm{n}-n_{\mathcal{O}}$ points of $Z_{\mathrm{n}-n_{\mathcal{O}}}=\left(z_{1}, \ldots, z_{\mathrm{n}-n_{\mathcal{O}}}\right)$, there are $\binom{\mathrm{n}}{n_{\mathcal{O}}}$ ways of choosing the indices for the gluing, resulting in configurations $Y_{\mathrm{n}}$ in $\Omega^{n}$ satisfying (4.7). We integrate the choices of ( $z_{1}, \ldots, z_{\mathrm{n}-n_{\mathcal{O}}}$ ) with respect to the measure $\mu$ restricted to $\mathcal{N}$. We deduce that
>
> $$
> \begin{aligned}
> & \int_{\Omega^{\mathrm{n}}} \exp \left(-\beta \mathrm{F}\left(Y_{\mathrm{n}}, \Omega\right)\right) d \mu^{\otimes \mathrm{n}}\left(Y_{\mathrm{n}}\right) \\
> & \quad \geq \int_{\mathcal{D}_{s, z}} \int_{\mathcal{N}\left(X_{n}\right)^{\mathrm{n}-n_{\mathcal{O}}}} \exp \left[-\beta \mathrm{H}_{U}\left(X_{n}, \Omega\right)-C \beta\left(\frac{s \ell}{\widetilde{\ell}}+R^{\mathrm{d}-1} \widetilde{\ell}+\mathrm{F}\left(Z_{\mathrm{n}-n_{\mathcal{O}}}, \widetilde{\mu}\left(X_{n}\right), \mathcal{N}\left(X_{n}\right)\right)\right.\right. \\
> & \left.\left.\quad+|\mathrm{n}-n|+\sum_{(i, j) \in J} \mathrm{~g}\left(x_{i}-z_{j}\right)\right)\right] \\
> & \quad \times\left.\frac{\left(\mathrm{n}_{\mathcal{O}}\right)}{\binom{n}{n_{\mathcal{O}}}} \frac{1}{\mu(\mathcal{N})^{n-n_{\mathcal{O}}}} d \mu\right|_{\mathcal{N}} ^{\otimes\left(\mathrm{n}-n_{\mathcal{O}}\right)}\left(Z_{\mathrm{n}-n_{\mathcal{O}}}\right) d \mu^{\otimes n}\left(X_{n}\right) .
> \end{aligned}
> $$
>
> Below we will show that, for each $X_{n} \in \mathcal{D}_{s, z}$, we have
>
> $$
> \begin{aligned}
> \int_{\mathcal{N}^{\mathrm{n}-n_{\mathcal{O}}}} \exp \left(-C \beta\left(\mathrm{~F}\left(Z_{\mathrm{n}-n_{\mathcal{O}}}, \widetilde{\mu}, \mathcal{N}\right)\right.\right. & \left.\left.+\sum_{(i, j) \in J} \mathrm{~g}\left(x_{i}-z_{j}\right)\right)\right)\left.d \mu\right|_{\mathcal{N}} ^{\otimes\left(\mathrm{n}-n_{\mathcal{O}}\right)}\left(Z_{\mathrm{n}-n_{\mathcal{O}}}\right) \\
> & \geq\left(\mathrm{n}-n_{\mathcal{O}}\right)^{\mathrm{n}-n_{\mathcal{O}}} \exp \left(\int_{\mathcal{N}} \widetilde{\mu} \log \frac{\mu}{\widetilde{\mu}}-C \beta \chi(\beta) R^{\mathrm{d}-1} \widetilde{\ell}\right) .
> \end{aligned}
> $$
>
> Before giving the proof of (4.17), we use it to obtain the proposition. Thanks to (4.6), (4.11) and (4.5) we have $\left|\frac{\mu}{\mu}-1\right|<\frac{1}{2}$ if $c$ is chosen small enough and thus by Taylor expansion
>
> $$
> \int_{\mathcal{N}} \widetilde{\mu} \log \frac{\mu}{\widetilde{\mu}}=\int_{\mathcal{N}} \mu-\widetilde{\mu}+O\left(\int_{\mathcal{N}} \frac{|\mu-\widetilde{\mu}|^{2}}{\widetilde{\mu}}\right)=\mu(\mathcal{N})-\widetilde{\mu}(\mathcal{N})+O\left(\frac{s}{\ell \widetilde{\ell}}\right) .
> $$
>
> By Stirling’s formula,
>
> $$
> \begin{aligned}
> & \log \left(\frac{\mathrm{n}!\left(n-n_{\mathcal{O}}\right)!}{n!\left(\mathrm{n}-n_{\mathcal{O}}\right)!} \frac{\left(\mathrm{n}-n_{\mathcal{O}}\right)^{\mathrm{n}-n_{\mathcal{O}}}}{\mu(\mathcal{N})^{n-n_{\mathcal{O}}}}\right) \\
> & \quad \geq \mathrm{n} \log \mathrm{n}-n \log n+\left(n-n_{\mathcal{O}}\right) \log \frac{n-n_{\mathcal{O}}}{\mu(\mathcal{N})}+\frac{1}{2} \log \frac{\mathrm{n}\left(n-n_{\mathcal{O}}\right)}{n\left(\mathrm{n}-n_{\mathcal{O}}\right)}-C .
> \end{aligned}
> $$
>
> Combining (4.17)-(4.19) and inserting into (4.16), we obtain, for a constant $C$ depending only on $\mathrm{d}, m$ and $\Lambda$,
>
> $$
> \begin{aligned}
> & \int_{\Omega^{\mathrm{n}}} \exp \left(-\beta \mathrm{F}\left(Y_{\mathrm{n}}, \Omega\right)\right) d \mu^{\otimes \mathrm{n}}\left(Y_{\mathrm{n}}\right) \\
> & \quad \geq \exp \left(-C \beta\left(\frac{s \ell}{\tilde{\ell}}+R^{\mathrm{d}-1} \tilde{\ell} \chi(\beta)+|\mathrm{n}-n|\right)-C \frac{s}{\tilde{\ell} \tilde{\ell}}\right) \\
> & \quad \quad \times \int_{\mathcal{D}_{s, z}}\left[\exp \left(-\beta \mathrm{H}_{U}\left(X_{n}, \Omega\right)+\mathrm{n} \log \mathrm{n}-n \log n+\mu(\mathcal{N})-\widetilde{\mu}(\mathcal{N})\right)\right. \\
> & \left.\quad \quad \times \exp \left(\left(n-n_{\mathcal{O}}\right) \log \frac{n-n_{\mathcal{O}}}{\mu(\mathcal{N})}+\frac{1}{2} \log \frac{\mathrm{n}\left(n-n_{\mathcal{O}}\right)}{n\left(\mathrm{n}-n_{\mathcal{O}}\right)}-C\right)\right] d \mu^{\otimes n}\left(X_{n}\right)
> \end{aligned}
> $$
>
> We may next use a mean-value argument to obtain, for some configuration $X_{n}^{0} \in \Omega^{n}$,
>
> $$
> \begin{aligned}
> & \int_{\Omega^{\mathrm{n}}} \exp \left(-\beta \mathrm{F}\left(Y_{\mathrm{n}}, \Omega\right)\right) d \mu^{\otimes \mathrm{n}}\left(Y_{\mathrm{n}}\right) \\
> & \quad \geq \exp \left[\mathrm{n} \log \mathrm{n}-n \log n+\mu\left(\mathcal{N}\left(X_{n}^{0}\right)\right)-\widetilde{\mu}\left(\mathcal{N}\left(X_{n}^{0}\right)\right)+\left(n-n_{\mathcal{O}}\left(X_{n}^{0}\right)\right) \log \frac{n-n_{\mathcal{O}}\left(X_{n}^{0}\right)}{\mu\left(\mathcal{N}\left(X_{n}^{0}\right)\right)}\right. \\
> & \left.\quad \quad+\frac{1}{2} \log \frac{\mathrm{n}\left(n-n_{\mathcal{O}}\left(X_{n}^{0}\right)\right)}{n\left(\mathrm{n}-n_{\mathcal{O}}\left(X_{n}^{0}\right)\right)}-C-C \beta\left(\frac{s \ell}{\tilde{\ell}}+R^{\mathrm{d}-1} \widetilde{\ell} \chi(\beta)+|\mathrm{n}-n|\right)-\frac{C s}{\ell \widetilde{\ell}}\right] \\
> & \quad \quad \times \int_{\mathcal{D}_{s, z}} \exp \left(-\beta \mathbf{H}_{U}\left(X_{n}, \Omega\right)\right) d \mu^{\otimes n}\left(X_{n}\right)
> \end{aligned}
> $$
>
> Letting then $\alpha=\widetilde{\mu}\left(\mathcal{N}\left(X_{n}^{0}\right)\right)$ and $\alpha^{\prime}=\mu\left(\mathcal{N}\left(X_{n}^{0}\right)\right)$, we have in view of (4.5) that (4.12) holds and we may rewrite the second exponential term as
>
> $$
> \exp \left(\mathrm{n} \log \mathrm{n}-n \log n+\alpha^{\prime}-\alpha+(n-\mathrm{n}+\alpha) \log \frac{n-\mathrm{n}+\alpha}{\alpha^{\prime}}+\frac{1}{2} \log \frac{\mathrm{n}(n-\mathrm{n}+\alpha)}{n \alpha}\right) .
> $$
>
> Rearranging terms we obtain the proposition. It remains to prove (4.17). Applying Jensen’s inequality, we find
>
> $$
> \begin{array}{r}
> \left.\int_{\mathcal{N}^{\mathrm{n}-n_{\mathcal{O}}}} \exp \left(-C \beta\left(\mathrm{~F}\left(Z_{\mathrm{n}-n_{\mathcal{O}}}, \widetilde{\mu}, \mathcal{N}\right)+\sum_{(i, j) \in J} \mathrm{~g}\left(x_{i}-z_{j}\right)\right)\right) d \mu\right|_{\mathcal{N}} ^{\otimes\left(\mathrm{n}-n_{\mathcal{O}}\right)}\left(Z_{\mathrm{n}-n_{\mathcal{O}}}\right) \\
> =\int_{\mathcal{N}^{\mathrm{n}-n_{\mathcal{O}}}} \exp \left[-C \beta\left(\mathrm{~F}\left(Z_{\mathrm{n}-n_{\mathcal{O}}}, \widetilde{\mu}, \mathcal{N}\right)+\sum_{(i, j) \in J} \mathrm{~g}\left(x_{i}-z_{j}\right)\right)+\sum_{i=1}^{\mathrm{n}-n_{\mathcal{O}}} \log \frac{\mu}{\widetilde{\mu}}\left(z_{i}\right)\right] d \widetilde{\mu}^{\otimes\left(\mathrm{n}-n_{\mathcal{O}}\right)}\left(Z_{\mathrm{n}-n_{\mathcal{O}}}\right) \\
> \geq \widetilde{\mu}(\mathcal{N})^{\mathrm{n}-n_{\mathcal{O}}} \exp \left[\widetilde { \mu } ( \mathcal { N } ) ^ { n _ { \mathcal { O } } - \mathrm { n } } \int _ { \mathcal { N } ^ { \mathrm { n } - n _ { \mathcal { O } } } } \left(-C \beta\left(\mathrm{~F}\left(Z_{\mathrm{n}-n_{\mathcal{O}}}, \widetilde{\mu}, \mathcal{N}\right)+\sum_{(i, j) \in J} \mathrm{~g}\left(x_{i}-z_{j}\right)\right)\right.\right. \\
> \left.\left.+\sum_{i=1}^{\mathrm{n}-n_{\mathcal{O}}} \log \frac{\mu}{\widetilde{\mu}}\left(z_{i}\right)\right) d \widetilde{\mu}^{\otimes\left(\mathrm{n}-n_{\mathcal{O}}\right)}\left(Z_{\mathrm{n}-n_{\mathcal{O}}}\right)\right]
> \end{array}
> $$
>
> where we recall that $\widetilde{\mu}(\mathcal{N})=\mathrm{n}-n_{\mathcal{O}}$. We then use the same proof as that of Proposition 3.8. The term $\sum_{(i, j) \in J} \mathrm{~g}\left(x_{i}-z_{j}\right)$ adds a contribution
>
> $$
> -C \beta\left(\mathrm{n}-n_{\mathcal{O}}\right)^{\mathrm{n}-n_{\mathcal{O}}} \sum_{i \in I_{\partial}} \int_{\left|z-x_{i}\right| \leq \widehat{r}_{i}} \mathrm{~g}\left(x_{i}-z\right) d \widetilde{\mu}(z) \geq-C \beta\left(\mathrm{n}-n_{\mathcal{O}}\right)^{\mathrm{n}-n_{\mathcal{O}}} \# I_{\partial}
> $$
>
> and, by $\# I_{\partial} \leq C s / \tilde{\ell}$ and (4.11), we conclude that
>
> $$
> \begin{aligned}
> & \left.\int_{\mathcal{N}^{\mathrm{n}-n_{\mathcal{O}}}} \exp \left(-C \beta\left(\mathrm{~F}\left(Z_{\mathrm{n}-n_{\mathcal{O}}}, \widetilde{\mu}, \mathcal{N}\right)+\sum_{(i, j) \in J} \mathrm{~g}\left(x_{i}-z_{j}\right)\right)\right) d \mu\right|_{\mathcal{N}} ^{\otimes\left(\mathrm{n}-n_{\mathcal{O}}\right)}\left(Z_{\mathrm{n}-n_{\mathcal{O}}}\right) \\
> & \quad \geq\left(\mathrm{n}-n_{\mathcal{O}}\right)^{\mathrm{n}-n_{\mathcal{O}}} \exp \left(\int_{\mathcal{N}} \widetilde{\mu} \log \frac{\mu}{\widetilde{\mu}}-C \beta R^{\mathrm{d}-1} \widetilde{\ell}\left(1+(\log R) \mathbf{1}_{\mathrm{d}=2}\right)\right)
> \end{aligned}
> $$
>
> In the case $\mathrm{d}=2$, in view of the fact that $\tilde{\ell} \geq \beta^{-\frac{1}{2}}$, we see from its construction (in Appendix C) that $\mathcal{N}$ can be partitioned into disjoint nondegenerate cells of size $\max \left(1, \beta^{-\frac{1}{2}}\right)$ in which $\widetilde{\mu}$ integrates to an integer. Using superadditivity as in the proof of Proposition 3.8, we conclude that (4.17) holds. $\square$



**Corollary 4.3**. With the same assumptions and notation as in the previous proposition, there exists $C>0$ depending only on $\mathrm{d}, m, \Lambda$ such that the following holds. Let

$$
\mathcal{B}_{n}=\left\{X_{n} \in \Omega^{n}, \sup _{x} \int_{\left\{(\partial \Omega)_{-2 \tilde{\ell}} \cap \square_{L}(x)\right.}\left|\nabla u_{\widetilde{\mathbf{r}}}\right|^{2} \leq \chi(\beta) M L^{\mathrm{d}}\right\}
$$

where $(\partial \Omega)_{-2 \widetilde{\ell}}$ denotes $Q_{R-\tilde{\ell}} \backslash Q_{R-2 \tilde{\ell}} \cap U$ if $\Omega=Q_{R} \cap U$ and $Q_{R+2 \tilde{\ell}} \backslash Q_{R+\tilde{\ell}} \cap U$ if $\Omega=U \backslash Q_{R}$. If

$$
R>L>C M \max \left(1, \beta^{-\frac{1}{2}} \mathbf{1}_{\mathrm{d}=2}\right),
$$

and $\operatorname{dist}\left(Q_{R}, \partial \Sigma \cap U\right) \geq L$, we have

$$
\begin{aligned}
& n^{-n} \int_{\mathcal{B}_{n}} \exp \left(-\beta \mathrm{H}_{U}\left(X_{n}, \Omega\right)\right) d \mu^{\otimes n}\left(X_{n}\right) \\
& \quad \leq C \mathrm{~K}(\Omega) \exp \left(\beta\left(C R^{\mathrm{d}-1} L \chi(\beta) M+|n-\mathrm{n}|\right)+\frac{C M \chi(\beta) R^{\mathrm{d}-1}}{L}\right. \\
& \left.\quad+\alpha-\alpha^{\prime}+(\mathrm{n}-n-\alpha) \log \frac{\alpha}{\alpha^{\prime}}-\left(\alpha+n-\mathrm{n}+\frac{1}{2}\right) \log \left(1+\frac{n-\mathrm{n}}{\alpha}\right)+\frac{1}{2} \log \frac{n}{\mathrm{n}}\right),
\end{aligned}
$$

with $\alpha, \alpha^{\prime}$ satisfying

$$
\left|\frac{\alpha^{\prime}}{\alpha}-1\right| \leq C \frac{\chi(\beta)}{L}, \quad \frac{1}{C} L R^{\mathrm{d}-1} \leq \alpha \leq C L R^{\mathrm{d}-1} .
$$

> [!proof]- Proof
> If $X_{n}$ in $\mathcal{B}_{n}$ then
>
> $$
> S\left(X_{n}\right) \leq \frac{R^{\mathrm{d}-1}}{L^{\mathrm{d}-1}} M \chi(\beta) L^{\mathrm{d}}, \quad S^{\prime}\left(X_{n}\right) \leq M \chi(\beta) L^{\mathrm{d}} .
> $$
>
> using the definition (4.2) or (4.3). We check that setting $\ell=\widetilde{\ell}=L$ and $s=M \frac{R^{\mathrm{d}-1}}{L^{\mathrm{d}-1}} \chi(\beta) L^{\mathrm{d}}$ and $z=M \chi(\beta) L^{\mathrm{d}}$ we have that if (4.20) holds, then up to making the constant larger in (4.20), (4.10) and (4.11) hold and the result follows by applying the result of Proposition 4.2. $\square$



**Remark 4.4**. When summing the contributions over $\Omega$ where $n$ points fall and $U \backslash \Omega$ where $N-n$ points fall, the errors of (4.14) compensate and add up to a well bounded error. More precisely, if $\alpha, \alpha^{\prime}$, respectively $\gamma, \gamma^{\prime}$ satisfy (4.12) then for every $n$ we have

$$
\begin{array}{r}
\alpha-\alpha^{\prime}+(\mathrm{n}-n-\alpha) \log \frac{\alpha}{\alpha^{\prime}}-\left(\alpha+n-\mathrm{n}+\frac{1}{2}\right) \log \left(1+\frac{n-\mathrm{n}}{\alpha}\right)+\frac{1}{2} \log \frac{n}{\mathrm{n}} \\
+\gamma^{\prime}-\gamma+(n-\mathrm{n}-\gamma) \log \frac{\gamma}{\gamma^{\prime}}-\left(\gamma+\mathrm{n}-n+\frac{1}{2}\right) \log \left(1+\frac{\mathrm{n}-n}{\gamma}\right)+\frac{1}{2} \log \frac{N-n}{N-\mathrm{n}} \\
\leq C\left(\frac{R^{\mathrm{d}-1}}{\widetilde{\ell}}+\frac{s^{2}}{\widetilde{\ell}^{3} R^{\mathrm{d}-1}}\right)
\end{array}
$$

> [!proof]- Proof
> First we notice that since the expressions arising here originate in Stirling’s formula, they can be restricted to the case of $\alpha+n-\mathrm{n} \geq 1, \gamma+\mathrm{n}-n \geq 1, n \geq 1$ and $N-n \geq 1$ (all the quantities involved are integers).
>
> We then study the expression in the left-hand side of (4.22) as a function of the real variable $n$ (with the above constraints). Differentiating in $n$, we find that it achieves its maximum when
>
> $$
> \begin{aligned}
> \log \frac{\gamma \alpha^{\prime}}{\gamma^{\prime} \alpha}-\log \left(1+\frac{n-\mathrm{n}}{\alpha}\right)+\frac{1}{2(\alpha+n-\mathrm{n})}+\log \left(1+\frac{\mathrm{n}-n}{\gamma}\right) & -\frac{1}{2(\gamma+\mathrm{n}-n)} \\
> & +\frac{1}{2 n}-\frac{1}{2(N-n)}=0 .
> \end{aligned}
> $$
>
> Using $\alpha+n-\mathrm{n} \geq 1, \gamma+\mathrm{n}-n \geq 1, n \geq 1, N-n \geq 1$ and (4.12) we deduce that
>
> $$
> \left|\log \left(1+\frac{\mathrm{n}-n}{\gamma}\right)-\log \left(1+\frac{n-\mathrm{n}}{\alpha}\right)\right| \leq C
> $$
>
> and thus
>
> $$
> \frac{1+\frac{\mathrm{n}-n}{\gamma}}{1+\frac{n-\mathrm{n}}{\alpha}} \text { is bounded above and below }
> $$
>
> and it follows easily in view of (4.12) that $|n-\mathrm{n}| \leq C \tilde{\ell} R^{\mathrm{d}-1}$. To find the maximum of (4.22) it thus suffices to maximize it for such $n$ ’s. But for such $n$ ’s we may check that $\frac{1}{2} \log \left(1+\frac{n-\mathrm{n}}{\alpha}\right)$, $\frac{1}{2} \log \left(1+\frac{\mathrm{n}-n}{\gamma}\right), \log \frac{n}{\mathrm{n}}$ and $\log \frac{N-n}{N-\mathrm{n}}$ are all bounded by a constant depending only on $\mathrm{d}, m, \Lambda$, hence it suffices to obtain a bound for
>
> $$
> \begin{aligned}
> \alpha-\alpha^{\prime}+(\mathrm{n}-n-\alpha) \log & \frac{\alpha}{\alpha^{\prime}}-(\alpha+n-\mathrm{n}) \log \left(1+\frac{n-\mathrm{n}}{\alpha}\right) \\
> & +\gamma^{\prime}-\gamma+(n-\mathrm{n}-\gamma) \log \frac{\gamma}{\gamma^{\prime}}-(\gamma+\mathrm{n}-n) \log \left(1+\frac{\mathrm{n}-n}{\gamma}\right)
> \end{aligned}
> $$
>
> Differentiating in $n$, we find that this expression is maximal exactly for
>
> $$
> 1+\frac{\mathrm{n}-n}{\gamma}=\frac{\gamma^{\prime} \alpha}{\gamma \alpha^{\prime}}\left(1+\frac{n-\mathrm{n}}{\alpha}\right) \Leftrightarrow n=\mathrm{n}+\frac{\frac{\gamma}{\gamma^{\prime}}-\frac{\alpha}{\alpha^{\prime}}}{\frac{1}{\gamma^{\prime}}+\frac{1}{\alpha^{\prime}}}
> $$
>
> Inserting this into (4.23) we find that the expression is then equal to
>
> $$
> \begin{aligned}
> \alpha-\alpha^{\prime}-\alpha \log \frac{\alpha}{\alpha^{\prime}}-\alpha \log \left(1+\frac{n-\mathrm{n}}{\alpha}\right)-\gamma \log \left(1+\frac{\mathrm{n}-n}{\gamma}\right)+(\mathrm{n} & -n) \log \frac{\gamma^{\prime}}{\gamma} \\
> & =O\left(\frac{R^{\mathrm{d}-1}}{\widetilde{\ell}}+\frac{s^{2}}{\widetilde{\ell}^{3} R^{\mathrm{d}-1}}\right)
> \end{aligned}
> $$
>
> where we used a Taylor expansion and (4.12). $\square$



The next goal is to select $s, \ell, \widetilde{\ell}$ to optimize the errors made in Proposition 4.2. This way we obtain the main result of this section, which shows that if one has good energy controls at some scale, one can deduce some control at slightly smaller scales.

In all the rest of the paper, we will denote the event that $X_{\bar{N}}$ has $n$ points in $\Omega$ by

$$
\mathcal{A}_{n}:=\left\{X_{\bar{N}} \in U^{\bar{N}}, \#\left(\left\{X_{\bar{N}}\right\} \cap \Omega\right)=n\right\} .
$$

**Proposition 4.5**. Assume $U$ is either $\mathbb{R}^{\mathrm{d}}$ or a finite disjoint union of disjoint hyperrectangles all included in $\Sigma$ with parallel sides belonging to $\mathcal{Q}_{\rho}$ for some $\rho \geq \max \left(1, \beta^{-\frac{1}{2}}\right)$, or the complement of such a set. Let $\mu$ be a density such that $0<m \leq \mu \leq \Lambda$ in the set $\Sigma$ and $\mu(U)=\bar{N}$ is an integer. Let $C_{0}=\frac{2 C}{4 c_{\mathrm{d}}}$ for the constant $C$ of (B.8).

There exists a constant $C>0$ depending only on $\mathrm{d}, m$ and $\Lambda$ such that the following holds. Assume that $Q_{R}$ is a hyperrectangle of sidelengths in $[R, 2 R]$ with sides parallel to those of $U$, that $\mu\left(Q_{R} \cap U\right)=\mathrm{n}$ and $Q_{R} \cap U \subseteq \Sigma$. Assume that there exists a cube $\square_{L}$ of size $L$ such that

$$
\left|\log \mathbb{E}_{\mathrm{Q}(U)}\left(\exp \left(\frac{\beta}{2}\left(\mathrm{~F}^{\square_{L}}(\cdot, U)+C_{0} \#\left(\left\{X_{\bar{N}}\right\} \cap \square_{L}\right)\right)\right)\right)\right| \leq \mathcal{C} \beta \chi(\beta) L^{\mathrm{d}}
$$

with $\mathcal{C}>1$, and such that $\square_{L}$ contains $Q_{R+\tilde{\ell}} \cap U$ with

$$
\begin{gathered}
L \geq R \geq \frac{1}{2} L, \\
R>C^{\prime} \max \left(1, \beta^{-\frac{1}{2}} \chi(\beta)^{\frac{1}{2}}\right)
\end{gathered}
$$

and

$$
\widetilde{\ell}=C^{\prime \prime} \max \left(\left(\frac{R}{\max \left(1, \beta^{-\frac{1}{2}} \chi(\beta)^{\frac{1}{2}}\right)}\right)^{-\frac{2}{3}} R, R^{1-\frac{2}{\mathrm{~d}+2}}\right),
$$

for some $C^{\prime}, C^{\prime \prime}$ large enough, both depending only on $\mathrm{d}, m, \Lambda$ and $\mathcal{C}$. Assume in addition that

$$
\operatorname{dist}\left(Q_{R} \cap U, \partial \Sigma \cap U\right) \geq \tilde{\ell} .
$$

Then there exists a sequence $\gamma_{n}$ satisfying

$$
\sum_{n=0}^{\bar{N}} \gamma_{n} \leq \exp \left(-\mathcal{C} \beta \chi(\beta) R^{\mathrm{d}}\right) .
$$

such that we have

$$
\begin{aligned}
\mathbb{E}_{\mathbf{Q}(U)}\left(\operatorname { e x p } \left(\frac { \beta } { 2 } \mathrm { F } ^ { Q _ { R - 2 \widetilde { \ell } } } \left(X_{\bar{N}},\right.\right.\right. & \left.\left.U) \mathbf{1}_{\mathcal{A}_{n}}\right)\right) \\
& \leq \gamma_{n}+\frac{\mathrm{K}^{\frac{\beta}{2}}\left(Q_{R}\right)}{\mathrm{K}^{\beta}\left(Q_{R}\right)} \exp \left(\beta\left(\frac{\mathcal{C}}{4} \chi(\beta) R^{\mathrm{d}}+|n-\mathrm{n}|+\frac{C_{0}}{2} n\right)\right) .
\end{aligned}
$$

Once one has obtained local laws down to the minimal scale $\rho_{\beta}$, Corollary 4.3 will allow to improve the error term and bound it by $R^{\mathrm{d}-1}$.

> [!proof]- Proof
> Step 1: the case of excess energy. Recalling the definition of $\mathcal{A}_{n}$ in (4.24), and letting $S$ be as in (4.2) and $M>0$ be a constant to be determined below, we define
>
> $$
> \mathcal{B}_{n}:=\left\{X_{\bar{N}} \in \mathcal{A}_{n}, S\left(\left.X_{\bar{N}}\right|_{\Omega^{c}}\right) \leq M \mathcal{C} \chi(\beta) L^{\mathrm{d}}, S\left(\left.X_{\bar{N}}\right|_{\Omega}\right) \leq M \mathcal{C} \chi(\beta) L^{\mathrm{d}}\right\} .
> $$
>
> We also define
>
> $$
> \begin{aligned}
> & \mathcal{B}_{n}^{+}:=\left\{X_{\bar{N}-n} \in(U \backslash \Omega)^{\bar{N}-n}, S\left(X_{\bar{N}-n}\right) \leq M \mathcal{C} \chi(\beta) L^{\mathrm{d}}\right\}, \\
> & \mathcal{B}_{n}^{-}:=\left\{X_{n} \in \Omega^{n}, S\left(X_{n}\right) \leq M \mathcal{C} \chi(\beta) L^{\mathrm{d}}\right\} .
> \end{aligned}
> $$
>
> It is clear that if $X_{\bar{N}} \in \mathcal{B}_{n}$ then $\left.X_{\bar{N}}\right|_{\Omega^{c}} \in \mathcal{B}_{n}^{+}$and $\left.X_{\bar{N}}\right|_{\Omega} \in \mathcal{B}_{n}^{-}$. Also, if $X_{\bar{N}} \in \mathcal{B}_{n}^{c}$ then, in view of (B.8) and the definition of $S$, we have
>
> $$
> \mathrm{F}^{\square_{L} \backslash \stackrel{\circ}{\Omega}}\left(X_{\bar{N}}, U\right)+C_{0} \#\left(\left\{X_{\bar{N}}\right\} \cap \square_{L}\right) \geq \frac{M \mathcal{C} \chi(\beta) L^{\mathrm{d}}}{C}
> $$
>
> hence
>
> $$
> \begin{aligned}
> & \mathbb{E}_{\mathrm{Q}(U)}\left(\exp \left(\frac{\beta}{2}\left(\mathrm{~F}^{\square_{L}}(\cdot, U)+C_{0} \#\left(\left\{X_{\bar{N}}\right\} \cap \square_{L}\right)\right) \mathbf{1}_{\mathcal{B}_{n}^{c}}\right)\right) \\
> & \quad \geq \exp \left(\frac{\beta}{2} \frac{M \mathcal{C} \chi(\beta) L^{\mathrm{d}}}{C}\right) \mathbb{E}_{\mathrm{Q}(U)}\left(\exp \left(\frac{\beta}{2} \mathrm{~F}^{\AA}(\cdot, U)\right) \mathbf{1}_{\mathcal{B}_{n}^{c}}\right) .
> \end{aligned}
> $$
>
> It follows that
>
> $$
> \mathbb{E}_{\mathbf{Q}(U)}\left(\exp \left(\frac{\beta}{2} \mathrm{~F}^{̊}(\cdot, U)\right) \mathbf{1}_{\mathcal{B}_{n}^{c}}\right) \leq \gamma_{n},
> $$
>
> with $\sum_{n=0}^{N} \gamma_{n} \leq \exp \left(-\mathcal{C} \beta \chi(\beta) R^{\mathrm{d}}\right)$ in view of (4.25), provided $M$ is chosen large enough, depending only on $\mathrm{d}, m, \Lambda$. We henceforth fix $M$. Step 2: the case of good energy bounds. We now wish to estimate the same quantity in the event $\mathcal{B}_{n}$. We wish to choose $\tilde{\ell}=\widetilde{\eta} R$ with $\widetilde{\eta}<\frac{1}{4}$ to be determined later, and $\ell=\eta \widetilde{\ell}$ with $0 \leq \eta \leq 1$, satisfying
>
> $$
> \ell^{\mathrm{d}+1} \geq \frac{C M \mathcal{C} \chi(\beta) L^{\mathrm{d}}}{\widetilde{\ell}}
> $$
>
> with $C$ as in (4.10). This way, choosing $s=M \mathcal{C} \chi(\beta) L^{\mathrm{d}}$, the screenability condition (4.10) will be verified. To apply Proposition 4.2, we also need
>
> $$
> \max \left(\beta^{-\frac{1}{2}} \mathbf{1}_{\mathrm{d}=2}, 1\right) \leq \widetilde{\eta} R
> $$
>
> and
>
> $$
> C M \mathcal{C} \chi(\beta) L^{\mathrm{d}}<\widetilde{\ell}^{2} R^{\mathrm{d}-1} .
> $$
>
> Using (3.3), (3.2) and (B.8), we have
>
> $$
> \begin{aligned}
> \frac{\beta}{2} \mathrm{~F}^{̊}\left(X_{\bar{N}}, U\right)-\beta \mathrm{F}\left(X_{\bar{N}}, U\right) & \leq \frac{\beta}{2} \mathrm{~F}^{̊}\left(X_{\bar{N}}, U\right)-\beta \mathrm{F}^{\Omega}\left(X_{\bar{N}}, U\right)-\beta \mathrm{F}^{U \backslash \Omega}\left(X_{\bar{N}}, U\right) \\
> & \leq \frac{\beta}{2} \mathrm{~F}^{\circ}\left(X_{\bar{N}}, U\right)-\frac{\beta}{2} \mathrm{~F}^{\Omega}\left(X_{\bar{N}}, U\right)-\frac{\beta}{2} \mathrm{~F}^{\Omega}\left(X_{\bar{N}}, U\right)-\beta \mathrm{F}^{U \backslash \Omega}\left(X_{\bar{N}}, U\right) \\
> & \leq-\frac{\beta}{2} \mathrm{~F}^{\Omega \backslash \Omega^{\prime}}\left(X_{\bar{N}}, U\right)-\frac{\beta}{2} \mathrm{~F}^{\Omega}\left(X_{\bar{N}}, U\right)-\beta \mathrm{F}^{U \backslash \Omega}\left(X_{\bar{N}}, U\right) \\
> & \leq-\frac{\beta}{2} \mathrm{~F}^{\Omega}\left(X_{\bar{N}}, U\right)-\beta \mathrm{F}^{U \backslash \Omega}\left(X_{\bar{N}}, U\right)+\frac{\beta}{2} C_{0} n \\
> & \leq-\frac{\beta}{2} \mathrm{H}_{U}\left(\left.X_{\bar{N}}\right|_{\Omega}, \Omega\right)-\beta \mathrm{H}_{U}\left(\left.X_{\bar{N}}\right|_{U \backslash \Omega}, U \backslash \Omega\right)+\frac{\beta}{2} C_{0} n
> \end{aligned}
> $$
>
> Thus,
>
> $$
> \begin{aligned}
> & \mathbb{E}_{\mathrm{Q}(U)}\left(\exp \left(\frac{\beta}{2} \mathrm{~F}^{\AA}(\cdot, U)\right) 1_{\mathcal{B}_{n}}\right) \\
> & =\frac{1}{\bar{N}^{\bar{N}} \mathrm{~K}(U)} \int_{\mathcal{B}_{n}} \exp \left(\frac{\beta}{2} \mathrm{~F}^{\AA}\left(X_{\bar{N}}, U\right)-\beta \mathrm{F}\left(X_{\bar{N}}, U\right)\right) d \mu^{\otimes \bar{N}} \\
> & \leq \frac{1}{\bar{N}^{\bar{N}} \mathrm{~K}(U)} \frac{\overline{N!}}{n!(\bar{N}-n)!} \int_{\Omega^{n} \cap \mathcal{B}_{n}^{-}} \exp \left(-\frac{\beta}{2} \mathrm{H}_{U}(\cdot, \Omega)+\frac{\beta}{2} C_{0} n\right) d \mu^{\otimes n} \\
> & \quad \times \int_{(U \backslash \Omega)^{\bar{N}-n} \cap \mathcal{B}_{n}^{+}} \exp \left(-\beta \mathrm{H}_{U}(\cdot, U \backslash \Omega)\right) d \mu^{\otimes(\bar{N}-n)}
> \end{aligned}
> $$
>
> Inserting (4.15) applied in $\Omega$ (with $\beta / 2$ instead of $\beta$ ) and in $U \backslash \Omega$ and using Remark 4.4, we deduce that
>
> $$
> \begin{aligned}
> & \mathbb{E}_{\mathrm{Q}(U)}\left(\exp \left(\frac{\beta}{2} \mathrm{~F}^{̊}(\cdot, U)\right) \mathbf{1}_{\mathcal{B}_{n}}\right) \\
> & \quad \leq \frac{1}{\bar{N}^{\bar{N}} \mathrm{~K}(U)} \frac{\overline{N!}}{n!(\bar{N}-n)!} C n^{n}(\bar{N}-n)^{\bar{N}-n} \mathrm{~K}^{\frac{\beta}{2}}(\Omega) \mathrm{K}^{\beta}(U \backslash \Omega) \exp \left(\beta \varepsilon_{e}+\varepsilon_{v}+\frac{\beta}{2} C_{0} n\right)
> \end{aligned}
> $$
>
> with
>
> $$
> \varepsilon_{e}:=C\left(\ell \frac{M \mathcal{C} \chi(\beta) L^{\mathrm{d}}}{\tilde{\ell}}+R^{\mathrm{d}-1} \tilde{\ell} \chi(\beta)+|n-\mathrm{n}|\right)
> $$
>
> and
>
> $$
> \varepsilon_{v}:=C\left(\frac{M \mathcal{C} \chi(\beta) L^{\mathrm{d}}}{\tilde{\ell} \tilde{\ell}}+\frac{R^{\mathrm{d}-1}}{\tilde{\ell}}+\frac{\left(M \mathcal{C} \chi(\beta) L^{\mathrm{d}}\right)^{2}}{\widetilde{\ell}^{3} R^{\mathrm{d}-1}}\right),
> $$
>
> where we used the choice $s:=M \mathcal{C} \chi(\beta) L^{\mathrm{d}}$. We may also bound from below $\mathrm{K}(U)$ using (3.8) applied with $\Omega$ and $U \backslash \Omega$, which yields
>
> $$
> \frac{\bar{N}!\mathrm{n}^{\mathrm{n}}(\bar{N}-\mathrm{n})^{N-\mathrm{n}}}{\bar{N}^{\bar{N}} \mathrm{~K}(U) \mathrm{n}!(\bar{N}-\mathrm{n})!} \mathrm{K}^{\frac{\beta}{2}}(\Omega) \mathrm{K}^{\beta}(U \backslash \Omega) \leq \frac{\mathrm{K}^{\frac{\beta}{2}}(\Omega)}{\mathrm{K}^{\beta}(\Omega)} .
> $$
>
> Inserting into the above, we obtain that
>
> $$
> \begin{aligned}
> & \mathbb{E}_{\mathrm{Q}(U)}\left(\exp \left(\frac{\beta}{2} \mathrm{~F}^{̊}(\cdot, U)\right) \mathbf{1}_{\mathcal{B}_{n}}\right) \\
> & \quad \leq C \frac{\mathrm{n}!(\bar{N}-\mathrm{n})!n^{n}(\bar{N}-n)^{\bar{N}-n}}{n!(\bar{N}-n)!\mathrm{n}^{\mathrm{n}}(\bar{N}-\mathrm{n})^{\bar{N}-\mathrm{n}}} \frac{\mathrm{~K}^{\frac{\beta}{2}}(\Omega)}{\mathrm{K}^{\beta}(\Omega)} \exp \left(\beta \varepsilon_{e}+\varepsilon_{v}+\frac{\beta}{2} C_{0} n\right)
> \end{aligned}
> $$
>
> By Stirling’s formula, for every $n \leq \bar{N}$, we have
>
> $$
> \frac{\mathrm{n}!(\bar{N}-\mathrm{n})!n^{n}(\bar{N}-n)^{\bar{N}-n}}{n!(\bar{N}-n)!\mathrm{n}^{\mathrm{n}}(\bar{N}-\mathrm{n})^{N-\mathrm{n}}} \sim \sqrt{\frac{\mathrm{n}(\bar{N}-\mathrm{n})}{n(\bar{N}-n)}} \leq C .
> $$
>
> We may therefore absorb the log of this quantity into $\varepsilon_{v}$, and conclude that
>
> $$
> \mathbb{E}_{\mathrm{Q}(U)}\left(\exp \left(\frac{\beta}{2} \mathrm{~F}^{̊}(\cdot, U)\right) 1_{\mathcal{B}_{n}}\right) \leq C \frac{\mathrm{~K}^{\frac{\beta}{2}}(\Omega)}{\mathrm{K}^{\beta}(\Omega)} \exp \left(\beta \varepsilon_{e}+\varepsilon_{v}+\frac{\beta}{2} C_{0} n\right) .
> $$
>
> We now search for the smallest $\tilde{\ell}$ such that the terms of $\beta \varepsilon_{e}+\varepsilon_{v}$ (except those involving $n$ and n) are $\leq \beta \chi(\beta) \frac{\mathcal{C}}{4} R^{\mathrm{d}}$ that is
>
> $$
> \left\{\begin{array}{l}
> C \frac{M \mathcal{C} \chi(\beta) L^{\mathrm{d}} \ell}{\widetilde{\ell}} \leq \frac{\mathcal{C}}{4} \chi(\beta) R^{\mathrm{d}} \\
> C R^{\mathrm{d}-1} \widetilde{\ell} \chi(\beta) \leq \frac{\mathcal{C}}{4} \chi(\beta) R^{\mathrm{d}} \\
> C \frac{M \mathcal{C} \chi(\beta) L^{\mathrm{d}}}{\ell \widetilde{\ell}} \leq \frac{\mathcal{C}}{4} \beta \chi(\beta) R^{\mathrm{d}} \\
> C \frac{R^{\mathrm{d}-1}}{\widetilde{\ell}} \leq \frac{\mathcal{C}}{4} \beta \chi(\beta) R^{\mathrm{d}} \\
> C \frac{\left(M \mathcal{C} \chi(\beta) L^{\mathrm{d}}\right)^{2}}{\widetilde{\ell}^{3} R^{\mathrm{d}-1}} \leq \frac{\mathcal{C}}{4} \beta \chi(\beta) R^{\mathrm{d}}
> \end{array}\right.
> $$
>
> and also (4.32), (4.33), (4.34) are satisfied. With our choice $R \leq L \leq 2 R$ and $\ell=\eta \widetilde{\ell}, \widetilde{\ell}=\widetilde{\eta} R$, after direct computations we find that this reduces to the conditions:
>
> $$
> \left\{\begin{array}{l}
> C \eta M \leq \frac{1}{4} \\
> C \widetilde{\eta} \leq \frac{\mathcal{C}}{4} \\
> \frac{C M}{\eta \widetilde{\eta}^{2}} \leq \frac{\beta}{4} R^{2}, \\
> \frac{C}{\widetilde{\eta}} \leq \frac{\mathcal{C}}{4} \beta \chi(\beta) R^{2}, \\
> C M^{2} \mathcal{C} \chi(\beta) \leq \frac{\beta}{4} R^{2} \widetilde{\eta}^{3}, \\
> \eta^{\mathrm{d}+1} \widetilde{\eta}^{\mathrm{d}+2} R^{2} \geq C M \mathcal{C} \chi(\beta), \\
> \widetilde{\eta} R \geq \max \left(\beta^{-\frac{1}{2}} \mathbf{1}_{\mathrm{d}=2}, 1\right), \\
> C M \mathcal{C} \chi(\beta)<\widetilde{\eta}^{2} R
> \end{array}\right.
> $$
>
> for some constant $C>0$ large enough, and depending only on $\mathrm{d}, m$ and $\Lambda$. We can take $\eta$ small enough that the first condition is realized. We can then make the other conditions realized by requiring
>
> $$
> \left\{\begin{array}{l}
> R^{2} \min \left(\beta \chi(\beta)^{-1}, 1\right) \geq C^{\prime} \\
> \widetilde{\eta}=C^{\prime \prime} \max \left(\left(R^{2} \beta \chi(\beta)^{-1}\right)^{-1 / 3}, R^{-\frac{2}{\mathrm{~d}+2}}\right)
> \end{array}\right.
> $$
>
> where $C^{\prime}, C^{\prime \prime}$ are large enough constants depending on the other parameters. Combining (4.37) with (4.31), we obtain the result. $\square$



## 5. Main bootstrap and first conclusions

This section contains the core of the proof, i.e. the bootstrap procedure that allows to show that if local laws hold down to a certain scale, they hold at slightly smaller scales. We note that the local laws are valid up to the boundary as long as one remains in the set where $\mu \geq m>0$.

**Proposition 5.1**. Assume $\mu$ and $U$ are as in Proposition 3.8. Let $\mu$ be a density such that $0<m \leq \mu \leq \Lambda$ in the set $\Sigma$. Assume that $\mu(U)=\bar{N}$ is an integer and that

$$
\text { if } \mathrm{d} \geq 3, \quad|\partial U| \min \left(1, \beta^{\frac{1}{\mathrm{~d}-2}}\right) \leq \beta \bar{N} .
$$

There exists $C>2$ depending only on $\mathrm{d}, m$ and $\Lambda$ such that the following holds. Let

$$
\rho_{\beta}=C \max \left(1, \beta^{-\frac{1}{2}} \chi(\beta)^{\frac{1}{2}}, \beta^{\frac{1}{\mathrm{~d}-2}-1} \mathbf{1}_{\mathrm{d} \geq 5}\right) .
$$

Let $\square_{R}(x)$ be a cube of size $R \geq \rho_{\beta}$ centered at $x$ included in $\Sigma$ satisfying

$$
\operatorname{dist}\left(\square_{R}(x), \partial \Sigma \cap U\right) \geq d_{0}:=C \max \left(\left(\frac{N^{\frac{1}{\mathrm{~d}}}}{\max \left(1, \beta^{-\frac{1}{2}} \chi(\beta)^{\frac{1}{2}}\right)}\right)^{-\frac{2}{3}} N^{\frac{1}{\mathrm{~d}}}, N^{\frac{1}{\mathrm{~d}+2}}\right) .
$$

Then we have, for $C_{0}:=\frac{2 C}{4 \mathrm{c}_{\mathrm{d}}}$ with $C$ the constant in (B.8),

$$
\log \mathbb{E}_{\mathrm{Q}(U)}\left(\exp \left(\frac{1}{2} \beta\left(\mathrm{~F}^{\square_{R}(x) \cap U}(\cdot, U)+C_{0} \#\left(\left\{X_{\bar{N}}\right\} \cap \square_{R}(x)\right)\right)\right) \leq C \beta \chi(\beta) R^{\mathrm{d}} .\right.
$$

> [!proof]- Proof of Proposition 5
> 1. We first note that it is enough to prove the result in hyperrectangles $Q_{R} \in \mathcal{Q}_{R}$, with sides parallel to those of $U$ and even more generally in $Q_{R-2 \widetilde{\ell}}$ if $\widetilde{\ell}<\frac{1}{4} R$, with $R \geq \rho_{\beta}$ as in (5.2). Indeed, thanks to the lower bound on $\mu$, general cubes of size satisfying (5.2) can be covered by a finite number of such hyperrectangles. The proof then proceeds by a bootstrap on the scales: we wish to show that if
>
> $$
> \log \mathbb{E}_{\mathrm{Q}(U)}\left(\exp \left(\frac{\beta}{2}\left(\mathrm{~F}^{\square_{L}(x)}(\cdot, U)+C_{0} \#\left(\left\{X_{\bar{N}}\right\} \cap \square_{L}(x)\right)\right)\right)\right) \leq \mathcal{C} \beta \chi(\beta) L^{\mathrm{d}},
> $$
>
> for any $\square_{L}(x)$ sufficiently far from $\partial \Sigma$, then if $\frac{3}{4} L \geq R \geq \frac{1}{2} L$, and as long as $R$ is large enough, we have
>
> $$
> \log \mathbb{E}_{\mathrm{Q}(U)}\left(\exp \left(\frac{\beta}{2}\left(\mathrm{~F}_{R-2 \tilde{\ell}(\cdot, U)}+C_{0} \#\left(\left\{X_{\bar{N}}\right\} \cap Q_{R}\right)\right)\right)\right) \leq \mathcal{C} \beta \chi(\beta) R^{\mathrm{d}} .
> $$
>
> By iteration, this will clearly imply the result: indeed in view of Corollary 3.9 and (5.1) and up to changing $\mathcal{C}$ if necessary, we have that (5.5) holds for $L \geq \frac{1}{2} N^{\frac{1}{\mathrm{~d}}}$. Without loss of generality, we may now assume for the rest of the proof that $L \leq \frac{1}{2} N^{\frac{1}{\mathrm{~d}}}$.
>
> To make sure that the constants are independent of $\beta$ and $R$, we have used the notation $\mathcal{C}$, and we wish to prove (5.6) with the same constant $\mathcal{C}$ as in (5.5). In the sequel, unless specified, all constants $C>0$ will be independent of $\mathcal{C}$, i.e they may depend only on $\mathrm{d}, m$ and $\Lambda$.
>
> Let us now consider $Q_{R} \in \mathcal{Q}_{R}$, denote $\mathrm{n}=\mu\left(Q_{R} \cap U\right)$ and as previously, denote by $\mathcal{A}_{n}$ the event that $X_{\bar{N}}$, a configuration of $\bar{N}$ points in $U$, has $n$ points in $Q_{R} \cap U$. We wish to control
>
> $$
> \begin{aligned}
> & \mathbb{E}_{\mathrm{Q}(U)}\left(\exp \left(\frac{\beta}{2}\left(\mathrm{~F}^{\left.Q_{R-2 \tilde{\ell}}(\cdot, U)+C_{0} n\right)}\right)\right)\right. \\
> & \quad=\sum_{n=0}^{\bar{N}} \exp \left(\frac{\beta}{2} C_{0} n\right) \mathbb{E}_{\mathrm{Q}(U)}\left(\exp \left(\frac{\beta}{2}\left(\mathrm{~F}^{Q_{R-2 \tilde{\ell}}}(\cdot, U)\right) 1_{\mathcal{A}_{n}}\right)\right) .
> \end{aligned}
> $$
>
> The terms in the sum for which $n$ is close to n, more precisely $|n-\mathrm{n}| \leq K R^{\mathrm{d}-\frac{1}{2}}$ are easily treated using (4.30). The terms for which $|n-\mathrm{n}|>K R^{\mathrm{d}-\frac{1}{2}}$ will be handled separately and controlled by energy-excess considerations.
>
> To apply Proposition 4.5 we need $Q_{R+\tilde{\ell}}$ to be included in a cube $\square_{L}$ in which the local laws hold and at distance $\geq \tilde{\ell}$ as in (4.27) from $\partial \Sigma$. At the first iteration $L$ is of order $N^{\frac{1}{\mathrm{~d}}}$ and $R \geq \frac{1}{2} L$ so we need
>
> $$
> \operatorname{dist}\left(Q_{R}, \partial \Sigma\right) \geq C^{\prime \prime} \max \left(\left(\frac{N^{\frac{1}{\mathrm{~d}}}}{\max \left(1, \beta^{-\frac{1}{2}} \chi(\beta)^{\frac{1}{2}}\right)}\right)^{-\frac{2}{3}} N^{\frac{1}{\mathrm{~d}}}, N^{\frac{1}{\mathrm{~d}+2}}\right) .
> $$
>
> At further iterations, to have $Q_{R+\tilde{\ell}}$ be included in $\square_{L}$, we need a further distance of $C^{\prime \prime} \max \left(\left(\frac{R}{\max \left(1, \beta^{-\frac{1}{2}} \chi(\beta)^{\frac{1}{2}}\right)}\right)^{-3}\right.$ Since $R$ is multiplied by a factor in $\left[\frac{1}{2}, \frac{3}{4}\right]$ at each step, summing the series over the iterations gives a total distance
>
> $$
> C^{\prime \prime \prime} \max \left(\left(\frac{N^{\frac{1}{\mathrm{~d}}}}{\max \left(1, \beta^{-\frac{1}{2}} \chi(\beta)^{\frac{1}{2}}\right)}\right)^{-\frac{2}{3}} N^{\frac{1}{\mathrm{~d}}}, N^{\frac{1}{\mathrm{~d}+2}}\right)
> $$
>
> hence a condition of the form (5.3) suffices. Step 1: the bad event. We claim that in the bad event $|\mathrm{n}-n| \geq K R^{\mathrm{d}-\frac{1}{2}}$, we have
>
> $$
> \mathrm{F}^{Q_{R+3}}\left(X_{N}, U\right)-\mathrm{F}^{Q_{R}}\left(X_{N}, U\right) \geq C R^{1-\mathrm{d}}|\mathrm{n}-n|^{2}-C \mathcal{N}_{Q_{R+3}}
> $$
>
> where $\mathcal{N}_{Q_{R+3}}$ denotes the number of points in $Q_{R+3}$ and $C>0$ depends only on $\Lambda$ and d. Assuming this, and changing $C_{0}$ to the larger constant in (5.7) if necessary, we then write
>
> $$
> \begin{aligned}
> & \mathbb{E}_{\mathrm{Q}(U)}\left(\exp \left(\frac{\beta}{2}\left(\mathrm{~F}^{Q_{R}}(\cdot, U)+C_{0} n\right)\right) 1_{\mathcal{A}_{n}}\right) \\
> & \leq \mathbb{E}_{\mathrm{Q}(U)}\left(\exp \left(\frac{\beta}{2}\left(\mathrm{~F}^{Q_{R+3}}(\cdot, U)+C_{0} \mathcal{N}_{Q_{R+3}}\right)\right) 1_{\mathcal{A}_{n}}\right) \exp \left(-\beta C R^{1-\mathrm{d}}|\mathrm{n}-n|^{2}+\beta C_{0} n\right) .
> \end{aligned}
> $$
>
> Since $L \leq 2 R$ and $|\mathrm{n}-n| \geq K R^{\mathrm{d}-\frac{1}{2}}$, we now see that if we choose $K=C \sqrt{\mathcal{C} \chi(\beta)}$ where $C>0$ is large enough and depends only on $C, C_{0}$ and d, the exponent in the second term in the right-hand side is at most $-\mathcal{C} \beta \chi(\beta) L^{\mathrm{d}}$.
>
> Using (3.2), (3.3) and (B.8) we may check that
>
> $$
> \mathrm{F}^{Q_{R+3}}(\cdot, U)+C_{0} \mathcal{N}_{Q_{R+3}} \leq \mathrm{F}^{\square_{L}}(\cdot, U)+C_{0} \mathcal{N}_{\square_{L}}
> $$
>
> hence in view of (5.8) and the assumption that (5.5) satisfied in a cube $\square_{L}$ containing $Q_{R+3}$, we may bound
>
> $$
> \begin{aligned}
> & \sum_{n=K R^{\mathrm{d}}}^{\bar{N}} \log \mathbb{E}_{\mathrm{Q}(U)}\left(\exp \left(\frac{\beta}{2}\left(\mathrm{~F}^{Q_{R}}(\cdot, U)+C_{0} n\right)\right) \mathbf{1}_{\mathcal{A}_{n}}\right) \\
> & \quad \leq \exp \left(-\mathcal{C} \beta \chi(\beta) L^{\mathrm{d}}\right) \sum_{n=0}^{\bar{N}} \mathbb{E}_{\mathrm{Q}(U)}\left(\exp \left(\frac{\beta}{2}\left(\mathrm{~F}^{\square_{L}}(\cdot, U)+\beta C_{0} \mathcal{N}_{\square_{L}}\right)\right) \mathbf{1}_{\mathcal{A}_{n}}\right) \leq 1 .
> \end{aligned}
> $$
>
> To prove the claim, in view of (B.10) we may write
>
> $$
> C \int_{Q_{R+2} \backslash Q_{R+1}}\left|\nabla u_{\widetilde{\mathrm{r}}}\right|^{2} \geq C R^{1-\mathrm{d}}\left(|n-\mathrm{n}|-C\left(1+\|\mu\|_{L^{\infty}}\right) R^{\mathrm{d}-1}\right)^{2} \geq c R^{1-\mathrm{d}}|\mathrm{n}-n|^{2}
> $$
>
> if $K$ is chosen large enough (depending on d and $\Lambda$ ), where $c>0$ is a constant depending only on $\mathrm{d}, m$ and $\Lambda$. In view of (3.3) we have
>
> $$
> \mathrm{F}^{Q_{R+3}}\left(X_{\bar{N}}, U\right)-\mathrm{F}^{Q_{R}}\left(X_{\bar{N}}, U\right) \geq \mathrm{F}^{Q_{R+3} \backslash Q_{R}}\left(X_{\bar{N}}, U\right) .
> $$
>
> By (B.8), we may write that
>
> $$
> C \mathrm{~F}^{Q_{R+3} \backslash Q_{R}}\left(X_{\bar{N}}, U\right) \geq \int_{Q_{R+3} \backslash Q_{R}}\left|\nabla u_{\widetilde{\mathbf{r}}}\right|^{2}-C \mathcal{N}_{Q_{R+3}}
> $$
>
> where $u_{\widetilde{\mathrm{r}}}$ is computed with respect to $Q_{R+3} \backslash Q_{R}$. But by definition $\int_{Q_{R+3} \backslash Q_{R}}\left|\nabla u_{\widetilde{\mathbf{r}}}\right|^{2}$ is larger than $\int_{Q_{R+2} \backslash Q_{R-1}}\left|\nabla u_{\widetilde{\mathbf{r}}}\right|^{2}$ with this time $\widetilde{\widetilde{\mathrm{r}}}$ computed with respect to $U$, which is bounded below by (5.10). Inserting into (5.11) we thus conclude (5.7). Step 2: the good event. We next consider the terms for which $|\mathrm{n}-n| \leq K R^{\mathrm{d}-\frac{1}{2}}$. For those, we may apply Proposition 4.5 (at least if $R>C$ with $C$ made large enough). We need to assume (4.26). In view of (4.30) we may thus write
>
> $$
> \begin{aligned}
> & \sum_{|n-\mathrm{n}| \leq K R^{\mathrm{d}-\frac{1}{2}}} \mathbb{E}_{\mathrm{Q}(U)}\left(\exp \left(\frac{\beta}{2}\left(\mathrm{~F}^{Q_{R-2 \widetilde{\ell}}(\cdot, U)+C_{0} n}\right)\right) 1_{\mathcal{A}_{n}}\right) \\
> & \quad \leq \sum_{n=\mathrm{n}-K R^{\mathrm{d}-\frac{1}{2}}}^{\mathrm{n}+K R^{\mathrm{d}-\frac{1}{2}}} \exp \left(\beta\left(\frac{\mathcal{C}}{4} \chi(\beta) R^{\mathrm{d}}+|n-\mathrm{n}|+C_{0} n\right)\right) \frac{\mathrm{K}^{\frac{\beta}{2}}\left(Q_{R}\right)}{\mathrm{K}^{\beta}\left(Q_{R}\right)}+\gamma_{n} \exp \left(\frac{\beta}{2} C_{0} n\right) .
> \end{aligned}
> $$
>
> Recalling the choice of $K$ as $C \sqrt{\mathcal{C} \chi(\beta)}$ and using that $\mathrm{n}=\mu\left(Q_{R}\right) \leq \Lambda R^{\mathrm{d}}$, we have that if $|n-\mathrm{n}| \leq K R^{\mathrm{d}-\frac{1}{2}}$, then if $R \geq \mathcal{C} \chi(\beta)$, we have $K R^{\mathrm{d}-\frac{1}{2}} \leq C R^{\mathrm{d}}$ and $n \leq C R^{\mathrm{d}}$, with $C$ depending only on $\mathrm{d}, m, \Lambda$.
>
> Using (4.29), and the fact that, by (3.10) and (3.13),
>
> $$
> \log \left(\frac{\mathrm{K}^{\beta / 2}\left(Q_{R}\right)}{\mathrm{K}^{\beta}\left(Q_{R}\right)}\right) \leq C \beta \chi(\beta) R^{\mathrm{d}}+C R^{\mathrm{d}-1} \min \left(1, \beta^{\frac{1}{\mathrm{~d}-2}}\right),
> $$
>
> we deduce that, for every $R \geq \mathcal{C} \chi(\beta)$,
>
> $$
> \begin{aligned}
> & \sum_{n=\mathrm{n}-K R^{\mathrm{d}-1 / 2}}^{\mathrm{n}+K R^{\mathrm{d}-1 / 2}} \mathbb{E}_{\mathrm{Q}(U)}\left(\exp \left(\frac{\beta}{2}\left(\mathrm{~F}^{\left.Q_{R-2 \widetilde{\ell}}(\cdot, U)+C_{0} n\right)}\right) \mathbf{1}_{\mathcal{A}_{n}}\right)\right. \\
> & \leq 2 R^{\mathrm{d}} \exp \left(\beta\left(\frac{3 \mathcal{C}}{8} \chi(\beta) R^{\mathrm{d}}+C_{0} C R^{\mathrm{d}}\right)\right) \exp \left(C \beta \chi(\beta) R^{\mathrm{d}}+C \min \left(\beta^{\frac{1}{\mathrm{~d}-2}}, 1\right) R^{\mathrm{d}-1}\right) \\
> & \quad+\exp \left(\beta C_{0} C R^{\mathrm{d}}-\mathcal{C} \beta \chi(\beta) R^{\mathrm{d}}\right) .
> \end{aligned}
> $$
>
> Making $\mathcal{C}$ larger if necessary (compared to the constants $C_{0}, C$ appearing here) we deduce
>
> $$
> \begin{aligned}
> & \sum_{n=\mathrm{n}-K R^{\mathrm{d}-1}}^{\mathrm{n}+} \mathbb{E}_{\mathrm{Q}(U)}^{\mathrm{d}-1}\left(\exp \left(\frac{\beta}{2}\left(\mathrm{~F}^{\left.Q_{R-2 \widetilde{\ell}}(\cdot, U)+C_{0} n\right)}\right) \mathbf{1}_{\mathcal{A}_{n}}\right)\right. \\
> & \quad \leq \exp \left(\beta \frac{\mathcal{C}}{2} \chi(\beta) R^{\mathrm{d}}+C \min \left(\beta^{\frac{1}{\mathrm{~d}-2}}, 1\right) R^{\mathrm{d}-1}+C \log R\right) .
> \end{aligned}
> $$
>
> The term in $\min \left(\beta^{\frac{1}{\mathrm{~d}-2}}, 1\right) R^{\mathrm{d}-1}$ can be absorbed into $\beta \chi(\beta) R^{\mathrm{d}}$ if we assume in addition that $R \geq C \beta^{\frac{1}{\mathrm{~d}-2}-1}$ (for dimension $\mathrm{d} \geq 3$ ), this condition itself is implied by $R>C \beta^{-\frac{1}{2}}$ if $\mathrm{d}=3,4$. The logarithmic term can then also be absorbed using (5.2). Step 3: Conclusion. Combining (5.9) and (5.13), we conclude that (5.6) holds and this finishes the proof. $\square$



**Corollary 5.2**. Assume the hypotheses of Proposition 5.1 for $\square_{R}(x)$ with $R \geq \rho_{\beta}$ as in (5.2) and let $B$ be a ball such that $2 B \subseteq \square_{R}(x)$. There exists $C>0$ depending only on $\mathrm{d}, m$ and $\Lambda$ such that

$$
\log \mathbb{E}_{\mathrm{Q}(U)}\left(\exp \left(\frac{\beta}{C} R^{2(1-\mathrm{d})} \rho_{\beta}^{\mathrm{d}-1}\left(\int_{\square_{R}} \sum_{i=1}^{\bar{N}} \delta_{x_{i}}-d \mu\right)^{2}\right)\right) \leq C \beta \chi(\beta) \rho_{\beta}^{\mathrm{d}},
$$

and letting

$$
D:=\int_{B}\left(\sum_{i=1}^{N} \delta_{x_{i}}-d \mu\right)
$$

we have

$$
\log \mathbb{E}_{\mathrm{Q}(U)}\left(\exp \left(\frac{\beta}{C} \frac{D^{2}}{R^{\mathrm{d}-2}} \min \left(1, \frac{|D|}{R^{\mathrm{d}}}\right)\right)\right) \leq C \beta \chi(\beta) R^{\mathrm{d}} .
$$

> [!proof]- Proof
> We may suppose $x=0$. First, we observe that by choice of $C_{0}$ and (B.8) we have for any $R \geq \rho_{\beta}$
>
> $$
> \log \mathbb{E}_{\mathrm{Q}(U)}\left(\exp \left(\frac{1}{2 C} \beta \int_{\square_{R}}\left|\nabla u_{\widetilde{\mathrm{r}}}\right|^{2}\right)\right) \leq C \beta \chi(\beta) R^{\mathrm{d}}
> $$
>
> where $\widetilde{\widetilde{r}}$ is computed with respect to $\partial \square_{R}$. We next may use either first (B.9)-(B.10) or second (B.11)-(B.12) to deduce from this a control of the discrepancy.
>
> In the first way we cover $\square_{R+2} \backslash \square_{R-2}$ by at most $O\left(\left(R / \rho_{\beta}\right)^{\mathrm{d}-1}\right)$ cubes $Q_{k}$ of size $\rho_{\beta}$. Applying (5.16) for the cubes $Q_{k}$ and using the generalized Hölder inequality
>
> $$
> \mathbb{E}\left(f_{1} \ldots f_{k}\right) \leq \prod_{i=1}^{k} \mathbb{E}\left(f_{i}^{k}\right)^{\frac{1}{k}},
> $$
>
> which can be proved by induction, we find
>
> $$
> \log \mathbb{E}_{Q(U)}\left(\exp \left(C^{-1} \beta\left(\frac{R}{\rho_{\beta}}\right)^{1-\mathrm{d}} \int_{\square_{R+\rho_{\beta}} \backslash \square_{R-\rho_{\beta}}}\left|\nabla u_{\widetilde{\mathrm{r}}}\right|^{2}\right)\right) \leq C \beta \chi(\beta) \rho_{\beta}^{\mathrm{d}},
> $$
>
> for some constants $C$ depending only on $\mathrm{d}, m$ and $\Lambda$. In view of (B.9)-(B.10), we then bound
>
> $$
> \left|\int_{\square_{R}} \sum_{i=1}^{N} \delta_{x_{i}}-d \mu\right|^{2} \leq C\|\mu\|_{L^{\infty}}^{2} R^{2(\mathrm{~d}-1)}+C R^{\mathrm{d}-1} \int_{\square_{R+1} \backslash \square_{R-1}}\left|\nabla u_{\widetilde{\mathrm{r}}}\right|^{2} .
> $$
>
> Inserting into (5.18), we find (5.14). In the second way, we simply bound $\int_{B_{2 R}}\left|\nabla u_{\widetilde{r}}\right|^{2}$ using (5.16). Inserting into (B.11)-(B.12) directly yields (5.15). $\square$



### 5.1. Conclusion: proof of Theorem 1

We apply Proposition 5.1 in $U=\mathbb{R}^{\mathrm{d}}$, since (5.1) is then automatically satisfied, it yields that for any $\square_{R}(x)$ satisfying (1.16), the estimate (5.4) holds. Then (1.18) and (1.19) follow from Corollary 5.2. The bound (1.20) follows from the combination of (5.4) and (B.15) applied in $\mathbb{R}^{d}$. Finally, (1.21) is a consequence of (B.7) and (5.4) applied with $R=\rho_{\beta}$.

**Remark 5.3**. We note that similarly, all the results of Theorem 1 hold for the Neumann Gibbs measure $\mathrm{Q}(U)$ of (2.34) for any $U$ and they can also be proven to hold for the Dirichlet Gibbs measure $\mathrm{P}_{N}(U)$ of (2.35) away from the boundary. 5.2. Proof of Corollary 1.1. Let us recall the setup for point processes, following \[LS1\]. We denote by $\mathcal{X}(A)$ the set of local finite point configurations on $A \subseteq \mathbb{R}^{\mathrm{d}}$ or equivalently the set of non-negative, purely atomic Radon measures on A giving an integer mass to singletons. We use $\mathcal{C}$ for denoting a point configuration and we will write $\mathcal{C}$ for $\sum_{p \in \mathcal{C}} \delta_{p}$ and $|\mathcal{C}|(A)$ for the number of points of the configuration in $A$. We endow $\mathcal{X}\left(\mathbb{R}^{\mathrm{d}}\right)$ with the topology induced by the topology of weak convergence of Radon measure (also known as vague convergence or convergence against compactly supported continuous functions), and we define the following distance on $\mathcal{X}$ :

$$
d_{\mathcal{X}}\left(\mathcal{C}, \mathcal{C}^{\prime}\right)=\sum_{k=1}^{\infty} \frac{1}{2^{k}} \frac{\sup \left\{\int_{\square_{k}} f d\left(\mathcal{C}-\mathcal{C}^{\prime}\right),\|\nabla f\|_{L^{\infty}\left(\mathbb{R}^{\mathrm{d}}\right)} \leq 1\right\}}{|\mathcal{C}|\left(\square_{k}\right)+\left|\mathcal{C}^{\prime}\right|\left(\square_{k}\right)} .
$$

The subsets $\mathcal{X}(A)$ inherit the induced topology and distance. As seen in \[LS1, Lemma 2.1\], the space $\mathcal{X}(A)$ is then a Polish space.

Now let $\beta$ be fixed and let $x$ be a point as in the statement of the corollary. Let $P_{N}$ denote the the push-forward of $\mathbb{P}_{N, \beta}$ under the map from $\left(\mathbb{R}^{\mathrm{d}}\right)^{N}$ to $\mathcal{X}\left(\mathbb{R}^{\mathrm{d}}\right)$ given be

$$
\left(x_{1}, \ldots, x_{N}\right) \mapsto \sum_{i=1}^{N} \delta_{x_{i}-x} .
$$

We wish to show that $P_{N}$ is tight. Indeed, since $\mathcal{X}(A)$ is Polish, Prokhorov’s theorem will then imply the existence of a convergent subsequence for the topology on $\mathcal{X}(A)$. Let now $\mathcal{N}_{k}$ denote the map $\mathcal{C} \mapsto|\mathcal{C}|\left(\square_{k}\right)$, i.e. $\mathcal{N}_{k}(\mathcal{C})$ gives the number of points of $X$ in $\square_{k}$. By (1.19), we have that for any $k$, if $M$ is large enough,

$$
\mathbb{P}_{N, \beta}\left(\mathcal{N}_{k}\left(\left\{x_{1}-x, \ldots, x_{N}-x\right\}\right) \geq M k^{\mathrm{d}}\right) \leq \exp \left(-C_{\beta} M^{2} k^{\mathrm{d}+2}\right)
$$

or in other words, by definition of $P_{N}$,

$$
P_{N}\left(\mathcal{N}_{k}(\mathcal{C}) \geq M R^{\mathrm{d}}\right) \leq \exp \left(-C_{\beta} M^{2} k^{\mathrm{d}+2}\right) .
$$

It follows that letting $K_{M}=\cap_{k=1}^{\infty}\left\{\mathcal{C}, \mathcal{N}_{k}(\mathcal{C}) \leq M R^{\mathrm{d}}\right\}$,

$$
P_{N}\left(K_{M}\right) \geq 1-\frac{1}{M},
$$

hence to conclude that $P_{N}$ is tight, it suffices to justify that $K_{M}$ is compact in $\mathcal{X}\left(\mathbb{R}^{\mathrm{d}}\right)$. Let $\left(\mathcal{C}_{n}\right)_{n}$ be a sequence of point configurations in $K_{M}$. By definition $\left|\mathcal{C}_{n}\right|\left(\square_{k}\right)$ is bounded uniformly by some $p_{k}$ independent of $n$ for each $k$, hence by compactness of $\square_{k}^{p_{k}}$, we may find a subsequence such that $\mathcal{C}_{n}$ converges in $\mathcal{X}\left(\square_{1}\right)$, and by diagonal extraction we may find a subsequence of $n$ such that $\mathcal{C}_{n}$ converges in $\mathcal{X}\left(\square_{k}\right)$ for each $k$. By definition of the distance (5.19), this implies that (after extraction) $\mathcal{C}_{n}$ converges in $\mathcal{X}\left(\mathbb{R}^{\mathrm{d}}\right)$. This proves that $K_{M}$ is compact and finishes the proof of convergence of $P_{N}$ up to extraction.

The fact that the points are simple under the limiting process is a consequence of (1.21). The finiteness of the moments of all order then follows in view of the bound of all moments of the number of points, provided by (1.19).

## 6. Leveraging on the local laws: free energy estimates

### 6.1. An almost additivity result

We next prove a general subadditivity result that makes use of the local laws. Comparing it with the a priori superadditivity result of (3.8) gives additivity up to an error.

**Proposition 6.1**. Assume that $0<m \leq \mu \leq \Lambda$ in $\Sigma$. Assume $\widehat{U}$ is a subset of $\Sigma$ at distance $d \geq d_{0}$ from $\partial \Sigma$ with $d_{0}$ as in (5.3), and is a disjoint union of $p$ hyperrectangles $Q_{i}$ belonging to $\mathcal{Q}_{R}$, with $R \geq \rho_{\beta}$ satisfying

$$
R \geq \rho_{\beta}+\left(\frac{1}{\beta \chi(\beta)} \log \frac{R^{\mathrm{d}-1}}{\rho_{\beta}^{\mathrm{d}-1}}\right)^{\frac{1}{\mathrm{~d}}}
$$

and in addition, if $\mathrm{d} \geq 4$,

$$
R \geq \max \left(\beta^{\frac{1}{\mathrm{~d}-2}-1}, 1\right) N^{\frac{1}{\mathrm{~d}}} d^{-1} .
$$

Then there exists $C$, depending only on $\mathrm{d}, m$ and $\Lambda$, such that

$$
\begin{aligned}
& \left|\log \mathrm{K}\left(\mathbb{R}^{\mathrm{d}}\right)-\left(\log \mathrm{K}\left(\mathbb{R}^{\mathrm{d}} \backslash \widehat{U}\right)+\sum_{i=1}^{p} \log \mathrm{~K}\left(Q_{i}\right)\right)\right| \\
& \quad \leq C p\left(\beta R^{\mathrm{d}-1} \rho_{\beta} \chi(\beta)+\beta^{1-\frac{1}{\mathrm{~d}}} \chi(\beta)^{1-\frac{1}{\mathrm{~d}}}\left(\log \frac{R}{\rho_{\beta}}\right)^{\frac{1}{\mathrm{~d}}} R^{\mathrm{d}-1}\right) .
\end{aligned}
$$

If $U$ is a subset of $\Sigma$ equal to a disjoint union of $p$ hyperrectangles $Q_{i}$ belonging to $\mathcal{Q}_{R}$, with $R \geq \rho_{\beta}$ satisfying (6.1), $N_{i}=\mu\left(Q_{i}\right)$, then we have, with $C$ as above,

$$
\left|\log \mathrm{K}(U)-\sum_{i=1}^{p} \log \mathrm{~K}\left(Q_{i}\right)\right| \leq C p\left(\beta R^{\mathrm{d}-1} \chi(\beta) \rho_{\beta}+\beta^{1-\frac{1}{\mathrm{~d}}} \chi(\beta)^{1-\frac{1}{\mathrm{~d}}}\left(\log \frac{R}{\rho_{\beta}}\right)^{\frac{1}{\mathrm{~d}}} R^{\mathrm{d}-1}\right) .
$$

> [!proof]- Proof
> We will only prove upper bounds for $\log \mathrm{K}\left(\mathbb{R}^{d}\right)$ and $\log \mathrm{K}(U)$, since the matching lower bounds are direct consequences of (3.8), Stirling’s formula and the control (6.8) below.
>
> We recall that the local laws hold down to scale $\rho_{\beta}$ in $U=\mathbb{R}^{\mathrm{d}}$. In particular, for any cube □

 in $\widehat{U}$ of size $r \geq \rho_{\beta}$, we have

$$
\log \mathbb{E}_{Q\left(\mathbb{R}^{\mathrm{d}}\right)}\left(\exp \left(\frac{1}{2 C} \beta \int_{\square}\left|\nabla u_{\widetilde{\mathrm{r}}}\right|^{2}\right)\right) \leq C r^{\mathrm{d}} \beta \chi(\beta) .
$$

Let $Q_{1}$ be the first rectangle in the list, and let us denote by $n$ the number of points a configuration has in $Q_{1}$ and by $\mathrm{n}=\mu\left(Q_{1}\right)$. Let us also define

$$
\widehat{Q}_{1}:=\left\{x \in Q_{1}, \operatorname{dist}\left(x, \partial Q_{1}\right) \leq r\right\}
$$

and

$$
\mathcal{B}:=\left\{X_{N} \in\left(\mathbb{R}^{\mathrm{d}}\right)^{N}:|n-\mathrm{n}| \leq \varepsilon, \quad \sup _{x} \int_{\widehat{Q}_{1} \cap \square_{r}(x)}\left|\nabla u_{\widetilde{\mathrm{r}}}\right|^{2} \leq M \chi(\beta) r^{\mathrm{d}}\right\}
$$

where we let

$$
\varepsilon:=M\left(R^{\mathrm{d}-1} \sqrt{\chi(\beta) \rho_{\beta}}\right)
$$

and $M>0$ is to be selected below. The first condition $|n-\mathrm{n}| \leq \varepsilon$ in the definition of $\mathcal{B}$ has large probability in view of (5.14). For the second condition, by a covering argument we have $\frac{R^{\mathrm{d}-1}}{r^{\mathrm{d}-1}}$ conditions to satisfy and each of them has probability of the complement bounded by $\exp \left(-M \beta \chi(\beta) r^{\mathrm{d}}\right)$ if $M$ is large enough, in view of (6.5). Using a union bound we thus have

$$
\mathbf{Q}\left(\mathbb{R}^{\mathrm{d}}\right)\left[\mathcal{B}^{c}\right] \leq \frac{R^{\mathrm{d}-1}}{r^{\mathrm{d}-1}} \exp \left(-M \beta \chi(\beta) r^{\mathrm{d}}\right)
$$

and this is $\leq \frac{1}{2}$ if

$$
\frac{R^{\mathrm{d}-1}}{r^{\mathrm{d}-1}} \exp \left(-M \beta \chi(\beta) r^{\mathrm{d}}\right) \leq \frac{1}{2}
$$

so we choose

$$
r=M \rho_{\beta}+\left(\frac{1}{\beta \chi(\beta)} \log \frac{R^{\mathrm{d}-1}}{\rho_{\beta}^{\mathrm{d}-1}}\right)^{\frac{1}{\mathrm{~d}}}
$$

which satisfies the condition if $M$ is large enough. It follows that

$$
N^{-N} \int_{\mathcal{B}^{c}} \exp (-\beta \mathrm{F}(\cdot)) d \mu^{\otimes N}=\mathrm{Q}\left(\mathbb{R}^{\mathrm{d}}\right)\left[\mathcal{B}^{c}\right] \mathrm{K}\left(\mathbb{R}^{\mathrm{d}}\right) \leq \frac{1}{2} \mathrm{~K}\left(\mathbb{R}^{\mathrm{d}}\right) .
$$

We thus have

$$
\begin{aligned}
& \frac{N^{N}}{2} \mathrm{~K}\left(\mathbb{R}^{\mathrm{d}}\right) \leq \int_{\mathcal{B}} \exp (-\beta \mathrm{F}(\cdot)) d \mu^{\otimes N} \\
& \quad \leq \sum_{n=\mathrm{n}-\varepsilon}^{\mathrm{n}+\varepsilon} \frac{N!}{n!(N-n)!} \int_{\mathcal{B}} \exp \left(-\beta \mathrm{H}_{\mathbb{R}^{\mathrm{d}}}\left(\cdot, Q_{1}\right)\right) d \mu^{\otimes n} \int_{\mathcal{B}} \exp \left(-\beta \mathrm{H}_{\mathbb{R}^{\mathrm{d}}}\left(\cdot, \mathbb{R}^{\mathrm{d}} \backslash Q_{1}\right)\right) d \mu^{\otimes(N-n)},
\end{aligned}
$$

where for the second line we subdivided the event over the possible values of $n$ and applied (3.2).

We now apply the results of Corollary 4.3 with $L=r$ to $Q_{1}$ and $\mathbb{R}^{\mathbf{d}} \backslash Q_{1}$, combined with Remark 4.4. For that we check that (4.20) is satisfied since $r \geq \rho_{\beta}$, and obtain

$$
\begin{aligned}
\mathrm{K}\left(\mathbb{R}^{\mathrm{d}}\right) \leq & 2 \mathrm{~K}\left(Q_{1}\right) \mathrm{K}\left(\mathbb{R}^{\mathrm{d}} \backslash Q_{1}\right) \sum_{n=\mathrm{n}-\varepsilon}^{\mathrm{n}+\varepsilon} \frac{N!N^{-N}}{n!(N-n)!} n^{n}(N-n)^{N-n} \\
& \times \exp \left(C \beta\left(R^{\mathrm{d}-1} r \chi(\beta) M+\varepsilon\right)+\frac{M^{2} \chi(\beta)^{2} R^{\mathrm{d}-1}}{r}\right) .
\end{aligned}
$$

Next, using Stirling’s formula we have

$$
\frac{N!N^{-N} n^{n}(N-n)^{N-n}}{n!(N-n)!} \leq C \sqrt{\frac{N}{2 \pi n(N-n)}} \leq C
$$

and we deduce

$$
\begin{aligned}
& \log \mathrm{K}\left(\mathbb{R}^{\mathrm{d}}\right) \\
& \quad \leq \log \mathrm{K}\left(Q_{1}\right)+\log \mathrm{K}\left(\mathbb{R}^{\mathrm{d}} \backslash Q_{1}\right)+C+\log \varepsilon+\beta\left(M R^{\mathrm{d}-1} r \chi(\beta)+\varepsilon\right)+\frac{M^{2} \chi(\beta)^{2} R^{\mathrm{d}-1}}{r} .
\end{aligned}
$$

Since

$$
r \geq \rho_{\beta} \geq \max \left(1, \chi(\beta)^{\frac{1}{2}} \beta^{-\frac{1}{2}}\right) \geq 1
$$

we have $\frac{\chi(\beta)}{r} \leq \beta r$ so we may absorb the last term. Also, since $r \geq \rho_{\beta} \geq 1$ and $\chi(\beta) \geq 1$, by definition of $\varepsilon$ we may absorb $\varepsilon$ into $M R^{\mathrm{d}-1} r \chi(\beta)$. Since $R \geq \rho_{\beta} \geq \sqrt{\chi(\beta)}$, we have $R^{\mathrm{d}-1} \sqrt{\chi(\beta) \rho_{\beta}} \leq C R^{\mathrm{d}}$, so inserting the definition of $r$, we find

$$
\begin{aligned}
& \log \mathrm{K}\left(\mathbb{R}^{\mathrm{d}}\right) \\
& \leq \log \mathrm{K}\left(Q_{1}\right)+\log \mathrm{K}\left(U \backslash Q_{1}\right)+C \log R+C \beta R^{\mathrm{d}-1} \rho_{\beta} \chi(\beta)+C \beta^{1-\frac{1}{\mathrm{~d}}} R^{\mathrm{d}-1}\left(\log \frac{R}{\rho_{\beta}}\right)^{\frac{1}{\mathrm{~d}}} \chi(\beta)^{1-\frac{1}{\mathrm{~d}}}
\end{aligned}
$$

Finally, since $R \geq \rho_{\beta} \geq C \chi(\beta)^{\frac{1}{2}} \beta^{-\frac{1}{2}}$ we have that, for every $R \geq \rho_{\beta}$,

$$
\log R \leq C \beta \chi(\beta) \rho_{\beta} R^{\mathrm{d}-1},
$$

which allows us to absorb the $\log R$ term into the others. We may now iterate this by bounding $\log \mathrm{K}\left(\mathbb{R}^{\mathrm{d}} \backslash \cup_{i=1}^{j} Q_{i}\right)$ in the same way thanks to the local laws up to the boundary of Proposition 5.1. For this we check that for every $j \leq p$, $\mathbb{R}^{\mathrm{d}} \backslash \cup_{i=1}^{j} Q_{i}$ is a set satisfying the assumptions of the proposition, in particular (5.1): indeed,

$$
\mu\left(\mathbb{R}^{\mathrm{d}} \backslash \cup_{i=1}^{j} Q_{i}\right) \geq \frac{m d N^{1-\frac{1}{\mathrm{~d}}}}{C}
$$

where we recall $d \geq d_{0}$, while

$$
\left|\partial\left(\mathbb{R}^{\mathrm{d}} \backslash \cup_{i=1}^{j} Q_{i}\right)\right| \leq C p R^{\mathrm{d}-1} \leq C \frac{N}{R^{\mathrm{d}}} R^{\mathrm{d}-1}=C \frac{N}{R}
$$

hence the condition (5.1) if (6.2) holds. This yields (6.3). The proof of (6.4) is analogous, using that the local laws hold up to the boundary for $\mathrm{Q}(U)$ and that for any union of hyperrectangles in $\mathcal{Q}_{R}$ with $R \geq \rho_{\beta}$ we have $\min \left(1, \beta^{\frac{1}{\mathrm{~d}-2}}\right)|\partial U| \leq$ $C \beta \mu(U)$, for some $C>0$ depending only on $\mathrm{d}, m, \Lambda$, hence (5.1) is also satisfied. $\square$

### 6.2. Free energy for uniform densities on hyperrectangles: proof of Theorem 2

We are now ready to compute $\log \mathrm{K}\left(Q_{R}\right)$ when the density is constant in a rectangle $Q_{R}$, taking advantage of the superaddivity of $\log \mathrm{K}$ and the almost additivity provided by (6.4). We reintroduce the $\mu$ dependence in the notation $\mathrm{K}(U, \mu)$.

**Proposition 6.2**. There exists a function $f_{\mathrm{d}}$ on $(0,+\infty]$ and a constant $C>0$, depending only on d , such that the following hold:

- -  for every $\beta>0$,

  

$$
-C \leq f_{\mathrm{d}}(\beta) \leq C \chi(\beta) .
$$

- -  $f_{\mathrm{d}}$ is locally Lipschitz in $(0,+\infty)$ with

$$
\left|f_{\mathrm{d}}^{\prime}(\beta)\right| \leq \frac{C \chi(\beta)}{\beta} .
$$

- -  if $Q_{R} \in \mathcal{Q}_{R}$ and $R \geq \rho_{\beta}$ satisfies

$$
R \geq \rho_{\beta}+\left(\frac{1}{\beta \chi(\beta)} \log \frac{R^{\mathrm{d}-1}}{\rho_{\beta}^{\mathrm{d}-1}}\right)^{\frac{1}{\mathrm{~d}}},
$$

then

$$
\left|\frac{\log \mathrm{K}\left(Q_{R}, 1\right)}{\beta\left|Q_{R}\right|}+f_{\mathrm{d}}(\beta)\right| \leq C\left(\frac{\chi(\beta)}{R}\left(\rho_{\beta}+\beta^{-\frac{1}{\mathrm{~d}}} \chi(\beta)^{-\frac{1}{\mathrm{~d}}} \log ^{\frac{1}{\mathrm{~d}}} \frac{R}{\rho_{\beta}}\right)\right) .
$$

> [!proof]- Proof
> We first start by treating the case of a cube $\square_{R}$ with $R^{\mathrm{d}}$ integer. In view of (3.8), we have
>
> $$
> \frac{1}{\beta} \log \mathrm{~K}\left(\square_{2 R}, 1\right) \geq O\left(\frac{\log N}{\beta}\right)+\frac{2^{\mathrm{d}}}{\beta} \log \mathrm{~K}\left(\square_{R}, 1\right) .
> $$
>
> Thus, denoting $\phi(R)=\frac{\log \mathrm{K}\left(\square_{R}, 1\right)}{\beta R^{\mathrm{d}}}$, this means that
>
> $$
> \phi(2 R) \geq \phi(R)+O\left(\frac{\log R}{\beta R^{\mathrm{d}}}\right)
> $$
>
> and summing these relations we have
>
> $$
> \phi(\infty) \geq \phi(R)+O\left(\sum_{k=1}^{\infty} \frac{\log R}{\beta 2^{k} R}\right),
> $$
>
> that is,
>
> $$
> \phi(R) \leq \phi(\infty)+O\left(\frac{\log R}{\beta R^{\mathrm{d}}}\right) .
> $$
>
> On the other hand, in view of (6.4), we have
>
> $$
> \mathrm{K}\left(\square_{2 R}, 1\right) \leq 2^{\mathrm{d}} \log \mathrm{~K}\left(\square_{R}, 1\right)+C \beta R^{\mathrm{d}}\left(\frac{\chi(\beta)}{R}\left(\rho_{\beta}+\beta^{-\frac{1}{\mathrm{~d}}} \chi(\beta)^{-\frac{1}{\mathrm{~d}}} \log ^{\frac{1}{\mathrm{~d}}} \frac{R}{\rho_{\beta}}\right)\right),
> $$
>
> that is,
>
> $$
> \phi(2 R) \leq \phi(R)+C\left(\frac{\chi(\beta)}{R}\left(\rho_{\beta}+\beta^{-\frac{1}{\mathrm{~d}}} \chi(\beta)^{-\frac{1}{\mathrm{~d}}} \log ^{\frac{1}{\mathrm{~d}}} \frac{R}{\rho_{\beta}}\right)\right) .
> $$
>
> Summing these relations, we conclude just as above that
>
> $$
> \phi(\infty) \leq \phi(R)+O\left(\frac{\chi(\beta)}{R}\left(\rho_{\beta}+\beta^{-\frac{1}{\mathrm{~d}}} \chi(\beta)^{-\frac{1}{\mathrm{~d}}} \log ^{\frac{1}{\mathrm{~d}}} \frac{R}{\rho_{\beta}}\right)\right) .
> $$
>
> Denoting by $-f_{\mathrm{d}}(\beta)$ the value $\phi(\infty)$ and recalling (6.8), we have the desired bounds for $Q_{R}=\square_{R}$ by combining (6.12) and (6.14). We may then generalize to $Q_{R} \in \mathcal{Q}_{R}$ by another application of the sub/superaddivity of (3.8) and (6.4) and the a priori bounds (3.10) and (3.13).
>
> In view of (3.10) and (3.13) applied with $\mu=1$ and $U=\square_{R}$, we also have $-C \chi(\beta) \leq$ $\phi(R) \leq C$ with $C$ independent of $\beta$. This implies that $-C \leq f_{\mathrm{d}}(\beta) \leq C \chi(\beta)$.
>
> To prove that $f_{\mathrm{d}}$ is locally Lipschitz, let us temporarily highlight the $\beta$-dependence and compute
>
> $$
> \begin{aligned}
> \log \frac{\mathrm{K}^{\beta+\delta}\left(\square_{R}\right)}{\mathrm{K}^{\beta}\left(\square_{R}\right)} & =\log \mathbb{E}_{\mathrm{Q}\left(\square_{R}\right)}\left(\exp \left(-\delta \mathrm{F}\left(\cdot, \square_{R}\right)\right)\right) \\
> & \leq \frac{2|\delta|}{\beta} \log \mathbb{E}_{\mathrm{Q}\left(\square_{R}\right)}\left(\exp \left(\frac{1}{2} \beta \mathrm{~F}\left(\cdot, \square_{R}\right)\right)\right) \\
> & \leq C|\delta| \chi(\beta) R^{\mathrm{d}},
> \end{aligned}
> $$
>
> using Hölder’s inequality and (5.4). Dividing by $\beta R^{\mathrm{d}}$ and sending $R \rightarrow \infty$ yields (6.10). $\square$



The proof of Theorem 2 is now complete. We may scale the formula (6.11) to obtain the limit for any uniform density: we have if $Q \in \mathcal{Q}_{R}$ and $Q^{\prime}=m^{\frac{1}{\mathrm{~d}}} Q$.

$$
\mathrm{F}\left(X_{N}, m, Q\right)= \begin{cases}m^{1-\frac{2}{\mathrm{~d}} \mathrm{~F}}\left(m^{\frac{1}{\mathrm{~d}}} X_{N}, 1, Q^{\prime}\right) & \text { if } \mathrm{d} \geq 3, \\ \mathrm{~F}\left(m^{\frac{1}{\mathrm{~d}}} X_{N}, 1, Q^{\prime}\right)-\frac{m|Q|}{4} \log m & \text { if } \mathrm{d}=2 .\end{cases}
$$

Thus, highlighting the $\beta$ dependence, we have that

$$
\mathrm{K}^{\beta}(Q, m)=m^{-m|Q|} \mathrm{K}^{\beta m^{1-\frac{2}{\mathrm{~d}}}}\left(Q^{\prime}, 1\right) \exp \left(\frac{\beta}{4}|Q| m \log m \mathbf{1}_{\mathrm{d}=2}\right) .
$$

It follows that

$$
\frac{\log \mathrm{K}^{\beta}(Q, m)}{\beta|Q|}=m^{2-\frac{2}{\mathrm{~d}}} \frac{\log \mathrm{~K}^{\beta m^{1-\frac{2}{\mathrm{~d}}}}\left(Q^{\prime}, 1\right)}{\beta m^{1-\frac{2}{\mathrm{~d}}}\left|Q^{\prime}\right|}+\frac{1}{\beta}\left(-m \log m+\frac{\beta}{4} m \log m \mathbf{1}_{\mathrm{d}=2}\right) .
$$

Using the result (6.11), we deduce that

$$
\begin{aligned}
\frac{\log \mathrm{K}^{\beta}\left(Q_{R}, m\right)}{\beta\left|Q_{R}\right|}=- & m^{2-\frac{2}{\mathrm{~d}}} f_{\mathrm{d}}\left(\beta m^{1-\frac{2}{\mathrm{~d}}}\right)-\frac{m}{\beta} \log m+\frac{1}{4} m(\log m) \mathbf{1}_{\mathrm{d}=2} \\
& +O\left(\frac{\chi(\beta)}{R}\left(\rho_{\beta}+\beta^{-\frac{1}{\mathrm{~d}}} \chi(\beta)^{-\frac{1}{\mathrm{~d}}} \log ^{\frac{1}{\mathrm{~d}}} \frac{R}{\rho_{\beta}}\right)\right),
\end{aligned}
$$

where the implicit constant in the $O(\cdot)$ depends only on d and $m$.

### 6.3. Case of a varying $\mu$

In \[Se3\] we will obtain precise expansions for the expansion of log K when $\mu$ varies, however in preparation for Theorem 3, we give a first rougher estimate that we deduce from (6.15) combined with (6.3). For this, we will need to assume some regularity of $\mu$.

**Lemma 6.3**. Assume $\mu\left(Q_{R}\right)$ is an integer. Let $\bar{\mu}$ be another measure with $\bar{\mu}\left(Q_{R}\right)=\mu\left(Q_{R}\right)$ and assume that both $\mu$ and $\bar{\mu}$ have densities bounded below by $m$ and above by $\Lambda$. Then there exists $C>0$ depending only on $\mathrm{d}, m$ and $\Lambda$ such that

$$
\begin{aligned}
\left|\log \frac{\mathrm{K}\left(Q_{R}, \mu\right)}{\mathrm{K}\left(Q_{R}, \bar{\mu}\right)}\right| \leq & C \beta R^{\mathrm{d}+2}\|\mu-\bar{\mu}\|_{L^{\infty}\left(Q_{R}\right)}^{2}+C\|\mu-\bar{\mu}\|_{L^{\infty}\left(Q_{R}\right)}\left(\beta \sqrt{\chi(\beta)} R^{\mathrm{d}+1}+R^{\mathrm{d}}\right) \\
& +C\|\mu\|_{C^{0, \kappa}} \sqrt{\chi(\beta)} R^{\mathrm{d}}+\frac{C}{\beta} .
\end{aligned}
$$

> [!proof]- Proof
> Let us denote $\bar{N}=\mu\left(Q_{R}\right)$. Let $\mathrm{Q}\left(Q_{R}\right)$ denote the Gibbs measure for the density $\bar{\mu}$. We have
>
> $$
> \frac{\mathrm{K}\left(Q_{R}, \mu\right)}{\mathrm{K}\left(Q_{R}, \bar{\mu}\right)}=\mathbb{E}_{\mathrm{Q}\left(Q_{R}\right)}\left(\exp \left(\beta\left(\mathrm{F}\left(X_{\bar{N}}, \bar{\mu}\right)-\mathrm{F}\left(X_{\bar{N}}, \mu\right)\right)+\sum_{i=1}^{\bar{N}}(\log \mu-\log \bar{\mu})\left(x_{i}\right)\right)\right) .
> $$
>
> Then from (2.21) we have
>
> $$
> \left|\mathrm{F}\left(X_{\bar{N}}, \bar{\mu}, Q_{R}\right)-\mathrm{F}\left(X_{\bar{N}}, \mu, Q_{R}\right)\right| \leq \int_{Q_{R}}|\nabla w|^{2}+2 \int_{Q_{R}}|\nabla w|\left|\nabla u_{\widehat{\mathrm{r}}}\right|+\|\mu-\bar{\mu}\|_{L^{\infty}} \sum_{i=1}^{\bar{N}} \int\left|\mathrm{f}_{\hat{\mathrm{r}}_{i}}\right|,
> $$
>
> where $u$ is the solution to (2.22) with $\bar{\mu}$, and $w$ is the mean-zero solution to
>
> $$
> \begin{cases}-\Delta w=\mu-\bar{\mu} & \text { in } Q_{R} \\ \frac{\partial w}{\partial \nu}=0 & \text { on } \partial Q_{R} .\end{cases}
> $$
>
> Using (B.8) and since $\widetilde{\mathrm{r}}=\widehat{\mathrm{r}}$ in this instance, we have
>
> $$
> \int_{Q_{R}}\left|\nabla u_{\widehat{\mathrm{r}}}\right|^{2} \leq C\left(\mathrm{~F}\left(X_{\bar{N}}, Q_{R}, \bar{\mu}\right)+C R^{\mathrm{d}}\right)
> $$
>
> while testing (6.17) against $w$ and using Poincaré’s inequality allows to show that
>
> $$
> \int_{Q_{R}}|\nabla w|^{2} \leq C R^{\mathrm{d}+2}\|\mu-\bar{\mu}\|_{L^{\infty}\left(Q_{R}\right)}^{2},
> $$
>
> and the third term can be bounded by $R^{\mathrm{d}}\|\mu-\bar{\mu}\|_{L^{\infty}\left(Q_{R}\right)}$ using that
>
> $$
> \int_{\mathbb{R}^{d}}\left|\mathbf{f}_{\alpha}\right| \leq C \alpha^{2}
> $$
>
> with $C$ depending only on d. For the $\log \mu$ terms we write
>
> $$
> \sum_{i=1}^{\bar{N}}(\log \mu-\log \bar{\mu})\left(x_{i}\right)=\int_{Q_{R}}(\log \mu-\log \bar{\mu}) d \bar{\mu}+\int_{Q_{R}}(\log \mu-\log \bar{\mu}) d\left(\sum_{i=1}^{\bar{N}} \delta_{x_{i}}-\bar{\mu}\right)
> $$
>
> Let us denote $\omega_{\bar{N}}$ for $\sum_{i=1}^{\bar{N}} \delta_{x_{i}}-\bar{\mu}$. By interpolation between Hölder spaces we have
>
> $$
> \left\|\omega_{\bar{N}}\right\|_{\left(C^{0, \kappa}\right)^{*}} \leq\left\|\omega_{\bar{N}}\right\|_{\left(C^{0}\right)^{*}}^{1-\kappa}\left\|\omega_{\bar{N}}\right\|_{\left(C^{0,1}\right)^{*}}^{\kappa} \leq C \bar{N}^{1-\kappa}\left\|\omega_{\bar{N}}\right\|_{\left(C^{0,1}\right)^{*}}^{\kappa} \leq C R^{\mathrm{d}(1-\kappa)}\left\|\omega_{\bar{N}}\right\|_{\left(C^{0,1}\right)^{*}}^{\kappa},
> $$
>
> hence using the local law (1.20) we have
>
> $$
> \left|\log \mathbb{E}_{\mathrm{Q}\left(Q_{R}\right)}\left(\exp \frac{\beta}{C}\left\|\omega_{\bar{N}}\right\|_{\left(C^{0, \kappa}\right)^{*}}^{2}\right)\right| \leq C \beta \chi(\beta) R^{2 \mathrm{~d}} .
> $$
>
> Using now that $x \leq \varepsilon \beta x^{2}+\frac{1}{4 \beta \varepsilon}$ we deduce that for every $\varepsilon \leq \frac{1}{C}$ with $C$ from the above inequality, we have
>
> $$
> \begin{aligned}
> &\left|\log \mathbb{E}_{\mathrm{Q}\left(Q_{R}\right)}\left(\exp \left(\int_{Q_{R}} \varphi \omega_{\bar{N}}\right)\right)\right| \leq \log \mathbb{E}_{\mathrm{Q}\left(Q_{R}\right)}\left(\exp \left(\varepsilon \beta\left(\int_{Q_{R}} \varphi \omega_{\bar{N}}\right)^{2}+\frac{1}{4 \beta \varepsilon}\right)\right) \\
> & \leq \frac{1}{4 \beta \varepsilon}+C \varepsilon \beta \chi(\beta) R^{2 \mathrm{~d}}\|\varphi\|_{C^{0, \kappa}}^{2}
> \end{aligned}
> $$
>
> where we have used Hölder’s inequality and (6.19). Optimizing over $\varepsilon \leq 1$ and applying to $\varphi=\log \mu-\log \bar{\mu}$, we deduce that
>
> $$
> \left|\log \mathbb{E}_{\mathrm{Q}\left(Q_{R}\right)}\left(\exp \left(\int_{Q_{R}}(\log \mu-\log \bar{\mu}) \omega_{\bar{N}}\right)\right)\right| \leq C\|\mu\|_{C^{0, \kappa}} \sqrt{\chi(\beta)} R^{\mathrm{d}}+\frac{C}{\beta} .
> $$
>
> It follows that
>
> $$
> \left|\log \mathbb{E}_{\mathrm{Q}\left(Q_{R}\right)}\left(\exp \left(\sum_{i=1}^{N}(\log \mu-\log \bar{\mu})\left(x_{i}\right)\right)\right)\right| \leq C R^{\mathrm{d}}\|\mu-\bar{\mu}\|_{L^{\infty}}+C\|\mu\|_{C^{0, \kappa}} \sqrt{\chi(\beta)} R^{\mathrm{d}}+\frac{C}{\beta} .
> $$
>
> Combining these estimates with the local law (5.4) we deduce that for every $\lambda$, we have
>
> $$
> \begin{aligned}
> \left|\log \frac{\mathrm{K}\left(Q_{R}, \mu\right)}{\mathrm{K}\left(Q_{R}, \bar{\mu}\right)}\right| \leq & C \lambda \beta \chi(\beta) R^{\mathrm{d}}+\left(\frac{C}{\lambda}+1\right) \beta R^{\mathrm{d}+2}\|\mu-\bar{\mu}\|_{L^{\infty}\left(Q_{R}\right)}^{2}+C \beta R^{\mathrm{d}}\|\mu-\bar{\mu}\|_{L^{\infty}} \\
> & +C R^{\mathrm{d}}\|\mu-\bar{\mu}\|_{L^{\infty}}+C\|\mu\|_{C^{0, \kappa}} \sqrt{\chi(\beta)} R^{\mathrm{d}}+\frac{C}{\beta} .
> \end{aligned}
> $$
>
> Optimizing over $\lambda$ yields the result. $\square$



**Proposition 6.4**. Assume $\|\mu\|_{C^{0, \kappa}} \leq C N^{-\frac{\kappa}{\mathrm{d}}}$ for some $\kappa>0$, and $R \gg \rho_{\beta}$ as $N \rightarrow \infty$. Then, as $N \rightarrow \infty$,

$$
\log \mathrm{K}\left(Q_{R}, \mu\right)=-\beta \int_{Q_{R}} \mu^{2-\frac{2}{\mathrm{~d}}} f_{\mathrm{d}}\left(\beta \mu^{1-\frac{2}{\mathrm{~d}}}\right)+\left(\frac{\beta}{4} \mathbf{1}_{\mathrm{d}=2}-1\right) \int_{Q_{R}} \mu \log \mu+o\left((1+\beta) R^{\mathrm{d}}\right),
$$

where the term $o(\cdot)$ on the right side is independent of $\beta$.

> [!proof]- Proof
> For any $r \in\left[\rho_{\beta}, R\right]$, we may partition $Q_{R}$ into cubes $Q_{i}$ belonging to $\mathcal{Q}_{r}$. In view of (6.4) we obtain
>
> $$
> \log \mathrm{K}\left(Q_{R}, \mu\right)=\sum_{i=1}^{p} \log \mathrm{~K}\left(Q_{i}, \mu\right)+O\left(\beta \chi(\beta) \frac{R^{\mathrm{d}}}{r}\left(\rho_{\beta}+\beta^{-\frac{1}{\mathrm{~d}}} \chi(\beta)^{-\frac{1}{\mathrm{~d}}} \log ^{\frac{1}{\mathrm{~d}}} \frac{r}{\rho_{\beta}}\right)\right) .
> $$
>
> Using (6.16), letting $\bar{\mu}_{i}$ denote the average of $\mu$ in $Q_{i}$, we then obtain
>
> $$
> \begin{aligned}
> \log \mathrm{K}\left(Q_{R}, \mu\right)=\sum_{i=1}^{p} & \log \mathrm{~K}\left(Q_{i}, \bar{\mu}_{i}\right)+O\left(\beta \chi(\beta) \frac{R^{\mathrm{d}}}{r}\left(\rho_{\beta}+\beta^{-\frac{1}{\mathrm{~d}}} \chi(\beta)^{-\frac{1}{\mathrm{~d}}} \log ^{\frac{1}{\mathrm{~d}}} \frac{r}{\rho_{\beta}}\right)\right) \\
> & +O\left(\beta R^{\mathrm{d}}\left(r^{2+2 \kappa} N^{-\frac{2 \kappa}{\mathrm{~d}}}+C N^{-\frac{\kappa}{\mathrm{d}}}\left(\sqrt{\chi(\beta)} r^{\kappa+1}+\frac{r^{\kappa} N^{-\frac{\kappa}{\mathrm{d}}}}{\beta}\right)\right)+\frac{1}{\beta}\right)
> \end{aligned}
> $$
>
> For $R \gg \rho_{\beta}$ we have $\frac{1}{\beta} \ll R^{\mathrm{d}}$ hence we check that we may choose $\rho_{\beta} \ll r \ll R$ such that the right-hand side errors are $o\left((1+\beta) R^{\mathrm{d}}\right)$. Inserting also (6.15) and using the Lipschitz bound on $f_{\mathrm{d}}$ (6.10), we obtain (6.20). $\square$



## 7. The Large Deviations Principle: the proof of Theorem 3

First we note that the assumption $\operatorname{dist}\left(x, \partial \operatorname{supp} \mu_{V}\right) \geq C \theta^{-1 / 2}$ and the fact that $\mu_{V} \in C^{0, \kappa}$ ensure in view of \[ASe\] that $\mu_{\theta}$ is also in $C^{0, \kappa}$ in $\square_{R}(x)$. Translated to the blown up scale, this gives us a bound by $C N^{-\kappa / \mathrm{d}}$ for the $C^{0, \kappa}$ norm of $\mu=\mu_{\theta}^{\prime}$ so that we may apply Proposition 6.4. Since we assumed that $R \ll N^{\frac{1}{\mathrm{~d}}}$ this also implies that, as $N \rightarrow \infty$,

$$
\left\|\mu-\mu_{V}\left(x_{0}\right)\right\|_{L^{\infty}\left(\square_{2 R}\left(N^{1 / \mathrm{d}} x_{0}\right)\right)} \leq o(1) .
$$

We consider $P$ a probability measure on infinite point configurations, stationary, with intensity $\mu_{V}\left(x_{0}\right)$, and $B(P, \varepsilon)$ a ball for some distance that metrizes the weak topology. By exponential tightness (see \[LS1, Sec. 4\]) it suffices to prove a weak LDP, i.e. relative to balls $B(P, \varepsilon)$.

We thus focus on proving upper and lower bounds on $\log \mathfrak{P}_{N, \beta}^{x_{0}, R}(B(P, \varepsilon))$. For simplicity, let us denote $\square_{R}$ for $\square_{R}\left(N^{1 / \mathrm{d}} x_{0}\right)$. Step 1: reducing to good number of points and good energy. Since $R$ is large enough, we may include $\square_{R}$ in a hyperrectangle $Q_{R} \in \mathcal{Q}_{R}$ such that $\left|Q_{R}\right|-\left|\square_{R}\right|=O\left(R^{\mathrm{d}-1}\right)=o\left(R^{\mathrm{d}}\right)$.

Let us denote by $n$ the number of points a configuration has in $Q_{R}$ and by $\mathrm{n}=\mu\left(Q_{R}\right)$ which is an integer. Since we assume $R \gg \rho_{\beta} \geq C \max \left(\beta^{-\frac{1}{2}} \chi(\beta)^{\frac{1}{2}}, 1\right)$, for $\sigma$ small enough we have $R^{2-3 \sigma} \geq \chi(\beta)$ hence in view of the local law (1.19) and (5.16) we may write that for some $\sigma>0$

$$
\mathbb{P}_{N, \beta}\left(|n-\mathrm{n}| \geq R^{\mathrm{d}-\sigma}\right) \leq \exp \left(-C \beta R^{\mathrm{d}+1}\right)
$$

and

$$
\mathbb{P}_{N, \beta}\left(\sup _{x} \int_{\square_{R^{1+\sigma / \mathrm{d}}}}\left|\nabla \widetilde{\widetilde{r}}^{2}\right|^{2} \geq C \chi(\beta) R^{\mathrm{d}+\sigma}\right) \leq \exp \left(-\chi(\beta) \beta R^{\mathrm{d}+\sigma}\right)
$$

for some $C$ large enough independent of $R$ and $\beta$. Hence we may restrict the study to the event

$$
\mathcal{B}=\left\{|n-\mathrm{n}| \leq R^{\mathrm{d}-\sigma}, \sup _{x} \int_{\square_{R^{1+\sigma / \mathrm{d}}}}\left|\nabla u_{\widetilde{\mathrm{r}}}\right|^{2} \leq \chi(\beta) R^{\mathrm{d}+\sigma}\right\},
$$

since the complement has a probability which is negligible in the speed we are interested in.

Step 2: upper bound. We recall that $i_{N}^{x_{0}, R}$ is defined in (1.31). Using (3.3) and (3.2) (recall $\mathrm{G}=\mathrm{H}_{\mathbb{R}^{\mathrm{d}}}$ ), we have

$$
\begin{aligned}
& \mathfrak{P}_{N, \beta}^{x_{0}, R}\left(B(P, \varepsilon) \cap i_{N}^{x_{0}, R}(\mathcal{B})\right) \\
& \quad=\frac{1}{N^{N} \mathrm{~K}\left(\mathbb{R}^{\mathrm{d}}\right)} \int_{i_{N}^{x_{0}, R}\left(X_{N}\right) \in B(P, \varepsilon) \cap \mathcal{B}} \exp \left(-\beta G\left(X_{N}, \mathbb{R}^{\mathrm{d}}\right)\right) d \mu^{\otimes N}\left(X_{N}\right) \\
& \quad \leq \frac{1}{N^{N} \mathrm{~K}\left(\mathbb{R}^{\mathrm{d}}\right)} \int_{i_{N}^{x_{0}, R}\left(X_{N}\right) \in B(P, \varepsilon) \cap \mathcal{B}} \exp \left(-\beta \mathrm{G}\left(\left.X_{N}\right|_{Q_{R}}, Q_{R}\right)-\beta \mathrm{G}\left(\left.X_{N}\right|_{Q_{R}^{c}}, Q_{R}^{c}\right)\right) d \mu^{\otimes N}\left(X_{N}\right)
\end{aligned}
$$

Splitting up the events as in the proof of Proposition 5.1 with $n$ being the number of points of the configuration which belong to $Q_{R}$, and using that $i_{N}^{x_{0}, R}\left(X_{N}\right)$ depends only on the configuration in $\square_{R}$ hence in $Q_{R}$, we may then write

$$
\begin{aligned}
& \mathfrak{P}_{N, \beta}^{x_{0}, R}\left(B(P, \varepsilon) \cap i_{N}^{x_{0}, R}(\mathcal{B})\right) \\
& \leq \frac{1}{N^{N} \mathrm{~K}\left(\mathbb{R}^{\mathrm{d}}\right)} \sum_{n=\mathrm{n}-R^{\mathrm{d}-\sigma}}^{\mathrm{n}+R^{\mathrm{d}-\sigma}} \frac{N!}{n!(N-n)!} \int_{\mathcal{B}_{n} \cap\left(Q_{R}^{c}\right)^{N-n}} \exp \left(-\beta \mathrm{G}\left(\cdot, Q_{R}^{c}\right)\right) d \mu^{\otimes(N-n)} \\
& \quad \times \int_{i_{N}^{x_{0}, R}\left(X_{n}\right) \in B(P, \varepsilon)} \exp \left(-\beta \mathrm{G}\left(X_{n}, Q_{R}\right)\right) d \mu^{\otimes n}\left(X_{n}\right)
\end{aligned}
$$

where $\mathcal{B}_{n}$ is $\mathcal{B}$ intersected with the event that $X_{N}$ has $n$ points in $Q_{R}$. On the one hand, noting that $\mathrm{H}_{\mathbb{R}^{\mathrm{d}}}=\mathrm{G}$, (4.21) applied with $L$ such that $R \gg L \gg \rho_{\beta}$ and combined with Remark 4.4 yields

$$
\begin{aligned}
& \int_{\mathcal{B}_{n} \cap\left(Q_{R}^{c}\right)^{N-n}} \exp \left(-\beta \mathrm{G}\left(\cdot, Q_{R}^{c}\right)\right) d \mu^{\otimes(N-n)} \\
& \quad \leq \frac{(N-n)!(N-\mathrm{n})^{N-\mathrm{n}}}{(N-\mathrm{n})!} \mathrm{K}\left(Q_{R}^{c}\right) \exp \left(C(\beta \chi(\beta)+1) o\left(R^{\mathrm{d}}\right)\right),
\end{aligned}
$$

with $C$ independent of $\beta$. On the other hand, Proposition 2.4 in \[Le2\] (stated there for dimension 2 but extends with no change to general dimension) itself relying on \[GeZ, Theorem 3.1\] states that ${ }^{2}$ if $m=\lim _{R \rightarrow \infty} \frac{n}{R^{\mathrm{d}}}$ then

$$
\lim _{\varepsilon \rightarrow 0} \lim _{R \rightarrow \infty} \frac{1}{R^{\mathrm{d}}} \log \frac{1}{n!} \mathcal{L}^{\otimes n}\left\{i_{N}^{x_{0}, R}\left(X_{n}\right) \in B(P, \varepsilon)\right\}=-\left(\operatorname{ent}\left[P \mid \Pi^{m}\right]-m+m \log m\right) .
$$

Therefore, we have

$$
\lim _{\varepsilon \rightarrow 0} \lim _{R \rightarrow \infty} \frac{1}{R^{\mathrm{d}}} \log \frac{1}{n!} \mu^{\otimes n}\left\{i_{N}^{x_{0}, R}\left(X_{n}\right) \in B(P, \varepsilon)\right\}=-\left(\operatorname{ent}\left[P \mid \Pi^{m}\right]-m\right)
$$

with $m=\mu_{V}\left(x_{0}\right)$, in view of (7.1), the fact that $\mathrm{n}=\mu\left(Q_{R}\right)$ and $|n-\mathrm{n}|=o\left(R^{\mathrm{d}}\right)$. In what follows we continue to denote $m$ for either $\mu_{V}\left(x_{0}\right)$ or a generic point density (not to be confused with the lower bound for $\mu$ that we had been using so far in the paper).

Moreover, the lower semi-continuity of the energy and the characterization of G by (2.26), the fact that $\left|Q_{R}\right| \backslash\left|\square_{R}\right|=o\left(R^{\mathrm{d}}\right)$ ensure, see for instance \[PS, Prop. 5.2\] or proof of Proposition

> [!note]- Source note
> ${ }^{2}$ in fact the factor $\frac{1}{n!}$ was missing in \[LS1, Le2\]

4.6 in \[Le2\], that if $i_{N}^{x_{0}, R}\left(X_{n}\right) \in B(P, \varepsilon)$ then

$$
\liminf _{N \rightarrow \infty} \frac{1}{R^{\mathrm{d}}} \mathrm{G}\left(X_{n}, Q_{R}\right) \geq \frac{1}{2} \widetilde{\mathbb{W}}^{m}(P)-o_{\varepsilon}(1) .
$$

Combining these facts and inserting them into (7.4) leads to

$$
\begin{aligned}
& \mathfrak{P}_{N, \beta}^{x_{0}, R}\left(B(P, \varepsilon) \cap i_{N}^{x_{0}, R}(\mathcal{B})\right) \\
& \leq \exp \left(-R^{\mathrm{d}}\left(\frac{\beta}{2} \widetilde{\mathbb{W}}^{m}(P)+\operatorname{ent}\left[P \mid \Pi^{m}\right]-m+(1+\beta) o_{\varepsilon, N}(1)+C \beta \chi(\beta) R^{-\sigma}\right)\right) \\
& \quad \times \frac{1}{N^{N} \mathrm{~K}\left(\mathbb{R}^{\mathrm{d}}\right)} \sum_{n=\mathrm{n}-R^{\mathrm{d}-\sigma}}^{\mathrm{n}+R^{\mathrm{d}-\sigma}} \frac{N!}{(N-\mathrm{n})!}(N-\mathrm{n})^{N-\mathrm{n}} \mathrm{~K}\left(Q_{R}^{c}\right) .
\end{aligned}
$$

On the other hand using (3.8), we have

$$
\mathrm{K}\left(\mathbb{R}^{\mathrm{d}}\right) \geq \frac{N!N^{-N}}{\mathrm{n}!(N-\mathrm{n})!\mathrm{n}^{-\mathrm{n}}(N-\mathrm{n})^{-(N-\mathrm{n})}} \mathrm{K}\left(Q_{R}\right) \mathrm{K}\left(Q_{R}^{c}\right),
$$

and inserting this into (7.5), we find

$$
\begin{aligned}
& \mathfrak{P}_{N, \beta}^{x_{0}, R}\left(B(P, \varepsilon) \cap i_{N}^{x_{0}, R}(\mathcal{B})\right) \\
& \quad \leq R^{\mathrm{d}-\sigma} \exp \left(-R^{\mathrm{d}}\left(\frac{\beta}{2} \widetilde{\mathbb{W}}^{m}(P)+\operatorname{ent}\left[P \mid \Pi^{m}\right]-m+(1+\beta) o_{\varepsilon, N}(1)\right)\right) \mathrm{K}\left(Q_{R}\right)^{-1} \mathrm{n}!\mathrm{n}^{-\mathrm{n}} \\
& \quad \leq \exp \left(-R^{\mathrm{d}}\left(\frac{\beta}{2} \widetilde{\mathbb{W}}^{m}(P)+\operatorname{ent}\left[P \mid \Pi^{m}\right]-m+(1+\beta) o_{\varepsilon, N}(1)\right)\right) \mathrm{K}\left(Q_{R}\right)^{-1} \exp (-\mathrm{n}+o(\mathrm{n})),
\end{aligned}
$$

where we used Stirling’s formula and $R \gg \rho_{\beta}$. To estimate $\mathrm{K}\left(Q_{R}\right)$ we use (6.20) and the Lipschitz bound on $f_{\mathrm{d}}$ to write, using again (7.1)

$$
\log \mathrm{K}\left(Q_{R}\right)=-\beta\left|Q_{R}\right| m^{2-\frac{2}{\mathrm{~d}}} f_{\mathrm{d}}\left(\beta m^{1-\frac{2}{\mathrm{~d}}}\right)+\left(\frac{\beta}{4} \mathbf{1}_{\mathrm{d}=2}-1\right)\left|Q_{R}\right| m \log m+o\left((1+\beta) R^{\mathrm{d}}\right) .
$$

Since $\mathrm{n}=m\left|Q_{R}\right|+o\left(R^{\mathrm{d}}\right)$, we obtain

$$
\begin{aligned}
& \log \mathfrak{P}_{N, \beta}^{x_{0}, R}(B(P, \varepsilon)) \\
& \leq-R^{\mathrm{d}}\left(\frac{\beta}{2} \widetilde{\mathbb{W}}^{m}(P)+\operatorname{ent}\left[P \mid \Pi^{m}\right]-m^{2-\frac{2}{\mathrm{~d}}} \beta f_{\mathrm{d}}\left(\beta m^{1-\frac{2}{\mathrm{~d}}}\right)+\left(\frac{\beta}{4} \mathbf{1}_{\mathrm{d}=2}-1\right) m \log m\right) \\
& +(1+\beta) o_{\varepsilon, N}\left(R^{\mathrm{d}}\right)
\end{aligned}
$$

with $m=\mu_{V}\left(x_{0}\right)$, which concludes the upper bound. Step 3: lower bound. Retranscribed in our notation, \[Le2, Lemma 5.1\] shows that given any $P$ such that $\widetilde{\mathbb{W}}^{m}(P)+\operatorname{ent}\left[P \mid \Pi^{m}\right]$ is finite, we can construct a family $A$ of configurations $X_{\mathrm{n}}$ of n points in $Q_{R}$ such that $i_{N}^{x_{0}, R}\left(X_{\mathrm{n}}\right) \in B(P, \varepsilon)$ and

$$
\mathrm{F}\left(X_{\mathrm{n}}, Q_{R}\right) \leq R^{\mathrm{d}} \frac{\widetilde{\mathbb{W}}^{m}(P)}{2}+o\left(R^{\mathrm{d}}\right)
$$

uniformly on $A$, and

$$
\log \left(\frac{1}{\mathrm{n}!} \mathcal{L}^{\otimes \mathrm{n}}(A)\right) \geq-R^{\mathrm{d}}\left(\operatorname{ent}\left[P \mid \Pi^{m}\right]-m+m \log m\right)+o\left(R^{\mathrm{d}}\right)
$$

Applying this with $m=\mu_{V}\left(x_{0}\right)$, we may thus write with the help of (3.5)

$$
\begin{aligned}
& \mathfrak{P}_{N, \beta}^{x_{0}, R}(B(P, \varepsilon)) \\
& \quad=\frac{1}{N^{N} \mathrm{~K}\left(\mathbb{R}^{\mathrm{d}}\right)} \int_{i_{N}^{x_{0}, R}\left(X_{N}\right) \in B(P, \varepsilon)} \exp \left(-\beta \mathrm{F}\left(X_{N}, \mathbb{R}^{\mathrm{d}}\right)\right) d \mu^{\otimes N}\left(X_{N}\right) \\
& \geq \frac{1}{N^{N} \mathrm{~K}\left(\mathbb{R}^{\mathrm{d}}\right)} \frac{N!}{\mathrm{n}!(N-\mathrm{n})!} \int_{\left(Q_{R}^{c}\right)^{N-\mathrm{n}}} \exp \left(-\beta \mathrm{F}\left(\cdot, Q_{R}^{c}\right)\right) d \mu^{\otimes(N-\mathrm{n})}\left(X_{N}\right) \\
& \quad \times \int_{A} \exp \left(-\beta \mathrm{F}\left(X_{\mathrm{n}}, Q_{R}\right)\right) d \mu^{\otimes \mathrm{n}}\left(X_{\mathrm{n}}\right) \\
& =\frac{1}{N^{N} \mathrm{~K}\left(\mathbb{R}^{\mathrm{d}}\right)} \frac{N!(N-\mathrm{n})!(N-\mathrm{n})^{-(N-\mathrm{n})}}{} \mathrm{K}\left(Q_{R}^{c}\right) \int_{A} \exp \left(-\beta \mathrm{F}\left(X_{\mathrm{n}}, Q_{R}\right)\right) d \mu^{\otimes \mathrm{n}}\left(X_{\mathrm{n}}\right)
\end{aligned}
$$

But in view of (6.3) we have

$$
\log \mathrm{K}\left(\mathbb{R}^{\mathrm{d}}\right)=\log \mathrm{K}\left(Q_{R}\right)+\log \mathrm{K}\left(Q_{R}^{c}\right)+o\left((1+\beta \chi(\beta)) R^{\mathrm{d}}\right)
$$

so we find, using also Stirling’s formula, that

$$
\begin{aligned}
& \log \mathfrak{P}_{N, \beta}^{x_{0}, R}(B(P, \varepsilon)) \\
& \quad \geq-\mathrm{n}-\log \mathrm{K}\left(Q_{R}\right)-\frac{\beta}{2} R^{\mathrm{d}} \widetilde{\mathbb{W}}^{m}(P)+\beta o\left(R^{\mathrm{d}}\right)-R^{\mathrm{d}}\left(\operatorname{ent}\left[P \mid \Pi^{m}\right]-m\right)+o\left(R^{\mathrm{d}}\right)
\end{aligned}
$$

Inserting (7.6) to estimate $\mathrm{K}\left(Q_{R}\right)$, we obtain

$$
\begin{aligned}
\log \mathfrak{P}_{N, \beta}^{x_{0}, R} & (B(P, \varepsilon)) \\
\geq- & R^{\mathrm{d}}\left(\frac{\beta}{2} \widetilde{\mathbb{W}}^{m}(P)+\operatorname{ent}\left[P \mid \Pi^{m}\right]-\beta m^{2-\frac{2}{\mathrm{~d}}} f_{\mathrm{d}}\left(\beta m^{1-\frac{2}{\mathrm{~d}}}\right)+\left(\frac{\beta}{4} \mathbf{1}_{\mathrm{d}=2}-1\right) m \log m\right) \\
& \quad+(1+\beta) o_{\varepsilon, N}\left(R^{\mathrm{d}}\right)
\end{aligned}
$$

Applying this to $P$ a minimizer of $\beta \widetilde{\mathbb{W}}^{m}(P)+\operatorname{ent}\left[P \mid \Pi^{m}\right]$ we deduce that

$$
\inf _{P}\left(\frac{\beta}{2} \widetilde{\mathbb{W}}^{m}(P)+\operatorname{ent}\left[P \mid \Pi^{m}\right]\right) \geq \beta m^{2-\frac{2}{\mathrm{~d}}} f_{\mathrm{d}}\left(\beta m^{1-\frac{2}{\mathrm{~d}}}\right)+\left(1-\frac{\beta}{4} 1_{\mathrm{d}=2}\right) m \log m,
$$

with $m=\mu_{V}\left(x_{0}\right)$. We may write this for any $m$, thus deducing that

$$
\inf \mathcal{F}_{\beta}^{1} \geq \beta f_{\mathrm{d}}(\beta) .
$$

Step 4: conclusion. By exponential tightness (see \[LS1\]), we then upgrade the conclusions of the previous steps to a strong LDP result: for any Borel set $E$, it holds that, as $N \rightarrow \infty$,

$$
\begin{aligned}
\log & \mathfrak{P}_{N, \beta}^{x_{0}, R}(E) \\
\leq & -\inf _{\bar{E}} R^{\mathrm{d}}\left(\frac{\beta}{2} \widetilde{\mathbb{W}}^{m}(P)+\operatorname{ent}\left[P \mid \Pi^{m}\right]-\beta m^{2-\frac{2}{\mathrm{~d}}} f_{\mathrm{d}}\left(\beta m^{1-\frac{2}{\mathrm{~d}}}\right)+\left(\frac{\beta}{4} \mathbf{1}_{\mathrm{d}=2}-1\right) m \log m\right) \\
& +(1+\beta) o\left(R^{\mathrm{d}}\right)
\end{aligned}
$$

and

$$
\begin{aligned}
\log & \mathfrak{P}_{N, \beta}^{x_{0}, R}(E) \\
\geq & -\inf _{\stackrel{\circ}{E}} R^{\mathrm{d}}\left(\frac{\beta}{2} \widetilde{\mathbb{W}}^{m}(P)+\operatorname{ent}\left[P \mid \Pi^{m}\right]-\beta m^{2-\frac{2}{\mathrm{~d}}} f_{\mathrm{d}}\left(\beta m^{1-\frac{2}{\mathrm{~d}}}\right)+\left(\frac{\beta}{4} 1_{\mathrm{d}=2}-1\right) m \log m\right) \\
& +(1+\beta) o\left(R^{\mathrm{d}}\right)
\end{aligned}
$$

Applying this relation to $E$ equal the whole space, we find

$$
-\inf \left(\frac{\beta}{2} \widetilde{\mathbb{W}}^{m}(P)+\operatorname{ent}\left[P \mid \Pi^{m}\right]-\beta m^{2-\frac{2}{\mathrm{~d}}} f_{\mathrm{d}}\left(\beta m^{1-\frac{2}{\mathrm{~d}}}\right)+\frac{\beta}{4} m \log m \mathbf{1}_{\mathrm{d}=2}-m \log m\right) \geq 0 .
$$

When $m=1$ we find $\inf \mathcal{F}_{\beta}^{1} \leq \beta f_{\mathrm{d}}(\beta)$, which with (7.11) allows to prove the claim (which already follows from the result of \[LS1\]) that $\min \mathcal{F}_{\beta}^{1}=\beta f_{\mathrm{d}}(\beta)$. With the scaling properties of $\widetilde{\mathbb{W}}^{m}$ and ent $\left[\cdot \mid \Pi^{m}\right]$ with respect to $m$ (see \[LS1\]), we deduce that

$$
\inf \mathcal{F}_{\beta}^{m}=\beta m^{2-\frac{2}{\mathrm{~d}}} f_{\mathrm{d}}\left(\beta m^{1-\frac{2}{\mathrm{~d}}}\right)+\left(1-\frac{\beta}{4} \mathbf{1}_{\mathrm{d}=2}\right) m \log m .
$$

Inserting into (7.12) and (7.13), the stated LDP result follows if $\beta$ is fixed. The generalization to $\beta \rightarrow 0$ or $\beta \rightarrow \infty$ is straightforward from (7.7) and (7.10). This concludes the proof of Theorem 3.

## 8. The case of energy minimizers

To consider energy minimizers, we define an analogous quantity to the partition function

$$
\mathrm{K}^{\infty}(U, \mu)=\min _{X_{\bar{N}}} \mathrm{~F}\left(X_{\bar{N}}, U, \mu\right),
$$

with $\bar{N}=\mu(U)$. In view of (3.5) we have that if $U$ is partitioned into regions $Q_{i}$, with $\mu\left(Q_{i}\right)=N_{i}$ integer, then

$$
\mathbf{K}^{\infty}(U, \mu) \leq \sum_{i=1}^{p} \mathbf{K}^{\infty}\left(Q_{i}, \mu\right) .
$$

We have easy a priori bounds: if $\bar{N}=\mu(U)$

$$
-C \bar{N} \leq \mathrm{K}^{\infty}(U, \mu) \leq C \bar{N},
$$

with $C>0$ depending only on $\mathrm{d}, m$ and $\Lambda$. Indeed, the lower bound follows from (B.8), while for the upper bound, we may deduce from (3.13) applied with $\beta=1$ that there exists at least one $X_{\bar{N}} \in U^{\bar{N}}$ such that $\mathrm{F}\left(X_{\bar{N}}, U\right) \leq C \bar{N}$ for some $C$ large enough.

**Theorem 4**. (1) (Neumann problems in cubes) Let $\square_{R}$ be a cube of size $R$ with $R^{\mathrm{d}}=\bar{N}$ an integer. We have

$$
\left|\frac{\mathrm{K}^{\infty}\left(\square_{R}, 1\right)}{R^{\mathrm{d}}}-f_{\mathrm{d}}(\infty)\right| \leq \frac{C}{R}
$$

- where $f_{\mathrm{d}}(\infty)=\frac{1}{2} \min \widetilde{\mathbb{W}^{1}}=\lim _{\beta \rightarrow \infty} f_{\mathrm{d}}(\beta)$ and $C>0$ depends only on d. Moreover, if $X_{\bar{N}}$ is a minimizer for $\mathrm{K}^{\infty}\left(\square_{R}, 1\right)$, for any cube $\square_{\ell}(x) \subseteq \square_{R}$, we have

  

$$
\left|\int_{\square_{\ell}(x)}\left(\sum_{i=1}^{\bar{N}} \delta_{x_{i}}-1\right)\right| \leq C \ell^{\mathrm{d}-1}
$$

  and the energy is uniformly distributed in the sense that

  

$$
\mathrm{F}^{\square_{\ell}(x)}\left(X_{\bar{N}}, \square_{R}, 1\right)=\ell^{\mathrm{d}} f_{\mathrm{d}}(\infty)+O\left(\ell^{\mathrm{d}-1}\right) .
$$

- (2)  (Minimizers of the Coulomb gas energy). Assume that the equilibrium measure $\mu_{V}$ satisfies $m \leq \mu_{V} \leq \Lambda$ on its support and $\mu_{V} \in C^{0, \kappa}$ on its support, for some $\kappa>0$. If $X_{N}$ minimizes $\mathcal{H}_{N}$, if $\square_{R}(x)$ is a cube of size $R$ centered at $x$ satisfying

  

$$
\operatorname{dist}\left(\square_{R}(x), \partial \operatorname{supp} \mu_{V}\right) \geq C N^{\frac{-2}{\mathrm{~d}(\mathrm{~d}+2)}}
$$

  we have

  

$$
\left|\int_{\square_{R}(x)} \sum_{i=1}^{N} \delta_{x_{i}}-N \int_{\square_{R}(x)} d \mu_{V}\right| \leq C\left(N^{\frac{1}{\mathrm{~d}}} R\right)^{\mathrm{d}-1},
$$

  and

  

$$
\mathrm{F}^{\square_{R}(x)}\left(X_{N}^{\prime}, \mu_{V}^{\prime}\right)=f_{\mathrm{d}}(\infty) \int_{\square_{R}(x)}\left(\mu_{V}^{\prime}\right)^{2-\frac{2}{\mathrm{~d}}}-\frac{1}{4} \mathbf{1}_{\mathrm{d}=2} \int_{\square_{R}(x)} \mu_{V}^{\prime} \log \mu_{V}^{\prime}+o\left(R^{\mathrm{d}}\right),
$$

  where $C$ and $o$ depend only on $\mathrm{d}, m$ and $\Lambda$.

**Remark 8.1**. The explicit rate in (8.6) is the improvement compared to \[RNS, PRN\], in the same way (8.8) can be improved, see \[Se3\]. As in \[RNS\], we can also prove with the same method the same results on minimizers and the minimum of the renormalized energy $\mathbb{W}^{1}$ of \[RS, PS\]. For instance the limit as $R \rightarrow \infty$ that defines $\mathbb{W}^{1}$ can be shown to be $f_{\mathrm{d}}(\infty)$ with rate $1 / R$ : the upper bound is by periodization of a minimizer for $\mathrm{K}^{\infty}$ while the lower bound is obtained as in (8.13) to be combined with (8.4).

> [!proof]- Proof
> Step 1: bootstrap. Let $\mu$ satisfy $0<m \leq \mu \leq \Lambda$ in $\Sigma$, let $X_{N}^{0}$ be a minimizer of $\mathrm{F}(\cdot, U)$ among configurations with $\bar{N}$ points. We claim that if $\square_{R}(x)$ satisfies the same assumptions as in Proposition 5.1, in particular (5.3) with $\beta=\infty$ and if $R$ is large enough, then
>
> $$
> \mathrm{F}^{\square}(x)\left(X_{\bar{N}}^{0}, U\right)+C_{0} \#\left(\left\{X_{N}^{0}\right\} \cap \square_{R}(x)\right) \leq C R^{\mathrm{d}}
> $$
>
> for some $C$ depending only on d and $\mu$. This is proven by a bootstrap: assume this is true for some $L$ i.e. assume
>
> $$
> \mathrm{F}^{\square}(x)\left(X_{N}^{0}, U\right)+C_{0} \#\left(\left\{X_{N}^{0}\right\} \cap \square_{L}(x)\right) \leq \mathcal{C} L^{\mathrm{d}},
> $$
>
> we need to show it is true for $R \geq L / 2$. Let us proceed as in the proof of Proposition 5.1, reducing to $Q_{R} \in \mathcal{Q}_{R}$ and denoting by $n=\#\left(\left\{X_{N}^{0}\right\} \cap \square_{R}(x)\right)$ and $\mathrm{n}=\mu\left(Q_{R} \cap U\right)$. First by (8.10) and the choice of $C_{0}$, we have from (B.8) and (B.9)-(B.10) that
>
> $$
> |n-\mathrm{n}| \leq C R^{\mathrm{d}-1}+C \sqrt{\mathcal{C}} R^{\mathrm{d}-\frac{1}{2}} .
> $$
>
> We then apply Proposition 4.1 with $S\left(X_{\bar{N}}\right) \leq \mathcal{C} L^{\mathrm{d}}, \widetilde{\ell}=M L^{\mathrm{d}} R^{-\frac{\mathrm{d}(\mathrm{d}+1)}{\mathrm{d}+2}}, \ell=R^{\frac{\mathrm{d}}{\mathrm{d}+2}}$ and $Z_{\mathrm{n}-n_{\mathcal{O}}}$ minimizing $\mathrm{F}\left(\cdot, \widetilde{\mu}, n_{\mathcal{O}}\right)$ (recall that that minimum is bounded by the order of the volume, see (8.3)). We may check that as soon as $M$ is large enough and $R$ is larger than some constant depending only on d and $M, \ell \leq \tilde{\ell} \leq R$ and (4.10) is satisfied. The proposition yields in view of (8.11) and (8.10)
>
> $$
> \mathrm{K}^{\infty}\left(Q_{R}^{c}\right) \leq \mathrm{H}_{U}\left(\left.X_{\bar{N}}^{0}\right|_{Q_{R}^{c}} ^{c}, Q_{R}^{c}\right)+C\left(\frac{\mathcal{C}}{M} R^{\mathrm{d}}+R^{\mathrm{d}-1}+\sqrt{\mathcal{C}} R^{\mathrm{d}-\frac{1}{2}}\right) .
> $$
>
> Choosing $M$ large enough, combining (3.2), (8.2), (8.3) and (8.12), it follows that
>
> $$
> \begin{aligned}
> \mathrm{F}^{Q_{R}}\left(X_{N}^{0}, U\right)+\mathrm{H}_{U}\left(\left.X_{N}^{0}\right|_{Q_{R}^{c}}, Q_{R}^{c}\right) \leq \mathrm{F}\left(X_{N}^{0}, U\right)= & \mathrm{K}^{\infty}(U) \leq \mathrm{K}^{\infty}\left(Q_{R}\right)+\mathrm{K}^{\infty}\left(Q_{R}^{c}\right) \\
> & \leq \mathrm{K}^{\infty}\left(Q_{R}\right)+\mathrm{H}_{U}\left(\left.X_{\bar{N}}^{0}\right|_{Q_{R}^{c}} ^{c}, Q_{R}^{c}\right)+\frac{1}{2} \mathcal{C} R^{\mathrm{d}} .
> \end{aligned}
> $$
>
> Hence if $R$ is large enough (depending on $\mathcal{C}$ ), we have
>
> $$
> \mathrm{F}^{Q_{R}}\left(X_{N}^{0}, U\right) \leq \mathrm{K}^{\infty}\left(Q_{R}\right)+\frac{1}{2} \mathcal{C} R^{\mathrm{d}} .
> $$
>
> In view of (8.11) we have as well $n \leq \frac{1}{2} \mathcal{C} R^{\mathrm{d}}$. With (8.3) this concludes the proof of (8.9). Step 2: local laws. Now that we know (8.9) down to scale $C$, we can use it to control $|\mathrm{n}-n|$ by $C R^{\mathrm{d}-1}$ with (B.9)-(B.10) and then return to (8.12) and upgrade it to have an error $R^{\mathrm{d}-1}$, i.e. we find
>
> $$
> \mathrm{F}^{Q_{R}}\left(X_{N}^{0}, U\right) \leq \mathrm{K}^{\infty}\left(Q_{R}\right)+C R^{\mathrm{d}-1}
> $$
>
> and $|n-\mathrm{n}| \leq C R^{\mathrm{d}-1}$. By Proposition 4.1 we also have
>
> $$
> \mathrm{K}^{\infty}\left(Q_{R}\right) \leq \mathrm{F}^{Q_{R}}\left(X_{N}^{0}, U\right)+C R^{\mathrm{d}-1},
> $$
>
> so
>
> $$
> \mathrm{F}^{Q_{R}}\left(X_{\bar{N}}^{0}, U, \mu\right)=\mathrm{K}^{\infty}\left(Q_{R}, \mu\right)+O\left(R^{\mathrm{d}-1}\right),
> $$
>
> with the $O$ depending only on $\mathrm{d}, m$ and $\Lambda$. Step 3: Energy expansion. We may use the well-known characterization
>
> $$
> -\frac{\log \mathrm{K}^{\beta}\left(Q_{R}\right)}{\beta}=\min _{P \in \mathcal{P}\left(Q_{R}^{\bar{N}}\right)} \int \mathrm{F}\left(X_{\bar{N}}, Q_{R}\right) d P\left(X_{\bar{N}}\right)+\frac{1}{\beta} \int P\left(X_{\bar{N}}\right) \log P\left(X_{\bar{N}}\right) d X_{\bar{N}}
> $$
>
> to write that for each fixed $\bar{N}$
>
> $$
> \lim _{\beta \rightarrow \infty}-\frac{\log \mathrm{K}^{\beta}\left(Q_{R}\right)}{\beta}=\min _{X_{\bar{N}}} \mathrm{~F}\left(X_{\bar{N}}, Q_{R}\right)=\mathrm{K}^{\infty}\left(Q_{R}\right) .
> $$
>
> We may thus compute $\mathrm{K}^{\infty}\left(Q_{R}, 1\right)$ via (6.11) and find
>
> $$
> \mathrm{K}^{\infty}\left(Q_{R}, 1\right)=\left|Q_{R}\right| \lim _{\beta \rightarrow \infty} f_{\mathrm{d}}(\beta)+O\left(R^{\mathrm{d}-1}\right)
> $$
>
> where the limit exists in view of the form (1.30), and is equal to $\frac{1}{2} \min \widetilde{\mathbb{W}^{1}}$. In the case of general $\mu$ we find from (6.20) that if $\|\mu\|_{C^{0, \kappa}} \leq C N^{-\frac{\kappa}{\mathrm{d}}}$ then
>
> $$
> \mathrm{K}^{\infty}\left(Q_{R}, \mu\right)=f_{\mathrm{d}}(\infty) \int_{Q_{R}} \mu^{2-\frac{2}{\mathrm{~d}}}-\frac{1}{4} \mathbf{1}_{\mathrm{d}=2} \int_{Q_{R}} \mu \log \mu+o\left(R^{\mathrm{d}}\right)
> $$
>
> as $N \rightarrow \infty$. Step 4: conclusion. The relation (8.4) has been proved. (8.6) follows from (8.14) applied with $U=Q_{R}$ and $\mu=1$, and (8.5) follows from (B.9) and (B.10) combined with (B.8).
>
> We now turn to the proof of (2). (8.8) is a consequence of (8.15) and (8.4) applied with $U=\mathbb{R}^{\mathrm{d}}, \mu=\mu_{V}^{\prime}$, and then a blow-down, and (8.7) follows from (B.9)-(B.10) combined with (B.8). $\square$



## Appendix A. Estimates on Green functions

In this appendix we prove the following estimate on the Neumann Green functions of a domain. (It may be known but we were not able to locate it in the literature.)

Proposition A.1. Let $U$ be a Lipschitz domain (bounded or unbounded). Let $G_{U}$ be the Neumann Green function relative to $U$ with background $\mu\left(\int_{U} \mu=1\right)$ i.e. solving

$$
\begin{cases}-\Delta G_{U}(x, y)=\mathrm{c}_{\mathrm{d}}\left(\delta_{y}-\mu\right) & \text { in } U \\ \frac{\partial G_{U}}{\partial \nu}=0 & \text { on } \partial U\end{cases}
$$

Then if $\int \mathrm{g}(x-y) d \mu(y)<\infty$, up to addition of a constant to $G_{U}$ we have $\int_{U} G_{U}(x, y) d x=0$ and

$$
\sup _{x \in U}\left|G_{U}(x, y)-\mathrm{g}(x-y)+\int_{U} \mathrm{~g}(x-z) d \mu(z)\right| \leq C \min (\max (\mathrm{~g}(\operatorname{dist}(y, \partial U)), 1), \mathrm{g}(x-y))
$$

where $C$ depends only on d and the Lipschitz type of $U$.

> [!proof]- Proof
> First the upper bound by $C \mathrm{~g}(x-y)$ is standard (one can also deduce it from integrating in time (A.9) below), so there remains to prove the other one. Let $\Phi_{t}$ denote the heat kernel in dimension d
>
> $$
> \Phi_{t}(x)=\frac{1}{(4 \pi t)^{\frac{d}{2}}} \exp \left(-\frac{|x-y|^{2}}{4 t}\right) .
> $$
>
> First we claim that
>
> $$
> G_{U}(x, y)=\int_{0}^{\infty} w(t, x) d t
> $$
>
> where $w$ solves
>
> $$
> \begin{cases}\partial_{t} w-\Delta w=0 & \text { in } U \\ w(0, x)=\mathrm{c}_{\mathrm{d}}\left(\delta_{y}-\mu\right) & \text { in } U \\ \frac{\partial w}{\partial \nu}=0 & \text { on } \partial U .\end{cases}
> $$
>
> To prove this, it suffices to write that
>
> $$
> \Delta_{x} \int_{0}^{\infty} w=\int_{0}^{\infty} \partial_{t} w d t=-w(0, x)=-\mathrm{c}_{\mathrm{d}}\left(\delta_{y}-\mu\right)
> $$
>
> Thus the Laplacian of both quantities in (A.2) is the same and so is their normal derivative on the boundary. The two functions must then coincide up to a constant, which we choose to be 0. Let us then set
>
> $$
> u(x, y)=\mathrm{c}_{\mathrm{d}}\left(\mathrm{~g}(x-y)-\int_{U} \mathrm{~g}(x-z) d \mu(z)\right) .
> $$
>
> Similarly as the previous claim, we may write
>
> $$
> u(x, y)=\mathrm{g} *\left(\delta_{y}-\mu\right)=\int_{0}^{\infty} \widetilde{w}(t, x) d t
> $$
>
> where
>
> $$
> \widetilde{w}(t, x):=\mathrm{c}_{\mathrm{d}} \int_{U} \Phi_{t}(x-z)\left(\delta_{y}-\mu\right)(z) .
> $$
>
> We thus turn to bounding
>
> $$
> G_{U}(x, y)-u(x, y)=\int_{0}^{\infty}(w(t, x)-\widetilde{w}(t, x)) d t
> $$
>
> For that we note that $w-\widetilde{w}:=f$ solves
>
> $$
> \begin{cases}\partial_{t} f-\Delta f=0 & \text { in } U \\ f(0, x)=0 & \text { in } U \\ \frac{\partial f}{\partial \nu}=-\frac{\partial \widetilde{w}}{\partial \nu} & \text { on } \partial U\end{cases}
> $$
>
> We are going to break the integral in (A.5) into two pieces, from 0 to $t_{*}:=\min \left(1, \operatorname{dist}^{2}(y, \partial U)\right)$ and from $t_{*}$ to $+\infty$. Step 1: the bound on $\left[0, t_{*}\right)$. Let $T>0$. We consider the solution of the adjoint equation to (A.6), that is,
>
> $$
> \begin{cases}\partial_{t} h-\Delta h=0 & \text { in } U \\ h(0, x)=f(T, x) \eta(x) & \text { in } U \\ \frac{\partial h}{\partial \nu}=0 & \text { on } \partial U\end{cases}
> $$
>
> where $\eta$ is a smooth cutoff function to be specified later satisfying $\int \eta=1$. We may write that
>
> $$
> h(t, x)=p_{t} *(f(T, x) \eta)
> $$
>
> where $p_{t}$ is the Neumann heat kernel relative to $U$. As can be found in \[GSC\], in Lipschitz domains, we have estimates of the form
>
> $$
> p_{t}(x) \leq C t^{-\frac{\mathrm{d}}{2}} \exp \left(-C \frac{|x-y|^{2}}{t}\right)
> $$
>
> so that
>
> $$
> |h(T-t, x)| \leq\|f(T, \cdot)\|_{L^{\infty}(\operatorname{supp} \eta)} \sup _{z \in \operatorname{supp} \eta} \exp \left(-C \frac{|x-z|^{2}}{T-t}\right)(T-t)^{-\frac{\mathrm{d}}{2}} .
> $$
>
> We then compute using (A.6) and (A.7)
>
> $$
> \begin{aligned}
> \partial_{t} \int_{U} f(t) h(T-t)=\int_{U} \Delta f(t) h(T-t)-\int_{U} f(t) \Delta h(T-t)= & \int_{\partial U} \frac{\partial f}{\partial \nu}(t) h(T-t) \\
> & =-\int_{\partial U} \frac{\partial \widetilde{w}}{\partial \nu}(t) h(T-t) .
> \end{aligned}
> $$
>
> Integrating between $t=0$ and $t=T$ and then using (A.10), it follows that
>
> $$
> \begin{aligned}
> & \left|\int_{U} f^{2}(T, x) \eta(x)\right|=\left|\int_{0}^{T} \int_{\partial U} \frac{\partial \widetilde{w}}{\partial \nu}(t) h(T-t) d t\right| \\
> & \quad \leq \int_{0}^{T} \int_{\partial U}\left|\frac{\partial \widetilde{w}}{\partial \nu}(t)\right|\|f(T, \cdot)\|_{L^{\infty}(\operatorname{supp} \eta)} \sup _{z \in \operatorname{supp} \eta} \exp \left(-C \frac{|x-z|^{2}}{T-t}\right)(T-t)^{-\frac{\mathrm{d}}{2}} d x d t .
> \end{aligned}
> $$
>
> The quantity $\frac{\partial \widetilde{w}}{\partial \nu}(t)$ can be computed explicitly from (A.4) which yields
>
> $$
> \left\|\frac{\partial \widetilde{w}}{\partial \nu}\right\|_{L^{\infty}(\partial U)} \leq C t^{-\frac{\mathrm{d}}{2}} \frac{\operatorname{dist}(y, \partial U)}{t} \exp \left(-\frac{\operatorname{dist}^{2}(y, \partial U)}{4 t}\right) \leq C t^{-\frac{\mathrm{d}}{2}-\frac{1}{2}} \exp \left(-\frac{\operatorname{dist}^{2}(y, \partial U)}{8 t}\right) .
> $$
>
> We thus obtain
>
> $$
> \begin{aligned}
> & \left|\int_{U} f^{2}(T, x) \eta(x)\right| \leq C\|f(T, \cdot)\|_{L^{\infty}(\operatorname{supp} \eta)} \\
> & \quad \times \int_{0}^{T} t^{-\frac{\mathrm{d}}{2}-\frac{1}{2}} \exp \left(-\frac{\operatorname{dist}^{2}(y, \partial U)}{8 t}\right)(T-t)^{-\frac{\mathrm{d}}{2}} \int_{\partial U} \sup _{z \in \operatorname{supp} \eta} \exp \left(-C \frac{|x-z|^{2}}{T-t}\right) d x d t
> \end{aligned}
> $$
>
> Using the change of variables $x^{\prime}=x(T-t)^{-\frac{1}{2}}$ and then $s=\frac{\operatorname{dist}^{2}(y, \partial U)}{t}$ we obtain
>
> $$
> \begin{aligned}
> & \left|\int_{U} f^{2}(T, x) \eta(x)\right| \\
> & \leq C\|f(T, \cdot)\|_{L^{\infty}(\operatorname{supp} \eta)} \int_{0}^{T} t^{-\frac{\mathrm{d}}{2}-\frac{1}{2}} \exp \left(-\frac{\operatorname{dist}^{2}(y, \partial U)}{8 t}\right) d t \sup _{z \in \operatorname{supp} \eta} \int e^{-C\left|x^{\prime}-\frac{z}{\sqrt{T-t}}\right|^{2}} d x^{\prime} \\
> & \quad \leq C\|f(T, \cdot)\|_{L^{\infty}(\operatorname{supp} \eta)} \operatorname{dist}(y, \partial U)^{1-\mathrm{d}} \int_{\frac{\operatorname{dist}^{2}(y, \partial U)}{T}}^{\infty} e^{-\frac{s}{8}} s^{\frac{\mathrm{d}-3}{2}} d s .
> \end{aligned}
> $$
>
> We may write that for some constant $C_{2} \geq C_{1}>0$
>
> $$
> \begin{aligned}
> & C_{1} e^{-\frac{\operatorname{dist}^{2}(y, \partial U)}{8 T}\left(\frac{\operatorname{dist}^{2}(y, \partial U)}{T}\right)^{\frac{\mathrm{d}-3}{2}}} \\
> & \quad \leq \int_{\frac{\operatorname{dist}^{2}(y, \partial U)}{T}}^{2 \frac{\operatorname{dist}^{2}(y, \partial U)}{T}} e^{-\frac{s}{8}} s^{\frac{\mathrm{d}-3}{2}} d s \leq C_{2} e^{-\frac{\operatorname{dist}^{2}(y, \partial U)}{8 T}}\left(\frac{\operatorname{dist}^{2}(y, \partial U)}{T}\right)^{\frac{\mathrm{d}-3}{2}}
> \end{aligned}
> $$
>
> and, by an integration by parts,
>
> $$
> \int_{2 \frac{\operatorname{dist}^{2}(y, \partial U)}{T}}^{\infty} e^{-\frac{s}{8}} s^{\frac{\mathrm{d}-3}{2}} d s=8 e^{-\frac{\operatorname{dist}^{2}(y, \partial U)}{4 T}}\left(2 \frac{\operatorname{dist}^{2}(y, \partial U)}{T}\right)^{\frac{\mathrm{d}-3}{2}}+4(\mathrm{~d}-3) \int_{2 \frac{\operatorname{dist}^{2}(y, \partial U)}{T}}^{\infty} e^{-\frac{s}{8}} s^{\frac{\mathrm{d}-5}{2}} d s .
> $$
>
> If we consider only $T \leq \operatorname{dist}^{2}(y, \partial U)$, then the last term in the right-hand side can be absorbed into the quantity of (A.11) and we conclude that
>
> $$
> \int_{\frac{\operatorname{dist}^{2}(y, \partial U)}{T}}^{\infty} e^{-\frac{s}{8}} s^{\frac{\mathrm{d}-3}{2}} d s \leq C e^{-\frac{\operatorname{dist}^{2}(y, \partial U)}{8 T}}\left(\frac{\operatorname{dist}^{2}(y, \partial U)}{T}\right)^{\frac{\mathrm{d}-3}{2}}
> $$
>
> Inserting into the above, this implies that for $T \leq t_{*}$,
>
> $$
> \left|\int_{U} f^{2}(T, x) \eta(x)\right| \leq C\|f(T, \cdot)\|_{L^{\infty}(\operatorname{supp} \eta)} \operatorname{dist}(y, \partial U)^{-2} e^{-\frac{\operatorname{dist}^{2}(y, \partial U)}{8 T}} T^{\frac{3-\mathrm{d}}{2}} .
> $$
>
> Choosing $\eta$ to converge to $\delta_{x_{0}}$ we deduce that
>
> $$
> \left|f\left(T, x_{0}\right)\right| \leq C \operatorname{dist}(y, \partial U)^{-2} e^{-\frac{\operatorname{dist}^{2}(y, \partial U)}{8 T}} T^{\frac{3-\mathrm{d}}{2}} .
> $$
>
> Since this is true for every $t \leq t_{*}$ and every $x_{0} \in U$ it follows that
>
> $$
> \int_{0}^{t_{*}}\|f(t, \cdot)\|_{L^{\infty}(U)} d t \leq C \operatorname{dist}(y, \partial U)^{-2} \int_{0}^{\min \left(1, \operatorname{dist}^{2}(y, \partial U)\right)} e^{-\frac{\operatorname{dist}^{2}(y, \partial U)}{8 t}} t^{\frac{3-\mathrm{d}}{2}} d t .
> $$
>
> With the change of variables $s=t / \operatorname{dist}^{2}(y, \partial U)$, we are led to
>
> $$
> \int_{0}^{t_{*}}\|f(t, \cdot)\|_{L^{\infty}} d t \leq C \operatorname{dist}(y, \partial U)^{3-\mathrm{d}}
> $$
>
> This is $\leq \mathrm{g}(\operatorname{dist}(y, \partial U))$ if $\operatorname{dist}(y, \partial U) \leq 1$. If $\operatorname{dist}(y, \partial U) \geq 1$ we do not perform the change of variables but instead bound the integral by $\int_{0}^{1} \exp \left(-\frac{1}{8 t}\right) t^{\frac{3-\mathrm{d}}{2}} d t \leq C$ and find $\operatorname{dist}(y, \partial U)^{-2} \leq$ $C$. We conclude that
>
> $$
> \int_{0}^{t_{*}}\|f\|_{L^{\infty}(U)} \leq C(\max (\mathrm{~g}(\operatorname{dist}(y, \partial U), 1)) .
> $$
>
> Step 2: Bound on $\left[t_{*},+\infty\right)$. We use that $\widetilde{w}=\mathrm{c}_{\mathrm{d}} \Phi_{t} *\left(\delta_{y}-\mu\right)$ and $w=\mathrm{c}_{\mathrm{d}} p_{t} *\left(\delta_{y}-\mu\right)$ with $p_{t}$ the Neumann heat kernel as above that satisfies (A.9). It follows that
>
> $$
> \left|\int_{t_{*}}^{1}\|\widetilde{w}-w\|_{L^{\infty}(U)} d t\right| \leq C \int_{t_{*}}^{1} t^{-\frac{\mathrm{d}}{2}} d t \leq C \begin{cases}t_{*}^{1-\frac{\mathrm{d}}{2}} & \text { if } \mathrm{d} \geq 3 \\ -\log t_{*} & \text { if } \mathrm{d}=2 .\end{cases}
> $$
>
> On the other hand we may write, with $u$ as in (A.3),
>
> $$
> \begin{aligned}
> \int_{1}^{\infty} \widetilde{w} d t & =\mathrm{c}_{\mathrm{d}} \int_{1}^{\infty} \int_{U} \Phi_{t}(x-z)\left(\delta_{y}-\mu\right)(z)=-\int_{1}^{\infty} \int_{\mathbb{R}^{\mathrm{d}}} \Phi_{t}(x-z) \Delta u(z, y) d t \\
> =-\int_{1}^{\infty} \int_{\mathbb{R}^{\mathrm{d}}} \Delta \Phi_{t}(x-z) u(z, y) d t & =-\int_{1}^{\infty} \int_{\mathbb{R}^{\mathrm{d}}} \partial_{t} \Phi_{t}(x-z) u(z, y) d t d z \\
> =\int_{\mathbb{R}^{\mathrm{d}}} \Phi_{1}(x-z) u(z, y) d z & =\frac{1}{(4 \pi)^{\frac{\mathrm{d}}{2}}} \int_{\mathbb{R}^{\mathrm{d}}} \exp \left(-\frac{|x-z|^{2}}{4}\right) u(z, y) d z \leq C .
> \end{aligned}
> $$
>
> In the same way, we find
>
> $$
> \begin{aligned}
> \int_{1}^{\infty} w d t=-\int_{1}^{\infty} \int_{U} p_{t}(x-z) \Delta G_{U}(z, y) d t= & \int_{U} p_{1}(x-z) G_{U}(z, y) d z \\
> & \leq C \int_{U} \exp \left(-\frac{|x-z|^{2}}{4}\right) G_{U}(z, y) d z \leq C
> \end{aligned}
> $$
>
> by using the bound $G_{U}(z, y) \leq C \mathrm{~g}(z-y)$. Combining all these results and using the definition of $t_{*}$, it follows that
>
> $$
> \sup _{x \in U}\left|G_{U}(x, y)-u(x, y)\right| \leq C(\max (\mathrm{~g}(\operatorname{dist}(y, \partial U)), 1))
> $$
>
> from which we deduce the result. $\square$



## Appendix B. Auxiliary results on the energies

We gather in this appendix some results that are similar to \[PS, LS2\]. The notation is as in Section 2. B.1. Monotonicity results. We need the following result adapted from \[PS, LS2\] which expresses a monotonicity with respect to the truncation parameter.

Lemma B.1. Let u solve

$$
-\Delta u=\mathrm{c}_{\mathrm{d}}\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mu\right) \quad \text { in } U,
$$

and let $u_{\vec{\alpha}}, u_{\vec{\eta}}$ be as in (2.15). Assume $\alpha_{i} \leq \eta_{i}$ for each $i$. Letting $I_{N}$ denote $\left\{i, \alpha_{i} \neq \eta_{i}\right\}$, assume that for each $i \in I_{N}$ we have $B\left(x_{i}, \eta_{i}\right) \subseteq U$ (or $\frac{\partial u}{\partial \nu}=0$ on $\partial U \cap B\left(x_{i}, \eta_{i}\right)$ and $U$ is convex). Then

$$
\begin{aligned}
& \int_{U}\left|\nabla u_{\vec{\eta}}\right|^{2}-\mathrm{c}_{\mathrm{d}} \sum_{i=1}^{N} \mathrm{~g}\left(\eta_{i}\right)-2 \mathrm{c}_{\mathrm{d}} \sum_{i=1}^{N} \int_{U} \mathbf{f}_{\eta_{i}}\left(x-x_{i}\right) d \mu \\
& \quad-\left(\int_{U}\left|\nabla u_{\vec{\alpha}}\right|^{2}-\mathrm{c}_{\mathrm{d}} \sum_{i=1}^{N} \mathrm{~g}\left(\alpha_{i}\right)-2 \mathrm{c}_{\mathrm{d}} \sum_{i=1}^{N} \int_{U} \mathbf{f}_{\alpha_{i}}\left(x-x_{i}\right) d \mu\right) \leq 0,
\end{aligned}
$$

with equality if the $B\left(x_{i}, \eta_{i}\right)$ ’s are disjoint from all the other $B\left(x_{j}, \eta_{j}\right)$ ’s for each $i \in I_{N}$. Moreover, if $\eta_{i} \geq \widetilde{\mathrm{r}}_{i}$ for each $i$, and $\eta_{i}=\widetilde{\mathrm{r}}_{i}=\frac{1}{4}$ if $\operatorname{dist}\left(x_{i}, \partial \Omega \backslash \partial U\right) \leq \frac{1}{2}$, we have

$$
\begin{aligned}
& \sum_{\substack{i, x_{i}, x_{j} \in \Omega, i \neq j, \operatorname{dist}\left(x_{i}, \partial \Omega \backslash \partial U\right) \geq 1, \operatorname{dist}\left(x_{j}, \partial \Omega \backslash \partial U\right) \geq 1}}\left(\mathrm{~g}\left(x_{i}-x_{j}\right)-\mathrm{g}\left(\eta_{i}\right)\right)_{+} \\
& \leq \mathrm{F}^{\Omega}\left(X_{N}, U\right)-\frac{1}{2 \mathrm{c}_{\mathrm{d}}}\left(\int_{\Omega}\left|\nabla u_{\vec{\eta}}\right|^{2}-\mathrm{c}_{\mathrm{d}} \sum_{i, x_{i} \in \Omega} \mathrm{~g}\left(\eta_{i}\right)-2 \mathrm{c}_{\mathrm{d}} \sum_{i, x_{i} \in \Omega} \int_{U} \mathbf{f}_{\eta_{i}}\left(x-x_{i}\right) d \mu\right) .
\end{aligned}
$$

> [!proof]- Proof
> For any $\alpha \leq \eta$, let us denote $\mathbf{f}_{\alpha, \eta}$ for $\mathbf{f}_{\alpha}-\mathbf{f}_{\eta}$ and note that $\mathbf{f}_{\alpha, \eta}$ vanishes outside $B(0, \eta)$ and
>
> $$
> \mathrm{g}(\eta)-\mathrm{g}(\alpha) \leq \mathbf{f}_{\alpha, \eta} \leq 0
> $$
>
> while, in view of (2.13)
>
> $$
> -\Delta \mathbf{f}_{\alpha, \eta}=\mathrm{c}_{\mathrm{d}}\left(\delta_{0}^{(\eta)}-\delta_{0}^{(\alpha)}\right) .
> $$
>
> Using the fact that from (2.15) we have
>
> $$
> u_{\vec{\eta}}(x)-u_{\vec{\alpha}}(x)=\sum_{i \in I_{N}} \mathbf{f}_{\alpha_{i}, \eta_{i}}\left(x-x_{i}\right),
> $$
>
> we may compute
>
> $$
> \begin{aligned}
> T & :=\int_{U}\left|\nabla u_{\vec{\eta}}\right|^{2}-\int_{U}\left|\nabla u_{\vec{\alpha}}\right|^{2}=2 \int_{U}\left(\nabla u_{\vec{\eta}}-\nabla u_{\vec{\alpha}}\right) \cdot \nabla u_{\vec{\alpha}}+\int_{U}\left|\nabla u_{\vec{\eta}}-\nabla u_{\vec{\alpha}}\right|^{2} \\
> & =2 \sum_{i \in I_{N}} \int_{U} \nabla \mathbf{f}_{\alpha_{i}, \eta_{i}}\left(x-x_{i}\right) \cdot \nabla u_{\vec{\alpha}}+\sum_{i, j \in I_{N}} \int_{U} \nabla \mathbf{f}_{\alpha_{i}, \eta_{i}}\left(x-x_{i}\right) \cdot \nabla \mathbf{f}_{\alpha_{j}, \eta_{j}}\left(x-x_{j}\right) .
> \end{aligned}
> $$
>
> If $B\left(x_{i}, \eta_{i}\right) \subseteq U$ the function $\mathbf{f}_{\alpha_{i}, \eta_{i}}\left(x-x_{i}\right)$ vanishes on $\partial U$, and we can integrate by parts without getting any boundary contribution. If not but we instead assume $\frac{\partial u}{\partial \nu}=0$ and $U$ convex, then in view of (2.15) and the definition of $\mathbf{f}_{\alpha, \eta}$, the boundary term contributions are
>
> $$
> \sum_{i \in I_{N}} \int_{\partial U} \mathbf{f}_{\alpha_{i}, \eta_{i}}\left(x-x_{i}\right) \sum_{j \in I_{N}}\left(-\frac{\partial \mathbf{f}_{\alpha_{j}}}{\partial \nu}\left(x-x_{j}\right)-\frac{\partial \mathbf{f}_{\eta_{j}}}{\partial \nu}\left(x-x_{j}\right)\right) .
> $$
>
> Since $\mathbf{f}_{\alpha}$ is always radial nonincreasing and since we consider $U$ which is convex, the outer normal derivatives involved are always nonpositive, and since $\mathbf{f}_{\alpha, \eta} \leq 0$, these boundary contributions are $\leq 0$.
>
> With the help of (B.1) and (B.4) we thus obtain in all cases
>
> $$
> \begin{aligned}
> T \leq & 2 \mathrm{c}_{\mathrm{d}} \sum_{i \in I_{N}} \int_{U} \mathbf{f}_{\alpha_{i}, \eta_{i}}\left(x-x_{i}\right)\left(\sum_{j=1}^{N} \delta_{x_{j}}^{\left(\alpha_{j}\right)}-d \mu\right)+\mathrm{c}_{\mathrm{d}} \sum_{i, j \in I_{N}} \int_{U} \mathbf{f}_{\alpha_{i}, \eta_{i}}\left(x-x_{i}\right)\left(\delta_{x_{j}}^{\left(\eta_{j}\right)}-\delta_{x_{j}}^{\left(\alpha_{j}\right)}\right) \\
> = & \mathrm{c}_{\mathrm{d}} \sum_{i \in I_{N}} \int_{U} \mathbf{f}_{\alpha_{i}, \eta_{i}}\left(x-x_{i}\right)\left(\sum_{j=1}^{N} \delta_{x_{j}}^{\left(\alpha_{j}\right)}+\delta_{x_{j}}^{\left(\eta_{j}\right)}\right)-2 \mathrm{c}_{\mathrm{d}} \sum_{i \in I_{N}} \int_{\alpha_{i}, \eta_{i}}\left(x-x_{i}\right) d \mu \\
> = & \sum_{j=1}^{N} \sum_{i \in I_{N}, i \neq j} \mathrm{c}_{\mathrm{d}} \int_{\mathbb{R}^{\mathrm{d}}} \mathbf{f}_{\alpha_{i}, \eta_{i}}\left(x-x_{i}\right) d\left(\delta_{x_{j}}^{\left(\alpha_{j}\right)}+\delta_{x_{j}}^{\left(\eta_{j}\right)}\right)+\mathrm{c}_{\mathrm{d}} \sum_{i \in I_{N}} \int_{\mathbb{R}^{\mathrm{d}}} \mathbf{f}_{\alpha_{i}, \eta_{i}}\left(x-x_{i}\right) d\left(\delta_{x_{i}}^{\left(\alpha_{i}\right)}+\delta_{x_{i}}^{\left(\eta_{i}\right)}\right) \\
> & -2 \mathrm{c}_{\mathrm{d}} \sum_{i \in I_{N}} \int_{U} \mathbf{f}_{\alpha_{i}, \eta_{i}}\left(x-x_{i}\right) d \mu .
> \end{aligned}
> $$
>
> Since $\mathbf{f}_{\alpha_{i}, \eta_{i}} \leq 0$, the first term in the right-hand side is nonpositive, and is zero if the $B\left(x_{i}, \eta_{i}\right)$ ’s with $i \in I_{N}$ are disjoint from the other balls. For the diagonal terms, we note that
>
> $$
> \int_{U} \mathbf{f}_{\alpha_{i}, \eta_{i}}\left(x-x_{i}\right)\left(\delta_{x_{i}}^{\left(\alpha_{i}\right)}+\delta_{x_{i}}^{\left(\eta_{i}\right)}\right)=-\left(\mathrm{g}\left(\alpha_{i}\right)-\mathrm{g}\left(\eta_{i}\right)\right)
> $$
>
> by definition of $\mathbf{f}_{\alpha, \eta}$ and the fact that $\delta_{0}^{(\alpha)}$ is a measure of mass 1 on $\partial B(0, \alpha)$. Since $\mathbf{f}_{\alpha_{i}, \eta_{i}}=$ $\mathbf{f}_{\alpha_{i}}-\mathbf{f}_{\eta_{i}}$ this finishes the proof of (B.2).
>
> We may next apply this in $\Omega$ to $u$ solution of (2.22) with $\eta_{i}=\widetilde{\mathrm{r}}_{i}$ and $\alpha_{i} \leq \widetilde{\mathrm{r}}_{i}$ with $\alpha_{i}=\widetilde{\mathrm{r}}_{i}$ when $\operatorname{dist}\left(x_{i}, \partial \Omega \backslash \partial U\right) \leq 1$. With this choice, by definition of $\widetilde{\mathrm{r}}_{i}$ in (2.23) we are sure that $B\left(x_{i}, \eta_{i}\right)$ does not intersect any $B\left(x_{j}, \eta_{j}\right)$ if $i \in I_{N}$ and $j \neq i$. We are thus in the equality case and in view of the definition (2.24) we find that
>
> $$
> \mathrm{F}^{\Omega}\left(X_{N}, U\right)=\frac{1}{2 \mathrm{c}_{\mathrm{d}}}\left(\int_{\Omega}\left|\nabla u_{\alpha}\right|^{2}-\mathrm{c}_{\mathrm{d}} \sum_{i, x_{i} \in \Omega} \mathrm{~g}\left(\alpha_{i}\right)\right)-\sum_{i, x_{i} \in \Omega} \int_{U} \mathbf{f}_{\alpha_{i}}\left(x-x_{i}\right) d \mu(x)+\sum_{i, x_{i} \in \Omega} \mathrm{~h}\left(x_{i}\right) .
> $$
>
> We now define $\mathrm{g}_{\eta}=\min (\mathrm{g}, \mathrm{g}(\eta))$ and note that $\mathbf{f}_{\alpha, \eta}=\mathrm{g}_{\eta}-\mathrm{g}_{\alpha}$. To prove (B.3) we apply again the previous result in $\Omega$ to the same $u$ with $\alpha_{i}$ as above, and this time $\eta_{i} \geq \widetilde{\mathrm{r}}_{i}$ with equality if $\operatorname{dist}\left(x_{i}, \partial \Omega \backslash \partial U\right) \leq \frac{1}{2}$. We return to the nonpositive first term in the right-hand side of (B.5) and bound it above and below by
>
> $$
> \begin{aligned}
> & \mathrm{c}_{\mathrm{d}} \sum_{i \neq j}\left(\mathrm{~g}_{\eta_{i}}\left(\left|x_{i}-x_{j}\right|+\alpha_{j}\right)-\mathrm{g}\left(\left|x_{i}-x_{j}\right|-\alpha_{j}\right)\right)_{-} \leq \sum_{i \neq j} \mathrm{c}_{\mathrm{d}} \int_{\mathbb{R}^{\mathrm{d}}} \mathbf{f}_{\alpha_{i}, \eta_{i}}\left(x-x_{i}\right) d \delta_{x_{j}}^{\left(\alpha_{j}\right)} \\
> & \leq \sum_{i \neq j} \mathrm{c}_{\mathrm{d}} \int_{\mathbb{R}^{\mathrm{d}}}\left(\mathrm{~g}_{\eta_{i}}\left(x-x_{i}\right)-\mathrm{g}_{\alpha_{i}}\left(x-x_{i}\right)\right) d \delta_{x_{j}}^{\left(\alpha_{j}\right)} \leq \sum_{i \neq j} \mathrm{c}_{\mathrm{d}} \int_{\mathbb{R}^{\mathrm{d}}}\left(\mathrm{~g}\left(\eta_{i}\right)-\mathrm{g}_{\alpha_{i}}\left(\left|x_{i}-x_{j}\right|+\alpha_{j}\right)\right)_{-},
> \end{aligned}
> $$
>
> where we used the fact that $\mathrm{g}_{\alpha}$ is radial decreasing. Combining the previous relations, we find
>
> $$
> \begin{aligned}
> & \mathrm{c}_{\mathrm{d}} \sum_{x_{i}, x_{j} \in \Omega, i \neq j}\left(\mathrm{~g}_{\alpha_{i}}\left(\left|x_{i}-x_{j}\right|+\alpha_{j}\right)-\mathrm{g}\left(\eta_{i}\right)\right)_{+} \\
> & \quad \leq\left(\int_{\Omega}\left|\nabla u_{\vec{\alpha}}\right|^{2}-\mathrm{c}_{\mathrm{d}} \sum_{i, x_{i} \in \Omega} \mathrm{~g}\left(\alpha_{i}\right)-2 \mathrm{c}_{\mathrm{d}} \sum_{i, x_{i} \in \Omega} \int_{U} \mathbf{f}_{\alpha_{i}}\left(x-x_{i}\right) d \mu\right) \\
> & \quad-\left(\int_{\Omega}\left|\nabla u_{\vec{\eta}}\right|^{2}-\mathrm{c}_{\mathrm{d}} \sum_{i, x_{i} \in \Omega} \mathrm{~g}\left(\eta_{i}\right)-2 \mathrm{c}_{\mathrm{d}} \sum_{i, x_{i} \in \Omega} \int_{U} \mathbf{f}_{\eta_{i}}\left(x-x_{i}\right) d \mu\right) .
> \end{aligned}
> $$
>
> Letting all $\alpha_{i} \rightarrow 0$ if $\operatorname{dist}\left(x_{i}, \partial \Omega \backslash \partial U\right) \geq 1$ we find $\mathrm{F}^{\Omega}\left(X_{N}, U\right)$ in the right-hand side in view of (B.6) (up to $\left.\sum \mathrm{h}\left(x_{i}\right)\right)$ and $\mathrm{c}_{\mathrm{d}} \sum\left(\mathrm{g}\left(\left|x_{i}-x_{j}\right|\right)-\mathrm{g}\left(\eta_{i}\right)\right)_{+}$in the left-hand side. This finishes the proof. $\square$

 B.2. Local energy controls. We now show how the quantities based on F control the energy and the number of points locally. We will state all the results for $\mathrm{F}^{\Omega}$ and $\widetilde{\widetilde{r}}$, of course it implies them also for F and $\widehat{\mathrm{r}}$.

The following result shows that despite the cancellation between the two possibly very large terms $\int_{\mathbb{R}^{\mathrm{d}}}\left|\nabla u_{\vec{\eta}}\right|^{2}$ and $\mathrm{c}_{\mathrm{d}} \sum_{i=1}^{N} \mathrm{~g}\left(\eta_{i}\right)$, when choosing $\eta_{i}=\mathrm{r}_{i}$ we may control each of these two terms by the energy. It is adapted from \[LS2, Lemma 2.7\].

Lemma B.2. There exist $C>0$ depending only on d and $\|\mu\|_{L^{\infty}}$ such that for any configuration $X_{N}$ in $U$ and $u$ corresponding via (2.22), and for any $\Omega \subseteq U$,

$$
\sum_{i, x_{i} \in \Omega} \mathrm{~g}\left(\widetilde{\widetilde{r}}_{i}\right) \leq 2 \mathrm{~F}^{\Omega}\left(X_{N}, U\right)+C \#\left(\left\{X_{N}\right\} \cap \Omega\right)
$$

and

$$
\int_{\Omega}\left|\nabla u_{\widetilde{r}_{i}}\right|^{2} \leq 4 \mathrm{c}_{\mathrm{d}} \mathrm{~F}^{\Omega}\left(X_{N}, U\right)+C \#\left(\left\{X_{N}\right\} \cap \Omega\right)
$$

with $\widetilde{\widetilde{r}}$ as in (2.25) and computed with respect to $\Omega$.

Remark B.3. With the same proof, we can prove analogous results for $\mathrm{H}_{U}$ and G.

> [!proof]- Proof
> Let us proceed as in Lemma B. 1 with $\eta_{i}=\frac{1}{4} \min \left(1, \operatorname{dist}\left(x_{i}, \partial U \cap \Omega\right)\right)$ and $\alpha_{i}=\widetilde{\mathrm{r}}_{i}$. We note that the assumptions of the lemma are verified in $\Omega$ since the size of the balls intersecting $\partial \Omega$ is not changed and $\alpha_{i} \leq \eta_{i}$ for each $i$. We obtain as in (B.5) that
>
> $$
> \begin{aligned}
> T:=\int_{\Omega}\left|\nabla u_{\vec{\eta}}\right|^{2}- & c_{\mathrm{d}} \sum_{i, x_{i} \in \Omega} \mathrm{~g}\left(\eta_{i}\right)-2 \mathrm{c}_{\mathrm{d}} \int_{\Omega} \mathbf{f}_{\eta_{i}}\left(x-x_{i}\right) d \mu \\
> & \quad-\left(\int_{\Omega}\left|\nabla u_{\vec{\alpha}}\right|^{2}-\mathrm{c}_{\mathrm{d}} \sum_{i=1}^{N} \mathrm{~g}\left(\alpha_{i}\right)-2 \mathrm{c}_{\mathrm{d}} \int_{\Omega} \mathbf{f}_{\alpha_{i}}\left(x-x_{i}\right) d \mu\right) \\
> & \quad \leq \mathrm{c}_{\mathrm{d}} \sum_{i, j \neq i} \int_{\Omega} \mathbf{f}_{\alpha_{i}, \eta_{i}}\left(x-x_{i}\right)\left(\sum_{j} \delta_{x_{j}}^{\left(\alpha_{j}\right)}+\delta_{x_{j}}^{\left(\eta_{j}\right)}\right) .
> \end{aligned}
> $$
>
> Assume first that $x_{i}$ is such that $\operatorname{dist}\left(x_{i}, \partial U \cap \Omega\right) \geq 1$ and $\widetilde{\breve{r}}_{i}<1 / 20$. Then $\operatorname{dist}\left(x_{i}, \partial \Omega \backslash \partial U\right) \geq 1$ and $\widetilde{\widetilde{r}}_{i}=\widetilde{\mathbf{r}}_{i}=\mathbf{r}_{i}=\frac{1}{4} \min _{j \neq i}\left|x_{i}-x_{j}\right|$, in view of the definitions of $\widetilde{\mathbf{r}}_{i}$ and $\widetilde{\mathbf{r}}_{i}$. Using that $\mathbf{f}_{\alpha_{i}, \eta_{i}} \leq 0$ we may bound
>
> $$
> \int \mathbf{f}_{\alpha_{i}, \eta_{i}}\left(x-x_{i}\right) \sum_{j \neq i}\left(\delta_{x_{j}}^{\left(\alpha_{j}\right)}+\delta_{x_{j}}^{\left(\eta_{j}\right)}\right) \leq \int \mathbf{f}_{\alpha_{i}, \eta_{i}}\left(x-x_{i}\right) \sum_{j, x_{j} \text { nearest neighbor to } x_{i}} \delta_{x_{j}}^{\left(\alpha_{j}\right)} .
> $$
>
> We then note that $\mathbf{f}_{\alpha_{i}, \eta_{i}}\left(x-x_{i}\right)=\mathrm{g}_{\eta_{i}}\left(x-x_{i}\right)-\mathrm{g}_{\alpha_{i}}\left(x-x_{i}\right) \leq \mathrm{g}\left(\eta_{i}\right)-\mathrm{g}_{\mathrm{r}_{i}}\left(x-x_{i}\right)$ (with the notation as in the previous proof) using the definition of $\alpha_{i}$. For $x_{j}$ nearest neighbor to $x_{i}$ we have $\left|x_{i}-x_{j}\right|=4 \mathrm{r}_{i}<1 / 5$, hence also $\operatorname{dist}\left(x_{j}, \partial \Omega \backslash \partial U\right) \geq \frac{1}{2}$ by the triangle inequality, which implies by definition of $\widetilde{\mathrm{r}}_{j}$ that $\widetilde{\mathrm{r}}_{j} \leq \frac{1}{4} \min _{k \neq j}\left|x_{k}-x_{j}\right| \leq \mathrm{r}_{i}<1 / 20$. The support of $\delta_{x_{j}}^{\left(\alpha_{j}\right)}=\delta_{x_{j}}^{\left(\widetilde{r}_{j}\right)}$ is thus contained in $B\left(x_{i}, 5 \mathrm{r}_{i}\right)$, where $\mathrm{gr}_{i}\left(x-x_{i}\right) \geq \mathrm{g}\left(5 \mathrm{r}_{i}\right)$ by monotonicity of g . We thus find that the right-hand side is bounded above in this case by
>
> $$
> \mathrm{g}\left(\eta_{i}\right)-\mathrm{g}\left(5 \mathrm{r}_{i}\right)=\mathrm{g}\left(\eta_{i}\right)-\mathrm{g}\left(5 \widetilde{\widetilde{r}}_{i}\right) .
> $$
>
> On the other hand, if $\widetilde{\widetilde{r}}_{i} \geq 1 / 20$ then $5 \widetilde{\mathrm{r}}_{i} \geq \eta_{i}$ and the same bound is true as well since the left-hand side is nonpositive. If $\operatorname{dist}\left(x_{i}, \partial U \cap \Omega\right) \leq 1$ and $\widetilde{\widetilde{r}}_{i}=\mathrm{r}_{i} \leq 1 / 20$ then the same reasoning as above applies. If on the contrary $\operatorname{dist}\left(x_{i}, \partial U \cap \Omega\right) \leq 1$ and $\widetilde{\widetilde{r}}_{i}<\mathbf{r}_{i}$, then $\widetilde{\widetilde{r}}_{i}=\frac{1}{4} \operatorname{dist}\left(x_{i}, \partial U \cap \Omega\right)=\eta_{i}$ and $\mathrm{g}\left(\eta_{i}\right)-\mathrm{g}\left(\widetilde{\mathrm{r}}_{i}\right) \geq 0$, so the result holds as well.
>
> Summing over $i$, we have thus obtained that
>
> $$
> T \leq c_{d} \sum_{i, x_{i} \in \Omega}\left(g\left(\eta_{i}\right)-g\left(5 \widetilde{\widetilde{r}}_{i}\right)\right) .
> $$
>
> On the other hand, by definition of $T$ and choice of $\alpha_{i}$ and $\eta_{i}$, we may also write
>
> $$
> \begin{aligned}
> T \geq-\int_{\Omega}\left|\nabla u_{\widetilde{r}_{i}}\right|^{2}+\mathrm{c}_{\mathrm{d}} & \sum_{i, x_{i} \in \Omega} \mathrm{~g}\left(\widetilde{\mathrm{r}}_{i}\right)+2 \mathrm{c}_{\mathrm{d}} \sum_{i, x_{i} \in \Omega} \int_{\Omega} \mathbf{f}_{\widetilde{r}_{i}}\left(x-x_{i}\right) d \mu \\
> & \quad-2 \mathrm{c}_{\mathrm{d}} \sum_{i, x_{i} \in \Omega} \int_{\Omega} \mathbf{f}_{\eta_{i}}\left(x-x_{i}\right) d \mu-\mathrm{c}_{\mathrm{d}} \sum_{i, x_{i} \in \Omega} \mathrm{~g}\left(\eta_{i}\right) \\
> & \quad \geq-2 \mathrm{c}_{\mathrm{d}}\left(\mathrm{~F}^{\Omega}\left(X_{N}, U\right)-\sum_{i, x_{i} \in \Omega} \mathrm{~h}\left(x_{i}\right)\right)-\mathrm{c}_{\mathrm{d}} \sum_{i, x_{i} \in \Omega} \mathrm{~g}\left(\eta_{i}\right) .
> \end{aligned}
> $$
>
> Combining the two relations we deduce
>
> $$
> \mathrm{F}^{\Omega}\left(X_{N}, U\right)-\sum_{i, x_{i} \in \Omega} \mathrm{~h}\left(x_{i}\right) \geq-\sum_{i, x_{i} \in \Omega} \mathrm{~g}\left(\eta_{i}\right)+\frac{1}{2} \sum_{i, x_{i} \in \Omega} \mathrm{~g}\left(5 \widetilde{\widetilde{r}}_{i}\right)
> $$
>
> By definition of h (2.20) and choice of $\eta_{i}$ we have $\sum_{i, x_{i} \in \Omega} \mathrm{~h}\left(x_{i}\right)-\mathrm{g}\left(\eta_{i}\right) \geq-C \#\left(\left\{X_{N}\right\} \cap \Omega\right)$ and we deduce
>
> $$
> \sum_{i, x_{i} \in \Omega} \mathrm{~g}\left(\widetilde{\widetilde{r}}_{i}\right) \leq 2 \mathrm{~F}^{\Omega}\left(X_{N}, U\right)+C \#\left(\left\{X_{N}\right\} \cap \Omega\right)
> $$
>
> which proves (B.7). In addition, applying (B.3) (with simply zero left-hand side) with $\eta_{i}=\widetilde{\widetilde{r}}_{i}$ we have
>
> $$
> \mathrm{F}^{\Omega}\left(X_{N}, U\right) \geq \frac{1}{2 \mathrm{c}_{\mathrm{d}}}\left(\int_{\Omega}\left|\nabla u_{\widetilde{r}_{i}}\right|^{2}-\mathrm{c}_{\mathrm{d}} \sum_{i, x_{i} \in \Omega} \mathrm{~g}\left(\widetilde{\mathrm{r}}_{i}\right)-2 \mathrm{c}_{\mathrm{d}} \sum_{i, x_{i} \in \Omega} \int_{\Omega}{\underset{\widetilde{\widetilde{r}}}{\tilde{r}}}_{i}\left(x-x_{i}\right) d \mu\right)
> $$
>
> hence (B.8) follows after rearranging terms and using (6.18). $\square$



We turn to showing how the energy controls the fluctuations. The next lemma is adapted from previous results, such as \[RS\]. The first result (B.10) allows to treat the case of an excess of points and control it using only the energy outside the set, while (B.9) allows to treat the case of a deficit of points and control it using only the energy inside the set. The last two results provide improvements when considering balls and using the energy in a larger set.

Lemma B. 4 (Control of charge discrepancies). Let $X_{N}$ be a configuration in $U$, let $u$ be associated via (2.22), and let $\Omega$ be a set of finite perimeter included in $U$. We have

$$
\left|\min \left(\int_{\Omega} \sum_{i=1}^{N} \delta_{x_{i}}-\int_{\Omega} d \mu, 0\right)\right| \leq C\|\mu\|_{L^{\infty}}|\partial \Omega|+C|\partial \Omega|^{\frac{1}{2}}\left\|\nabla u_{\widetilde{\mathrm{r}}}\right\|_{L^{2}(\{x \in \Omega, \operatorname{dist}(x, \partial \Omega) \leq 1\})},
$$

with $\widetilde{\widetilde{r}}$ computed with respect to any set containing $\Omega$, and if in addition $\Omega$ is at distance $\geq 1$ from $\partial U$,

$$
\max \left(\int_{\Omega} \sum_{i=1}^{N} \delta_{x_{i}}-\int_{\Omega} d \mu, 0\right) \leq C\|\mu\|_{L^{\infty}}|\partial \Omega|+C|\partial \Omega|^{\frac{1}{2}}\left\|\nabla u_{\widetilde{\mathrm{r}}}\right\|_{L^{2}(\{x \notin \Omega, \operatorname{dist}(x, \partial \Omega) \leq 1\})},
$$

where $C$ depends only on d . Let $B_{R} \subseteq U$ be a ball of sidelength $R>2$ and let

$$
D=\int_{B_{R}} \sum_{i=1}^{N} \delta_{x_{i}}-\int_{B_{R}} d \mu .
$$

If $D \leq 0$ then

$$
\frac{D^{2}}{R^{\mathrm{d}-2}}\left|\min \left(1, \frac{D}{\|\mu\|_{L^{\infty}\left(B_{R}\right)} R^{\mathrm{d}}}\right)\right| \leq C \int_{B_{R}}\left|\nabla u_{\widetilde{\mathrm{r}}}\right|^{2},
$$

and if $D \geq 0$ and $B_{2 R} \subseteq U$

$$
\frac{D^{2}}{R^{\mathrm{d}-2}} \min \left(1, \frac{D}{\|\mu\|_{L^{\infty}\left(B_{2 R}\right)} R^{\mathrm{d}}}\right) \leq C \int_{B_{2 R}}\left|\nabla u_{\widetilde{\mathrm{r}}}\right|^{2}
$$

where $C$ depends only on d .

> [!proof]- Proof
> Let $\chi$ be a smooth nonnegative function equal to 1 at distance $\leq \frac{1}{2}$ from $\Omega$ and vanishing at distance $\geq 1$ from $\Omega$ outside that set. Let $\xi$ be a smooth nonnegative function equal to 1 for points in $\Omega$ at distance $\geq 1$ from $\partial \Omega$, and vanishing outside $\Omega$. Their gradient can be bounded by $C$ and $\|\nabla \chi\|_{L^{2}}$ and $\|\nabla \xi\|_{L^{2}}$ can be bounded by $C|\partial \Omega|^{\frac{1}{2}}$. Since $\widetilde{\widetilde{r}}_{i} \leq \frac{1}{4}$ for each $i$, we have
>
> $$
> \int \xi \sum_{i=1}^{N} \delta_{x_{i}}^{\left(\widetilde{r}_{i}\right)} \leq \int_{\Omega} \sum_{i=1}^{N} \delta_{x_{i}} \leq \int \chi \sum_{i=1}^{N} \delta_{x_{i}}^{\left(\widetilde{r}_{i}\right)} .
> $$
>
> Using (2.22), integrating by parts, using the fact that $\partial_{\nu} u_{\widetilde{\mathrm{r}}}=0$ on $\partial U$ and the Cauchy-Schwarz inequality, we find
>
> $$
> \left|\int_{\Omega} \chi d\left(\sum_{i=1}^{N} \delta_{x_{i}}^{\widetilde{\Upsilon}_{i}}-\mu\right)\right| \leq \frac{1}{\mathrm{c}_{\mathrm{d}}}\|\nabla \chi\|_{L^{2}}\left\|\nabla u_{\widetilde{\mathrm{r}}}\right\|_{L^{2}(\operatorname{supp} \nabla \chi)} \leq C|\partial \Omega|^{\frac{1}{2}}\left\|\nabla u_{\widetilde{\mathrm{r}}}\right\|_{L^{2}(\operatorname{supp} \nabla \chi)}
> $$
>
> and the same for $\xi$. Meanwhile
>
> $$
> \left|\int_{\mathbb{R}^{d}}\left(\mathbf{1}_{\Omega}-\chi\right) d \mu\right| \leq C|\partial \Omega|\|\mu\|_{L^{\infty}}
> $$
>
> and the same for $\xi$. Let us now first assume that $\int_{\Omega} \sum_{i=1}^{N} \delta_{x_{i}}-\int_{\Omega} d \mu \geq 0$. Then in view of (B.13) and the above, we have
>
> $$
> \begin{aligned}
> 0 \leq \int_{\Omega} \sum_{i=1}^{N} \delta_{x_{i}}-\int_{\Omega} d \mu \leq \int_{\Omega} \chi\left(\sum_{i=1}^{N} \delta_{x_{i}}^{\widetilde{\widetilde{r}}_{i}}-d \mu\right) & +O\left(|\partial \Omega|\|\mu\|_{L^{\infty}}\right) \\
> & \leq C|\partial \Omega|^{\frac{1}{2}}\left\|\nabla u_{\widetilde{\widetilde{r}}}\right\|_{L^{2}(\operatorname{supp} \nabla \chi)}+C|\partial \Omega|\|\mu\|_{L^{\infty}}
> \end{aligned}
> $$
>
> In all cases, the result (B.10) follows. The proof of (B.9) is similar. Let us now turn to (B.11) and (B.12), following \[RS, Lemma 4.6\]. We first consider the case that $D>0$ and note that if
>
> $$
> R+\eta \leq t \leq T:=\min \left(2 R,\left((R+\eta)^{\mathrm{d}}+\frac{D}{C\|\mu\|_{L^{\infty}\left(B_{2 R}\right)}}\right)^{\frac{1}{\mathrm{~d}}}\right)
> $$
>
> with $C$ well-chosen, we have
>
> $$
> \begin{aligned}
> -\int_{\partial B_{t}} \frac{\partial u_{\widetilde{r}}}{\partial \nu} & \left.=-\int_{B_{t}} \Delta u_{\widetilde{r}}=\mathrm{c}_{\mathrm{d}} \int_{B_{t}}\left(\sum_{i=1}^{N} \delta_{x_{i}}^{\widetilde{\mathrm{r}}_{i}}\right)-d \mu\right) \\
> & \geq \mathrm{c}_{\mathrm{d}}\left(D-\int_{B_{t} \backslash B_{R}} d \mu\right) \geq \mathrm{c}_{\mathrm{d}} D-C\|\mu\|_{L^{\infty}}\left(t^{\mathrm{d}}-R^{\mathrm{d}}\right) \geq \frac{\mathrm{c}_{\mathrm{d}}}{2} D,
> \end{aligned}
> $$
>
> if we choose the same $C$ in (B.14) depending only on d. By the Cauchy-Schwarz inequality, the previous estimate, and explicit integration, there holds
>
> $$
> \begin{aligned}
> \int_{B_{2 R}}\left|\nabla u_{\widetilde{\mathrm{r}}}\right|^{2} & \geq \int_{R+\eta}^{T} \frac{1}{\left|\partial B_{t}\right|}\left(\int_{\partial B_{t}} \frac{\partial u_{\widetilde{\mathbf{r}}}}{\partial \nu}\right)^{2} d t \\
> & \geq C D^{2} \int_{R+\eta}^{T} t^{-(\mathrm{d}-1)} d t=C D^{2}(\mathrm{~g}(R+\eta)-\mathrm{g}(T)),
> \end{aligned}
> $$
>
> with $C$ depending only on d. Inserting the definition of $T$ and rearranging terms, one easily checks that we obtain (B.12). There remains to treat the case where $D \leq 0$. This time, we let
>
> $$
> T \leq t \leq R-\eta, \quad T:=\left((R-\eta)^{\mathrm{d}}-\frac{D}{C\|\mu\|_{L^{\infty}\left(B_{R}\right)}}\right)^{\frac{1}{\mathrm{~d}}}
> $$
>
> and if $C$ is well-chosen we have
>
> $$
> \begin{aligned}
> -\int_{\partial B_{t}} \frac{\partial u_{\widetilde{r}}}{\partial \nu} & \left.=-\int_{B t} \Delta u_{\widetilde{\mathrm{r}}}=\mathrm{c}_{\mathrm{d}} \int_{B t}\left(\sum_{i=1}^{N} \delta_{x_{i}}^{\widetilde{\mathrm{r}}_{\mathrm{i}}}\right)-d \mu\right) \\
> & \leq \mathrm{c}_{\mathrm{d}}\left(D+\int_{B_{R} \backslash B_{r}} d \mu\right) \leq \frac{\mathrm{c}_{\mathrm{d}}}{2} D
> \end{aligned}
> $$
>
> and the rest of the proof is analogous, integrating from $T$ to $R-\eta$. $\square$



The next lemma is similar to \[LS2, Prop. 2.5\].

Lemma B.5. Let $\varphi$ be a Lipschitz function in $U$ with bounded support. Let $\Omega$ be an open set with finite perimeter containing a 1-neighborhood of the support of $\varphi$ in $U$. For any configuration $X_{N}$ in $U$, letting $u$ be defined as in (2.22) (resp. $v$ as in (2.27)), we have (B.15)

$$
\left|\int_{\mathbb{R}^{d}} \varphi\left(\sum_{i=1}^{N} \delta_{x_{i}}-d \mu\right)\right| \leq C\|\nabla \varphi\|_{L^{\infty}(\Omega)}\left(\left(|\partial \Omega|^{\frac{1}{2}}+|\Omega|^{\frac{1}{2}}\right)\left\|\nabla u_{\widetilde{\mathbf{r}}}\right\|_{L^{2}(\Omega)}+|\Omega|\|\mu\|_{L^{\infty}(\Omega)}\right),
$$

(and resp. the same with $v_{\widetilde{\Upsilon}}$ in place of $u_{\widetilde{\Upsilon}}$ ), where $C$ depends only on d and $\widetilde{\widetilde{r}}$ is computed with respect to any set containing $\Omega$.

> [!proof]- Proof
> We may find $\chi$ a smooth cutoff function equal to 1 in a 1/2-neighborhood of the support of $\varphi$ and equal to 0 outside $\Omega$, such that $\int|\nabla \chi|^{2} \leq C|\partial \Omega|$. Integrating (2.22) against $\chi$ we thus get
>
> $$
> \left|\int \chi\left(\sum_{i=1}^{N} \delta_{x_{i}}^{\widetilde{\Upsilon}_{i}}-d \mu\right)\right| \leq \frac{1}{\mathrm{c}_{\mathrm{d}}}\|\nabla \chi\|_{L^{2}}\left\|\nabla u_{\widetilde{\mathrm{r}}}\right\|_{L^{2}(\Omega)} \leq C|\partial \Omega|^{\frac{1}{2}}\left\|\nabla u_{\widetilde{\widetilde{r}}}\right\|_{L^{2}(\Omega)},
> $$
>
> where $C$ depends only on d. It follows that letting $\# I$ denote the number of balls $B\left(x_{i}, \frac{1}{4}\right)$ intersecting $\Omega$, we also have
>
> $$
> \# I \leq \int_{\Omega} d \mu+C|\partial \Omega|^{\frac{1}{2}}\left\|\nabla u_{\widetilde{\mathrm{r}}}\right\|_{L^{2}(\Omega)} .
> $$
>
> Secondly, integrating (2.22) against $\varphi$, we have
>
> $$
> \left|\int_{U}\left(\sum_{i=1}^{N} \delta_{x_{i}}^{\widetilde{\widetilde{r}}_{i}}-d \mu\right) \varphi\right|=\frac{1}{\mathrm{c}_{\mathrm{d}}}\left|\int_{U} \nabla u_{\widetilde{\mathrm{r}}} \cdot \nabla \varphi\right| \leq C|\Omega|^{\frac{1}{2}}\|\nabla \varphi\|_{L^{\infty}}\left\|\nabla u_{\widetilde{\mathrm{r}}}\right\|_{L^{2}(\Omega)} .
> $$
>
> On the other hand, since by definition $\widetilde{\widetilde{r}}_{i} \leq \frac{1}{4}$ for each $i$, we have
>
> $$
> \left|\int_{U}\left(\sum_{i=1}^{N}\left(\delta_{x_{i}}-\delta_{x_{i}}^{\widetilde{\widetilde{r}}_{i}}\right)\right) \varphi\right| \leq \# I\|\nabla \varphi\|_{L^{\infty}} .
> $$
>
> Combining this with (B.17) and (B.16), we get the result. $\square$



## Appendix C. Proof of the screening result

The goal of this appendix is to prove the screening result of Propositions 4.1. This follows from adapting and optimizing the procedure from \[SS2, RS, PS\], in particular \[PS\] simplified to the Coulomb case.

Let us first informally describe thing for the outer screening. We will work with "electric fields" $E$ which are meant to be gradients of the potentials $u$ of (2.22) or $w$ of (2.30), or more generally to satisfy relations of the form

$$
-\operatorname{div} E=\mathrm{c}_{\mathrm{d}}\left(\sum_{i=1}^{n} \delta_{x_{i}}-\mu\right) .
$$

A truncated version of $E$ can be defined just as in (2.14): for any $E$ satisfying a relation of the form (C.1) we let

$$
E_{\widetilde{\mathbf{r}}}=E-\sum_{i=1}^{n} \nabla \mathbf{f}_{\widetilde{r}_{i}}\left(x-x_{i}\right)
$$

where $\widetilde{\mathrm{r}}_{i}$ is as in (2.23). Assume we are given a configuration $X$ (with unspecified number of points) in a hyperrectangle, together with its electric field $E$, and assume roughly that we control well its energy near the boundary of a hyperrectangle $Q_{T}$ of sidelengths close to $T$. The goal of the screening is to modify the configuration $X$ and the electric field $E$ only outside of $Q_{T-1}$ and to extend them to a "screened" configuration $X^{0}$ and a "screened" electric field $E^{0}$ in $Q_{T+\ell} \in \mathcal{Q}_{T+\ell}$ in such a way that

$$
\begin{cases}-\operatorname{div} E^{0}=\mathrm{c}_{\mathrm{d}}\left(\sum_{p \in X^{0}} \delta_{p}-\mu\right) & \text { in } Q_{T+\ell} \cap U \\ E^{0} \cdot \nu=0 & \text { on } \partial\left(Q_{T+\ell} \cap U\right)\end{cases}
$$

This implies in particular that the screened system is neutral, i.e the number of points of $X^{0}$ must be equal to $\mu\left(Q_{T+\ell} \cap U\right)$. We note that in the Neumann case where $\Omega$ can intersect $\partial U$, the desired boundary condition is already satisfied for the original field on $\partial U$, so there is no need to modify it near $\partial U$.

The screened electric field $E^{0}$ may not be a gradient, however thanks to Lemma 3.4 its energy provides an upper bound for computing $\mathrm{F}\left(X^{0}, Q_{T+\ell} \cap U\right)$. The goal of the construction is to show that we can build $E^{0}$ and $X^{0}$ without adding too much energy to that of the original configuration, which will allow to bound $\mathrm{F}\left(X^{0}, Q_{T+\ell} \cap U\right)$ in terms of $\mathrm{H}_{U}(X, \Omega)$. In order to accomplish this, we will split the region to be filled into cells where we solve appropriate elliptic problems and estimate the energies by elliptic regularity estimates. In order to "absorb" and screen the effect of the possibly rough data on $\partial Q_{T}$, we need a certain distance $\ell$, which has to be large enough in terms of the energy of $E$, this leads to the "screenability condition" bound on $\ell$, as previously mentioned. C.1. Finding a good boundary. We focus on the outer screening proof, the proof of the inner case is analogous (for details of what to do near the corners, one may refer to \[RNS\]).

Assume then that $\Omega=Q_{R} \cap U$. Since $U$ is assumed to be a disjoint union of parallel hyperrectangles, $\Omega$ is itself a hyperrectangle.

We are given a configuration $X_{n}$ in $Q_{R} \cap U$ with $\tilde{\ell} \geq \ell \geq C$, and $u$ is as in (4.1) We set $E=\nabla u$ with the notation $E_{\widetilde{\mathrm{r}}}$ defined in (C.2). We also let

$$
M:=\int_{\left(Q_{T+4} \backslash Q_{T-4}\right) \cap U}\left|\nabla u_{\widetilde{\widehat{r}}}\right|^{2} .
$$

By a pigeonhole principle, there exists a $T \in[R-2 \widetilde{\ell}, R-\widetilde{\ell}]$ such that

$$
\begin{gathered}
M:=\int_{\left(Q_{T+4} \backslash Q_{T-4}\right) \cap U}\left|\nabla u_{\widetilde{r}}\right|^{2} \leq \frac{S\left(X_{n}\right)}{\widetilde{\ell}} \\
M_{\ell}:=\max _{x} \int_{\left(Q_{T+4} \backslash Q_{T-4}\right) \cap \square_{\ell}(x) \cap U}\left|\nabla u_{\widetilde{r}}\right|^{2} \leq S^{\prime}\left(X_{n}\right),
\end{gathered}
$$

resp. with $Q_{T+4} \backslash Q_{T-4}$. We recall that on $\partial U$ we have a zero Neumann boundary condition for $u$ so the desired final condition is already satisfied there.

By a mean value argument we can find $\Gamma$ a piecewise affine boundary (with slopes in a given set, alternating only at distances bounded above and below) of a set containing $Q_{T} \cap U$ and contained in $Q_{T+1} \cap U$ such that

$$
\int_{\Gamma \cap U}\left|E_{\breve{r}}\right|^{2} \leq C M, \quad \sup _{x} \int_{\Gamma \cap Q(x, \ell) \cap U}\left|E_{\breve{r}}\right|^{2} \leq C M_{\ell} .
$$

We note that as soon as $\widetilde{\ell}$ is large enough, we only consider regions at distance $\geq 1$ from $\partial \Omega$, so there is no difference between $\widetilde{\mathrm{r}}$ and $\widetilde{\widetilde{r}}$ there.

We take it to be the boundary relative to $U$ of a set containing $Q_{T} \cap U$ and contained in $Q_{T+1} \cap U$, and we then complete it by a subset $\Gamma^{\prime}$ of $\partial U$ in such a way that $\Gamma \cup \Gamma^{\prime}$ then encloses a closed domain of $\bar{U} \cap \bar{Q}_{T}$. We also recall that by assumption $U$ is a union of hyperrectangles and that $\partial Q_{R}$ is parallel to the sides of $U$. In all cases we denote by $\mathcal{O}$ (like "old") the part of $Q_{T+1} \cap U$ delimited by $\Gamma \cup \Gamma^{\prime}$ and by $\mathcal{N}$ (like "new") the set $\Omega \backslash \mathcal{O}$. We keep $X_{n}$ and $E$ unchanged in $\mathcal{O}$ and discard the points of $X_{n}$ in $\mathcal{N}$ to replace them by new ones. We note that the good boundary $\Gamma$ may intersect some $B\left(x_{i}, \widetilde{\mathrm{r}}_{i}\right)$ balls centered at points of $X_{n}$. These balls will need to be "completed", i.e. the contributions of $\delta_{x_{i}}^{\left(\widetilde{r}_{i}\right)} \mathbf{1}_{Q_{T} \backslash \mathcal{O}}$ to be retained. C.2. Preliminary lemmas. We start with a series of preliminary results which will be the building blocks for the construction of $E^{0}$.

Lemma C. 1 (Correcting fluxes on rectangles). Let $H$ be a hyperrectangle of $\mathbb{R}^{\mathrm{d}}$ with sidelengths in $[\ell, C \ell]$ with $C$ depending only on d . Let $g \in L^{2}(\partial H)$. Then there exists a constant $C$ depending only d such that the mean zero solution of

$$
\begin{cases}-\Delta h=\int_{\partial H} g & \text { in } H \\ \partial_{\nu} h=g & \text { on } \partial H\end{cases}
$$

satisfies the estimate

$$
\int_{H}|\nabla h|^{2} \leq C \ell \int_{\partial H}|g|^{2} .
$$

> [!proof]- Proof
> This is \[RS, Lemma 5.8\]. $\square$



The next lemma serves to complete the smeared charges which were "cut" into two pieces by the choice of the good boundary. The proof can be deduced from an inspection of that of \[PS, Lemma 6.6\].

Lemma C. 2 (Completing charges near the boundary). Let $\mathcal{R}$ be a hyperrectangle in $\mathbb{R}^{\mathrm{d}}$ of center 0 and sidelengths in $[a, C a]$ with $C$ depending only on d . Let $F$ be a face of $\mathcal{R}$. Let $X_{n}$ be a configuration of points contained in an 1/4-neighborhood of $F$. Let $c$ be a constant such that

$$
c|F|=\mathrm{c}_{\mathrm{d}} \int_{\mathcal{R}} \sum_{i \in X_{\mathcal{R}}} \delta_{x_{i}}^{\left(\widetilde{\mathrm{r}}_{i}\right)} .
$$

The mean-zero solution to

$$
\begin{cases}-\Delta h=\mathrm{c}_{\mathrm{d}} \sum_{p \in X} \delta_{p}^{\left(\widetilde{r}_{p}\right)} & \text { in } \mathcal{R}, \\ \partial_{\nu} h=0 & \text { on } \partial \mathcal{R} \backslash F, \\ \partial_{\nu} h=c & \text { on } F\end{cases}
$$

satisfies

$$
\int_{\mathcal{R}}|\nabla h|^{2} \leq C\left(n^{2} a^{2-\mathrm{d}}+\sum_{i \neq j} \mathrm{~g}\left(x_{i}-x_{j}\right)+\sum_{i=1}^{n} \mathrm{~g}\left(\widetilde{\mathrm{r}}_{i}\right)\right)
$$

where $C$ depends only on $\mathrm{d}, a, b$.

> [!proof]- Proof
> We split $h=u+v$ where
>
> $$
> \begin{cases}-\Delta u=\mathrm{c}_{\mathrm{d}} \sum_{i} \delta_{x_{i}}^{\left(\vec{r}_{i}\right)}-c & \text { in } \mathcal{R} \\ \partial_{\nu} u=0 & \text { on } \partial \mathcal{R},\end{cases}
> $$
>
> and
>
> $$
> \begin{cases}-\Delta v=c \left\lvert\, \frac{|F|}{|\mathcal{R}|}\right. & \text { in } \mathcal{R} \\ \partial_{\nu} v=0 & \text { on } \partial \mathcal{R} \backslash F \\ \partial_{\nu} v=c & \text { on } F .\end{cases}
> $$
>
> The $v$ part is explicitly computable and has energy bounded by $C c^{2} a^{\mathrm{d}} \leq C \# X^{2} a^{2-\mathrm{d}}$. For the $u$ part, we observe that
>
> $$
> u=c_{d} \sum_{i} \int G_{\mathcal{R}}(x, y) \delta_{x_{i}}^{\left(\widetilde{r}_{i}\right)}(y)
> $$
>
> where $G_{\mathcal{R}}(x, y)$ is the Neumann Green function of the hyperrectangle with background 1, as in Proposition A.1. Using the estimate (A.1), we have
>
> $$
> G_{\mathcal{R}}(x, y) \leq C \mathrm{~g}(x-y)
> $$
>
> hence we deduce the result. $\square$



## C.3. Main proof.

We let $I_{\partial}$ be the indices corresponding to the points of $X_{n}$ whose smeared charges touch $\Gamma$, i.e.

$$
I_{\partial}=\left\{i \in[1, n]: B\left(x_{i}, \widetilde{\mathrm{r}}_{i}\right) \cap \Gamma \neq \varnothing\right\}
$$

and define

$$
n_{\mathcal{O}}=\# I_{\partial}+\#\left(\left\{i, x_{i} \in \mathcal{O}\right\} \backslash I_{\partial}\right) .
$$

The goal of the construction is to place an additional $\mathrm{n}-n_{\mathcal{O}}$ points in $\left(Q_{R} \cap U\right) \backslash \mathcal{O}$, where $\mathrm{n}=\mu\left(Q_{R} \cap U\right)$.

Next, we partition $\left(Q_{R} \cap U\right) \backslash \mathcal{O}$ into hyperrectangles $H_{k}$ (or intersections of hyperrectangles with $\left(Q_{R} \cap U\right) \backslash \mathcal{O}$ ) with sidelengths $\in[\ell / C, C \ell]$ for some positive constant $C>0$ (we note that we may always make sure in the construction of $\Gamma$ that the shapes formed by $H_{k} \backslash \mathcal{O}$ are nondegenerate) in such a way that letting $m_{k}$ be the constant such that

$$
c_{\mathrm{d}} m_{k}\left|H_{k}\right|=\int_{\Gamma \cap \partial H_{k}} E_{\widetilde{r}} \cdot \nu-n_{k},
$$

with $\nu$ denoting the outer unit normal to $\mathcal{O}$ and

$$
n_{k}:=\mathrm{c}_{\mathrm{d}} \int_{H_{k}} \sum_{i \in I_{\partial}} \delta_{x_{i}^{\prime}}^{\left(\widetilde{\mathrm{r}}_{i}\right)},
$$

we have $\int_{H_{K}}\left(\mu+m_{k}\right) \in \mathbb{N}$. This is possible if $\left|m_{k}\right|<\frac{1}{2} m$ (recall $\mu \geq m$ ) and can be done by constructing successive strips as in Lemma 3.2, as soon as $\ell>C$ for some $C>0$ depending only on d and $m$.

We will give below a condition for $\left|m_{k}\right|<\frac{1}{2} m$. Now define

$$
\widetilde{\mu}=\mu+\sum_{k} \mathbf{1}_{H_{k}} m_{k} .
$$

Since

$$
n_{\mathcal{O}}=-\frac{1}{\mathrm{c}_{\mathrm{d}}} \int_{\Gamma} E_{\widetilde{\mathrm{r}}} \cdot \nu+\frac{1}{\mathrm{c}_{\mathrm{d}}} \sum_{k} n_{k}+\int_{\mathcal{O}} d \mu
$$

and $\mathrm{n}=\mu(\Omega)$, in view of (C.12) we may check that

$$
\int_{\mathcal{N}} \widetilde{\mu}=\mathrm{n}-n_{\mathcal{O}} .
$$

Step 1: Defining $E^{0}$. We define $E_{\breve{\Upsilon}}^{0}$ as a sum $E_{1}+E_{2}+E_{3}$, some of these terms being zero except for $H_{k}$ that has some boundary in common with $\Gamma$, then denoted $F_{k}$.

The first vector field contains the contribution of the completion of the smeared charges belonging to $I_{\partial}$. We let

$$
E_{1}:=\sum_{k} \mathbf{1}_{H_{k}} \nabla h_{1, k}
$$

where $h_{1, k}$ is the solution of

$$
\begin{cases}\left.-\Delta h_{1, k}=\mathrm{c}_{\mathrm{d}} \sum_{i \in I_{\partial}} \delta_{x_{i}}^{\widetilde{r}_{i}}\right) & \text { in } H_{k}, \\ \partial_{\nu} h_{1, k}=0 & \text { on } \partial H_{k} \backslash \Gamma, \\ \partial_{\nu} h_{1, k}=\frac{-n_{k}}{\left|F_{k}\right|} & \text { on } F_{k},\end{cases}
$$

We note that the definition of $n_{k}$ makes this equation solvable. The second vector field is defined to be $E_{2}=\sum_{k} \mathbf{1}_{H_{k}} \nabla h_{2, k}$ with

$$
\begin{cases}-\Delta h_{2, k}=\mathrm{c}_{\mathrm{d}} m_{k} & \text { in } H_{k}, \\ \partial_{\nu} h_{2, k}=g_{k} & \text { on } \partial H_{k},\end{cases}
$$

where we let $g_{k}=0$ if $H_{k}$ has no face in common with $\Gamma$ and otherwise

$$
g_{k}=-E_{\breve{r}} \cdot \nu+\frac{n_{k}}{\left|F_{k}\right|}
$$

with $E_{\widetilde{\Upsilon}} \cdot \vec{\nu}$ taken with respect to the outer normal to $\mathcal{O}$. We note that this is solvable in view of (C.12) and the definitions of $n_{i}$.

The third vector field consists in the potential generated by a sampled configuration $Z_{\mathrm{n}-n_{\mathcal{O}}}$ in $Q_{R} \cap U \backslash \mathcal{O}$ : we let $E_{3}=\nabla h_{3}$ where $h_{3}$ solves

$$
\begin{cases}-\Delta h_{3}=\mathrm{c}_{\mathrm{d}}\left(\sum_{j=1}^{\mathrm{n}-n_{\mathcal{O}}} \delta_{z_{j}}-\widetilde{\mu}\right) & \text { in } \mathcal{N} \\ \partial_{\nu} h_{3}=0 & \text { on } \partial \mathcal{N} .\end{cases}
$$

We note that this equation is solvable since (C.13) holds. We then define in $\mathcal{N}, E_{\widetilde{\mathrm{r}}}^{0}=$ $\left(E_{1}+E_{2}+E_{3}\right) \mathbf{1}_{\mathcal{N}}+E_{\widetilde{\mathrm{r}}} \mathbf{1}_{\mathcal{O}}$ and $Y_{\mathrm{n}}=\left\{X_{n}, B\left(x_{i}, \widetilde{\mathrm{r}}_{i}\right) \cap \mathcal{O} \neq \varnothing\right\} \cup\left\{Z_{\mathrm{n}-n_{\mathcal{O}}}\right\}$ Finally, we let

$$
E^{0}=E_{\widehat{\mathbf{r}}}^{0}+\sum_{i=1}^{\mathrm{n}} \nabla \mathbf{f}_{\overline{\mathbf{r}}_{i}}\left(x-y_{i}\right)
$$

where the $\overline{\mathrm{r}}_{i}$ are the minimal distances as in (2.23) of $Y_{\mathrm{n}}$. Note that for the points near $\Gamma$, these may not correspond to the previous minimal distances for the configuration $X_{n}$ or $Z_{\mathrm{n}-n_{\mathcal{O}}}$, which is why we use a different notation.

We note that the normal components are always constructed to be continuous across interfaces, so that no divergence is created there, and so $E^{0}$ thus defined satisfies

$$
\begin{cases}-\operatorname{div} E^{0}=\mathrm{c}_{\mathrm{d}}\left(\sum_{i \in Y_{\mathrm{n}}} \delta_{y_{i}}-\mu\right) & \text { in } \Omega \\ E^{0} \cdot \nu=0 & \text { on } \partial \Omega .\end{cases}
$$

Step 2: Controlling $m_{k}$. First we control the $n_{k}$. The results of Lemma B. 4 allow to show that

$$
n_{k}^{2} \leq C \int_{H_{k}}\left|E_{\widehat{r}}\right|^{2} \leq C M_{\ell}, \quad \sum_{k} n_{k}^{2} \leq C M .
$$

We note that it follows in the same way that $\# I_{\partial} \leq C M \leq C \frac{S\left(X_{n}\right)}{\tilde{\ell}}$ with (C.4). To control $m_{k}$ we write that in view of (C.12) and (C.6)

$$
\left|m_{k}\right| \leq C \ell^{-\mathrm{d}} \int_{\Gamma \cap \partial H_{k}}\left|E_{\tilde{\mathrm{r}}}\right|+\left|n_{k}\right| \ell^{-\mathrm{d}} .
$$

Using the Cauchy-Schwarz inequality we bound

$$
\int_{\Gamma \cap \partial H_{k}}\left|E_{\breve{r}}\right| \leq \ell^{\frac{\mathrm{d}-1}{2}} M_{\ell}^{\frac{1}{2}} .
$$

We conclude that

$$
\left|m_{k}\right| \leq C \ell^{-\frac{\mathrm{d}}{2}-\frac{1}{2}} M_{\ell}^{\frac{1}{2}}+C \ell^{-\mathrm{d}} M_{\ell}^{\frac{1}{2}} \leq C \ell^{-\frac{\mathrm{d}}{2}-\frac{1}{2}} M_{\ell}^{\frac{1}{2}} .
$$

The condition $\left|m_{k}\right|<\frac{1}{2} m$ thus is implied by

$$
C M_{\ell}^{\frac{1}{2}} \ell^{\frac{-\mathrm{d}-1}{2}}<\frac{1}{2} m .
$$

This is the screenability condition (4.4). As an alternate, we can also bound

$$
\left|\int_{\mathcal{N}} \mu-\widetilde{\mu}\right| \leq C \sum_{k}\left|m_{k}\right| \ell^{\mathrm{d}} \leq C \ell^{\frac{\mathrm{d}}{2}-\frac{1}{2}} M^{\frac{1}{2}}+C M \leq C \ell^{\mathrm{d}-1}+C \frac{S\left(X_{n}\right)}{\widetilde{\ell}}
$$

in view of (C.6) and (C.4), thus completing the proof of (4.5). In the same way, using Cauchy-Schwarz, we may also write that

$$
m_{k}^{2} \leq C \ell^{-2 \mathrm{~d}} \int_{\Gamma \cap \partial H_{k}}\left|E_{\breve{\Upsilon}}\right|^{2} \ell^{\mathrm{d}-1}+C n_{k}^{2} \ell^{-2 \mathrm{~d}}
$$

and thus

$$
\int_{\mathcal{N}}(\mu-\widetilde{\mu})^{2} \leq C \sum_{k} m_{k}^{2} \ell^{\mathrm{d}} \leq C \ell^{-1} \int_{\Gamma}\left|E_{\widetilde{\mathrm{r}}}\right|^{2}+M \ell^{-\mathrm{d}} \leq C \frac{S\left(X_{n}\right)}{\widetilde{\ell} \ell}
$$

in view of (C.4) and (C.6), thus proving (4.6). Step 3: Estimating the energy of $E^{0}$. To estimate the energy of $E^{0}$ we need to evaluate $\int_{\Omega}\left|E_{\bar{\Gamma}}^{0}\right|^{2}$. First, for $E_{1}$ we use Lemma C. 2 and combine it with (B.3) applied with $\eta_{i}=\frac{1}{4}$ to bound $\sum_{p \neq q} \mathrm{~g}(p-q)$ by the energy in a slightly larger set, thus we are led to

$$
\int_{\mathcal{N}}\left|\left(E_{1}\right)_{\breve{r}}\right|^{2} \leq C\left(\sum_{k} n_{k}^{2}+C M\right) \leq C M,
$$

where we have used (C.3), (C.18), and the geometric properties of $H_{k}$.

For $E_{2}$ we use Lemma C. 1 to get

$$
\int_{H_{k}}\left|E_{2}\right|^{2} \leq C \ell\left(\int_{\partial H_{k} \cap \Gamma}\left|E_{\widehat{\Upsilon}}\right|^{2}+C n_{k}^{2}\right) .
$$

Summing over $k$ and using (C.6), we obtain

$$
\sum_{k} \int_{H_{k}}\left|E_{2}\right|^{2} \leq C \ell M .
$$

For $E_{3}$ we use that, by definition of F,

$$
\int_{\Omega \backslash \mathcal{O}}\left|\nabla h_{3, \widehat{r}}\right|^{2} \leq 2 \mathrm{c}_{\mathrm{d}}\left(\mathrm{~F}\left(Z_{\mathrm{n}-n_{\mathcal{O}}}, \widetilde{\mu}, \mathcal{N}\right)-\sum_{j=1}^{\mathrm{n}-n_{\mathcal{O}}} \mathrm{h}\left(z_{j}\right)\right)+\mathrm{c}_{\mathrm{d}} \sum_{j=1}^{\mathrm{n}-n_{\mathcal{O}}} \mathrm{g}\left(\widehat{\mathrm{r}}_{j}\right)+C\left(\mathrm{n}-n_{\mathcal{O}}\right)
$$

since $\int_{\mathbb{R}^{\mathrm{d}}}\left|\mathbf{f}_{\eta}\right| \leq C$ for each $\eta$ (see (6.18)). Since $E=E_{\widehat{\mathrm{r}}}=\nabla u_{\widetilde{\mathrm{r}}}$ in $\mathcal{O}$, we deduce that

$$
\begin{aligned}
\int_{\Omega}\left|E_{\widetilde{\mathrm{r}}}^{0}\right|^{2} \leq & \int_{\mathcal{O}}\left|\nabla u_{\widetilde{\mathrm{r}}}\right|^{2}+C \ell M+C\left(2 \mathrm{c}_{\mathrm{d}}\left(\mathrm{~F}\left(Z_{\mathrm{n}-n_{\mathcal{O}}}, \widetilde{\mu}, \mathcal{N}\right)-\sum_{j=1}^{\mathrm{n}-n_{\mathcal{O}}} \mathrm{h}\left(z_{j}\right)\right)+\mathrm{c}_{\mathrm{d}} \sum_{j=1}^{\mathrm{n}-n_{\mathcal{O}}} \mathrm{g}\left(\widetilde{\mathrm{r}}_{j}\right)\right) \\
& +C\left(\mathrm{n}-n_{\mathcal{O}}\right) .
\end{aligned}
$$

To estimate $\mathrm{F}\left(Y_{\mathrm{n}}, \mu, \Omega\right)$ we use Lemma 3.4, the definition of F and (B.3), which tells us that to go from $\widetilde{\mathrm{r}}$ (with possibly intersecting balls) to $\overline{\mathrm{r}}$, we just need to add the "new interactions" $\sum_{(i, j) \in J} \mathrm{~g}\left(x_{i}-z_{j}\right)$. This yields

$$
\begin{aligned}
\mathrm{F} & \left(Y_{\mathrm{n}}, \Omega\right) \\
& \frac{1}{2 \mathrm{c}_{\mathrm{d}}} \int_{\mathcal{O}}\left|\nabla u_{\widetilde{\mathrm{r}}}\right|^{2}-\frac{1}{2} \sum_{i=1}^{\mathrm{n}} \mathrm{~g}\left(\widehat{\mathrm{r}}_{i}\right)-\sum_{i=1}^{\mathrm{n}} \int_{\Omega} \mathrm{f}_{\widehat{r}_{i}}\left(y-y_{i}\right) d \mu(y)+C \sum_{(i, j) \in J} \mathrm{~g}\left(x_{i}-z_{j}\right) \\
& +\sum_{j=1}^{\mathrm{n}-n_{\mathcal{O}}} \mathrm{h}\left(z_{j}\right)+C \ell M+C\left(\mathrm{~F}\left(Z_{\mathrm{n}-n_{\mathcal{O}}}, \widetilde{\mu}, \mathcal{N}\right)-\sum_{j=1}^{\mathrm{n}-n_{\mathcal{O}}} \mathrm{h}\left(z_{j}\right)\right)+C \sum_{j=1}^{\mathrm{n}-n_{\mathcal{O}}} \mathrm{g}\left(\widehat{\mathrm{r}}_{j}\right)+C\left(\mathrm{n}-n_{\mathcal{O}}\right)
\end{aligned}
$$

Since on the other hand

$$
\mathrm{H}_{U}\left(X_{n}, \Omega\right)=\frac{1}{2 \mathrm{c}_{\mathrm{d}}}\left(\int_{\Omega}\left|\nabla u_{\breve{\mathrm{r}}}\right|^{2}-\mathrm{c}_{\mathrm{d}} \sum_{i=1}^{n} \mathrm{~g}\left(\widetilde{\mathrm{r}}_{i}\right)\right)-\sum_{i=1}^{n} \int_{\Omega} \mathrm{f}_{\widetilde{r}_{i}}\left(x-x_{i}\right) d \mu(x)
$$

it follows that

$$
\begin{aligned}
& \mathrm{F}\left(Y_{\mathrm{n}}, \mu, \Omega\right)-\mathrm{H}_{U}\left(X_{n}, \Omega\right) \\
& \leq-\frac{1}{2 \mathrm{c}_{\mathrm{d}}} \int_{\Omega \backslash \mathcal{O}}\left|\nabla u_{\widetilde{r}}\right|^{2}+\frac{1}{2} \sum_{\left\{i \in\{1, \ldots, n\}: x_{i} \notin \mathcal{O}\right\}} \mathrm{g}\left(\widetilde{\mathrm{r}}_{i}\right)+C \sum_{j=1}^{\mathrm{n}-n_{\mathcal{O}}} \mathrm{g}\left(\widehat{\mathrm{r}}_{j}\right)+C \ell M \\
& \quad+C \mathrm{~F}\left(Z_{\mathrm{n}-n_{\mathcal{O}}}, \widetilde{\mu}, \mathcal{N}\right)+C \sum_{(i, j) \in J} \mathrm{~g}\left(x_{i}-z_{j}\right)+C\left(n-n_{\mathcal{O}}\right)+C\left(\mathrm{n}-n_{\mathcal{O}}\right)
\end{aligned}
$$

On the other hand, since $\mathcal{O}$ contains $Q_{T-4} \cap \Omega$, we have

$$
\begin{aligned}
& \frac{1}{2 \mathrm{c}_{\mathrm{d}}}\left(\mathrm{c}_{\mathrm{d}} \sum_{\left\{i \in\{1, \ldots, n\}: x_{i} \notin \mathcal{O}\right\}} \mathrm{g}\left(\widetilde{\mathrm{r}}_{i}\right)-\int_{\Omega \backslash \mathcal{O}}\left|\nabla u_{\breve{\mathrm{r}}}\right|^{2}\right) \\
& \quad \leq \frac{1}{2 \mathrm{c}_{\mathrm{d}}} \int_{\left(Q_{T+4} \backslash Q_{T-4}\right) \cap U}\left|\nabla u_{\widetilde{\mathrm{r}}}\right|^{2}+\frac{1}{2 \mathrm{c}_{\mathrm{d}}}\left(\mathrm{c}_{\mathrm{d}} \sum_{\left\{i \in\{1, \ldots, n\}: x_{i} \notin \mathcal{O}\right\}} \mathrm{g}\left(\widetilde{\mathrm{r}}_{i}\right)-\int_{\Omega \backslash Q_{T-4}}\left|\nabla u_{\widetilde{\mathrm{r}}}\right|^{2}\right) \\
& \quad \leq \frac{M}{2 \mathrm{c}_{\mathrm{d}}}+C\left(n-n_{\mathcal{O}}\right),
\end{aligned}
$$

where we bounded the second term in the right-hand side by using Lemma B. 1 to change $\widetilde{\mathrm{r}}$ into $\frac{1}{4}$ and then bounded $\sum \mathrm{g}\left(\frac{1}{4}\right)$ for $x_{i} \notin \mathcal{O}$ by the number of points not in $\mathcal{O}$. We may also write using (B.7) and using that $\widehat{\mathrm{r}}=\widetilde{\widetilde{\mathrm{r}}}$ in this case,

$$
\sum_{j=1}^{\mathrm{n}-n_{\mathcal{O}}} \mathrm{g}\left(\widehat{r}_{j}\right) \leq C\left(\mathrm{~F}\left(Z_{\mathrm{n}-n_{\mathcal{O}}}, \widetilde{\mu}, \mathcal{N}\right)+\left(\mathrm{n}-n_{\mathcal{O}}\right)\right) .
$$

Inserting (C.23) and (C.24) into (C.22) and using (C.4), we find

$$
\begin{aligned}
\mathrm{F}\left(Y_{\mathrm{n}}, \mu, \Omega\right) & -\mathrm{H}_{U}\left(X_{n}, \Omega\right) \\
& \leq C \ell \frac{S\left(X_{n}\right)}{\widetilde{\ell}}+C \mathrm{~F}\left(Z_{\mathrm{n}-n_{\mathcal{O}}}, \widetilde{\mu}, \mathcal{N}\right)+C \sum_{(i, j) \in J} \mathrm{~g}\left(x_{i}-z_{j}\right)+C\left(|n-\mathrm{n}|+\left|\mathrm{n}-n_{\mathcal{O}}\right|\right)
\end{aligned} .
$$

Using (4.5) and $\mu(\mathcal{N}) \leq C \widetilde{\ell} R^{\mathrm{d}-1}$ allows to bound the last term on the right side, and then we get (4.7).

## References

- [AJ] A. Alastuey, B. Jancovici, On the classical two-dimensional one-component Coulomb plasma. J. Physique 42 (1981), no. 1, 1-12.

- [ACO] G. Alberti, R. Choksi, F. Otto, Uniform Energy Distribution for an Isoperimetric Problem With Longrange Interactions. J. Amer. Math. Soc. 22, no 2 (2009), 569-605.

- [AHM] Y. Ameur, H. Hedenmalm, N. Makarov, Fluctuations of eigenvalues of random normal matrices, Duke Math. J. 159 (2011), no. 1, 31-81.

- [AOC] Y. Ameur, J. Ortega-Cerdà, Beurling-Landau densities of weighted Fekete sets and correlation kernel estimates, J. Funct. Anal. 263 (2012), no. 7, 1825-1861.

- [ASm] S. Armstrong, C. Smart, Quantitative stochastic homogenization of convex integral functionals. Ann. Sci. Ec. Norm. Supér., 48 (2016) 423-481.

- [AKM1] S. Armstrong, T. Kuusi, J.-C. Mourrat, Mesoscopic higher regularity and subadditivity in elliptic homogenization, Comm. Math. Phys. 347 (2016), 315-361.

- [AKM2] S. Armstrong, T. Kuusi, J.-C. Mourrat, Stochastic homogenization and large scale regularity. Grundlehren der Mathematischen Wissenschaften, Springer-Nature, 2019.

- [ASe] S. Armstrong, S. Serfaty, Thermal approximation of the equilibrium measure and obstacle problem, arXiv:1912.13018.

- [BBNY1] R. Bauerschmidt, P. Bourgade, M. Nikula, H. T. Yau, Local density for two-dimensional onecomponent plasma, Comm. Math. Phys. 356 (2017), no. 1, 189-230.

- [BBNY2] R. Bauerschmidt, P. Bourgade, M. Nikula, H. T. Yau, The two-dimensional Coulomb plasma: quasifree approximation and central limit theorem, Adv. Theor. Math. Phys. 23 (2019), no.4, 841-1002.

- [BLS] F. Bekerman, T. Leblé, S. Serfaty, CLT for Fluctuations of $\beta$-ensembles with general potential, Elec. J. Proba 23 (2018), paper no. 115, 31 pp.

- [BL] F. Bekerman, A. Lodhia, Mesoscopic central limit theorem for general $\beta$-ensembles, Ann. Inst. Henri Poincaré, Probabilités et Statistiques 54, No 4 (2018), 1917-1938.

\[BodG\] T. Bodineau, A. Guionnet, About the stationary states of vortex systems, Ann. Inst. H. Poinc. Probab. Statist. 35 (1999), no. 2, 205-237. \[BEY1\] P. Bourgade, L. Erdös, H.-T. Yau, Universality of general $\beta$-ensembles, Duke Math. J. 163 (2014), no. 6, 1127-1190. \[BEY2\] P. Bourgade, L. Erdös, H. T. Yau, Bulk Universality of General $\beta$-ensembles with non-convex potential. J. Math. Phys. 53, No. 9, (2012), 095221. \[BorG1\] G. Borot, A. Guionnet, Asymptotic expansion of $\beta$ matrix models in the one-cut regime, Comm. Math. Phys. 317 (2013), 447-483. \[BorG2\] G. Borot, A. Guionnet, Asymptotic expansion of beta matrix models in the multi-cut regime, arXiv:1303.1045. \[CLMP\] E. Caglioti, P. L. Lions, C. Marchioro, M. Pulvirenti, A Special Class of Stationary Flows for Two-Dimensional Euler Equations: A Statistical Mechanics Description. Comm. Math. Phys. 143, 501-525 (1992). \[CDR\] A. Campa, T. Dauxois, S. Ruffo, Statistical mechanics and dynamics of solvable models with long-range interactions, Physics Reports 480 (2009), 57-159. \[CFRW\] T. Can, P. J. Forrester, G. Téllez, P. Wiegmann, Exact and Asymptotic Features of the Edge Density Profile for the One Component Plasma in Two Dimensions, J. Stat. Phys. (2015) 158:1147-1180. \[CHM\] D. Chafai, A. Hardy, M. Maida, Concentration for Coulomb gases and Coulomb transport inequalities, J. Funct. Anal. 275 (2018) 1447-1483. \[Ch\] S. Chatterjee, Rigidity of the 3D Hierarchical Coulomb Gas, to appear in Prob. Theor. Rel. Fields. \[Dy\] F. Dyson, Statistical theory of the energy levels of a complex system. Part I, J. Math. Phys. 3, 140-156 (1962); Part II, ibid. 157-185; Part III, ibid. 166-175 \[EHL\] M. Erbar, M. Huesmann, T. Leblé. The one-dimensional log-gas free energy has a unique minimiser, to appear in Comm. Pure Appl. Math. \[Fo\] P. J. Forrester, Log-gases and random matrices. London Mathematical Society Monographs Series, 34. Princeton University Press, 2010. \[FV\] S. Friedli, Y. Velenik, Statistical Mechanics of Lattice Systems: a Concrete Mathematical Introduction, Cambridge University Press , 2017. \[Fr\] O. Frostman, Potentiel d’équilibre et capacité des ensembles avec quelques applications à la théorie des fonctions. Meddelanden Mat. Sem. Univ. Lund 3, 115 s (1935). \[GS\] S. Ganguly, S. Sarkar, Ground states and hyperuniformity of hierarchical Coulomb gas in all dimensions, to appear in Prob. Theor. Rel. Fields. \[GaZ1\] D. Garcia-Zelada, Concentration for Coulomb gases on compact manifolds. Elec. Comm. Prob. 24 (2019), paper no. 12. \[GaZ2\] D. Garcia-Zelada, A large deviation principle for empirical measures on Polish spaces: Application to singular Gibbs measures on manifolds, arXiv:1703.02680, to appear in Ann. Inst. Henri Poincaré. \[GeZ\] H. O. Georgii, H. Zessin, Large deviations and the maximum entropy principle for marked point random fields, Probab. Theory Related Fields, 96, No 2 (1993), 177-204. \[Gin\] J. Ginibre, Statistical ensembles of complex, quaternion, and real matrices. J. Math. Phys. 6 (1965), 440-449. \[Gir\] S. Girvin, Introduction to the fractional quantum Hall effect, Séminaire Poincaré 2, 54-74 (2004). \[GLM1\] C. Gruber, C. Lugrin, P. Martin, Equilibrium properties of classical systems with long-range forces. BBGKY equation, neutrality, screening, and sum rules, J. Stat. Phys. 22, No 2, (1980), 193-236. \[GLM2\] C. Gruber, C. Lugrin, P. Martin, Equilibrium equations for classical systems with long range forces and application to the one dimensional Coulomb gas, Helvetica Phys. Acta 51 (1978). \[GSC\] P. Gyrya, L. Saloff-Coste. Neumann and Dirichlet heat kernels in inner uniform domains. Astérisque 336, Société Mathématique de France, 2011. \[Ja\] B. Jancovici, Classical Coulomb systems: screening and correlations revisited. J. Statist. Phys. 80 (1995), no. 1-2, 445-459. \[JLM\] B. Jancovici, J. Lebowitz, G. Manificat, Large charge fluctuations in classical Coulomb systems. J. Statist. Phys. 72 (1993), no. 3-4, 773-7. \[Jo\] K. Johansson, On fluctuations of eigenvalues of random Hermitian matrices, Duke Math. J. 91 (1998), no. 1, 151-204. \[Ki\] M. K. Kiessling, Statistical mechanics of classical particles with logarithmic interactions. Comm. Pure Appl. Math. 46 (1993), no. 1, 27-56. \[KS\] M. K. Kiessling, H. Spohn, A note on the eigenvalue density of random matrices. Comm. Math. Phys. 199 (1999), no. 3, 683-695. \[LLW\] G. Lambert, M. Ledoux, C. Webb, Quantitative normal approximation of linear statistics of $\beta$ -ensembles, Annals Proba. 47 (2019), no. 5, 2619-2685. \[La\] R. B. Laughlin, Elementary theory : the incompressible quantum fluid, in The quantum Hall effect, Prange, R. E. and Girvin, S.M. (Eds.), Springer, 1987. \[Le1\] T. Leblé, Logarithmic, Coulomb and Riesz energy of point processes, J. Stat. Phys, 162 (4), (2016) 887-923. \[Le2\] T. Leblé, Local microscopic behavior for 2D Coulomb gases, Probab. Theory Relat. Fields 169, No, 3-4, (2017), 931-976. \[LS1\] T. Leblé, S. Serfaty, Large Deviation Principle for Empirical Fields of Log and Riesz gases, Inventiones Math. 210, No. 3, 645-757. \[LS2\] T. Leblé, S. Serfaty, Fluctuations of Two-Dimensional Coulomb Gases, GAFA 28 (2018), no. 2, 443-508. \[LSZ\] T. Leblé, S. Serfaty, O. Zeitouni, Large deviations for the two-dimensional two-component plasma. Comm. Math. Phys. 350 (2017), no. 1, 301-360. \[LewLi\] M. Lewin, E. H. Lieb, Improved Lieb-Oxford exchange-correlation inequality with gradient correction, Phys. Rev. A, 91 (2015), p. 022507. \[LLS\] M. Lewin, E. H. Lieb, R. Seiringer, A floating Wigner crystal with no boundary charge fluctuations, Phys. Rev. B 100 (2019), 035127. \[LiLe\] E. H. Lieb, J. Lebowitz. The constitution of matter: Existence of thermodynamics for systems composed of electrons and nuclei. Advances in Math. 9 (1972), 316-398. \[LN\] E. H. Lieb, H. Narnhofer, The thermodynamic limit for jellium. J. Statist. Phys. 12 (1975), 291-310. \[Ma\] P. Martin, Sum rules in charged fluids, Rev. Mod. Phys. 60 (1988), 1075. \[Me\] M. L. Mehta, Random matrices. Third edition. Elsevier/Academic Press, 2004. \[MS\] J. Messer, H. Spohn, Statistical mechanics of the isothermal Lane-Emden equation, J. Stat. Phys. 29 (1982), no. 3, 561-578. \[PRN\] M. Petrache, S. Rota Nodari, Equidistribution of jellium energy for Coulomb and Riesz Interactions, Constr. Approx. 47, (2018), 163-210. \[PS\] M. Petrache, S. Serfaty, Next Order Asymptotics and Renormalized Energy for Riesz Interactions, J. Inst. Math. Jussieu 16 (2017) No. 3, 501-569. \[RV\] B. Rider, B. Virág, The noise in the circular law and the Gaussian free field, Int. Math. Res. Not. 2, (2007). \[RNS\] S. Rota Nodari, S. Serfaty, Renormalized energy equidistribution and local charge balance in 2D Coulomb systems, Inter. Math. Res. Not. 11 (2015), 3035-3093. \[RS\] N. Rougerie, S. Serfaty, Higher Dimensional Coulomb Gases and Renormalized Energy Functionals, Comm. Pure Appl. Math 69 (2016), 519-605. \[RSY\] N. Rougerie, S. Serfaty, J. Yngvason, Quantum Hall phases and plasma analogy in rotating trapped Bose gases, J. Stat. Phys. 154 (2014), no. 1-2, 2-50. \[ST\] E. Saff, V. Totik, Logarithmic potentials with external fields, Springer-Verlag, 1997. \[SS1\] E. Sandier, S. Serfaty, From the Ginzburg-Landau model to vortex lattice problems, Comm. Math. Phys. 313 (2012), 635-743. \[SS2\] E. Sandier, S. Serfaty, 2D Coulomb Gases and the Renormalized Energy, Annals of Proba, 43, no 4, (2015), 2026-2083. \[SS3\] E. Sandier, S. Serfaty, 1D Log Gases and the Renormalized Energy: Crystallization at Vanishing Temperature, Proba. Theor. Rel. Fields, 162, no 3, (2015), 795-846. \[SM\] R. Sari, D. Merlini, On the $\nu$-dimensional one-component classical plasma: the thermodynamic limit problem revisited. J. Statist. Phys. 14 (1976), no. 2, 91-100. \[Shch\] M. Shcherbina, Fluctuations of linear eigenvalue statistics of $\beta$ matrix models in the multi-cut regime, J. Stat. Phys. 151, (2013), 1004-1034. \[Sha\] S. Shakirov, Exact solution for mean energy of 2d Dyson gas at $\beta=1$, Phys. Lett. A 375, 984-989 (2011). \[Se1\] S. Serfaty, Coulomb gases and Ginzburg-Landau vortices, Zurich Lectures in Advanced Mathematics, 70, Eur. Math. Soc., 2015. \[Se2\] S. Serfaty, Mean Field Limit for Coulomb-Type Flows, to appear in Duke Math. J. \[Se3\] S. Serfaty, Gaussian Fluctuations and Free Energy Expansion for 2D and 3D Coulomb Gases at Any Temperature, arXiv:2003.11704. \[STG\] H. Stormer, D. Tsui, A. Gossard, The fractional quantum Hall effect, Reviews of Modern Physics 71, (1999), S298. \[To\] S. Torquato, Hyperuniformity and its Generalizations, Phys. Rev. E 94 (2016) 022122. (S. Armstrong) Courant Institute of Mathematical Sciences, New York University, 251 Mercer St., New York, NY 10012 Email address: scotta@cims.nyu.edu (S. Serfaty) Courant Institute of Mathematical Sciences, New York University, 251 Mercer St., New York, NY 10012 Email address: serfaty@cims.nyu.edu
