To apply the framework of Section 1.3 we need to check the coercivity and \(\Gamma\)-liminf properties of \(f_{\varepsilon}(u, A)=\int e_{\varepsilon}(u, A) \chi\) for a cut-off function \(\chi\) as in the example of Section 1.3. But the framework also requires that \(f_{\varepsilon}\) be nonnegative (or bounded below by a constant will do) but this is obviously not the case, and one of the major difficulties of our analysis consists in getting around this problem. This part of the analysis was carried out in our companion paper [SS3], where we introduced a method that consists in displacing the negative part of \(e_{\varepsilon}\) so as to absorb it into the positive part and to obtain a density bounded below, called \(g_{\varepsilon}\). We
show there that \(e_{\varepsilon}\) can be replaced by \(g_{\varepsilon} \geq-C\) with making only a small error (in average at the small scale). Note that since we are dealing with cancelling leading order terms, we need very precise estimates of the free-energy \(f_{\varepsilon}\), in fact we need to make errors which are at most \(o(1)\) per vortex (the total acceptable error is \(o(N)\) ). Hence in [SS3] we need refined estimates in the "ball construction methods" which are devised to obtain general lower bounds for the energy of the vortices even when their number is unbounded. We also show in [SS3] the crucial fact that \(g_{\varepsilon}\) controls the number of vortices.

Returning to the question of proving the coercivity of \(f_{\varepsilon}\), we may now heuristically replace \(e_{\varepsilon}\) by \(g_{\varepsilon}\), and the coercivity requires proving 1.15 which in our case becomes
\[
\forall R>0, \limsup _{\varepsilon \rightarrow 0} \int g_{\varepsilon}\left(\chi * \mathbf{1}_{B_{R}}\right)<\infty \Longrightarrow\left(u_{\varepsilon}, A_{\varepsilon}\right) \text { compact. }
\]
This is satisfied thanks to the fact that \(g_{\varepsilon}\) controls the number of vortices, in other words we have roughly
\[
\forall R>0, \limsup _{\varepsilon \rightarrow 0} \int g_{\varepsilon}\left(\chi * \mathbf{1}_{B_{R}}\right)<\infty \Longrightarrow \sum_{a_{i} \in B_{R}}\left|d_{i}\right| \leq C_{R} .
\]
To prove the \(\Gamma\)-liminf relation on \(f_{\varepsilon}\), we may reduce to that setting, i.e. that where the number of vortices is bounded independently of \(\varepsilon\) on the compact support of \(\chi\). In that setting, it is now standard to retrieve very precise estimates for the Ginzburg-Landau energy, using an analysis of the type of [BBH]. This way, we obtain the precise \(\Gamma\)-liminf for \(f_{\varepsilon}\) and can show it can be expressed as a function of \(j\) (limit of \(j\left(u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}\right)\) and is equal (up to a constant) to \(f(j)=W(j, \chi)\). But then, using the definition (1.20), the "cell-energy" is
\[
f^{*}(j)=\lim _{R \rightarrow+\infty} \int_{\mathbf{U}_{R}} W(j(\lambda+\cdot), \chi) d \lambda .
\]
One may immediately check, using Fubini, that this is equal to \(\lim _{R \rightarrow+\infty} \frac{1}{\left|\mathbf{U}_{R}\right|} W\left(j, \chi * \mathbf{1}_{\mathbf{U}_{R}}\right)\), which is in turn clearly equal to \(W_{U}(j)\) (cf. (1.8) and the first item in Theorem 1). Combining all these elements, the result of Theorem 3 yields
\[
\liminf _{\varepsilon \rightarrow 0} f_{\omega_{\varepsilon}^{\prime}} \frac{1}{2}\left|\nabla_{A_{\varepsilon}^{\prime}} u_{\varepsilon}^{\prime}\right|^{2}+h_{\mathrm{ex}}\left|\operatorname{curl} A_{\varepsilon}^{\prime}-m \mathbf{1}_{\omega_{\varepsilon}^{\prime}}\right|^{+} \frac{\left(1-\left|u_{\varepsilon}^{\prime}\right|^{2}\right)^{2}}{2 \varepsilon^{2}}-\int \zeta^{\prime} d \mu\left(u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}\right) \geq \int W(j) d P(j)
\]
which is essentially the desired lower bound.
The rigorous proof of this is detailed in Section 6.

\subsection*{1.11 Plan of the paper}

The paper contains two parts. The first part is completely independent of the Ginzburg-Landau energy and can thus be read independently. It starts in Section 2 with the proof of Theorem 3. In Section 3, we prove Theorem 2 i.e. that \(W\) is minimized among lattice configurations by the triangular lattice. In Section 4, we study \(W\) more generally, and prove Theorem 1.

The second part is about the application of the tools of the first part to the Ginzburg-Landau energy and the derivation of \(W\) as its \(\Gamma\)-limit. In Section 5, we prove the new energy-splitting formula, in the same section we recall or prove some results on the splitting function that will be needed in the sequel and we also derive simple a priori bounds for energy-minimizers. In Section 6, we show how to apply the abstract framework of Section 1.3 in the
specific case of the Ginzburg-Landau energy, and this way we obtain the main energy lower bound, and prove Theorems 4 and 5 assuming the upper bound, which is proven in Section 7. This requires the improved lower bounds for the energy of vortices borrowed from [SS3]. In Section 7, we prove the matching upper bound for the energy via an explicit construction, using the periodic minimizing sequence found in Theorem 1.

In the Appendix, we prove some additional qualitative results on the solutions to the obstacle problem which can be of independent interest, in particular estimates when the size of the coincidence set is small, which are needed in the regime \(h_{\mathrm{ex}}-H_{c_{1}} \ll|\log \varepsilon|\).

Acknowledgements: We would like to thank warmly S.R.S. Varadhan for his suggestion to use the ergodic theorem. Many thanks also to our colleagues A. Venkatesh, C.S. Guntürk, L. Caffarelli, A. Chambert-Loir, N. Fournier, L. Mazet, M. Traizet and E. Lesigne for providing information and/or help on various steps. We also thank the referee, as well as our students and post-docs H. Ben Moussa, D. Goldman and A. Contreras, for their careful and critical reading. This work would also not have been possible without several invitations of E.S to New York University and S.S to Paris XII. We thank these two institutions, and acknowledge the financial support of the National Science Foundation, an EURYI award (SS), and the Institut Universitaire de France (ES).

\section*{Part I \\ The renormalized energy}

\section*{2 Proof of Theorem 3}

Before giving the proof of the theorem, we state a preliminary lemma.
Lemma 2.1. (E. Lesigne) Assume \(P_{n}\) are Borel probability measures on a Polish metric space \(X\) and that for any \(\delta>0\) there exists \(\left\{K_{n}\right\}_{n}\) such that \(P_{n}\left(K_{n}\right) \geq 1-\delta\) for every \(n\) and such that if \(\left\{x_{n}\right\}_{n}\) satisfies for every \(n\) that \(x_{n} \in K_{n}\), then any subsequence of \(\left\{x_{n}\right\}_{n}\) admits a convergent subsequence (note that we do not assume \(K_{n}\) to be compact).

Then \(\left\{P_{n}\right\}_{n}\) admits a subsequence which converges tightly, i.e. converges weakly to a probability measure \(P\).

Proof. From Prohorov's Theorem, it suffices to show that the sequence of measures is tight. As a finite Borel measure on a Polish space, the measure \(P_{n}\) is regular [Co], thus there is a compact subset \(K_{n}^{\prime} \subset K_{n}\) such that \(P_{n}\left(K_{n}^{\prime}\right) \geq 1-2 \delta\). Then, letting
\[
K=\overline{\bigcup_{n} K_{n}^{\prime}},
\]
we have \(P_{n}(K) \geq 1-2 \delta\) for every \(n\) and the assumption made on \(\left\{K_{n}\right\}_{n}\) implies that \(K\) is compact. Indeed, a sequence in \(K\) is either included in a finite union of the compact sets \(K_{n}\) (then is compact) or has a subsequence which can be relabelled \(\left(x_{n}\right)\) and satisfied \(x_{n}^{\prime} \in K_{n}^{\prime}\) along a subsequence \(n^{\prime}\), hence compact by assumption. Therefore \(\left\{P_{n}\right\}_{n}\) is tight. \(\square\)

We now start proving the theorem. First we choose a sequence \(\left\{\varepsilon_{n}\right\}_{n}\) tending to 0 such that
\[
\lim _{n \rightarrow+\infty} F_{\varepsilon_{n}}\left(u_{\varepsilon_{n}}\right)=\liminf _{\varepsilon \rightarrow 0} F_{\varepsilon}\left(u_{\varepsilon}\right) .
\]

In this proof, \(\varepsilon\) will always be assumed to belong to this sequence, and \(\lim _{\varepsilon \rightarrow 0}\) will mean the limit along this sequence.

Recall that \(P_{\varepsilon}\) is the image of the normalized Lebesgue measure restricted to \(\omega_{\varepsilon}\) under the map \(\lambda \mapsto \theta_{\lambda} u_{\varepsilon}\). In particular for any positive measurable function \(\Phi\) on \(X\)
\[
\int \Phi(u) d P_{\varepsilon}(u)=\int_{\omega_{\varepsilon}} \Phi\left(\theta_{\lambda} u_{\varepsilon}\right) d \lambda
\]
Step 1: \(\left\{P_{\varepsilon}\right\}_{\varepsilon}\) is tight. Letting \(\omega_{\varepsilon, R}=\left\{x \in \omega_{\varepsilon} \mid \operatorname{dist}\left(x, \partial \omega_{\varepsilon}\right)>R\right\}\) we have
\[
\begin{aligned}
\int_{\omega_{\varepsilon, R}} \int_{B_{R}} f_{\varepsilon}\left(\theta_{\lambda+\mu} u_{\varepsilon}\right) d \lambda d \mu & =\iint_{\mathbb{R}^{2} \times \mathbb{R}^{2}} \mathbf{1}_{\omega_{\varepsilon, R}}(\lambda) \mathbf{1}_{B_{R}}(\mu) f_{\varepsilon}\left(\theta_{\lambda+\mu} u_{\varepsilon}\right) d \lambda d \mu \\
& =\int_{\mathbb{R}^{2}} \mathbf{1}_{\omega_{\varepsilon, R}} * \mathbf{1}_{B_{R}}(\lambda) f_{\varepsilon}\left(\theta_{\lambda} u_{\varepsilon}\right) d \lambda \\
& \leq\left|B_{R}\right| \int_{\omega_{\varepsilon}} f_{\varepsilon}\left(\theta_{\lambda} u_{\varepsilon}\right) d \lambda \leq C\left|B_{R}\right|\left|\omega_{\varepsilon}\right|
\end{aligned}
\]
Let us denote \(Y_{\varepsilon, R}\) the image of \(\omega_{\varepsilon, R}\) by \(\lambda \mapsto \theta_{\lambda} u_{\varepsilon}\), and
\[
X_{R, K}^{\varepsilon}=\left\{u \in X \mid \int_{B_{R}} f_{\varepsilon}\left(\theta_{\lambda} u\right) d \lambda>K\right\} .
\]
The left-hand side in (2.2) is larger than \(K\left|B_{R}\right|\left|\omega_{\varepsilon}\right| P_{\varepsilon}\left(X_{R, K}^{\varepsilon} \cap Y_{\varepsilon, R}\right)\). In addition \(P_{\varepsilon}\left(X_{R, K}^{\varepsilon}\right) \geq\) \(P_{\varepsilon}\left(X_{R, K}^{\varepsilon} \cap Y_{\varepsilon, R}\right)-P_{\varepsilon}\left(Y_{\varepsilon, R}^{c}\right) \geq P_{\varepsilon}\left(X_{R, K}^{\varepsilon} \cap Y_{\varepsilon, R}\right)-\frac{\left|\omega_{\varepsilon}\right| \omega_{\varepsilon, R} \mid}{\left|\omega_{\varepsilon}\right|}\), so we deduce from (2.2) that
\[
P_{\varepsilon}\left(X_{R, K}^{\varepsilon}\right) \leq \frac{C}{K}+\frac{\left|\omega_{\varepsilon}\right| \omega_{\varepsilon, R} \mid}{\left|\omega_{\varepsilon}\right|} .
\]
From (1.14) and for any \(\delta>0\), there exists a subsequence \(\left\{\varepsilon_{n}\right\}_{n}\) such that
\[
\frac{\left|\omega_{\varepsilon_{n}}\right| \omega_{\varepsilon_{n}, R} \mid}{\left|\omega_{\varepsilon_{n}}\right|}<\delta 2^{-n}
\]
and then
\[
P_{\varepsilon_{n}}\left(\cup_{k=1}^{n} X_{k, 2^{k} / \delta}^{\varepsilon_{n}}\right) \leq C \delta .
\]
Now we have that the hypotheses of Lemma 2.1 are satisfied. Indeed, letting \(K_{n}\) be the complement of \(\cup_{k=1}^{n} X_{k, 2^{k} / \delta}^{\varepsilon_{n}}\), we have \(P_{\varepsilon_{n}}\left(K_{n}\right) \geq 1-C \delta\). Moreover, if \(u_{n} \in K_{n}\) for every \(n\) then \(\forall R>0, \forall n>R\) we have \(u_{n} \notin X_{R, 2^{R} / \delta}^{\varepsilon_{n}}\), i.e.
\[
f_{B_{R}} f_{\varepsilon_{n}}\left(\theta_{\lambda} u_{n}\right) d \lambda \leq \frac{2^{R}}{\delta} .
\]
Then, from the coercivity assumption, a subsequence of \(\left\{u_{n}\right\}\) converges.
Applying Lemma 2.1 we can conclude that \(\left\{P_{\varepsilon_{n}}\right\}\) is tight and then that a subsequence converges weakly to a probability measure \(P\). \(\square\)

