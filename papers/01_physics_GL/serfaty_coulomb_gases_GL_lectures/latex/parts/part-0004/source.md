We now indicate the ingredients of the proof (details can be found in [SS6 SS7]).
Proof. 1. The main point is to show that \(\left\{P_{\varepsilon}\right\}_{\varepsilon}\) is tight, i.e. for any \(\eta>0\) there exists a compact set \(K_{\eta}\) such that \(P_{\varepsilon}\left(K_{\eta}\right) \geq 1-\eta\) for small \(\varepsilon\). This comes as a consequence of the assumption that \(\left\{F_{\varepsilon}\left(u_{\varepsilon}\right)\right\}_{\varepsilon}\) is bounded and the coercivity assumption (ii) on the functionals. The fact that the first marginal is the normalized Lebesgue measure is obvious since it is true for each \(P_{\varepsilon}\) and thus remains true in the limit.
2. The invariance by \(T_{\lambda}\) is a straightforward consequence of the definition of \(P_{\varepsilon}\). Consider a test-function \(\Phi \in C^{0}(\Omega \times X)\) and \(\lambda \in \mathbb{R}^{d}\). On the one hand :
\[
\lim _{\varepsilon \rightarrow 0} f_{\Omega} \Phi\left(x, \theta_{\frac{x}{\varepsilon}+\lambda} u_{\varepsilon}\right) d x=\lim _{\varepsilon \rightarrow 0} f_{\Omega} \Phi\left(x, \theta_{\frac{x}{\varepsilon}} u_{\varepsilon}\right) d x
\]
because \(\frac{x}{\varepsilon}+\lambda \approx \frac{x}{\varepsilon}\) for any \(\lambda\) fixed when \(\varepsilon\) goes to zero (this uses the assumption (5.2)). But on the other hand, for any \(\lambda\), we have by definition of \(P_{\varepsilon}\),
\[
\lim _{\varepsilon \rightarrow 0} f_{\Omega} \Phi\left(x, \theta_{\frac{x}{\varepsilon}+\lambda} u_{\varepsilon}\right) d x=\lim _{\varepsilon \rightarrow 0} \int \Phi\left(x, \theta_{\lambda} u\right) d P_{\varepsilon}(x, u)=\int \Phi\left(x, \theta_{\lambda} u\right) d P(x, u)
\]
We deduce that we must have, for all continuous \(\Phi\),
\[
\int \Phi\left(x, \theta_{\lambda} u\right) d P=\int \Phi(x, u) d P
\]
which exactly means that \(P\) is \(T_{\lambda}\)-invariant.
3. This is a rather direct consequence of the definition of \(P_{\varepsilon}\).
4. This is a result that uses the fine topological information provided by assumptions (ii), and combines it with the weak convergence of \(P_{\varepsilon}\) to \(P\), assumption (i) and Fatou's lemma, cf. SS6, Lemma 2.2]. \(\square\)

As desired, this result provides a lower bound on functionals of the type \(F_{\varepsilon}\left(u_{\varepsilon}\right)\), which is expressed in terms of the probability \(P\), i.e. in terms of the limits of \(u_{\varepsilon}\). As a corollary, it implies the weaker result of lower bound of \(F_{\varepsilon}\) by a number :
\[
\liminf _{\varepsilon \rightarrow 0} F_{\varepsilon}\left(u_{\varepsilon}\right) \geq \int \inf _{u} f^{*}(x, u) d P(x, u)=\int_{\Omega} \inf _{u} f^{*}(x, u) d x .
\]
The minimization of the function \(f^{*}\) is similar to a "cell problem" in homogenization (cf. e.g. BraDef]).

Once this result is proved, it remains to show, if possible, that such a lower bound is sharp, which requires constructing a family \(\left\{u_{\varepsilon}\right\}\) such that
\[
\left.\limsup _{\varepsilon \rightarrow 0} F_{\varepsilon}\left(u_{\varepsilon}\right) \leq f_{\Omega} \inf f^{*}(x, \cdot)\right) d x .
\]
This certainly requires at least that the \(\Gamma\)-liminf relation in assumption (i) be also a \(\Gamma\)-limsup, i.e. that there exist recovery sequences. This really depends on the specifics of the local functionals. If (5.10) can be shown, then, just as in Proposition 2.6, comparing (5.9) and (5.10) implies that if \(u_{\varepsilon}\) minimize \(F_{\varepsilon}\) for every \(\varepsilon\) and \(\min F_{\varepsilon}\) is bounded, then letting \(P\) be as in Theorem 5.2, we must have
\[
P-a . e .(x, u), u \text { minimizes the local functional } f^{*}(x, \cdot) \text {. }
\]

We will next see how to apply this abstract result in the context of the Coulomb gas Hamiltonian. It has also been used for vortices in Ginzburg-Landau in [SS6], as we will see in Chapter 10, and droplets in the Ohta-Kawasaki model [GMS2]. In all these cases, we were able to conclude because the corresponding upper bound (5.10) turned out to be provable.

\subsection*{5.2 Next order lower bound for the Coulomb gas Hamiltonian}

\subsection*{5.2.1 Assumptions}

To conclude with our final results in Chapter 6 we will make additional assumptions on \(V\) which we already state :
\begin{itemize}
\item[1.] the strongest ones made in Chapter 2 i.e. that \(V\) is continuous, finite-valued and satisfies (A3)-(A4). This in particular guarantees that the equilibrium measure \(\mu_{0}\) exists and has compact support.
\end{itemize}
\begin{itemize}
\item[2.] (A5) The support \(\Sigma\) of the equilibrium measure has a \(C^{1}\) boundary.
\item[3.] (A6) The equilibrium measure \(\mu_{0}\) has an \(L^{\infty}\) density which is bounded below of class \(C^{1}\) on its support :
\[
\mu_{0}(x)=m_{0}(x) \mathbf{1}_{\Sigma}(x) d x
\]
where \(\Sigma\) is the support of \(\mu_{0}\) and \(m_{0} \in C^{1}(\Sigma) \cap L^{\infty}\left(\mathbb{R}^{d}\right)\) is its density, which satisfies
\[
0<\underline{m} \leq m_{0} \leq \bar{m} .
\]
\end{itemize}
Again, by abuse of notation, we will confuse \(m_{0}(x)\) and \(\mu_{0}(x)\).
If \(V\) is smooth enough, these assumptions are sufficiently generic. They are nonempty: an easy example is the case when \(V\) is a multiple of \(|x|^{2}\) and \(\mu_{0}\) is a multiple of the characteristic function of a ball (see Example 2 in Chapter 2) - in fact any \(V\) positive quadratic works as well. Recall also that from Proposition 2.22 when \(V\) is \(C^{2} \mu_{0}\) is a measure with density \(m_{0}=\left(\frac{1}{2} \Delta V \mathbf{1}_{\omega}\right) \in L^{\infty}\), thus if \(\Delta V\) is bounded below by a positive constant, (5.12) is satisfied. If in addition \(V\) is \(C^{3}\) on \(\Sigma\), then \(\mu_{0}\) is \(C^{1}\) in \(\Sigma\) and (A6) is fully satisfied. This strong assumption is assumed mostly for convenience, to simplify our upper bound construction. For the lower bound, the assumption that \(\mu_{0} \in C^{0}(\Sigma)\) (and probably even less) suffices. Note that when (A6) holds, by continuity of \(\Delta V, \Sigma\) and the coincidence set \(\omega\) must coincide.

The assumption (A5) can be investigated in light of the regularity theory for the obstacle problem, for which \(C^{1}\) regularity of the boundary of the coincidence set is generic in some sense in dimension 2 Sc, Mon , or is true if the coincidence set if convex. Note also that a result KN Isa shows that if the boundary of the coincidence set is \(C^{1}\), it is in fact analytic. Again, weaker conditions should suffice.

\subsection*{5.2.2 Lower bound}

As already mentioned, we now return to Proposition 3.6, in order to extract \(\mathcal{W}\) as a limiting lower bound, using the abstract framework of Section 5.1.

In view of the results of Proposition 3.3, in order to bound from below \(H_{n}\) at the next order, it suffices to bound from below \(\mathcal{H}_{n}\) and by monotonicity in \(\eta\) to bound from below \(\frac{1}{n} \int_{\mathbb{R}^{d}}\left|\nabla h_{n, \eta}^{\prime}\right|^{2}\), where \(h_{n, \eta}^{\prime}\) is given by (3.22). This will be done according to the scheme of Section 5.1. We first consider \(\eta\) as fixed and let \(n \rightarrow \infty\), and later let \(\eta \rightarrow 0\). The setup to use the abstract framework is to take \(\Omega=\Sigma\), \(X=L_{\text {loc }}^{q}\left(\mathbb{R}^{d}, \mathbb{R}^{d}\right)\) for some \(q<\frac{d}{d-1}\), and \(\varepsilon=n^{-1 / d}\). Assumption (A5) ensures in particular that the condition (5.2) is satisfied.

We wish to obtain lower bounds for sequences of configurations \(\left(x_{1}, \ldots, x_{n}\right)\). In all that follows, the configuration depends implicitly on \(n\), i.e. we mean \(\left(x_{1, n}, \ldots, x_{n, n}\right)\) but drop the second index in the notation. The main lower bound result that we obtain with the method outlined above is :

Theorem 5.3 (Lower bound at next order for the Coulomb gas Hamiltonian). Assume that \(V\) is continuous and such that the equilibrium measure \(\mu_{0}\) exists and
satisfies (A5)-(A 6). For any \(x_{1}, \ldots, x_{n} \in \mathbb{R}^{d}\), let \(h_{n}^{\prime}=g *\left(\sum_{i=1}^{n} \delta_{x_{i}^{\prime}}-\mu_{0}^{\prime}\right)\) as in (3.30). Let \(P_{n} \in \mathcal{P}(\Sigma \times X)\) be the push-forward of the normalized Lebesgue measure on \(\Sigma\) by
\[
x \mapsto\left(x, \nabla h_{n}^{\prime}\left(n^{1 / d} x+\cdot\right)\right) .
\]
Assume \(\mathcal{H}_{n}\left(x_{1}^{\prime}, \ldots, x_{n}^{\prime}\right) \leq C n\) for some constant \(C\) independent of \(n\), where \(\mathcal{H}_{n}\) is as in (3.26). Then, up to extraction of a subsequence, \(P_{n}\) converges weakly in the sense of probabilities to a probability measure \(P \in \mathcal{P}(\Sigma \times X)\) such that
\begin{itemize}
\item[(i)] \(P\) is translation-invariant, and its first marginal is the normalized Lebesgue measure on \(\Sigma\).
\item[(ii)] For P-almost every \((x, E), E\) belongs to the class \(\overline{\mathcal{A}}_{\mu_{0}(x)}\).
\item[(iii)] We have the following \(\Gamma-\liminf\) inequality :
\[
\liminf _{n \rightarrow+\infty} \frac{1}{n} \mathcal{H}_{n}\left(x_{1}^{\prime}, \ldots, x_{n}^{\prime}\right) \geq \widetilde{\mathcal{W}}(P),
\]
where \(\widetilde{\mathcal{W}}\) is defined over the set of probability measures \(P \in \mathcal{P}(\Sigma \times X)\) satisfying (i) and (ii) by
\[
\widetilde{\mathcal{W}}(P):=\frac{|\Sigma|}{c_{d}} \int \mathcal{W}(E) d P(x, E) .
\]
\end{itemize}

