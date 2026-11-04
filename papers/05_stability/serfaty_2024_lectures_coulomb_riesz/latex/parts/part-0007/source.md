Proof. We note that if \(\mathrm{s} \geq \mathrm{d}-1, \nabla \mathrm{~g}\) is not integrable near 0 , so \(\nabla \mathrm{g} * \mu\) should be understood in a distributional sense and \(\mu \nabla(\mathrm{g} * \mu)=\mu \mathrm{g} * \nabla \mu\) as well, assuming that \(\mu\) is regular enough. We may also check that this distributional definition is equivalent to defining \(\nabla h^{\mu}\) in principle value:
\[
\nabla h^{\mu}(x)=P . V . \int_{\mathbb{R}^{d} \backslash\{x\}} \nabla \operatorname{g}(x-y) d \mu(y)
\]
Returning to the definition (4.1.2) and using (6.2.2) and (6.2.5) and the symmetry of the problem, we have
\[
\begin{aligned}
& \partial_{t} \mathrm{~F}_{N}\left(X_{N}^{t}, \mu^{t}\right) \\
&= N^{2} \partial_{t} \iint \frac{1}{2} \mathrm{~g}(x-y) d \mu^{t}(x) d \mu^{t}(y)+\partial_{t} \sum_{i \neq j} \frac{1}{2} \mathrm{~g}\left(x_{i}^{t}-x_{j}^{t}\right)-N \partial_{t} \sum_{i=1}^{N} \int_{\mathbb{R}^{\mathrm{d}}} \mathrm{~g}\left(x_{i}^{t}-y\right) d \mu^{t}(y) \\
&=-N^{2} \int_{\mathbb{R}^{\mathrm{d}}} \nabla h^{\mu^{t}} \cdot \mathbb{M} \nabla h^{\mu^{t}}(x) d \mu^{t}(x)-\frac{1}{N} \sum_{i=1}^{N}\left\langle\sum_{j \neq i} \nabla \mathrm{~g}\left(x_{i}^{t}-x_{j}^{t}\right), \mathbb{M} \sum_{k \neq i} \nabla \mathrm{~g}\left(x_{i}^{t}-x_{k}^{t}\right)\right\rangle \\
&+\sum_{j \neq i} \nabla h^{\mu^{t}}\left(x_{i}^{t}\right) \cdot \mathbb{M} \nabla \mathrm{g}\left(x_{i}^{t}-x_{j}^{t}\right)+N \sum_{i=1}^{N} P . V \int_{\mathbb{R}^{\mathrm{d}} \backslash\left\{x_{i}^{t}\right\}} \mathbb{M} \nabla h^{\mu^{t}}(x) \cdot \nabla \mathrm{g}\left(x-x_{i}^{t}\right) d \mu^{t}(x) .
\end{aligned}
\]
We then rewrite this as
\[
\begin{aligned}
\partial_{t} \mathrm{~F}_{N}\left(X_{N}^{t}, \mu^{t}\right)= & -N^{2} \int_{\mathbb{R}^{\mathrm{d}}} \nabla h^{\mu^{t}} \cdot \mathbb{M} \nabla h^{\mu^{t}}(x) d \mu^{t}(x)-\frac{1}{N} \sum_{i=1}^{N} \sum_{j \neq i} \nabla \mathrm{~g}\left(x_{i}^{t}-x_{j}^{t}\right) \cdot \mathbb{M} \sum_{k \neq i} \nabla \mathrm{~g}\left(x_{i}^{t}-x_{k}^{t}\right) \\
& +N^{2} \int_{\mathbb{R}^{\mathrm{d}}} \nabla h^{\mu^{t}}(x) \cdot \int_{\mathbb{R}^{\mathrm{d}} \backslash\{x\}} \mathbb{M} \nabla \mathrm{g}(x-y) d \mu_{N}^{t}(y) d \mu_{N}^{t}(x) \\
& +N^{2} \int_{\mathbb{R}^{\mathrm{d}}} P \cdot V \cdot \int_{\mathbb{R}^{\mathrm{d}} \backslash\{y\}} \mathbb{M} \nabla h^{\mu^{t}}(x) \cdot \nabla \mathrm{g}(x-y) d \mu^{t}(x) d \mu_{N}^{t}(y) .
\end{aligned}
\]

We recognize that the right-hand side can be recombined and symmetrized into
\[
\begin{aligned}
-N^{2} \int_{\mathbb{R}^{\mathrm{d}}} P . V & . \int_{\mathbb{R}^{\mathrm{d}} \backslash\{x\}} \nabla \mathrm{g}(x-y) d\left(\mu_{N}^{t}-\mu^{t}\right)(y) \cdot \mathbb{M} P . V . \int_{\mathbb{R}^{\mathrm{d}} \backslash\{x\}} \nabla \operatorname{g}(x-y) d\left(\mu_{N}^{t}-\mu^{t}\right)(y) d \mu_{N}^{t}(x) \\
- & \frac{N^{2}}{2} \iint_{\triangle^{c}} \mathbb{M}\left(\nabla h^{\mu^{t}}(x)-\nabla h^{\mu^{t}}(y)\right) \cdot \nabla \operatorname{g}(x-y) d\left(\mu_{N}^{t}-\mu^{t}\right)(x) d\left(\mu_{N}^{t}-\mu^{t}\right)(y),
\end{aligned}
\]
and since the first term is nonpositive by property of \(\mathbb{M}\), we obtain the result. \(\square\)
6.2.4. Conclusion. Combining (6.2.12) with the commutator estimate (6.1.4) applied to \(v=\mathbb{M} \nabla h^{\mu^{t}}\), we obtain
\[
\partial_{t} \mathrm{~F}_{N}\left(X_{N}^{t}, \mu^{t}\right) \leq C\left\|\nabla^{\otimes 2} h^{\mu^{t}}\right\|_{L^{\infty}}\left(\mathrm{F}_{N}\left(X_{N}^{t}, \mu^{t}\right)+N \frac{\log \left(N\left\|\mu^{t}\right\|_{L^{\infty}}\right)}{2 \mathrm{~d}} \mathbf{1}_{\mathrm{s}=0}+C\left\|\mu^{t}\right\|_{L^{\infty}}^{\frac{\mathrm{s}}{\mathrm{~d}}} N^{1+\frac{\mathrm{s}}{\mathrm{~d}}}\right)
\]
where \(C\) depends only on s and d.
We may now apply Gronwall's inequality to the quantity
\[
\Xi(t):=\mathrm{F}_{N}\left(X_{N}^{t}, \mu^{t}\right)+\left(\frac{N}{2 \mathrm{~d}} \log N+\frac{N}{2 \mathrm{~d}} \log \sup _{s \in[0, t]}\left\|\mu^{s}\right\|_{L^{\infty}}\right) \mathbf{1}_{\mathrm{s}=0}+C_{0} \sup _{s \in[0, t]}\left\|\mu^{s}\right\|_{L^{\infty}}^{\frac{\mathrm{s}}{\mathrm{~d}}} N^{1+\frac{\mathrm{s}}{\mathrm{~d}}},
\]
where \(C_{0}\) is large enough that this quantity is nonnegative in view of (4.2.15). If that quantity is initially small, it will remain small on any time interval on which \(\mu^{t}\) and \(\nabla h^{\mu^{t}}\) are bounded. More precisely, we may write
\[
\Xi(t) \leq C \exp \left(\int_{0}^{t}\left\|\nabla^{\otimes 2} h^{\mu^{s}}\right\|_{L^{\infty}} d s\right) \Xi(0) .
\]
In view of the assumptions, dividing by \(N^{2}\), using that \(\frac{\mathrm{s}}{\mathrm{d}}<1\), (4.2.15) and Corollary 4.22, we obtain Theorem 6.3.
6.2.5. The case with noise: the modulated free energy method. If we now consider the dissipative or conservative case with noise (6.2.3) or (6.2.4), the modulated energy method, as generalized in [NRS22] to sub-Coulomb interactions, works in the case \(\mathrm{s}<\mathrm{d}-2\), see [RS23a]: instead of considering \(\mathrm{F}_{N}\left(X_{N}^{t}, \mu^{t}\right)\), one simply considers \(\mathbb{E}\left(\mathrm{F}_{N}\left(X_{N}^{t}, \mu^{t}\right)\right)\) and differentiates it in time. One can also bound higher order moments.

However, in the case \(\mathrm{s} \geq \mathrm{d}-2\), this does not work. Bresch-Jabin-Wang introduced instead in [BJW23] the modulated free energy which combines the relative entropy method and the modulated energy method. The point of view is then to consider \(f_{N}^{t}\), the joint law of the solution to the SDE system (6.2.3) at time \(t\). The modulated free energy is then defined as
\[
\mathcal{F}_{N}^{\theta}\left(f_{N}, \mu\right)=\frac{1}{\theta} H_{N}\left(f_{N} \mid \mu^{\otimes N}\right)+\int \mathrm{F}_{N}\left(X_{N}, \mu\right) d f_{N}\left(X_{N}\right)
\]
where the normalized relative entropy \(H_{N}\) is defined by
\[
H_{N}\left(f_{N} \mid \mu^{\otimes N}\right)=N \int_{\left(\mathbb{R}^{\mathrm{d}}\right)^{N}} f_{N} \log \frac{f_{N}}{\mu^{\otimes N}} d X_{N}
\]
Note that in units of \(N^{2}, \mathrm{~F}_{N}\) is "almost positive" by (4.2.11), while the relative entropy is nonnegative, and controls the convergence of the \(k\)-point marginals of \(f_{N}\) to those of \(\varphi_{N}\) in
total variation \((T V)\) distance via the Csiszàr-Kullback-Pinsker inequality
\[
\|\mu-\nu\|_{T V}^{2} \leq 2 \int \mu \log \frac{\mu}{\nu}
\]
combined with the subaddivity of entropy which yields
\[
\int f_{N} \log \frac{f_{N}}{\mu^{\otimes N}} \geq\left\lfloor\frac{N}{k}\right\rfloor \int f_{N, k} \log \frac{f_{N, k}}{\mu^{\otimes k}}
\]
where \(\lfloor\cdot\rfloor\) denotes the integer part, and \(f_{N, k}\) is the \(k\)-point marginal of \(f_{N}\). Thus \(\frac{1}{N^{2}} \mathcal{F}_{N}^{\theta}\) controls both relative entropy and modulated energy and metrizes the convergence of marginals of \(f_{N}\) to \(\mu^{\otimes k}\).

It is very important that (6.2.15) has the structure of a free energy, i.e. an energy plus temperature times entropy. As seen from [BJW23] and reformulated in [RS23b], another way of rewriting (6.2.15) is as a relative entropy with respect to the modulated Gibbs measure
\[
\mathbb{Q}_{N, \beta}(\mu)=\frac{1}{\mathrm{~K}_{N, \beta}(\mu)} \exp \left(-\beta N^{-\frac{\mathrm{s}}{\mathrm{~d}}} \mathrm{~F}_{N}\left(X_{N}, \mu\right)\right) d \mu\left(x_{1}\right) \ldots d \mu\left(x_{N}\right)
\]
with \(\theta=\beta N^{1-\frac{\mathrm{s}}{\mathrm{d}}}\), which is exactly as defined in (5.1.13). With this definition, elementary computations allow to check that
\[
\mathcal{F}_{N}^{\theta}\left(f_{N}, \mu\right)=\frac{1}{\theta}\left(H_{N}\left(f_{N} \mid \mathbb{Q}_{N, \beta}(\mu)\right)-N \log \mathrm{~K}_{N, \beta}(\mu)\right),
\]
while in view of (5.2.47) and (5.2.12), we can bound
\[
\frac{N}{\theta}\left|\log \mathrm{~K}_{N, \beta}(\mu)\right| \leq C N^{1+\frac{\mathrm{s}}{\mathrm{~d}}} \chi\left(\theta N^{\frac{\mathrm{s}}{\mathrm{~d}}-1}\right)+\left(\frac{N}{2 \mathrm{~d}} \log N\right) \mathbf{1}_{\mathrm{s}=0} \ll N^{2},
\]
thus \(\frac{1}{N^{2}} \mathcal{F}_{N}^{\theta}\) is equivalent to the suitably normalized relative entropy with respect to the modulated Gibbs measure, up to a small and constant perturbation. Convergence in modulated free energy will thus yield convergence in relative entropy.

