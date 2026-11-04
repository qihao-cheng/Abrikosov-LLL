Lemma 13.6. Assume that \(\Sigma_{\eta} \subset \Sigma\) is such that \(\left|\Sigma \backslash \Sigma_{\eta}\right| \rightarrow 0\) as \(\eta \rightarrow 0\). Then letting
\[
\left.\bar{P}_{N, \eta}\left[X_{N}\right]:=\frac{1}{\left|\Sigma_{\eta}\right|} \int_{\Sigma_{\eta}} \delta_{\left(x, \theta_{N^{1 / \mathrm{d}}} x\right.} \cdot X_{N}^{\prime}\right) d x
\]
we have that
\[
\operatorname{dist}_{\mathcal{P}_{s}(\Sigma \times \mathcal{X})}\left(\bar{P}_{N, \eta}\left[X_{N}\right], \bar{P}_{N}\left[X_{N}\right]\right) \rightarrow 0, \quad \text { as } \eta \rightarrow 0 .
\]
Let \(\mathfrak{P}_{N, \eta}\) be the push-forward of some probability measure \(\mathbb{P}_{N}\) on \(\left(\mathbb{R}^{\mathrm{d}}\right)^{N}\) by \(X_{N} \mapsto \bar{P}_{N, \eta}\left[X_{N}\right]\), respectively, \(\mathfrak{P}_{N}\) be the push-forward of \(\mathbb{P}_{N}\) by \(X_{N} \mapsto \bar{P}_{N}\left[X_{N}\right]\). If \(\mathfrak{P}_{N, \eta}\) satisfies a LDP at speed \(a_{N}\) with good rate function \(I_{\eta}, I_{\eta} \rightarrow I\) pointwise as \(\eta \rightarrow 0\), and \(\mathfrak{P}_{N}\) is exponentially tight at speed \(a_{N}\), then \(\mathfrak{P}_{N}\) satisfies a LDP with good rate function \(I\).

Proof. The first statement follows from the definition of \(\bar{P}_{N}\left[X_{N}\right]\) (12.1.1) and the fact that the topology on \(\mathcal{P}_{s}(\Sigma \times \mathcal{X})\) only allows to test against bounded functions. The second statement follows from the definition of LDPs after reducing to statements over balls by exponential tightness, see Corollary 3.12. \(\square\)

Proof of Proposition 13.2. First, using Lemma 13.6, we can work in a subset \(\Sigma_{\eta} \subset \Sigma\) such that \(\partial \Sigma_{\eta}\) is piecewise \(C^{1},\left|\Sigma \backslash \Sigma_{\eta}\right| \rightarrow 0\) as \(\eta \rightarrow 0\) and \(\mu_{N} \rightarrow \mu\) uniformly in \(\Sigma_{\eta}\), as \(N \rightarrow \infty\). We thus reduce to a situation where \(\mu_{N} \rightarrow \mu\) uniformly, and will from now on drop the \(\eta\) and assume that we are in the uniform convergent situation in \(\Sigma\).

Step 1. Reduction to the piecewise constant case. Let \(\eta>0\) (different from the \(\eta\) just above). We may first partition \(\Sigma\) into cells \(Q_{i}\) with piecewise \(C^{1}\) boundary, \(i=1, \ldots, p\), of diameter \(\leq \eta\) and aspect ratios bounded above and below, requiring for instance that each \(Q_{i}\) is included in a ball of radius \(\eta\) and contains a ball of radius \(\frac{1}{2} \eta\). We then let
\[
\mu_{N, \eta}=\sum_{i=1}^{p} \mathbf{1}_{Q_{i}} m_{N, i}, \quad m_{N, i}:=f_{Q_{i}} \mu_{N},
\]
and
\[
\mu_{\eta}=\sum_{i=1}^{p} \mathbf{1}_{Q_{i}} m_{i}, \quad m_{i}=f_{Q_{i}} \mu
\]
i.e. \(\mu_{N, \eta}\) is a piecewise constant approximation of \(\mu_{N}\), with "mesh size" \(\eta\), and the same for \(\mu_{\eta}\). By assumed uniform convergence of \(\mu_{N}\) to \(\mu\), we have \(\mu_{N, \eta} \rightarrow \mu_{\eta}\) uniformly. Since \(\mu_{\eta} \rightarrow \mu\) as \(\eta \rightarrow 0\), and since \(\mu\) is bounded below in \(\Sigma\), given \(\delta>0\) we may choose \(\eta>0\) small enough so that the Radon-Nikodym derivative of \(\mu_{N, \eta}\) with respect to \(\mu_{N}\) satisfies, for \(N\) large enough,
\[
1-\delta<\left|\frac{\mu_{N, \eta}}{\mu_{N}}\right|<1+\delta .
\]
The uniform convergence also implies that
\[
\lim _{N \rightarrow \infty} m_{N, i}=m_{i} .
\]

We also let \(\overline{\mathrm{n}}_{i}\) be an integer equal to \(N \int_{Q_{i}} \mu_{N}\) up to an error \(\leq 1\). We may choose them so that \(\sum_{i=1}^{p} \overline{\mathrm{n}}_{i}=N\).

In view of (13.1.7), given an event \(A\) we may write that
\[
\log \left((1-\delta)^{N} \mu_{N, \eta}^{\otimes N}(A)\right) \leq \log \mu_{N}^{\otimes N}(A) \leq \log \left((1+\delta)^{N} \mu_{N, \eta}^{\otimes N}(A)\right)
\]
thus
\[
(1-\delta)+\frac{1}{N} \log \mu_{N, \eta}^{\otimes N}(A) \leq \frac{1}{N} \log \mu_{N}^{\otimes N}(A) \leq(1+\delta)+\frac{1}{N} \log \mu_{N, \eta}^{\otimes N}(A),
\]
hence since in order to prove (13.1.5) and (13.1.6) we need to evaluate limits as \(N \rightarrow \infty\) of \(\frac{1}{N} \log \mu_{N}^{\otimes N}(A)\), it suffices to do so with \(\mu_{N}\) replaced by \(\mu_{N, \eta}\), then let \(\delta \rightarrow 0\).

Step 2. Lower bound. Let \(\bar{P} \in \mathcal{P}_{s}(\Sigma \times \mathcal{X})\). Let \(X_{\overline{\mathrm{n}}_{i}}\) be configurations of \(\overline{\mathrm{n}}_{i}\) points in \(Q_{i}\) and let \(\bar{P}_{N, i}\left[X_{\bar{n}_{i}}\right]\) be the associated tagged empirical process in \(\mathcal{P}_{s}\left(Q_{i} \times \mathcal{X}\right)\) as in (12.1.1) with \(\Sigma\) replaced by \(Q_{i}\). Let \(\bar{P}_{i}\) be the restriction of \(\bar{P}\) to \(Q_{i}\) i.e. an element of \(\mathcal{P}_{s}\left(Q_{i} \times \mathcal{X}\right)\) obtained by restricting the first variable to \(Q_{i}\). We note that \(\frac{1}{\left(N \int_{Q_{i}} \mu_{N}\right)^{\mathrm{n}_{i}}}\left(\left.N \mu_{N, \eta}\right|_{Q_{i}}\right)^{\otimes \bar{n}_{i}}\) can be identified with an \(\overline{\mathrm{n}}_{i}\)-point Bernoulli process in \(Q_{i}\), and apply Lemma 13.5 (after zooming by \(N^{1 / \mathrm{d}}\) ) with \(n=\overline{\mathrm{n}}_{i} \rightarrow \infty\) to obtain, in view of (13.1.8), that
\[
\liminf _{\varepsilon \rightarrow 0} \liminf _{N \rightarrow \infty} \frac{1}{N} \log \frac{\left(\left.N \mu_{N, \eta}\right|_{Q_{i}}\right)^{\otimes \overline{\mathrm{n}}_{i}}}{\left(N \int_{Q_{i}} \mu_{N}\right)^{\overline{\mathrm{n}}_{i}}}\left(X_{\overline{\mathrm{n}}_{i}}, \bar{P}_{N, i}\left[X_{\overline{\mathrm{n}}_{i}}\right] \in B\left(\bar{P}_{i}, \varepsilon\right)\right) \geq-\int_{Q_{i}} \operatorname{ent}\left[\left(\bar{P}_{i}\right)^{x} \mid \Pi^{m_{i}}\right] d x
\]
We can glue together the \(X_{\overline{\mathrm{n}}_{i}}\) to obtain a configuration \(X_{N}\) in \(\cup_{i=1}^{p} Q_{i}\). Since \(\bar{P}_{N, i}\left[X_{\overline{\mathrm{n}}_{i}}\right] \in\) \(B\left(\bar{P}_{i}, \varepsilon\right)\) for every \(i\) and \(p\) depends only on \(\eta\), we find that \(\bar{P}_{N}\left[X_{N}\right] \in B(\bar{P}, \varphi(\varepsilon))\) where \(\varphi(\varepsilon)\) is a function that tends to 0 as \(\varepsilon \rightarrow 0\), which depends on \(\eta\) but not on \(N\). We will use that notation throughout the proof, with a \(\varphi\) that may change.

Using that \(\mu_{N, \eta}=\left.\sum_{i=1}^{p} \mu_{N, \eta}\right|_{Q_{i}}\) and expanding \(\left(\left.\sum_{i} \mu_{N, \eta}\right|_{Q_{i}}\right)^{\otimes N}\), retaining only the terms that correspond to \(\overline{\mathrm{n}}_{i}\) points for each \(i \in[1, p]\), we find
\[
\mu_{N, \eta}^{\otimes N} \geq \frac{N!}{\prod_{i=1}^{p} \bar{n}_{i}!}\left(\left.\mu_{N, \eta}\right|_{Q_{i}}\right)^{\otimes \bar{n}_{i}} .
\]
We may thus write that
\[
\begin{aligned}
& 13.1 .11) \quad \frac{1}{N} \log \left(\mu_{N, \eta}\right)^{\otimes N}\left(X_{N}, \bar{P}_{N}\left[X_{N}\right] \in B(\bar{P}, \varphi(\varepsilon))\right) \\
& \geq \sum_{i=1}^{p} \frac{1}{N} \log \frac{\left(\left.N \mu_{N, \eta}\right|_{Q_{i}}\right)^{\otimes \overline{\mathrm{n}}_{i}}}{\left(N \int_{Q_{i}} \mu_{N}\right)^{\overline{\mathrm{n}}_{i}}}\left(X_{\overline{\mathrm{n}}_{i}}, \bar{P}_{N, i}\left[X_{\overline{\mathrm{n}}_{i}}\right] \in B\left(\left.\bar{P}\right|_{Q_{i}}, \varepsilon\right)\right)+\frac{1}{N} \log \left(\frac{N!}{N^{N}} \prod_{i=1}^{p} \frac{\left(N \int_{Q_{i}} \mu_{N}\right)^{\overline{\mathrm{n}}_{i}}}{\overline{\mathrm{n}}_{i}!}\right) .
\end{aligned}
\]
Using Stirling's formula, \(\left|N \int_{Q_{i}} \mu_{N}-\overline{\mathrm{n}}_{i}\right| \leq 1\) and \(\sum_{i} \overline{\mathrm{n}}_{i}=N\) and (13.1.10), we deduce that
\[
\begin{aligned}
\liminf _{\varepsilon \rightarrow 0} \liminf _{N \rightarrow \infty} \frac{1}{N} \log \left(\mu_{N, \eta}\right)^{\otimes N}\left(X_{N}, \bar{P}_{N}\left[X_{N}\right] \in B(\bar{P},\right. & \varphi(\varepsilon))) \\
& \geq-\sum_{i=1}^{p} \int_{Q_{i}} \operatorname{ent}\left[\left(\bar{P}_{i}\right)^{x} \mid \Pi^{m_{i}}\right] d x .
\end{aligned}
\]

We next use (13.1.9), the continuity of \(\int_{\Sigma} \operatorname{ent}\left[\cdot \mid \Pi^{m}\right] d x\) with respect to \(m\), which is implied by (13.1.2), and let \(\eta \rightarrow 0\) to obtain
\[
\begin{aligned}
\liminf _{\varepsilon \rightarrow 0} \liminf _{N \rightarrow \infty} \frac{1}{N} \log \left(\mu_{N}\right)^{\otimes N}\left(X_{N}, \bar{P}_{N}\left[X_{N}\right] \in B(\bar{P}, C \varepsilon)\right) & \\
& \geq-\int_{\Sigma} \operatorname{ent}\left[\left(\bar{P}_{i}\right)^{x} \mid \Pi^{\mu(x)}\right] d x
\end{aligned}
\]
as desired.
Step 3. Upper bound. Let \(\bar{P} \in \mathcal{P}_{s, \mu}(\Sigma \times \mathcal{X})\), see the definition in Section 12.1. We know that for Lebesgue-a.e. \(x \in \Sigma, \bar{P}^{x}\) has intensity \(\mu(x)\), hence we have
\[
\int \#\left(\mathcal{C} \cap \square_{1}\right) d \bar{P}^{x}(\mathcal{C})=\mu(x)
\]