This result was proven in this form in RouSe. The same also holds with \(\mathcal{W}\) replaced by \(W\) in dimension \(d=2\), as was previously proven in SS7, and also in dimension \(d=1\) in SS8.

One may guess the value of the minimum of \(\widetilde{W}\) on its domain of definition: by property (i) on \(P\), we have
\[
\min \widetilde{\mathcal{W}} \geq \frac{|\Sigma|}{c_{d}} \int\left(\min _{\overline{\mathcal{A}}_{\mu_{0}(x)}} \mathcal{W}\right) d P(x, E)=\frac{1}{c_{d}} \int_{\Sigma}\left(\min _{\overline{\mathcal{A}}_{\mu_{0}(x)}} \mathcal{W}\right) d x,
\]
and by the scaling relations (4.14) and (4.15), we thus get
\[
\begin{aligned}
\min \widetilde{\mathcal{W}} \geq \xi_{d}:=\frac{1}{c_{d}} & \int_{\Sigma} \min _{\overline{\mathcal{A}}_{\mu_{0}(x)}} \mathcal{W} d x \\
= & \begin{cases}\frac{1}{c_{d}}\left(\int_{\Sigma} \mu_{0}^{2-2 / d}(x) d x\right) \min _{\overline{\mathcal{A}}_{1}} \mathcal{W} & \text { for } d \geq 3 \\
\frac{1}{2 \pi} \min _{\overline{\mathcal{A}}_{1}} \mathcal{W}-\frac{1}{2} \int_{\Sigma} \mu_{0}(x) \log \mu_{0}(x) d x & \text { for } d=2 .\end{cases}
\end{aligned}
\]
It turns out, as we will see below, that these inequalities are equalities. In view of the splitting formula in Proposition 3.3, and dropping the term \(\sum_{i} \zeta\left(x_{i}\right)\) which is always nonnegative, Theorem 5.3 has the following

Corollary 5.3. We have
\[
\liminf _{n \rightarrow+\infty} n^{2 / d-2}\left(\min H_{n}-n^{2} I\left(\mu_{0}\right)+\left(\frac{n}{2} \log n\right) \mathbf{1}_{d=2}\right) \geq \xi_{d},
\]
where \(\xi_{d}\) is as in (5.16).
Proof of the theorem. As announced, we apply the abstract framework of Section 5.1 for fixed \(\eta\). We will need the following notation : given a gradient vector field \(E=\nabla h\) satisfying a relation of the form
\[
-\operatorname{div} E=c_{d}\left(\sum_{p \in \Lambda} N_{p} \delta_{p}-\mu(x)\right) \text { in } \mathbb{R}^{d},
\]
whether an element of \(\overline{\mathcal{A}}_{m}\), or the gradient of a potential defined by (3.5), we define \(E_{\eta}\) to be as in (4.5), and we denote by \(\Phi_{\eta}\) the map \(E \mapsto E_{\eta}\), which to a vector field corresponding to singular charges assigns the vector field corresponding to smeared out charges.