As realized in [BJW23] and rephrased in [RS23b], thanks to its particular free energy structure, when differentiating in time \(\mathcal{F}_{N}^{\theta}\left(f_{N}^{t}, \mu^{t}\right)\) with \(\mu^{t}\) the mean-field limit solving (6.2.6), singular terms coming both from \(\frac{d}{d t}\left(\theta^{-1} H_{N}\right)\) and from \(\frac{d}{d t} \int \mathrm{~F}_{N}\left(X_{N}, \mu\right) d f_{N}\left(X_{N}\right)\) exactly cancel and reveal only a nonpositive term and a commutator type term, as follows:
\[
\begin{aligned}
& \frac{d}{d t} \mathcal{F}_{N}^{\theta}\left(f_{N}^{t}, \mu^{t}\right) \leq-\frac{N}{\theta^{2}} \int_{\left(\mathbb{R}^{\mathrm{d}}\right)^{N}}\left|\nabla \log \frac{f_{N}^{t}}{\mathbb{Q}_{N, \beta}\left(\mu^{t}\right)}\right|^{2} d f_{N}^{t} \\
& \quad-\frac{1}{2} \int_{\left(\mathbb{R}^{\mathrm{d}}\right)^{N}} \int_{\left(\mathbb{R}^{\mathrm{d}}\right)^{2} \backslash \Delta}\left(u^{t}(x)-u^{t}(y)\right) \cdot \nabla \operatorname{g}(x-y) d\left(\sum_{i=1}^{N} \delta_{x_{i}}-N \mu^{t}\right)^{\otimes 2}(x, y) d f_{N}^{t}
\end{aligned}
\]
where \(u^{t}=\frac{1}{\theta} \nabla \log \mu^{t}+\nabla h^{\mu^{t}}\). Discarding the nonpositive term and using just the commutator estimate of Theorem 6.1, together with the fact that \(\int \mathrm{F}_{N} d f_{N} \leq \mathcal{F}_{N}^{\theta}\), this yields
\[
\frac{d}{d t} \mathcal{F}_{N}^{\theta}\left(f_{N}^{t}, \mu^{t}\right) \leq C \mathcal{F}_{N}^{\theta}\left(f_{N}^{t}, \mu^{t}\right)+o\left(N^{2}\right),
\]
hence by Gronwall's lemma and the above remarks, we directly obtain local-in-time mean field convergence (in relative entropy) to the solution of (6.2.6). Using the commutator estimate requires a Lipschitz bound on \(u^{t}\) which is delicate when working in the whole space, due to the necessary decay of \(\mu^{t}\), however a self-similar transformation allows to reduce to a
confined situation and obtain the needed bounds, which then even allows to conclude that global-in-time convergence holds [RS24b].

The negative term in the right-hand side of (6.2.18) is the opposite of the relative Fisher information with respect to the modulated Gibbs measure and, as observed in [RS23b], in case of existence of a uniform-in-time "modulated" Logarithmic Sobolev Inequality for \(\mathbb{Q}_{N, \beta}\left(\mu^{t}\right)\), it may be used to obtain an exponential decay of the modulated free energy, and what has been called generation of chaos (i.e. the probability becomes tensorized in large time, even if it is not initially), a term first coined by J. Lukkarinen. What we mean by uniform-in-time modulated Logarithmic Sobolev Inequality is that there exists a constant \(C_{L S}>0\) such that for all \(N \geq 1\), all \(t \geq 0\) and all \(f \in C^{1}\left(\left(\mathbb{R}^{\mathrm{d}}\right)^{N}\right)\) we have
\[
\int_{\left(\mathbb{R}^{\mathrm{d}}\right)^{N}} f^{2} \log \frac{f^{2}}{\int f^{2} d \mathbb{Q}_{N, \beta}\left(\mu^{t}\right)} d \mathbb{Q}_{N, \beta}\left(\mu^{t}\right) \leq C_{L S} \int_{\left(\mathbb{R}^{\mathrm{d}}\right)^{N}}|\nabla f|^{2} d \mathbb{Q}_{N, \beta}\left(\mu^{t}\right),
\]
which allows to compare the modulated Fisher information with the relative entropy appearing in (6.2.17), hence with \(\mathcal{F}_{N}^{\theta}\left(f_{N}^{t}, \mu^{t}\right)\). Unfortunately, it seems very hard to prove such an inequality, except in the setting of \(\mathrm{d}=1\) with some convexity assumptions (we refer the reader to [RS23b]).

Even discarding the relative Fisher information term in (6.2.18), one may still obtain uniform-in-time convergence, or uniform-in-time propagation of chaos and even generation of chaos, by taking advantage of the decay rate of the vector field \(u^{t}\) in (6.2.18). This is easier to do in the setting of the torus, and exponential decay of \(u^{t}\) was proven, and used to conclude the uniform-in-time convergence in that context in [dCRS23], where the commutator estimate is extended to the setting of the torus.

\section*{Part 3}

\section*{Mesoscopic behavior}

\section*{CHAPTER 7}

\section*{The two energy quantities and the screening procedure}

In previous chapters we have reduced the study of the energy \(\mathcal{H}_{N}\) to that of the next order energy \(\mathrm{F}_{N}\), and then given an electric formulation for \(\mathrm{F}_{N}\) which replaces pair interactions by an energy which is local in space in terms of the electric field \(\nabla h_{N}\). The question we now turn to is to show that this energy (and similarly the free energy) is almost additive in space so that disjoint regions of space can be considered independently. We can explain the idea of how to do so by using two energy quantities (in the spirit of Dirichlet-Neumann bracketing or the work of Armstrong-Smart for homogenization [AS16]), one subadditive and one superadditive, which converge to each other on large scales. This allows to quantify the defect of addivity of the energy or free energy over cubes. To quantify this we will need to control the difference between these two energy quantities, which differ only by the boundary condition which is imposed. This is where we use a screening procedure that allows to show that the effect of a specific boundary condition decays rapidly enough away from the boundary to be negligible.

In this whole Part III, we restrict to the Coulomb case \(\mathrm{s}=\mathrm{d}-2\) and work in blown-up scale, see Section 5.2.2 for definitions. The adaptation of Part III to the other Riesz cases (1.1.2) can be found in [Pei24a] for the one-dimensional logarithmic case, and in [PS] for the general case. The material in this chapter and the next originates in [AS21] but with new simplifications.

\subsection*{7.1. Dirichlet and Neumann problems}

Let us now introduce the two local sub and super additive energy approximations, from [AS21]. Let us consider \(U\) a subset of \(\mathbb{R}^{\mathrm{d}}\) with piecewise \(C^{1}\) boundary. Most often, \(U\) will be \(\mathbb{R}^{\mathrm{d}}\), a hyperrectangle or the complement of a hyperrectangle. Although \(N\) originally denoted the number of points in \(\mathbb{R}^{\mathrm{d}}\) and defined the blown-up scale at which we are working, we will also use the notation \(N\) to denote the total number of points a system has in a generic set \(U\) which may not be the whole space.
7.1.1. Informal description. Given a nonnegative, bounded and integrable density \(\mu\) over \(U\), the first energy quantity is obtained by solving for
\[
\begin{cases}-\Delta u=\mathrm{c}_{\mathrm{d}}\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mu\right) & \text { in } U \\ \frac{\partial u}{\partial \nu}=0 & \text { on } \partial U \\ \nabla u \rightarrow 0 & \text { at } \infty .\end{cases}
\]
Note that this equation is solvable (and the solution is unique up to addition of a constant) if and only if \(\mu(U)=N\), which means if and only if the system in \(U\) is neutral. If \(U\) is bounded, there is not condition "at \(\infty\) ". If \(U\) is unbounded, we can find a solution by considering first \(\mathrm{g} *\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mu \mathbf{1}_{U}\right)\) over \(\mathbb{R}^{\mathrm{d}}\), and then subtracting off a harmonic function \(w\) with prescribed

Neumann boundary condition on \(\partial U\) and such that \(\nabla w \rightarrow 0\) at \(\infty\). We will also later call screened system such a system with equation (7.1.1) solved.

Neglecting the issue of renormalization, the first energy quantity is defined informally as
\[
\mathrm{F}\left(X_{N}, \mu, U\right)=\frac{1}{2 \mathrm{c}_{\mathrm{d}}} \int_{U}|\nabla u|^{2} .
\]
Unless ambiguous, we omit the dependence in \(\mu\) in the notation and simply write \(\mathrm{F}\left(X_{N}, U\right)\) instead of \(\mathrm{F}\left(X_{N}, \mu, U\right)\). We note that \(\mathrm{F}\left(\cdot, \mathbb{R}^{d}\right)\) coincides with F defined in (5.2.9).

The second quantity is obtained by minimizing the energy with respect to all possible functions \(u\) compatible with the points in the sense of satisfying \(-\Delta u=\mathrm{c}_{\mathrm{d}}\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mu\right)\), it naturally leads to a superadditive energy and to solving a Dirichlet problem:
\[
\begin{cases}-\Delta v=\mathrm{c}_{\mathrm{d}}\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mu\right) & \text { in } U \\ v=0 & \text { on } \partial U \text { and at } \infty .\end{cases}
\]
Neglecting again the issue of renormalization, the second energy quantity G is defined informally as
\[
\mathrm{G}\left(X_{N}, \mu, U\right)=\frac{1}{2 \mathrm{c}_{\mathrm{d}}} \int_{U}|\nabla v|^{2} .
\]
Again, we will often simply write \(\mathrm{G}\left(X_{N}, U\right)\).
One may check that for any given distribution \(f\), the solution of the variational problem
\[
\min \left\{\frac{1}{2 \mathrm{c}_{\mathrm{d}}} \int_{U}|\nabla w|^{2}, \quad-\Delta w=f \text { in } U\right\}
\]
is achieved by the solution of
\[
\begin{cases}-\Delta v=f & \text { in } U \\ v=0 & \text { on } \partial U \text { and at } \infty .\end{cases}
\]
Indeed, it suffices to consider competitors of the form \(w+t h\) with \(h\) harmonic, solving \(\partial h / \partial \nu=\) \(g\) on \(\partial U\) for any given \(g\) of integral 0 on \(\partial U\). Writing that \(\int_{U}|\nabla(w+t h)|^{2} \geq \int_{U}|\nabla w|^{2}\), integrating by parts and letting \(t \rightarrow 0\), we find that \(\int_{\partial U} w g=0\), and this being true for any \(g\) of integral \(0, w\) must be constant on \(\partial U\). Since the problem is unchanged by addition of a constant, we may assume that \(w=v\), thus \(v\) minimizes the energy among all solutions of \(-\Delta v=f\).

Applying this to \(f=\mathrm{c}_{\mathrm{d}}\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mu\right)\), we immediately deduce that for any \(X_{N}\) such that F is defined, we have
\[
\mathrm{F}\left(X_{N}, \mu, U\right) \geq \mathrm{G}\left(X_{N}, \mu, U\right) .
\]

We will now see that F is good for pasting while G is good for restricting, leading to the property that F is subadditive and G superadditive.