Let \(X_{N}\) be a configuration of \(N\) points with \(\bar{P}_{N}\left[X_{N}\right] \in B(\bar{P}, \varepsilon)\). We let \(\bar{P}_{N, i}\) be as above the tagged empirical fields of the restriction of the configuration in \(Q_{i}\). When \(X_{N}\) is drawn from \(\left(\mu_{N, \eta}\right)^{\otimes N}\), these are independent. Moreover, since \(\bar{P}_{N}\left[X_{N}\right] \in B(\bar{P}, \varepsilon)\), then \(\bar{P}_{N, i} \in B\left(\bar{P}_{i}, \varphi(\varepsilon)\right)\). Indeed we remark that
\[
\int_{\Lambda} \delta_{\left(x, \theta_{N^{1 / \mathrm{d}_{x}}} \cdot X_{N}^{\prime} \mid \Lambda\right)} d x \text { and } \int_{\Lambda} \delta_{\left(x, \theta_{N^{1 / \mathrm{d}_{x}}} \cdot X_{N}^{\prime}\right)} d x
\]
i.e. the empirical fields with restricted or unrestricted configurations are close in the local topology when \(\partial \Lambda\) is piecewise \(C^{1}\).

We now wish to evaluate the number of points \(n_{i}\left(X_{N}\right)\) a configuration with similar tagged empirical field has in the set \(Q_{i}\) by using (13.1.14) and the closeness of \(\bar{P}_{N, i}\) to \(\bar{P}_{i}\).