Let us define \(P_{n, \eta}\) as the push-forward of the normalized Lebesgue measure on \(\Sigma\) by the map
\[
x \mapsto\left(x, \nabla h_{n, \eta}^{\prime}\left(n^{1 / d} x+\cdot\right)\right) .
\]
In other terms, \(P_{n, \eta}\) is the push-forward of \(P_{n}\) by \(\Phi_{\eta}\). Then, we take \(\chi\) to be a nonnegative cut-off function supported in \(B(0,1)\) and of integral 1 , and set
\[
f_{n}(x, E)=\left\{\begin{array}{cl}
\int \chi(y)|E|^{2}(y) d y & \text { if } E=\nabla h_{n, \eta}^{\prime}\left(n^{1 / d} x+\cdot\right) \\
+\infty & \text { otherwise } .
\end{array}\right.
\]
This gives the "local" energy at the small scale. The definition ensures that we only consider a class of vector fields that are of the interesting form.

We then let \(F_{n}(E)\) be given, as in Theorem 5.2, by
\[
F_{n}(E)=f_{\Sigma} f_{n}\left(x, \theta_{n^{1 / d} x} E\right) d x
\]
and we may observe that by Fubini's theorem and a change of variables,
\[
\begin{aligned}
\left.F_{n}(E)=\frac{1}{|\Sigma|} \int_{\mathbb{R}^{d}} \int_{\Sigma} \chi(y) \right\rvert\, \nabla h_{n, \eta}^{\prime}\left(n^{1 / d} x\right. & +y)\left.\right|^{2} d x d y \\
& \leq \frac{1}{n|\Sigma|} \int_{\mathbb{R}^{d}} \int_{\mathbb{R}^{d}}\left|\nabla h_{n, \eta}^{\prime}(z)\right|^{2} \chi(y) d y d z
\end{aligned}
\]
Since \(\int \chi=1\), it follows that
\[
\frac{1}{n} \int_{\mathbb{R}^{d}}\left|\nabla h_{n, \eta}^{\prime}\right|^{2} \geq|\Sigma| F_{n}(E)
\]
so in order to bound from below \(\frac{1}{n} \int_{\mathbb{R}^{d}}\left|\nabla h_{n, \eta}^{\prime}\right|^{2}\) as desired, it does suffice to bound from below \(F_{n}\), which will be done via Theorem 5.2.

To do so, we have to check the three assumptions (i)-(ii) stated in Section 5.1. First, it is true that the energies \(f_{n}\) are nonnegative, this gives the condition (i). To check condition (ii), we use the following lemma

Lemma 5.4 (Weak compactness of local electric fields).
Let \(h_{n, \eta}^{\prime}\) be as above, and let \(\nu_{n}^{\prime}=\sum_{i=1}^{n} \delta_{x_{i}^{\prime}}\). Assume that for every \(R>1\) and for some \(\eta \in(0,1)\), we have
\[
\sup _{n} \int_{K_{R}}\left|\nabla h_{n, \eta}^{\prime}\left(n^{1 / d} \underline{x_{n}}+\cdot\right)\right|^{2} \leq C_{\eta, R},
\]
and \(\underline{x_{n}} \rightarrow x \in \mathbb{R}^{d}\) as \(n \rightarrow \infty\) (a sequence of blow-up centers). Then \(\left\{\nu_{n}^{\prime}\left(n^{1 / d} \underline{x_{n}}+\right.\right.\) \(\cdot)\}_{n}\) is locally bounded and up to extraction converges weakly as \(n \rightarrow \infty\) in the sense of measures to
\[
\nu=\sum_{p \in \Lambda} N_{p} \delta_{p}
\]
where \(\Lambda\) is a discrete set of \(\mathbb{R}^{d}\) and \(N_{p} \in \mathbb{N}^{*}\). In addition, there exists \(E \in\) \(L_{\mathrm{loc}}^{q}\left(\mathbb{R}^{d}, \mathbb{R}^{d}\right), q<\frac{d}{d-1}, E_{\eta} \in L_{\mathrm{loc}}^{2}\left(\mathbb{R}^{d}, \mathbb{R}^{d}\right)\), with \(E_{\eta}=\Phi_{\eta}(E)\), such that, up to extraction, as \(n \rightarrow \infty\),
\[
\begin{gathered}
\nabla h_{n}^{\prime}\left(n^{1 / d} \underline{x_{n}}+\cdot\right) \rightharpoonup E \text { weakly in } L_{\mathrm{loc}}^{q}\left(\mathbb{R}^{d}, \mathbb{R}^{d}\right) \text { for } q<\frac{d}{d-1} \\
\nabla h_{n, \eta}^{\prime}\left(n^{1 / d} \underline{x_{n}}+\cdot\right) \rightharpoonup E_{\eta} \text { weakly in } L_{\mathrm{loc}}^{2}\left(\mathbb{R}^{d}, \mathbb{R}^{d}\right) .
\end{gathered}
\]
Moreover \(E\) is the gradient of a function \(h\), and if \(x \notin \partial \Sigma\), we have
\[
-\Delta h=c_{d}\left(\nu-\mu_{0}(x)\right) \quad \text { in } \mathbb{R}^{d}
\]
hence \(E \in \overline{\mathcal{A}}_{\mu_{0}(x)}\).
Proof. First, from (5.19) and (3.30), exactly as in the proof of (4.19) we have that for some \(t \in(R-1, R)\), for every \(n\),
\[
\left|\int_{K_{t}} \sum_{i} \delta_{x_{i}^{\prime}}^{(\eta)}\left(n^{1 / d} \underline{x_{n}}+x^{\prime}\right)-\int_{K_{t}} \mu_{0}\left(\underline{x_{n}}+n^{-1 / d} x^{\prime}\right) d x^{\prime}\right| \leq C_{\eta, R},
\]
for some constant depending only on \(\eta\) and \(R\). It follows that, letting \(\underline{\nu_{n}^{\prime}}:=\) \(\nu_{n}^{\prime}\left(n^{1 / d} \underline{x_{n}}+\cdot\right)\), we have
\[
\underline{\nu_{n}^{\prime}}\left(K_{R-1}\right) \leq C_{d}\left\|\mu_{0}\right\|_{L^{\infty}} R^{d}+C_{\eta, R} .
\]
This establishes that \(\left\{\underline{\nu_{n}^{\prime}}\right\}\) is locally bounded independently of \(n\). In view of the form of \(\underline{\nu_{n}^{\prime}}\), its limit can only be of the form \(\nu=\sum_{p \in \Lambda} N_{p} \delta_{p}\), where \(N_{p}\) are positive integers and \(\Lambda\) is a discrete set in \(\mathbb{R}^{d}\).

Up to a further extraction we also have (5.21) by (5.19) and weak compactness of \(\nabla h_{n, \eta}^{\prime}\) in \(L_{\text {loc }}^{2}\). The compactness and convergence (5.20) follow from Lemma 3.10 The weak local convergences of both \(\nu_{n}^{\prime}\) and \(\nabla h_{n}^{\prime}\left(n^{1 / d} \underline{x_{n}}+\cdot\right)\) together with the continuity of \(\mu_{0}\) away from \(\partial \Sigma\) (cf. \((\mathbf{A} \overline{\mathbf{6}})\) ), imply after passing to the limit in
\[
-\Delta h_{n}^{\prime}\left(n^{1 / d} \underline{x_{n}}+\cdot\right)=c_{d}\left(\underline{\nu_{n}^{\prime}}-\mu_{0}\left(\underline{x_{n}}+n^{-1 / d} \cdot\right)\right)
\]
(which is obtained by centering (3.21) around \(\underline{x_{n}}\) ) that \(E\) must be a gradient and that (5.22) holds. Finally \(E_{\eta}=\Phi_{\eta}(E)\) because one may check that \(\Phi_{\eta}\) commutes with the weak convergence in \(L_{\text {loc }}^{q}\left(\mathbb{R}^{d}, \mathbb{R}^{d}\right)\) for the \(\nabla h_{n}^{\prime}\left(n^{1 / d} \underline{x_{n}}+\cdot\right)\) described above. \(\square\)

To check condition (ii), let us thus assume that
\[
\forall R>0, \quad \limsup _{n \rightarrow+\infty} \int_{K_{R}} f_{n}\left(T_{\lambda}^{n}\left(\underline{x_{n}}, Y_{n}\right)\right) d \lambda<\infty, \quad \underline{x_{n}} \in \Sigma .
\]
By definition of \(f_{n}\), this condition is equivalent to
\[
\forall R>0, \forall n \geq n_{0}, Y_{n}=\nabla h_{n, \eta}^{\prime}\left(n^{1 / d} \underline{x_{n}}+\cdot\right) \text { and } \limsup _{n \rightarrow+\infty} \int \chi * \mathbf{1}_{K_{R}}\left|Y_{n}\right|^{2}<+\infty, \underline{x_{n}} \in \Sigma .
\]
This implies the assumption of Lemma 5.4. We may also assume, up to extraction of a subsequence that \(\underline{x_{n}} \rightarrow x \in \Sigma\) (since \(\Sigma\) is compact). Applying Lemma 5.4, we have \(Y_{n} \rightharpoonup Y\) weakly in \(L_{\text {loc }}^{2}\left(\mathbb{R}^{d}, \mathbb{R}^{d}\right)\), and all the other results of the lemma. This weak convergence implies in particular that
\[
\begin{aligned}
& \liminf _{n \rightarrow+\infty} f_{n}\left(\underline{x_{n}}, Y_{n}\right) \geq f(x, Y) \\
& \quad:= \begin{cases}\int \chi(y)|Y|^{2}(y) d y & \text { if } x \in \Sigma \backslash \partial \Sigma \text { and } Y=\Phi_{\eta}(E) \text { for some } E \in \overline{\mathcal{A}}_{\mu_{0}(x)} \\
0 & \text { if } x \in \partial \Sigma \\
+\infty & \text { otherwise. }\end{cases}
\end{aligned}
\]
This completes the proof that condition (ii) holds.
Theorem 5.2 then yields the convergence (up to extraction) of \(P_{n, \eta}\) to some \(P_{\eta}\), and, in view of (5.18),
\[
\liminf _{n \rightarrow+\infty} \frac{1}{n} \int_{\mathbb{R}^{d}}\left|\nabla h_{n, \eta}^{\prime}\right|^{2} \geq \liminf _{n \rightarrow+\infty}|\Sigma| F_{n}(E) \geq|\Sigma| \int f^{*}(x, Y) d P_{\eta}(x, Y)
\]
where
\[
f^{*}(x, Y)=\lim _{R \rightarrow+\infty} \int_{K_{R}} f\left(x, \theta_{\lambda} Y\right) d \lambda
\]
By definition of \(f\) and since \(\partial \Sigma\) is of Lebesgue measure 0 by (A5), for \(P_{\eta}\)-a.e. \((x, Y)\), we must have \(Y=\Phi_{\eta}(E)\) with some \(E \in \overline{\mathcal{A}}_{\mu_{0}(x)}\). Pushing forward by
\(\Phi_{\eta}^{-1}\), we get the convergence of \(P_{n}\) to \(P\) satisfying the first two stated properties. Moreover, applying Fubini's theorem, we may write,
\[
f^{*}(x, Y)=\lim _{R \rightarrow+\infty} f_{K_{R}} \chi * \mathbf{1}_{K_{R}}|Y|^{2} \geq \lim _{R \rightarrow+\infty} f_{K_{R}}|Y|^{2}
\]
where we used that \(\chi * \mathbf{1}_{K_{R}} \geq \mathbf{1}_{K_{R-1}}\). By definition of the push-forward, it follows from (5.23) that
\[
\liminf _{n \rightarrow+\infty} \frac{1}{n} \int_{\mathbb{R}^{d}}\left|\nabla h_{n, \eta}^{\prime}\right|^{2} \geq|\Sigma| \int\left(\lim _{R \rightarrow+\infty} f_{K_{R}}\left|\Phi_{\eta}(E)\right|^{2}\right) d P(x, E) .
\]
Using that \(\int \mu_{0}=1\), the fact that the first marginal of \(P\) is the normalized Lebesgue measure, that \(P\)-a.e., \(E \in \overline{\mathcal{A}}_{\mu_{0}(x)}\), and the definition of \(\mathcal{W}_{\eta}\) (Definition 4.2), we deduce that
\[
\begin{aligned}
& \liminf _{n \rightarrow+\infty} \frac{1}{n} \int_{\mathbb{R}^{d}}\left|\nabla h_{n, \eta}^{\prime}\right|^{2}-c_{d} g(\eta) \\
& \geq|\Sigma| \int\left(\lim _{R \rightarrow+\infty} f_{K_{R}}\left|\Phi_{\eta}(E)\right|^{2}-c_{d} g(\eta) \mu_{0}(x)\right) d P(x, E) \\
& =|\Sigma| \int \mathcal{W}_{\eta}(E) d P(x, E)
\end{aligned}
\]
Inserting into (3.37), we find that
\[
\liminf _{n \rightarrow \infty} \frac{1}{n} \mathcal{H}_{n}\left(x_{1}^{\prime}, \ldots, x_{n}^{\prime}\right) \geq|\Sigma| \int \mathcal{W}_{\eta}(E) d P(x, E)-C \eta\left\|\mu_{0}\right\|_{L^{\infty}} .
\]
Since \(\mathcal{W}_{\eta}\) is bounded below as seen in Corollary 4.7 (and the constant remains bounded when \(\mu_{0}\) does in view of (4.14)-(4.15)), we may apply Fatou's lemma and take the \(\liminf _{\eta \rightarrow 0}\) on both sides, and we obtain, by definition of \(\mathcal{W}\), that
\[
\liminf _{n \rightarrow \infty} \frac{1}{n} \mathcal{H}_{n}\left(x_{1}^{\prime}, \ldots, x_{n}^{\prime}\right) \geq|\Sigma| \int \mathcal{W}(E) d P(x, E)
\] \(\square\)

Remark 5.5. Note that for this lower bound, we do not really need the full strength of (A5)-(A6): it suffices that \(\mu_{0}\) be continuous on its support, that \(\partial \Sigma\) has zero measure, and that \(\Sigma\) satisfies (5.2).

\section*{6 Deriving \(\mathcal{W}\) as the large \(n\) limit: screening, upper bound, and consequences}

In this chapter, we obtain our final results on the Coulomb gas. First, we describe how to obtain the upper bound that optimally matches the lower bound obtained in Chapter 5. This upper bound relies on an important construction, which we call the "screening" of a point configuration. Once the upper and lower bounds match, it follows that the prefactor governing the \(n^{2-2 / d}\) order term in \(H_{n}\) is indeed \(\widetilde{\mathcal{W}}\), defined from \(\mathcal{W}\) as in (5.14). As a consequence we obtain an asymptotic expansion of \(\min H_{n}\) up to order \(n^{2-2 / d}\), with prefactor \(\min \widetilde{\mathcal{W}}\), and the fact that minimizers of \(H_{n}\) have to converge to minimizers of \(\widetilde{\mathcal{W}}\). We also derive consequences on the statistical mechanics, with an expansion up to order \(n^{2-2 / d}\) of \(\log Z_{n}^{\beta}\), which becomes sharp as the inverse temperature \(\beta \rightarrow \infty\), and some large deviations type results, which show that the Gibbs measure concentrates on minimizers of \(\widetilde{\mathcal{W}}\) as \(\beta \rightarrow \infty\).

\subsection*{6.1 Separation of points and screening}

In order to construct test configurations which will almost achieve equality in the lower bound of Theorem 5.3, we need to start from a minimizer of \(\mathcal{W}\), and be able to truncate it in a finite box, so as to then copy and paste such finite configurations. The tool to be able to do this is the screening result. To screen a (possibly infinite) configuration means to modify it near the boundary of a cube \(K_{R}\) to make the normal component of the electric field vanish on \(\partial K_{R}\), still keeping the points well-separated all the way to the boundary of the cube. This modification needs to add only a negligible energy cost. The vanishing normal component will in particular impose the total number of points in the cube, but it also makes the configurations "boundary compatible" with each other, which will allow to copy and paste them together, e.g. to periodize them. Physically, "screening" roughly means here that a particle sitting outside of \(K_{R}\) does not "feel" any electric field coming from \(K_{R}\).

The method we originally used consists in first reducing to configurations with points that are simple and "well-separated" in the sense seen previously, which simplifies the screening construction. This uses an unpublished result of E. Lieb Lie2] which states roughly that

Theorem 6.1 (Lieb). Points minimizing the Coulomb interaction energy must be well-separated.

A more precise statement and a proof in the setting with confining potential can be found in dimension \(d=2\) in [RNSe, Theorem 4]. This was readapted to the setting of smeared out charges in [RouSe] and gives the following

Proposition 6.1 (Reducing to well-separated points). Let \(\Lambda\) be a discrete subset of \(K_{R}\) and let \(h\) satisfy
\[
-\Delta h=c_{d}\left(\sum_{p \in \Lambda} N_{p} \delta_{p}^{(\eta)}-1\right) \quad \text { in } K_{R} .
\]
Denote \(\Lambda_{R}=\Lambda \cap K_{R-1}\). There exist three positive constants \(\eta_{0}, r_{0}, C\) such that if \(\eta<\eta_{0}, R\) is large enough and one of the following conditions does not hold :
\[
\begin{gathered}
\forall p \in \Lambda_{R}, \quad N_{p}=1 \\
\forall p \in \Lambda_{R}, \operatorname{dist}\left(p, \Lambda_{R} \backslash\{p\}\right) \geq 2 r_{0},
\end{gathered}
\]
then there exists \(\tilde{\Lambda}\), a discrete subset of \(K_{R}\) and an associated potential \(\tilde{h}\) satisfying
\[
-\Delta \tilde{h}=c_{d}\left(\sum_{p \in \tilde{\Lambda}} N_{p} \delta_{p}^{(\eta)}-1\right) \quad \text { in } K_{R}
\]
such that
\[
\int_{K_{R}}|\nabla \tilde{h}|^{2} \leq \int_{K_{R}}|\nabla h|^{2}-C .
\]

Another way of phrasing the proposition is that if a configuration has points that are too close to one another, we can always replace it by one that has a smaller energy, thus we can always take a minimizing sequence for
\[
F_{\eta, R}:=\inf \left\{\int_{K_{R}}|\nabla h|^{2},-\Delta h=c_{d}\left(\sum N_{p} \delta_{p}^{(\eta)}-1\right) \text { in } K_{R}\right\} .
\]
with points that are simple and well-separated (at least in \(K_{R-1}\) ). Note that in the proposition, the configuration of points \(\Lambda\) may depend on \(\eta\).