The property is easy for G. Assume \(U\) is the union of two sets \(U_{1}, U_{2}\) with disjoint interiors and piecewise \(C^{1}\) boundaries. If \(X_{N}\) is a configuration in \(U_{1}, v_{1}\) the corresponding solution of (7.1.2) and \(Y_{N^{\prime}}\) a configuration in \(U_{2}, v_{2}\) the corresponding solution of (7.1.2), and \(v\) the
solution of (7.1.2) in \(U\) for the configuration \(X_{N} \cup Y_{N^{\prime}}\), then
\[
\begin{aligned}
\mathrm{G}\left(X_{N} \cup Y_{N^{\prime}}, U\right) & =\frac{1}{2 \mathrm{c}_{\mathrm{d}}} \int_{U}|\nabla v|^{2}=\frac{1}{2 \mathrm{c}_{\mathrm{d}}} \int_{U_{1}}|\nabla v|^{2}+\frac{1}{2 \mathrm{c}_{\mathrm{d}}} \int_{U_{2}}|\nabla v|^{2} \\
& \geq \frac{1}{2 \mathrm{c}_{\mathrm{d}}} \int_{U_{1}}\left|\nabla v_{1}\right|^{2}+\frac{1}{2 \mathrm{c}_{\mathrm{d}}} \int_{U_{2}}\left|\nabla v_{2}\right|^{2}=\mathrm{G}\left(X_{N}, U_{1}\right)+\mathrm{G}\left(Y_{N^{\prime}}, U_{2}\right),
\end{aligned}
\]
where the inequality follows from the minimality property of \(v_{1}\), resp. \(v_{2}\), seen above. So G is superadditive as claimed.

It is convenient to also work with "electric fields" \(E\) which are gradients of electric potentials and thus satisfy relations of the form
\[
-\operatorname{div} E=\mathrm{c}_{\mathrm{d}}\left(\sum_{i=1}^{n} \delta_{x_{i}}-\mu\right) .
\]
Any vector field, not necessarily a gradient, which satisfies such a relation, will be said to be compatible with \(\left(X_{N}, \mu\right)\).

The subadditivity of F relies on the following lemma which exploits that the Neumann electric field (that is, the electric field with zero normal component) is the \(L^{2}\) projection of any compatible electric field onto gradients.

Lemma 7.1 (Projection lemma). Assume that \(U\) is a bounded open of \(\mathbb{R}^{\mathrm{d}}\) with piecewise \(C^{1}\) boundary. Assume \(E\) is a vector-field and \(u\) a function satisfying
\[
\begin{cases}\operatorname{div} E=\Delta u & \text { in } U \\ (E-\nabla u) \cdot \nu=0 & \text { on } \partial U .\end{cases}
\]
Then
\[
\int_{U}|\nabla u|^{2} \leq \int_{U}|E|^{2} .
\]

Proof. It suffices to write
\[
\begin{aligned}
\int_{U}|E|^{2}=\int_{U}|\nabla u+E-\nabla u|^{2}=\int_{U}|\nabla u|^{2} & +|E-\nabla u|^{2}+2 \nabla u \cdot(E-\nabla u) \\
& \geq \int_{U}|\nabla u|^{2}-2 \int_{U} u \operatorname{div}(E-\nabla u)=\int_{U}|\nabla u|^{2}
\end{aligned}
\]
where we used (7.1.8) and Green's formula. \(\square\)

This way, the energy \(\mathrm{F}\left(X_{N}, U\right)\) can be estimated from above by that of any vector field with same divergence, i.e. after relaxing the condition of being a gradient, an idea already used in [ACO09] and [SS12].

Let us now see how the projection lemma implies subadditivity. Assume \(U\) is the union of two sets \(U_{1}, U_{2}\) with disjoint interiors and piecewise \(C^{1}\) boundaries. If \(X_{N}\) is a configuration in \(U_{1}\) and \(Y_{N^{\prime}}\) a configuration in \(U_{2}\) with \(\mu\left(U_{1}\right)=N, \mu\left(U_{2}\right)=N^{\prime}\), then
\[
\mathrm{F}\left(X_{N} \cup Y_{N^{\prime}}, U\right) \leq \mathrm{F}\left(X_{N}, U_{1}\right)+\mathrm{F}\left(Y_{N^{\prime}}, U_{2}\right) .
\]
Indeed, let \(u_{1}\) and \(u_{2}\) be the solutions to the Neumann problems and set \(E_{1}=\nabla u_{1}, E_{2}=\nabla u_{2}\). We have
\[
-\operatorname{div} E_{1}=\mathrm{c}_{\mathrm{d}}\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mu\right) \text { in } U_{1} \quad-\operatorname{div} E_{2}=\mathrm{c}_{\mathrm{d}}\left(\sum_{i=1}^{N^{\prime}} \delta_{y_{i}}-\mu\right) \text { in } U_{2} .
\]

We may now define \(E=E_{1} \mathbf{1}_{U_{1}}+E_{2} \mathbf{1}_{U_{2}}\) and note that it satisfies
\[
\begin{cases}-\operatorname{div} E=\mathrm{c}_{\mathrm{d}}\left(\sum_{p \in X_{N} \cup Y_{N^{\prime}}} \delta_{p}-\mu\right) & \text { in } U \\ E \cdot n=0 & \text { on } \partial U .\end{cases}
\]
Indeed, no divergence is created across \(\partial U_{1} \cap \partial U_{2}\) thanks to the vanishing normal components on both sides. Thus, \(E\) is compatible with \(\left(X_{N} \cup Y_{N^{\prime}}, \mu\right)\). It then follows from Lemma 7.1 that
\[
\mathrm{F}\left(X_{N} \cup Y_{N^{\prime}}, U\right) \leq \frac{1}{2 \mathrm{c}_{\mathrm{d}}} \int_{U}|E|^{2}=\frac{1}{2 \mathrm{c}_{\mathrm{d}}} \int_{U_{1}}\left|\nabla u_{1}\right|^{2}+\frac{1}{2 \mathrm{c}_{\mathrm{d}}} \int_{U_{2}}\left|\nabla u_{2}\right|^{2}=\mathrm{F}\left(X_{N}, U_{1}\right)+\mathrm{F}\left(Y_{N^{\prime}}, U_{2}\right),
\]
hence the claimed subadditivity.
We define corresponding partition functions.
Definition 7.2 (Neumann Gibbs measure and partition function). The Neumann partition function relative to \(U\), is defined if \(\mu(U)=N\) by
\[
\mathrm{K}_{\beta}(\mu, U):=N^{-N} \int_{U^{N}} \exp \left(-\beta \mathrm{F}\left(X_{N}, \mu, U\right)\right) d \mu^{\otimes N}\left(X_{N}\right)
\]
The Neumann Gibbs measure is defined by
\[
d \mathbb{Q}_{\beta}(\mu, U):=\frac{1}{N^{N} \mathrm{~K}_{\beta}(\mu, U)} \exp \left(-\beta \mathrm{F}\left(X_{N}, \mu, U\right)\right) d \mu^{\otimes N}\left(X_{N}\right)
\]

The notation agrees with (5.2.10) and (5.2.11) : when taking \(U=\mathbb{R}^{\mathrm{d}}\) the definitions coincide, adopting the convention \(\mathrm{K}_{\beta}\left(\mu, \mathbb{R}^{\mathrm{d}}\right)=\mathrm{K}_{\beta}(\mu)\) and \(\mathbb{Q}_{\beta}\left(\mu, \mathbb{R}^{\mathrm{d}}\right)=\mathbb{Q}_{\beta}(\mu)\). Again we omit the \(N\) in the notation since it can be recovered from \(\mu(U)\).

We may also consider in the same way the "Dirichlet partition function"
\[
\mathrm{L}_{N, \beta}(\mu, U):=N^{-N} \int_{U^{N}} \exp \left(-\beta \mathrm{G}\left(X_{N}, \mu, U\right)\right) d \mu^{\otimes N}\left(X_{N}\right)
\]

In view of (7.1.5) we have a comparison for the free energies as well: whenever \(\mu(U)=N\), we have
\[
\mathrm{L}_{N, \beta}(\mu, U) \leq \mathrm{K}_{\beta}(\mu, U) .
\]

The subadditivity property has the following counterpart for the partition functions.
Lemma 7.3 ("Superadditivity" of Neumann partition functions). Assume \(U\) is partitioned into \(p\) disjoint sets \(Q_{i}, i \in[1, p]\) which are such that \(\mu\left(Q_{i}\right)=N_{i}\) with \(N_{i}\) integer. We have
\[
\mathrm{K}_{\beta}(\mu, U) \geq \frac{N!N^{-N}}{N_{1}!\ldots N_{p}!N_{1}^{-N_{1}} \ldots N_{p}^{-N_{p}}} \prod_{i=1}^{p} \mathrm{~K}_{\beta}\left(\mu, Q_{i}\right) .
\]

Proof. It suffices to partition the phase space into sets of the form \(\left\{x_{i_{1}}, \ldots, x_{i_{N_{j}}} \in Q_{j}\right\}\) for each \(j=1, \ldots, p\), then to use the subadditivity (7.1.10), or rigorously (7.1.29), noting that the number of ways to distribute \(N\) points in the \(p\) sets with \(N_{i}\) points in each set is \(\frac{N!}{N_{1}!\ldots N_{p}!}\). \(\square\)

When we consider a uniform density \(\mu\), say \(\mu=1\) without loss of generality, then the sub and superadditivity property will imply that
\[
-\frac{\log \mathrm{K}_{\beta}\left(1, \square_{R}\right)}{\beta R^{\mathrm{d}}}
\]
is decreasing in \(R\) while
\[
-\frac{\log \mathrm{L}_{\beta}\left(1, \square_{R}\right)}{\beta R^{\mathrm{d}}}
\]
is increasing in \(R\), when \(\square_{R}\) are cubes of quantized volume. Thus each of them will have a limit, that we denote \(f_{\mathrm{d}}(\beta)\), as it is a function of \(\beta\) and d only. Since on the other hand \(\mathrm{L}_{\beta} \leq\) \(\mathrm{K}_{\beta}\), it means that if we can show that these limits are the same, then \(\frac{\left|\log \mathrm{K}_{\beta}\left(1, \square_{R}\right)-\log \mathrm{L}_{\beta}\left(1, \square_{R}\right)\right|}{\beta R^{\mathrm{d}}}\) will bound from above the distance of each of them to \(f_{\mathrm{d}}(\beta)\) and allow to get a rate of convergence for the two limits. The goal is thus to show that
\[
\frac{\left|\log \mathrm{K}_{\beta}\left(1, \square_{R}\right)-\log \mathrm{L}_{\beta}\left(1, \square_{R}\right)\right|}{\beta R^{\mathrm{d}}} \rightarrow 0 \quad \text { as } R \rightarrow \infty,
\]
with a quantitative rate, which will bound the rate of convergence to the limit \(f_{\mathrm{d}}(\beta)\).
The reason why (7.1.20) is true is that the effect of the boundary condition decays sufficiently fast away from the boundary that it only brings in a surface contribution, which is negligible compared to the volume \(R^{\mathrm{d}}\). In other words, we expect that (7.1.20) happens with rate \(1 / R\) (except that \(\beta\) comes into play when it is small). Moreover, since (7.1.18) and (7.1.19) converge rapidly to the same limit, it means that as \(R\) gets large they become almost constant, in particular it means that the free energies \(\log \mathrm{K}_{\beta}\left(1, \square_{R}\right)\), superadditive, and \(\log \mathrm{L}_{\beta}\left(1, \square_{R}\right)\), subadditive, must both be almost additive. This property of almost additivity of the energy will be crucial.