Step 2: \(P\) is \(\theta\)-invariant. Let \(\Phi\) be bounded continuous on \(X\). Then from the definition of \(P_{\varepsilon}\),
\[
\int \Phi(u) d P(u)=\lim _{\varepsilon \rightarrow 0} \int \Phi(u) d P_{\varepsilon}(u)=\lim _{\varepsilon \rightarrow 0} \int_{\omega_{\varepsilon}} \Phi\left(\theta_{\lambda} u_{\varepsilon}\right) d \lambda
\]
Moreover,
\[
\int_{\omega_{\varepsilon}} \Phi\left(\theta_{\lambda} u_{\varepsilon}\right) d \lambda-\int_{\omega_{\varepsilon}} \Phi\left(\theta_{\lambda+\lambda_{0}} u_{\varepsilon}\right) d \lambda=\int_{\omega_{\varepsilon}} \Phi\left(\theta_{\lambda} u_{\varepsilon}\right) d \lambda-\int_{\omega_{\varepsilon}+\lambda_{0}} \Phi\left(\theta_{\lambda} u_{\varepsilon}\right) d \lambda
\]
Thus,
\[
\left|f_{\omega_{\varepsilon}} \Phi\left(\theta_{\lambda} u_{\varepsilon}\right) d \lambda-f_{\omega_{\varepsilon}} \Phi\left(\theta_{\lambda+\lambda_{0}} u_{\varepsilon}\right) d \lambda\right| \leq \frac{\left|\omega_{\varepsilon} \triangle\left(\omega_{\varepsilon}+\lambda_{0}\right)\right|}{\left|\omega_{\varepsilon}\right|}\|\Phi\|_{L^{\infty}},
\]
where △ denotes the symmetric difference between sets, and follows from (1.14) that \(\mid \omega_{\varepsilon}\) △ \(\left(\omega_{\varepsilon}+\lambda_{0}\right) \mid=o\left(\left|\omega_{\varepsilon}\right|\right)\) as \(\varepsilon \rightarrow 0\). We deduce that
\[
\int \Phi(u) d P(u)=\lim _{\varepsilon \rightarrow 0} \int_{\omega_{\varepsilon}} \Phi\left(\theta_{\lambda+\lambda_{0}} u_{\varepsilon}\right) d \lambda=\int \Phi\left(\theta_{\lambda_{0}} u\right) d P(u)
\]
hence \(P\) is invariant under the action \(\theta\). \(\square\)

We state the proof of (1.18) as a lemma.
Lemma 2.2. Assume that \(X\) is a Polish metric space, that \(\left\{P_{\varepsilon}\right\}_{\varepsilon>0}, P\) are Borel probability measures on \(X\) such that \(P_{\varepsilon} \rightarrow P\) as \(\varepsilon \rightarrow 0\), and that \(\left\{f_{\varepsilon}\right\}_{\varepsilon>0}\) and \(f\) are positive measurable functions on \(X\) such that \(\liminf _{\varepsilon \rightarrow 0} f_{\varepsilon}\left(x_{\varepsilon}\right) \geq f(x)\) whenever \(x_{\varepsilon} \rightarrow x\).

Then,
\[
\liminf _{\varepsilon \rightarrow 0} \int f_{\varepsilon} d P_{\varepsilon} \geq \int f d P .
\]

This is (1.18) since \(\int f_{\varepsilon} d P_{\varepsilon}=f_{\omega_{\varepsilon}} f_{\varepsilon}\left(\theta_{\lambda} u\right) d \lambda\).
Proof of the Lemma. It suffices to show that for any \(\lambda, \delta>0\), we have
\[
\liminf _{\varepsilon \rightarrow 0} P_{\varepsilon}\left(\left\{f_{\varepsilon}>\lambda-\delta\right\}\right) \geq P(\{f>\lambda\}) .
\]
Indeed, using the standard expression for the integral of a positive function \(f\)
\[
\int f(x) d \mu(x)=\int_{0}^{\infty} \mu(\{f>\lambda\}) d \lambda
\]
we find by applying it to \(f_{\varepsilon}\) and \(P_{\varepsilon}\), and then to \(f\) and \(P\), in view of (2.4) that
\[
\begin{aligned}
\liminf _{\varepsilon \rightarrow 0} \int f_{\varepsilon}(u) d P_{\varepsilon}(u) & =\liminf _{\varepsilon \rightarrow 0} \int_{0}^{\infty} P_{\varepsilon}\left(\left\{f_{\varepsilon}>\lambda\right\}\right) d \lambda \\
& \geq \int_{0}^{\infty} \liminf _{\varepsilon \rightarrow 0} P_{\varepsilon}\left(\left\{f_{\varepsilon}>\lambda\right\}\right) d \lambda \\
& \geq \int_{0}^{\infty} P(\{f>\lambda+\delta\}) d \lambda \\
& \geq \int_{0}^{\infty} P(\{f>\lambda\}) d \lambda-\delta \\
& =\int f(u) d P(u)-\delta,
\end{aligned}
\]
where we have used Fatou's lemma, and the fact that \(P\) is a probability measure. Since this is true for any \(\delta>0\), we have (2.3).

We prove (2.4). For any \(\delta>0\) and \(u \in X\) we claim that there exists an open neighborhood \(V_{u}\) of \(u\) and \(\eta>0\) such that,
\[
\forall \varepsilon<\eta, \forall v \in V_{u}, f_{\varepsilon}(v)>F(u)-\delta .
\]
Indeed, assume this were wrong, then there would exist \(\delta>0\) and \(u \in X\) together with a sequence \(\{\varepsilon\}\) tending to 0 and a corresponding sequence \(\left\{u_{\varepsilon}\right\}_{\varepsilon}\) tending to \(u\) such that \(f_{\varepsilon}\left(u_{\varepsilon}\right) \leq f(u)-\delta\), thus contradicting the \(\Gamma\)-liminf assumption. Hence (2.5) holds.

We denote by \(\mathcal{V}_{\eta}\) the set of \(u\) 's such that \(f_{\varepsilon}(v)>F(u)-\delta\) holds on \(V_{u}\) for every \(\varepsilon<\eta\). Clearly, \(\left\{\mathcal{V}_{\eta}\right\}_{\eta}\) is decreasing and from the above \(\cup_{\eta>0} \mathcal{V}_{\eta}=X\). Thus, if we let for some \(\lambda>0\)
\[
E=\{u \in X \mid f(u)>\lambda\}, \quad E_{\eta}=E \cap \mathcal{V}_{\eta},
\]
then \(\left\{E_{\eta}\right\}_{\eta}\) is decreasing and \(E=\cup_{\eta} E_{\eta}\). Moreover, from the definition of \(\mathcal{V}_{\eta}\), we have \(f_{\varepsilon}>\) \(\lambda-\delta\) on the open set \(O_{\eta}=\cup_{u \in E_{\eta}} V_{u}\) for every \(\varepsilon<\eta\).

It follows that for any \(\varepsilon<\eta\),
\[
P_{\varepsilon}\left(\left\{f_{\varepsilon}>\lambda-\delta\right\}\right) \geq P_{\varepsilon}\left(O_{\eta}\right) .
\]
Then, since \(P_{\varepsilon} \rightarrow P\) and since \(O_{\eta}\) is open and contains \(E_{\eta}\), we have
\[
\liminf _{\varepsilon \rightarrow 0} P_{\varepsilon}\left(O_{\eta}\right) \geq P\left(O_{\eta}\right) \geq P\left(E_{\eta}\right) .
\]
It then follows from (2.6) that
\[
\liminf _{\varepsilon \rightarrow 0} P_{\varepsilon}\left(\left\{f_{\varepsilon}>\lambda-\delta\right\}\right) \geq P\left(E_{\eta}\right) .
\]
Since \(E_{\eta} \nearrow E\) as \(\eta \searrow 0\) we deduce by monotone convergence that (2.4) holds. \(\square\)

Step 4: Proof of (1.19). Since \(P\) is invariant w.r.t. the action \(\theta\), we may apply the ergodic theorem as stated in [Be] to obtain that
\[
\mathbf{E}^{P}(f(u))=\mathbf{E}^{P}\left(f^{*}(u)\right),
\]
where \(f^{*}\) is \(\theta\)-invariant and \(P\)-a.e. equal to
\[
\lim _{R \rightarrow \infty} \int_{B_{R}} f\left(\theta_{\lambda} u\right) d \lambda .
\]
It is also true (see [Be]) that this limit exists for \(P\)-a.e. \(u\), and that balls may be replaced by any Vitali family satisfying (1.4). This proves (1.19). \(\square\)

\section*{Remark 2.3.}
\begin{itemize}
\item[1.] The lower bound of Theorem 3 implies in particular that \(\liminf _{\varepsilon \rightarrow 0} F_{\varepsilon}\left(u_{\varepsilon}\right) \geq \min f^{*}\) where \(f^{*}\) is given by (2.7). If we assume in addition that for some family there is equality i.e. that \(\limsup _{\varepsilon \rightarrow 0} F_{\varepsilon}\left(u_{\varepsilon}\right) \leq \min f^{*}\), then comparing with the lower bound obtained in Theorem 3 we deduce that we have
\[
f^{*}(u)=\min f^{*} \quad \text { for } P-\text { a.e.u. }
\]
\end{itemize}
\begin{itemize}
\item[2.] We may apply the same reasoning as Theorem 3 in \(B\left(x_{\varepsilon}, R\right)\) instead of \(\omega_{\varepsilon}\), with \(R\) large, to the functional \(f_{B\left(x_{\varepsilon}, R\right)} f_{\varepsilon}\left(\theta_{\lambda} u\right) d \lambda\), and we will obtain
\[
\liminf _{\varepsilon \rightarrow 0} f_{B\left(x_{\varepsilon}, R\right)} f_{\varepsilon}\left(\theta_{\lambda} u_{\varepsilon}\right) d \lambda \geq \min f^{*}+o_{R}(1)
\]
where \(o_{R}(1) \rightarrow 0\) as \(R \rightarrow \infty\) (the \(o_{R}(1)\) is due to near boundary errors). If in addition we know that for some \(x_{\varepsilon}\),
\[
\limsup _{\varepsilon \rightarrow 0} f_{B\left(x_{\varepsilon}, R\right)} f_{\varepsilon}\left(\theta_{\lambda} u\right) d \lambda \leq \min f^{*}+o_{R}(1)
\]
we deduce
\[
\lim _{R \rightarrow \infty} \lim _{\varepsilon \rightarrow 0} f_{B\left(x_{\varepsilon}, R\right)} f_{\varepsilon}\left(\theta_{\lambda} u_{\varepsilon}\right) d \lambda=\min f^{*}
\]
But if we assume \(\limsup _{\varepsilon \rightarrow 0} F_{\varepsilon}\left(u_{\varepsilon}\right) \leq \min f^{*}\), by a Fubini argument (2.8) holds for most \(x_{\varepsilon} \in \omega_{\varepsilon}\), so the local estimate (2.9) too. This says that when the upper and lower bounds match, the energy density is essentially uniformly distributed, at any scale >> 1.
\end{itemize}