We may now state the screening result.
Proposition 6.2 (Screening). There exists \(\eta_{0}>0\) such that the following holds for all \(\eta<\eta_{0}\). Let \(h_{\eta}\) satisfy (6.1)-(6.2)-(6.3) and
\[
\int_{K_{R}}\left|\nabla h_{\eta}\right|^{2} \leq C_{\eta} R^{d} .
\]
Then there exists \(\hat{\Lambda}\) a configuration of points and \(\nabla \hat{h}\) an associated gradient vector field (both possibly also depending on \(\eta\) ) defined in \(K_{R}\) and satisfying
\[
\begin{cases}-\Delta \hat{h}=c_{d}\left(\sum_{p \in \hat{\Lambda}} \delta_{p}-1\right) & \text { in } K_{R} \\ \frac{\partial \hat{h}}{\partial \nu}=0 & \text { on } \partial K_{R}\end{cases}
\]
such that for any \(p \in \hat{\Lambda}\)
\[
\min \left(\operatorname{dist}(p, \hat{\Lambda} \backslash\{p\}), \operatorname{dist}\left(p, \partial K_{R}\right)\right) \geq \frac{r_{0}}{10}
\]
with \(r_{0}\) as in (6.3), and
\[
\int_{K_{R}}\left|\nabla \hat{h}_{\eta}\right|^{2} \leq \int_{K_{R}}\left|\nabla h_{\eta}\right|^{2}+o\left(R^{d}\right)
\]
as \(R \rightarrow \infty\), where the \(o\) depends only on \(\eta\).
Remark 6.3. The vanishing of the normal derivative \(\frac{\partial \hat{h}}{\partial \nu}\) on \(\partial K_{R}\) implies, by Green's theorem, that \(\#\left(\hat{\Lambda} \cap K_{R}\right)=\left|K_{R}\right|\) exactly.

Remark 6.4. In [PS] we prove that arbitrary configurations with bounded energy can be screened, not only those whose points are well-separated. The separation makes the construction easier however, and is also needed to finish the proof of the upper bound energy.

Let us start by giving the idea of the proof of Proposition 6.2. For details, cf. RouSe.