Proving (7.1.20) requires work, and will rely on the screening procedure: that procedure consists in modifying arbitrary configurations and their potential (say \(v\) ), into neutral configurations with the Neumann problem solved as in (7.1.1), without having added too much energy or entropy. Such modified configurations are called screened configurations. The screening procedure will create energy and volume errors that need to be precisely quantified.
7.1.2. Rigorous definitions. In order to deal with the renormalization properly, we need to introduce a new modified version of the minimal distance (5.2.18) that is relative to the domain \(U\), and that makes the energy subadditive. In this part, we do not keep track of \(\|\mu\|_{L^{\infty}}\) dependence so we replace \(\lambda\) by 1 in (5.2.18) and we let
\[
\hat{\mathrm{r}}_{i}:=\frac{1}{4} \min \left(\min _{x_{j} \in U, j \neq i}\left|x_{i}-x_{j}\right|, \operatorname{dist}\left(x_{i}, \partial U\right), 1\right) .
\]
This shrinks the radius of the balls when they approach \(\partial U\), ensuring that all \(B\left(x_{i}, \hat{\mathrm{r}}_{i}\right)\) remain included in \(U\) if \(x_{i} \in U\).

Definition 7.4 (Neumann electric energy in a domain \(U\) ). If \(\mu(U)=N\), for a configuration \(X_{N}\) of points in \(U\) and \(u\) as in (7.1.1) we define \({ }^{1}\)
\[
\mathrm{F}\left(X_{N}, \mu, U\right):=\frac{1}{2 \mathrm{c}_{\mathrm{d}}}\left(\int_{U}\left|\nabla u_{\hat{\mathrm{r}}}\right|^{2}-\mathrm{c}_{\mathrm{d}} \sum_{i=1}^{N} \mathrm{~g}\left(\hat{\mathrm{r}}_{i}\right)\right)-\sum_{i=1}^{N} \int_{U} \mathrm{f}_{\hat{\mathrm{r}}_{i}}\left(x-x_{i}\right) d \mu(x),
\]
where \(u_{\vec{\eta}}\) is defined as in (4.1.9) and \(\mathrm{f}_{\eta}\) as in (4.1.7).

\footnotetext{
\({ }^{1}\) this definition is simpler than that in [AS21]
}

Analogously to (4.5.2) we define a localized version of this energy in a measurable subset \(\Omega\)
\[
\mathrm{F}^{\Omega}\left(X_{N}, \mu, U\right):=\frac{1}{2 \mathrm{c}_{\mathrm{d}}}\left(\int_{\Omega \cap U}\left|\nabla u_{\hat{\mathrm{r}}}\right|^{2}-\mathrm{c}_{\mathrm{d}} \sum_{i \in I_{\Omega}} \mathrm{g}\left(\hat{\mathrm{r}}_{i}\right)\right)-\sum_{i \in I_{\Omega}} \int_{U} \mathrm{f}_{\hat{\mathrm{r}}_{i}}\left(x-x_{i}\right) d \mu(x)
\]
where we let \(I_{\Omega}=\left\{i, x_{i} \in \Omega\right\}\), and where this time
\[
\hat{\mathrm{r}}_{i}:=\frac{1}{4} \begin{cases}\min \left(\min _{j \neq i}\left|x_{i}-x_{j}\right|, \operatorname{dist}\left(x_{i}, \partial U\right), 1\right) & \text { if } \operatorname{dist}\left(x_{i}, \partial \Omega\right) \geq 2 \\ \min \left(1, \operatorname{dist}\left(x_{i}, \partial U\right)\right) & \text { if } \operatorname{dist}\left(x_{i}, \partial \Omega\right) \leq 1 \\ t \min \left(\min _{j \neq i}\left|x_{i}-x_{j}\right|, \operatorname{dist}\left(x_{i}, \partial U\right), 1\right) & \\ +(1-t) \min \left(\operatorname{dist}\left(x_{i}, \partial U\right), 1\right) & \text { if } \operatorname{dist}\left(x_{i}, \partial \Omega\right)=1+t, t \in[0,1] .\end{cases}
\]

We note that the definition (7.1.24) coincides with (7.1.21) when taking \(\Omega=\mathbb{R}^{d}\). Also, the definition has been made so that the radii are continuous with respect to the location of the points, which will be useful in Chapter 12. Note that the points in \(\Omega^{c}\) influence the value of \(\mathrm{F}^{\Omega}\) via their truncated charge in \(u_{\hat{\mathrm{r}}}\) but have no effect on the value of \(\hat{\mathrm{r}}_{i}\) for \(x_{i} \in \Omega\). This will be important in the definition Definition 7.15 below. Here, the balls are enlarged to their largest possible values for points that approach the boundary of \(\Omega\) (except for the part included in \(\partial U\) ). This way, balls can potentially overlap the boundary of \(\Omega\) and not be disjoint. This is the right choice to have the restriction property analogous to (4.5.3):
\[
\mathrm{F}\left(X_{N}, \mu, U\right) \geq \mathrm{F}^{\Omega}\left(X_{N}, \mu, U\right)+\mathrm{F}^{\Omega^{c}}\left(X_{N}, \mu, U\right),
\]
which we will justify below in Lemma 7.8.
Finally, we will also use another definition, similar to (4.5.1) but in the blown-up scale, which ignores \(\partial U\) (hence the balls may overlap \(\partial U\) ):
\[
\tilde{\mathrm{r}}_{i}:=\frac{1}{4} \begin{cases}\min \left(\min _{j \neq i}\left|x_{i}-x_{j}\right|, 1\right) & \text { if } \operatorname{dist}\left(x_{i}, \partial \Omega\right) \geq 2 \\ 1 & \text { if } \operatorname{dist}\left(x_{i}, \partial \Omega\right) \leq 1 \\ t \min \left(\min _{j \neq i}\left|x_{i}-x_{j}\right|, 1\right)+(1-t) & \text { if } \operatorname{dist}\left(x_{i}, \partial \Omega\right)=1+t, t \in[0,1] .\end{cases}
\]

In the rigorous treatment, it is not useful to define the Dirichlet (or minimal energy) yet, it will need to be defined in conjunction with a screenability property below.
7.1.3. Projection lemma and consequences. A truncated version of an electric field \(E\) can be defined just as for electric potentials : for any \(E\) satisfying a relation of the form (A.0.1), for any \(\vec{\eta}\), we let
\[
E_{\vec{\eta}}=E-\sum_{i=1}^{n} \nabla \mathrm{f}_{\eta_{i}}\left(x-x_{i}\right) .
\]

Next we state a projection lemma with renormalized vector fields. The proof is identical to that of Lemma 7.1.

Lemma 7.5 (Projection lemma). Assume that \(U\) is an open subset of \(\mathbb{R}^{\mathrm{d}}\) with piecewise \(C^{1}\) boundary. Assume \(E\) is a vector-field satisfying a relation of the form
\[
\begin{cases}-\operatorname{div} E=\mathrm{c}_{\mathrm{d}}\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mu\right) & \text { in } U \\ E \cdot \nu=0 & \text { on } \partial U\end{cases}
\]
and \(u\) solves
\[
\begin{cases}-\Delta u=\mathrm{c}_{\mathrm{d}}\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mu\right) & \text { in } U \\ \frac{\partial u}{\partial \nu}=0 & \text { on } \partial U\end{cases}
\]
and
\[
u\left(\frac{\partial u}{\partial \nu}-E \cdot \nu\right) \rightarrow 0 \quad \text { as }|x| \rightarrow \infty, x \in U .
\]
Then
\[
\int_{U}\left|\nabla u_{\hat{\mathbf{r}}}\right|^{2} \leq \int_{U}\left|E_{\hat{\mathbf{r}}}\right|^{2} .
\]

Corollary 7.6 (Subadditivity of F). Assume \(U\) is the union of two sets \(U_{1}, U_{2}\) with disjoint interiors and piecewise \(C^{1}\) boundaries. If \(X_{N}\) is a configuration in \(U_{1}\) and \(Y_{N^{\prime}}\) a configuration in \(U_{2}\) with \(\mu\left(U_{1}\right)=N, \mu\left(U_{2}\right)=N^{\prime}\), then
\[
\mathrm{F}\left(X_{N} \cup Y_{N^{\prime}}, \mu, U\right) \leq \mathrm{F}\left(X_{N}, \mu, U_{1}\right)+\mathrm{F}\left(Y_{N^{\prime}}, \mu, U_{2}\right) .
\]

Proof. For (7.1.29), let \(u\) and \(u^{\prime}\) be the solutions to the Neumann problems (7.1.1) associated with the definition of F in (7.1.22) and set \(E=\nabla u, E^{\prime}=\nabla u^{\prime}\). We have
\[
-\operatorname{div} E=\mathrm{c}_{\mathrm{d}}\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mu\right) \text { in } U_{1} \quad-\operatorname{div} E^{\prime}=\mathrm{c}_{\mathrm{d}}\left(\sum_{i=1}^{N^{\prime}} \delta_{y_{i}}-\mu\right) \text { in } U_{2} .
\]
We may now define \(E^{0}=E \mathbf{1}_{U_{1}}+E^{\prime} \mathbf{1}_{U_{2}}\) and note that it satisfies
\[
\begin{cases}-\operatorname{div} E^{0}=\mathrm{c}_{\mathrm{d}}\left(\sum_{p \in X_{N} \cup Y_{N^{\prime}}} \delta_{p}-\mu\right) & \text { in } U \\ E^{0} \cdot \nu=0 & \text { on } \partial U \\ E^{0} \cdot \nu \rightarrow 0 & \text { as }|x| \rightarrow \infty\end{cases}
\]
Indeed, no divergence is created across \(\partial U_{1} \cap \partial U_{2}\) thanks to the vanishing normal components on both sides. The result then follows from Lemma 7.5, noting that the renormalization does not interfere because the balls \(B\left(x_{i}, \hat{\mathrm{r}}_{i}\right)\) remain included in \(U_{1}\), resp. \(U_{2}\). \(\square\)

This proof tells us that screened configurations or screened electric fields can effectively be pasted together without creating any additional divergence, and their energies can be simply added to produce an upper bound on the true energy. We will use that property repeatedly.

Thanks to the subadditivity of the Neumann energy, letting \(\mathrm{K}_{\beta}(U, \mu)\) and \(\mathbb{Q}_{\beta}(U, \mu)\) be defined via (7.1.13) and (7.1.14), we have that (7.1.17) holds.