\section*{3 Minimization of \(W\) in the periodic case : optimality of the triangular lattice}

\subsection*{3.1 Calculation of \(\boldsymbol{W}\) in the periodic case}

In this section we study the minimization of the renormalized energy \(W(j)\) among lattices in the following sense: We assume that \(\Lambda=\mathbb{Z} \vec{u}+\mathbb{Z} \vec{v}\), where the vectors \((\vec{u}, \vec{v})\) form a basis of \(\mathbb{R}^{2}\), that \(j\) is invariant w.r.t. translations by the vectors \(\vec{u}, \vec{v}\) and
\[
\operatorname{curl} j=2 \pi \sum_{p \in \Lambda} \delta_{p}-1, \quad \operatorname{div} j=0 .
\]
It is not difficult to check that there exists such a current \(j\) if and only if \(\operatorname{det}(\vec{u}, \vec{v})=2 \pi\). We will denote \(\mathbb{T}_{\Lambda}\) the torus \(\mathbb{T}_{\Lambda}=\mathbb{R}^{2} / \Lambda\). We have

Proposition 3.1. Assume \(\Lambda=\mathbb{Z} \vec{u}+\mathbb{Z} \vec{v}\) and \(j\) are as above. Then, letting \(\left\{\mathbf{U}_{R}\right\}\) be any family satisfying (1.4), (1.5), defining \(W_{U}(j)\) as in (1.8) we have
\[
W_{U}(j)=\lim _{\eta \rightarrow 0} \frac{1}{2 \pi}\left(\frac{1}{2} \int_{\mathbb{T}_{\Lambda} \backslash B(0, \eta)}|j|^{2}+\pi \log \eta\right) .
\]
Moreover, letting \(H_{\Lambda}\) be the unique solution (with mean zero) on \(\mathbb{T}_{\Lambda}\) to
\[
-\Delta H_{\Lambda}=2 \pi \delta_{0}-1,
\]
and denoting
\[
j_{\Lambda}=-\nabla^{\perp} H_{\Lambda}
\]
we have that \(j-j_{\Lambda}\) is a constant and
\[
W_{U}(j) \geq W_{U}\left(j_{\Lambda}\right)
\]
with equality if and only if \(j=j_{\Lambda}\).

We will denote \(W_{U}\left(j_{\Lambda}\right)\) simply \(W(\Lambda)\) : it is the minimum of \(W_{U}(j)\) among \(\Lambda\)-periodic configurations, and using (3.1) it is given by
\[
W(\Lambda)=\lim _{\eta \rightarrow 0} \frac{1}{2 \pi}\left(\frac{1}{2} \int_{\mathbb{T}_{\Lambda} \backslash B(0, \eta)}\left|\nabla H_{\Lambda}\right|^{2}+\pi \log \eta\right) .
\]
Proof. Since \(\operatorname{curl}\left(j-j_{\Lambda}\right)=\operatorname{div}\left(j-j_{\Lambda}\right)=0\) and \(j, j_{\Lambda}\) are periodic, we have that \(j-j_{\Lambda}\) is constant. We now prove (3.1). Let us denote by \(\mathcal{K}\) the set of cells \(K\) of the form \(\{t \vec{u}+s \vec{v}, t \in\) \(\left.\left(l-\frac{1}{2}, l+\frac{1}{2}\right), s \in\left(m-\frac{1}{2}, m+\frac{1}{2}\right)\right\}\), where \(l, m \in \mathbb{Z}\). For \(K \in \mathcal{K}\), let \(c_{K}\) be the center of the cell. The cells of \(\mathcal{K}\) tile \(\mathbb{R}^{2}\), hence for every \(R>0\), writing \(\chi_{R}\) for \(\chi_{\mathbf{U}_{R}}\),
\[
W\left(j, \chi_{R}\right)=\lim _{\eta \rightarrow 0} \sum_{K \in \mathcal{K}} \frac{1}{2} \int_{K \backslash B\left(c_{K}, \eta\right)}|j|^{2} \chi_{R}+\pi \chi_{R}\left(c_{K}\right) \log \eta .
\]
There are only finitely many \(K\) 's on which \(\chi_{R}\) is not identically zero, thus we may write
\[
W\left(j, \chi_{R}\right)=\sum_{K \in \mathcal{K}} w_{K}\left(j, \chi_{R}\right)
\]
where
\[
w_{K}\left(j, \chi_{R}\right)=\lim _{\eta \rightarrow 0} \frac{1}{2} \int_{K \backslash B\left(c_{K}, \eta\right)}|j|^{2} \chi_{R}+\pi \chi_{R}\left(c_{K}\right) \log \eta .
\]
Then, if \(\chi_{R} \equiv 1\) on \(K\), we have (by periodicity of \(j\) )
\[
w_{K}\left(j, \chi_{R}\right)=\lim _{\eta \rightarrow 0} \int_{\mathbb{T}_{\Lambda} \backslash B(0, \eta)}|j|^{2}+\pi \log \eta .
\]
On the other hand, there exists \(C>0\) such that,
\[
\forall R>0, \forall K \in \mathcal{K}, \quad\left|w_{K}\left(j, \chi_{R}\right)\right| \leq C .
\]
Indeed, \(j=c s t-\nabla^{\perp} H_{\Lambda}\) with \(H_{\Lambda}(x)=-\log |x|+U(x)\) where \(U\) is a \(C^{2}\) function, so for any \(r>0\), we have
\[
E(r):=\frac{1}{2} \int_{\mathbb{T}_{\Lambda} \backslash B(0, r)}|j|^{2} \leq C+\pi \log \frac{1}{r} .
\]
From this we deduce first, by letting \(r=\eta\), that
\[
\left.\left.\left|\frac{1}{2} \int_{\mathbb{T}_{\Lambda} \backslash B(0, \eta)}\right| j\right|^{2} \chi_{R}(0)+\pi \chi_{R}(0) \log \eta \right\rvert\, \leq C,
\]
and second, that, since \(\left|\nabla \chi_{R}\right| \leq C\), for any \(0<\eta<r_{0}\),
\[
\begin{aligned}
\left.\left.\left|\int_{B\left(0, r_{0}\right) \backslash B(0, \eta)}\right| j\right|^{2}\left(\chi_{R}-\chi_{R}(0)\right)\left|\leq C \int_{B\left(0, r_{0}\right) \backslash B(0, \eta)}\right| j\right|^{2}|x| & =-C \int_{\eta}^{r_{0}} E^{\prime}(t) t d t \\
& =-C\left(E\left(r_{0}\right) r_{0}-E(\eta) \eta+\int_{\eta}^{r_{0}} E(r) d r\right) \leq C .
\end{aligned}
\]

Adding the two proves (3.5). To conclude, we note that by definition of \(\chi_{R}\) and (1.5)
\[
\begin{gathered}
\#\left\{K \in \mathcal{K} \mid \chi_{R} \equiv 1 \text { on } K\right\} \sim_{R \rightarrow \infty} \frac{\left|\mathbf{U}_{R}\right|}{2 \pi} \\
\#\left\{K \in \mathcal{K} \mid \chi_{R} \not \equiv 0 \text { and } \chi_{R} \not \equiv 1 \text { on } K\right\}=o\left(\left|\mathbf{U}_{R}\right|\right) \text { as } R \rightarrow+\infty .
\end{gathered}
\]
Together with (3.4)-(3.5) this yields
\[
W\left(j, \chi_{R}\right)=\frac{\left|\mathbf{U}_{R}\right|}{2 \pi} \lim _{\eta \rightarrow 0} \int_{\mathbb{T}_{\Lambda} \backslash B(0, \eta)}|j|^{2}+\pi \log \eta+o\left(\left|\mathbf{U}_{R}\right|\right) .
\]

Combining with (1.8), we deduce (3.1). It remains to show that \(W_{U}(j) \geq W_{U}\left(j_{\Lambda}\right)\) with equality iff \(j=j_{\Lambda}\). Since \(j=j_{\Lambda}+c\), using (3.1), we have
\[
4 \pi W_{U}(j)=\lim _{\eta \rightarrow 0} \int_{\mathbb{T}_{\Lambda} \backslash B(0, \eta)}\left|j_{\Lambda}\right|^{2}+|c|^{2}+2 c \cdot j_{\Lambda}+\pi \log \eta=4 \pi W_{U}\left(j_{\Lambda}\right)+\left|\mathbb{T}_{\Lambda}\right| c^{2}
\]
since \(\int_{\mathbb{T}_{\Lambda}} c \cdot j_{\Lambda}=-c \cdot \int_{\mathbb{T}_{\Lambda}} \nabla^{\perp} H_{\Lambda}=0\). The result follows. \(\square\)

We next express \(W(\Lambda)\) as a series using the Fourier decomposition of \(H_{\Lambda}\).
Lemma 3.2. For all \(\Lambda \in \mathcal{L}\) we have
\[
W(\Lambda)=\frac{1}{2} \lim _{x \rightarrow 0}\left(\sum_{p \in \Lambda^{*} \backslash\{0\}} \frac{e^{2 i \pi p \cdot x}}{4 \pi^{2}|p|^{2}}+\log |x|\right),
\]
where \(\Lambda^{*}\) denotes the lattice dual to \(\Lambda\).
Proof. Integrating by parts and using (3.2) we find
\[
\frac{1}{2} \int_{\mathbb{T}_{\Lambda} \backslash B(0, \eta)}\left|\nabla H_{\Lambda}\right|^{2}+\pi \log \eta=\frac{1}{2}\left(\int_{\partial(B(0, \eta))} H_{\Lambda} \frac{\partial H_{\Lambda}}{\partial \nu}-\int_{\mathbb{T}_{\Lambda} \backslash B(0, \eta)} H_{\Lambda}\right)+\pi \log \eta .
\]
But \(\int_{\mathbb{T}_{\Lambda}} H_{\Lambda}=0\) and \(H_{\Lambda}(x)+\log |x|\) is a \(C^{1}\) function in a neighbourhood of 0, thus passing to the limit \(\eta \rightarrow 0\) above we find
\[
W(\Lambda)=\frac{1}{2} \lim _{x \rightarrow 0}\left(H_{\Lambda}(x)+\log |x|\right) .
\]
Using the following normalisation of the Fourier transform
\[
\hat{f}(y)=\int_{\mathbb{R}^{2}} f(x) e^{-2 i \pi x \cdot y} d x
\]
since \(-\Delta H_{\Lambda}=2 \pi \sum_{p \in \Lambda} \delta_{p}-1\) in \(\mathbb{R}^{2}\) and \(H_{\Lambda}\) has zero mean we have
\[
\hat{H}_{\Lambda}(y)=\frac{1}{4 \pi^{2}|y|^{2}} \sum_{p \in \Lambda^{*} \backslash\{0\}} \delta_{p}(y),
\]
where \(\Lambda^{*}\) is the dual lattice of \(\Lambda\), i.e. the set of vectors \(q\) such that \(p \cdot q \in \mathbb{Z}\) for every \(p \in \Lambda\). By Fourier inversion formula, we obtain the expression of \(H_{\Lambda}\) in Fourier series:
\[
H_{\Lambda}(x)=\sum_{p \in \Lambda^{*} \backslash\{0\}} \frac{e^{2 i \pi p \cdot x}}{4 \pi^{2}|p|^{2}},
\]
and the result follows from (3.8). \(\square\)

