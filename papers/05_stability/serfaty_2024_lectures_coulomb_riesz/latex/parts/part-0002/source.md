As previously we consider g given by (1.1.2) with \(\mathrm{d}-2 \leq \mathrm{s}<\mathrm{d}\).
Lemma 2.1 (Strict convexity). Assume \(\mu_{ \pm} \in \mathcal{P}\left(\mathbb{R}^{\mathbf{d}}\right)\) and \(\iint_{\mathbb{R}^{\mathbf{d}} \times \mathbb{R}^{\mathbf{d}}}|\mathrm{g}(x-y)| d \mu_{ \pm}(x) d \mu_{ \pm}(y)<\) \(+\infty\). Letting \(\mu=\mu_{+}-\mu_{-}\), we have
\[
\iint_{\mathbb{R}^{\mathrm{d}} \times \mathbb{R}^{\mathrm{d}}} \mathrm{~g}(x-y) d \mu(x) d \mu(y) \geq 0
\]
and the functional \(\mathcal{E}\) is strictly convex.
Proof. The map \(\mu \mapsto \int V d \mu\) is linear, so proving the convexity of \(\mathcal{E}\) reduces to showing that the quadratic function \(Q(f)=\iint \mathrm{g}(x-y) d f(x) d f(y)\), is convex over probability measures. Since
\[
\frac{1}{2} Q\left(f_{1}, f_{1}\right)+\frac{1}{2} Q\left(f_{2}, f_{2}\right)-Q\left(\frac{1}{2}\left(f_{1}+f_{2}\right)\right)=\frac{1}{4} Q\left(f_{1}-f_{2}\right),
\]
it suffices to show that \(Q\left(f_{1}-f_{2}\right) \geq 0\) for \(f_{1}, f_{2}\) two probability measures, for which it suffices to prove that \(Q(f) \geq 0\) if \(f\) is a signed Radon measure with \(\int f=0\), with equality if and only if \(f=0\).

Let us first consider \(f\) to be a Schwarz function with integral 0, and recall that \(\hat{\mathrm{g}}(\xi)=\) \(C_{\mathrm{d}, \mathrm{s}}|\xi|^{\mathrm{s}-\mathrm{d}} \geq 0\) for our choice (1.1.2) with \(\mathrm{d}-2 \leq \mathrm{s} \leq \mathrm{d}\) (see [Gra14, Theorem 2.4.6]) where \(\hat{c}\) denotes the Fourier transform. \({ }^{1}\) Also \(|\hat{f}(\xi)| \leq C \min (|\xi|, 1)\) since \(\int f=0\), while \(\hat{f}\) decays rapidly at infinity, thus \(\hat{\mathrm{g}}(\xi)|\hat{f}|^{2}(\xi) \in L^{1}\left(\mathbb{R}^{\mathrm{d}}\right)\) and
\[
Q(f)=\iint_{\mathbb{R}^{d} \times \mathbb{R}^{d}} \hat{\mathrm{~g}}(\xi)|\hat{f}|^{2}(\xi) d \xi
\]

We thus find \(Q(f) \geq 0\) in that case. For general \(f\), we mollify it by convolution with a Gaussian approximation of the Dirac mass \(\delta_{0}\), call it \(\phi_{\varepsilon}\), and let \(f_{\varepsilon}=\phi_{\varepsilon} * f\). Then \(\int_{\mathbb{R}^{\mathrm{d}}} f_{\varepsilon}=\int_{\mathbb{R}^{\mathrm{d}}} f=0\) and \(\hat{f}_{\varepsilon}=\hat{\phi}_{\varepsilon} \hat{f}\) decays like a Gaussian, so the previous reasoning applies and we find \(Q\left(f_{\varepsilon}\right) \geq 0\). To conclude we then argue that \(Q\left(f_{\varepsilon}\right) \rightarrow Q(f)\) by applying the dominated convergence theorem in physical space, and using the assumption. Also \(Q(f)=0\) implies \(\hat{f}=0\) by the same steps, hence \(f=0\) and \(Q\) is strictly convex over probability measures. \(\square\)

Remark 2.2. Less restrictive assumptions on g , for instance \(\hat{\mathrm{g}} \geq 0\), where \(\hat{\mathrm{g}}\) stands for the Fourier transform, suffice for the above result.

\footnotetext{
\({ }^{1}\) When \(\mathrm{s} \leq 0, \hat{\mathrm{~g}}\) has an additional Dirac at the origin, but it doesn't affect the argument since we test against \(|\hat{f}|^{2}\) which vanishes at the origin.
}

As a consequence of the lemma, there is a unique (if any) minimizer to (2.0.2) among probability measures.

The existence of a minimizer is a bit more delicate. To obtain it we make the following assumptions on the potential \(V\).
\begin{itemize}
\item[] : (A1) \(V\) is lower semi-continuous (l.s.c.) and bounded below.
\item[] : (A2) (growth assumption)
\end{itemize}
\[
\lim _{|x| \rightarrow+\infty}(V(x)+\mathrm{g}(x))=+\infty
\]
The first condition is there to ensure the lower semi-continuity of \(\mathcal{E}\) and that \(\inf \mathcal{E}>-\infty\), the second is made to ensure that \(\mathcal{E}\) is coercive. Of course, if \(\mathrm{s}>0\), condition (A2) is equivalent to the condition that \(V\) tends to \(+\infty\) at infinity.

We will repeatedly use the following
Remark 2.3. If g is as in (2.0.1), we have
\[
\mathrm{g}(x-y) \geq \mathrm{g}(x) \wedge \mathrm{g}(y) \mathbf{1}_{\mathrm{s}=0}+(\mathrm{g}(x)+\mathrm{g}(y)) \mathbf{1}_{\mathrm{s}<0}-C,
\]
for some \(C>0\) depending only on s, where \(\wedge\) denotes the minimum of two numbers and \(\mathbf{1}_{A}\) means 1 if \(A\) holds and 0 otherwise. Thus, under assumptions (A1), (A2), the function \(\mathrm{g}(x-y)+V(x)+V(y)\) is bounded below and tends to \(+\infty\) as \(|x|\) or \(|y| \rightarrow+\infty\).

Proof. For (2.1.1) we observe that when \(\mathrm{s}=0, \mathrm{~g}(x-y)=-\log |x-y| \geq-\log 2-\) \(\log \max (|x|,|y|)\), and when \(-1 \leq \mathrm{s}<0\), we can argue that \(\mathrm{g}(x-y) \geq \mathrm{g}(x)+\mathrm{g}(y)\). The case \(\mathrm{s}>0\) is obvious. The second assertion then follows from (2.1.1) and assumptions (A1), (A2), after distinguishing the cases \(\mathrm{s}>0, \mathrm{~s}=0\) and \(-1 \leq \mathrm{s}<0\). \(\square\)

Lemma 2.4 (Coercivity of \(\mathcal{E}\) ). Assume (A1) and (A2) are satisfied, and let \(\left\{\mu_{n}\right\}_{n}\) be a sequence in \(\mathcal{P}\left(\mathbb{R}^{\mathrm{d}}\right)\) such that \(\left\{\mathcal{E}\left(\mu_{n}\right)\right\}_{n}\) is bounded. Then, up to extraction of a subsequence, \(\mu_{n}\) converges to some \(\mu \in \mathcal{P}\left(\mathbb{R}^{\mathbf{d}}\right)\) in the weak sense of probabilities, and
\[
\liminf _{n \rightarrow \infty} \mathcal{E}\left(\mu_{n}\right) \geq \mathcal{E}(\mu),
\]
and \(\inf \mathcal{E}>-\infty\). In other words, \(\mathcal{E}\) is lower semi-continuous, bounded below, and its sub-level sets are compact.

Proof. Assume that \(\mathcal{E}\left(\mu_{n}\right) \leq C_{1}\) for each \(n\). By Remark 2.3, given any constant \(C_{2}>0\) there exists a compact set \(K \subset \mathbb{R}^{\mathrm{d}}\) such that
\[
\min _{(K \times K)^{c}}(\mathrm{~g}(x-y)+V(x)+V(y))>C_{2} .
\]
Also, by the same remark, we may write
\[
\mathrm{g}(x-y)+V(x)+V(y) \geq-C_{3}
\]
with \(C_{3}>0\). Rewriting then \(\mathcal{E}\) as
\[
\mathcal{E}(\mu)=\frac{1}{2} \iint_{\mathbb{R}^{\mathrm{d}}}(\mathrm{~g}(x-y)+V(x)+V(y)) d \mu(x) d \mu(y),
\]
we deduce from (2.1.3) that \(\mathcal{E}(\mu) \geq \frac{C_{2}}{2}\) for all \(\mu\), hence \(\inf \mathcal{E}>-\infty\), and the relations (2.1.3)-(2.1.4) and our assumption on \(\mu_{n}\) imply that
\[
C_{1} \geq \mathcal{E}\left(\mu_{n}\right) \geq-C_{3}+C_{2}\left(\mu_{n} \otimes \mu_{n}\right)\left((K \times K)^{c}\right) \geq-C_{3}+C_{2} \mu_{n}\left(K^{c}\right) .
\]
Since \(C_{2}\) can be made arbitrarily large, \(\mu_{n}\left(K^{c}\right)\) can be made arbitrarily small, which means precisely that \(\left\{\mu_{n}\right\}_{n}\) is a tight sequence of probability measures. By Prokhorov's theorem, it
thus has a convergent subsequence (still denoted \(\left\{\mu_{n}\right\}_{n}\) ), which converges to some probability \(\mu\). For any \(n\) and any \(M>0\), we may then write
\[
\iint \mathrm{g}(x-y) d \mu_{n}(x) d \mu_{n}(y) \geq \iint(\mathrm{g}(x-y) \wedge M) d \mu_{n}(x) d \mu_{n}(y)
\]
where \(\wedge\) denotes the minimum of two numbers. For each given \(M, \mathrm{~g}(x-y) \wedge M\) is continuous hence \(\mathrm{g}(x-y) \wedge M+V(x)+V(y)\) is l.s.c and bounded below (by Remark 2.3), and thus the weak convergence of \(\mu_{n}\) to \(\mu\), which implies the weak convergence of \(\mu_{n} \otimes \mu_{n}\) to \(\mu \otimes \mu\), yields
\[
\begin{aligned}
\liminf _{n \rightarrow+\infty} \mathcal{E}\left(\mu_{n}\right) & =\liminf _{n \rightarrow+\infty} \frac{1}{2} \iint(\mathrm{~g}(x-y)+V(x)+V(y)) d \mu_{n}(x) d \mu_{n}(y) \\
& \geq \liminf _{n \rightarrow+\infty} \frac{1}{2} \iint(\mathrm{~g}(x-y) \wedge M+V(x)+V(y)) d \mu_{n}(x) d \mu_{n}(y) \\
& \geq \frac{1}{2} \iint(\mathrm{~g}(x-y) \wedge M+V(x)+V(y)) d \mu(x) d \mu(y)
\end{aligned}
\]
The monotone convergence theorem then allows to let \(M \rightarrow+\infty\), and conclude that (2.1.2) holds. \(\square\)

We have seen above that \(\inf \mathcal{E}>-\infty\) thanks to (A1). The next question is to see whether \(\inf \mathcal{E}<+\infty\), i.e. that there exist probabilities with finite \(\mathcal{E}\) 's. For \(\mathrm{s}<0\) this is clear. For \(\mathrm{s} \geq 0\), this is directly related to the notion of (electrostatic, Bessel, or logarithmic) capacity, whose definition we now give. One may find it in [Lan72,ST97,EG15,AH96] or [LL01, Sec. 11.15], the formulations differ a bit but are essentially equivalent. It is usually not formulated this way for \(\mathrm{s}=0\) but it can be extended to that case without trouble.