The same argument as in Corollary 7.6 allows to obtain the following.
Corollary 7.7 (The Neumann electric energy is larger than the regular one). For any \(\mu, U\) as above, and any configuration \(X_{N}\) in \(U\), extending \(\mu\) by 0 in \(U^{c}\) we have
\[
\mathrm{F}\left(X_{N}, \mu \mathbf{1}_{U}\right)=\mathrm{F}\left(X_{N}, \mu \mathbf{1}_{U}, \mathbb{R}^{\mathrm{d}}\right) \leq \mathrm{F}\left(X_{N}, \mu, U\right),
\]
in particular it follows from (5.2.19) that
\[
\mathrm{F}\left(X_{N}, \mu, U\right) \geq-C N \mathbf{1}_{\mathrm{s} \geq 0},
\]
with \(C\) depending only on d,s and \(\|\mu\|_{L^{\infty}}\).
Proof. Let \(E_{\hat{\mathrm{r}}}\) be as in (7.1.27) where \(E=\nabla u\), with \(u\) solution to (7.1.1) arising in the definition of \(\mathrm{F}\left(X_{N}, \mu, U\right)\). Let us extend \(E\) and \(E_{\hat{\mathrm{r}}}\) by 0 in \(U^{c}\). Since the balls \(B\left(x_{i}, \hat{\mathrm{r}}_{i}\right)\) do not
intersect \(\partial U\) by definition (7.1.24), both \(E\) and \(E_{\widehat{\mathfrak{r}}}\) are normal to \(\partial U\) and thus no divergence is created at the boundary and the extended fields satisfy
\[
-\operatorname{div} E=\mathrm{c}_{\mathrm{d}}\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mu\right) \quad \text { in } \mathbb{R}^{\mathrm{d}}, \quad-\operatorname{div} E_{\hat{\mathrm{r}}}=\mathrm{c}_{\mathrm{d}}\left(\sum_{i=1}^{N} \delta_{x_{i}}^{\left(\hat{\mathrm{r}}_{i}\right)}-\mu\right) \quad \text { in } \mathbb{R}^{\mathrm{d}} .
\]
Letting \(h_{N}\) be the electric potential associated to \(X_{N}\) and \(\mu\) in \(\mathbb{R}^{\mathrm{d}}\), as defined in (5.2.15). We have \(\operatorname{div} E_{\hat{\mathrm{r}}}=\Delta h_{N, \hat{\mathrm{r}}}\), and \(E_{\hat{\mathrm{r}}}\) and \(h_{N, \hat{\mathrm{r}}}\) have the same decay at infinity. Hence, applying the projection lemma, Lemma 7.5, over \(U\) we find that
\[
\int_{\mathbb{R}^{d}}\left|\nabla h_{N, \hat{r}}\right|^{2} \leq \int_{\mathbb{R}^{d}}\left|E_{\hat{\mathfrak{r}}}\right|^{2}=\int_{U}\left|\nabla u_{\hat{\mathfrak{r}}}\right|^{2}
\]
and the claim (7.1.32) follows immediately in view of the definition (7.1.22). \(\square\)
7.1.4. Local energy controls. We will repeatedly need the following lemma which is a variant in this context of Propositions 4.19 and 4.28 and Lemma 4.20.

Lemma 7.8 (Local energy controls). There exist \(C, C_{0}, C_{1}>0\) depending only on d and \(\|\mu\|_{L^{\infty}}\) such that for any configuration \(X_{N}\) in \(U\) and \(u\) corresponding via (7.1.1), and for any \(\Omega \subset U\),
\[
\begin{gathered}
\sum_{i \in I_{\Omega}} \mathrm{g}\left(\tilde{\mathrm{r}}_{i}\right) \leq C_{1} \mathrm{~F}^{\Omega}\left(X_{N}, \mu, U\right)+C \# I_{\Omega}, \\
\int_{\Omega}\left|\nabla u_{\tilde{\mathrm{r}}}\right|^{2} \leq 4 \mathrm{c}_{\mathrm{d}}\left(\mathrm{~F}^{\Omega}\left(X_{N}, \mu, U\right)+C_{0} \# I_{\Omega}\right),
\end{gathered}
\]
with \(C_{1}=2\) in the case \(\mathrm{s}=0, \tilde{\mathrm{r}}\) as in (7.1.26); and, if \(\alpha_{i}=\tilde{\mathrm{r}}_{i}\) for all \(i\) 's such that \(\operatorname{dist}\left(x_{i}, \partial \Omega\right) \leq\) \(\alpha_{i}\), we have
\[
\mathrm{F}_{N}^{\Omega}\left(X_{N}, \mu\right)-\mathcal{F}^{\vec{\alpha}} \geq \frac{1}{2} \sum_{\substack{i, j \in I_{\Omega}, i \neq j \\ \operatorname{dist}\left(x_{i}, \partial \Omega\right) \geq \alpha_{i}}}\left(\mathrm{~g}\left(x_{i}-x_{j}\right)-\mathrm{g}\left(\alpha_{i}\right)\right)_{+},
\]
where
\[
\mathcal{F}^{\vec{\alpha}}=\frac{1}{2 \mathrm{c}_{\mathrm{d}}}\left(\int_{\Omega}\left|\nabla u_{\vec{\alpha}}\right|^{2}-\mathrm{c}_{\mathrm{d}} \sum_{i \in I_{\Omega}} \mathrm{g}\left(\alpha_{i}\right)-2 \mathrm{c}_{\mathrm{d}} \sum_{i \in I_{\Omega}} \int_{\mathbb{R}^{\mathrm{d}}} \mathrm{f}_{\alpha_{i}}\left(x-x_{i}\right) d \mu(x)\right) .
\]

Moreover, we have
\[
\mathrm{F}\left(X_{N}, \mu, U\right) \geq \mathrm{F}^{\Omega}\left(X_{N}, \mu, U\right)+\mathrm{F}^{\Omega^{c}}\left(X_{N}, \mu, U\right) .
\]

Let \(\varphi\) be a Lipschitz function in \(U\) with bounded support. Let \(\Omega\) be an open set containing a 1 -neighborhood of the support of \(\varphi\) in \(U\). For any configuration \(X_{N}\) in \(U\), letting \(u\) be defined as in (7.1.1) (resp. \(v\) as in (7.1.2)), we have
\[
\left|\int_{\mathbb{R}^{\mathrm{d}}} \varphi\left(\sum_{i=1}^{N} \delta_{x_{i}}-d \mu\right)\right| \leq \frac{1}{\mathrm{c}_{\mathrm{d}}}\|\nabla \varphi\|_{L^{2}(\Omega)}\left\|\nabla u_{\tilde{\mathrm{r}}}\right\|_{L^{2}(\Omega \cap U)}+C\|\nabla \varphi\|_{L^{\infty}(\Omega)} \# I_{\Omega},
\]
(and resp. the same with \(v_{\tilde{\mathrm{r}}}\) in place of \(u_{\tilde{\mathrm{r}}}\) if \(\Omega \subset U\) ), where \(C\) depends only on d and \(\tilde{\mathrm{r}}\) is computed with respect to any set containing \(\Omega\).

Proof. The proof is an adaptation of those of Chapter 4, the main idea being to work with the electric field \(\nabla u\) extended by 0 which brings us back to a full space situation.

Step 1: monotonicity. First we claim that Lemma 4.13 can be reproven with no change in terms of electric fields (and at the blown-up scale): let \(E\) be a vector field solving
\[
-\operatorname{div}\left(|y|^{\gamma} E\right)=\mathrm{c}_{\mathrm{d}, \mathrm{~s}}\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mu \delta_{\mathbb{R}^{\mathrm{d}}}\right) \quad \text { in } \Omega \times \mathbb{R}^{\mathrm{k}}
\]
and let \(E_{\vec{\alpha}}, E_{\vec{\eta}}\) be as in (7.1.27) for \(\vec{\alpha}, \vec{\eta}\) such that \(\alpha_{i} \leq \eta_{i}\) for all \(i\). Then, letting \(I_{N}=\) \(\left\{i, \alpha_{i} \neq \eta_{i}\right\}\), if for each \(i \in I_{N}, B\left(x_{i}, \eta_{i}\right) \subset \Omega\), we have
\[
\begin{aligned}
& \int_{\Omega \times \mathbb{R}^{\mathrm{k}}}|y|^{\gamma}\left|E_{\vec{\eta}}\right|^{2}-\mathrm{c}_{\mathrm{d}, \mathrm{~s}} \sum_{i \in I_{N}} \mathrm{~g}\left(\eta_{i}\right)-2 \mathrm{c}_{\mathrm{d}, \mathrm{~s}} \sum_{i \in I_{N}} \int_{\Omega \times \mathbb{R}^{\mathrm{k}}} \mathrm{f}_{\eta_{i}}\left(x-x_{i}\right) d \mu \\
& \quad-\left(\int_{\Omega \times \mathbb{R}^{\mathrm{k}}}|y|^{\gamma}\left|E_{\vec{\alpha}}\right|^{2}-\mathrm{c}_{\mathrm{d}, \mathrm{~s}} \sum_{i \in I_{N}} \mathrm{~g}\left(\alpha_{i}\right)-2 \mathrm{c}_{\mathrm{d}, \mathrm{~s}} \sum_{i \in I_{N}} \int_{\mathbb{R}^{\mathrm{d}}} \mathrm{f}_{\alpha_{i}}\left(x-x_{i}\right) d \mu\right) \leq 0,
\end{aligned}
\]
with equality if the \(B\left(x_{i}, \eta_{i}\right)\) 's are disjoint from all the other \(B\left(x_{j}, \eta_{j}\right)\) 's for each \(i \in I_{N}\). We carry out the same proof as in Lemma 4.13 with \(\nabla u_{\vec{\eta}}\) replaced by \(E_{\vec{\eta}}\) and \(\nabla u_{\vec{\alpha}}\) by \(E_{\vec{\alpha}}\). We note that the proof of that lemma only relies on the fact that \(\nabla u_{\vec{\eta}}-\nabla u_{\vec{\alpha}}=\sum_{i \in I_{N}} \nabla \mathrm{f}_{\alpha_{i}, \eta_{i}}\left(z-x_{i}\right)\) which is still true for \(E_{\vec{\eta}}-E_{\vec{\alpha}}\) and on the fact that \(-\operatorname{div}\left(|y|^{\gamma} \nabla u_{\vec{\alpha}}\right)=\mathrm{c}_{\mathrm{d}, \mathrm{s}}\left(\sum_{i=1}^{N} \delta_{x_{i}}^{(\alpha)}-N \mu \delta_{\mathbb{R}^{\mathrm{d}}}\right)\) (and the same with \(\vec{\eta}\) ) which is replaced by \(-\operatorname{div}\left(|y|^{\gamma} E_{\vec{\alpha}}\right)=\mathrm{c}_{\mathrm{d}, \mathrm{s}}\left(\sum_{i=1}^{N} \delta_{x_{i}}^{(\alpha)}-\mu \delta_{\mathbb{R}^{\mathrm{d}}}\right)\) from (7.1.39), (7.1.27) and (4.1.22). We thus arrive at (7.1.40) without other changes than removing the \(N\) factors in front of \(\mu\).

Step 2: rewriting of \(\mathrm{F}^{\Omega}\left(X_{N}, \mu, U\right)\). As in the proof of Corollary 7.7, let us denote \(E=(\nabla u) \mathbf{1}_{U}\) where \(u\) is the solution of (7.1.1) used in the definition of \(\mathrm{F}\left(X_{N}, \mu, U\right)\) in (7.1.22). Again the crucial point is that thanks to the Neumann boundary condition \(E\) solves (7.1.34) in the full space. From the definition (7.1.23), since \(\mathrm{f}_{\hat{\mathrm{r}}_{i}}\left(x-x_{i}\right)\) is supported in \(B\left(x_{i}, \hat{\mathrm{r}}_{i}\right) \subset U\), we may rewrite
\[
\mathrm{F}^{\Omega}\left(X_{N}, \mu, U\right)=\frac{1}{2 \mathrm{c}_{\mathrm{d}}}\left(\int_{\Omega \cap U}\left|E_{\hat{\mathrm{r}}}\right|^{2}-\mathrm{c}_{\mathrm{d}} \sum_{i \in I_{\Omega}} \mathrm{g}\left(\hat{\mathrm{r}}_{i}\right)\right)-\sum_{i \in I_{\Omega}} \int_{\mathbb{R}^{\mathrm{d}}} \mathrm{f}_{\hat{\mathrm{r}}_{i}}\left(x-x_{i}\right) d \mu(x) .
\]
By the result (7.1.40), equality case, applied to \(E\) in \(\Omega\), if \(\vec{\alpha}\) is such that \(\alpha_{i} \leq \tilde{\mathrm{r}}_{i}\) with equality if \(\operatorname{dist}\left(x_{i}, \partial \Omega\right) \leq \tilde{\mathbf{r}}_{i}\),
\[
\mathrm{F}^{\Omega}\left(X_{N}, \mu, U\right)=\frac{1}{2 \mathrm{c}_{\mathrm{d}}}\left(\int_{\Omega \cap U}\left|E_{\vec{\alpha}}\right|^{2}-\mathrm{c}_{\mathrm{d}} \sum_{i \in I_{\Omega}} \mathrm{g}\left(\alpha_{i}\right)\right)-\sum_{i \in I_{\Omega}} \int_{\mathbb{R}^{\mathrm{d}}} \mathrm{f}_{\alpha_{i}}\left(x-x_{i}\right) d \mu(x) .
\]