The idea is to use the fact that by definition of \(\bar{P}_{N, i}\),
\[
\begin{aligned}
\int \#\left(\mathcal{C} \cap \square_{1}\right) d \bar{P}_{N, i} & =\frac{1}{\left|Q_{i}\right|} \int_{Q_{i}} \#\left(\mathcal{C} \cap \square_{1}\right) \delta_{\left(x, \theta_{N^{1 / \mathrm{d}_{x}}} \cdot X_{N}^{\prime}\right)}(\mathcal{C}) d x \\
= & \frac{1}{\left|Q_{i}\right|} \int_{Q_{i}} \#\left\{\theta_{N^{1 / \mathrm{d}} x} \cdot X_{N}^{\prime} \cap \square_{1}\right\} d x=\frac{1}{\left|Q_{i}\right|} \int \#\left\{X_{N} \cap\left(x+\square_{N^{-1 / \mathrm{d}}}\right)\right\} d x
\end{aligned}
\]
and that by the fact that \(\partial Q_{i}\) is piecewise \(C^{1}\) and Fubini's theorem and \(\left|\square_{N^{-1 / \mathrm{d}}}\right|=N^{-1}\), the right-hand side is equal (up to a boundary error which is \(o_{N}(1)\) ) to \(\left|Q_{i}\right|^{-1} N^{-1}\) times the number of points of \(X_{N}\) in \(Q_{i}\). We then wish to use the closeness of \(\bar{P}_{N, i}\) to \(\bar{P}_{i}\) to deduce, by comparing (13.1.15) and (13.1.14) that
\[
\frac{n_{i}\left(X_{N}\right)}{N\left|Q_{i}\right|}=\int_{Q_{i}} \mu(x) d x+o_{N}(1)+o_{\varepsilon}(1) .
\]
This is however not quite correct, because the \(\varepsilon\)-closeness we know is in the local topology and we can only test against bounded and continuous local functions, and \(\#\left\{\mathcal{C} \cap \square_{1}\right\}\) is neither bounded nor continuous for the local topology. To remedy this, we can argue as in the proof of Lemma 7.8 in [LS17] by first approximating this function by continuous ones (integrating against a smooth cutoff instead of the indicator of \(\square_{1}\) ) and then truncating the function at level \(S\), and checking that the errors due to the truncation become negligible as \(S \rightarrow \infty\).

We now deduce from (13.1.16), the definition of \(\overline{\mathrm{n}}_{i}\) and the convergence of \(\mu_{N}\) to \(\mu\) that
\[
\left|n_{i}\left(X_{N}\right)-\overline{\mathrm{n}}_{i}\right| \leq N\left(o_{N}(1)+o_{\varepsilon}(1)\right):=N \rho_{N, \varepsilon} .
\]

Again, \(\frac{\left(\left.N \mu_{N, \eta}\right|_{Q_{i}}\right)^{\otimes n_{i}}}{\left(N \int_{Q_{i}} \mu_{N}\right)^{n_{i}}}\) can be identified with an \(n_{i}\)-Bernoulli point process in \(Q_{i}\), hence Lemma 13.5 gives this time
\[
\frac{1}{N} \log \frac{\left(\left.N \mu_{N, \eta}\right|_{Q_{i}}\right)^{\otimes n_{i}}}{\left(N \int_{Q_{i}} \mu_{N}\right)^{n_{i}}}\left(X_{n_{i}}, \bar{P}_{N, i}\left[X_{n_{i}}\right] \in B\left(\left.\bar{P}\right|_{i}, \varepsilon\right)\right) \leq-\int_{Q_{i}} \operatorname{ent}\left[\left(\bar{P}_{i}\right)^{x} \mid \Pi^{m_{i}}\right] d x+o_{N}(1)+o_{\varepsilon}(1)
\]
In view of (13.1.17) we have
\[
\mu_{N, \eta}^{\otimes N}\left(\bar{P}_{N}\left[X_{N}\right] \in B(\bar{P}, \varepsilon)\right)=\sum_{\substack{n_{i}, \sum_{i} n_{i}=N \\\left|n_{i}-\bar{n}_{i}\right| \leq N \rho_{N, \varepsilon}}} \mu_{N, \eta}^{\otimes N}\left(B(\bar{P}, \varepsilon) \mathbf{1}_{\cap_{i=1}^{p}\left\{\#\left\{X_{N} \cap Q_{i}\right\}=n_{i}\right\}}\right)
\]
but by independence and the above, we have
\[
\mu_{N, \eta}^{\otimes N}\left(B(\bar{P}, \varepsilon) \mathbf{1}_{\cap_{i=1}^{p}\left\{\#\left\{X_{N} \cap Q_{i}\right\}=n_{i}\right\}}\right) \leq \frac{N!}{\prod_{i=1}^{p} n_{i}!} \prod_{i=1}^{p}\left(\left.\mu_{N, \eta}\right|_{Q_{i}}\right)^{\otimes n_{i}}\left(\bar{P}_{N, i}\left[X_{n_{i}}\right] \in B\left(\bar{P}_{i}, \varphi(\varepsilon)\right)\right) .
\]
Inserting (13.1.18), then reinserting into (13.1.19), we obtain
\[
\begin{aligned}
& \frac{1}{N} \log \mu_{N, \eta}^{\otimes N}\left(\bar{P}_{N}\left[X_{N}\right] \in B(\bar{P}, \varepsilon)\right) \\
& \quad \leq \max _{\substack{n_{i}, \sum_{i} n_{i}=N \\
\left|n_{i}-\bar{n}_{i}\right| \leq N \rho_{N, \varepsilon}}}\left(-\sum_{i=1}^{p} \int_{Q_{i}} \operatorname{ent}\left[\left(\bar{P}_{i}\right)^{x} \mid \Pi^{m_{i}}\right] d x+\frac{1}{N} \log \frac{N!\prod_{i=1}^{p} \overline{\mathrm{n}}_{i}^{n_{i}}}{N^{N} \prod_{i \in I} n_{i}!}\right)+o_{N}(1)+o_{\varepsilon}(1)
\end{aligned}
\]
hence the desired result after using Stirling's formula, letting \(N \rightarrow \infty, \varepsilon \rightarrow 0\) then \(\eta \rightarrow 0\).
We note that the second statement (about non tagged processes) can be deduced from the first one (about tagged processes) by applying the forgetful \(\operatorname{map} \phi: \mathcal{P}(\Sigma \times \mathcal{X}) \rightarrow \mathcal{P}(\mathcal{X})\) obtained by pushing forward by \((x, \mathcal{C}) \mapsto \mathcal{C}\), and using that the specific relative entropy is affine. \(\square\)

\subsection*{13.2. LDP for empirical fields}
13.2.1. Statements and consequences on limit point processes. Let us introduce the rate function of [LS17], it is defined over the set of stationary point processes of intensity \(m\) (equipped with the topology of weak convergence) by
\[
\mathcal{I}_{\beta}^{m}(P):=\beta \int \mathbb{W}(\mathcal{C}, m) d P(\mathcal{C})+\operatorname{ent}\left[P \mid \Pi^{m}\right]
\]
where \(\Pi^{m}\) is the (law of the) Poisson process of intensity \(m\) over \(\mathbb{R}^{d}\), and ent is the specific relative entropy. In view of Lemma 12.5 and 13.1, it is a good rate function.

To minimize (13.2.1) there is a competition (depending on \(\beta\) ) between the energy term \(\mathbb{W}\) which prefers ordered configurations (remember that \(\mathbb{W}\)-minimizing configurations are expected to be crystalline in low enough dimensions, as seen in Chapter 11) and the relative entropy term which favors disorder hence configurations that are more Poissonnian. The choice of temperature scaling that we made in (1.1.5) is precisely the one for which these two competing effects are of comparable strength for fixed \(\beta\). The limiting regime where \(\theta\) of (3.2.4) is constant is treated in [PG23c] in a similar way.

Theorem 13.1 (Global Large Deviations Principle). Assume \(\mathrm{s} \in[\mathrm{d}-2, \mathrm{~d})\). Let \(\left\{\mu_{N}\right\}_{N}\) be a sequence of probability densities on \(\mathbb{R}^{\mathrm{d}}\) satisfying (4.1.1) and converging locally uniformly to \(\mu\) in a compact set \(\Sigma\) such that \(\partial \Sigma \in C^{1}, \mu\) is continuous and bounded below by a positive constant in \(\Sigma\). Assume that \(\beta\) is such that \(\mathrm{K}_{N, \beta}\left(\mu_{N}\right)\) is a convergent integral for each \(N\) large enough.

Let \(\mathfrak{P}_{N, \beta}\) be the push-forward of \(\mathbb{Q}_{N, \beta}\left(\mu_{N}\right)\) by \(X_{N} \mapsto \bar{P}_{N}\left[X_{N}\right]\) as defined in (12.1.1). Then, assuming \(\theta=\beta N^{1-\frac{\mathrm{s}}{\mathrm{d}}} \rightarrow+\infty\) as \(N \rightarrow \infty\), we have the following.
\begin{itemize}
\item[-] If \(\beta\) is independent of \(N\), the sequence \(\left\{\mathfrak{P}_{N, \beta}\right\}_{N}\) satisfies a LDP at speed \(N\) with good rate function
\[
\int_{\Sigma} \mathcal{I}_{\beta}^{\mu(x)}\left(\bar{P}^{x}\right) d x-\min \int_{\Sigma} \mathcal{I}_{\beta}^{\mu(x)}(\cdot) d x
\]
Moreover,
\end{itemize}
\[
\lim _{N \rightarrow \infty} \frac{1}{N} \log \mathrm{~K}_{N, \beta}\left(\mu_{N}\right)-\left(\frac{\beta}{2 \mathrm{~d}} \log N\right) \mathbf{1}_{\mathrm{s}=0}=-\min _{\mathcal{P}_{s, \mu}(\Sigma \times \mathcal{X})} \int_{\Sigma} \mathcal{I}_{\beta}^{\mu(x)}\left(\bar{P}^{x}\right) d x .
\]
\begin{itemize}
\item[-] If \(\beta \rightarrow 0\) as \(N \rightarrow \infty\), then \(\left\{\mathfrak{P}_{N, \beta}\right\}_{N}\) satisfies a LDP at speed \(N\) with good rate function
\[
\int_{\Sigma} \operatorname{ent}\left[\bar{P}^{x} \mid \Pi^{\mu(x)}\right] d x
\]
\item[-] If \(\beta \rightarrow \infty\) as \(N \rightarrow \infty\), then \(\left\{\mathfrak{P}_{N, \beta}\right\}_{N}\) satisfies a LDP at speed \(\beta N\) with good rate function
\[
\overline{\mathbb{W}}(\bar{P}, \mu)-\min _{\mathcal{P}_{s, \mu}(\Sigma \times \mathcal{X})} \overline{\mathbb{W}}(\bar{P}, \mu) .
\]
Moreover,
\end{itemize}
\[
\lim _{N \rightarrow \infty} \frac{1}{\beta N} \log \mathrm{~K}_{N, \beta}\left(\mu_{N}\right)-\left(\frac{1}{2 \mathrm{~d}} \log N\right) \mathbf{1}_{\mathrm{s}=0}=-\min _{\mathcal{P}_{s, \mu}(\Sigma \times \mathcal{X})} \overline{\mathbb{W}}(\bar{P}, \mu) .
\]

We next state the analogous local result in the Coulomb case (valid for point processes averaged at any scale larger than microscopic).

Theorem 13.2 (Local large deviations principle in the Coulomb case). Let \(\mathrm{s}=\mathrm{d}-2\). Assume \(\mu\) is continuous and bounded below by a positive constant in \(\Sigma\). Let \(R, \beta\) be such that \(N^{\frac{1}{\mathrm{~d}}} \gg R \gg \rho_{\beta}\) as \(N \rightarrow \infty\) and \(x_{0}^{N} \rightarrow x_{0} \in \Sigma\) satisfies \(x_{0}^{N} \in \Sigma\) and \(\operatorname{dist}\left(x_{0}^{N}, \partial \Sigma\right) \geq \bar{d}_{0}\) as in (9.2.2). Assume that \(\left\{\mu_{N}\right\}_{N}\) be a sequence of probability densities on \(\mathbb{R}^{\mathrm{d}}\) satisfying (4.1.1), bounded below by a positive constant in \(\Sigma\), and such that \(\mathrm{K}_{N, \beta}\left(\mu_{N}\right)\) is a convergent integral for each \(N\) large enough. Assume that \(\mu_{N}\) converges uniformly to \(\mu\) in \(\square_{R}\left(N^{1 / \mathrm{d}} x_{0}^{N}\right)\).

Let \(\mathfrak{P}_{N, \beta}^{x_{0}, R}\) be the push-forward of \(\mathbb{Q}_{N, \beta}\left(\mu_{N}\right)\) by \(X_{N} \mapsto P_{N}^{x_{0}^{N}, R}\left[X_{N}\right]\) defined in (12.1.2).
Then we have the following.
\begin{itemize}
\item[-] If \(\beta\) is independent of \(N\), the sequence \(\left\{\mathfrak{P}_{N, \beta}^{x_{0}, R}\right\}_{N}\) satisfies a LDP at speed \(R^{\mathrm{d}}\) with good rate function \(\mathcal{I}_{\beta}^{\mu\left(x_{0}\right)}-\min \mathcal{I}_{\beta}^{\mu\left(x_{0}\right)}\). Moreover, if \(\int_{\square_{R}} \mu_{N}^{\prime}\) is an integer, we have
\end{itemize}
\[
\lim _{N \rightarrow \infty} \frac{1}{R^{\mathrm{d}}} \log \mathrm{~K}_{\beta}\left(\mu_{N}^{\prime}, \square_{R}\right)=-\min _{P \in \mathcal{P}_{s}(\mathcal{X})} \mathcal{I}_{\beta}^{\mu\left(x_{0}\right)} .
\]
\begin{itemize}
\item[-] If \(\beta \rightarrow 0\) as \(N \rightarrow \infty\), then \(\left\{\mathfrak{P}_{N, \beta}^{x_{0}, R}\right\}_{N}\) satisfies a LDP at speed \(R^{\mathrm{d}}\) with good rate function \(\operatorname{ent}\left[P \mid \Pi^{\mu\left(x_{0}\right)}\right]\). Moreover, if \(\int_{\square_{R}} \mu_{N}^{\prime}\) is an integer, we have
\end{itemize}
\[
\lim _{N \rightarrow \infty} \frac{1}{R^{\mathrm{d}}} \log \mathrm{~K}_{\beta}\left(\mu_{N}^{\prime}, \square_{R}\right)=0 .
\]
\begin{itemize}
\item[-] If \(\beta \rightarrow \infty\) as \(N \rightarrow \infty\), then \(\left\{\mathfrak{P}_{N, \beta}^{x_{0}, R}\right\}_{N}\) satisfies a LDP at speed \(\beta R^{\mathrm{d}}\) with good rate function \(\mathbb{W}\left(\cdot, \mu\left(x_{0}\right)\right)-\min \mathbb{W}\left(\cdot, \mu\left(x_{0}\right)\right)\). Moreover, if \(\int_{\square_{R}} \mu_{N}^{\prime}\) is an integer, we have
\end{itemize}
\[
\lim _{N \rightarrow \infty} \frac{1}{\beta R^{\mathrm{d}}} \log \mathrm{~K}_{\beta}\left(\mu_{N}^{\prime}, \square_{R}\right)=-\min _{P \in \mathcal{P}_{s}(\mathcal{X})} \int \mathbb{W}\left(\mathcal{C}, \mu\left(x_{0}\right)\right) d P(\mathcal{C}) .
\]

In view of (5.2.14), applying to \(\mu_{N}=\mu_{\theta}\) and \(\mu=\mu_{V}\), with \(\Sigma=\operatorname{supp} \mu_{V}\), and using Theorem 2.2 for the local uniform convergence of \(\mu_{N}\) to \(\mu\), we obtain the following.

Corollary 13.7. Assume the hypotheses of Theorem 2.2. Assume that the equilibrium measure \(\mu_{V}\) is compactly supported in \(\Sigma\) and Hölder continuous in \(\Sigma\), where \(\partial \Sigma \in C^{1}\). Then \(\mathfrak{P}_{N, \beta}\), the push-forward of \(\mathbb{P}_{N, \beta}\) of (1.1.5) by \(X_{N} \mapsto \bar{P}_{N}\left[X_{N}\right]\), respectively \(X_{N} \mapsto P_{N}^{x_{0}, R}\left[X_{N}\right]\), satisfies the results of the corresponding theorem above.

The theorem will be proven in the Coulomb case, but the statement is also correct in the Riesz case \(\mathrm{s} \in(\mathrm{d}-2, \mathrm{~d})\). Note that a similar LDP for empirical fields is also proven in the hypersingular case \(\mathrm{s}>\mathrm{d}\) in [HLSS18]. That regime is quite different in the sense that there is no equilibrium measure and the macroscopic density optimizer is determined implicitly via a local density approximation that involves an optimization over the microscopic distribution of points - macroscopic and microscopic arrangement of points play at the same order in the energy. On the other hand, the short range nature of the interaction allows to easily get almost additivity of the energy without the need for the screening procedure.

The results above allow to assert that local point processes obtained for instance in [Tho24] must minimize \(\mathcal{I}_{\beta}\). As a corollary, we also obtain that the known point processes, Ginibre for \(\mathrm{d}=2, \mathrm{~s}=0\) and \(\beta=2\), sine- \(\beta\) for \(\mathrm{d}=1, \mathrm{~s}=0\), and Riesz- \(\beta\) obtained in [Bou23a] in the case \(\mathrm{d}=1, \mathrm{~s} \in(0,1)\) must minimize \(\mathcal{I}_{\beta}\).

Corollary 13.8 (Variational characterization of the classical point processes). The point processes sine- \(\beta\) and Ginibre minimize the corresponding \(\mathcal{I}_{\beta}^{1}\) among stationary point processes of intensity 1.

Applying to \(\mu_{N}=\mu=1\) in \(\Sigma\), comparing (13.2.2) and (13.2.3) with (9.3.5) and using (11.2.18), we find the analogue of (12.4.1) in the case with temperature, relating \(f_{\mathrm{d}}(\beta)\) of Theorem 8.3 with \(\inf \mathcal{I}_{\beta}\). This way the formulae (13.2.4)-(13.2.6) are the same as (9.3.1) except without the Lipschitz assumption on \(\mu\).

Corollary 13.9 (Variational interpretation of the pressure). For any \(\beta \in[0,+\infty)\) we have
\[
\beta f_{\mathrm{d}}(\beta)=\min _{P \in \mathcal{P}_{s}(\mathcal{X})} \mathcal{I}_{\beta}^{1}(P),
\]
and for any \(m \geq 0\),
\[
\min _{P \in \mathcal{P}_{s}(\mathcal{X})} \mathcal{I}_{\beta}^{m}(P)=\beta m^{1+\frac{\mathrm{s}}{\mathrm{~d}}} f_{\mathrm{d}}\left(\beta m^{\frac{\mathrm{s}}{\mathrm{~d}}}\right)+\left(1-\frac{\beta}{2 \mathrm{~d}} \mathbf{1}_{\mathrm{s}=0}\right) m \log m .
\]

If \(s \neq 0\) an effective temperature \(\beta m^{\frac{\mathrm{s}}{\mathrm{d}}}\) depending on the density of points appears here (as well as every time the density dependence is kept explicit).

We recall that the understanding of the function \(f_{\mathrm{d}}(\beta)\) and its smoothness is one of the keys to understanding phase transitions. Note that [KK16] proposes explicit expressions for it. We have provided here a variational interpretation for it, which offers another potential angle of analysis for it. Unfortunately, we do not know if and when minimizers of \(\mathcal{I}_{\beta}^{1}\) are unique (nonuniqueness would be another manifestation of a phase transition), as \(\mathcal{I}_{\beta}^{1}\) is not in general convex. A notable exception is the one-dimensional logarithmic case, for which uniqueness is proven in [EHL21] by a displacement convexity argument combined with screening.
13.2.2. Proof outline. We will only prove Theorem 13.1 in the Coulomb case (and then we also assume \(\mu_{V} \geq m>0\) on \(\Sigma\) for simplicity), the result is also true in the Riesz case and requires using the Riesz screening procedure of [PS17]. We refer the interested reader to [LS17]. Let us now give an idea of the steps of the proof, which are parallel to that of the minimizers case, Theorem 12.1.

From (5.1.13) and (5.2.8), we may rewrite \(\mathbb{Q}_{N, \beta}\) in blown-up scale as
\[
\mathbb{Q}_{N, \beta}\left(\mu_{N}\right)=\frac{1}{N^{N} \mathrm{~K}_{\beta}\left(\mu_{N}^{\prime}\right)} \exp \left(-\beta \mathrm{F}\left(X_{N}^{\prime}, \mu_{N}^{\prime}\right)\right) d\left(\mu_{N}^{\prime}\right)^{\otimes N}\left(X_{N}^{\prime}\right) .
\]

As usual, proving an LDP requires to prove exponential tightness (which in our case is easy thanks to the a priori bound on the number of points), prove a large deviations upper bound and a large deviations lower bound for balls, more precisely for
\[
\mathbb{Q}_{N, \beta}\left(\mu_{N}\right)\left\{X_{N}, \bar{P}_{N}\left[X_{N}\right] \in B(\bar{P}, \varepsilon)\right\} .
\]
The upper bound is quite straightforward with the results we already have at hand. Indeed, inserting (12.2.2) into (13.2.9) and combining it with the lower semi-continuity of Lemma 12.5 we find that
\[
\begin{aligned}
\mathbb{Q}_{N, \beta}\left(\mu_{N}\right) & \left\{X_{N}, \bar{P}_{N}\left[X_{N}\right] \in B(\bar{P}, \varepsilon)\right\} \\
& \leq \frac{1}{\mathrm{~K}_{\beta}\left(\mu_{N}^{\prime}\right)} \exp \left(-N\left(\beta \overline{\mathbb{W}}(\bar{P}, \mu)+o_{N, \varepsilon}(1)\right)\right) \int_{X_{N}, \bar{P}_{N}\left[X_{N}\right] \in B(\bar{P}, \varepsilon)} d\left(\mu_{N}\right)^{\otimes N}\left(X_{N}\right),
\end{aligned}
\]
and we then obtain directly in view of (13.1.5) the following upper bound
\[
\begin{aligned}
\log \mathbb{Q}_{N, \beta}\left(\mu_{N}\right) & \left\{X_{N}, \bar{P}_{N}\left[X_{N}\right] \in B(\bar{P}, \varepsilon)\right\} \\
& \leq-\log \mathrm{K}_{\beta}\left(\mu_{N}^{\prime}\right)-N \beta \overline{\mathbb{W}}(\bar{P}, \mu)-N \int_{\Sigma} \operatorname{ent}\left[\bar{P}^{x} \mid \Pi^{\mu(x)}\right] d x+N o_{N, \varepsilon}(1)
\end{aligned}
\]
We note here that we are able to apply (13.1.5) thanks to the fact that we may restrict our attention to \(\bar{P} \in \mathcal{P}_{s, \mu}(\Sigma \times \mathcal{X})\) in view of Proposition 12.2. This is the needed upper bound - the \(\log \mathrm{K}_{\beta}\left(\mu_{N}^{\prime}\right)\) term is shown later to be the minimum of the rate function. The competition between the energy and entropy terms is straightforward.

The lower bound is much more delicate. It requires producing enough configurations whose empirical field are in \(B(\bar{P}, \varepsilon)\) and whose energy is bounded above by \(\overline{\mathbb{W}}(\bar{P}, \mu)\) up to \(o(N)\). To do so, the starting point is to draw configurations at random from the law \(\mu_{N}^{\otimes N}\). By Proposition 13.2, the probability that the empirical field (12.1.1) of such configurations drawn from \(\mu_{N}^{\otimes N}\) resembles \(\bar{P}\) is like \(\exp \left(-N \int_{\Sigma} \operatorname{ent}\left[\bar{P}^{x} \mid \Pi^{\mu(x)}\right] d x\right)\), which is the desired volume estimate. But the control from above of the energy of these random configurations in terms of \(\overline{\mathbb{W}}(\bar{P}, \mu)\) is delicate for two reasons: \(\mathbb{W}\) is defined as a limit over increasing cubes, and the background density varies which requires to localize the estimates. To do so, exactly
as in the upper bound for Theorem 12.1, we partition the domain into large microscale hyperrectangles \(Q_{i}\) in which \(\mu_{N}^{\prime}\left(Q_{i}\right)\) is integer, and draw configurations in each. We then screen the configurations in each \(Q_{i}\), which allows to bound from above the energy F by the sum of the Neumann energies over \(Q_{i}\) thanks to (7.1.29). The only data that we have is that \(\bar{P}_{N}\left[X_{N}\right]\) is close to \(\bar{P}\), and we need to use this to control the energy by \(\overline{\mathbb{W}}(\bar{P}, \mu)\), this requires an upper semi-continuity property.

The screening procedure modifies the original random configuration in a boundary layer near the boundary of each \(Q_{i}\). Since that boundary has small volume, the empirical field of the configuration does not get modified much, so it remains close to \(\bar{P}\). On the other hand, modifying the configuration also modifies the volume estimate, but the relative error, which is handled by Proposition 8.2, is in the end shown to be small. A delicate task is to handle the screenability condition since not all configurations are screenable.

\subsection*{13.2.3. Main proofs.}

Proof of Theorem 13.1 in the Coulomb case. In the proof we will abbreviate \(\overline{\mathbb{W}}(\bar{P}, \mu)\) into \(\overline{\mathbb{W}}(\bar{P})\). As outlined just above we may combine (13.2.9), (12.2.2), Lemma 12.5 and (13.1.5) to obtain (13.2.10). This concludes the upper bound and we now turn to the lower bound.

Lower bound.
Step 1: Setup and partitioning. First, we note that in view of Lemma 13.6 we may reduce to the situation where \(\mu_{N} \rightarrow \mu\) uniformly in \(\Sigma\). Indeed, exponential tightness of \(\mathbb{Q}_{N, \beta}\left(\mu_{N}\right)\) is an easy consequence of the fact that the total number of points in \(\Sigma\) is bounded by \(N\).

Let \(\bar{P} \in \mathcal{P}_{s}(\Sigma \times \mathcal{X})\) be such that \(\overline{\mathbb{W}}(\bar{P})<\infty\). We may lift \(\bar{P}\) into a stationary tagged gradient electric process \(\bar{P}^{\mathrm{e}}\) as in Lemma 12.6. By stationarity of \(\bar{P}\), lifting and definition (11.2.12), we have for any \(R>0\),
\[
\overline{\mathbb{W}}(\bar{P})=\int_{\Sigma} \int \mathcal{W}(E, \mu(x)) d \bar{P}^{\mathrm{e}, x}(E) d x=\int_{\Sigma} \int \frac{1}{R^{\mathrm{d}}} \mathcal{F}^{\square_{R}}(E, \mu(x)) d \bar{P}^{\mathrm{e}, x}(E) d x
\]
Indeed, Lemma 11.9 and the stationarity imply that we can remove the \(\frac{\mathcal{C}\left(\square_{R}\right)}{R^{\mathrm{d}}}-\mu(x)\) term present in the definition of \(\mathcal{W}\).

Given \(R>1\) independent of \(N\), let us apply Lemma 5.13 and partition \(\Sigma^{\prime}:=N^{1 / \mathrm{d}} \Sigma\) so that
\[
\Sigma^{\prime}=\cup_{i \in I} Q_{i} \cup \omega
\]
where \(Q_{i}\) are hyperrectangles of size \(\in\left[R, R+C R^{1-\mathrm{d}}\right]\) included in \(\Sigma^{\prime}\) such that \(\int_{Q_{i}} \mu_{N}^{\prime}:=\overline{\mathrm{n}}_{i}\), an integer, and \(\omega\) is a remaining boundary layer such that \(|\omega| \leq o(N)\). We let
\[
\Sigma_{\mathrm{int}}^{\prime}=\cup_{i \in I} Q_{i} .
\]
We would like to replace the \(Q_{i}\) 's by translations of a fixed square. For that we may find for each \(i\) a square \(\square_{i}\) of center \(x_{i}\) and sidelength exactly \(R\) and included in \(Q_{i}\). By Lemma 5.13 the difference between \(R\) and the sidelength of \(Q_{i}\) is bounded by \(R^{1-\mathrm{d}} m^{-1}\). This way \(\left|Q_{i} \backslash \square_{i}\right|=\) \(o\left(R^{\mathrm{d}}\right)\). Also we can pick \(\square_{i}\) in such a way that for any \(\tilde{\ell} \geq C R^{1-\mathrm{d}}\) (with the same \(C\) appearing in the sidelength of \(Q_{i}\) ) we have
\[
\left\{x \in Q_{i}, \operatorname{dist}\left(x, \partial Q_{i}\right) \geq \tilde{\ell}\right\} \subset \square_{i} .
\]

For a configuration, we define its discrete average empirical field relative to the partition \(Q_{i}\) by
\[
\bar{D}_{N}\left[X_{N}\right]:=\frac{1}{\# I} \sum_{i \in I} \delta_{\left(N^{-1 / \mathrm{d}} x_{i},\left.\theta_{x_{i}} \cdot X_{N}^{\prime}\right|_{Q_{i}}\right)}
\]
where we recall the \(x_{i}\) 's are the centers of the \(\square_{i}\).
Step 2. Comparing discrete and continuous averages. Since we will need to work with the discrete averages (13.2.13) it is important to be able to show that they are close to the continuous averages.

The idea is that if one knows that a discrete average of large hypercubes is very close to some point process \(P\), then the continuous average of much smaller hypercubes is also close to \(P\) since it can be re-written using the discrete average up to a small error. More precisely for any fixed \(\delta>0\) establishing that a point process is in \(B(P, \delta)\) can be done by testing against local functions in \(\operatorname{Loc}_{k}\) (the space of functions of \(\mathcal{X}\) which are only functions of \(\mathcal{C} \cap \square_{k}\) ) for some \(k\) large enough. For \(R, N\) large enough, an overwhelming majority of all translates of \(\square_{k}\) by a point in \(\Sigma^{\prime}\) is included in one of the hypercubes \(Q_{i}\) (this follows from the definitions and the tiling).

For any such local function \(f \in \operatorname{Loc}_{k}\) we have
\[
\frac{1}{\left|\Sigma^{\prime}\right|} \int_{\Sigma^{\prime}} f\left(\theta_{x} \cdot \mathcal{C}\right) \approx \frac{1}{\# I} \sum_{i \in I} \frac{1}{R^{\mathrm{d}}} \int_{Q_{i}} f\left(\theta_{x} \cdot \mathcal{C}\right) d x
\]
which allows us to pass from the assumption that the discrete average (in the right-hand side of (13.2.14)) of a configuration is close to \(P\) to the fact that the continuous average (in the lefthand side of (13.2.14)) is close to \(P\). These considerations are easily adapted to the situation of tagged point processes. We conclude that if \(\bar{D}_{N}\left[X_{N}\right] \in B(\bar{P}, \varepsilon)\) then \(\bar{P}_{N}\left[X_{N}\right] \in B(\bar{P}, \varphi(\varepsilon))\) for some function \(\varphi(\varepsilon)\) tending to 0 as \(\varepsilon \rightarrow 0\), and vice-versa.

Step 3. Good controls for configurations near \(\bar{P}\).
Substep 3.1. Point and energy control. We will consider point configurations such that \(\bar{D}_{N}\left[X_{N}\right]\) and \(\bar{P}_{N}\left[X_{N}\right]\) are close to \(\bar{P}\), more precisely are in some ball \(B(\bar{P}, \varepsilon)\) for the weak local topology.

For that we may use Lemma 13.6 to replace \(\bar{P}\) by its restriction to \(\Sigma_{\text {int }}=N^{-1 / \mathrm{d}} \Sigma_{\text {int }}^{\prime}\), modification that we assume has been made from now on.

We first derive consequences of the fact that \(\bar{D}_{N}\left[X_{N}\right] \in B(\bar{P}, \varepsilon)\). We will use the following variant of (13.1.6) for discrete average, which follows from (13.1.6) in view of the conclusion of Step 2,
\[
\liminf _{\varepsilon \rightarrow 0} \liminf _{N \rightarrow \infty} \frac{1}{N} \log \left(\mu_{N}\right)^{\otimes N}\left(X_{N}, \bar{D}_{N}\left[X_{N}\right] \in B(\bar{P}, \varepsilon)\right) \geq-\int_{\Sigma} \operatorname{ent}\left[\bar{P}^{x} \mid \Pi^{\mu(x)}\right] d x .
\]

Secondly, the relation (11.2.19) implies that
\[
\int\left|\mathcal{C}\left(\square_{R}\right)-\mu(x) R^{\mathrm{d}}\right|^{2} d \bar{P}(\mathcal{C}) \leq C R^{2 \mathrm{~d}-2 \kappa}(1+\overline{\mathbb{W}}(\bar{P}))
\]
for some \(\kappa>0\) depending only on d . We may extend these relations to probabilities close to \(\bar{P}\). If \(\bar{D}_{N}\left[X_{N}\right] \in B(\bar{P}, \varepsilon)\), since we may test against bounded continuous local functions, approximating the indicator function of \(\square_{R}\) by continuous functions, we in particular deduce
\[
\int\left|\mathcal{C}\left(\square_{R}\right)-\mu(x) R^{\mathrm{d}}\right|^{2} d \bar{D}_{N}\left[X_{N}\right](x, \mathcal{C}) \leq C R^{2 \mathrm{~d}-2 \kappa}(1+\overline{\mathbb{W}}(\bar{P})),
\]
which means by definition (13.2.13) that
\[
\frac{1}{\# I} \sum_{i \in I}\left|\#\left\{X_{N}^{\prime} \cap \square_{i}\right\}-\mu^{\prime}\left(x_{i}\right) R^{\mathrm{d}}\right|^{2} \leq C R^{2 \mathrm{~d}-2 \kappa}(1+\overline{\mathbb{W}}(\bar{P})) .
\]
By uniform convergence of \(\mu_{N}\) to \(\mu\) and continuity of \(\mu\), we also have
\[
\left|\mu^{\prime}\left(x_{i}\right) R^{\mathrm{d}}-\overline{\mathrm{n}}_{i}\right|=\left|\mu^{\prime}\left(x_{i}\right) R^{\mathrm{d}}-\int_{Q_{i}} \mu_{N}^{\prime}\right| \leq o_{N}(1) R^{\mathrm{d}},
\]
and thus
\[
\frac{1}{\# I} \sum_{i \in I}\left|\#\left\{X_{N}^{\prime} \cap \square_{i}\right\}-\overline{\mathrm{n}}_{i}\right|^{2} \leq C R^{2 \mathrm{~d}-2 \kappa}(1+\overline{\mathbb{W}}(\bar{P}))+o_{N}(1) R^{2 \mathrm{~d}} .
\]

Thirdly, the relation (13.2.11) ensures that for any \(R>0\) we have
\[
\int \frac{1}{R^{\mathrm{d}}} \mathcal{F}^{\square_{R}}(E, \mu(x)) d \bar{P}^{\mathrm{e}}(x, E) \leq \overline{\mathbb{W}}(\bar{P})
\]
in fact we have equality. We now need upper semi-continuity (for the local topology) and boundedness to be able to replace \(\bar{P}^{\mathrm{e}}\) by \(\bar{D}_{N}\left[X_{N}\right]\) in the inequality (13.2.20).

Let \(M \geq \overline{\mathbb{W}}(\bar{P})+1\). First, we may truncate at level \(M\) and write that
\[
\int\left(\frac{1}{R^{\mathrm{d}}} \mathcal{F}^{\square_{R}}(E, \mu(x)) \wedge M\right) d \bar{P}^{\mathrm{e}}(x, E) \leq \overline{\mathbb{W}}(\bar{P})
\]
Next, we note that by definition (11.2.6), and generalizing the definition in the obvious way to open cubes, either \(\mathcal{F}^{\square_{R}}(E, m)=+\infty\) or
\[
\mathcal{F}^{\square_{R}}(E, m)=\mathcal{F}^{\square_{R}}(E, m)+r(\mathcal{C}, m)
\]
where
\[
r(\mathcal{C}, m)=-\frac{1}{2} \sum_{p \in \partial \square_{R}} \mathrm{~g}\left(\tilde{\mathrm{r}}_{p}\right)-m \sum_{p \in \partial \square_{R}} \int_{\mathbb{R}^{\mathrm{d}}} \mathrm{f}_{\tilde{\mathrm{r}}_{p}}(x-p),
\]
in particular \(\mathcal{F}^{\square_{R}}(E, m) \leq \mathcal{F}^{\square_{R}}(E, m)\). Here we have isolated in \(r\) the contribution of points that fall exactly on the boundary and which prevent the function \(\mathcal{F}^{\square}\) from being upper semi-continuous. But it is negligible: by the boundedness of \(\tilde{\mathrm{r}}_{p}\) for \(p \in \partial \square_{R}, r\) is bounded by the number of points on the boundary, and in view of Lemma 11.9 we must have that \(\int r(\mathcal{C}, \mu(x)) d \bar{P}(\mathcal{C})=O\left(R^{\mathrm{d}-\kappa}\right)\). Thus (13.2.21) can be changed into
\[
\int\left(\frac{1}{R^{\mathrm{d}}} \mathcal{F}^{\circ_{R}}(E, \mu(x)) \wedge M\right) d \bar{P}^{\mathrm{e}}(x, E) \leq \overline{\mathbb{W}}(\bar{P})+O\left(R^{-\kappa}\right) .
\]

In addition, \(\mathcal{F}^{\square_{R}}(E, m)\) coincides with the definitions of Chapter 7 (7.1.22) for gradient vector-fields, while \(\bar{P}^{\mathrm{e}}\) is concentrated on gradient vector-fields (by definition and finiteness of \(\overline{\mathbb{W}}(\bar{P}))\).

Substep 3.2. Preparing for screening. With the goal of applying the screening procedure of Definition 7.14 and Proposition 7.18, we introduce parameters \(\max \left(\beta^{-\frac{1}{\mathrm{~d}-\mathrm{s}}} \mathbf{1}_{\mathrm{s} \leq 0}, 1\right)<\) \(\ell \leq \tilde{\ell} \leq R\) such that
\[
\ell^{\mathrm{d}+1} \geq \frac{2 \mathrm{c}_{\mathrm{d}} C M R^{\mathrm{d}}}{\tilde{\ell}}
\]
for the constant \(C\) of (7.2.8). More specifically we let \(\tilde{\ell}=R^{1-\kappa}\) and \(\ell=R^{1-2 \kappa}\) with \(\kappa\) small, where \(R\) may depend on \(\beta\). We may in particular choose \(\kappa\) small enough (depending on d) such that (13.2.24) holds. In addition, making \(\kappa\) smaller if necessary, we can assume it is the same \(\kappa\) as in (13.2.19).

We will apply the screening with \(\Omega=Q_{i}\) and \(\Omega^{\prime}=\square_{i}{ }^{1}\), for that we need \(\left\{x \in Q_{i}, \operatorname{dist}\left(x, \partial Q_{i}\right) \geq\right.\) \(\tilde{\ell}\} \subset \square_{i}\) which in view of (13.2.12) is guaranteed as long as \(\tilde{\ell} \geq C R^{1-\mathrm{d}}\) which can be reduced to \(\tilde{\ell} \geq C\) and with our choice, to \(R\) being large enough.

Let us assume that \(\mathcal{F}^{\square_{R}}(E, \mu(x)) \leq M R^{\mathrm{d}}\). Since we may assume that \(E\) is a gradient, then \(E=\nabla w\) for some \(w\) which is automatically inner screenable in \(\square_{R}\) according to Definition 7.14, in particular (7.2.8) is satisfied in view of the condition (13.2.24). We deduce from the definition (7.2.9) and (13.2.23) that
\[
\int\left(\frac{1}{R^{\mathrm{d}}} \mathrm{G}_{\mathbb{R}^{\mathrm{d}}}^{\operatorname{inn}}\left(\mathcal{C}, \mu(x), \stackrel{\circ}{\square}_{R}\right) \wedge M\right) d \bar{P}(x, \mathcal{C}) \leq \overline{\mathbb{W}}(\bar{P})+O\left(R^{-\kappa}\right) .
\]
In the rest of the proof we will drop the inn superscript and \(\mathbb{R}^{\mathrm{d}}\) subscript and just write G instead of \(\mathrm{G}_{\mathbb{R}^{d}}^{\mathrm{inn}}\).

Substep 3.3. Upper semi-continuity of G. We now argue that for any \(m, \mathrm{G}\left(\cdot, m, \stackrel{\circ}{\square}_{R}\right)\) is upper semi-continuous within the class of configurations such that \(\mathrm{G}\left(\mathcal{C}, m, \stackrel{\circ}{\square}_{R}\right) \leq M R^{\mathrm{d}}\) with \(M\) as above. Let \(\mathcal{C}^{k}\) be a sequence of configurations in \(\mathbb{R}^{\mathrm{d}}\) converging to \(\mathcal{C}\) for the local topology. We may assume that, \(\mathcal{C}\) has only simple points in \(\stackrel{\circ}{\square}_{R}\) otherwise \(\operatorname{G}\left(\mathcal{C}, m, \stackrel{\circ}{\square}_{R}\right)=+\infty\) and the desired result is true. Let \(G\) be the Dirichlet Green's function of \(\square_{R}\), which is given by
\[
G(x, y)=\mathrm{g}(x-y)-\mathrm{g}\left(x-y^{*}\right)
\]
with \(y^{*}\) being a reflection of \(y\) through the boundary of \(\square_{R}\).
Let \(w\) achieve the min in the definition (7.2.9) relative to \(\stackrel{\circ}{\square}_{R}\), and let us now change notation and denote by \(p_{1}^{k}, \ldots, p_{n}^{k}\) the points of \(\mathcal{C}^{k} \cap \stackrel{\circ}{\square}_{R}\) (for \(k\) large enough, we can assume the number of points is constant independent of \(k\) ). After extraction of a subsequence, we have \(p_{i}^{k} \rightarrow p_{i} \in \square_{R}\) as \(k \rightarrow \infty\). We then wish to build a competitor for the definition of (7.2.9) of \(\mathrm{G}\left(\mathcal{C}^{k}, m, \square_{R}\right)\). Let
\[
w^{k}(x)=w_{\hat{\mathbf{r}}}(x)+\int_{\square_{R}} G(x, y) d\left(\sum_{i=1}^{n} \delta_{p_{i}^{k}}^{\left(\hat{\mathbf{r}}_{i}^{k}\right)}-\delta_{p_{i}}^{\left(\hat{\mathbf{r}}_{i}\right)}\right)(y)+\sum_{i=1}^{n} \mathrm{f}_{\hat{\mathbf{r}}_{i}^{k}}\left(\cdot-p_{i}^{k}\right) .
\]
We may check that \(-\Delta\left(w^{k}-w\right)=\mathrm{c}_{\mathrm{d}}\left(\sum_{i=1}^{n} \delta_{p_{i}^{k}}-\delta_{p_{i}}\right)\), hence \(w^{k}\) is compatible with the points \(p_{i}^{k}\) and admissible in the definition of \(\mathrm{G}\left(\mathcal{C}^{k}, m, \stackrel{\circ}{\square}_{R}\right)\) provided it is screenable. Moreover, by

\footnotetext{
\({ }^{1}\) The need to deal with \(Q_{i}\) and \(\square_{i}\) being slightly different is the reason why the screening was including the possibility for the sets \(\Omega\) and \(\Omega^{\prime}\) to be different.
}
construction, \(w_{\hat{\mathbf{r}}}^{k}=w_{\hat{\mathbf{r}}}\) on \(\partial \square_{R}\), hence integrating by parts, we find that
\[
\begin{aligned}
& \frac{1}{2 \mathrm{c}_{\mathrm{d}}} \int_{\square_{R}}\left|\nabla w_{\hat{\mathbf{r}}}^{k}\right|^{2}-\frac{1}{2 \mathrm{c}_{\mathrm{d}}} \int_{\square_{R}}\left|\nabla w_{\hat{\mathbf{r}}}\right|^{2}=\frac{1}{2} \int_{\square_{R}}\left(w_{\hat{\mathbf{r}}}^{k}-w_{\hat{\mathbf{r}}}\right)\left(\sum_{i=1}^{n} \delta_{p_{i}^{k}}^{\left(\hat{\mathbf{r}}_{i}^{k}\right)}+\delta_{p_{i}}^{\left(\hat{\mathbf{r}}_{i}\right)}+2 \sum_{j} \delta_{x_{j}}^{\left(\eta_{j}\right)}-2 m\right) \\
& \quad=\frac{1}{2} \int_{\square_{R} \times \square_{R}} G(x, y) d\left(\sum_{i=1}^{n} \delta_{p_{i}^{k}}^{\left(\hat{\mathbf{r}}_{i}^{k}\right)}-\delta_{p_{i}}^{\left(\hat{\mathbf{r}}_{i}\right)}\right)(y) d\left(\sum_{i=1}^{n} \delta_{p_{i}^{k}}^{\left(\hat{\mathbf{r}}_{i}^{k}\right)}+\delta_{p_{i}}^{\left(\hat{\mathbf{r}}_{i}\right)}+2 \sum_{j} \delta_{x_{j}}^{\left(\eta_{j}\right)}-2 m\right)(x)
\end{aligned}
\]
for some \(x_{j} \notin \stackrel{\circ}{\square}_{R}\). Expanding and using the symmetry of \(G\), we find that
\[
\begin{aligned}
\frac{1}{2 \mathrm{c}_{\mathrm{d}}} \int_{\square_{R}}\left|\nabla w_{\hat{\mathbf{r}}}^{k}\right|^{2} & -\frac{1}{2 \mathrm{c}_{\mathrm{d}}} \int_{\square_{R}}\left|\nabla w_{\hat{\mathbf{r}}}\right|^{2} \\
= & \frac{1}{2} \sum_{i=1}^{n} \int G(x, y) d \delta_{p_{i}^{k}}^{\left(\hat{\mathrm{r}}_{i}^{k}\right)}(x) d \delta_{p_{i}^{k}}^{\left(\hat{\mathrm{r}}_{i}^{k}\right)}(y)-\int G(x, y) d \delta_{p_{i}}^{\left(\hat{\mathrm{r}}_{i}\right)}(x) d \delta_{p_{i}}^{\left(\hat{\mathrm{r}}_{i}\right)}(y) \\
& \quad+\frac{1}{2} \sum_{i \neq l} \int_{\square_{R} \times \square_{R}} G(x, y) d\left(\delta_{p_{i}^{k}}^{\left(\hat{\mathrm{r}}_{i}^{k}\right)}-\delta_{p_{i}}^{\left(\hat{\mathrm{r}}_{i}\right)}\right)(y) d\left(\delta_{p_{l}^{k}}^{\left(\hat{\mathrm{r}}_{l}^{k}\right)}+\delta_{p_{l}}^{\left(\hat{\mathrm{r}}_{l}\right)}\right)(x) \\
& \quad+\int_{\square_{R} \times \square_{R}} G(x, y) d\left(\sum_{i=1}^{n} \delta_{p_{i}^{k}}^{\left(\hat{\mathrm{r}}_{i}^{k}\right)}-\delta_{p_{i}}^{\left(\hat{\mathrm{r}}_{i}\right)}\right)(y) d\left(\sum_{j} \delta_{x_{j}}^{\left(\eta_{j}\right)}-m\right)(x)
\end{aligned}
\]
Since \(p_{i}^{k} \rightarrow p_{i}\) and the points \(p_{i} \in \stackrel{\circ}{\square}_{R}\) are all distinct, \(G\) being continuous away from the diagonal and the radii \(\hat{\mathrm{r}}\) being continuous functions of the point locations, these terms all converge to 0 as long as \(p_{i}, p_{l} \in \stackrel{\circ}{\square}_{R}\). For terms involving \(p_{i}\) or \(p_{l}\) that belong to \(\partial \square_{R}\) we use (13.2.26) to write that
\[
\int G(x, y) d \delta_{p_{i}^{k}}^{\left(\hat{\mathrm{r}}_{i}^{k}\right)}(y)=\int \mathrm{g}(x-y) d \delta_{p_{i}^{k}}^{\left(\hat{\mathrm{r}}_{i}^{k}\right)}(y)-\int \mathrm{g}\left(x-y^{*}\right) d \delta_{p_{i}^{k}}^{\left(\hat{r}_{i}^{k}\right)}(y)=\mathrm{g}_{\hat{\mathrm{r}}_{i}^{k}}\left(x-p_{i}^{k}\right)-\mathrm{g}_{\hat{\mathrm{r}}_{i}^{k}}\left(x-\left(p_{i}^{k}\right)^{*}\right)
\]
which then tends to 0 uniformly as \(k \rightarrow \infty\) if \(p_{i} \in \partial \square_{R}\). We can thus conclude that
\[
\lim _{k \rightarrow \infty} \int_{\square_{R}}\left|\nabla w_{\hat{\gamma}}^{k}\right|^{2}=\int_{\square_{R}}\left|\nabla w_{\hat{\gamma}}\right|^{2}
\]
and
\[
\begin{aligned}
\limsup _{k \rightarrow \infty} \frac{1}{2 \mathrm{c}_{\mathrm{d}}} \int_{\square_{R}}\left|\nabla w_{\hat{\mathrm{r}}}^{k}\right|^{2} & -\frac{1}{2} \sum_{i=1}^{n} \mathrm{~g}\left(\hat{\mathrm{r}}_{i}^{k}\right)-m \sum_{i=1}^{n} \int \mathrm{f}_{\hat{\mathrm{r}}_{i}^{k}}\left(x-p_{i}^{k}\right) d x \\
& \leq \frac{1}{2 \mathrm{c}_{\mathrm{d}}} \int_{\square_{R}}\left|\nabla w_{\hat{\mathrm{r}}}\right|^{2}-\frac{1}{2} \sum_{p_{i} \in \square_{R}^{\circ}}^{n} \mathrm{~g}\left(\hat{\mathrm{r}}_{i}\right)-m \sum_{p_{i} \in \square_{R}^{\circ}} \int \mathrm{f}_{\hat{\mathrm{r}}_{i}}\left(x-p_{i}\right) d x \leq M R^{\mathrm{d}}
\end{aligned}
\]
since at worst when \(p_{i}^{k} \rightarrow \partial \square_{R}\) the points are not counted in the limit. It follows that \(w^{k}\) is screenable thanks to (13.2.24), so \(w^{k}\) is admissible in the definition of the minimum in (7.2.9) for \(\mathrm{G}\left(\mathcal{C}^{k}, m, \stackrel{\circ}{\square}_{R}\right)\) and thus, using that \(w\) achieves the min in the definition of \(\mathrm{G}\left(\mathcal{C}, m, \stackrel{\circ}{\square}_{R}\right)\), we conclude that
\[
\limsup _{k \rightarrow \infty} \mathrm{G}\left(\mathcal{C}^{k}, m, \stackrel{\circ}{\square}_{R}\right) \leq \mathrm{G}\left(\mathcal{C}, m, \stackrel{\circ}{\square}_{R}\right)
\]
which is the claimed upper semi-continuity.

From this, we deduce that \(\frac{1}{R^{\mathrm{d}}} \mathrm{G}\left(\cdot, \mu(x), \stackrel{\circ}{\square}_{R}\right) \wedge M\) is upper semi-continuous. Finally, we conclude from (13.2.25) and this upper semi-continuity that if \(\bar{D}_{N}\left[X_{N}\right] \in B(\bar{P}, \varepsilon)\), we have
\[
\int\left(\frac{1}{R^{\mathrm{d}}} \mathrm{G}\left(\mathcal{C}, \mu(x), \square_{R}\right) \wedge M\right) d \bar{D}_{N}\left[X_{N}\right](x, \mathcal{C}) \leq \overline{\mathbb{W}}(\bar{P})+O\left(R^{-\kappa}\right)+o_{\varepsilon}(1)
\]
or in other words, by definition (13.2.13),
\[
\frac{1}{\# I} \sum_{i \in I} \frac{1}{R^{\mathrm{d}}} \mathrm{G}\left(\left.X_{N}^{\prime}\right|_{\square_{i}}, \mu^{\prime}\left(x_{i}\right), \square_{i}\right) \wedge M \leq \overline{\mathbb{W}}(\bar{P})+O\left(R^{-\kappa}\right)+o_{\varepsilon}(1) .
\]

Step 4. Rectifying the background. We next wish to change \(\mathrm{G}\left(\left.X_{N}^{\prime}\right|_{\square_{i}}, \mu^{\prime}\left(x_{i}\right), \square_{i}\right)\) into \(\mathrm{G}\left(\left.X_{N}^{\prime}\right|_{\square_{i}}, \mu_{N}^{\prime}, \square_{i}\right)\). For that it suffices to add to \(w\) achieving the min in the definition of G (7.2.9), the function \(u\) solving
\[
\begin{cases}-\Delta u=\mathrm{c}_{\mathrm{d}, \mathrm{~s}}\left(\mu_{N}^{\prime}-\mu^{\prime}\left(x_{i}\right)\right) & \text { in } \square_{i} \\ u=0 & \text { on } \partial \square_{i} .\end{cases}
\]
By elliptic estimates, the uniform convergence of \(\mu_{N}\) to \(\mu\) and the continuity of \(\mu\), we have that
\[
\|\nabla u\|_{L^{\infty}\left(\square_{i}\right)} \leq C_{R}\left\|\mu_{N}^{\prime}-\mu^{\prime}\left(x_{i}\right)\right\|_{L^{\infty}\left(\square_{i}\right)} \leq C_{R} o_{N}(1) .
\]
By definition of G we thus find that
\[
\left|\mathrm{G}\left(\left.X_{N}^{\prime}\right|_{\square_{i}}, \mu_{N}^{\prime}, \square_{i}\right)-\mathrm{G}\left(\left.X_{N}^{\prime}\right|_{\square_{i}}, \mu^{\prime}\left(x_{i}\right), \square_{i}\right)\right| \leq C\|\nabla u\|_{L^{2}\left(\square_{i}\right)}^{2}+C\|\nabla u\|_{L^{\infty}\left(\square_{i}\right)}\left\|\nabla w_{\hat{\mathrm{r}}}\right\|_{L^{1}\left(\square_{i}\right)} .
\]
Since we using \(\mathrm{G}_{U}^{\text {inn }}\) in the case \(U=\mathbb{R}^{\mathrm{d}}\), the radii \(\hat{\mathrm{r}}\) coincide with those of (7.1.26). The relation (7.1.36) can be checked to be valid for G as well as for F, i.e. we have the control
\[
\int_{\square_{i}}\left|\nabla w_{\hat{\mathrm{r}}}\right|^{2} \leq C\left(\mathrm{G}\left(X_{N}^{\prime}, \mu^{\prime}\left(x_{i}\right), \square_{i}\right)+C_{0} \#\left\{X_{N}^{\prime} \cap \square_{i}\right\}\right) .
\]
Combining with (13.2.30), (13.2.31), (13.2.32) and (13.2.19), we thus deduce that
\[
\sum_{i \in I}\left|\mathrm{G}\left(\left.X_{N}^{\prime}\right|_{\square_{i}}, \mu_{N}^{\prime}, \square_{i}\right)-\mathrm{G}\left(\left.X_{N}^{\prime}\right|_{\square_{i}}, \mu^{\prime}\left(x_{i}\right), \square_{i}\right)\right| \leq o(N) .
\]
In view of (13.2.30) and since, in view of the tiling procedure \(\# I\) is of order \(\frac{N}{R^{\mathrm{d}}}\), we have found that
\[
\frac{1}{\# I} \sum_{i \in I} \frac{1}{R^{\mathrm{d}}} \mathrm{G}\left(\left.X_{N}^{\prime}\right|_{\square_{i}}, \mu_{N}^{\prime}, \square_{i}\right) \wedge M \leq \overline{\mathbb{W}}(\bar{P})+O\left(R^{-\kappa}\right)+o_{\varepsilon}(1)+o_{N}(1) .
\]

Step 5. Screening. We are now in a position to apply the screening procedure to such configurations drawn near \(\bar{P}\). For any \(X_{N}\) such that \(\bar{D}_{N}\left[X_{N}\right] \in B(\bar{P}, \varepsilon)\), we have all the properties described in the previous steps, and we proceed as follows. We let \(I_{1}\) be the subset of \(I\) such that \(\mathrm{G}\left(\left.X_{N}^{\prime}\right|_{\square_{i}}, \mu^{\prime}\left(x_{i}\right), \square_{i}\right) \leq M R^{\mathrm{d}}\), in particular \(\left.X_{N}^{\prime}\right|_{\square_{i}}\) is screenable, and let \(I_{2}=I \backslash I_{1}\). Moreover, (13.2.34) implies that \(\# I_{2} / \# I \leq \frac{\mathbb{W}(\bar{P})}{M}\).

If \(i \in I_{1}\), we apply Proposition 7.18 with \(\mu_{N}^{\prime}\) as the reference measure, \(\Omega=Q_{i}\) and \(\Omega^{\prime}=\Omega^{\prime \prime}=\square_{i}, \eta\) to be determined, and the \(\ell, \tilde{\ell}\) chosen above. This provides a configuration
\(Y_{\overline{\mathrm{n}}_{i}}\) in \(Q_{i}\), coinciding with the restriction of \(\left.X_{N}^{\prime}\right|_{\square_{i}}\) in some set \(\mathcal{O}_{i}\) pasted with a configuration \(Z_{\overline{\mathrm{n}}_{i}-n_{\mathcal{O}_{i}}}\) in \(\mathcal{N}_{i}=Q_{i} \backslash\left\{x, \operatorname{dist}\left(x, \mathcal{O}_{i}\right) \leq \eta\right\}\), and a positive measure \(\tilde{\mu}_{i}\) in \(\mathcal{N}_{i}\), such that
\[
\begin{aligned}
& \mathrm{F}\left(Y_{\overline{\mathrm{n}}_{i}}, \mu_{N}^{\prime}, Q_{i}\right) \\
\leq & \mathrm{G}\left(\left.X_{N}\right|_{\square_{i}}, \mu_{N}^{\prime}, \square_{i}\right)+C\left(\frac{\ell M R^{\mathrm{d}}}{\tilde{\ell}}+R^{\mathrm{d}-1} \tilde{\ell}+\mathrm{F}\left(Z_{\overline{\mathrm{n}}_{i}-n_{\mathcal{O}_{i}}}, \tilde{\mu}_{i}, \mathcal{N}_{i}\right)+\left|\overline{\mathrm{n}}_{i}-n_{i}\right|+\sum_{k, j \in J_{i}} \mathrm{~g}\left(x_{k}-z_{j}\right)\right),
\end{aligned}
\]
where \(n_{i}\) is \(\#\left\{X_{N}^{\prime} \cap \square_{i}\right\}\). We emphasize here that the sets \(\mathcal{O}_{i}\) and \(\mathcal{N}_{i}\) depend on \(\left.X_{N}^{\prime}\right|_{\square_{i}}\).
If \(i \in I_{2}\), we let \(\mathcal{O}_{i}=\varnothing, \mathcal{N}_{i}=Q_{i}\) and \(\tilde{\mu}_{i}=\left.\left(\mu_{N}^{\prime}\right)\right|_{Q_{i}}\), i.e. we delete the configuration in \(Q_{i}\) and replace it with a generic configuration \(Y_{\overline{\mathrm{n}}_{i}}^{i}=Z_{\overline{\mathrm{n}}_{i}}\). Finally, we do the same for the configuration in \(\mathbb{R}^{\mathrm{d}} \backslash \Sigma_{\text {int }}^{\prime}\) and replace it with a generic configuration of \(\overline{\mathrm{n}}_{0}:=N-\sum_{i \in I} \overline{\mathrm{n}}_{i}\) points. We simplify notation by writing \(Q_{0}=\mathbb{R}^{\mathrm{d}} \backslash \Sigma_{\text {int }}^{\prime}\).

Pasting together the configurations obtained over all the \(Q_{i}\) 's gives a configuration \(Y_{N}\) of \(N\) points in \(\mathbb{R}^{\mathrm{d}}\). The set of all configurations obtained this way when \(X_{N}\) varies in \(A:=\) \(\left\{X_{N}, \bar{D}_{N}\left[X_{N}\right] \in B(\bar{P}, \varepsilon)\right\}\) is denoted \(A^{\prime}\).

The important fact that we can check is that since \(\# I_{2}=O\left(\frac{1}{M} \# I\right)\) and the configurations are unchanged in each \(\mathcal{O}_{i}\) subset of \(Q_{i}\), whose area is \(\left|Q_{i}\right|-o\left(R^{\mathrm{d}}\right)\), the total configuration is modified in only a vanishing fraction of the volume as \(M \rightarrow \infty\) hence in view of this and of the result of Step 2, the set \(A^{\prime}\) consists of configurations whose empirical field \(\bar{P}_{N}\left[Y_{N}\right] \in B(\bar{P}, \varphi(\varepsilon))\) for \(N\) large enough and \(M\) large enough, where \(\varphi\) is some function tending to 0 as \(\varepsilon \rightarrow 0\).

Step 6. Integrating and volume estimates. We next integrate the energy inequality over the possible choices of \(Z_{\bar{n}_{i}-n_{\mathcal{O}_{i}}}\) in each \(Q_{i}\), with respect to the measure \(\left.\left(\mu_{N}^{\prime}\right)\right|_{Q_{i}}\), and then over the choices of the initial \(X_{N} \in A\) as above. This leads us to a calculation entirely similar to the proof of Proposition 8.2, in particular using the result of Lemma 8.3, we may write that, taking into account the relabellings and multiplicity,
\[
\begin{aligned}
& 13.2 .35) \quad \int_{A^{\prime}} \exp \left(-\beta \mathrm{F}\left(Y_{N}, \mu_{N}^{\prime}, \mathbb{R}^{\mathrm{d}}\right)\right) d\left(\mu_{N}^{\prime}\right)^{\otimes N}\left(Y_{N}\right) \\
& \geq \int_{X_{N} \in A} \frac{\prod_{i \in I} n_{i}!}{N!} \frac{N!}{\prod_{i \in I} \overline{\mathrm{n}}_{i}!} \exp \left(-\beta \sum_{i \in I_{1}}\left(\mathrm{G}\left(\left.X_{N}^{\prime}\right|_{\square_{i}}, \mu_{N}^{\prime}, \square_{i}\right)+C\left(\frac{M R^{\mathrm{d}} \ell}{\tilde{\ell}}+\chi(\beta) R^{\mathrm{d}-1} \tilde{\ell}+\left|\overline{\mathrm{n}}_{i}-n_{i}\right|\right)\right)\right) \\
& \times \prod_{i \in I_{1}} \frac{\overline{\mathrm{n}}_{i}!\left(n-n_{\mathcal{O}_{i}}\right)!}{n_{i}!\left(\overline{\mathrm{n}}_{i}-n_{\mathcal{O}_{i}}!\right)} \frac{\left(\overline{\mathrm{n}}_{i}-n_{\mathcal{O}_{i}}\right)^{\overline{\mathrm{n}}_{i}-n_{\mathcal{O}_{i}}}}{\mu_{N}^{\prime}\left(Q_{i} \backslash \mathcal{O}_{i}\right)^{n_{i}-n_{\mathcal{O}_{i}}}} e^{\mu_{N}^{\prime}\left(\mathcal{N}_{i}\right)-\tilde{\mu}_{i}\left(\mathcal{N}_{i}\right)-C\left(\frac{M R^{\mathrm{d}}}{\ell \tilde{\ell}}+\frac{\eta^{2}}{\ell} R^{\mathrm{d}-1}\right)-\log \frac{\tilde{\ell}}{\eta}} d\left(\mu_{N}^{\prime}\right)^{\otimes n_{i}}\left(\left.X_{N}^{\prime}\right|_{Q_{i}}\right) \\
& \times \prod_{i \in I_{2}} \frac{1}{\overline{\mathrm{n}}_{i}!} \int_{Q_{i}^{\overline{\mathrm{n}}_{i}}} \exp \left(-\beta \mathrm{F}\left(Y_{\overline{\mathrm{n}}_{i}}, \mu, Q_{i}\right)\right) d\left(\mu_{N}^{\prime}\right)^{\otimes \overline{\mathrm{n}}_{i}}\left(Y_{\overline{\mathrm{n}}_{i}}\right) \times \frac{1}{\overline{\mathrm{n}}_{0}!} \int_{Q_{0}^{\overline{\mathrm{n}}_{0}}} \exp \left(-\beta \mathrm{F}\left(Y_{\overline{\mathrm{n}}_{0}}, \mu_{N}^{\prime}, Q_{0}\right)\right) d\left(\mu_{N}^{\prime}\right)^{\otimes \overline{\mathrm{n}}_{0}}\left(Y_{\overline{\mathrm{n}}_{0}}\right) .
\end{aligned}
\]
In view of the a priori bounds (7.1.54), we can bound the last integrals, corresponding to \(i \in I_{2}\), by
\[
\prod_{i \in I_{2}} \overline{\mathrm{n}}_{i}^{\overline{\mathrm{n}}_{i}} \frac{1}{\overline{\mathrm{n}}_{i}!} \mathrm{K}_{\beta}\left(Q_{i}, \mu_{N}^{\prime}\right) \leq \exp \left(\sum_{i \in I_{2}}\left(\overline{\mathrm{n}}_{i}+C \beta \chi(\beta) R^{\mathrm{d}}\right)\right) \leq \exp \left(C(1+\beta \chi(\beta)) \frac{N}{M}\right),
\]
where we used that in view of the tiling procedure, we have \(\# I \leq C \frac{N}{R^{\mathrm{d}}}\). To control the last integral on the last line of (13.2.35), we can use again (7.1.54) to obtain
\[
\frac{1}{\overline{\mathrm{n}}_{0}!} \int_{Q_{0}^{\overline{\mathrm{n}}_{0}}} \exp \left(-\beta \mathrm{F}\left(Y_{\overline{\mathrm{n}}_{0}}, \mu_{N}^{\prime}, Q_{0}\right)\right) d\left(\mu_{N}^{\prime}\right)^{\otimes \overline{\mathrm{n}}_{0}}\left(Y_{\overline{\mathrm{n}}_{0}}\right) \leq \exp (C \beta \chi(\beta) o(N))
\]
Choosing \(\eta=\min (1, \beta) \frac{m}{4\left\|\mu_{N}\right\|_{L^{\infty}}} \tilde{\ell}\) where \(m\) is a lower bound for \(\mu_{N}\), using (13.2.19) to control \(\sum_{i}\left|\overline{\mathrm{n}}_{i}-n_{i}\right|\), (7.2.15) to control \(\mu_{N}^{\prime}\left(\mathcal{N}_{i}\right)-\tilde{\mu}_{i}\left(\mathcal{N}_{i}\right)\) and the choices \(\ell=R^{1-2 \kappa}\) and \(\tilde{\ell}=R^{1-\kappa}\), we arrive at
\[
\begin{aligned}
& (13.2 .36) \quad \int_{A^{\prime}} \exp \left(-\beta \mathrm{F}\left(Y_{N}, \mu_{N}^{\prime}, \mathbb{R}^{\mathrm{d}}\right)\right) d\left(\mu_{N}^{\prime}\right)^{\otimes N}\left(Y_{N}\right) \\
& \geq \exp \left(-C\left(\beta \chi(\beta)\left(N R^{-\kappa}+o(N)\right)+M N R^{-\kappa}+(1+\beta \chi(\beta)) \frac{N}{M}+\frac{N}{R^{\mathrm{d}}}(\log R-\log \min (1, \beta))\right)\right) \\
& \quad \times \int_{X_{N} \in A} \prod_{i \in I_{2}, i=0} \frac{n_{i}!}{\overline{\mathrm{n}}_{i}!} \prod_{i \in I_{1}} \frac{\left(n_{i}-n_{\mathcal{O}_{i}}\right)!}{\left(\overline{\mathrm{n}}_{i}-n_{\mathcal{O}_{i}}!\right)} \frac{\left(\overline{\mathrm{n}}_{i}-n_{\mathcal{O}_{i}}\right)^{\overline{\mathrm{n}}_{i}-n_{\mathcal{O}_{i}}}}{\mu_{N}^{\prime}\left(Q_{i} \backslash \mathcal{O}_{i}\right)^{n_{i}-n_{\mathcal{O}_{i}}}} \\
& \quad \exp \left(-\beta \sum_{i \in I_{1}} \mathrm{G}\left(\left.X_{N}^{\prime}\right|_{\square_{i}}, \mu_{N}^{\prime}\left(x_{i}\right), \square_{i}\right)\right) d\left(\mu_{N}^{\prime}\right)^{\otimes N}\left(X_{N}^{\prime}\right) .
\end{aligned}
\]
First, for the contribution of the indices in \(I_{2}\) and \(i=0\), we may write that \(\left.\log \frac{n_{i}!}{\overline{\mathrm{n}}_{i}!} \leq C \right\rvert\, \overline{\mathrm{n}}_{i}-\) \(n_{i} \mid \log R\) and use (13.2.19) to control this by \(N o_{R}(1)\).

Second, for the contribution of the indices in \(I_{1}\), by Stirling's formula, denoting as in the proof of Proposition 8.2, \(\alpha_{i}=\tilde{\mu}_{i}\left(\mathcal{N}_{i}\right), \alpha_{i}^{\prime}=\mu_{N}^{\prime}\left(Q_{i} \backslash \mathcal{O}_{i}\right)\) and using that by (7.2.15)
\[
\left|\frac{\alpha_{i}^{\prime}}{\alpha_{i}}-1\right| \leq C\left(\frac{1}{\tilde{\ell}}+\frac{M R}{\tilde{\ell}^{2}}\right) \leq C M R^{-\kappa}, \quad \frac{1}{C} R^{\mathrm{d}-\kappa} \leq \frac{1}{C} \tilde{\ell} R^{\mathrm{d}-1} \leq \alpha_{i} \leq C \tilde{\ell} R^{\mathrm{d}-1} \leq C R^{\mathrm{d}-\kappa}
\]
and \(\alpha_{i}+n_{i}-\overline{\mathrm{n}}_{i}=n_{i}-n_{\mathcal{O}_{i}} \geq 0\), we have
\[
\begin{aligned}
& \log \prod_{i \in I_{1}} \frac{\left(n_{i}-n_{\mathcal{O}_{i}}\right)!}{\left(\overline{\mathrm{n}}_{i}-n_{\mathcal{O}_{i}}\right)!} \frac{\left(\overline{\mathrm{n}}_{i}-n_{\mathcal{O}_{i}}\right)^{\overline{\mathrm{n}}_{i}-n_{\mathcal{O}_{i}}}}{\mu_{N}^{\prime}\left(Q_{i} \backslash \mathcal{O}_{i}\right)^{n_{i}-n_{\mathcal{O}_{i}}}} \\
& =\sum_{i \in I_{1}}\left(\overline{\mathrm{n}}_{i}-n_{i}\right)+\left(n_{i}-n_{\mathcal{O}_{i}}\right) \log \left(n-n_{\mathcal{O}_{i}}\right)-\left(n_{i}-n_{\mathcal{O}_{i}}\right) \log \alpha_{i}^{\prime} \\
& +\frac{1}{2} \log \left(n_{i}-n_{\mathcal{O}_{i}}\right)-\frac{1}{2} \log \left(\overline{\mathrm{n}}_{i}-n_{\mathcal{O}_{i}}\right)+O(1) \\
& =\sum_{i \in I_{1}}\left(\overline{\mathrm{n}}_{i}-n_{i}\right)+\left(\alpha_{i}+n_{i}-\overline{\mathrm{n}}_{i}+\frac{1}{2}\right) \log \left(1+\frac{n_{i}-\overline{\mathrm{n}}_{i}}{\alpha_{i}}\right)+\left(\alpha_{i}+n_{i}-\overline{\mathrm{n}}_{i}\right) \log \frac{\alpha_{i}}{\alpha_{i}^{\prime}}+O(1) .
\end{aligned}
\]

We next use (13.2.37) and the convexity of the function \(x \log x\), then (13.2.19) and \(\# I \leq C \frac{N}{R^{\mathrm{d}}}\), to obtain
\[
\begin{aligned}
& \log \prod_{i \in I_{1}} \frac{\left(n_{i}-n_{\mathcal{O}_{i}}\right)!}{\left(\overline{\mathrm{n}}_{i}-n_{\mathcal{O}_{i}}!\right)} \frac{\left(\overline{\mathrm{n}}_{i}-n_{\mathcal{O}_{i}}\right)^{\overline{\mathrm{n}}_{i}-n_{\mathcal{O}_{i}}}}{\mu_{N}^{\prime}\left(Q_{i} \backslash \mathcal{O}_{i}\right)^{n_{i}-n_{\mathcal{O}_{i}}}} \\
& \quad \geq-C\left(\sum_{i \in I_{1}}\left|\overline{\mathrm{n}}_{i}-n_{i}\right|+R^{\mathrm{d}-\kappa} \sum_{i \in I_{1}}\left(1+\frac{n_{i}-\overline{\mathrm{n}}_{i}}{\alpha_{i}}\right) \log \left(\frac{1}{\# I_{1}} \sum_{i \in I_{1}}\left(1+\frac{n_{i}-\overline{\mathrm{n}}_{i}}{\alpha_{i}}\right)\right)\right. \\
& \left.\quad+\sum_{i \in I_{1}}\left(R^{\mathrm{d}-\kappa}+\left|n_{i}-\overline{\mathrm{n}}_{i}\right|\right) M R^{-\kappa}\right) \\
& \quad \geq-C N(1+M) R^{-\kappa}-o(N)-\frac{\sum_{i \in I_{1}}\left|\overline{\mathrm{n}}_{i}-n_{i}\right|^{2}}{R^{\mathrm{d}-\kappa}} \geq-C N M R^{-\kappa}-o(N)
\end{aligned}
\]
for some \(C\) that depends on \(\bar{P}\). Inserting into (13.2.36), and recalling that for configurations in \(A^{\prime}\), the continuous empirical field is close to \(\bar{P}\), we obtain that for \(N\) large enough, after absorbing some terms,
\[
\begin{aligned}
& \int_{Y_{N}, \bar{P}_{N}\left[Y_{N}\right] \in B(\bar{P}, \varphi(\varepsilon))} \exp \left(-\beta \mathrm{F}\left(Y_{N}, \mu_{N}^{\prime}, \mathbb{R}^{\mathrm{d}}\right)\right) d\left(\mu_{N}^{\prime}\right)^{\otimes N}\left(Y_{N}\right) \\
\geq & \exp \left(-C\left(\beta \chi(\beta) N R^{-\kappa}+M N R^{-\kappa}+(1+\beta \chi(\beta)) \frac{N}{M}-\frac{N}{R^{\mathrm{d}}} \log \min (1, \beta)\right)\right) \\
& \quad \times \int_{X_{N} \in A} \exp \left(-\beta \sum_{i \in I_{1}} \mathrm{G}\left(\left.X_{N}^{\prime}\right|_{\square_{i}}, \mu_{N}^{\prime}\left(x_{i}\right), \square_{i}\right)\right) d\left(\mu_{N}^{\prime}\right)^{\otimes N}\left(X_{N}^{\prime}\right) .
\end{aligned}
\]
Combining with (13.2.34) and using that \(\# I R^{\mathrm{d}}=N(1+o(1))\) because the \(Q_{i}\) 's are almost hypercubes, we are led to
\[
\begin{aligned}
& (13.2 .39) \int_{Y_{N}, \bar{P}_{N}\left[Y_{N}\right] \in B(\bar{P}, \varphi(\varepsilon))} \exp \left(-\beta \mathrm{F}\left(Y_{N}, \mu_{N}^{\prime}, \mathbb{R}^{\mathrm{d}}\right)\right) d\left(\mu_{N}^{\prime}\right)^{\otimes N}\left(Y_{N}\right) \\
& \geq \exp \left(-\beta N\left(\overline{\mathbb{W}}(\bar{P})+o_{\varepsilon}(1)\right)-C\left((\beta \chi(\beta)+M) N R^{-\kappa}+(\beta \chi(\beta)+1) \frac{N}{M}-\frac{N}{R^{\mathrm{d}}} \log \min (1, \beta)\right)\right) \\
& \times \int_{A} d\left(\mu_{N}^{\prime}\right)^{\otimes N}\left(X_{N}^{\prime}\right)
\end{aligned}
\]

Step 7. Conclusion by large deviations estimate. Recalling that \(A=\left\{X_{N}, \bar{D}_{N}\left[X_{N}\right] \in\right.\) \(B(\bar{P}, \varepsilon)\}\) and combining (13.2.15) with (13.2.39), we obtain
\[
\begin{aligned}
& \frac{1}{N} \log \left(\frac{1}{N^{N}} \int_{Y_{N}, \bar{P}_{N}\left[Y_{N}\right] \in B(\bar{P}, \varphi(\varepsilon))} \exp \left(-\beta \mathrm{F}\left(Y_{N}, \mu_{N}^{\prime}, \mathbb{R}^{\mathrm{d}}\right)\right) d\left(\mu_{N}^{\prime}\right)^{\otimes N}\left(Y_{N}\right)\right) \\
& \quad \geq-\beta \overline{\mathbb{W}}(\bar{P})-\int_{\Sigma} \operatorname{ent}\left[\bar{P}^{x}, \Pi^{\mu(x)}\right] d x+o_{\varepsilon}(1) \\
& \quad-C\left((\beta \chi(\beta)+M) R^{-\kappa}+(\beta \chi(\beta)+1) \frac{1}{M}-R^{-\mathrm{d}} \log \min (1, \beta)\right)
\end{aligned}
\]
thus in view of (13.2.9), we have obtained
\[
\begin{aligned}
& \frac{1}{N} \log \mathbb{Q}_{N, \beta}\left(\mu_{N}\right)\left\{Y_{N}, \bar{P}_{N}\left[Y_{N}\right] \in B(\bar{P}, \varphi(\varepsilon))\right\} \\
& \quad \geq-\frac{1}{N} \log \mathrm{~K}_{\beta}\left(\mu_{N}^{\prime}\right)-\beta \overline{\mathbb{W}}(\bar{P})-\int_{\Sigma} \operatorname{ent}\left[\bar{P}^{x} \mid \Pi^{\mu(x)}\right] d x \\
& \quad+o_{\varepsilon}(1)-C\left((\beta \chi(\beta)+M) R^{-\kappa}+(\beta \chi(\beta)+1) \frac{1}{M}-R^{-\mathrm{d}} \log \min (1, \beta)\right)
\end{aligned}
\]

Conclusion. Combining this lower bound with the upper bound (13.2.10), letting \(N \rightarrow\) \(\infty\), then \(\varepsilon \rightarrow 0\), then \(R \rightarrow \infty\), and \(M \rightarrow \infty\), we then obtain, if \(\beta\) is independent of \(N\),
\[
\begin{aligned}
& -\beta \overline{\mathbb{W}}(\bar{P})-\int_{\Sigma} \operatorname{ent}\left[\bar{P}^{x} \mid \Pi^{\mu_{V}(x)}\right] d x \\
\leq & \lim _{\varepsilon \rightarrow 0} \liminf _{N \rightarrow \infty}\left(\frac{1}{N} \log \mathbb{Q}_{N, \beta}\left(\mu_{N}\right)\left\{X_{N}, \bar{P}_{N}\left[X_{N}\right] \in B(\bar{P}, \varepsilon)\right\}+\frac{1}{N} \log \mathrm{~K}_{\beta}\left(\mu_{N}^{\prime}\right)\right) \\
\leq & \lim _{\varepsilon \rightarrow 0} \limsup _{N \rightarrow \infty}\left(\frac{1}{N} \log \mathbb{Q}_{N, \beta}\left(\mu_{N}\right)\left\{X_{N}, \bar{P}_{N}\left[X_{N}\right] \in B(\bar{P}, \varepsilon)\right\}+\frac{1}{N} \log \mathrm{~K}_{\beta}\left(\mu_{N}^{\prime}\right)\right) \\
& \leq-\beta \overline{\mathbb{W}}(\bar{P})-\int_{\Sigma} \operatorname{ent}\left[\bar{P}^{x} \mid \Pi^{\mu(x)}\right] d x .
\end{aligned}
\]
If \(\beta \rightarrow 0\) as \(N \rightarrow \infty\) we need to take \(R\) to be \(\beta\)-dependent in such a way that \(R^{1-\kappa} \geq\) \(\beta^{-\frac{1}{\mathrm{~d}-\mathrm{s}}} \mathbf{1}_{\mathrm{s} \leq 0}\). Since \(\beta \chi(\beta)\) tends to 0 faster than \(\beta^{1 / 2}|\log \beta|\) by (5.2.27), choosing \(R=\beta^{-1}\) for instance ensures all error terms tend to 0 as soon as \(\kappa<\frac{1}{2}\). We then obtain, after letting \(N \rightarrow \infty\) then \(\varepsilon \rightarrow 0\) and \(M \rightarrow \infty\),
\[
\begin{aligned}
& -\int_{\Sigma} \operatorname{ent}\left[\bar{P}^{x}, \Pi^{\mu(x)}\right] d x \\
\leq & \lim _{\varepsilon \rightarrow 0} \liminf _{N \rightarrow \infty}\left(\frac{1}{N} \log \mathbb{Q}_{N, \beta}\left(\mu_{N}\right)\left\{X_{N}, \bar{P}_{N}\left[X_{N}\right] \in B(\bar{P}, \varepsilon)\right\}\right. \\
\leq & \lim _{\varepsilon \rightarrow 0} \limsup _{N \rightarrow \infty}\left(\frac{1}{N} \log \mathrm{~K}_{\beta}\left(\mu_{N}^{\prime}\right)\right) \\
& \leq-\int_{\Sigma} \operatorname{ent}\left[\bar{P}^{x} \mid \Pi^{\mu(x)}\right] d x .
\end{aligned}
\]
If \(\beta \rightarrow \infty\), we obtain instead
\[
\begin{aligned}
& -\overline{\mathbb{W}}(\bar{P}) \leq \lim _{\varepsilon \rightarrow 0} \liminf _{N \rightarrow \infty}\left(\frac{1}{N \beta} \log \mathbb{Q}_{N, \beta}\left(\mu_{N}\right)\left\{X_{N}, \bar{P}_{N}\left[X_{N}\right] \in B(\bar{P}, \varepsilon)\right\}+\frac{1}{N \beta} \log \mathrm{~K}_{\beta}\left(\mu_{N}^{\prime}\right)\right) \\
\leq & \lim _{\varepsilon \rightarrow 0} \limsup _{N \rightarrow \infty}\left(\frac{1}{N \beta} \log \mathbb{Q}_{N, \beta}\left(\mu_{N}\right)\left\{X_{N}, \bar{P}_{N}\left[X_{N}\right] \in B(\bar{P}, \varepsilon)\right\}+\frac{1}{N \beta} \log \mathrm{~K}_{\beta}\left(\mu_{N}^{\prime}\right)\right) \leq-\overline{\mathbb{W}}(\bar{P}) .
\end{aligned}
\]

Exponential tightness of \(\mathbb{Q}_{N, \beta}\left(\mu_{N}\right)\) is an easy consequence of the fact that the total number of points in \(\Sigma\) is bounded by \(N\). As explained in Corollary 3.12 and using the result of Step 2,
it allows to upgrade these results into results about arbitrary sets \(A \in \mathcal{P}_{s}(\Sigma \times \mathcal{X})\) :
\[
\begin{aligned}
- & \inf _{\stackrel{\circ}{A}}\left(\beta \overline{\mathbb{W}}(\bar{P})+\int_{\Sigma} \operatorname{ent}\left[\bar{P}^{x}, \Pi^{\mu(x)}\right] d x\right) \\
\leq & \liminf _{N \rightarrow \infty}\left(\frac{1}{N} \log \mathbb{Q}_{N, \beta}\left(\mu_{N}\right)\left\{X_{N}, \bar{P}_{N}\left[X_{N}\right] \in A\right\}+\frac{1}{N} \log \mathrm{~K}_{\beta}\left(\mu_{N}^{\prime}\right)\right) \\
\leq & \limsup _{N \rightarrow \infty}\left(\frac{1}{N} \log \mathbb{Q}_{N, \beta}\left(\mu_{N}\right)\left\{X_{N}, \bar{P}_{N}\left[X_{N}\right] \in A\right\}+\frac{1}{N} \log \mathrm{~K}_{\beta}\left(\mu_{N}^{\prime}\right)\right) \\
& \leq \inf _{\bar{A} \cap \mathcal{P}_{s, \mu}(\Sigma \times \mathcal{X})}\left(\beta \overline{\mathbb{W}}(\bar{P})+\int_{\Sigma} \operatorname{ent}\left[\bar{P}^{x} \mid \Pi^{\mu(x)}\right] d x\right)
\end{aligned}
\]
and respectively the same for the other regimes. Applying to \(A\) equals to the whole space, and using (5.2.12) we obtain (13.2.2) in the regime of fixed \(\beta\), or
\[
\lim _{N \rightarrow \infty} \frac{1}{N} \log \mathrm{~K}_{N, \beta}\left(\mu_{N}\right)+\left(\frac{1}{2 \mathrm{~d}} \log N\right) \mathbf{1}_{\mathrm{s}=0}=0
\]
in the regime \(\beta \rightarrow 0\) (which we already knew), resp. (13.2.3) if \(\beta \rightarrow \infty\).
Inserting into the above relations, we have obtained the full LDP results. Note that the "goodness" of the rate functions is a consequence of Corollary 12.5 and Lemma 13.1. \(\square\)

Proof of Theorem 13.2. Let us consider \(P\) a stationary probability measure on infinite point configurations with intensity \(\mu\left(x_{0}\right)\), and \(B(P, \varepsilon)\) a ball for some distance that metrizes the weak topology. We focus on proving upper and lower bounds on \(\log \mathfrak{P}_{N, \beta}^{x_{0}, R}(B(P, \varepsilon))\). For simplicity, let us denote \(\square_{R}\) for \(\square_{R}\left(N^{1 / \mathrm{d}} x_{0}^{N}\right)\).