We may now prove Lemma 1.3. For the more general periodic situation of Lemma 1.3 where \(\Lambda\) is assumed to be merely \((\vec{u}, \vec{v})\) periodic instead of being itself a lattice, and \(j\) is also \((\vec{u}, \vec{v})\) periodic with \(\operatorname{curl} j=2 \pi \sum_{p \in \Lambda} \delta_{p}-n\), we observe that Proposition 3.1 can be adapted with identical proofs. In this case, denoting by \(\mathbb{T}_{(\vec{u}, \vec{v})}\) the quotient \(\mathbb{R}^{2} /(\mathbb{Z} \vec{u}+\mathbb{Z} \vec{v})\), the configuration \(\Lambda\) may be seen as a finite family of points \(\left(a_{1}, \ldots, a_{n}\right)\) in \(\mathbb{T}_{(\vec{u}, \vec{v})}\), and the statements of Proposition 3.1 remain true, replacing \(\mathbb{T}_{\Lambda}\) by \(\mathbb{T}_{(\vec{u}, \vec{v})}\), replacing \(\mathbb{T}_{\Lambda} \backslash B(0, \eta)\) by \(\mathbb{T}_{(\vec{u}, \vec{v})} \backslash \cup_{i} B\left(a_{i}, \eta\right)\) and replacing \(-\Delta H_{\Lambda}=2 \pi \delta_{0}-1\) by \(-\Delta H_{\left\{a_{i}\right\}}=2 \pi \sum_{i=1}^{n} \delta_{a_{i}}-n\), in particular \(W_{U}\left(j_{\left\{a_{i}\right\}}\right)=\frac{1}{2 \pi} W\left(j_{\left\{a_{i}\right\}}, \mathbf{1}_{\mathbb{T}(\vec{u}, \vec{v})}\right)\). Moreover, writing \(j_{\left\{a_{i}\right\}}\) as \(-\nabla^{\perp} H_{\left\{a_{i}\right\}}\) and using the translation invariance of the equation, we have
\[
H_{\left\{a_{i}\right\}}(x)=\sum_{i=1}^{n} G\left(x-a_{i}\right)
\]
where \(G\) is the solution to \(-\Delta G(x)=2 \pi \delta_{0}-1\) on the torus \(\mathbb{T}_{(\vec{u}, \vec{v})}\). We may also define \(R(x)=G(x)+\log |x|\), which is known to be a continuous function. Next, integrating by parts exactly as in (3.7)-(3.8), we easily find that
\[
W\left(j_{\left\{a_{i}\right\}}\right)=\frac{1}{2}\left(\sum_{i \neq j} G\left(a_{i}-a_{j}\right)+\sum_{i=1}^{n} R(0)\right),
\]
i.e. we deduce the result of Lemma 1.3.
Note that we may also compute \(W\) in Fourier series just as above and we find (1.11) i.e.
\[
W\left(j_{\left\{a_{i}\right\}}\right)=\frac{1}{2} \sum_{i \neq j} \sum_{p \in(\mathbb{Z} \vec{u}+\mathbb{Z} \vec{v})^{*} \backslash\{0\}} \frac{e^{2 i \pi p \cdot\left(a_{i}-a_{j}\right)}}{4 \pi^{2}|p|^{2}}+\frac{n}{2} \lim _{x \rightarrow 0}\left(\sum_{p \in(\mathbb{Z} \vec{u}+\mathbb{Z} \vec{v})^{*} \backslash\{0\}} \frac{e^{2 i \pi p \cdot x}}{4 \pi^{2}|p|^{2}}+\log |x|\right),
\]
which is formula (1.11).
This may also be rewritten in the form
\[
W\left(j_{\left\{a_{i}\right\}}\right)=\frac{1}{2} \sum_{i \neq j} H_{\mathbb{Z} \vec{u}+\mathbb{Z} \vec{v}}\left(a_{i}-a_{j}\right)+n W(\mathbb{Z} \vec{u}+\mathbb{Z} \vec{v})
\]
where \(H_{\mathbb{Z} \vec{u}+\mathbb{Z} \vec{v}}\) is as in (3.2) or (3.9) and \(W(\mathbb{Z} \vec{u}+\mathbb{Z} \vec{v})\) as in (3.8). This way \(W\) is expressed as a sum of the form \(\sum_{i \neq j} f\left(a_{i}-a_{j}\right)\). Note that the series defining \(H_{\mathbb{Z} \vec{u}+\mathbb{Z} \vec{v}}\) is an Eisenstein series and can thus be expressed in terms of the Dedekind eta function via the "second Kronecker limit formula" as in the proof of Lemma 3.3 below, see also [BoS] for more computations.

\subsection*{3.2 Proof of Theorem 2}

First, from (1.12) we may consider only the case \(m=1\). Thus the lattice \(\Lambda\) is in \(\mathcal{L}\) iff its fundamental cell has area \(2 \pi\). We return to the expression (3.6) for \(W(\Lambda)\), and, using standard functions and formulas from number theory, give a closed form for it in terms of the Dedekind eta function. One can also view the series expression of \(W(\Lambda)\) as a regularization, or renormalization, of the divergent series
\[
\sum_{p \in \Lambda^{*} \backslash\{0\}} \frac{1}{8 \pi^{2}|p|^{2}} .
\]

We also show that modulo a constant independent of \(\Lambda\), this particular regularization is equal to the regularization which uses the Zeta functions
\[
\zeta_{\Lambda^{*}}(x)=\sum_{p \in \Lambda^{*} \backslash\{0\}} \frac{1}{8 \pi^{2}|p|^{2+x}},
\]
for which the minimizers w.r.t. \(\Lambda\) are known. Both results are the object of the following lemmas:

Lemma 3.3. We have
\[
W(\Lambda)=-\frac{1}{2} \log \left(\sqrt{2 \pi b}|\eta(\tau)|^{2}\right)
\]
with \(\eta\) the Dedekind eta function, where the dual lattice \(\Lambda^{*}\) to \(\Lambda\) has, up to rotation, a fundamental cell given by the vectors \(\frac{1}{\sqrt{2 \pi b}}(1,0)\) and \(\frac{1}{\sqrt{2 \pi b}}(a, b)\), and \(\tau\) denotes \(a+i b\).

Proof. We may parametrize \(\Lambda^{*}\) as \(\left\{\frac{1}{\sqrt{2 \pi b}}(m \tau+n),(m, n) \in \mathbb{Z}^{2}\right\}\). Then for \(x=\left(x_{1}, x_{2}\right)\) we have
\[
\sum_{p \in \Lambda^{*} \backslash\{0\}} \frac{e^{2 i \pi p \cdot x}}{4 \pi^{2}|p|^{2}}=\frac{1}{2 \pi} \sum_{(m, n) \in \mathbb{Z}^{2} \backslash\{0\}} e^{\frac{2 i \pi}{\sqrt{2 \pi b}}\left(m\left(a x_{1}+b x_{2}\right)+n x_{1}\right)} \frac{b}{|m \tau+n|^{2}} .
\]
One can recognize that this is an Eisenstein series i.e. of the form
\[
E_{u, v}(\tau)=\sum_{(m, n) \in \mathbb{Z}^{2} \backslash\{0\}} e^{2 i \pi(m u+n v)} \frac{b}{|m \tau+n|^{2}}
\]
with \(\tau=a+i b, u=\frac{1}{\sqrt{2 \pi b}}\left(a x_{1}+b x_{2}\right)\) and \(v=\frac{1}{\sqrt{2 \pi b}} x_{1}\). But the "second Kronecker limit formula" (see [La1]) states that
\[
E_{u, v}(\tau)=-2 \pi \log \left|f(u-v \tau, \tau) q^{v^{2} / 2}\right|
\]
where
\[
f(z, \tau):=q^{1 / 12}\left(p^{1 / 2}-p^{-1 / 2}\right) \prod_{n \geq 1}\left(1-q^{n} p\right)\left(1-q^{n} / p\right)
\]
with \(q=e^{2 i \pi \tau}, p=e^{2 i \pi z}\). Here \(z=u-v \tau=\sqrt{\frac{b}{2 \pi}}\left(x_{2}-i x_{1}\right)\). As \(x \rightarrow 0\), we have \(p \rightarrow 1\), and then the expression above can be expressed in terms of the Dedekind eta function
\[
\eta(\tau):=q^{1 / 24} \prod_{n \geq 1}\left(1-q^{n}\right) .
\]
Inserting all the above in (3.11) we obtain that as \(|x| \rightarrow 0\),
\[
\sum_{p \in \Lambda^{*} \backslash\{0\}} \frac{e^{2 i \pi p \cdot x}}{4 \pi^{2}|p|^{2}} \sim-\log \left(\sqrt{2 \pi b}|\eta(\tau)|^{2}|x|\right)
\]
and combining with (3.6) we find the result (3.10). \(\square\)

Lemma 3.4. There exists \(C \in \mathbb{R}\) such that for any \(\Lambda \in \mathcal{L}\) we have
\[
W(\Lambda)=C+\lim _{x \rightarrow 0}\left(\zeta_{\Lambda^{*}}(x)-\int_{\mathbb{R}^{2}} \frac{\pi}{1+4 \pi^{2}|y|^{2+x}} d y\right)
\]

Two proofs can be given for this : one, which we give in the following subsection below, uses standard analysis methods. The other uses the closed form (3.10) and the fact that the Dedekind eta function is in turn related to the Epstein zeta function
\[
Z(\tau, s)=\sum_{(m, n) \in \mathbb{Z}^{2} \backslash 0} \frac{b^{s}}{|m \tau+n|^{2 s}}=\frac{1}{(2 \pi)^{s}} \sum_{p \in \frac{1}{\sqrt{2 \pi b}}(\mathbb{Z}+\tau \mathbb{Z}) \backslash 0} \frac{1}{|p|^{2 s}}
\]
via the "first Kronecker limit formula"
\[
Z(\tau, s)=\frac{\pi}{s-1}+2 \pi\left(\gamma_{0}-\log 2-\log \left(\sqrt{b}|\eta(\tau)|^{2}\right)\right)+O(s-1) \quad \text { as } s \rightarrow 1,
\]
where \(\gamma_{0}\) is this time the Euler constant. Putting these pieces together correctly yields a proof of Lemma 3.4.

Then, in order to minimize \(W(\Lambda)\) over \(\mathcal{L}\), i.e. over lattices under the constraint \(\left|\mathbb{T}_{\Lambda}\right|=2 \pi\), one is reduced to the question of minimizing \(\zeta_{\Lambda^{*}}(x)\). It is proven in Mont that
\[
\frac{2^{1+\frac{x}{2}} 8 \pi^{2} \Gamma(1+x / 2)}{(2 \pi)^{1+x / 2}} \zeta_{\Lambda^{*}}(x)=\frac{2}{x}-\frac{1}{1+\frac{x}{2}}+\int_{1}^{\infty}\left(\theta_{\Lambda^{*}}(a)-1\right)\left(a^{-x / 2}+a^{1+x / 2}\right) \frac{d a}{a}
\]
where
\[
\theta_{\Lambda}(a)=\sum_{p \in \Lambda} e^{-\pi a|p|^{2}}
\]
is the Jacobi Theta function and \(\Gamma\) is the Gamma function. Moreover, from [Cas, Ran, En1, Di, Mont] and modulo rotation, the minimum of \(\theta\) over \(\mathcal{L}^{*}\) is uniquely achieved by \(\left(\Lambda_{0}\right)^{*}\), where \(\Lambda_{0}=\alpha(\mathbb{Z}(1,0)+\mathbb{Z}(1 / 2, \sqrt{3} / 2))\) and the factor \(\alpha\) is chosen such that \(\left|\mathbb{T}_{\Lambda_{0}}\right|=2 \pi\). But, from the above formula,
\[
\frac{2^{1+\frac{x}{2}} 8 \pi^{2} \Gamma(1+x / 2)}{(2 \pi)^{1+x / 2}}\left(\zeta_{\Lambda^{*}}(x)-\zeta_{\Lambda_{0}^{*}}(x)\right)=\int_{1}^{\infty}\left(\theta_{\Lambda^{*}}(a)-\theta_{\Lambda_{0}^{*}}(a)\right)\left(a^{-x / 2}+a^{1+x / 2}\right) \frac{d a}{a} .
\]
In view of (3.12) the integrand in (3.13) is dominated by an integrable function independently of \(x\). Hence, letting \(x\) tend to 0, Lebesgue's dominated convergence theorem yields
\[
8 \pi \Gamma(1) \lim _{x \rightarrow 0} \zeta_{\Lambda^{*}}(x)-\zeta_{\Lambda_{0}^{*}}(x)=\int_{1}^{\infty}\left(\theta_{\Lambda^{*}}(a)-\theta_{\Lambda_{0}^{*}}(a)\right)(1+a) \frac{d a}{a}
\]
Hence, using Lemma 3.4, we have
\[
8 \pi \Gamma(1)\left(W(\Lambda)-W\left(\Lambda_{0}\right)\right)=\int_{1}^{\infty}\left(\theta_{\Lambda^{*}}(a)-\theta_{\Lambda_{0}^{*}}(a)\right)(1+a) \frac{d a}{a}
\]
We deduce that \(W(\Lambda) \geq W\left(\Lambda_{0}\right)\) for any \(\Lambda\), with equality if and only if \(\theta_{\Lambda^{*}}(a)=\theta_{\Lambda_{0}^{*}}(a)\) for almost every \(a\), i.e. if, modulo rotations, \(\Lambda=\Lambda_{0}\). This proves Theorem 2.