Step 3: control of small scale interactions and of minimal distances. We can then copy without change the proof of Lemma 4.29 and Proposition 4.28, denoting \(\mathcal{F}^{\vec{\alpha}}\) the quantity in the right-hand side of (7.1.41). The main differences are that we replace \(\nabla h_{N}\) by \(E\), remove the \(N\) factors in front of \(\mu\) and replace \(\lambda\) by 1 . We thus obtain (7.1.37), (7.1.35) and (7.1.36).

Step 4: superaddivity for restriction. In view of (7.1.40), changing the radii from \(\hat{\mathrm{r}}_{i}\) of (7.1.21) to \(\hat{\mathrm{r}}_{i}\) relative to \(\Omega\) in (7.1.24) can only decrease the computed value of F. Splitting then \(\int_{U}\left|\nabla u_{\hat{\mathrm{r}}}\right|^{2}\) into \(\int_{U \cap \Omega}\left|\nabla u_{\hat{\mathrm{r}}}\right|^{2}+\int_{U \cap \Omega^{c}}\left|\nabla u_{\hat{\mathrm{r}}}\right|^{2}\), we deduce the result in view of the definition (7.1.23).

Step 5: proof of (7.1.38). The proof of (7.1.36) is similar to that of (4.3.1). Integrating (7.1.1) against \(\varphi\) and using Green's formula, we have
\[
\left|\int_{\Omega} \varphi d\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mu\right)\right|=\frac{1}{\mathrm{c}_{\mathrm{d}}}\left|\int_{\Omega \cap U} \nabla u \cdot \nabla \varphi\right| .
\]
We may also bound, using (4.1.27) and \(\tilde{\mathrm{r}}_{i} \leq 1\),
\[
\left|\int_{\Omega} \nabla \varphi \cdot \nabla\left(u-u_{\tilde{\mathrm{r}}}\right)\right| \leq\|\nabla \varphi\|_{L^{\infty}(\Omega)} \sum_{i \in I_{\Omega}}\left\|\nabla \mathrm{f}_{\tilde{\mathrm{r}}_{i}}\right\|_{L^{1}} \leq C\|\nabla \varphi\|_{L^{\infty}(\Omega)} \# I_{\Omega} .
\]
Meanwhile, by Cauchy-Schwarz,
\[
\frac{1}{\mathrm{c}_{\mathrm{d}}}\left|\int_{\Omega \cap U} \nabla u_{\tilde{\mathrm{r}}} \cdot \nabla \varphi\right| \leq \frac{1}{\mathrm{c}_{\mathrm{d}}}\|\nabla \varphi\|_{L^{2}(\Omega \cap U)}\left\|\nabla u_{\tilde{\mathrm{r}}}\right\|_{L^{2}(\Omega \cap U)} .
\]
Combining the above we obtain the result. The proof of the relation in terms of \(v\) is the same. \(\square\)
7.1.5. Free energy bounds. In this subsection, we show analogous bounds on the free energy for the Neumann energy analogous to those obtained in Section 5.2.3. The upper bounds follow easily from (7.1.33) and the lower bounds will follow analogously to those of Section 5.2.3 from the subadditivity combined with the following lemma. This is a much simpler proof than that of [AS21], which allows to get rid of technical deterioration of \(\rho_{\beta}\) for \(\mathrm{d} \geq 5\) in that paper.

Lemma 7.9 (Green's function representation of the Neumann electric energy). Let \(U\) be an open subset of \(\mathbb{R}^{\mathrm{d}}\) with bounded and piecewise \(C^{1}\) boundary and \(\mu\) a bounded nonnegative density such that \(\mu(U)=N\) is an integer. Let \(G_{U}\) solve
\[
\begin{cases}-\Delta_{x} G_{U}(x, y)=\mathrm{c}_{\mathrm{d}}\left(\delta_{y}(x)-\frac{1}{\mu(U)} \mu(x)\right) & \text { in } U \\ \frac{\partial G_{U}}{\partial \nu}=0 & \text { on } \partial U\end{cases}
\]
and let
\[
H_{U}(x, y)=G_{U}(x, y)-\mathrm{g}(x-y) .
\]
Then for any configuration \(X_{N}\) of points in \(U\), we have
\[
\begin{aligned}
\mathrm{F}\left(X_{N}, \mu, U\right)=\frac{1}{2} \iint_{\mathbb{R}^{d} \backslash \triangle} & \mathrm{~g}(x-y) d\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mu \mathbf{1}_{U}\right)(x) d\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mu \mathbf{1}_{U}\right)(y) \\
+ & \frac{1}{2} \iint_{U \times U} H_{U}(x, y) d\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mu\right)(x) d\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mu\right)(y) .
\end{aligned}
\]

Proof. We check that \(G_{U}(\cdot, y)\) and \(H_{U}(\cdot, y)\) are well-defined up to additive constants, and that \(H_{U}\) is continuous. Arguing as in (2.2.12), we have that \(\mathrm{g} * \mu\) is well-defined as an \(L_{\text {loc }}^{1}\) function, thus for a.e. \(y\), we may consider \(v=\mathrm{g} *\left(\delta_{y}-\frac{1}{\mu(U)} \mu\right)\) and solve for \(w=G_{U}-v\) which satisfies
\[
\begin{cases}\Delta w=0 & \text { in } U \\ \frac{\partial w}{\partial \nu}=-\frac{\partial v}{\partial \nu} & \text { on } \partial U .\end{cases}
\]

This can be done variationally since \(\partial U\) is bounded. Since \(G_{U}\) is defined up to an additive constant, we may in addition require that
\[
\forall y \in U, \int_{U} G_{U}(x, y) d \mu(x)=0 .
\]
We may prove in the standard way that \(G_{U}\) is symmetric, hence so is \(H_{U}\), by writing
\[
\begin{aligned}
& =\int_{U} G_{U}\left(x, x_{0}\right)\left(-\frac{1}{\mathrm{c}_{\mathrm{d}}} \Delta G_{U}\left(x, y_{0}\right)+\frac{\mu(x)}{\mu(U)}\right)-G_{U}\left(x, y_{0}\right)\left(-\frac{1}{\mathrm{c}_{\mathrm{d}}} \Delta G_{U}\left(x, x_{0}\right)+\frac{\mu(x)}{\mu(U)}\right) d x=0
\end{aligned}
\]
after using Green's theorem, the Neumann boundary condition and (7.1.46).
We may then observe that the function \(u\) of (7.1.1) satisfies
\[
u(x)=\int_{U} G_{U}(x, y) d\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mu\right)(y) .
\]
Inserting this into (7.1.22), using Green's theorem, the boundary condition in (7.1.1) and the fact that the balls \(B\left(x_{i}, \hat{r}_{i}\right)\) are included in \(U\), we find
\[
\begin{aligned}
& \text { 7.1.49) } \mathrm{F}\left(X_{N}, \mu, U\right)=-\frac{1}{2 \mathrm{c}_{\mathrm{d}}} \int_{U} u_{\hat{\mathrm{r}}} \Delta u_{\hat{\mathrm{r}}}-\frac{1}{2} \sum_{i=1}^{N} \mathrm{~g}\left(\hat{\mathrm{r}}_{i}\right)-\sum_{i=1}^{N} \int_{U} \mathrm{f}_{\hat{\mathrm{r}}_{i}}\left(x-x_{i}\right) d \mu(x) \\
& =\frac{1}{2} \iint_{U \times U} G_{U}(x, y) d\left(\sum_{i=1}^{N} \delta_{x_{i}}^{\left(\hat{\mathrm{r}}_{i}\right)}-\mu\right)(x) d\left(\sum_{i=1}^{N} \delta_{x_{i}}^{\left(\hat{\mathrm{r}}_{i}\right)}-\mu\right)(y)-\frac{1}{2} \sum_{i=1}^{N} \mathrm{~g}\left(\hat{\mathrm{r}}_{i}\right)-\sum_{i=1}^{N} \int_{U} \mathrm{f}_{\hat{\mathrm{r}}_{i}}\left(x-x_{i}\right) d \mu(x) .
\end{aligned}
\]
Splitting \(G_{U}\) as \(\mathrm{g}(x-y)+H_{U}(x, y)\), we then obtain
\[
\begin{aligned}
& \mathrm{F}\left(X_{N}, \mu, U\right)=\frac{1}{2} \iint_{U \times U} \mathrm{~g}(x-y) d\left(\sum_{i=1}^{N} \delta_{x_{i}}^{\left(\hat{\mathrm{r}}_{i}\right)}-\mu\right)(x) d\left(\sum_{i=1}^{N} \delta_{x_{i}}^{\left(\hat{\mathrm{r}}_{i}\right)}-\mu\right)(y)-\frac{1}{2} \sum_{i=1}^{N} \mathrm{~g}\left(\hat{\mathrm{r}}_{i}\right) \\
+ & \frac{1}{2} \iint_{U \times U} H_{U}(x, y) d\left(\sum_{i=1}^{N} \delta_{x_{i}}^{\left(\hat{\mathrm{r}}_{i}\right)}-\mu\right)(x) d\left(\sum_{i=1}^{N} \delta_{x_{i}}^{\left(\hat{\mathrm{r}}_{i}\right)}-\mu\right)(y)-\sum_{i=1}^{N} \int_{U} \mathrm{f}_{\hat{\mathrm{r}}_{i}}\left(x-x_{i}\right) d \mu(x)
\end{aligned}
\]
For the first line we use the fact that the balls \(B\left(x_{i}, \hat{\mathrm{r}}_{i}\right)\) are disjoint and the harmonicity of g away from 0, and the fact that \(\mathrm{g} * \delta_{0}^{(\eta)}=\mathrm{g}_{\eta}\) as seen in Section 4.1.2, to write
\[
\int \mathrm{g}(x-y) d \delta_{x_{i}}^{\left(\hat{\mathrm{r}}_{i}\right)}(x) d \delta_{x_{i}}^{\left(\hat{\mathrm{r}}_{i}\right)}(y)=\mathrm{g}\left(\hat{\mathrm{r}}_{i}\right), \quad \int \mathrm{g}(x-y) d \delta_{x_{i}}^{\left(\hat{\mathrm{r}}_{i}\right)}(x) d \delta_{x_{j}}^{\left(\hat{\mathrm{r}}_{j}\right)}(y)=\mathrm{g}\left(x_{i}-x_{j}\right) \text { if } i \neq j .
\]
We thus obtain that
\[
\begin{aligned}
& \frac{1}{2} \iint_{U \times U} \mathrm{~g}(x-y) d\left(\sum_{i=1}^{N} \delta_{x_{i}}^{\left(\hat{\mathrm{r}}_{i}\right)}-\mu\right)(x) d\left(\sum_{i=1}^{N} \delta_{x_{i}}^{\left(\hat{\mathrm{r}}_{i}\right)}-\mu\right)(y)-\frac{1}{2} \sum_{i=1}^{N} \mathrm{~g}\left(\hat{\mathrm{r}}_{i}\right) \\
& \quad=\frac{1}{2} \iint_{U \times U \backslash \triangle} \mathrm{~g}(x-y) d\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mu\right)(x) d\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mu\right)(y) \\
& \quad-\iint_{U \times U \backslash \triangle} \mathrm{~g}(x-y) d\left(\sum_{i=1}^{N} \delta_{x_{i}}^{\left(\hat{\mathrm{r}}_{i}\right)}-\delta_{x_{i}}\right)(x) d \mu(y) .
\end{aligned}
\]