Definition 2.5 (Capacity of a set). We define the capacity of a compact set \(K \subset \mathbb{R}^{\mathrm{d}}\) by
\[
\operatorname{cap}(K):=\Phi\left(\inf _{\mu \in \mathcal{P}(K)} \iint_{\mathbb{R}^{d}} \mathrm{~g}(x-y) d \mu(x) d \mu(y)\right),
\]
with \(\Phi(t)=e^{-t}\) if \(\mathrm{s}=0\) and \(\Phi(t)=t^{-1}\) if \(\mathrm{s}>0\), and where \(\mathcal{P}(K)\) denotes the set of probability measures supported in \(K\). Here the inf can be \(+\infty\) if there exists no probability measure \(\mu \in \mathcal{P}(K)\) such that \(\iint_{\mathbb{R}^{\mathrm{d}}} \mathrm{g}(x-y) d \mu(x) d \mu(y)<+\infty\). For a general set \(E\), we define \(\operatorname{cap}(E)\) as the supremum of \(\operatorname{cap}(K)\) over the compact sets \(K\) included in \(E\).

It is easy to check that capacity is increasing with respect to the inclusion of sets.
For \(\mathrm{s}<0\), in order to have a unified presentation, we use the word "capacity" to mean "cardinality".

A basic fact is that a set of zero capacity also has zero Lebesgue measure (see the references above). In fact \(\operatorname{cap}(E)=0\) is stronger than \(|E|=0\), it implies for example that the perimeter of \(E\) is also 0 . A property is said to hold "quasi-everywhere" (q.e.) if it holds everywhere except on a set of capacity zero. By the preceding lemma a property that holds q.e. also holds Lebesgue-almost everywhere (a.e.), whereas the converse is in general not true. In the case s < 0, since by capacity we mean cardinality, saying that a property holds q.e. just means that it holds everywhere.

For the sake of generality, it is interesting to consider potential \(V\) 's which can take the value \(+\infty\) (this is the same as imposing the constraint that the probability measures only
charge a specific set, the set where \(V\) is finite). We then need to place a third assumption
\[
\left\{x \in \mathbb{R}^{\mathrm{d}}, V(x)<+\infty\right\} \text { has positive capacity. }
\]
Note that with our notion of capacity, if \(\mathrm{s}<0\) this just means that \(\left\{x \in \mathbb{R}^{\mathrm{d}}, V(x)<+\infty\right\}\) is nonempty.

Lemma 2.6. Under assumptions (A1)-(A3), we have \(\inf \mathcal{E}<+\infty\).
Proof. The case s < 0 is obvious, it suffices to take \(\mu\) equal to a Dirac mass at a point where \(V\) is finite. Let us turn to the case \(\mathrm{s} \geq 0\). Let us define for any \(\varepsilon>0\) the set \(\Sigma_{\varepsilon}=\left\{x \left\lvert\, V(x) \leq \frac{1}{\varepsilon}\right.\right\}\). Since \(V\) is l.s.c. the sets \(\Sigma_{\varepsilon}\) are closed, and it is easy to see that assumption (A2) implies that they are also bounded, since it implies in all cases that \(V(x)\) tends to \(+\infty\) when \(|x| \rightarrow+\infty\).

The capacity of \(\Sigma_{0}=\left\{x \in \mathbb{R}^{\mathrm{d}}, V(x)<+\infty\right\}\) is positive by assumption. It is easily seen that the sets \(\left\{\Sigma_{\varepsilon}\right\}_{\varepsilon>0}\) form a decreasing family of compact sets with \(\bigcup_{\varepsilon>0} \Sigma_{\varepsilon}=\Sigma_{0}\), and by definition (see Definition 2.5 or the references given above) the capacity of \(\Sigma_{0}\) is the supremum of capacities of compact sets included in \(\Sigma_{0}\). Hence we have that \(\operatorname{cap}\left(\Sigma_{\varepsilon}\right)\) is positive for \(\varepsilon\) small enough. Then by definition there exists a probability measure \(\mu_{\varepsilon}\) supported in \(\Sigma_{\varepsilon}\) such that
\[
\iint \mathrm{g}(x-y) d \mu_{\varepsilon}(x) d \mu_{\varepsilon}(y)<+\infty .
\]
Of course, we also have \(\int V d \mu_{\varepsilon}<+\infty\) by definition of \(\Sigma_{\varepsilon}\). Hence \(\mathcal{E}\left(\mu_{\varepsilon}\right)<+\infty\), in particular \(\inf \mathcal{E}<+\infty\). \(\square\)

We may now give the main existence result, together with the characterization of the minimizer.

Remark 2.7. In the following we will not really use the particulars of the logarithmic and Riesz kernels. While uniqueness essentially requires g to have positive Fourier transform, the rest of the theorem still holds for a much more general class of g's, say g positive, monotone radial and satisfying \(\iint \mathrm{g}(x-y) d x d y<\infty\).