\section*{Analytic proof of Lemma 3.4}

Denoting by \(G_{0}\) the unique solution of \(-\Delta G_{0}+G_{0}=2 \pi \delta_{0}\) in \(\mathbb{R}^{2}\), we may write
\[
H_{\Lambda}(x)+\log |x|=U_{\Lambda}+\left(G_{0}(x)+\log |x|\right),
\]
where \(U_{\Lambda}=H_{\Lambda}-G_{0}\) and \(G_{0}(x)+\log |x|\) are \(C^{1}\) near the origin. Taking limits, we obtain from (3.8)
\[
W(\Lambda)=\gamma_{0}+\frac{1}{2} U_{\Lambda}(0),
\]
where \(\gamma_{0}=\frac{1}{2} \lim _{x \rightarrow 0}\left(G_{0}(x)+\log |x|\right)\). Denote by \(\varphi(x)=(2 \pi)^{-1} e^{-|x|^{2} / 2}\) the Gaussian distribution in \(\mathbb{R}^{2}\) and for any \(n \in \mathbb{N}\) let \(\varphi_{n}(x)=n^{2} \varphi(n x)\), so that \(\left\{\varphi_{n}\right\}_{n}\) is an approximate identity. We have \(\hat{\varphi}_{n}(y)=e^{-|y|^{2} / 2 n^{2}}\). Then, since \(U_{\Lambda}\) is continuous at 0 and bounded in \(\mathbb{R}^{2}\), we have
\[
U_{\Lambda}(0)=\lim _{n \rightarrow+\infty} w(n, \Lambda), \text { where } w(n, \Lambda)=\int_{\mathbb{R}^{2}} \varphi_{n}(x) U_{\Lambda}(x) d x=\int_{\mathbb{R}^{2}} \hat{\varphi}_{n}(y) \hat{U}_{\Lambda}(y) d y .
\]
Also, it is standard that \(\hat{G}_{0}=2 \pi /\left(1+4 \pi^{2}|y|^{2}\right)\). Then, since \(\hat{U}_{\Lambda}=\hat{H}_{\Lambda}-\hat{G}_{0}\), we get
\[
w(n, \Lambda)=\sum_{p \in \Lambda^{*} \backslash\{0\}} \frac{e^{-|p|^{2} / 2 n^{2}}}{4 \pi^{2}|p|^{2}}-2 \pi \int_{\mathbb{R}^{2}} \frac{e^{-|y|^{2} / 2 n^{2}}}{1+4 \pi^{2}|y|^{2}} d y
\]
Note that \(\left|\mathbb{T}_{\Lambda^{*}}\right|=1 /\left|\mathbb{T}_{\Lambda}\right|^{-1}=1 / 2 \pi\), which accounts for the factor \(2 \pi\) in front of the integral.
The second step is to show that
\[
\lim _{n \rightarrow+\infty} w(n, \Lambda)=\lim _{x \rightarrow 0} v(x, \Lambda), \text { where } v(x, \Lambda)=\sum_{p \in \Lambda^{*} \backslash\{0\}} \frac{1}{4 \pi^{2}|p|^{2+x}}-\int_{\mathbb{R}^{2}} \frac{2 \pi}{1+4 \pi^{2}|y|^{2+x}} d y .
\]
First we truncate \(w(n, \Lambda)\) and \(v(x, \Lambda)\), letting for each \(N \in \mathbb{N}\)
\[
w^{N}(n, \Lambda)=\sum_{\substack{p \in \Lambda^{*} \backslash\{0\} \\|p|<N}} \frac{e^{-|p|^{2} / 2 n^{2}}}{4 \pi^{2}|p|^{2}}-2 \pi \int_{B(0, N)} \frac{e^{-|y|^{2} / 2 n^{2}}}{1+4 \pi^{2}|y|^{2}} d y, \quad \tilde{w}^{N}(n, \Lambda)=w(n, \Lambda)-w^{N}(n, \Lambda),
\]
and defining similarly \(v^{N}(x, \Lambda), \tilde{v}^{N}(x, \Lambda)\). It is clear that for any \(N\)
\[
\lim _{n \rightarrow+\infty} w^{N}(n, \Lambda)=\lim _{x \rightarrow 0} v^{N}(x, \Lambda)=\frac{1}{4 \pi^{2}} \sum_{\substack{p \in \Lambda^{*} \backslash\{0\} \\|p|<N}} \frac{1}{|p|^{2}}-2 \pi \int_{B(0, N)} \frac{1}{1+4 \pi^{2}|y|^{2}} d y
\]
Then we claim that
\[
\lim _{N \rightarrow+\infty} \lim _{n \rightarrow+\infty} \tilde{w}^{N}(n, \Lambda)=\lim _{N \rightarrow+\infty} \lim _{x \rightarrow 0} \tilde{v}^{N}(x, \Lambda)=0,
\]
which together with (3.15) clearly implies (3.14). To prove (3.16), for any \(p \in \Lambda^{*}\) we let \(K_{p}\) be the Voronoi cell centered at \(p\), i.e. the set of points in \(\mathbb{R}^{2}\) which are closer to \(p\) than to any other point of \(\Lambda^{*}\). Then
\[
\tilde{w}^{N}(n, \Lambda)=\sum_{\substack{p \in \Lambda^{*} \backslash\{0\} \\|p| \geq N}} f_{K_{p}} \frac{e^{-|p|^{2} / 2 n^{2}}}{4 \pi^{2}|p|^{2}}-\frac{e^{-|y|^{2} / 2 n^{2}}}{1+4 \pi^{2}|y|^{2}} d y+\delta(N, n, \Lambda),
\]
where
\[
\delta(N, n, \Lambda)=2 \pi\left(\sum_{p \notin B(0, N)} \int_{K_{p} \cap B(0, N)} \frac{e^{-|y|^{2} / 2 n^{2}}}{1+4 \pi^{2}|y|^{2}} d y-\sum_{p \in B(0, N)} \int_{K_{p} \backslash B(0, N)} \frac{e^{-|y|^{2} / 2 n^{2}}}{1+4 \pi^{2}|y|^{2}} d y\right) .
\]
We can bound \(|\delta|\) by the integral of \(\left(1+4 \pi^{2}|y|^{2}\right)^{-1}\) over those cells which intersect both \(B(0, N)\) and its complement, the union of which is included in \(B\left(0, N+C_{\Lambda}\right) \backslash B\left(0, N-C_{\Lambda}\right)\). Thus we have for every \(\Lambda\)
\[
\lim _{N \rightarrow+\infty} \lim _{n \rightarrow+\infty} \delta(N, n, \Lambda)=0 .
\]
Then we consider the sum in (3.17). If \(|p|>n^{2}\) it is straightforward to bound the contribution of \(K_{p}\), which we denote \(M_{p}\), by \(C_{\Lambda} e^{-|p| / 2} /|p|^{2}\), and from there to deduce
\[
\lim _{N \rightarrow+\infty} \lim _{n \rightarrow+\infty} \sum_{\substack{p \in \Lambda^{*} \backslash\{0\} \\|p| \geq n^{2}}}\left|M_{p}\right|=0 .
\]
If \(|p| \leq n^{2}\), we use the fact that the gradient of \(y \rightarrow e^{-|y|^{2} / 2 n^{2}}\) is bounded by \(C / n\) on \(\mathbb{R}^{2}\), and that \(e^{-|p|^{2} / 2 n^{2}} \leq 1\) to write
\[
\left|M_{p}\right| \leq\left|f_{K_{p}} \frac{1}{4 \pi^{2}|p|^{2}}-\frac{1}{1+4 \pi^{2}|y|^{2}} d y\right|+\frac{C}{n} f_{K_{p}} \frac{d y}{1+4 \pi^{2}|y|^{2}} .
\]
The sum w.r.t \(p \in \Lambda^{*}\) of the first term on the right-hand side is convergent, therefore the sum w.r.t \(p \in \Lambda^{*}, n^{2} \geq|p| \geq N\) tends to 0 as \(N \rightarrow+\infty\), uniformly in \(n\). For the second term, the corresponding sum may be compared with the integral
\[
\frac{C}{n} 2 \pi \int_{N \leq|y| \leq n^{2}} \frac{d y}{1+4 \pi^{2}|y|^{2}},
\]
which is \(O(\log n / n)\) as \(n \rightarrow+\infty\). Therefore
\[
\lim _{N \rightarrow+\infty} \lim _{n \rightarrow+\infty} \sum_{\substack{p \in \Lambda^{*} \backslash\{0\} \\ n^{2} \geq|p| \geq N}}\left|M_{p}\right|=0 .
\]
Together with (3.19) and (3.18), this proves that \(\lim _{N \rightarrow+\infty} \lim _{n \rightarrow+\infty} \tilde{w}^{N}(n, \Lambda)=0\). The proof that \(\lim _{N \rightarrow+\infty} \lim _{x \rightarrow 0} \tilde{v}^{N}(x, \Lambda)=0\) is similar, we omit it. Then (3.16) holds, which proves (3.14) and the lemma.

\section*{4 The renormalized energy in the general case: proof of Theorem 1}

In this section we prove Theorem 1. We recall that we can reduce by scaling to studying the case of \(\mathcal{A}_{m}=\mathcal{A}_{1}\) i.e. where (see Definition 1.1)
\[
\operatorname{curl} j=\nu-1 \quad \operatorname{div} j=0,
\]
where \(\nu=2 \pi \sum_{p \in \Lambda} \delta_{p}\) is such that \(\left\{\frac{\nu\left(B_{R}\right)}{\left|B_{R}\right|}\right\}_{R}\) is bounded. For convenience, once the class \(\mathcal{A}_{1}\) has been chosen, if \(p<2\) we may extend the definition of \(W_{U}\) to all \(j \in L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)\) by letting
\[
W_{U}(j)=+\infty \quad \text { if } j \notin \mathcal{A}_{1} .
\]
We now assume \(W\) has been likewise extended for a certain \(1<p<2\). In what follows we will show that the minimizers and the minimum of \(W_{U}\) do not depend on \(U\). However \(W_{U}\) itself does. When a statement is independent of \(U\), we will sometimes write \(W\) instead of \(W_{U}\).

One of the difficulties about \(W\) is that it is not lower semi-continuous. Here is a hint as to why: consider a set of points \(\Lambda_{n}\) which is equal to the square lattice (of density 1 ) in the ball \(B_{n}\) and to the triangular lattice (of density 1) outside \(B_{n}\). Let \(j_{n}\) be corresponding vector fields. Then, since \(W\) is insensitive to compact perturbations, we have for every \(n\), in informal notation, \(W\left(j_{n}\right)=W\) (triangular). On the other hand, as \(n \rightarrow \infty, j_{n} \rightarrow j_{\text {square }}\) by construction. So if \(W\) was lower semi-continuous, we should have \(W\) (square) \(\leq W\) (triangular), which is false by Theorem 2.