Recalling (see (4.1.12)) that \(\mathrm{g} * \delta_{0}^{(\eta)}-\mathrm{g}=\mathrm{g}_{\eta}-\mathrm{g}=-\mathrm{f}_{\eta}\), we may rewrite the second line in the right-hand side as \(-\sum_{i=1}^{N} \int_{U} \mathrm{f}_{\hat{\mathrm{r}}_{i}}\left(x-x_{i}\right) d \mu(x)\), and we have thus established that
\[
\begin{array}{r}
\frac{1}{2} \iint_{U \times U} \mathrm{~g}(x-y) d\left(\sum_{i=1}^{N} \delta_{x_{i}}^{\left(\hat{\mathrm{r}}_{i}\right)}-\mu\right)(x) d\left(\sum_{i=1}^{N} \delta_{x_{i}}^{\left(\hat{\mathrm{r}}_{i}\right)}-\mu\right)(y)-\frac{1}{2} \sum_{i=1}^{N} \mathrm{~g}\left(\hat{\mathrm{r}}_{i}\right)+\sum_{i=1}^{N} \int_{U} \mathrm{f}_{\hat{\mathrm{r}}_{i}}\left(x-x_{i}\right) d \mu(x) \\
=\frac{1}{2} \iint_{U \times U \backslash \triangle} \mathrm{~g}(x-y) d\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mu\right)(x) d\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mu\right)(y) .
\end{array}
\]
We next turn to the second line of (7.1.50) and rewrite it as
\[
\begin{aligned}
& \frac{1}{2} \iint_{U \times U} H_{U}(x, y) d\left(\sum_{i=1}^{N} \delta_{x_{i}}^{\left(\hat{\mathrm{r}}_{i}\right)}-\mu\right)(x) d\left(\sum_{i=1}^{N} \delta_{x_{i}}^{\left(\hat{\mathrm{r}}_{i}\right)}-\mu\right)(y) \\
& \quad=\frac{1}{2} \iint_{U \times U} H_{U}(x, y) d\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mu\right)(x) d\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mu\right)(y) \\
& \quad+\frac{1}{2} \iint_{U \times U} H_{U}(x, y) d\left(\sum_{i=1}^{N} \delta_{x_{i}}^{\left(\hat{\mathrm{r}}_{i}\right)}-\delta_{x_{i}}\right)(x) d\left(\sum_{i=1}^{N} \delta_{x_{i}}^{\left(\hat{\mathrm{r}}_{i}\right)}+\delta_{x_{i}}-2 \mu\right)(y) .
\end{aligned}
\]
Recognizing \(\delta_{x_{i}}^{\left(\hat{\mathrm{r}}_{i}\right)}-\delta_{x_{i}}\) as the Laplacian of \(\mathrm{f}_{\hat{\mathrm{r}}_{i}}\left(x-x_{i}\right)\) from (4.1.13) and integrating by parts in \(x\), using that \(-\Delta H_{U}(x, y)=-\mathrm{c}_{\mathrm{d}} \frac{\mu(x)}{\mu(U)}\) we may rewrite the last line as
\[
-\iint_{U \times U} \frac{\mu(x)}{\mu(U)}\left(\sum_{i=1}^{N} \mathrm{f}_{\hat{r}_{i}}\left(x-x_{i}\right)\right) d\left(\sum_{i=1}^{N} \delta_{x_{i}}^{\left(\hat{\mathbf{r}}_{i}\right)}+\delta_{x_{i}}-2 \mu\right)(y)=0
\]
by separation of variables, since \(\mu(U)=N\). Inserting into (7.1.53) and combining with (7.1.52) and (7.1.50), we have obtained the result. \(\square\)

We next turn to the lower bound of \(\log \mathrm{K}_{\beta}(\mu, U)\), defined in (7.1.13).
Proposition 7.10 (Neumann free energy bound). Let \(U\) be an open subset of \(\mathbb{R}^{\mathrm{d}}\) with bounded and piecewise \(C^{1}\) boundary and \(\mu\) a bounded nonnegative density such that \(\mu(U)=N\) is an integer. If \(\mathrm{s} \leq 0\) and \(U\) is unbounded, assume in addition that (5.2.28), (5.2.29) and (5.2.37) hold. Then
\[
\left|\log \mathrm{K}_{\beta}(\mu, U)\right| \leq C \beta \chi(\beta) N
\]
where \(\chi\) is as in (5.2.27), and \(C>0\) depends only on \(\mathrm{d}, \mathrm{s},\|\mu\|_{L^{\infty}}\) and the constants in the assumptions.

Proof. The upper bound is straightforward from the definition (7.1.13) and (7.1.33). For the lower bound, we follow the steps of the proof of Lemmas 5.12 and Proposition 5.14. Assume first that \(\mathrm{s}>0\). Starting from (7.1.13) and using Jensen's inequality, we may then write
\[
\log \mathrm{K}_{\beta}(\mu, U) \geq-\frac{\beta}{(\mu(U))^{N}} \int_{U^{N}} \mathrm{~F}\left(X_{N}, \mu, U\right) d \mu^{\otimes N}\left(X_{N}\right) .
\]
We next insert (7.1.44) and argue as in (5.2.25) to obtain
\[
\int_{U^{N}} \mathrm{~F}\left(X_{N}, \mu, U\right) d \mu^{\otimes N}\left(X_{N}\right)=-\frac{N^{N-1}}{2} \iint_{U^{2}} \mathrm{~g}(x-y) d \mu(x) d \mu(y),
\]
after observing that the terms corresponding to the integrals of \(H_{U}(x, y)\) cancel out. When \(\mathrm{s}>0\), this yields \(\log \mathrm{K}_{\beta}(U, \mu) \geq 0\) hence the desired result.

In the situation where \(\mathrm{s} \leq 0\), we may argue exactly as in the proof of Proposition 5.14: first we partition \(\Lambda\) into cells \(Q_{i}\) of size \(O(R)\) with \(\int_{Q_{i}} \mu=n_{i}\), then we replace the use of (5.2.39) by (7.1.17). Finally when integrating \(\mathrm{F}\left(X_{N}, \mu, Q_{i}\right)\) within each cell, we notice that the contribution of the terms containing \(H_{Q_{i}}\) in (7.1.44) cancel after integration, so we are left with simply the terms in \(\mathrm{g}(x-y)\), and
\[
\log \mathrm{K}_{\beta}(\mu, U) \geq \frac{\beta}{2} \sum_{i=0}^{p} \frac{1}{n_{i}} \iint \mathrm{~g}(x-y) d \mu_{i}(x) d \mu_{i}(y)+O\left(\log n_{i}\right)
\]
and we finish exactly as in the proof of Proposition 5.14. \(\square\)

Using (7.1.33), we have a lower bound for \(\min \mathrm{F}(\cdot, \mu, U)\), and from (7.1.54) applied to, say, \(\beta=1\) we get that the exists a configuration such that a converse inequality holds, thus we have the following.

Corollary 7.11 (A priori bounds for minimizers). Let \(U\) and \(\mu\) be as in Proposition 7.10, under the same assumptions, defining
\[
\mathrm{E}_{\infty}(\mu, U):=\min _{X_{N}} \mathrm{~F}\left(X_{N}, \mu, U\right),
\]
we have
\[
\left|\mathrm{E}_{\infty}(\mu, U)\right| \leq C N,
\]
where \(C>0\) depends only on d, s, \(\|\mu\|_{L^{\infty}}\) and the constants in the assumptions.
In view of (7.1.29) we also have the subbaditivity property: if \(U\) is the disjoint union of \(U_{1}\) and \(U_{2}\),
\[
\mathrm{E}_{\infty}(\mu, U) \leq \mathrm{E}_{\infty}\left(\mu, U_{1}\right)+\mathrm{E}_{\infty}\left(\mu, U_{2}\right) .
\]

\subsection*{7.2. The screening procedure}
7.2.1. Motivation and heuristics. Since Neumann boundary conditions allow to compute the energy subadditively over disjoint sets, this motivates the screening procedure, first introduced in [SS12] using ideas of [ACO09]. It consists in taking an arbitrary configuration in a cube (or rectangle) or its complement, with reasonably well controlled energy, and producing from it a configuration with Neumann boundary condition solved. The issue is to do so without changing the configuration too much - it will be possible to modify the configuration only in a boundary layer - and without adding too much energy. During the procedure, points will be deleted, the total number of points will change so as to achieve neutrality, and this modifies the phase-space volume of the family of configurations. We will also show that this change of volume can be well-controlled, which allows to give a probabilistic screening (or screening at the level of Gibbs measures): given a family of configurations we will produce a whole family of configurations, which will allow, roughly, to bound \(\mathrm{L}_{N, \beta}\) in terms of \(\mathrm{K}_{\beta}\).

Remark 7.12. The two main situations we need to treat are:
\begin{itemize}
\item[(1)] the case where \(U=\mathbb{R}^{\mathrm{d}}\) and \(\mu\) is a positive density with compact support or with convergent tails and \(\int_{\mathbb{R}^{\mathrm{d}}} \mu=N\). We will denote \(\Lambda\) a set where \(\mu \geq m>0\) for some positive constant \(m\) (either the support of \(\mu\), or its "essential support" if it has tails).
\end{itemize}
\begin{itemize}
\item[(2)] the case where \(U\) is a hyperrectangle (or disjoint union of hyperrectangles), we consider the Neumann partition function on \(U\), and \(\mu\) is a uniform density, say 1. Then we take \(\Lambda=\mathbb{R}^{\mathrm{d}}\).
\end{itemize}

To perform the screening, we need to be in a region where the background density \(\mu\) is not too small, because it is the negative background charge \(-\mu\) which is used to neutralize and screen possible charge excesses. Thus, in the first case above, screening will only be possible in "the bulk" i.e. a region where \(\mu\) is bounded from below by some constant \(m>0\) (and the error estimates will depend on \(m\) ). Truly, we will have to be a small distance away from the set \(\{\mu<m\}\) for results to hold. In the second case \(\mu=1\) up to the boundary, and the Neumann boundary condition holds there, the screening will preserve the Neumann boundary condition and there will be no difficulty in applying the screening procedure up to the boundary.

We have to perform two variants of the screening: an "inner screening" when \(\Omega=Q_{R}\) and an "outer screening" when \(\Omega=U \backslash Q_{R}\). Both are entirely parallel, so we present below the inner screening. Here \(Q_{R}\) is a hyperrectangle with sidelengths in \([R, 2 R]\), and for any \(t \in \mathbb{R}\) we will denote by \(Q_{R+t}\) the hyperrectangle of same center as \(Q_{R}\) and sidelengths increased by \(t\).