Theorem 2.1 (Frostman [Fro35], existence and characterization of the equilibrium measure). Under the assumptions (A1)-(A2)-(A3), the minimum of \(\mathcal{E}\) over \(\mathcal{P}\left(\mathbb{R}^{\mathrm{d}}\right)\) exists, is finite and is achieved by a unique \(\mu_{V}\), which has a compact support of positive capacity. In addition \(\mu_{V}\) is uniquely characterized by the fact that there exists a constant \(c\) such that
\[
\left\{\begin{array}{r}
h^{\mu_{V}}+V \geq c \quad \text { q.e. in } \mathbb{R}^{\mathrm{d}} \\
h^{\mu_{V}}+V=c \quad \text { q.e. in the support of } \mu_{V}
\end{array}\right.
\]
where
\[
h^{\mu_{V}}(x):=\int_{\mathbb{R}^{\mathrm{d}}} \mathrm{~g}(x-y) d \mu_{V}(y)
\]
is the electrostatic potential generated by \(\mu_{V}\). Moreover, the constant \(c\) must be
\[
c=2 \mathcal{E}\left(\mu_{V}\right)-\int_{\mathbb{R}^{\mathrm{d}}} V(x) d \mu_{V}(x)
\]

Definition 2.8. From now on, we denote by \(\zeta\) the function
\[
\zeta=h^{\mu_{V}}+V-c .
\]
We also denote \(\omega=\left\{x \in \mathbb{R}^{\mathrm{d}}, \zeta(x)=0\right\}\) and \(\Sigma=\operatorname{supp} \mu_{V}\).
We note that in view of (2.1.9), \(\zeta \geq 0\) a.e. and \(\zeta=0, \mu_{V}\)-a.e. Also,
\[
\Sigma \subset\{\zeta=0\} .
\]
The set \(\omega=\{\zeta=0\}\) corresponds to the contact set or coincidence set of the obstacle problem, while \(\Sigma\) is the set where the obstacle is active, sometimes called the droplet. We may place assumptions so that they coincide.

Here \(h^{\mu_{V}}\) is the self-generated (electrostatic) potential, while \(V\) is the external potential, so \(h^{\mu_{V}}+V\) corresponds to the total potential; \(\zeta\) is thus an effective potential. The theorem says that the equilibrium distribution \(\mu_{V}\) is one for which the total potential is minimized, and constant, in the support of the distribution.

Moreover, we claim that for every \(x \in \mathbb{R}^{\mathrm{d}}\)
\[
\zeta(x) \geq \mathrm{g}(x)+V(x)-C
\]
where \(C\) depends only on d,s and \(V\). Indeed,
\[
h^{\mu_{V}}(x)-\mathrm{g}(x)=\int_{\mathbb{R}^{\mathrm{d}}}(\mathrm{~g}(x-y)-\mathrm{g}(x)) d \mu_{V}(y)
\]
and since \(\mu_{V}\) is compactly supported the integral reduces to a compact set of \(y\), thus using (2.1.1) in the case \(\mathrm{s} \leq 0\), or direct estimate if \(\mathrm{s}>0\) we easily deduce that (2.1.15) is bounded below. The relation (2.1.14) then follows from (2.1.12).

The effective potential \(\zeta\) thus grows like \(V+\mathrm{g}\) at infinity.
Remark 2.9. It is sometimes of interest to consider "weakly confining potentials" for which (A2) barely fails, and the equilibrium still exists but will fail to be compactly supported, see for instance [Har12].

Example 2.10 (Capacity of a compact set). Let \(K\) be a compact set of positive capacity, and let \(V=0\) in \(K\) and \(V=+\infty\) in \(K^{c}\). In that case the minimization of \(\mathcal{E}\) is the same as the computation of the capacity of \(K\) as in (2.1.7). The support of the equilibrium measure \(\mu_{V}\) is contained in \(K\), and the associated Euler-Lagrange equation (2.1.9) states that the potential \(h^{\mu_{V}}\) is constant q.e. on the support of \(\mu_{V}\), a well-known result in physics.

Remark 2.11. Note that by (1.1.10), if \(\mathrm{s}=\mathrm{d}-2\), the function \(h^{\mu_{V}}\) solves :
\[
-\Delta h^{\mu_{V}}=\mathrm{c}_{\mathrm{d}} \mu_{V},
\]
where \(\mathrm{c}_{\mathrm{d}}\) is the constant defined in (1.1.11). In particular in the example above, if \(K\) is sufficiently regular and \(\mathrm{s}=\mathrm{d}-2\), one finds that \(\mu_{V}=0\) q.e. in \(K\), which indicates that \(\mu_{V}\) is supported on \(\partial K\).

Example 2.12 ( \(C^{1,1}\) potentials and RMT examples). In the Coulomb case \(\mathrm{s}=\mathrm{d}-2\), using again Remark 2.11 yields that if \(V \in C^{1,1}\),
\[
\mu_{V}=\frac{\Delta V}{\mathrm{c}_{\mathrm{d}}} \quad \text { in } \stackrel{\circ}{\Sigma}
\]
where \(\stackrel{\circ}{\Sigma}^{\circ}\) is the interior of \(\Sigma\), i.e. the density of the measure on the interior of its support is given by \(\frac{\Delta V}{c_{\mathrm{d}}}\). This will be proven in Proposition 2.15. For example if \(V\) is quadratic, then the measure \(\mu_{V}\) has constant density in the interior of its support.

This corresponds to the important examples of the energies that arise in random matrix theory, more precisely :
\begin{itemize}
\item[-] in dimension \(\mathrm{d}=2\), for \(V(x)=|x|^{2}\), one may check that \(\mu_{V}=\frac{1}{\pi} \mathbf{1}_{B_{1}}\) where 1 denotes a characteristic function and \(B_{1}\) is the unit ball, i.e. the equilibrium measure is the normalized Lebesgue measure on the unit disk (by uniqueness, \(\mu_{V}\) should be radially symmetric, and the combination of (2.1.16) with the constraint of being a probability measure imposes the support to be \(B_{1}\) ). This is known as the circle law for the Ginibre ensemble in the context of Random Matrix Theory (RMT). Its derivation (which can be seen as a consequence of Section 3.2 below) is attributed to Ginibre, Mehta, an unpublished paper of Silverstein and Girko [Gir84].
\item[-] in all Coulomb cases \(\mathrm{s}=\mathrm{d}-2\), the same holds, i.e. for \(V(x)=|x|^{2}\) we have \(\mu_{V}=\frac{\mathrm{d}}{\mathrm{c}_{\mathrm{d}}} \mathbf{1}_{B_{(2 / \mathrm{d})^{1 / \mathrm{d}}}}\) by the same reasoning.
\item[-] in dimension \(\mathrm{d}=1\), with \(\mathrm{s}=0\) and \(V(x)=x^{2}\), the equilibrium measure is \(\mu_{V}(x)=\frac{1}{2 \pi} \sqrt{4-x^{2}} \mathbf{1}_{|x| \leq 2}\), which corresponds in the context of RMT (GUE and GOE ensembles) to Wigner's semi-circle law, cf. [Wig55,Meh04].
\item[-] Examples of exact computations of equilibrium measures, with some surprising phenomena, are given in [CSW22, CSW23, Byu23].
\end{itemize}

Remark 2.13. In the Coulomb case \(\mathrm{s}=\mathrm{d}-2\), in view of (2.1.16) the density \(\mu_{V}(x)\) typically has a discontinuity on \(\partial \Sigma\). In contrast, in Riesz cases \(\mathrm{s} \in(\mathrm{d}-2, \mathrm{~d})\), the density \(\mu_{V}(x)\) is typically continuous and vanishing on \(\partial \Sigma\), as the semi-circle law provides an example of. In fact, the generic vanishing rate in Riesz cases is in \(\operatorname{dist}(x, \partial \Sigma)^{1-\frac{\mathrm{d}-\mathrm{s}}{2}}\), which can be deduced (see [PS, Appendix]) from the connection with the obstacle problem described in Section 2.4 below.

We now turn to the proof of Theorem 2.1, adapted from [ST97, Chap. 1].

Proof of Theorem 2.1. Step 1: Existence and uniqueness modulo compact support. The existence of a minimizer \(\mu_{V}\) follows directly from Lemmas 2.4 and 2.6, its uniqueness from Lemma 2.1 once compactness of the support is proven. Indeed, if \(\mu_{+}\)and \(\mu_{-}\)are two probabilities with compact support, to satisfy \(\iint|\mathrm{g}(x-y)| \mathrm{d} \mu_{ \pm}(x) d \mu_{ \pm}(y)<+\infty\) and be able to apply Lemma 2.1, it suffices to know that \(\left|\iint \mathrm{g}(x-y) d \mu_{ \pm}(x) d \mu_{ \pm}(y)\right|<+\infty\). When \(\mathrm{s}>0\) or \(\mathrm{s}<0\) it is clear since g has a sign, and when \(\mathrm{s}=0\) it follows from the fact that \(\mu_{ \pm}\)are compactly supported that the negative part of the integral is bounded. Let us now justify that \(-\infty<\iint \mathrm{g}(x-y) d \mu_{V}(x) d \mu_{V}(y)<+\infty\). First, since by (A1) \(V\) is bounded below and since \(\mathcal{E}\left(\mu_{V}\right)<+\infty\) by Lemma 2.6, we find that \(\iint \mathrm{g}(x-y) d \mu_{V}(x) d \mu_{V}(y)<+\infty\). Secondly, \(\iint \mathrm{g}(x-y) d \mu_{V}(x) d \mu_{V}(y)>-\infty\) since by definition g is bounded below on compact sets and \(\mu_{V}\) has compact support.

It remains to show that \(\mu_{V}\) has compact support of finite capacity and that (2.1.9) holds.
Step 2: compact support. Using Remark 2.3, we may find a compact set \(K\) such that \(\mathrm{g}(x-y)+V(x)+V(y) \geq 2\left(\mathcal{E}\left(\mu_{V}\right)+1\right)\) outside of \(K \times K\).

Assume that \(\mu_{V}\) has mass outside \(K\), i.e. assume \(\mu_{V}(K)<1\), and define the new probability measure
\[
\tilde{\mu}:=\frac{\left.\mu_{V}\right|_{K}}{\mu_{V}(K)} .
\]
We want to show that \(\tilde{\mu}\) has less or equal energy \(\mathcal{E}(\tilde{\mu})\) than \(\mu_{V}\), in order to get a contradiction. One may compute \(\mathcal{E}\left(\mu_{V}\right)\) in the following way :
\[
\begin{aligned}
\mathcal{E}\left(\mu_{V}\right) & =\frac{1}{2} \iint_{K \times K}(\mathrm{~g}(x-y)+V(x)+V(y)) d \mu_{V}(x) d \mu_{V}(y) \\
& +\frac{1}{2} \iint_{(K \times K)^{c}}(\mathrm{~g}(x-y)+V(x)+V(y)) d \mu_{V}(x) d \mu_{V}(y) \\
& \geq \mu_{V}(K)^{2} \mathcal{E}(\tilde{\mu})+\frac{1}{2} \min _{(K \times K)^{c}}(\mathrm{~g}(x-y)+V(x)+V(y))\left(1-\iint_{K \times K} d \mu_{V} d \mu_{V}\right) .
\end{aligned}
\]
By choice of \(K\), and since we assumed \(\mu_{V}(K)<1\), this implies that
\[
\mathcal{E}\left(\mu_{V}\right) \geq \mu_{V}(K)^{2} \mathcal{E}(\tilde{\mu})+\left(1-\mu_{V}(K)^{2}\right)\left(\mathcal{E}\left(\mu_{V}\right)+1\right)
\]
and thus
\[
\mathcal{E}(\tilde{\mu}) \leq \frac{\mathcal{E}\left(\mu_{V}\right)}{\mu_{V}(K)^{2}}+\frac{\mu_{V}(K)^{2}-1}{\mu_{V}(K)^{2}}\left(\mathcal{E}\left(\mu_{V}\right)+1\right)<\mathcal{E}\left(\mu_{V}\right),
\]
a contradiction with the minimality of \(\mu_{V}\). We thus conclude that \(\mu_{V}\) has compact support. The fact that the support of \(\mu_{V}\) has positive capacity is an immediate consequence of the fact that \(\mathcal{E}\left(\mu_{V}\right)<\infty\) and the definition of capacity.

Step 3. We turn to the proof of the Euler-Lagrange equations (2.1.9). For this, we use the "method of variations" which consists in continuously deforming \(\mu_{V}\) into other admissible probability measures.
Let \(\nu\) in \(\mathcal{P}\left(\mathbb{R}^{\mathrm{d}}\right)\) such that \(\mathcal{E}(\nu)<+\infty\), and consider the probability measure \((1-t) \mu_{V}+t \nu\) for \(t\) in \([0,1]\). Since \(\mu_{V}\) minimizes \(\mathcal{E}_{V}\), we have
\[
\mathcal{E}\left((1-t) \mu_{V}+t \nu\right) \geq \mathcal{E}\left(\mu_{V}\right), \text { for all } t \in[0,1] .
\]
By letting \(t \rightarrow 0^{+}\)and keeping only the first order terms in \(t\), one obtains the "functional derivative" of \(\mathcal{E}\) at \(\mu_{V}\). More precisely, writing
\[
\iint \frac{1}{2} \mathrm{~g}(x-y) d\left((1-t) \mu_{V}+t \nu\right)(x) d\left((1-t) \mu_{V}+t \nu\right)(y)+\int V(x) d\left((1-t) \mu_{V}+t \nu\right)(x) \geq \mathcal{E}\left(\mu_{V}\right),
\]
one easily gets that
\[
\begin{aligned}
\mathcal{E}\left(\mu_{V}\right)+t\left[\frac{1}{2} \iint \mathrm{~g}(x-y) d\left(\nu-\mu_{V}\right)(x)\right. & d \mu_{V}(y)+\frac{1}{2} \iint \mathrm{~g}(x-y) d\left(\nu-\mu_{V}\right)(y) d \mu_{V}(x) \\
& \left.+\int V(x) d\left(\nu-\mu_{V}\right)(x)\right]+O\left(t^{2}\right) \geq \mathcal{E}\left(\mu_{V}\right)
\end{aligned}
\]
Here, we may cancel the identical order 0 terms \(\mathcal{E}\left(\mu_{V}\right)\) on both sides, and note that in view of (2.1.10) the expression between brackets can be rewritten as \(\int h^{\mu_{V}}(x) d\left(\nu-\mu_{V}\right)(x)+\)
\(\int V(x) d\left(\nu-\mu_{V}\right)(x)\). Next, dividing the inequality by \(t>0\), and letting \(t \rightarrow 0^{+}\), we obtain that for all \(\nu\) in \(\mathcal{P}\left(\mathbb{R}^{\mathrm{d}}\right)\) such that \(\mathcal{E}(\nu)<+\infty\),
\[
\int h^{\mu_{V}}(x) d\left(\nu-\mu_{V}\right)(x)+\int V(x) d\left(\nu-\mu_{V}\right)(x) \geq 0
\]
or equivalently
\[
\int\left(h^{\mu_{V}}+V\right)(x) d \nu(x) \geq \int\left(h^{\mu_{V}}+V\right)(x) d \mu_{V}(x)
\]
Defining the constant \(c\) by
\[
\begin{aligned}
c:=2 \mathcal{E}\left(\mu_{V}\right)-\int V d \mu_{V}=\iint \mathrm{g}(x-y) d \mu_{V}(x) d \mu_{V}(y)+\int & V d \mu_{V} \\
& =\int\left(h^{\mu_{V}}+V\right) d \mu_{V}
\end{aligned}
\]
(2.1.23) asserts that
\[
\int\left(h^{\mu_{V}}+V\right) d \nu \geq c
\]
for all probability measures \(\nu\) on \(\mathbb{R}^{\mathrm{d}}\) such that \(\mathcal{E}(\nu)<+\infty\). Note that at this point, if we relax the condition \(\mathcal{E}(\nu)<+\infty\), then choosing \(\nu\) to be a Dirac mass when applying (2.1.25) would yield
\[
h^{\mu_{V}}+V \geq c
\]
pointwise. However, Dirac masses have infinite energy \(\mathcal{E}\), and we can only prove that (2.1.26) holds quasi-everywhere, which we do now.

Assume not, then there exists a set \(K\) of positive capacity such that (2.1.26) is false on \(K\). By definition of the capacity of \(K\) as as supremum of capacities over compact sets included in \(K\), we may in fact suppose that \(K\) is compact. By definition, this means that there is a probability measure \(\nu\) supported in \(K\) such that
\[
\iint \mathrm{g}(x-y) d \nu(x) d \nu(y)<+\infty .
\]
Let us observe that \(-h^{\mu_{V}}\) is bounded above on any compact set (this is clear if \(\mathrm{s}>0\) because then g is positive and so is \(h^{\mu_{V}}\), and can be easily checked for \(\mathrm{s} \leq 0\) because -g is then bounded above on any compact set and \(\mu_{V}\) has compact support). By assumption, equation (2.1.26) is false on \(K\), that is \(V<c-h^{\mu_{V}}\) on \(K\). Integrating this inequality against \(\nu\) gives
\[
\int V d \nu=\int_{K} V d \nu<\int_{K}\left(c-h^{\mu_{V}}\right) d \nu<+\infty
\]
which, combined with (2.1.27) ensures that \(\mathcal{E}(\nu)\) is finite. But then (2.1.25) must hold, which contradicts (2.1.28). We have thus shown that
\[
h^{\mu_{V}}+V \geq c \text { q.e., }
\]
which is the first of the relations (2.1.9).
For the second one, let us denote by \(E\) the set where the previous inequality (2.1.29) fails. We know that \(E\) has zero capacity, but since \(\mu_{V}\) satisfies \(\mathcal{E}\left(\mu_{V}\right)<+\infty\), it does not charge
sets of zero capacity (otherwise one could restrict \(\mu_{V}\) to such a set, normalize its mass to 1 and get a contradiction with the definition of a zero capacity set). Hence we have
\[
h^{\mu_{V}}+V \geq c \quad \mu_{V} \text {-a.e. }
\]
Integrating this relation against \(\mu_{V}\) yields
\[
\int\left(h^{\mu_{V}}+V\right) d \mu_{V} \geq c
\]
but in view of (2.1.24) this implies that equality must hold in (2.1.30) \(\mu_{V}\)-almost everywhere. This establishes the second Euler-Lagrange equation in (2.1.9) and (2.1.11) holds by (2.1.24).

Step 4. We show that the relations (2.1.9) uniquely characterize the minimizer of \(\mathcal{E}_{V}\). Assume that \(\mu\) is another probability solving (2.1.9) with some constant \(c^{\prime}\), and set, for \(t \in[0,1], \mu_{t}:=t \mu+(1-t) \mu_{V}\), hence \(h^{\mu_{t}}=t h^{\mu}+(1-t) h^{\mu_{V}}\). We have
\[
\begin{aligned}
\mathcal{E}\left(\mu_{t}\right)=\frac{1}{2} \int\left(t h^{\mu}(x)+(1-t)\right. & \left.h^{\mu_{V}}(x)+2 V(x)\right) d \mu_{t}(x) \\
= & \frac{t}{2} \int\left(h^{\mu}(x)+V(x)\right) d \mu_{t}(x) \\
& +\frac{(1-t)}{2} \int\left(h^{\mu_{V}}(x)+V(x)\right) d \mu_{t}(x)+\frac{1}{2} \int V(x) d \mu_{t}(x)
\end{aligned}
\]
By assumption, \(h^{\mu}+V \geq c^{\prime}\) and \(h^{\mu_{V}}+V \geq c\) almost everywhere. We thus get that
\[
\begin{aligned}
\mathcal{E}\left(\mu_{t}\right) \geq \frac{1}{2}\left(t c^{\prime}+(1-t) c\right)+\frac{1}{2} \int V & (x)\left(t d \mu(x)+(1-t) d \mu_{V}(x)\right) \\
& =\frac{t}{2}\left(c^{\prime}+\int V d \mu\right)+\frac{(1-t)}{2}\left(c+\int V d \mu_{V}\right) .
\end{aligned}
\]
On the other hand, by (2.1.11) we have
\[
\mathcal{E}(\mu)=\frac{1}{2}\left(c^{\prime}+\int V d \mu\right) \text { and } \mathcal{E}\left(\mu_{V}\right)=\frac{1}{2}\left(c+\int V d \mu_{V}\right) .
\]
Hence (2.1.32) asserts that \(\mathcal{E}\left(\mu_{t}\right) \geq t \mathcal{E}(\mu)+(1-t) \mathcal{E}\left(\mu_{V}\right)\), which is impossible by strict convexity of \(\mathcal{E}\) unless \(\mu=\mu_{V}\). This proves that the two measures \(\mu\) and \(\mu_{V}\) must coincide. \(\square\)

Henceforth, we will assume that \(\mu_{V}\) is a measure that is absolutely continuous with respect to the Lebesgue measure and we will use the same notation for a measure \(d \mu\) and its density \(\mu(x)\).

\subsection*{2.2. A first electric rewriting}

We now reformulate the energy \(\mathcal{E}\) in terms of the "electric" potential of (2.1.10). This electric rewriting is easy in the Coulomb case and well-known in physics (see for instance [JGP94]). It consists in using the fact that g is the Coulomb kernel and thus satisfies (1.1.10), to deduce that the Coulomb potential defined by
\[
h^{\mu}=\mathrm{g} * \mu=\int \mathrm{g}(\cdot-y) d \mu(y)
\]
(whenever the integral is convergent) satisfies
\[
-\Delta h^{\mu}=\mathrm{c}_{\mathrm{d}} \mu,
\]
which allows to rewrite
\[
\iint_{\mathbb{R}^{d} \times \mathbb{R}^{d}} \mathrm{~g}(x-y) d \mu(x) d \mu(y)=\int_{\mathbb{R}^{d}} h^{\mu}(x) d \mu(x)=-\frac{1}{\mathrm{c}_{d}} \int_{\mathbb{R}^{d}} h^{\mu} \Delta h^{\mu}=\frac{1}{\mathrm{c}_{d}} \int_{\mathbb{R}^{d}}\left|\nabla h^{\mu}\right|^{2} .
\]
This rewriting has used Green's formula and assumed that the boundary terms at infinity that it generates vanish. This is not always the case: it is true if \(\mathrm{s}>0\) (or \(\mathrm{d} \geq 3\) ) but it is not true for \(\mathrm{s} \leq 0\) i.e. for the logarithmic case in two dimensions or for the one-dimensional Coulomb kernel, because these do not vanish at infinity. In these cases, (2.2.1) will instead only hold for the differences of two probability measures \(\mu=\mu_{+}-\mu_{-}\)which are such that \(\int_{\mathbb{R}^{\mathrm{d}}} \mu=0\) and \(h^{\mu}\) decays at higher order at infinity. This is closely related to what was done in Lemma 2.1.

In order to present results valid for the general Riesz case, it is useful to first describe the dimension extension representation of fractional Laplacians, that will be used throughout the text.
2.2.1. Extension representation of the fractional Laplacian. The extension method is found in work of Molchanov and Ostrovskii [MO69] in their studies of symmetric stable processes, and was made systematic by Caffarelli-Silvestre [CS07]. The difficulty with the fractional Laplacian is that it is a nonlocal operator. The extension representation allows to revert to a local operator. It consists in seeing \(\mathbb{R}^{\mathrm{d}}\) as embedded into \(\mathbb{R}^{\mathrm{d}+1}=\left\{(x, y), x \in \mathbb{R}^{\mathrm{d}}, y \in \mathbb{R}\right\}\), by identifying it with \(\mathbb{R}^{\mathrm{d}} \times\{0\}\). Let us denote by \(\delta_{\mathbb{R}^{\mathrm{d}}}\) the uniform measure on \(\mathbb{R}^{\mathrm{d}} \times\{0\}\), i.e. the distribution such that for any smooth \(\varphi(x, y)\) (with \(x \in \mathbb{R}^{\mathrm{d}}, y \in \mathbb{R}\) ) we have
\[
\int_{\mathbb{R}^{\mathrm{d}+1}} \varphi \delta_{\mathbb{R}^{\mathrm{d}}}=\int_{\mathbb{R}^{\mathrm{d}}} \varphi(x, 0) d x
\]

Then, as observed in [CS07], g can be seen as the restriction to the \(\mathbb{R}^{\mathrm{d}}\) hyperplane of the kernel of the weighted divergence form operator
\[
-\operatorname{div}\left(|y|^{\gamma} \nabla \cdot\right)
\]
where \(y \in \mathbb{R}\) stands for the last (or \(x_{\mathrm{d}+1}\) ) coordinate in \(\mathbb{R}^{\mathrm{d}+1}\) and \(\gamma\) is given by
\[
\gamma=\mathrm{s}-\mathrm{d}+1 .
\]

In the one dimensional \(\log\) case \(\mathrm{s}=0, \mathrm{~g}(x)=-\log |x|\) is the kernel of the half-Laplacian, and it is known that the half-Laplacian can be made to correspond to the Laplacian by adding one extra space dimension.

In general dimension, the half-Laplacian is associated to \(\mathrm{d}-\mathrm{s}=1\), hence \(\gamma=0\), and it can be viewed as the kernel of a full Laplacian: if one wants to solve
\[
(-\Delta)^{\frac{1}{2}} u=f \quad \text { in } \mathbb{R}^{\mathrm{d}}
\]
it suffices to solve
\[
-\Delta u=f \delta_{\mathbb{R}^{\mathrm{d}}} \quad \text { in } \mathbb{R}^{\mathrm{d}+1}
\]
where \(\delta_{\mathbb{R}^{d}}\) is as above, and consider the \(\mathbb{R}^{d} \times\{0\}\) trace of the solution. Note that \(u\) is automatically harmonic away from \(\mathbb{R}^{\mathrm{d}} \times\{0\}\), and that its Laplacian is, in the distributional sense, equal to (half) the jump of the normal derivative across \(\mathbb{R}^{\mathrm{d}} \times\{0\}\).

We will use this extension representation in all the book whenever we deal with Riesz interaction. It allows to view g as the kernel of a local operator, \(-\operatorname{div}\left(|y|^{\gamma} \nabla\right)\). The weight \(|y|^{\gamma}\) does not introduce much change in the computations, and up to adding one dimension, this will allows us to treat the Riesz case similarly to the Coulomb case in many instances.

Indeed, the cases with extension can be treated in a unified way with the Coulomb cases by working in \(\mathbb{R}^{\mathrm{d}+\mathrm{k}}\) where \(\mathrm{k}=0\) in the Coulomb cases, \(\mathrm{k}=1\) otherwise, and setting
\[
\gamma=\mathrm{s}+2-\mathrm{k}-\mathrm{d},
\]
which is 0 in the Coulomb case. From now on we will use this unified formulation. The reader only interested in the Coulomb case can just set \(\mathrm{k}=0\) (i.e. remove the dimension extension) and \(\gamma=0\), i.e. remove the \(|y|^{\gamma}\) weight and replace \(\operatorname{div}\left(|y|^{\gamma} \nabla \cdot\right)\) by the Laplacian.

Again, the main feature we will use is that the extended g is a fundamental solution for the degenerate elliptic operator \(-\frac{1}{\mathrm{c}_{\mathrm{d}, \mathrm{s}}} \operatorname{div}\left(|y|^{\gamma} \nabla \cdot\right)\) in \(\mathbb{R}^{\mathrm{d}+\mathrm{k}}\), where \(\mathrm{c}_{\mathrm{d}, \mathrm{s}}\) is as in (1.1.12), i.e.,
\[
-\operatorname{div}\left(|y|^{\gamma} \nabla \mathrm{g}\right)=\mathrm{c}_{\mathrm{d}, \mathrm{~s}} \delta_{0} \quad \text { in } \mathbb{R}^{\mathrm{d}+\mathrm{k}}
\]
with equality in the sense of distributions. This way, for any distribution \(f\) on \(\mathbb{R}^{d}\), the potential
\[
\mathrm{g} * f=\int_{\mathbb{R}^{\mathrm{d}}} \mathrm{~g}\left(x-x^{\prime}\right) f\left(x^{\prime}\right) d x^{\prime}
\]
can naturally be extended into a potential on \(\mathbb{R}^{\mathrm{d}+\mathrm{k}}\)
\[
h^{f}(x, y):=\int_{\mathbb{R}^{\mathrm{d}}} \mathrm{~g}\left((x, y)-\left(x^{\prime}, 0\right)\right) f\left(x^{\prime}\right) d x^{\prime}
\]
satisfying
\[
-\operatorname{div}\left(|y|^{\gamma} \nabla h^{f}\right)=\mathrm{c}_{\mathrm{d}, \mathrm{~s}} f \delta_{\mathbb{R}^{\mathrm{d}}} \quad \text { in } \mathbb{R}^{\mathrm{d}+\mathrm{k}} .
\]
2.2.2. First electric rewriting in Riesz cases. The electric rewriting is another point of view on the fact that by Plancherel's theorem, since \(\hat{\mathrm{g}}=C_{\mathrm{d}, \mathrm{s}}|\xi|^{\mathrm{s}-\mathrm{d}}\), we may rewrite formally
\[
\iint_{\mathbb{R}^{d} \times \mathbb{R}^{d}} \mathrm{~g}(x-y) d \mu(x) d \mu(x)=\int_{\mathbb{R}^{d}} \hat{\mathrm{~g}}(\xi)|\hat{\mu}(\xi)|^{2} d \xi=C_{\mathrm{d}, \mathrm{~s}} \int_{\mathbb{R}^{d}}|\xi|^{\mathrm{s}-\mathrm{d}}|\hat{\mu}(\xi)|^{2} d \xi=C_{\mathrm{d}, \mathrm{~s}}\|\mu\|_{\dot{H}^{\frac{\mathrm{s}-\mathrm{d}}{2}}}^{2}\left(\mathbb{R}^{\mathrm{d}}\right)
\]
where \(\dot{H}^{m}\left(\mathbb{R}^{\mathbf{d}}\right)\) denotes the homogeneous Sobolev space defined as the completion of Schwartz functions for the semi-norm
\[
\|f\|_{\dot{H}^{m}\left(\mathbb{R}^{d}\right)}^{2}=\int_{\mathbb{R}^{d}}|\xi|^{2 m}|\hat{f}(\xi)|^{2} d \xi .
\]

Proposition 2.14 (Electric reformulation for Riesz interactions). If \(\mathrm{s}>0\), for any bounded Radon measure \(\mu\) of finite mass in \(\mathbb{R}^{\mathrm{d}}\) such that \(\iint \mathrm{g}(x-y) d \mu(x) d \mu(y)<+\infty\), letting \(h^{\mu}=\mathrm{g} *\left(\mu \delta_{\mathbb{R}^{\mathrm{d}}}\right)\) in the sense of distributions, we have \(h^{\mu} \in L_{\text {loc }}^{1}\left(\mathbb{R}^{\mathrm{d}+\mathrm{k}}\right)\) and
\[
\iint_{\mathbb{R}^{d} \times \mathbb{R}^{d}} \mathrm{~g}(x-y) d \mu(x) d \mu(y)=\frac{1}{\mathrm{c}_{d, \mathrm{~s}}} \int_{\mathbb{R}^{d+\mathrm{k}}}|y|^{\gamma}\left|\nabla h^{\mu}\right|^{2} .
\]

If \(\mathrm{s} \leq 0\), then for \(\mu_{+}\)and \(\mu_{-}\)probability measures on \(\mathbb{R}^{\mathrm{d}}\), each satisfying
\[
\iint_{\mathbb{R}^{d} \times \mathbb{R}^{d}}|\mathrm{~g}(x-y)| d \mu_{ \pm}(x) d \mu_{ \pm}(y)<+\infty,
\]
letting \(\mu=\mu_{+}-\mu_{-}\), the potential \(h^{\mu}=\mathrm{g} *\left(\mu \delta_{\mathbb{R}^{\mathrm{d}}}\right)\) is in \(L_{\text {loc }}^{1}\left(\mathbb{R}^{\mathrm{d}+\mathrm{k}}\right)\) and we have
\[
\iint_{\mathbb{R}^{d} \times \mathbb{R}^{d}} \mathrm{~g}(x-y) d \mu(x) d \mu(y)=\frac{1}{\mathrm{c}_{d, \mathrm{~s}}} \int_{\mathbb{R}^{d+\mathrm{k}}}|y|^{\gamma}\left|\nabla h^{\mu}\right|^{2}<+\infty .
\]

This also coincides with the fractional Sobolev norm \(\left\|h^{\mu}\right\|_{\dot{H}^{\frac{\mathrm{d}-\mathrm{s}}{2}}}^{2}\) or \(\|\mu\|_{\dot{H}^{\frac{\mathrm{s}-\mathrm{d}}{2}}}^{2}\).

Proof. Step 1: definition of the potential. We first check that \(h^{\mu} \in L_{\text {loc }}^{1}\left(\mathbb{R}^{\mathrm{d}+\mathrm{k}}\right)\). Let \(U\) be a bounded set in \(\mathbb{R}^{\mathrm{d}+\mathrm{k}}\), we have \(\int_{U}|\mathrm{~g}(x-y)| d x<+\infty\) since \(\mathrm{s}<\mathrm{d}\), and thus by Fubini-Tonelli, we may write
\[
\int_{U} h^{\mu}=\int_{U} \int_{\mathbb{R}^{\mathrm{d}}} \mathrm{~g}(x-y) d \mu(y) d x=\int_{\mathbb{R}^{\mathrm{d}}} \int_{U} \mathrm{~g}(x-y) d x d \mu(y)<+\infty,
\]
hence the claim.
Step 2: The case \(\mathrm{s} \leq 0, \mu\) smooth and compactly supported. Let us first assume that \(\mu_{ \pm}\)are both bounded, Lipschitz and compactly supported densities. This guarantees that \(h^{\mu}\) is well-defined as \(\int \mathrm{g}(x-y) \mu(y) d y\), and the same for \(\nabla h^{\mu}\) as \(\int \mathrm{g}(x-y) \nabla \mu(y) d y\). The fact that \(\int \mu_{+}=\int \mu_{-}\)implies that \(h^{\mu}\) decays like \(\frac{1}{|x|^{\mathrm{s}+1}}\) while \(\nabla h^{\mu}\) decays like \(\frac{1}{|x|^{\mathrm{s}+2}}\). To see this it suffices to write
\[
h^{\mu}(x)=\int_{\mathbb{R}^{\mathrm{d}}}(\mathrm{~g}(x-y)-\mathrm{g}(x)) d \mu_{+}(y)-(\mathrm{g}(x-y)-\mathrm{g}(x)) d \mu_{-}(y)
\]
and argue that \(|\mathrm{g}(x-y)-\mathrm{g}(x)| \leq \frac{C}{|x|^{\mathrm{s}+1}}\) for all \(x\) large enough when \(y\) remains in the compact support of \(\mu_{ \pm}\), and similarly for \(\nabla h^{\mu}\).

Using Green's formula, we have for any \(R, B_{R}\) being the ball centered at 0 and of radius \(R\) in \(\mathbb{R}^{\mathrm{d}+\mathrm{k}}\) and \(\nu\) the outer unit normal,
\[
\int_{B_{R}}|y|^{\gamma}\left|\nabla h^{\mu}\right|^{2}=\int_{\partial B_{R}}|y|^{\gamma} \frac{\partial h^{\mu}}{\partial \nu} h^{\mu}-\int_{B_{R}} h^{\mu} \operatorname{div}\left(|y|^{\gamma} \nabla h^{\mu}\right) .
\]
The boundary term is bounded by \(R^{-2 \mathrm{~s}-3} \int_{\partial B_{R}}|y|^{\gamma}=R^{-2 \mathrm{~s}-3+\mathrm{d}+\mathrm{k}-1+\gamma}\), and using (2.2.4) this is \(R^{-\mathrm{s}-2}\) which tends to 0 as \(R \rightarrow \infty\) since \(\mathrm{s} \geq-1\) in the cases we consider. Taking the limit, we obtain that
\[
\int_{\mathbb{R}^{\mathrm{d}+\mathrm{k}}}|y|^{\gamma}\left|\nabla h^{\mu}\right|^{2}=-\int_{\mathbb{R}^{\mathrm{d}+\mathrm{k}}} h^{\mu} \operatorname{div}\left(|y|^{\gamma} \nabla h^{\mu}\right)=\mathrm{c}_{\mathrm{d}, \mathrm{~s}} \int_{\mathbb{R}^{\mathrm{d}}} h^{\mu} \mu=\iint_{\mathbb{R}^{\mathrm{d}} \times \mathbb{R}^{\mathrm{d}}} \mathrm{~g}(x-y) d \mu(x) d \mu(y) .
\]

Step 3: The general case \(s \leq 0\). Let us first consider, as in the proof of Lemma 2.1, a Gaussian mollification \(\phi_{\varepsilon} * \mu_{ \pm}\)of \(\mu_{ \pm}\), where \(\phi_{\varepsilon}\) is a Gaussian approximation of the identity. Letting \(\mu^{\varepsilon}=\phi_{\varepsilon} * \mu\), we have \(\int \mu^{\varepsilon}=0\), and \(\mu^{\varepsilon} \rightarrow \mu\) weakly and in \(\dot{H}^{\frac{\mathrm{s}-\mathrm{d}}{2}}\). Finally, by standard properties of mollifiers,
\[
\lim _{\varepsilon \rightarrow 0} \iint_{\mathbb{R}^{d} \times \mathbb{R}^{d}} \mathrm{~g}(x-y) d \mu^{\varepsilon}(x) d \mu^{\varepsilon}(y)=\iint_{\mathbb{R}^{d} \times \mathbb{R}^{d}} \mathrm{~g}(x-y) d \mu(x) d \mu(y) .
\]
Moreover, (2.2.7) is correct for Gaussian decaying functions such as \(\mu^{\varepsilon}\), thus by finiteness of \(\iint_{\mathbb{R}^{\mathrm{d}} \times \mathbb{R}^{\mathrm{d}}} \mathrm{g}(x-y) d \mu(x) d \mu(y)\), the sequence \(\left\{\mu^{\varepsilon}\right\}_{\varepsilon}\) is Cauchy in \(\dot{H}^{\frac{\mathrm{s}-\mathrm{d}}{2}}\) and converges in \(\dot{H}^{\frac{\mathrm{s}-\mathrm{d}}{2}}\) to \(\mu\).

Next, we may consider truncations \(\mu_{ \pm}^{\varepsilon, n}\) which are bounded, Lipschitz and compactly supported, such that \(\int \mu_{+}^{\varepsilon, n}=\int \mu_{-}^{\varepsilon, n}\), and \(\mu_{ \pm}^{\varepsilon, n} \rightarrow \mu_{ \pm}^{\varepsilon}\) as \(n \rightarrow \infty\), pointwise and with domination. For instance, it suffices to restrict the \(\mu_{ \pm}^{\varepsilon}\) to the compact level sets \(\left\{\mu_{ \pm}^{\varepsilon}>\frac{1}{n}\right\}\), subtract off \(1 / n\), and then normalize by a factor that makes the restricted measures probabilities. The result of Step 2 applies to \(\mu^{\varepsilon, n}:=\mu_{+}^{\varepsilon, n}-\mu_{-}^{\varepsilon, n}\) and yields that
\[
\iint_{\mathbb{R}^{\mathrm{d}} \times \mathbb{R}^{\mathrm{d}}} \mathrm{~g}(x-y) d \mu^{\varepsilon, n}(x) d \mu^{\varepsilon, n}(y)=\int_{\mathbb{R}^{\mathrm{d}+\mathrm{k}}}|y|^{\gamma}\left|\nabla h^{\mu^{\varepsilon, n}}\right|^{2}=\left\|\mu^{\varepsilon, n}\right\|_{\dot{H}^{\frac{\mathrm{s}-\mathrm{d}}{2}}}^{2} .
\]

We then need to take the limits \(n \rightarrow \infty\), then \(\varepsilon \rightarrow 0\) in this relation. For the left-hand side, we find the desired \(n \rightarrow \infty\) limit by dominated convergence theorem applied to the positive and negative parts of the integrand, and using the assumptions (2.2.10).

Next, with the same argument, we have for any \(n, m\),
\[
\iint_{\mathbb{R}^{\mathrm{d}} \times \mathbb{R}^{\mathrm{d}}} \mathrm{~g}(x-y) d\left(\mu^{\varepsilon, n}-\mu^{\varepsilon, m}\right)(x) d\left(\mu^{\varepsilon, n}-\mu^{\varepsilon, m}\right)(y)=\int_{\mathbb{R}^{\mathrm{d}+\mathrm{k}}}|y|^{\gamma}\left|\nabla h^{\mu^{\varepsilon, n}-\mu^{\varepsilon, m}}\right|^{2}=\left\|\mu^{\varepsilon, n}-\mu^{\varepsilon, m}\right\|_{\dot{H}^{\frac{\mathrm{s}-\mathrm{d}}{2}}}^{2} .
\]
Thus for fixed \(\varepsilon\), the sequence \(\left\{\mu^{\varepsilon, n}\right\}_{n}\) is a Cauchy sequence in \(\dot{H}^{\frac{\mathrm{s}-\mathrm{d}}{2}}\), hence \(\left\{\nabla h^{\mu^{\varepsilon, n}}\right\}_{n}\) is also a Cauchy sequence in the weighted space \(L_{|y|^{\gamma}}^{2}\left(\mathbb{R}^{\mathrm{d}+\mathrm{k}}\right)\) thus \(\nabla h^{\mu^{\varepsilon, n}}\) converges to some vector field \(E\). Taking the weak limit in \(h^{\mu^{\varepsilon, n}}=\mathrm{g} * \mu^{\varepsilon, n}\) we deduce we must have \(E=\nabla h^{\mu^{\varepsilon}}\) and taking the limit in (2.2.15) we deduce that
\[
\int_{\mathbb{R}^{d+k}}|y|^{\gamma}\left|\nabla h^{\mu^{\varepsilon}}\right|^{2}=\left\|\mu^{\varepsilon}\right\|_{\dot{H}^{\frac{s-d}{2}}}^{2}=\iint_{\mathbb{R}^{d} \times \mathbb{R}^{d}} \mathrm{~g}(x-y) d \mu^{\varepsilon}(x) d \mu^{\varepsilon}(y) .
\]
As mentioned above, the sequence \(\left\{\mu^{\varepsilon}\right\}_{\varepsilon}\) converges in \(\dot{H}^{\frac{\mathrm{s}-\mathrm{d}}{2}}\) to \(\mu\). Thus from (2.2.16) applied to \(\mu^{\varepsilon}-\mu^{\varepsilon^{\prime}}\) we find that \(\nabla h^{\mu^{\varepsilon}}\) is Cauchy \(L_{|y|^{\gamma}}^{2}\), hence converges in that space to a limit, which also coincides with \(\nabla h^{\mu}\). Finally, taking the limit \(\varepsilon \rightarrow 0\) in (2.2.16), in view of (2.2.14) we obtain the result.

Step 4: The case \(\mathrm{s}>0\). Assume first that \(\mu\) has a bounded density and is compactly supported. Then \(h^{\mu}=\int \mathrm{g}(\cdot-y) d \mu(y)\) is finite \(\mu\)-a.e., moreover, \(\left|h^{\mu}(x)\right| \leq C|x|^{-\mathrm{s}}\) and \(\left|\nabla h^{\mu}(x)\right| \leq C|x|^{-\mathrm{s}-1}\) for \(|x|\) large enough, and
\[
\iint_{\mathbb{R}^{d} \times \mathbb{R}^{d}} \mathrm{~g}(x-y) d \mu(x) d \mu(y)=\int_{\mathbb{R}^{d+k}} h^{\mu} d \mu .
\]
Using (2.2.6) we may then write
\[
\iint_{\mathbb{R}^{d} \times \mathbb{R}^{d}} \mathrm{~g}(x-y) d \mu(x) d \mu(y)=-\frac{1}{\mathrm{c}_{d, \mathrm{~s}}} \int_{\mathbb{R}^{d+\mathrm{k}}} h^{\mu} \operatorname{div}\left(|y|^{\gamma} \nabla h^{\mu}\right) .
\]
For any \(R>0\), as in (2.2.13), we have
\[
\int_{B_{R}} h^{\mu} \operatorname{div}\left(|y|^{\gamma} \nabla h^{\mu}\right)=\int_{\partial B_{R}}|y|^{\gamma} \frac{\partial h^{\mu}}{\partial \nu} h^{\mu}-\int_{B_{R}}|y|^{\gamma}\left|\nabla h^{\mu}\right|^{2} .
\]
Since \(h^{\mu}\) decays like \(|x|^{-\mathrm{s}}\) and \(\nabla h^{\mu}\) like \(|x|^{-\mathrm{s}-1}\), the boundary term is bounded by \(R^{\gamma+\mathrm{d}+\mathrm{k}-1-2 \mathrm{~s}-1}\) which in view of (2.2.4) is \(R^{-\mathrm{s}}\) and tends to 0 as \(R \rightarrow+\infty\). Thus we conclude that
\[
\int_{\mathbb{R}^{d}} h^{\mu} d \mu=-\frac{1}{c_{d, s}} \int_{\mathbb{R}^{d+k}} h^{\mu} \operatorname{div}\left(|y|^{\gamma} \nabla h^{\mu}\right)=\frac{1}{c_{d, s}} \int_{\mathbb{R}^{d+k}}|y|^{\gamma}\left|\nabla h^{\mu}\right|^{2} .
\]
The case of general \(\mu\) then follows by approximation as in Step 3. \(\square\)

\subsection*{2.3. Linking the equilibrium measure with the obstacle problem in the Coulomb case}

In Section 2.1 we described the characterization of the equilibrium measure minimizing \(\mathcal{E}\) via tools of potential theory. In this section, we return to this question and connect it instead to a well-studied problem in the calculus of variations called the obstacle problem in the Coulomb case and the fractional obstacle problem in the Riesz case. The connection with the classical obstacle problem is mentioned in passing in [ST97]. It allows us to use the rich PDE theory developed for this problem, such as methods based on the maximum
principle methods and regularity theory to obtain additional information on \(\mu_{V}\), valid for the Coulomb case in any dimension. In two dimensions complex analytic methods provide a replacement via Sakai's regularity theory [Sak91], providing information on regularity and connectivity [HM13,LM16]. Finally, the connection of the equilibrium measure in the Riesz cases with the fractional obstacle problem is less well-known and we will describe it below.
2.3.1. Short presentation of the obstacle problem. The obstacle problem is generally formulated over a bounded domain \(\Omega \in \mathbb{R}^{\mathrm{d}}\) : given an \(H^{1}(\Omega)\) function \(\psi: \Omega \rightarrow \mathbb{R}\) (called the obstacle), which is nonpositive on \(\partial \Omega\), find the function that achieves
\[
\min \left\{\int_{\Omega}|\nabla h|^{2}, h \in H_{0}^{1}(\Omega), h \geq \psi\right\} .
\]
In PDE formulation, the solution is characterized by
\[
\min (-\Delta h, h-\psi)=0 .
\]

For general background and motivation for this problem, see e.g. [KS00,Fri88,CK80].
Here the space \(H_{0}^{1}(\Omega)\) is the Sobolev space of trace-zero functions which is the completion of \(C_{c}^{1}(\Omega)\) ( \(C^{1}\) functions with compact support in \(\Omega\) ) under the \(H^{1}\)-Sobolev norm \(\|h\|_{H^{1}}=\) \(\|h\|_{L^{2}}+\|\nabla h\|_{L^{2}}\). The zero trace condition \(h \in H_{0}^{1}(\Omega)\) may be replaced by different boundary conditions, e.g. a translation \(h \in H_{0}^{1}(\Omega)+f\), where \(f\) is a given function. Note that the minimization problem (2.3.1) is a convex minimization problem under a convex constraint, hence it has at most one minimizer (it is not too hard to show that the minimum is achieved, hence there actually is a unique minimizer).

An admissible function for (2.3.1) has two options at each point : to touch the obstacle or not (and typically uses both possibilities). If \(h\) is the optimizer, the set \(\{x \in \Omega, h(x)=\) \(\psi(x)\) q.e.\} is closed and called the coincidence set or the contact set. It is unknown (part of the problem), and the obstacle problem thus belongs to the class of so-called free-boundary problems, see [Fri88].

Trying to compute the Euler-Lagrange equation associated to this problem by perturbing \(h\) by a small function, one is led to two possibilities depending on whether \(h=\psi\) or \(h>\psi\). In a region where \(h>\psi\), one can perform infinitesimal variations of \(h\) of the form \((1-t) h+t v\) with \(v\), say, smooth (this still gives an admissible function, i.e. lying above the obstacle, as soon as \(t\) is small enough) which shows that \(\Delta h=0\) there (since the "functional derivative" of the Dirichlet energy is the Laplacian). In the set where \(h=\psi\), only variations of the same form \((1-t) h+t v\) but with \(v \geq \psi\) (equivalent to \(v \geq h\) there) and \(t \geq 0\) provide admissible functions, and this only leads to an inequality \(-\Delta h \geq 0\) there. These two pieces of information can be grouped in the following more compact form:
\[
\text { for all } v \text { in } H_{0}^{1} \text { such that } v \geq \psi \text { q.e., } \quad \int_{\Omega} \nabla h \cdot \nabla(v-h) \geq 0 \text {. }
\]
This relation is called a variational inequality, and it uniquely characterizes the solution to (2.3.1), in particular the coincidence set is completely determined as part of the solution.

In Fig. 2.1 below, we describe a few instances of solutions to one-dimensional obstacle problems, and in Fig. 2.2 to higher dimensional obstacle problems.

The regularity theory of the solutions to obstacle problems and of their coincidence sets has been developed for many years, culminating with the work of Caffarelli (for a review see [Caf98]). This sophisticated PDE theory shows, for example, that the solution \(h\) is as regular as \(\psi\) up to \(C^{1,1}\) [Fre72]. The boundary \(\partial \Sigma\) of the coincidence set is locally a \(C^{1, \alpha}\)

\begin{figure}
\includegraphics[alt={},max width=\textwidth]{https://cdn.mathpix.com/cropped/3ed073c3-ea7d-4ae2-ad19-0e6af763acde-044.jpg?height=663&width=808&top_left_y=340&top_left_x=597}
\captionsetup{labelformat=empty}
\caption{Figure 2.1. The coincidence set for a one-dimensional obstacle problem}
\end{figure}

\begin{figure}
\includegraphics[alt={},max width=\textwidth]{https://cdn.mathpix.com/cropped/3ed073c3-ea7d-4ae2-ad19-0e6af763acde-044.jpg?height=638&width=779&top_left_y=1231&top_left_x=716}
\captionsetup{labelformat=empty}
\caption{Figure 2.2. A higher-dimensional obstacle problem}
\end{figure}
graph except for cusps [Caf98]. These are points of \(\partial \Sigma\) at which, locally, the coincidence set can fit in the region between two parallel planes separated by an arbitrarily small distance (the smallness of the neighborhood depends of course on this desired distance). Fig. 2.3 gives examples of coincidence sets, a regular one, and one with cusps. Cusps are however nongeneric with respect to the obstacle, as recently shown in [FROS20].

Moreover, if \(\psi\) is \(C^{1,1}\), since \(\nabla h\) is continuous, the graph of \(h\) must lift off from the coincidence set tangentially. This formally leads to the following system of equations, where

\begin{figure}
\includegraphics[alt={},max width=\textwidth]{https://cdn.mathpix.com/cropped/3ed073c3-ea7d-4ae2-ad19-0e6af763acde-045.jpg?height=320&width=1111&top_left_y=361&top_left_x=500}
\captionsetup{labelformat=empty}
\caption{Figure 2.3. Examples of coincidence sets}
\end{figure}
\(\omega\) denotes the coincidence set :
\[
\begin{cases}-\Delta h=0 & \text { in } \Omega \backslash \omega \\ h=\psi & \text { in } \omega \\ \frac{\partial h}{\partial \nu}=\frac{\partial \psi}{\partial \nu} & \text { on } \partial \omega \\ h=0 & \text { on } \Omega .\end{cases}
\]
This relation cannot be made rigorous in all cases, because \(\omega\) is not an open domain, however it gives the right intuition and is correct when \(\omega\) is nice enough. Note that on the boundary of \(\Omega \backslash \omega\) we must have a Dirichlet boundary condition \(h=\psi\), together with a Neumann boundary condition \(\frac{\partial h}{\partial \nu}=\frac{\partial \psi}{\partial \nu}\). These two boundary conditions make what is called an overdetermined problem and this overdetermination explains why there is only one possible coincidence set.
2.3.2. Connection between the two problems. The problem we examined, that of the minimization of \(\mathcal{E}\), is phrased in the whole space, and not in a bounded domain. While the minimization problem (2.3.1) may not have a meaning over all \(\mathbb{R}^{\mathrm{d}}\) (because the integral might not converge), the corresponding variational inequality (2.3.3) can still be given a meaning over \(\mathbb{R}^{\mathrm{d}}\) as follows : given \(\psi \in H_{\text {loc }}^{1}\left(\mathbb{R}^{\mathrm{d}}\right)\) solve for
\[
\forall v \in \mathcal{K}, \quad \int_{\mathbb{R}^{\mathrm{d}}} \nabla h \cdot \nabla(v-h) \geq 0
\]
where
\[
\mathcal{K}=\left\{v \in H_{\text {loc }}^{1}\left(\mathbb{R}^{\mathbf{d}}\right) \text { such that } v-h \text { has bounded support and } v \geq \psi \text { q.e. }\right\} .
\]
Solving this is in fact equivalent to the statement that for every \(R>0, h\) is the unique solution to
\[
\min \left\{\int_{B_{R}}|\nabla v|^{2}, v \in H^{1}\left(B_{R}\right), v-h \in H_{0}^{1}\left(B_{R}\right), v \geq \psi \text { in } B_{R}\right\},
\]
which replaces (2.3.1). The PDE
\[
\min (-\Delta h, h-\psi)=0
\]
also still makes sense. We refer to [SS18] for more detail on the full space setting.
The problem (2.3.4) is easily seen to have a unique solution : if there are two solutions \(h_{1}\) and \(h_{2}\) it suffices to apply (2.3.4) for \(h_{1}\), with \(h_{2}\) as a test-function, and then reverse the roles of the two and add the two relations to obtain \(h_{1}=h_{2}\).

Let us now compare the two problems side by side.

Equilibrium measure: \(\mu_{V}\) is characterized by the relations
\[
\left\{\begin{array}{l}
h^{\mu_{V}}+V \geq c \quad \text { quasi everywhere } \\
h^{\mu_{V}}+V=c \quad \text { q.e. in the support of } \mu_{V} .
\end{array}\right.
\]

Obstacle problem:
\[
\begin{cases}h \geq \psi & \text { q.e. } \\ h=\psi & \text { q.e. in the coincidence set. }\end{cases}
\]

It is then not surprising to expect a correspondence between the two settings, once one chooses the obstacle to be \(\psi=c-V\).

Proposition 2.15 (Equivalence between the minimization of \(\mathcal{E}\) and the obstacle problem). Assume \(\mathrm{s}=\mathrm{d}-2, V\) is continuous and satisfies (A2). If \(\mu_{V}\) is the equilibrium measure associated to the potential \(V\) as in Theorem 2.1, then its potential \(h^{\mu_{V}}\), as defined in (2.1.10), is the unique solution to the obstacle problem with obstacle \(\psi=c-V\) in the sense of (2.3.4). If in addition \(V \in C^{1,1}\) then \(\mu_{V}=\left(\frac{1}{\mathrm{c}_{\mathrm{d}}} \Delta V\right) \mathbf{1}_{\omega}\) where \(\omega\) is the coincidence set \(\left\{h^{\mu_{V}}=c-V\right\}=\) \(\{\zeta=0\}\).

Note that the converse might not be true, because a solution of the obstacle problem can fail to provide (via taking \(-\frac{1}{c_{\mathrm{d}}} \Delta h\) ) a probability measure, however it does in general when shifting \(c\) appropriately.

When one works on a bounded domain, this result can be obtained by observing that the problem of minimizing \(\mathcal{E}\) and that of minimizing (2.3.1) are essentially convex duals of each other (see [Bre72,BS02]). When working in an infinite domain, the correspondence is probably folklore and could also be worked out by convex duality, but we were not able to find it completely written in the literature, except for [HM13] which follows a slightly different formulation. Here, for the proof, we follow the approach of [ASZ14] where the result is established in dimension 2 for the particular case of \(V\) quadratic (but with more general constraints). The adaptation to any dimension and to general \(V\) 's is not difficult. Note that further details on the formulation in the whole space are given in [SS18], where in this setting the stability of the coincidence set and its precise dependence with respect to the obstacle function is studied.

Proof of Proposition 2.15. Step 1. Let us show that \(\nabla h^{\mu_{V}}\) is in \(L_{\text {loc }}^{2}\left(\mathbb{R}^{\mathbf{d}}\right)\). This is a consequence of the fact that \(\mathcal{E}\left(\mu_{V}\right)<\infty\) hence, in view of the assumptions on \(V\), \(\iint \mathrm{g}(x-y) d \mu_{V}(x) d \mu_{V}(y)<+\infty\). In the case \(\mathrm{s}>0\), it is a direct consequence of Proposition 2.14 , in fact \(\nabla h^{\mu_{V}} \in L^{2}\left(\mathbb{R}^{\mathbf{d}}\right)\). In the case \(\mathrm{s} \leq 0\), we consider a reference probability measure \(\bar{\mu}\) for which \(h^{\bar{\mu}}\) is \(C_{\text {loc }}^{1}\left(\mathbb{R}^{2}\right)\). It suffices to consider for example \(\bar{\mu}=\frac{1}{\pi} \mathbf{1}_{B_{1}}\), the circle law, for which \(h^{\bar{\mu}}\) is radial and can be computed explicitly. Then, let us consider \(\rho=\mu_{V}-\bar{\mu}\). Since \(\int d \rho=0\), and \(\iint \mathrm{g}(x-y) d \mu(x) d \mu(y)<\infty\) holds for both \(\mu=\mu_{V}\) and \(\mu=\bar{\mu}\), we then obtain by Proposition 2.14 that \(\nabla h^{\mu_{V}}-\nabla h^{\bar{\mu}} \in L^{2}\left(\mathbb{R}^{\mathrm{d}}\right)\) (we are in the Coulomb case where \(\gamma=0\) ), from which we deduce \(\nabla h^{\mu_{V}}\) is also in \(L_{\text {loc }}^{2}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)\), as desired.

Step 2. Let \(v\) be admissible in (2.3.4), i.e. belong to \(\mathcal{K}\), and set \(\varphi=v-h^{\mu_{V}}\). If \(\varphi\) is smooth and compactly supported, then, integrating by parts, we have
\[
\int_{\mathbb{R}^{d}} \nabla h^{\mu_{V}} \cdot \nabla\left(v-h^{\mu_{V}}\right)=\mathrm{c}_{\mathrm{d}} \int_{\mathbb{R}^{d}} \varphi d \mu_{V} \geq 0
\]

Indeed, by (2.1.9), we know that \(h^{\mu_{V}}=\psi\) q.e. in the support of \(\mu_{V}\) and by assumption \(v \geq \psi\) q.e. in \(\mathbb{R}^{d}\). Hence \(\varphi\) is q.e. nonnegative on the support of \(\mu_{V}\) and the inequality (2.3.8) follows, since \(\mu_{V}\) does not charge sets of zero capacity. To obtain (2.3.8) for any \(v \in \mathcal{K}\), it suffices to show that the subset of \(\mathcal{K}\) consisting of \(v\) 's for which \(v-h^{\mu_{V}}\) is smooth and compactly supported is dense in \(\mathcal{K}\) for the topology of \(H^{1}\). Fix some \(v\) in the admissible set and \(R>1\) such that \(v-h^{\mu_{V}}\) is supported in \(B_{R / 2}\). Let \(\eta_{\varepsilon}\) be a standard mollifier and \(\chi_{R}\) a smooth function supported in \(B_{2 R}\) with \(0 \leq \chi_{R} \leq 1\) and \(\chi_{R} \equiv 1\) in \(B_{R}\). One may check that
\[
v_{\varepsilon, \delta}=h^{\mu_{V}}+\left(v-h^{\mu_{V}}\right) * \eta_{\varepsilon}+\delta \chi_{R}
\]
satisfies that \(v_{\varepsilon, \delta}-h^{\mu_{V}}\) is smooth and approximates \(v\) arbitrarily well in \(H^{1}\) when \(\delta\) is small enough, and is \(\geq \psi\) when \(\varepsilon\) is chosen small enough relative to \(\delta\). This concludes the proof of (2.3.8).

Step 3. We prove the statements about \(\mu_{V}\). First, since the coincidence set \(\omega\) is closed, its complement is open, and the function \(h^{\mu_{V}}\) is harmonic on that set. One can note also that in view of (2.1.9) and the definition of the coincidence set \(\omega\), the support of \(\mu_{V}\) is included in \(\omega\) up to a set of capacity 0.

If we assume that \(V \in C_{\text {loc }}^{1,1}\), then by Frehse's regularity theorem mentioned above [Fre72], \(h^{\mu_{V}}\) is also \(C_{\text {loc }}^{1,1}\). In particular \(h^{\mu_{V}}\) is continuous, and so is \(V\), so the relations (2.1.9) hold pointwise and not only q.e. This means that we have
\[
h^{\mu_{V}}+V=c \text { on } \omega
\]
and \(\operatorname{supp} \mu_{V} \subset \omega\). Also \(C_{\text {loc }}^{1,1}=W_{\text {loc }}^{2, \infty}\) hence \(\Delta h^{\mu_{V}}\) and \(\Delta V\) both make sense as \(L_{\text {loc }}^{\infty}\) functions, and it suffices to determine \(\mu_{V}\) up to sets of measure 0. We already know that \(\mu_{V}=0\) in the complement of \(\omega\) since \(h^{\mu_{V}}\) is harmonic there, and it suffices to determine it in \(\stackrel{\circ}{\omega}\). But taking the Laplacian on both sides of (2.3.9), since \(\mu_{V}=-\frac{1}{c_{\mathrm{d}}} \Delta h^{\mu_{V}}\), one finds
\[
\mu_{V}=\frac{1}{\mathrm{c}_{\mathrm{d}}} \Delta V \text { in } \stackrel{\circ}{\omega},
\]
and the results follows. \(\square\)

Since \(\mu_{V}\) is a compactly supported probability measure, we have that \(h^{\mu_{V}}=\int \mathrm{g}(x-\) \(y) d \mu_{V}(y)\) asymptotically behaves like \(\mathrm{g}(x)\) as \(|x| \rightarrow \infty\). Since \(h^{\mu_{V}}+V=c\) q.e. in \(\omega\) and since (A2) holds, it follows that \(\omega\) must be a bounded, hence compact, set.

We have seen that \(\omega\) contains, but is not always equal to, the support of \(\mu_{V}\), called the droplet. In [HM13], it is discussed how these two sets differ in the two-dimensional case: under a logarithmic growth condition for \(V\), they are equal except at so-called "shallow points."

\subsection*{2.4. The fractional obstacle problem and link with the equilibrium measure in the Riesz case}

We recall that the fractional Laplacian can be defined via Fourier transform or by (1.1.14).
2.4.1. The fractional obstacle problem. The study of the fractional obstacle problem is more recent than that of the classical obstacle problem, the first main references are [CSS08, Sil07]. The definition of the problem in our setting is
\[
\begin{cases}h \geq \psi & \text { in } \mathbb{R}^{\mathrm{d}} \\ (-\Delta)^{\alpha} h \geq 0 & \text { in } \mathbb{R}^{\mathrm{d}} \\ (-\Delta)^{\alpha} h(x)=0 & \text { for those } x \text { such that } h(x)>\psi(x) \\ \lim _{|x| \rightarrow \infty} \frac{h}{\mathrm{~g}}=1, & \end{cases}
\]
which can also be rewritten as
\[
\min \left((-\Delta)^{\alpha} h, h-\psi\right)=0,
\]
playing the analogue role of (2.3.2). The problem can be expressed variationally as
\[
\min _{h \geq \psi} \int\left|\nabla^{\alpha} h\right|^{2}:=\min _{h \geq \psi} J(h),
\]
where
\[
J(h)=\iint_{\mathbb{R}^{\mathrm{d}} \times \mathbb{R}^{\mathrm{d}}} \frac{|h(x)-h(y)|^{2}}{|x-y|^{\mathrm{d}+2 \alpha}} d x d y .
\]
Again the set \(\{h=\psi\}\) is called the coincidence set.
This problem is directly related to another previously studied problem, which has an easier visual interpretation: the thin obstacle problem or Signorini problem.
2.4.2. The Signorini or thin obstacle problem. It is an obstacle problem in dimension \(\mathrm{d}+1\) with obstacle in \(\mathbb{R}^{\mathrm{d}}\). Formally, given a function \(\psi\) over \(\mathbb{R}^{\mathrm{d}}\), the minimization problem is
\[
\min \left\{\int_{\mathbb{R}^{\mathrm{d}+1}}|\nabla h|^{2}, h \in H^{1}\left(\mathbb{R}^{\mathrm{d}+1}\right), h(x, 0) \geq \psi(x) \text { for all } x \in \mathbb{R}^{\mathrm{d}}\right\}
\]
Solutions are harmonic functions away from \(\mathbb{R}^{\mathrm{d}} \times\{0\}\). The jump of the normal derivative of \(h\) across \(\mathbb{R}^{\mathrm{d}} \times\{0\}\) is equal to (twice) the half-Laplacian of \(h\). This allows to give an interpretation of the fractional obstacle problem when \(\alpha=1 / 2\). For \(\alpha \neq 1 / 2\), one replaces instead \(\int|\nabla h|^{2}\) by \(\int|y|^{\gamma}|\nabla h|^{2}\) where \(y\) is the last coordinate in \(\mathbb{R}^{\mathrm{d}+1}\) and \(\gamma\) is as in (2.2.3).

Now the characterization of the equilibrium measure (2.1.9) can be rewritten as
\[
\begin{cases}h^{\mu_{V}} \geq \psi & \text { in } \mathbb{R}^{\mathrm{d}} \\ h^{\mu_{V}}=\psi & \text { in the support of } \mu_{V}\end{cases}
\]
after setting \(\psi=c-V\). On the other hand, since the g of (2.0.1) is the kernel of the fractional Laplacian \((-\Delta)^{\frac{\mathrm{d}-\mathrm{s}}{2}}\) up to a constant, we have
\[
(-\Delta)^{\frac{\mathrm{d}-\mathrm{s}}{2}} h^{\mu_{V}}=\mathrm{c}_{\mathrm{d}, \mathrm{~s}} \mu_{V} .
\]
Thus, setting \(\alpha=\frac{\mathrm{d}-\mathrm{s}}{2}\), the potential \(h^{\mu_{V}}\) satisfies that either \(h^{\mu_{V}}=\psi\) or \(h^{\mu_{V}}(x)>\psi(x)\) and \(x\) is not in the support of \(\mu_{V}\), hence
\[
\min \left(h^{\mu_{V}}-\psi,(-\Delta)^{\alpha} h^{\mu_{V}}\right)=0, \quad \text { in } \mathbb{R}^{\mathbf{d}}
\]
and the condition at infinity is also satisfied, so we have found exactly (2.4.2), or equivalently (2.4.1).

The thin obstacle problem is easier to visualize than the fractional obstacle problem: one considers an obstacle that lives only on \(\mathbb{R}^{d}\), and extends an elastic sheet above it. The sheet is
free away from \(\mathbb{R}^{\mathrm{d}} \times\{0\}\), thus leading to a harmonic (or \(\operatorname{div}\left(|y|^{\gamma} \nabla\right)\)-free) function away from it. But there is a jump of normal derivative across \(\mathbb{R}^{\mathrm{d}} \times\{0\}\) where the obstacle is touched. The jump of \(|y|^{\gamma} \nabla u\) across \(\mathbb{R}^{\mathrm{d}} \times\{0\}\) is equal to \(-\operatorname{div}\left(|y|^{\gamma} \nabla u\right)\) in the sense of distributions, hence to the fractional equilibrium measure, which is supported on the coincidence set. One could also write the analogue of Proposition 2.15.

We have seen how the correspondence between the minimization of \(\mathcal{E}\) and the obstacle problem thus allows, via the regularity theory of the obstacle problem, to identify the equilibrium measure in terms of \(V\) when the former is regular enough. The known techniques on the obstacle problem [Caf98] and on the fractional obstacle problem [CSS08, CROS17] also allow for example to analyze the rate at which the solution leaves the obstacle: at regular points of the boundary of the coincidence set \(\omega^{2}\) we have
\[
h-\psi=c \operatorname{dist}(x, \omega)^{1+\alpha}+o\left(\operatorname{dist}(x, \omega)^{1+\alpha}\right),
\]
for some \(c>0\), which gives us information on the growth rate of the function \(\zeta\) defined in (2.1.12) of the form
\[
\zeta(x) \geq c \operatorname{dist}(x, \omega)^{1+\alpha} .
\]
Also, at regular points, the vanishing of the equilibrium measure is at the rate
\[
(-\Delta)^{\alpha} h \sim c^{\prime} \operatorname{dist}\left(x, \omega^{c}\right)^{1-\alpha},
\]
where dist denotes the signed distance and \(c^{\prime}\) is equal to \(c\) times some constant depending only on \(\alpha\). For more details and proofs of these estimates in our particular setting, we refer to [RO].

\subsection*{2.5. The thermal equilibrium measure}

We now turn to the study of the minimization of (2.0.3), and justify the existence and uniqueness of its minimizer, which we call the thermal equilibrium measure. For this we will need a thermal version of assumption (A2):
\[
\text { (A4) } \int_{\mathbb{R}^{\mathrm{d}}} \exp \left(-\theta\left(V(x)+\mathrm{g}_{-}(x)\right)\right) d x<\infty
\]
where \(\mathrm{g}_{-}\)denotes \(\min (\mathrm{g}, 0)\). Note that \(\mathrm{g}_{-}=0\) for \(\mathrm{s}>0\). We will also denote \(\mathrm{g}_{+}=\max (\mathrm{g}, 0)\), so \(\mathrm{g}=\mathrm{g}_{+}+\mathrm{g}_{-}\).

Proposition 2.16 (Existence and uniqueness of the thermal equilibrium measure). For every \(\theta>0\), if (A1)-(A4) hold, then \(\mathcal{E}_{\theta}\) is lower semi-continuous, has compact sub-level sets, and has a unique minimizer.

Proof. Let us start with the case \(\mathrm{s}=0\). We use (2.1.1) to obtain that for any probability density \(\mu\), we have
\[
\begin{aligned}
\mathcal{E}_{\theta}(\mu) \geq \int_{\mathbb{R}^{\mathrm{d}}} V d \mu-\iint_{|x| \geq|y|} \log \max (\mid & x \mid, 1) d \mu(x) d \mu(y)-C+\frac{1}{\theta} \int_{\mathbb{R}^{\mathrm{d}}} \mu \log \mu \\
& \geq \int_{\mathbb{R}^{\mathrm{d}}} V d \mu-\int_{\mathbb{R}^{\mathrm{d}}}(\log |x|)_{+} d \mu(x)-C+\frac{1}{\theta} \int_{\mathbb{R}^{\mathrm{d}}} \mu \log \mu .
\end{aligned}
\]

\footnotetext{
\({ }^{2}\) These regular points are expected to be generic, as seen before this is proved in [FROS20] in the case \(\alpha=1\).
}

We obtain in all cases (using the fact that \(\mathrm{g} \geq 0\) in the cases \(\mathrm{s}>0\), and (2.1.1) in the case \(\mathrm{s}<0\) )
\[
\mathcal{E}_{\theta}(\mu) \geq-C+\int_{\mathbb{R}^{d}}\left(V+\mathrm{g}_{-}\right) d \mu+\frac{1}{\theta} \int_{\mathbb{R}^{d}} \mu \log \mu .
\]
We then observe that the function \(\phi(\mu)=\alpha \mu+\frac{1}{\theta} \mu \log \mu\) achieves its minimum at \(u=\) \(\exp (-\theta \alpha-1)\) and that the minimum equals \(-\frac{1}{\theta} \exp (-\alpha \theta-1)\). This leads us to introducing
\[
u(x)=\exp \left(-\theta\left(V+\mathrm{g}_{-}\right)(x)\right), \quad \bar{u}=\int_{\mathbb{R}^{\mathrm{d}}} u, \quad \rho=\frac{u}{\bar{u}}
\]
which are well-defined thanks to (A4). We may then rewrite
\[
\begin{aligned}
& \mathcal{E}_{\theta}(\mu)=\frac{1}{2} \iint_{\mathbb{R}^{\mathrm{d}} \times \mathbb{R}^{\mathrm{d}}}\left(\mathrm{~g}(x-y)-\left(\mathrm{g}_{-}(x)+\mathrm{g}_{-}(y)\right)\right) d \mu(x) d \mu(y) \\
& \quad+\int_{\mathbb{R}^{\mathrm{d}}}\left(V+\mathrm{g}_{-}+\frac{1}{\theta} \log \rho\right) d \mu+\frac{1}{\theta} \int_{\mathbb{R}^{\mathrm{d}}} \mu \log \frac{\mu}{\rho} \\
& \quad=\frac{1}{2} \iint_{\mathbb{R}^{\mathrm{d}} \times \mathbb{R}^{\mathrm{d}}}\left(\mathrm{~g}(x-y)-\left(\mathrm{g}_{-}(x)+\mathrm{g}_{-}(y)\right)\right) d \mu(x) d \mu(y)-\frac{1}{\theta} \log \bar{u}+\frac{1}{\theta} \int_{\mathbb{R}^{\mathrm{d}}} \mu \log \frac{\mu}{\rho} .
\end{aligned}
\]
The first integral in the right-hand side is bounded below by properties of g (already seen in the proof of (2.1.1)). The last one is recognized as the relative entropy of \(\mu\) with respect to the probability density \(\rho\), which is always nonnegative. We deduce that \(\inf \mathcal{E}_{\theta}>-\infty\). On the other hand we get \(\inf \mathcal{E}_{\theta}<+\infty\), for instance by taking \(\mu_{V}\) as a test probability.

Let now \(\left\{\mu_{n}\right\}_{n}\) be such that \(\mathcal{E}_{\theta}\left(\mu_{n}\right) \leq C\) independent of \(n\). It is well-known that the relative entropy is lower semi-continuous and its sub-level sets are compact, so we may extract a subsequence (not relabelled) such that \(\mu_{n} \rightarrow \mu\) in the weak sense of probabilities. Hence \(\mathcal{E}_{\theta}\) has compact sublevel sets. Moreover, if \(\mu_{n} \rightarrow \mu\) we have
\[
\liminf _{n \rightarrow \infty} \int \mu_{n} \log \frac{\mu_{n}}{\rho} \geq \int \mu \log \frac{\mu}{\rho} .
\]
Using the fact that \(\mathrm{g}(x-y)-\left(\mathrm{g}_{-}(x)+\mathrm{g}_{-}(y)\right)\) is bounded below, and the same truncation procedure as in the proof of Lemma 2.4, we also have
\[
\begin{aligned}
\liminf _{n \rightarrow \infty} \iint_{\mathbb{R}^{d} \times \mathbb{R}^{d}}\left(\mathrm{~g}(x-y)-\left(\mathrm{g}_{-}(x)+\mathrm{g}_{-}(y)\right)\right) d \mu_{n}(x) d \mu_{n}(y) & \\
& \geq \iint_{\mathbb{R}^{d} \times \mathbb{R}^{d}}\left(\mathrm{~g}(x-y)-\left(\mathrm{g}_{-}(x)+\mathrm{g}_{-}(y)\right)\right) d \mu(x) d \mu(y)
\end{aligned}
\]
which together with (2.5.4) and (2.5.3) implies that \(\liminf _{n \rightarrow \infty} \mathcal{E}_{\theta}\left(\mu_{n}\right) \geq \mathcal{E}_{\theta}(\mu)\), i.e. we have obtained that \(\mathcal{E}_{\theta}\) is l.s.c. and admits a minimizer.

The uniqueness of a minimizer is by strict convexity: \(\mathcal{E}\) itself is strictly convex and \(\mu \mapsto \int \mu \log \mu\) as well. \(\square\)

Remark 2.17. The situation is a bit subtle because even though \(\mathcal{E}_{\theta}\left(\mu_{\theta}\right)<+\infty\) the entropy \(\int_{\mathbb{R}^{\mathrm{d}}} \mu \log \mu\) may not be finite, but rather it is the relative entropy \(\int_{\mathbb{R}^{\mathrm{d}}} \mu \log \frac{\mu}{\rho}\) that is finite. There is a possible cancellation between \(V\) and \(\frac{1}{\theta} \log \mu_{\theta}\) before they get integrated against \(\mu_{\theta}\).

We are now led to introducing a new assumption
\[
\text { (A5) } \quad \exists \epsilon>0 \text { such that } \int_{\mathbb{R}^{d}} \exp \left(\epsilon\left|\mathrm{~g}_{-}\right|-\theta\left(V+\mathrm{g}_{-}\right)\right)<\infty
\]

Lemma 2.18. If (A1)-(A5) holds, we have
\[
\iint|\mathrm{g}(x-y)| d \mu_{\theta}(x) d \mu_{\theta}(y)<\infty
\]
and
\[
\int\left|\mathrm{g}_{-}\right|(x) d \mu_{\theta}(x)<+\infty .
\]