However, we will show that \(W\) is lower semi-continuous "up to translations".
We split the results into several propositions:
Proposition 4.1. Let \(U\) refer to any family \(\left\{\mathbf{U}_{R}\right\}\) satisfying (1.4), (1.5). Let \(1<p<2\). We have:
\begin{itemize}
\item[-] The value of \(W_{U}(j)\) is independent of the choice of cutoff functions \(\left\{\chi_{\mathbf{U}_{R}}\right\}_{R}\) satisfying (1.3).
\item[-] \(W_{U}: L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right) \rightarrow \mathbb{R} \cup\{+\infty\}\) is a Borel function.
\item[-] The sublevel sets \(\left\{j, W_{U}(j) \leq \alpha\right\}\) are "compact in \(L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)\) up to translation", more precisely: for every \(j_{n}\) such that \(\limsup _{n \rightarrow \infty} W\left(j_{n}\right)<+\infty\), after extraction of a subsequence, there exists a sequence \(\lambda_{n} \in \mathbb{R}^{2}\) and \(j \in L_{\mathrm{loc}}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)\) such that \(j_{n}\left(\lambda_{n}+\cdot\right) \rightarrow j\) in \(L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)\) and
\[
W_{U}(j) \leq \liminf _{n \rightarrow \infty} W_{U}\left(j_{n}\right) .
\]
In particular \(\inf _{L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)} W_{U}=\inf _{\mathcal{A}_{1}} W_{U}\) is achieved and is finite.
\item[-] The minimizers and the value of the minimum of \(W_{U}\) are independent of \(U\).
\end{itemize}

We will also prove a result of uniform approximation by construction, which implies in particular that the minimum of \(W\) may be approximated by suitable periodic configurations. This construction will be crucial in particular in constructing test functions. In what follows \(K_{R}\) denotes the square \([-R, R]^{2}\), and \(W_{K}\) denotes the renormalized energy relative to \(\left\{K_{R}\right\}_{R}\). In the following results, squares could easily be replaced by arbitrary parallelograms.

Proposition 4.2. Let \(G \subset \mathcal{A}_{1}\) be such that there exist \(C>0\) such that for any \(j \in G\), we have
\[
\forall R>1, \quad \frac{\nu\left(K_{R}\right)}{\left|K_{R}\right|}<C
\]
for the associated \(\nu\) 's and such that, uniformly with respect to \(j \in G\),
\[
\lim _{R \rightarrow+\infty} \frac{W\left(j, \chi_{K_{R}}\right)}{\left|K_{R}\right|}=W_{K}(j) \leq C .
\]
Then for any \(\varepsilon>0\), there exists \(R_{0}>0\) such that if \(R>R_{0}\) and \(\left|K_{R}\right| \in 2 \pi \mathbb{N}\), for any \(j \in G\) there exists \(j_{R}\) such that
\[
\begin{cases}\operatorname{curl} j_{R}=2 \pi \sum_{p \in \Lambda_{R}} \delta_{p}-1 & \text { in } K_{R} \\ j_{R} \cdot \tau=0 & \text { on } \partial K_{R}\end{cases}
\]
where \(\Lambda_{R}\) is a discrete subset of the interior of \(K_{R}\), and
\begin{itemize}
\item[-] if \(x \in K_{R-2 R^{3 / 4}}\) then \(j_{R}(x)=j(x)\),
\item[] \(-\frac{W\left(j_{R}, \mathbf{1}_{K_{R}}\right)}{\left|K_{R}\right|} \leq W_{K}(j)+\varepsilon\).
\end{itemize}

Remark 4.3. An inspection of the proof allows to see that the construction can alternatively be made in any rectangle which is a small perturbation of the square \(K_{R}\), i.e whose sidelengths are in \([2 R, 2 R(1+\eta)]\), where \(\eta\) depends on \(\varepsilon\).

Note that this result is close to establishing that \(\mathcal{A}_{1}\) is "uniformly \(W\)-approximable" in the sense of [AM], Definition 4.14.

The following corollaries are proved at the end of this section.
Corollary 4.4. Given any \(j\) such that \(W_{K}(j)<\infty\), there exists a sequence \(\left\{j_{R}\right\}_{R^{2} \in 2 \pi \mathbb{N}}\) in \(\mathcal{A}_{1}\) such that each \(j_{R}\) is \(K_{R}\) periodic (i.e. \(j_{R}\left(x+2 R k e_{1}+2 R l e_{2}\right)=j_{R}(x)\) for \(k, l \in \mathbb{Z}\) where \(\left(e_{1}, e_{2}\right)\) is the canonical basis of \(\mathbb{R}^{2}\) ) and
\[
\limsup _{R \rightarrow \infty} W_{K}\left(j_{R}\right)=\limsup _{R \rightarrow \infty} \frac{W\left(j_{R}, \mathbf{1}_{K_{R}}\right)}{\left|K_{R}\right|} \leq W_{K}(j) .
\]
In particular there exists a minimizing sequence for \(\min _{\mathcal{A}_{1}} W\) consisting of periodic vectorfields.

Corollary 4.5. Let \(p<2\) and let \(P\) be a probability measure on \(L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)\) which is invariant under the action of translations and concentrated in \(\mathcal{A}_{1}\). Then there exists a sequence \(R \rightarrow\) \(+\infty\) and a sequence \(\left\{j_{R}\right\}_{R}\) of vector fields defined over \(K_{R}\) such that
\begin{itemize}
\item[-] There exists a finite subset \(\Lambda_{R}\) of the interior of \(K_{R}\) such that
\[
\begin{cases}\operatorname{curl} j_{R}=2 \pi \sum_{p \in \Lambda_{R}} \delta_{p}-1 & \text { in } K_{R} \\ j_{R} \cdot \tau=0 & \text { on } \partial K_{R} .\end{cases}
\]
\item[-] Letting \(P_{R}\) be the probability measure on \(L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)\) which is defined as the image of the normalized Lebesgue measure on \(K_{R}\) by \(x \mapsto j_{R}(x+\cdot)\) where \(j_{R}\) is extended periodically to the whole \(\mathbb{R}^{2}\), we have \(P_{R} \rightarrow P\) weakly as \(R \rightarrow \infty\).
\item[] \(-\limsup _{R \rightarrow \infty} \frac{W\left(j_{R}, \mathbf{1}_{K_{R}}\right)}{\left|K_{R}\right|} \leq \int W_{K}(j) d P(j)\).
\end{itemize}

\subsection*{4.1 A mass displacement result}

In this subsection, we show that even though the integrand in the definition of \(W\) is not bounded below, we can somehow reduce to that case by a "mass displacement" method, which is an adaptation of that of [SS3]. The situation is much simpler here due to the fact that all degrees are +1. It follows the same steps however, consisting in ball construction combined with mass displacement.

We begin with a ball construction argument à la Sandier and Jerrard Sa, Je]. For the sake of generality, we prove the result for an average density \(m\) which may depend on \(x\).