The set \(\Omega\) needs to be "quantized" in the sense that \(\mu(\Omega)\) is an integer, equal to \(\overline{\mathrm{n}}\), which is also the optimal number of points. Assume we are given a configuration \(X_{n}\) of \(n\) points in \(\Omega=Q_{R} \cap U\), and let \(u\) be an associated potential satisfying a relation of the form
\[
-\Delta u=c_{d}\left(\sum_{i=1}^{n} \delta_{x_{i}}-\mu\right) \quad \text { in } \Omega
\]
for instance \(u\) is the function solving (7.1.2), and \(E=\nabla u\).
The goal of the (inner) screening is to produce a family of configurations \(Y_{\overline{\mathrm{n}}}\) having \(\overline{\mathrm{n}}\) points in \(\Omega\), coinciding with \(X_{n}\) except in a boundary layer near \(\partial \Omega\), for which we can solve
\[
\begin{cases}-\operatorname{div} E^{0}=\mathrm{c}_{\mathrm{d}}\left(\sum_{i=1}^{\bar{n}} \delta_{y_{i}}-\mu\right) & \text { in } \Omega \\ E^{0} \cdot \nu=0 & \text { on } \partial \Omega\end{cases}
\]
The electric field \(E^{0}\) will also coincide with \(E\) except in a boundary layer near \(\partial \Omega\). We call \(\mathcal{O}\) (like old) the interior set where the configurations \(X_{n}\) and \(Y_{\overline{\mathrm{n}}}\) and their electric fields coincide, and by \(\mathcal{N}\) (like new) the boundary layer where \(X_{n}\) and \(E\) are to be deleted and replaced by configurations that have the correct number of points. A recent feature of the construction, which appeared in [AS21], is to sample these new points according to a Coulomb Gibbs measure in \(\mathcal{N}\).

We say that the configuration \(X_{n}\) has been screened because the resulting electric field \(E^{0}\) can be extended to 0 outside \(\Omega\) without any jump in the normal component, as if the system of point charges + background charge \(\mu\) was not generating any field outside \(\Omega\). The screened electric field \(E^{0}\) may not be a gradient, however thanks to Lemma 7.5 its energy provides an upper bound for computing \(\mathrm{F}\left(Y_{\overline{\mathrm{n}}}, \Omega\right)\). The goal of the construction is to show that we can build \(E^{0}\) and \(Y_{\overline{\mathrm{n}}}\) without adding too much energy to the original one.

Not all configurations are screenable: configurations that have for instance too many points very near the boundary, and no points inside, cannot be transformed into neutral configurations by changing the configuration in a boundary layer only. A reasonable energy bound rules out such pathological behavior and will be the "screenability condition" (7.2.8).

The boundary layer size depends on two lengthscales of choice \(\ell\) and \(\tilde{\ell}\), both \(<R\). The lengthscale \(\tilde{\ell}\) represents the distance over which one needs to look for a good contour near \(\partial \Omega\) by a mean-value argument. For outer screening, this implies that we need a bit of buffer space to perform the screening argument. We will denote by \(\bar{S}\left(X_{n}\right)\) the energy of the best screenable electric field \(\int\left|E_{\mathrm{r}}\right|^{2}\) in a \(\tilde{\ell}\)-neighborhood of \(\partial \Omega\). By a mean-value argument we find some contour \(\Gamma\) at distance \(\leq \tilde{\ell}\) from \(\partial \Omega\) so that the trace of \(E \cdot \nu\) on \(\Gamma\), denoted \(g\), satisfies \(\int_{\Gamma}|g|^{2} \leq C \bar{S}\left(X_{n}\right) \tilde{\ell}^{-1}\). For the given configuration \(X_{n}\), we denote by \(\mathcal{O}\) the set enclosed by \(\Gamma\) and by \(\mathcal{N}\) its complement. We let \(n_{\mathcal{O}}\) be the number of points of \(X_{n}\) that belong to \(\mathcal{O}\). The part of the configuration \(X_{n}\) which belongs to \(\mathcal{N}\) is discarded, to be replaced by a configuration \(Z_{\overline{\mathrm{n}}-n_{\mathcal{O}}}\), in such a way that \(Y_{\overline{\mathrm{n}}}\), union of \(X_{n}\) restricted to \(\mathcal{O}\) and \(Z_{\overline{\mathrm{n}}-n_{\mathcal{O}}}\) has exactly \(\overline{\mathrm{n}}\) points, as desired.

The other lengthscale \(\ell \leq \tilde{\ell}\), represents the distance to \(\Gamma\) needed to "absorb" the possibly nonzero boundary condition \(g\) and replace it by a vanishing one. That size needs to be large enough depending on \(\bar{S}\left(X_{n}\right) / \tilde{\ell}\) and the screening will only be possible if \(\bar{S}\left(X_{n}\right) / \tilde{\ell}\) is small enough compared to \(\ell\), this is the screenability condition.

Finally the lengthscale \(\eta<\ell\) corresponds to a buffer point-free zone at distance \(\leq \eta\) from \(\mathcal{O}\) in which no points are placed. In order to ensure small entropy errors, this lengthscale will need to be taken small when \(\beta\) gets small.

The "absorption" of \(g\) and its replacement by 0 Neumann boundary data (or zero boundary normal component for \(E\) ) is done by splitting \(\mathcal{N}\) into cells \(\mathcal{C}_{k}\) of sidelength \(\ell\) where we solve appropriate elliptic problems and estimate the energies by elliptic regularity estimates. More precisely the building block is to solve
\[
\begin{cases}-\Delta u_{k}=\mathrm{c}_{\mathrm{d}}\left(\sum \delta_{z_{i}}-\mu\right) & \text { in } \mathcal{C}_{k} \\ \frac{\partial u_{k}}{\partial \nu}=\tilde{g} & \text { on } \partial \mathcal{C}_{k}\end{cases}
\]
where \(\tilde{g}\) is equal to \(g\) on the parts of \(\mathcal{C}_{k}\) which intersect \(\Gamma\) (if any) and 0 otherwise, and \(z_{i}\) are points to be sampled in \(\mathcal{N}\), leaving a point-free layer of width \(\eta\) near the boundary of \(\mathcal{O}\).

Pasting together the electric fields \(\nabla u_{k}\) obtained in each \(\mathcal{C}_{k}\) produces an electric field which is compatible with \(Z_{\overline{\mathrm{n}}-n_{\mathcal{O}}}\), allowing to evaluate the energy F in \(\mathcal{N}\) via Lemma 7.5, i.e. bounding it by \(\sum_{k}\left|\nabla u_{k}\right|^{2}\).

The evaluation of the energy in each cell \(\mathcal{C}_{k}\) follows the idea of [ACO09] of doing it in two parts by decomposing \(u\) into \(h_{1}+h_{2}\) where
\[
\begin{cases}-\Delta h_{1}=\mathrm{c}_{\mathrm{d}}\left(\sum \delta_{x_{i}}-\mu-m_{k}\right) & \text { in } \mathcal{C}_{k} \\ \frac{\partial h_{1}}{\partial \nu}=0 & \text { on } \partial \mathcal{C}_{k}\end{cases}
\]
where \(m_{k}\) is a constant chosen so that this problem is solvable and won't be too large (in particular we can keep \(\mu+m_{k}>0\) ) as soon as the initial energy is not too large; and
\[
\begin{cases}-\Delta h_{2}=\mathrm{c}_{\mathrm{d}} m_{k} & \text { in } \mathcal{C}_{k} \\ \frac{\partial h_{2}}{\partial \nu}=\tilde{g} & \text { on } \partial \mathcal{C}_{k}\end{cases}
\]
which will absorb the boundary condition. This will amount to replacing in the boundary layer \(\mathcal{N}\) the reference measure \(\mu\) by a modified measure \(\tilde{\mu}\). By elliptic estimates, the energy cost is directly related to \(\int_{\Gamma}|g|^{2}\), itself controlled by \(\bar{S}\left(X_{n}\right) / \tilde{\ell}\). Note that some complications arise due to points that are very close to \(\Gamma\) whose balls \(B\left(x_{i}, \mathrm{r}_{i}\right)\) cut through \(\Gamma\).

The energy error term (the sum of the old energy with \(\mathrm{F}\left(Z_{\overline{\mathrm{n}}-n_{\mathcal{O}}}, \mathcal{N}\right)\) ) can the be bounded by the number of such cells plus \(\bar{S}\left(X_{n}\right) / \tilde{\ell}\). This produces an error on the free energy of order
\[
C \beta R^{\mathrm{d}-1} \ell+C \frac{R^{\mathrm{d}-1}}{\ell} .
\]
Optimizing this error over \(\ell<R\) leads to stopping at \(\ell=\frac{1}{\sqrt{\beta}}\) and \(R>C \max \left(1, \frac{1}{\sqrt{\beta}}\right)\). This is how our minimal lengthscale \(\rho_{\beta}\) of order \(\max \left(1, \frac{1}{\sqrt{\beta}}\right)\) appears. When \(\beta\) is small this becomes large, and screening cannot be obtained at smaller lengthscale. In physics, \(\rho_{\beta}\) corresponds to the Debye screening length.

\begin{figure}
\includegraphics[alt={},max width=\textwidth]{https://cdn.mathpix.com/cropped/3ed073c3-ea7d-4ae2-ad19-0e6af763acde-158.jpg?height=541&width=576&top_left_y=815&top_left_x=755}
\captionsetup{labelformat=empty}
\caption{Figure 7.1. Setup for the screening}
\end{figure}
7.2.2. Screening statement. The following result can be found in [AS21], prior versions are found in [SS12,RS15,PS17,LS17].

Let us first start with the geometry and screenability condition.
Definition 7.13 (Quantized hyperrectangles of lengthscale \(R\) ). We define \(\mathcal{Q}_{R}\) as the set of closed hyperrectangles \(Q\) in \(\mathbb{R}^{\mathrm{d}}\) whose sidelengths belong to \([R, 2 R]\) and are such that \(\mu(Q)\) is an integer.

We also denote \(\square_{r}(x)\) the cube of sidelength \(r\) centered at \(x\). The presence of the set \(\Omega^{\prime} \subset \Omega\) is meant to be able to take a configuration in a set \(\Omega^{\prime}\), screen it and extend it to a slightly larger set \(\Omega\). Since the configuration and its electric field will be completely discarded in a boundary layer near \(\partial \Omega^{\prime}\), it need only satisfy (7.2.5) in a possibly slightly smaller set than \(\Omega^{\prime}\), which will be useful later in conjunction with the best screenable energy \(\mathrm{G}_{U}\). By slightly smaller, we mean that the distance between the nested sets \(\Omega^{\prime \prime}, \Omega^{\prime}\) and \(\Omega\) is at most \(2 \tilde{\ell}\).

There are two variants of the construction: one, used to prove the local laws, starts from the control on the energy in \(Q_{R}\) only, and finds a good boundary which is the boundary of a cube; the other, used once local laws are known, starts from the local control of the energy on cubes of size \(\rho_{\beta}\) to obtain improved error estimates, and uses a good boundary which is piecewise affine in order to have local controls on the boundary. In the first variant, one uses the bounds on \(S\) below, and in the second variant the bounds on \(S^{\prime}\).

Definition 7.14 (Screenability). Assume \(U\) is either \(\mathbb{R}^{\mathrm{d}}\) or a finite disjoint union of hyperrectangles with parallel sides, belonging to \(\mathcal{Q}_{R}\) and all included in \(\Lambda\); or the complement of such a set. Assume \(\mu\) is a bounded density satisfying \(\mu \geq m>0\) in \(\Omega=Q_{R} \cap U\) (inner case), resp. \(\Omega=U \backslash Q_{R}\) (outer case) where \(Q_{R}\) is a hyperrectangle of sidelengths in \([R, 2 R]\) with sides parallel to those of \(U\), and such that \(\mu(\Omega)=\overline{\mathrm{n}}\), an integer. Let \(\ell\) and \(\tilde{\ell}\) be such that \(R \geq \tilde{\ell} \geq \ell \geq 1\). In the outer case, we also assume that if \(U=\mathbb{R}^{\mathrm{d}}\),
\[
Q_{R+\tilde{\ell}} \subset \Lambda
\]
and in the case where \(U\) is a disjoint union of hyperrectangles with parallel sides, that the faces of \(\partial Q_{R}\) are at distance \(\geq 2 \tilde{\ell}\) from their respective parallel faces of \(\partial U\).