Proof. Step 1. It consists in selecting, by a mean value argument, a "good boundary" \(\partial K_{t}\) (cf. Fig 6.1) at distance \(L\) with \(1 \ll L \ll R\) (as \(R \rightarrow \infty\) ) from \(\partial K_{R}\), and such that
\[
\left\{\begin{array}{cl}
\int_{\partial K_{t}}\left|\nabla h_{\eta}\right|^{2} & \leq \frac{C_{\eta} R^{d}}{L}=o\left(R^{d}\right) \\
\int_{K_{t+1} \backslash K_{t-1}}\left|\nabla h_{\eta}\right|^{2} & \leq \frac{C_{\eta} R^{d}}{L}=o\left(R^{d}\right) .
\end{array}\right.
\]

Step 2. Taking \(\eta<r_{0} / 4\) so that the balls \(B(p, \eta)\) are disjoint, we can modify the boundary \(\partial K_{t}\) into \(\partial \Gamma\) (cf. Fig 6.1) so that \(\partial \Gamma\) intersects no ball \(B(p, \eta)\) and still satisfies
\[
\int_{\partial \Gamma}\left|\nabla h_{\eta}\right|^{2} \leq o\left(R^{d}\right) .
\]
We do not move the points whose associated smeared charges intersect \(\partial K_{t}\). Instead, we isolate them in small cubes and leave unchanged all the points lying in \(\Gamma\), defined as the union of \(K_{t}\) with these small cubes.

Step 3. We build a new configuration of points and potential in \(K_{R} \backslash \Gamma\), to replace the previous one. To do so, we partition this region into hyperrectangles \(\mathcal{K}_{i}\), each centered at some point \(x_{i}\), on each of which we solve
\[
\left\{\begin{array}{c}
-\Delta u_{i}=c_{d}\left(\delta_{x_{i}}-1\right) \text { in } \mathcal{K}_{i} \\
\text { the normal derivatives } \frac{\partial u_{i}}{\partial \nu} \text { are compatible }
\end{array}\right.
\]
so that the normal derivatives "connect" nicely, meaning that they agree (with suitable orientation) on any two adjacent hyperrectangles, as well as on the boundary

\begin{figure}
\includegraphics[alt={},max width=\textwidth]{https://cdn.mathpix.com/cropped/2dc3ac62-ec3d-49f7-8ef7-ddd579cb3e1e-096.jpg?height=798&width=703&top_left_y=423&top_left_x=789}
\captionsetup{labelformat=empty}
\caption{Figure 6.1. The screening construction}
\end{figure}
of \(\Gamma\). The new set \(\hat{\Lambda}\) is defined as \(\cup_{i}\left\{x_{i}\right\} \cup\left(\Lambda \cap K_{R-1}\right)\). One checks that the hyperrectangles have sidelengths which are bounded below in such a way that the new set \(\hat{\Lambda}\) satisfies (6.8)

Step 4. We define a global vector field and estimate its energy. First of all, to \(\nabla h_{\eta}\) given in the statement of the proposition corresponds a \(\nabla h\) via (4.8). Since \(\Lambda\) may possibly depend on \(\eta\), so does \(\nabla h\), but this is not important. Defining then \(E\) to be \(\nabla u_{i}\) on each \(\mathcal{K}_{i}\), and \(E=\nabla h\) in \(\Gamma\), thanks to the compatibility condition we may check that \(E\) satisfies
\[
-\operatorname{div} E=c_{d}\left(\sum_{p \in \hat{\Lambda}} \delta_{p}-1\right) \text { in } K_{R} .
\]
Indeed, one may check that the divergence of \(E\) (or any vector field) in the sense of distributions on each interface is given by the jump in normal derivative (here constructed to be zero) while the divergence on each cell \(\mathcal{K}_{i}\) is given by (6.12).

By elliptic estimates, and using (6.11), one can evaluate \(\int\left|\nabla u_{i}\right|^{2}\) and we claim that such a construction can be achieved with
\[
\int_{K_{R} \backslash \Gamma}\left|E_{\eta}\right|^{2} \leq \sum_{i} \int_{\mathcal{K}_{i}}\left|\nabla u_{i, \eta}\right|^{2} \leq o\left(R^{d}\right),
\]
with \(E_{\eta}=E+\sum_{p \in \hat{\Lambda}} \nabla f_{\eta}(\cdot-p)\), i.e. the modification in the boundary layer \(K_{R} \backslash \Gamma\)
can be made with a negligible energy, so that
\[
\int_{K_{R}}\left|E_{\eta}\right|^{2} \leq \int_{K_{R}}\left|\nabla h_{\eta}\right|^{2}+o\left(R^{d}\right) .
\]
We would like to define \(\nabla \hat{h}\) as \(E\) in \(K_{R}\), but the problem is that \(E\) is not a gradient. To remedy this, we use a kind of Hodge (or Helmoltz if \(d \leq 3\) ) decomposition, which consists in adding a vector field to \(E\) to make it a gradient, without changing its divergence, while not deteriorating the energy estimate (6.14). Let us now show this more precisely.

The Hodge decomposition tells us that we may find a vector field \(X\) defined over \(K_{R}\), such that \(\operatorname{div} X=0\) in \(K_{R}\), the normal component \(X \cdot \nu=0\) on \(\partial K_{R}\) and \(E+X\) is the gradient of a function, which we call \(\hat{h}\), hence so is \(E_{\eta}+X=\nabla \hat{h}_{\eta}\). An easy computation then yields
\[
\int_{K_{R}}\left|E_{\eta}\right|^{2}=\int_{K_{R}}\left|E_{\eta}+X\right|^{2}+\int_{K_{R}}|X|^{2}-2 \int_{K_{R}}\left(E_{\eta}+X\right) \cdot X
\]
But we can apply Green's theorem on the right-most term and find
\[
\int_{K_{R}}\left(E_{\eta}+X\right) \cdot X=0
\]
since we saw that \(E_{\eta}+X\) is a gradient and by assumption \(\operatorname{div} X=0\) and \(X \cdot \nu=0\). We conclude that
\[
\int_{K_{R}}\left|E_{\eta}\right|^{2} \geq \int_{K_{R}}\left|E_{\eta}+X\right|^{2}=\int_{K_{R}}\left|\nabla \hat{h}_{\eta}\right|^{2}
\]
which combined with (6.14), proves that \(\hat{h}\) satisfies all the desired properties (cf. (6.13)). \(\square\)

Corollary 6.5. Given \(\eta<1\), for any \(R\) large enough and such that \(\left|K_{R}\right| \in \mathbb{N}\), there exists an \(\bar{h}\) satisfying (6.7)-(6.8), such that
\[
\limsup _{R \rightarrow+\infty} f_{K_{R}}\left|\nabla \bar{h}_{\eta}\right|^{2}-c_{d} g(\eta) \leq \inf _{\overline{\mathcal{A}}_{1}} \mathcal{W}_{\eta} .
\]
Proof. In view of Propositions 6.1 and 6.2, for each given \(R\), we may choose a \(\nabla \bar{h}\) approximating \(F_{\eta, R}\) (cf. (6.5)) and associated to simple well-separated points (separated by \(r_{0}\) which may depend only on \(d\) ) and with \(\frac{\partial \bar{h}}{\partial \nu}=0\) on \(\partial K_{R}\), which implies by Remark 6.3 that \(\#\left(\Lambda \cap K_{R}\right)=\left|K_{R}\right|\). Then, letting \(R \rightarrow \infty\), we have
\[
\limsup _{R \rightarrow+\infty} f_{K_{R}}\left|\nabla \bar{h}_{\eta}\right|^{2}-c_{d} g(\eta) \leq \limsup _{R \rightarrow+\infty} \frac{F_{\eta, R}}{\left|K_{R}\right|}-c_{d} g(\eta) .
\]
Then (6.16) follows as a consequence of the definitions of \(\mathcal{W}_{\eta}\) and \(F_{\eta, R}\). \(\square\)

Note that taking the \(\bar{h}\) given by this corollary and periodizing it after reflection allows to show that \(\inf _{\overline{\mathcal{A}}_{1}} \mathcal{W}_{\eta}\) has a minimizing sequence made of periodic vector fields.

Let us now give a sketch of the proof of Proposition 6.1, whose argument is based on [Lie2].

Proof. We treat the case of simple points, the case of multiple points can be ruled out in the same way as a limiting case of simple points.

Let \(\Lambda\) be the set of points, and let us look a particular point of \(\Lambda\), which we can assume, up to translation, to be the origin. For simplicity of the presentation, we will neglect the boundary effects and do as if the configuration lived in the whole space \(\mathbb{R}^{d}\). We wish to show that if \(\Lambda \backslash\{0\}\) contains a point \(x\) very close to 0 , then the point \(x\) can be moved away from 0 to a point \(y\) while decreasing the energy.

The first step is to show that for a minimizer, each point is at the minimum of the potential generated by the rest. Let \(U\) be the potential generated by all the points of \(\Lambda\) except \(x\) (in particular \(U\) is regular in a neighborhood of \(x\) ) and by the background distribution (which here is constant, but weaker assumptions would suffice). Suppose that we modify the configuration by moving \(x\) to \(y\), and let \(\bar{h}\) be the perturbation induced on the electrostatic potential, i.e.
\[
\begin{cases}-\Delta \bar{h}=c_{d}\left(\delta_{y}^{(\eta)}-\delta_{x}^{(\eta)}\right) & \text { in } K_{R} \\ \bar{h}=0 & \text { on } \partial K_{R} .\end{cases}
\]
We want to estimate the energy of the perturbed configuration. Writing \(g_{\eta}=\) \(\min (g, g(\eta))\), we have \(\bar{h}=g_{\eta}(\cdot-y)-g_{\eta}(\cdot-x)\), and \(h=U+g_{\eta}(\cdot-x)\). Several integrations by parts allow to see that
\[
\begin{aligned}
& \int_{K_{R}}|\nabla(h+\bar{h})|^{2}-\int_{K_{R}}|\nabla h|^{2}=\int_{K_{R}}|\nabla \bar{h}|^{2}+2 c_{d} \int_{K_{R}}\left(\delta_{y}^{(\eta)}-\delta_{x}^{(\eta)}\right) h \\
& =c_{d} \int\left(\delta_{y}^{(\eta)}-\delta_{x}^{(\eta)}\right)\left(g_{\eta}(\cdot-y)-g_{\eta}(\cdot-x)\right)+2 c_{d} \int\left(\delta_{y}^{(\eta)}-\delta_{x}^{(\eta)}\right)\left(U+g_{\eta}(\cdot-x)\right) \\
& \quad \simeq 2 c_{d} \int U\left(\delta_{y}^{(\eta)}-\delta_{x}^{(\eta)}\right) \quad \text { as } \eta \rightarrow 0
\end{aligned}
\]
where we have used that \(g_{\eta}=g(\eta)\) on \(\partial B(0, \eta)\). Thus, if the configuration minimizes the energy, then both sides must always be nonnegative hence \(x\) must be at a local (even global) minimum of \(U\). This is true, at least formally for \(\eta=0\), but can be adapted to smeared out charges with errors that become negligible as \(\eta\) gets small. On the other hand, the potential \(U\) may be decomposed as
\[
U=U^{e x t}+U^{i n t}
\]
where
\[
U^{i n t}=c_{d} \Delta^{-1}\left(\delta_{0}^{(\eta)}-\mathbf{1}_{B\left(0,2 r_{0}\right)}\right)
\]
is the potential created by the singular charge at 0 and by the background distribution in the ball, and
\[
U^{e x t}=c_{d} \Delta^{-1}\left(\sum_{p \in \Lambda \backslash\{x, 0\}} \delta_{p}^{(\eta)}-\mathbf{1}_{B\left(0,2 r_{0}\right)^{c}}\right)
\]
is the potential generated by all the other charges, without \(x\) (and the background distribution). We may then observe that \(U^{\text {ext }}\) is super-harmonic in the ball \(B\left(0,2 r_{0}\right)\) and thus achieves its minimum at some point \(\bar{x}\) that belongs to the boundary \(\partial B\left(0,2 r_{0}\right)\). Moreover, \(U^{\text {int }}\) is radial and explicitly computable, and if \(r_{0}\) is small enough one can check that \(U^{\text {int }}(r)\) is decreasing and thus \(U^{\text {int }}\) achieves its minimum over \(B\left(0,2 r_{0}\right)\) on the boundary \(\partial B\left(0,2 r_{0}\right)\). But then if \(x \in B\left(0,2 r_{0}\right)\) and \(x \neq 0, x\) can be moved to \(y=\bar{x}\), this decreases \(U\), hence in view of (6.17), this decreases the energy (how much it can be decreased can be better estimated, and this quantitative version of the argument allows to adapt the proof to the case of a bounded set and with \(\eta\) nonzero). This shows the desired result: if 0 and \(x\) (hence two arbitrary points in the configuration) are not separated by a distance \(2 r_{0}\) depending only on \(d\), then the energy can be decreased. \(\square\)

\subsection*{6.2 Upper bound and consequences for ground states}

As already mentioned, the lower bound of Theorem 5.3 needs to be complemented by a corresponding upper bound, proving that the lower bound was sharp. As in \(\Gamma\)-convergence, this is accomplished by an explicit construction.

The following proposition states the result we can obtain. It shows that we can find some configuration of points for which the lower bound of Corollary 5.3 is sharp. Because we have in view the statistical mechanics problem as well, it will be useful to show that this is true not only for that configuration, but for a "thick enough" neighborhood of it.

Proposition 6.6 (Upper bound at next order). For any \(\varepsilon>0\) there exists \(r_{1}>0\) and for any \(n\) a set \(A_{n} \subset\left(\mathbb{R}^{d}\right)^{n}\) such that
\[
\left|A_{n}\right| \geq n!\left(\pi\left(r_{1}\right)^{d} / n\right)^{n}
\]
and for any \(\left(y_{1}, \ldots, y_{n}\right) \in A_{n}\) we have
\[
\limsup _{n \rightarrow \infty} n^{2 / d-2}\left(H_{n}\left(y_{1}, \ldots, y_{n}\right)-n^{2} I\left(\mu_{0}\right)+\left(\frac{n}{2} \log n\right) \mathbf{1}_{d=2}\right) \leq \xi_{d}+\varepsilon,
\]
where \(\xi_{d}\) is defined by (5.16).
Proof. We sketch the main steps of the construction, which relies on pasting together vector fields obtained via the screening construction of Proposition 6.2, more
precisely those given by Corollary 6.5. That corollary was stated for hypercubes but it applies to hyperrectangles as well.

Step 1. We fix some large \(R\) and, thanks to assumption (A5) (cf. Section 5.2.1), partition \(\Sigma^{\prime}\) (the blown-up of the set \(\Sigma\) ) into hyperrectangles \(K_{i}\) of sidelengths in \([R, 2 R]\) and such that \(\int_{K_{i}} \mu_{0}^{\prime} \in \mathbb{N}\). This is not very difficult to do, cf. SS7, Lemma 7.5], it leaves however a (layer) region \(\Sigma_{\text {bound }}^{\prime}\) near the boundary of \(\Sigma^{\prime}\) which cannot exactly be partitioned into hyperrectangles. We let \(m_{i}=f_{K_{i}} \mu_{0}^{\prime}\).

Step 2. We paste in each \(K_{i}\), copy of the \(\bar{h}\) given by Corollary 6.5, translated and rescaled by a factor \(m_{i}^{1 / d}\), so that we have a solution to
\[
\begin{cases}-\Delta \bar{h}_{i}=c_{d}\left(\sum_{p} \delta_{p}-m_{i}\right) & \text { in } K_{i} \\ \frac{\partial \bar{h}_{i}}{\partial \nu}=0 & \text { on } \partial K_{i},\end{cases}
\]
and
\[
f_{K_{i}}\left|\nabla\left(\bar{h}_{i}\right)_{\eta}\right|^{2}-m_{i} c_{d} g(\eta) \leq \min _{\overline{\mathcal{A}}_{m_{i}}} \mathcal{W}+o_{R}(1) .
\]
Note that the rescaling factor does not degenerate by assumption (A6) (cf. Section 5.2.1), that the total number of points in \(K_{i}\) is \(m_{i}\left|K_{i}\right|=\int_{K_{i}} \mu_{0}^{\prime}\), and that the points are separated by a distance depending only on \(\bar{m}\) in assumption (A6), as provided by Corollary 6.5.
Step 3. Since \(m_{i}\) is not the desired weight \(\mu_{0}^{\prime}\), we correct \(\bar{h}_{i}\) by adding a solution to
\[
\begin{cases}-\Delta u_{i}=c_{d}\left(m_{i}-\mu_{0}^{\prime}\right) & \text { in } K_{i} \\ \frac{\partial u_{i}}{\partial \nu}=0 & \text { on } \partial K_{i} .\end{cases}
\]
Thanks to assumption (A6), we know that \(\mu_{0}^{\prime}\) varies slowly (more precisely \(\left|\nabla \mu_{0}^{\prime}\right| \leq\) \(C n^{-1 / d}\) at the scale considered), so \(\left\|m_{i}-\mu_{0}^{\prime}\right\|_{L^{\infty}\left(K_{i}\right)}\) is small, which allows to prove by elliptic regularity estimates that \(u_{i}\) is small in a strong sense. We note that this is the point where we use the \(C^{1}\) regularity of \(\mu_{0}\) on its support, but that it could easily be replaced by a weaker statement showing slow variation (such as a Hölder continuity assumption). We then let \(E_{i}=\nabla \bar{h}_{i}+\nabla u_{i}\) in each \(K_{i}\).

Step 4. We complete the construction by defining a vector field of the right form in the region \(\Sigma_{\text {bound }}^{\prime}\) near the boundary of \(\Sigma^{\prime}\). Because that region has a negligible volume, it is not important to use an approximate minimizer of \(\mathcal{W}\), it suffices to construct some vector field \(E_{\text {bound }}\) associated to well-separated points, and satisfying
\[
\begin{cases}-\operatorname{div} E_{\mathrm{bound}}=c_{d}\left(\sum_{p \in \Lambda_{\mathrm{bound}}} \delta_{p}-\mu_{0}^{\prime}\right) & \text { in } \Sigma_{\mathrm{bound}}^{\prime} \\ E_{\mathrm{bound}} \cdot \nu=0 & \text { on } \partial \Sigma_{\mathrm{bound}}^{\prime} .\end{cases}
\]
and
\[
\int_{\Sigma_{\text {bound }}^{\prime}}\left|E_{\text {bound }, \eta}\right|^{2}-\# \Lambda_{\text {bound }} c_{d} g(\eta) \leq o(n) .
\]

Step 5. We paste together the vector fields \(E_{i}\) and \(E_{\text {bound }}\) defined in all the regions that make up \(\Sigma^{\prime}\), extend them by 0 outside \(\Sigma^{\prime}\), and call the result \(E\). Because the normal components of these vector fields are continuous across the interfaces between the regions, \(E\) globally satisfies a relation of the form
\[
-\operatorname{div} E=c_{d}\left(\sum_{p \in \Lambda_{n}} \delta_{p}-\mu_{0}^{\prime}\right) \quad \text { in } \mathbb{R}^{d},
\]
for a collection of points \(\Lambda_{n}\) in \(\Sigma^{\prime}\) which are simple and well separated, and for which we can check that \(\# \Lambda_{n}=n\) (since \(\int_{\Sigma^{\prime}} \mu_{0}^{\prime}=n \int \mu_{0}=n\) ). The vector field \(E\) is no longer a gradient, however we can keep the points of \(\Lambda_{n}\) and define \(h_{n, \eta}^{\prime}\) associated to them via (3.30). Computing exactly as in Step 4 of the proof of Proposition 6.2. shows that
\[
\int_{\mathbb{R}^{d}}\left|\nabla h_{n, \eta}^{\prime}\right|^{2} \leq \int_{\mathbb{R}^{d}}\left|E_{\eta}\right|^{2}
\]
where \(E_{\eta}\) is as in (4.5) and in view of the above ( \(\nabla u_{i}\) is negligible), we may write
\[
\int_{\mathbb{R}^{d}}\left|\nabla h_{n, \eta}^{\prime}\right|^{2} \leq \int_{\mathbb{R}^{d}}\left|E_{\eta}\right|^{2} \leq \sum_{i} \int_{K_{i}}\left|\nabla\left(\bar{h}_{i}\right)_{\eta}\right|^{2}+\int_{\Sigma_{\text {bound }}^{\prime}}\left|E_{\text {bound }, \eta}\right|^{2}+\text { negligible terms. }
\]

Step 6. We estimate the energy of the constructed configuration. Adding the contributions given by (6.20), (6.21), and inserting into (6.22), we obtain that for \(R\) and \(\eta\) given, we have a configuration of points \(\left\{x_{1}^{\prime}, \ldots, x_{n}^{\prime}\right\}=\Lambda_{n}\) (and a corresponding blown-down configuration \(\left(x_{1}, \ldots, x_{n}\right)\) ) for which
\[
\int_{\mathbb{R}^{d}}\left|\nabla h_{n, \eta}^{\prime}\right|^{2}-n c_{d} g(\eta) \leq \sum_{i}\left|K_{i}\right| \min _{\overline{\mathcal{A}}_{m_{i}}} \mathcal{W}+n o_{R}(1) .
\]
Using a Riemann sum argument and the continuity of \(m \mapsto \min _{\overline{\mathcal{A}}_{m}} \mathcal{W}\) which follows from (4.14)-(4.15), we conclude that
\[
\int_{\mathbb{R}^{d}}\left|\nabla h_{n, \eta}^{\prime}\right|^{2}-n c_{d} g(\eta) \leq \int_{\Sigma^{\prime}}\left(\min _{\overline{\mathcal{A}}_{\mu_{0}^{\prime}}(x)} \mathcal{W}_{\eta}\right) d x+o_{R}(n) .
\]
Since the points are well-separated, as soon as \(\eta\) is small enough, we are in the case of equality of Proposition 3.6, which means that we may write (using also that \(\zeta\left(x_{i}\right)=0\) by Definition 2.18 since all the \(x_{i}\) 's are in \(\Sigma\) )
\[
\begin{aligned}
H_{n}\left(x_{1}, \ldots, x_{n}\right) \leq n^{2} I\left(\mu_{0}\right)-\left(\frac{n}{2} \log n\right) & \mathbf{1}_{d=2} \\
& +\frac{n^{2-2 / d}}{c_{d}}\left(\frac{1}{n} \int_{\Sigma^{\prime}} \min _{\mu_{\mu_{0}^{\prime}(x)}} \mathcal{W}_{\eta} d x+o_{R}(1)\right) .
\end{aligned}
\]
Taking \(R\) large enough and \(\eta\) small enough, and using the fact that \(\min _{\overline{\mathcal{A}}_{m}} \mathcal{W}_{\eta} \rightarrow\) \(\min _{\overline{\mathcal{A}}_{m}} \mathcal{W}\) as \(\eta \rightarrow 0\), and by definition of \(\xi_{d}\), we can find \(\left(x_{1}, \ldots, x_{n}\right)\) so that (6.19) holds, i.e. so that we have the desired right-hand side up to an error \(\varepsilon\).

Step 7. The statement about the volume of the set \(A_{n}\) follows by noting that if \(y_{i} \in B\left(x_{i}, r_{1} n^{-1 / d}\right)\) for \(r_{1}\) small enough (depending on \(r_{0}\) ) then \(y_{1}, \ldots, y_{n}\) are also well separated and we may perform the same analysis for \(H_{n}\left(y_{1}, \ldots, y_{n}\right)\), except with an additional error depending only on \(r_{1}\) and going to 0 when \(r_{1} \rightarrow 0\), so which can be made \(<\varepsilon\) by taking \(r_{1}\) small enough. It is in addition clear that the set of such \(y_{i}\) 's has volume \(n!\left(r_{1}^{d} / n\right)^{n}\) in configuration space: the \(r_{1}^{d} / n\) term is the volume of the ball \(B\left(x_{i}, r_{1} n^{-1 / d}\right)\), it is raised to the power \(n\) because there are \(n\) points in the configuration, and multiplied by \(n!\) because permuting \(y_{1}, \ldots, y_{n}\) does not change the energy. \(\square\)

Remark 6.7. If we view these results as a \(\Gamma\)-convergence at next order of \(H_{n}\), then Theorem 5.3 provides the \(\Gamma\)-liminf relation, but Proposition 6.6 only provides the \(\Gamma\)-limsup relation at the level of minimizers, which is enough to conclude about these, but does not provide a full \(\Gamma\)-convergence result. To get one, we would need to construct recovery sequences for all probabilities \(P\) satisfying the first two properties of Theorem 5.3. This is technically more complicated, because such \(P\) 's need to be approximated by a single sequence, and it was accomplished in SS7] for \(W\) in dimension 2. In the setting of \(\mathcal{W}\), we are limited by the fact that our screening procedure is written only for configurations with well-separated points.

Comparing with the lower bound result of Theorem 5.3, we immediately obtain the following result on the minimum and minimizers of the Coulomb gas Hamiltonian.

Theorem 6.2 (Ground state energy expansion and microscopic behavior of minimizers).
Assume \(V\) is continuous and such that the equilibrium measure exists and satisfies (A5)-(A6) (cf. Section 5.2.1). As \(n \rightarrow \infty\) we have
\[
\min H_{n}=n^{2} I\left(\mu_{0}\right)-\left(\frac{n}{2} \log n\right) \mathbf{1}_{d=2}+n^{2-2 / d} \xi_{d}+o\left(n^{2-2 / d}\right),
\]
where \(\xi_{d}\) is as in (5.16), and it holds that \(\xi_{d}=\min \widetilde{\mathcal{W}}\). In addition, if \(\left(x_{1}, \ldots, x_{n}\right) \in\) \(\left(\mathbb{R}^{d}\right)^{n}\) minimize \(H_{n},{ }^{1}\) etting \(h_{n}^{\prime}\) be associated via (3.21) and \(P_{n}\) and \(P\) be as in Theorem 5.3, then \(P\) minimizes \(\widetilde{\mathcal{W}}\) and for \(P\)-a.e. \((x, E), E\) minimizes \(\mathcal{W}\) over \(\overline{\mathcal{A}}_{\mu_{0}(x)}\).

This result was obtained in [RouSe] for \(d \geq 2\) and previously for \(d=2\) in SS7] with \(W\) instead of \(\mathcal{W}\), which gives another proof that in that case \(\min _{\mathcal{A}_{1}} W=\) \(\min _{\overline{\mathcal{A}}_{1}} \mathcal{W}\) (we have seen other ways of justifying this in Corollary 4.10). In SS8 the corresponding result for \(d=1\) is obtained:
\[
\min H_{n}=n^{2} I\left(\mu_{0}\right)-n \log n+n\left(\frac{1}{2 \pi} \min _{\mathcal{A}_{1}} W-\int \mu_{0}(x) \log \mu_{0}(x) d x\right)+o(n)
\]

\footnotetext{
\({ }^{1}\) again, the configuration depends implicitly on \(n\)
}
and we recall that in that case the value of the minimum of \(W\) is known, cf. Theorem 4.1.

These expansions of the minimal energy are to be compared to Theorem 2.2 : we have obtained as announced a next order expansion of the minimal energy, in terms of the unknown (except in 1D) constants \(\min W\), \(\min \mathcal{W}\), and we have seen that - modulo the logarithmic terms in dimensions 1 and 2 - this next order term lives at the order \(n^{2-2 / d}\), something which was not immediate. Moreover, with the statement "for \(P\)-a.e. \((x, E), E\) minimizes \(\mathcal{W}\) over \(\overline{\mathcal{A}}_{\mu_{0}(x)}\)," we have obtained a characterization of the minimizers at the microscopic level : after blow-up around a point \(x \in \Sigma\) chosen uniformly, one sees a jellium of points with density (or "background") \(\mu_{0}(x)\) (note that this is the only way - through the equilibrium measure - that the result depends on the potential \(V\) ), which has to almost everywhere be a minimizer of \(\mathcal{W}\). This reduces the study of the minimizers of \(H_{n}\) to the minimization of \(\mathcal{W}\). If one believes that minimizers of \(\mathcal{W}\) are lattices, as one is led to believe in dimension 2 (recall in dimension 2 the Abrikosov triangular lattice is the unique best one), then one expects that minimizers of \(H_{n}\) microscopically look "almost-everywhere" like such lattices.

In [RNSe] we showed that in dimension 2, for true minimizers (and not just configurations whose energy is asymptotically minimal) the "almost-everywhere" part of the statement can be replaced by "everywhere". We also showed as in the proof of Proposition 6.1 that for minimizers, points are separated by a distance \(c n^{-1 / d}\) with \(c>0\) depending only on the dimension and \(\left\|\mu_{0}\right\|_{L^{\infty}}\), and that the discrepancies of the numbers of points (cf. Lemma 3.12) are \(O\left(R^{d-1}\right)\) (this can be compared to [AOC]). Those results should be adaptable to general dimensions.

\subsection*{6.3 Consequences on the statistical mechanics}

Now that we have completed the expansion at next order of the Hamiltonian \(H_{n}\), we may, just as in Section 2.6, apply it to obtain information on the thermal states and the partition function, by simply inserting this expansion into (2.58). In this context, the result of Theorem 6.2 on ground states can be viewed as a zero temperature (or \(\beta=\infty\) ) result.

Theorem 6.3 (Next order asymptotic expansion of the partition function). Assume \(V\) is continuous and such that \(\mu_{0}\) exists and satisfies (A4)-(A6) (cf. (2.62) and Section 5.2.1). Assume \(\bar{\beta}:=\limsup _{n \rightarrow+\infty} \beta n^{1-2 / d}>0\). Then there exists \(C_{\bar{\beta}}\) (depending on \(V\) and \(d\) ) such that \(\lim _{\bar{\beta} \rightarrow+\infty} C_{\bar{\beta}}=0\) and
\[
\left|\log Z_{n, \beta}+\frac{\beta}{2}\left(n^{2} I\left(\mu_{0}\right)-\left(\frac{n}{2} \log n\right) \mathbf{1}_{d=2}+n^{2-2 / d} \xi_{d}\right)\right| \leq C_{\bar{\beta}} \bar{\beta} n,
\]
where \(\xi_{d}\) is as in (5.16).

In SS8] one finds the analogous result in dimension 1: there exists \(C_{\beta}\) with \(\lim _{\beta \rightarrow+\infty} C_{\beta}=0\) such that
\[
\left|\log Z_{n, \beta}+\frac{\beta}{2}\left(n^{2} I\left(\mu_{0}\right)-n \log n+n \xi_{1}\right)\right| \leq C_{\beta} \beta n,
\]
with \(\xi_{1}=\frac{1}{2 \pi} \min _{\mathcal{A}_{1}} W-\int_{\mathbb{R}} \mu_{0} \log \mu_{0}\).
These results should be compared to the expansion stated in Theorem 2.3 : again, we obtain here an expansion to next order. The expansion gets more precise as \(\bar{\beta} \rightarrow+\infty\) i.e. \(\beta \gg n^{2 / d-1}\) (and then one essentially recovers the minimal energy as in Theorem 6.2). However it already identifies the conjectured crystallization regime as \(\beta \gg n^{2 / d-1}\), and complements the result of Corollary 3.8 by a lower bound of similar form. Except in dimension 1, where as already mentioned, \(Z_{n, \beta}\) is exactly known via Selberg integrals (at least for \(V\) quadratic), these results improve on the known results.

We conclude with a result of large deviations type, which improves on Theorem 2.3 by bounding the probability of rare microscopic events.

Theorem 6.4 (Rare events at the microscopic scale). Assume \(V\) is continuous and satisfies (A3)-(A6). Let \(i_{n}\) be the map which to any \(x_{1}, \ldots, x_{n} \in \mathbb{R}^{d}\) associates \(P_{n} \in \mathcal{P}(\Sigma \times X)\) as in Theorem 5.3. For any \(n>0\) let \(A_{n} \subset\left(\mathbb{R}^{d}\right)^{n}\) and
\[
A_{\infty}=\left\{P \in \mathcal{P}(\Sigma \times X) \mid \exists\left(x_{1}, \ldots, x_{n}\right) \in A_{n}, i_{n}\left(x_{1}, \ldots, x_{n}\right) \rightharpoonup P \text { up to a subsequence }\right\} .
\]
Let \(\bar{\beta}>0\) be as in Theorem 6.3, \(\xi_{d}\) be as in (5.16), and \(\widetilde{\mathcal{W}}\) as in (5.14). There exists \(C_{\bar{\beta}}\) such that \(\lim _{\bar{\beta} \rightarrow+\infty} C_{\bar{\beta}}=0\), and
\[
\limsup _{n \rightarrow \infty} \frac{\log \mathbb{P}_{n}^{\beta}\left(A_{n}\right)}{n^{2-2 / d}} \leq-\frac{\beta}{2}\left(\inf _{P \in A_{\infty}} \widetilde{\mathcal{W}}-\xi_{d}-C_{\bar{\beta}}\right) .
\]

Here \(A_{\infty}\) is the set of accumulation points of the \(P_{n}\) 's associated to configurations in \(A_{n}\). Another way of phrasing this result is that in the limit \(n \rightarrow \infty\)
\[
\widetilde{\mathcal{W}}(P) \leq \xi_{d}+C_{\bar{\beta}}=\min \widetilde{\mathcal{W}}+C_{\bar{\beta}}
\]
except with exponentially decaying probability. This means that we have a threshhold phenomenon: the Gibbs measure concentrates on configurations whose \(\widetilde{\mathcal{W}}\) is below the minimum plus \(C_{\bar{\beta}}\). The threshhold tends to 0 as \(\beta \gg n^{2 / d-1}\) and, in that regime, the Gibbs measure concentrates on minimizers of \(\widetilde{\mathcal{W}}\), a weak crystallization statement. This indicates that even at nonzero temperature, configurations have some order (if one believes of seeing \(\mathcal{W}\) as a measure of disorder, cf. the end of Section 4.5), in the sense that their \(\widetilde{\mathcal{W}}\) cannot be too large.

Proof of Theorems 6.2 and 6.4. The proof is a direct consequence of the definition of \(\mathbb{P}_{n}^{\beta}\) and Theorem 5.3, following the same method as in Theorem 2.3. We start
by obtaining a lower bound for \(Z_{n, \beta}\) from Proposition 6.6: let \(\varepsilon>0\) be given. By definition of \(Z_{n, \beta}\), we may write
\[
Z_{n, \beta}=\int_{\left(\mathbb{R}^{d}\right)^{n}} e^{-\frac{\beta}{2} H_{n}\left(x_{1}, \ldots, x_{n}\right)} d x_{1} \ldots d x_{n} \geq \int_{A_{n}} e^{-\frac{\beta}{2} H_{n}\left(x_{1}, \ldots, x_{n}\right)} d x_{1} \ldots d x_{n}
\]
where \(A_{n}\) is the set given by Proposition 6.6. Taking the logarithm and inserting (6.19), we obtain
\[
\log Z_{n, \beta} \geq \log \left|A_{n}\right|-\frac{\beta}{2}\left(n^{2} I\left(\mu_{0}\right)+\left(\frac{n}{2} \log n\right) \mathbf{1}_{d=2}+n^{2-2 / d}\left(\xi_{d}+\varepsilon\right)\right) .
\]
But \(\log \left|A_{n}\right| \geq \log \left(n!\pi\left(r_{1}\right)^{d} / n\right)^{n} \geq-C_{\varepsilon} n-C\) using Stirling's formula, where \(C_{\varepsilon}\) depends on \(r_{1}\), itself depending on \(\varepsilon\). Inserting, we obtain the lower bound corresponding to (6.25).

Conversely, let \(A_{n}\) be an arbitrary set in \(\left(\mathbb{R}^{d}\right)^{n}\). Assume \(\left(x_{1}, \ldots, x_{n}\right)\) minimizes (or almost minimizes) \(H_{n}\) over \(A_{n}\), then Theorem 5.3 gives us that
\[
\begin{aligned}
H_{n}\left(x_{1}, \ldots, x_{n}\right) & -2 n \sum_{i=1}^{n} \zeta\left(x_{i}\right)+\left(\frac{n}{2} \log n\right) \mathbf{1}_{d=2} \\
& \geq n^{2-2 / d}\left(\widetilde{\mathcal{W}}(P)+o_{n}(1)\right) \geq n^{2-2 / d}\left(\inf _{P \in A_{\infty}} \widetilde{\mathcal{W}}(P)+o_{n}(1)\right)
\end{aligned}
\]
It follows that, inserting this estimate into (2.58), we obtain an upper bound on the probability of \(A_{n}\) by writing
\[
\begin{aligned}
\log \mathbb{P}_{n}^{\beta}\left(A_{n}\right) \leq & -\log Z_{n, \beta} \\
-\frac{\beta}{2}\left(-\left(\frac{n}{2} \log n\right) \mathbf{1}_{d=2}+n^{2-2 / d}\right. & \left.\left(\inf _{P \in A_{\infty}} \widetilde{\mathcal{W}}(P)+o_{n}(1)\right)\right) \\
& +\log \int_{\left(\mathbb{R}^{d}\right)^{n}} e^{-\beta n \sum_{i=1}^{n} \zeta\left(x_{i}\right)} d x_{1} \ldots d x_{n}
\end{aligned}
\]
Inserting the lower bound on \(\log Z_{n, \beta}\) obtained above, and the result of Lemma 3.9 (since our assumptions ensure that \(\beta n \rightarrow \infty\) as \(n \rightarrow \infty\) ) we find
\[
\begin{aligned}
\log \mathbb{P}_{n}^{\beta}\left(A_{n}\right) \leq-\log Z_{n, \beta}-\frac{\beta}{2} n^{2-2 / d}\left(-\xi_{d}+\inf _{P \in A_{\infty}} \widetilde{\mathcal{W}}(P)\right. & \left.+o_{n}(1)\right) \\
& +n\left(|\omega|+o_{n}(1)\right) .
\end{aligned}
\]
Taking in particular \(A_{n}=\left(\mathbb{R}^{d}\right)^{n}\), we have \(\mathbb{P}_{n}^{\beta}\left(A_{n}\right)=1\), and we can check that
\[
A_{\infty} \subset\left\{P \mid E \in \overline{\mathcal{A}}_{\mu_{0}(x)} P \text {-.a.e, and the first marginal of } P\right. \text { is the normalized }
\]

Lebesgue measure on \(\Sigma\}\)
by Theorem 5.3. It follows as previously that
\[
\inf _{P \in A_{\infty}} \widetilde{\mathcal{W}}(P)=\frac{1}{c_{d}} \int \min _{\overline{\mathcal{A}}_{\mu_{0}(x)}} \mathcal{W} d x=\xi_{d}
\]
by the change of scales formula. Inserting into (6.27), we deduce the upper bound for \(\log Z_{n, \beta}\) stated in (6.25). This completes the proof of (6.25) and of Theorem 6.2. Using then again (6.27) for a general \(A_{n}\), and plugging in (6.25), we obtain the result of Theorem 6.4. \(\square\)

The analogues of Theorems 6.2, 6.3 and 6.4 are obtained in PS for the more general case of Riesz interaction kernels \(g(x)=|x|^{-s}\) with \(d-2 \leq s<d\).

In LS we are able to go further and obtain, for the Riesz as well as the Coulomb interaction kernel, a complete next order Large Deviations Principle on the limiting objects \(P\), with rate function
\[
\widetilde{\mathcal{W}}(P)+\frac{1}{\bar{\beta}} \operatorname{Ent}(P)
\]
where \(\operatorname{Ent}(P)\) is a specific relative entropy with respect to the Poisson process. This implies the existence of an exact asymptotic expansion of \(\log Z_{n, \beta}\) up to order \(n\), hence of a thermodynamic limit, as well as several other results.

\section*{7 The Ginzburg-Landau functional: presentation and heuristics}

In this chapter, we present some nonrigorous heuristics on the Ginzburg-Landau model that allow to see how and when vortices are expected to form in minimizers. A detailed presentation of the functional and of the related physics was already given in [SS4, Chap. 2], so we will try here to focus more on the new additions compared to that reference. We also refer to the classic book of [DeG].

\subsection*{7.1 The functional}

Let us start by recalling the expression of the Ginzburg-Landau functional that was introduced in (1.1) in Chapter 1:
\[
G_{\varepsilon}(u, A)=\frac{1}{2} \int_{\Omega}|(\nabla-i A) u|^{2}+\left|\operatorname{curl} A-h_{\mathrm{ex}}\right|^{2}+\frac{\left(1-|u|^{2}\right)^{2}}{2 \varepsilon^{2}},
\]
and the Ginzburg-Landau equations
\[
\text { (GL) }\left\{\begin{array}{cc}
-\nabla_{A}^{2} u=\frac{1}{\varepsilon^{2}} u\left(1-|u|^{2}\right) & \text { in } \Omega \\
-\nabla^{\perp} h=\left\langle i u, \nabla_{A} u\right\rangle & \text { in } \Omega
\end{array}\right.
\]
with boundary conditions
\[
\left\{\begin{array}{cc}
\nabla_{A} u \cdot \nu=0 & \text { on } \partial \Omega \\
h=h_{\mathrm{ex}} & \text { on } \partial \Omega .
\end{array}\right.
\]
The precise meaning of the quantities appearing here was given in Chapter 1. It is an important fact that this is a \(\mathbb{U}(1)\) gauge theory, i.e. all the physically meaningful quantities, such as the energy and the equations (GL) are invariant under the gauge-transformations
\[
\left\{\begin{array}{l}
u \mapsto u e^{i \Phi} \\
A \mapsto A+\nabla \Phi
\end{array}\right.
\]
where \(\Phi\) is any smooth real-valued function. One may easily check that, in addition to the energy, gauge-invariant quantities include \(|u|^{2}\) which represents the density of superconducting electrons, the magnetic field \(h=\nabla \times A\), and the superconducting current \(j:=\left\langle i u, \nabla_{A} u\right\rangle\). For more general gauge theories in theoretical physics, in particular non-Abelian ones, we refer to JaTau, MS.

\subsection*{7.2 Types of states, critical fields}

\subsection*{7.2.1 Types of solutions and phase transitions}

Three types of solutions (or states) to (GL) can be found:
\begin{itemize}
\item[1.] the normal solution : \(\left(u \equiv 0, \operatorname{curl} A \equiv h_{\mathrm{ex}}\right)\). This is a true solution to \((G L)\) and its energy is very easily computed: it is \(\frac{|\Omega|}{4 \varepsilon^{2}}\).
\item[2.] the Meissner solution (or superconducting solution) : \((u \equiv 1, A \equiv 0)\), and all its gauge-transforms. This is a true solution if \(h_{\mathrm{ex}}=0\), and a solution close to this one (i.e. with \(|u| \simeq 1\) everywhere) persists if \(h_{\mathrm{ex}}\) is not too large. Its energy is approximately \(G_{\varepsilon}(1,0)=\frac{h_{\mathrm{ex}}{ }^{2}}{2}|\Omega|\). By comparing these energies, we see that the Meissner solution is more favorable when \(h_{\mathrm{ex}}\) is small, while the normal solution is more favorable when \(h_{\mathrm{ex}}\) is large enough, more precisely when \(h_{\mathrm{ex}}>\frac{1}{\varepsilon \sqrt{2}}\).
\item[3.] the vortex solutions: there is another state, with vortices, called the mixed state where normal and superconducting phases co-exist, and which is more favorable for intermediate values of \(h_{\mathrm{ex}}\).
\end{itemize}

The physics gives us the following more precise results. There are three main critical values of \(h_{\mathrm{ex}}\) or critical fields \(H_{c_{1}}, H_{c_{2}}\), and \(H_{c_{3}}\), for which phase-transitions occur.
\begin{itemize}
\item[-] For \(h_{\mathrm{ex}}<H_{c_{1}}\) there are no vortices and the energy minimizer is the superconducting state \((u \equiv 1, A \equiv 0)\). (This is a true solution if \(h_{\mathrm{ex}}=0\), and a solution close to this one (i.e. with \(|u| \simeq 1\) everywhere) persists if \(h_{\mathrm{ex}}\) is not too large.) It is said that the superconductor "expels" the applied magnetic field, this is the "Meissner effect", and the corresponding solution is called the Meissner solution.
\item[-] For \(h_{\mathrm{ex}}=H_{c_{1}}\), which is of the order of \(|\log \varepsilon|\) as \(\varepsilon \rightarrow 0\), the first vortice(s) appear.
\item[-] For \(H_{c_{1}}<h_{\mathrm{ex}}<H_{c_{2}}\) the superconductor is in the "mixed phase" i.e. there are vortices, surrounded by superconducting phase where \(|u| \simeq 1\). The higher \(h_{\mathrm{ex}}>H_{c_{1}}\), the more vortices there are. The vortices repel each other so they tend to arrange in triangular Abrikosov lattices in order to minimize their repulsion.
\item[-] For \(h_{\mathrm{ex}}=H_{c_{2}} \sim \frac{1}{\varepsilon^{2}}\), the vortices are so densely packed that they overlap each other, and a second phase transition occurs, after which \(|u| \sim 0\) inside the sample, i.e. all superconductivity in the bulk of the sample is lost.
\item[-] For \(H_{c_{2}}<h_{\mathrm{ex}}<H_{c_{3}}\) superconductivity persists only near the boundary, this is called surface superconductivity. More details and the mathematical study of this transition are found in [FH1] and references therein.
\item[-] For \(h_{\mathrm{ex}}>H_{c_{3}}=O\left(\frac{1}{\varepsilon^{2}}\right)\) (defined in decreasing fields), the sample is completely in the normal phase, corresponding to the "normal" solution \(u \equiv\) \(0, h \equiv h_{\mathrm{ex}}\) of (GL). See [GP] for a proof.
\end{itemize}
The picture below represents the phase diagram for two-dimensional superconductors which is found in physics textbooks.

\begin{figure}
\includegraphics[alt={},max width=\textwidth]{https://cdn.mathpix.com/cropped/2dc3ac62-ec3d-49f7-8ef7-ddd579cb3e1e-109.jpg?height=637&width=669&top_left_y=425&top_left_x=614}
\captionsetup{labelformat=empty}
\caption{Figure 7.1. Phase diagram in \(\mathbb{R}^{2}\)}
\end{figure}

\subsection*{7.2.2 Vortex solutions}

We have already mentioned in Chapter 1 that vortices are isolated zeroes of the order parameter \(u\), and that they come with an integer topological degree.

When \(\varepsilon\) is small, the potential term in (7.1) implies that any discrepancy between \(|u|\) and 1 is strongly penalized, and a scaling argument hints that \(|u|\) is different from 1 only in regions of characteristic size \(\varepsilon\). A typical vortex centered at a point \(x_{0}\) "looks like" \(u=\rho e^{i \varphi}\) with \(\rho\left(x_{0}\right)=0\) and \(\rho(x)=f\left(\frac{\left|x-x_{0}\right|}{\varepsilon}\right)\) where \(f(0)=0\) and \(f\) tends to 1 as \(r \rightarrow+\infty\), i.e. its characteristic core size is \(\varepsilon\), and
\[
\frac{1}{2 \pi} \int_{\partial B\left(x_{0}, R \varepsilon\right)} \frac{\partial \varphi}{\partial \tau}=d \in \mathbb{Z}
\]
is its degree (note that the phase \(\varphi\) can only be understood as a "multi-valued function"). For example \(\varphi=d \theta\) where \(\theta\) is the polar angle centered at \(x_{0}\) yields a vortex of degree \(d\).

True radial solutions in \(\mathbb{R}^{2}\) of the Ginzburg-Landau equations of degree \(d\), of the form
\[
u_{d}(r, \theta)=f_{d}(r) e^{i d \theta}, \quad A_{d}(r, \theta)=g_{d}(r)(-\sin \theta, \cos \theta)
\]
have been shown to exist [Plo1, Plo2, BC]. In [GS], it was shown that they are stable for \(\varepsilon<1 / \sqrt{2}\) and \(|d| \leq 1\) and for \(\varepsilon \geq 1 / \sqrt{2}\), unstable otherwise.

Let us compute the approximate energy of the rescaled version of such a solution, in a bounded size domain (say \(B_{R}\) ) : letting \(\widetilde{u_{d}}(r, \theta)=u_{d}\left(\frac{r}{\varepsilon}, \theta\right)\) and
\[
\begin{aligned}
& \widetilde{A_{d}}(r, \theta)=\frac{1}{\varepsilon} A_{d}\left(\frac{r}{\varepsilon}, \theta\right), \\
&=\frac{1}{2} \int_{B_{R}}\left|\nabla_{\widetilde{A_{d}}} \widetilde{u_{d}}\right|^{2}=\frac{1}{2} \int_{B_{R / \varepsilon}}\left|\nabla_{A_{d}} u_{d}\right|^{2} \\
&=\frac{1}{2} \int_{B_{R / \varepsilon}}\left|\nabla f_{d}\right|^{2}+f_{d}^{2}\left|\nabla(d \theta)-A_{d}\right|^{2} \\
& \approx \frac{1}{2} \int_{B_{R / \varepsilon}}\left|\nabla f_{d}\right|^{2}+\frac{1}{2} \int_{0}^{R / \varepsilon} f_{d}^{2}\left(\frac{d}{r}\right)^{2} 2 \pi r d r d \theta \\
&=\pi d^{2} \int_{1}^{R / \varepsilon} \frac{d r}{r}=\pi d^{2} \log \frac{R}{\varepsilon},
\end{aligned}
\]
as \(\varepsilon \rightarrow 0\). Here we have used the fact that \(f_{d}\) is expected to have a cut-off effect in balls of lensgthscale \(\varepsilon\) near the vortex center (here the origin). The error in the above estimate is in fact \(O(1)\) as \(\varepsilon \rightarrow 0\). We thus see that with such an ansatz, in a solution with vortices, each of them "costs" at leading order an energy \(\pi d^{2}|\log \varepsilon|\), with \(d\) its degree.

In a bounded domain, there are indeed solutions with several such vortices glued together, for example arranged along a triangular lattice (their existence is proved at least as a bifurcation from the normal solution, see [Chap2, Alm].

\subsection*{7.2.3 Related models: superfluids and rotating Bose-Einstein condensates}

For comparison, it is interesting to mention the energy functional corresponding to the Gross-Pitaevskii model (in the so-called Thomas-Fermi regime) of superfluids such as Bose-Einstein condensates, in rotation with velocity vector \(\Omega\), and in a confining potential \(V\) (cf. Fe] for general reference and LieSei2 for the derivation from quantum mechanics)
\[
\operatorname{GP}(u)=\int_{\mathbb{R}^{2}}|\nabla u|^{2}-(\Omega \times x) \cdot\langle i u, \nabla u\rangle+V(x)|u|^{2}+G|u|^{4}
\]
which, after completing the squares can equivalently be written as
\[
\operatorname{GP}(u)=\int_{\mathbb{R}^{2}}|\nabla u-i \Omega \times x u|^{2}+\left(V(x)-\Omega^{2}\right)|u|^{2}+G|u|^{4}
\]
or
\[
\operatorname{GP}_{\varepsilon}(u)=\int_{\mathbb{R}^{2}}|\nabla u-i \Omega \times x u|^{2}+\frac{\left(V_{\mathrm{eff}}(x)-|u|^{2}\right)^{2}}{2 \varepsilon^{2}}
\]
for some effective potential \(V_{\text {eff }}\). The well-known analogy with the Ginzburg-Landau model is readily visible: the role of \(A\) is replaced by that of the angular momentum vector-field \(\Omega \times x\), and that of \(h_{\mathrm{ex}}\) by \(\Omega\). The effective potential \(V_{\text {eff }}\) (which depends on \(V, \Omega\), and \(G\) ) does not create significant differences from the constant 1 when \(\varepsilon\) is small compared to other characteristic constants. The limit
\(\varepsilon \rightarrow 0\) is called in this context the Thomas-Fermi regime. As a result of this strong analogy, the techniques developed for Ginzburg-Landau adapt well to treat such functionals, cf. the review article [CPRY] and references therein. The analogy functions well for rotation angles which are not too large, i.e. for the equivalent of the regime of \(h_{\mathrm{ex}}\) (much) smaller than the second critical field \(H_{c_{2}}\), but significantly breaks down after that, i.e. the physics is very different for very high rotation (but the mathematical tools are still useful).

\subsection*{7.3 Heuristics}

\subsection*{7.3.1 Rough heuristics}

Let us examine the competition between all the (nonnegative) terms appearing in (7.1). We will write \(u\) in trigonometric form as \(u=\rho e^{i \varphi}\), with again \(\varphi\) a "multivalued" function. For a configuration with vortices, we have the formal relation
\[
\nabla \times \nabla \varphi=2 \pi \sum_{i} d_{i} \delta_{a_{i}}
\]
where the \(a_{i}\) 's are the vortex centers, and the \(d_{i} \in \mathbb{Z}\) their degrees. This relation is true in the sense of distributions. To check it, it suffices to test against a smooth function and use (7.2) (note also that \(\nabla \times \nabla=0\) for true functions).