Proposition 4.6. Assume \(\operatorname{curl} j=\nu-m\) in the sense of distributions in some open set \(U\), where \(m \in L^{\infty}(U)\) and \(\nu=2 \pi \sum_{p \in \Lambda} \delta_{p}\) for some finite subset \(\Lambda\) of \(U\), and that \(j \in L_{\text {loc }}^{2}(U \backslash \Lambda)\). Let \(n=\# \Lambda\) and \(\eta_{0}>0\) be the minimal distance between points of \(\Lambda\). Then there exists for any \(r \in(0,1]\) a family of disjoint closed balls \(\mathcal{B}_{r}\) of total radius \(r\) covering \(\Lambda\) such that:
\begin{itemize}
\item[-] If \(\Lambda=\{p\}\) then \(\mathcal{B}_{r}=\{B(p, r)\}\).
\item[-] If \(r / n \leq \eta_{0}\), then \(\mathcal{B}_{r}=\left\{B\left(p, \frac{r}{n}\right)\right\}_{p \in \Lambda}\).
\item[-] The set \(\cup_{B \in \mathcal{B}_{r}} B\) is increasing as a function of \(r\). Moreover, for any \(\eta \leq r / n\), and every \(B \in \mathcal{B}_{r}\) such that \(B \subset U\) we have, letting \(d_{B}=\#(\Lambda \cap B)\),
\[
\frac{1}{2} \int_{B \backslash \cup_{p \in \Lambda} B(p, \eta)}|j|^{2} \geq \pi d_{B}\left(\log \frac{r}{n \eta}-\|m\|_{\infty} \frac{r^{2}}{2}\right) .
\]
\item[-] If \(B \in \mathcal{B}_{r}\) and \(\chi\) is a positive function with support in \(U\), then
\[
\int_{B \backslash \cup_{p \in \Lambda} B(p, \eta)} \chi|j|^{2}-2 \pi\left(\log \frac{r}{n \eta}-\|m\|_{\infty} \frac{r^{2}}{2}\right) \sum_{p \in B \cap \Lambda} \chi(p) \geq-2 r \nu(B)\|\nabla \chi\|_{\infty} .
\]
\end{itemize}
Proof of the first three items. We let \(M=\|m\|_{\infty}\). The first items are obtained by a standard ball construction argument à la Jerrard/Sandier. Since curl \(j=\nu-m\) we have for any circle \(C=\partial B\) of radius \(r(B)\) not intersecting \(\Lambda\), and letting \(d_{B}=\#(\Lambda \cap B)\),
\[
\int_{C} j \cdot \tau \geq \nu(B)-M \pi r_{B}^{2}=2 \pi d_{B}-M \pi r_{B}^{2}
\]
Using the Cauchy-Schwarz inequality and the fact that \(d_{B}\) is a nonnegative integer, we deduce that
\[
\int_{C}|j|^{2} \geq \frac{2 \pi}{r_{B}}\left(d_{B}\right)^{2}-2 \pi M d_{B} r_{B} \geq 2 \pi d_{B}\left(\frac{1}{r_{B}}-M r_{B}\right) .
\]

Define \(\mathcal{F}(x, r)=\int_{B(x, r)}|j|^{2}\). The above yields
\[
\frac{\partial \mathcal{F}}{\partial r} \geq 2 \pi d_{B}\left(\frac{1}{r_{B}}-M r_{B}\right) .
\]

In order to define \(\mathcal{B}_{r}\), we first fix a reference family of balls produced via a ball-growth. Set \(\eta_{1}=\min \left\{\eta_{0} / 3,1 /(n+1)\right\}\) and let \(\mathcal{B}_{0}=\left\{\bar{B}\left(p, \eta_{1}\right)\right\}_{p \in \Lambda}\). According to the definition of \(\eta_{0}\), we have that \(\mathcal{B}_{0}\) is a finite, disjoint collection of closed balls of total radius \(n \eta_{1}<1\). We
then apply Theorem 4.2 of [SS4] to \(\mathcal{B}_{0}\) to produce a family of collections \(\{\mathcal{B}(s)\}_{s \in\left[0, \log \frac{1}{n \eta_{1}}\right]}\), such that the total radius of the balls in \(\mathcal{B}(s)\) is \(r=n \eta_{1} e^{s}\). Then, given \(n \eta_{1}<r<1\) we may choose \(s=\log \frac{r}{n \eta_{1}}\) and write \(\mathcal{B}_{r}\) for \(\mathcal{B}(s)\). We then extend this reference family "backward" to radii smaller than \(n \eta_{1}\) by letting \(\mathcal{B}_{r}=\{\bar{B}(p, r / n)\}_{p \in \Lambda}\) for any \(0<r \leq n \eta_{1}\).

Since the balls in these collections never become tangent when \(r<n \eta_{1}\), for any \(\eta>0\) we may trivially view \(\{\mathcal{B}(s)\}_{s}\), where \(\mathcal{B}(s)=\mathcal{B}_{r}\), with \(r=n \eta e^{s}\) as having been generated by a ball-growth from \(\mathcal{B}(0)=\{\bar{B}(p, \eta)\}_{p \in \Lambda}\), i.e. satisfying all the results of Theorem 4.2 in [SS4]. Then each \(\mathcal{B}_{r}\) has total radius \(r\) and covers \(\Lambda\) and from Proposition 4.1 in [SS4] for every \(B \in \mathcal{B}_{r}=\mathcal{B}(s)\), with \(r=n \eta e^{s}\),
\[
\int_{B \backslash \cup_{p \in \Lambda} B(p, \eta)}|j|^{2} \geq \int_{0}^{s} \sum_{\substack{B^{\prime} \in \mathcal{B}(t) \\ B^{\prime} \subset B}} 2 \pi d_{B^{\prime}}\left(1-M r_{B^{\prime}}^{2}\right) d t
\]
Since the sum of the \(d_{B^{\prime}}\) 's is \(\#(B \cap \Lambda)\) and since the sum of the \(r_{B^{\prime}}\) 's is less than \(n \eta e^{t}\), we find
\[
\int_{B \backslash \cup_{p \in \Lambda} B(p, \eta)}|j|^{2} \geq 2 \pi d_{B} \int_{0}^{s}\left(1-M\left(n \eta e^{t}\right)^{2}\right) d t=2 \pi d_{B}\left(\log \frac{r}{n \eta}-M \frac{r^{2}-n^{2} \eta^{2}}{2}\right) .
\]
Since this is true for any \(0<\eta<r / n\), the first three items are satisfied. \(\square\)

Proof of the last item. Let \(B_{\eta}=B \backslash \cup_{p \in \Lambda} B(p, \eta)\). Then by the "layer-cake" theorem
\[
\int_{B_{\eta}} \chi|j|^{2}=\int_{0}^{+\infty}\left(\int_{B_{\eta} \cap\{\chi>t\}}|j|^{2}\right) d t .
\]

Now if \(a \in \Lambda \cap B\), then for any \(s \in(0, r]\) there exists a closed ball \(B_{a, s} \in \mathcal{B}_{s}\) containing \(a\). For \(t>0\) we call
\[
s(a, t)=\sup \left\{s \in(0,1], B_{a, s} \subset\{\chi>t\}\right\}
\]
if this set is nonempty, and let \(s(a, t)=0\) otherwise, i.e. if \(\chi(a) \leq t\). Then we let \(B_{a}^{t}=B_{a, s(a, t)}\). Note that \(a\) is not necessarily the center of \(B_{a}^{t}\), note also that \(s(a, t)\) bounds from above the radius of \(B_{a}^{t}\), but is not necessarily equal to it.

As noted above \(s(a, t)=0\) iff \(\chi(a) \leq t\) while if \(s(a, t) \in(0, r)\) then \(B_{a}^{t} \not \subset\{\chi>t\}\), otherwise there would exist \(s^{\prime}>s(a, t)\) such that \(B_{a, s^{\prime}} \subset\{\chi>t\}\), contradicting the definition of \(s(a, t)\). Thus, choosing \(y\) in \(B_{a}^{t} \backslash\{\chi>t\}\), we have
\[
\chi(a)-t \leq \chi(a)-\chi(y) \leq 2 s(a, t)\|\nabla \chi\|_{\infty} .
\]
Also, for any \(t \geq 0\) the collection \(\left\{B_{a}^{t}\right\}_{a}\), where \(a \in \Lambda\) and the \(a\) 's for which \(s(a, t)=0\) have been excluded, is disjoint. Indeed if \(a, b \in \Lambda\) and \(s(a, t) \geq s(b, t)\) then, since \(\mathcal{B}_{s(a, t)}\) is disjoint, the balls \(B_{a, s(a, t)}\) and \(B_{b, s(a, t)}\) are either equal or disjoint. If they are disjoint we note that \(s(a, t) \geq s(b, t)\) implies that \(B_{b, s(b, t)} \subset B_{b, s(a, t)}\) and therefore \(B_{b}^{t}=B_{b, s(b, t)}\) and \(B_{a}^{t}=B_{a, s(a, t)}\) are disjoint. If they are equal, then \(B_{b, s(a, t)} \subset E_{t} \cap B\) and therefore \(s(b, t) \geq s(a, t)\), which implies \(s(b, t)=s(a, t)\) and then \(B_{b}^{t}=B_{a}^{t}\).

Now assume that \(B^{\prime} \in\left\{B_{a}^{t}\right\}_{a}\) and let \(s\) be the common value of \(s(a, t)\) for \(a\) 's in \(B^{\prime} \cap \Lambda\) and \(n=\# \Lambda\). Then the previous item of the proposition yields for any \(\eta<\min \left(\eta_{0}, r / n\right)\) (but the inequality is trivially true if \(\eta>r / n\) ),
\[
\int_{B^{\prime} \backslash \cup_{p \in \Lambda} B(p, \eta)}|j|^{2} \geq \nu\left(B^{\prime}\right)\left(\log \frac{s}{n \eta}-M \frac{s^{2}}{2}\right)_{+} .
\]

We may rewrite the above as
\[
\int_{B^{\prime} \backslash \cup_{p \in \Lambda} B(p, \eta)}|j|^{2} \geq 2 \pi \sum_{a \in B^{\prime} \cap \Lambda}\left(\log \frac{s(a, t)}{n \eta}-M \frac{s(a, t)^{2}}{2}\right)_{+}
\]
and summing over \(B^{\prime} \in\left\{B_{a}^{t}\right\}_{a}\) we deduce, noting that the \(a\) 's for which \(s(a, t)=0\) do not contribute to the sum,
\[
\int_{B_{\eta} \cap\{\chi>t\}}|j|^{2} \geq 2 \pi \sum_{a \in B \cap \Lambda}\left(\log \frac{s(a, t)}{n \eta}-M \frac{s(a, t)^{2}}{2}\right)_{+} .
\]
Integrating the above in view of (4.9) yields, using (4.10) and the fact that \(s(a, t) \leq r\),
\[
\begin{aligned}
\int_{B_{\eta}} \chi|j|^{2} \geq 2 \pi \sum_{a \in B \cap \Lambda} \int_{0}^{\chi(a)} & \left(\log \frac{s(a, t)}{n \eta}-M \frac{s(a, t)^{2}}{2}\right)+d t \geq \\
& 2 \pi \sum_{a \in B \cap \Lambda} \int_{0}^{\chi(a)}\left(\log \frac{r}{n \eta}+\log \left(\frac{\chi(a)-t}{2 r\|\nabla \chi\|_{\infty}} \wedge 1\right)-M \frac{r^{2}}{2}\right) d t .
\end{aligned}
\]
The right-hand side is greater than
\[
2 \pi \sum_{a \in B \cap \Lambda}\left(\chi(a)\left(\log \frac{r}{n \eta}-M \frac{r^{2}}{2}\right)-2 r\|\nabla \chi\|_{\infty}\right),
\]
which proves the result. \(\square\)

We deduce a control of \(j\) by \(W\), which we point out is substantially improved in [ST] into a control in a critical Lorentz space.

Lemma 4.7. Let \(\chi\) be a positive function compactly supported in an open set \(U\) and assume that \(\operatorname{curl} j=\nu-m\) in
\[
\widehat{U}:=\{x \mid d(x, U)<1\}
\]
where \(\nu=2 \pi \sum_{p \in \Lambda} \delta_{p}\) for some finite subset \(\Lambda\) of \(\widehat{U}\). Then, there exists \(C>0\) universal and for any \(p \in[1,2), C_{p}>0\) depending only on \(p\), such that
\[
\int_{U} \chi^{p / 2}|j|^{p} \leq C\left(|U|+C_{p}\right)^{1-p / 2}\left(W(j, \chi)+n\left(\log n+\|m\|_{\infty}\right)\|\chi\|_{\infty}+n\|\nabla \chi\|_{\infty}\right)^{p / 2} .
\]
where \(n=\nu(\widehat{U}) / 2 \pi=\# \Lambda\).
Proof. We use an argument of M. Struwe [St]. Let \(M=\|m\|_{\infty}\). We construct as above balls \(\mathcal{B}_{r}\) in \(\widehat{U}\) and define for \(k \geq 1\) the set \(U_{k}=\mathcal{B}_{2^{-k}} \backslash \mathcal{B}_{2^{-(k+1)}}\) and \(U_{0}=\widehat{U} \backslash \mathcal{B}_{1 / 2}\). Then since \(\chi\) is supported in \(U\), we have by Hölder's inequality,
\[
\int_{U} \chi^{p / 2}|j|^{p}=\int_{\widehat{U}} \chi^{p / 2}|j|^{p}=\sum_{k=0}^{\infty} \int_{U_{k}} \chi^{p / 2}|j|^{p} \leq \sum_{k=0}^{\infty}\left|U_{k}\right|^{1-p / 2}\left(\int_{U_{k}} \chi|j|^{2}\right)^{p / 2} .
\]

For any given \(k \in \mathbb{N}\) and if \(\eta\) is small enough we have \(U_{k} \subset U_{\eta} \backslash\left(\mathcal{B}_{2^{-(k+1)}}\right)_{\eta}\), where we have written \(A_{\eta}=A \backslash \cup_{p \in \Lambda} B(p, \eta)\). For any ball \(B \in \mathcal{B}_{2^{-(k+1)}}\), if \(B\) intersects the support of \(\chi\) then \(B \subset \widehat{U}\) and thus the previous proposition yields
\[
\int_{B_{\eta}} \chi|j|^{2} \geq 2 \pi\left(\log \frac{2^{-(k+1)}}{n \eta}-C M\right) \sum_{p \in B \cap \Lambda} \chi(p)-C \nu(B)\|\nabla \chi\|_{\infty} .
\]
Summing over balls in \(\mathcal{B}_{2^{-(k+1)}}\) and subtracting from \(\int_{U_{\eta}} \chi|j|^{2}\) we find
\[
\int_{U_{k}} \chi|j|^{2} \leq \int_{U_{\eta}} \chi|j|^{2}-2 \pi\left(\log \frac{2^{-(k+1)}}{n \eta}-C M\right) \sum_{p \in U \cap \Lambda} \chi(p)+C \nu(U)\|\nabla \chi\|_{\infty} .
\]
Taking the limit \(\eta \rightarrow 0\) and plugging into (4.11) we find, recalling that \(n=\# \Lambda\),
\[
\int_{U} \chi^{p / 2}|j|^{p} \leq \sum_{k=0}^{\infty}\left|U_{k}\right|^{1-p / 2}\left(W(j, \chi)+C n(M+k+\log n)\|\chi\|_{\infty}+C n\|\nabla \chi\|_{\infty}\right)^{p / 2} .
\]
We have \(\left|U_{0}\right| \leq|U|\) while for \(k \geq 1\) we have \(\left|U_{k}\right| \leq C 2^{-k}\). It follows easily that for some \(C_{p}, C>0\),
\[
\int_{U} \chi^{p / 2}|j|^{p} \leq C\left(|U|+C_{p}\right)^{1-p / 2}\left(2 W(j, \chi)+n(\log n+M)\|\chi\|_{\infty}+n\|\nabla \chi\|_{\infty}\right)^{p / 2} .
\] \(\square\)

Lemma 4.8. Assume that \(m \in L^{\infty}\left(B_{R}\right)\) and \(\left\{\left(j_{n}, \nu_{n}\right)\right\}_{n}\) is a sequence in \(L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right) \times \mathcal{M}\) such that \(\nu_{n}\) restricted to \(B_{R}\) is of the form \(2 \pi \sum_{i} \delta_{a_{i}}\) for every \(n\), with div \(j_{n}=0\) and \(\operatorname{curl} j_{n}=\nu_{n}-m\), and which converges in the distributional sense to \((j, \nu)\) on \(B_{R}\).

Then \(\operatorname{div} j=0\) and \(\operatorname{curl} j=\nu-m\) on \(B_{R}\), where \(\nu\) is a locally finite sum of the form \(2 \pi \sum_{p \in \Lambda} d_{p} \delta_{p}\), where \(\Lambda\) is a discrete subset of \(B_{R}\) and \(d_{p} \in \mathbb{N}^{*}\). Moreover, if \(\chi \in C_{c}^{\infty}\left(B_{R}\right)\) is positive and \(\sup _{n} W\left(j_{n}, \chi\right)<+\infty\), then \(d_{p}=1\) for every \(p\) such that \(\chi(p) \neq 0\). In addition, for any smooth function \(\xi\) compactly supported in \(\{\chi>0\}\) we have
\[
\liminf _{n \rightarrow+\infty} W\left(j_{n}, \xi\right)=W(j, \xi) .
\]
Proof. This is essentially a consequence of the type of analysis of [BBH].
First, since \(\nu_{n}\) is positive for each \(n\), the distributional convergence of \(\left\{\nu_{n}\right\}_{n}\) is in fact a weak convergence of the measures, and \(\left\{\nu_{n}\right\}_{n}\) is locally bounded on \(B_{R}\), and we deduce that \(\nu\) is of the form \(2 \pi \sum_{p \in \Lambda} d_{p} \delta_{p}\) with \(d_{p} \in \mathbb{N}^{*}\). That \(\operatorname{div} j=0\) and \(\operatorname{curl} j=\nu-m\) on \(B_{R}\) follows by passing to the limit in the corresponding equations satisfied by \(j_{n}, \nu_{n}\).

Now assume \(\sup _{n} W\left(j_{n}, \chi\right)<+\infty\), let \(U\) be an open set compactly included in \(B_{R}\) and containing the support of \(\chi\), and choose \(\eta>0\). Let \(U_{\eta}=U \backslash \cup_{p \in \Lambda} B(p, \eta)\). If \(n\) is large enough depending on \(\eta\) we have \(\Lambda_{n} \cap U_{\eta}=\varnothing\) hence \(\operatorname{div}\left(j-j_{n}\right)=\operatorname{curl}\left(j-j_{n}\right)=0\) in \(U_{\eta}\). Elliptic regularity then implies that \(j_{n} \rightarrow j\) in \(C^{k}\left(U_{2 \eta}\right)\) for any \(k \in \mathbb{N}\) and thus we have convergence in \(C_{\text {loc }}^{k}\left(B_{R} \backslash \Lambda\right)\). In particular we have for any \(\rho>0\)
\[
\lim _{n \rightarrow \infty} \frac{1}{2} \int_{U_{\rho}} \chi\left|j_{n}\right|^{2}=\frac{1}{2} \int_{U_{\rho}} \chi|j|^{2} .
\]

We choose \(\rho\) small enough so that the balls \(B(p, \rho)\) for \(p \in \Lambda \cap U\) are disjoint. Then for each \(p \in \Lambda \cap U\) and \(n\) large enough, there are exactly \(d_{p} \geq 1\) points \(p_{n}^{1}, \ldots, p_{n}^{d_{p}}\) in \(\Lambda_{n} \cap B(p, \rho)\), and these points converge to \(p\). We apply Proposition 4.6 to \(\left(j_{n}, \nu_{n}\right)\) in \(B(p, \rho)\), with \(r=\rho^{2}\). We deduce the existence of a family of balls \(\mathcal{B}_{n}\) of total radius \(\rho^{2}\) containing the points \(p_{n}^{k}\) and such that for \(\eta>0\) small enough
\[
\int_{\mathcal{B}_{n} \backslash \cup_{k} B\left(p_{n}^{k}, \eta\right)} \chi\left|j_{n}\right|^{2}-2 \pi\left(\log \frac{\rho^{2}}{d_{p} \eta}-C M\right) \sum_{k=1}^{d_{p}} \chi\left(p_{n}^{k}\right) \geq-C d_{p} \rho^{2}\|\nabla \chi\|_{\infty} .
\]
Moreover, since the \(p_{n}^{k}\) 's converge to \(p\) as \(n \rightarrow+\infty\), if \(n\) is chosen large enough then they are at distance less than \(\rho^{2}\) from \(p\) hence \(\mathcal{B}_{n} \subset B\left(p, 2 \rho^{2}\right)\). Using (4.8) to bound from below \(\int_{\partial B(p, t)}\left|j_{n}\right|^{2}\) for \(2 \rho^{2}<t<\rho\), we find
\[
\frac{1}{2} \int_{B(p, \rho) \backslash \mathcal{B}_{n}} \chi\left|j_{n}\right|^{2} \geq \frac{1}{2}\left(\min _{B(p, \rho)} \chi\right) \int_{B(p, \rho) \backslash \mathcal{B}_{n}}\left|j_{n}\right|^{2} \geq \pi\left(\min _{B(p, \rho)} \chi\right) d_{p}^{2} \log \frac{\rho}{2 \rho^{2}}-C d_{p} \rho .
\]
Also, since on \(B(p, \rho)\) we have \(\min _{B(p, \rho)} \chi \geq \chi-2 \rho\|\nabla \chi\|_{\infty}\), we may write
\[
\left(\min _{B(p, \rho)} \chi\right) d_{p}^{2} \geq \sum_{k} \chi\left(p_{n}^{k}\right)+\chi(p)\left(d_{p}^{2}-d_{p}\right)-C \rho d_{p}^{2}\|\nabla \chi\|_{\infty} .
\]
Putting together the above lower bounds, replacing \(\chi\left(p_{n}^{k}\right)\) by \(\chi(p)-C \rho\|\nabla \chi\|_{\infty}\), and summing with respect to \(k\) and \(p\), we deduce
\[
\begin{aligned}
& \frac{1}{2} \int_{U \backslash \cup_{p \in \Lambda_{n}} B(p, \eta)} \chi\left|j_{n}\right|^{2} \geq \frac{1}{2} \int_{U_{\rho}} \chi\left|j_{n}\right|^{2}+\pi \log \frac{\rho^{2}}{\eta} \sum_{p \in \Lambda_{n}} \chi(p)+\pi \log \frac{\rho}{2 \rho^{2}} \sum_{p \in \Lambda_{n}} \chi(p) \\
& \quad+\pi \log \frac{\rho}{2 \rho^{2}} \sum_{p \in \Lambda}\left(d_{p}^{2}-d_{p}\right) \chi(p)-C \sum_{p \in \Lambda} d_{p}\left(\log d_{p}+1\right) C(\chi)-C \rho \log \frac{1}{2 \rho} \sum_{p \in \Lambda} d_{p}^{2} C(\chi),
\end{aligned}
\]
where \(C(\chi)\) denotes a constant depending only on the function \(\chi\) and possibly on \(M\). Adding \(\pi \log \eta \sum_{p} \chi(p)\) on both sides and passing to the limit \(\eta \rightarrow 0\) we find
\[
W\left(j_{n}, \chi\right) \geq \frac{1}{2} \int_{U_{\rho}} \chi\left|j_{n}\right|^{2}+\pi \log \frac{\rho}{2} \sum_{p \in \Lambda_{n}} \chi(p)+\pi \log \frac{1}{2 \rho} \sum_{p \in \Lambda}\left(d_{p}^{2}-d_{p}\right) \chi(p)-R
\]
where the error term \(R\) is bounded independently of \(\rho \in(0,1], n\). This inequality is true for \(n\) large enough, but the left-hand side was assumed to be bounded above independently of \(n\), hence the right-hand side is bounded above independently of \(\rho, n\), which can only be true if \(\left(d_{p}{ }^{2}-d_{p}-1\right) \chi(p) \leq 0\) for every \(p \in \Lambda\), i.e. (since \(d_{p}\) is a nonzero integer) if \(d_{p}=1\) for every \(p \in \Lambda\) such that \(\chi(p) \neq 0\).

We now prove that \(\liminf _{n \rightarrow+\infty} W\left(j_{n}, \xi\right)=W(j, \xi)\) if \(\operatorname{Supp}(\xi) \subset\{\chi>0\}\). For this we note that since \(j_{n} \rightarrow j\) in \(C_{\text {loc }}^{k}\left(B_{R} \backslash \Lambda\right)\), then for any \(\rho>0\) we have
\[
I\left(j_{n}, \rho\right):=\frac{1}{2} \int_{U_{\rho}} \xi\left|j_{n}\right|^{2}+\pi \sum_{p \in \Lambda_{n}} \xi(p) \log \rho \xrightarrow{n \rightarrow+\infty} I(j, \rho) .
\]

Then, the convergence of \(W\left(j_{n}, \xi\right)\) to \(W(j, \xi)\) will follow if we may reverse the limits \(n \rightarrow \infty\) and \(\rho \rightarrow 0\), which is the case provided for instance that \(I\left(j_{n}, \rho\right)\) tends to \(W\left(j_{n}, \xi\right)\) as \(\rho \rightarrow 0\) uniformly with respect to \(n\).

We prove this fact. Denote by \(\left\{p_{1}, \ldots, p_{k}\right\}\) the set \(\Lambda \cap \operatorname{Supp}(\xi)\). We know already that the points are distinct hence there exist a neighborhood \(\mathcal{V}\) of \(\operatorname{Supp}(\xi)\) and \(k\) sequences \(\left\{p_{i}^{n}\right\}_{n}\), \(1 \leq i \leq k\) such that \(\Lambda_{n} \cap \mathcal{V}=\left\{p_{i}^{n}\right\}_{i}\) and such that \(p_{i}^{n} \rightarrow p_{i}\) as \(n \rightarrow+\infty\). There exists \(N_{0}\) such that if \(n>N_{0}\) then \(\left|p_{i}^{n}-p_{i}\right|<\rho_{0}\) when \(i \neq j\), where \(\rho_{0}=\frac{1}{4} m i n_{i \neq j}\left|p_{i}-p_{j}\right|\).

Now choose \(\rho_{1}<\rho_{2}<\rho_{0}\) and \(n>N_{0}\). We have \(j_{n}=-\nabla^{\perp} H_{n}\), where \(-\Delta H_{n}=2 \pi \delta_{p_{i}^{n}}-m\) in \(B\left(p_{i}^{n}, 2 \rho_{0}\right)\) with \(\|m\|_{\infty}<M\). Then \(H_{n}=\log \left|\cdot-p_{i}^{n}\right|+H_{i, n}\), where \(H_{i, n}\) is bounded by a constant independent of \(n\) in \(C^{1}\left(B\left(p_{i}^{n}, \rho\right)\right)\). It follows straightforwardly by writing \(\left|j_{n}\right|^{2}=\left|\nabla \log +\nabla H_{i, n}\right|^{2}\), expanding and estimating each term, that
\[
\left.\left.\left|\frac{1}{2} \int_{B\left(p_{i}^{n}, \rho_{2}\right) \backslash B\left(p_{i}^{n}, \rho_{1}\right)} \xi\right| j_{n}\right|^{2}-\pi \xi\left(p_{i}^{n}\right) \log \frac{\rho_{2}}{\rho_{1}} \right\rvert\, \leq C \rho_{2}\|\nabla \xi\|_{\infty}+C \sqrt{\rho_{2}}\|\xi\|_{\infty},
\]
where \(C\) is independent of \(n \leq N_{0}\). The left-hand side is nothing but \(\left|I\left(j_{n}, \rho_{2}\right)-I\left(j_{n}, \rho_{1}\right)\right|\) thus we have proved the uniform convergence w.r.t. \(n\) of \(I\left(j_{n}, \rho\right)\) as \(\rho \rightarrow 0\), and then it follows that \(W\left(j_{n}, \xi\right) \rightarrow W(j, \xi)\). \(\square\)

The energy density defining \(W,|j|^{2}+\log \eta \sum_{p} \delta_{p}\) has no sign, which makes it impossible to apply directly Theorem 3 to it. We now show that it can be modified into a density bounded below by a constant, using again the mass displacement method introduced in [SS3] (but in a simpler setting), that is by absorbing the negative part into the positive part while making a controlled error.

The next proposition summarizes the properties of the modified density \(g\).
Proposition 4.9. Assume \(U \subset \mathbb{R}^{2}\) is open and \((j, \nu)\) are such that \(\nu=2 \pi \sum_{p \in \Lambda} \delta_{p}\) for some finite subset \(\Lambda\) of \(\widehat{U}\) and \(\operatorname{curl} j=\nu-m, \operatorname{div} j=0\) in \(\widehat{U}\), where \(m \in L^{\infty}(\widehat{U})\). Then there exists a measure \(g\) supported on \(\widehat{U}\) and such that
\begin{itemize}
\item[-] \(g \geq-C\left(\|m\|_{\infty}^{2}+1\right)\) on \(\widehat{U}\), where \(C\) is a universal constant.
\item[-] For any function \(\chi\) compactly supported in \(U\) we have
\[
\left|W(j, \chi)-\int \chi d g\right| \leq C n\left(\log n+\|m\|_{\infty}\right)\|\nabla \chi\|_{\infty},
\]
where \(n=\#\{p \in \Lambda \mid B(p, C) \cap \operatorname{Supp}(\nabla \chi) \neq \varnothing\}\) and \(C\) is universal.
\item[-] For any \(E \subset U\),
\[
\#(\Lambda \cap E) \leq C\left(1+\|m\|_{\infty}^{2}|\widehat{E}|+g(\widehat{E})\right),
\]
where \(C\) is universal.
\end{itemize}

