Proof of the splitting formula. First, in view of the definition of \(A_{1, \varepsilon}\) and (10.4), we may write
\[
\left|\nabla_{A} u\right|^{2}=\left|\nabla_{A_{1, \varepsilon}} u\right|^{2}+|u|^{2}\left|\nabla h_{0, \varepsilon}\right|^{2}-2 \nabla^{\perp} h_{0, \varepsilon} \cdot\left\langle i u, \nabla_{A_{1, \varepsilon}} u\right\rangle,
\]
and
\[
\operatorname{curl} A=\operatorname{curl} A_{1, \varepsilon}+\Delta h_{0, \varepsilon}=\operatorname{curl} A_{1, \varepsilon}+h_{0, \varepsilon}-\mu_{0, \varepsilon} .
\]
Inserting into the expression of \(G_{\varepsilon}\) and expanding the squares, we find
\[
\begin{aligned}
& G_{\varepsilon}(u, A)=\frac{1}{2} \int_{\Omega}|u|^{2}\left|\nabla h_{0, \varepsilon}\right|^{2}+\left|h_{0, \varepsilon}-h_{\mathrm{ex}}\right|^{2} \\
& \quad+\int_{\Omega}-\nabla^{\perp} h_{0, \varepsilon} \cdot\left\langle i u, \nabla_{A_{1, \varepsilon}} u\right\rangle+\left(\operatorname{curl} A_{1, \varepsilon}-\mu_{0, \varepsilon}\right)\left(h_{0, \varepsilon}-h_{\mathrm{ex}}\right) \\
& \quad+\frac{1}{2} \int_{\Omega}\left|\nabla_{A_{1, \varepsilon}} u\right|^{2}+\left|\operatorname{curl} A_{1, \varepsilon}-\mu_{0, \varepsilon}\right|^{2}+\frac{\left(1-|u|^{2}\right)^{2}}{2 \varepsilon^{2}} \\
& =\frac{1}{2} \int_{\Omega}\left|\nabla h_{0, \varepsilon}\right|^{2}+\left|h_{0, \varepsilon}-h_{\mathrm{ex}}\right|^{2}+\int_{\Omega}\left(h_{0, \varepsilon}-h_{\mathrm{ex}}\right)\left(\operatorname{curl}\left\langle i u, \nabla_{A_{1, \varepsilon}} u\right\rangle+\operatorname{curl} A_{1, \varepsilon}-\mu_{0, \varepsilon}\right) \\
& \quad+\frac{1}{2} \int_{\Omega}\left(|u|^{2}-1\right)\left|\nabla h_{0, \varepsilon}\right|^{2}
\end{aligned}
\]
where we have used an integration by parts and the fact that \(h_{0, \varepsilon}=h_{\mathrm{ex}}\) on \(\partial \Omega\). We next observe that
\[
\int_{\Omega}\left(h_{0, \varepsilon}-h_{\mathrm{ex}}\right) \mu_{0, \varepsilon}=-\frac{1}{2} \log \frac{1}{\varepsilon \sqrt{h_{\mathrm{ex}}}} \int_{\Omega} \mu_{0, \varepsilon}
\]
since that is the value of \(h_{0, \varepsilon}-h_{\mathrm{ex}}\) on the support of \(\mu_{0, \varepsilon}\), and
\[
\operatorname{curl}\left\langle i u, \nabla_{A_{1, \varepsilon}} u\right\rangle+\operatorname{curl} A_{1, \varepsilon}=\mu\left(u, A_{1, \varepsilon}\right) .
\]
Inserting into the above, we obtain the result. \(\square\)

As desired, we have obtained an exact splitting formula for the Ginzburg-Landau energy. The first term \(G_{\varepsilon}^{0}\) is a constant independent of \((u, A)\) and easily seen to be asymptotically equivalent to \(h_{\mathrm{ex}}{ }^{2} E_{\lambda}\left(\mu_{\lambda}\right)\), i.e. to the leading order of the energy. The last term is generally \(o(1)\) because thanks to the potential term in the energy we may control \(\int_{\Omega}\left(1-|u|^{2}\right)\) by \(\varepsilon \sqrt{G_{\varepsilon}(u, A)}\) via Cauchy-Schwarz. The middle term \(G_{\varepsilon}^{1}\) is the interesting one : it is the difference between an energy functional which is very similar to Ginzburg-Landau, except with external field replaced by the non constant function \(\mu_{0, \varepsilon}\) ), and a term which, thanks to the Jacobian estimate (Theorem 8.2) can be evaluated by
\[
\int_{\Omega}\left(h_{0, \varepsilon}-h_{\mathrm{ex}}\right) \mu(u, A) \simeq 2 \pi \sum_{i} d_{i}\left(h_{0, \varepsilon}-h_{\mathrm{ex}}\right)\left(a_{i}\right)
\]
(indeed, one may easily check that \(\mu\left(u, A_{1, \varepsilon}\right) \simeq \mu(u, A)\) ). In this term, all vortices with positive degree bring a negative contribution, since \(h_{0, \varepsilon} \leq h_{\mathrm{ex}}\) in \(\Omega\) by the
maximum principle. In other words they will allow to gain energy, while negative degree vortices will not and hence will not be favorable. Moreover, \(h_{0, \varepsilon}-h_{\mathrm{ex}}\) is minimal and equal to \(-\frac{1}{2} \log \frac{1}{\varepsilon \sqrt{h_{\mathrm{ex}}}}\) in the coincidence set \(\omega_{0, \varepsilon}\), hence it will be most favorable to have vortices there. Setting
\[
\zeta_{\varepsilon}(x)=h_{0, \varepsilon}-h_{\mathrm{ex}}+\frac{1}{2} \log \frac{1}{\varepsilon \sqrt{h_{\mathrm{ex}}}}
\]
we have \(\zeta_{\varepsilon} \geq 0\) in \(\Omega,\left\{\zeta_{\varepsilon}=0\right\}=\omega_{0, \varepsilon}\) and we may thus rewrite the splitting formula formally as
\[
\begin{aligned}
& G_{\varepsilon}(u, A) \simeq G_{\varepsilon}^{0}+2 \pi \sum_{i} d_{i} \zeta_{\varepsilon}\left(a_{i}\right) \\
& \quad+\frac{1}{2} \int_{\Omega}\left|\nabla_{A_{1, \varepsilon}} u\right|^{2}+\left|\operatorname{curl} A_{1, \varepsilon}-\mu_{0, \varepsilon}\right|^{2}+\frac{\left(1-|u|^{2}\right)^{2}}{2 \varepsilon^{2}}-\pi n \log \frac{1}{\varepsilon \sqrt{h_{\mathrm{ex}}}}+o(1),
\end{aligned}
\]
with \(n=\sum_{i} d_{i}\) is the number of vortices (assumed positive), and rigorously as
\[
G_{\varepsilon}(u, A)=G_{\varepsilon}^{0}+\int_{\Omega} \zeta_{\varepsilon} \mu\left(u, A_{1, \varepsilon}\right)+\mathcal{F}_{\varepsilon}\left(u, A_{1, \varepsilon}\right)+o(1)
\]
where
\[
\begin{aligned}
\mathcal{F}_{\varepsilon}\left(u, A_{1, \varepsilon}\right):=\frac{1}{2} \int_{\Omega}\left|\nabla_{A_{1, \varepsilon}} u\right|^{2}+\mid \operatorname{curl} A_{1, \varepsilon} & -\left.\mu_{0, \varepsilon}\right|^{2}+\frac{\left(1-|u|^{2}\right)^{2}}{2 \varepsilon^{2}} \\
& -\frac{1}{2} \log \frac{1}{\varepsilon \sqrt{h_{\mathrm{ex}}}} \int_{\Omega} \mu\left(u, A_{1, \varepsilon}\right) .
\end{aligned}
\]
This is of the same form as the splitting of the Coulomb gas Hamiltonian \(H_{n}\) in Proposition 3.3. The role of \(n^{2} I\left(\mu_{0}\right)\) is played by \(G_{\varepsilon}^{0} \sim h_{\mathrm{ex}}{ }^{2} E_{\lambda}\left(\mu_{\lambda}\right), \zeta_{\varepsilon}\) plays the same role of a confining potential as \(\zeta\), confining the points to the support of the optimal measure ( \(\mu_{0, \varepsilon}\) for Ginzburg-Landau, the equilibrium measure for the Coulomb gas), and plays no role otherwise. The remaining term \(\mathcal{F}_{\varepsilon}\) behaves as the precursor to the renormalized energy \(W\left(\nabla h_{n}, \mathbf{1}_{\mathbb{R}^{2}}\right)\), although this is more delicate to see : the term \(\frac{1}{2} \int_{\Omega}\left|\nabla_{A_{1, \varepsilon}} u\right|^{2}+\left|\operatorname{curl} A_{1, \varepsilon}-\mu_{0, \varepsilon}\right|^{2}+\frac{\left(1-|u|^{2}\right)^{2}}{2 \varepsilon^{2}}\) behaves like a Ginzburg-Landau energy, hence it will include the interaction between vortices, plus the cost of each vortex, which can be estimated via a ball-construction method, while the term \(-\pi n \log \frac{1}{\varepsilon \sqrt{h_{\mathrm{ex}}}}\) in effect subtracts off the cost of each vortex, i.e. "renormalizes" the Ginzburg-Landau energy.

All of the analysis from that point consists in showing rigorously that this is true, and that the term \(\mathcal{F}_{\varepsilon}\) will effectively converge to the (average of the) renormalized energy \(W\). This will be more technical than for the Coulomb gas, because for instance we have to truly get rid of the possibility of (too many) negative vortices. Also we will need to have very precise ball construction lower bounds for the cost of each vortex, to show that the compensation \(-\pi n \log \frac{1}{\varepsilon \sqrt{h_{\mathrm{ex}}}}\), which includes the correction in \(\log |\log \varepsilon|\) that we inserted, is the right one.

Remark 10.2. In [SS6] the computations are made more complicated by the fact that we also treat the case of \(h_{\mathrm{ex}}\) possibly very close to \(H_{c_{1}}\), which requires more precise estimates, themselves requiring the mass of the measure which respect to which one splits to be quantized.

\subsection*{10.2 Deriving \(W\) from Ginzburg-Landau}

\subsection*{10.2.1 Rescaling and notation}

In view of the splitting formula (10.5), and the fact that the last term is very small, in order to study \(G_{\varepsilon}\), it suffices to study \(G_{\varepsilon}^{1}\left(u, A_{1, \varepsilon}\right)\). We may introduce \(h_{1, \varepsilon}=\operatorname{curl} A-h_{0, \varepsilon}\). In view of the fact (which we may assume) that for \((u, A)\) the second Ginzburg-Landau equation (7.13), hence the London equation (7.14) is satisfied, we check that (by definition of \(A_{1, \varepsilon}\) and \(h_{0, \varepsilon}\) ), the function \(h_{1, \varepsilon}\) satisfies
\[
\begin{cases}-\Delta h_{1, \varepsilon}+h_{1, \varepsilon}=\mu(u, A)-\mu_{0, \varepsilon} & \text { in } \Omega \\ h_{1, \varepsilon}=0 & \text { on } \partial \Omega .\end{cases}
\]
Thus \(h_{1, \varepsilon}\) is the analogue in the Ginzburg-Landau context of the potential \(h_{n}\) defined in (3.5).

As in the case of the Coulomb gas, the next step is to blow up at the scale of the inter-vortex distance, here of order \(1 / \sqrt{h_{\mathrm{ex}}}\). Figure 10.1 illustrates how we blow up around a center point belonging to the coincidence set of the obstacle problem, i.e. the support of \(\mu_{\lambda}\) (or \(\mu_{0, \varepsilon}\) ), and wish to to find a triangular lattice distribution of vortices after blow-up in the limit \(\varepsilon \rightarrow 0\).

We thus define
\[
\begin{gathered}
x^{\prime}=\sqrt{h_{\mathrm{ex}}} x, \varepsilon^{\prime}=\sqrt{h_{\mathrm{ex}}} \varepsilon, u^{\prime}\left(x^{\prime}\right)=u(x), \\
A^{\prime}\left(x^{\prime}\right)=\sqrt{h_{\mathrm{ex}}} A_{1, \varepsilon}\left(\frac{x^{\prime}}{\sqrt{h_{\mathrm{ex}}}}\right), h^{\prime}\left(x^{\prime}\right)=h_{1, \varepsilon}\left(\frac{x^{\prime}}{\sqrt{h_{\mathrm{ex}}}}\right), \mu^{\prime}\left(x^{\prime}\right)=\mu(u, A)\left(\frac{x^{\prime}}{\sqrt{h_{\mathrm{ex}}}}\right) \\
\Omega^{\prime}=\sqrt{h_{\mathrm{ex}}} \Omega, \omega_{0, \varepsilon}^{\prime}=\sqrt{h_{\mathrm{ex}}} \omega_{0, \varepsilon}, \mu_{0, \varepsilon}^{\prime}=\left(1-\frac{1}{2 h_{\mathrm{ex}}} \log \frac{1}{\varepsilon \sqrt{h_{\mathrm{ex}}}}\right) \mathbf{1}_{\omega_{0, \varepsilon}^{\prime}} .
\end{gathered}
\]
We note that the density of \(\mu_{0, \varepsilon}^{\prime}\) tends to \(m_{\lambda}:=1-\frac{1}{2 \lambda}\) as \(\varepsilon \rightarrow 0\). Rescaling the equation (10.11) yields
\[
-\Delta h^{\prime}+\frac{1}{h_{\mathrm{ex}}} h^{\prime}=\mu^{\prime}-\mu_{0, \varepsilon}^{\prime}
\]
and thus if one centers the blow-up in a point of \(\omega_{0, \varepsilon}\) we will have in the limit \(\varepsilon \rightarrow 0\)
\[
-\Delta h=2 \pi \sum_{p} \delta_{p}-m_{\lambda} \quad \text { in } \mathbb{R}^{2}
\]
for some points \(p \in \mathbb{R}^{2}\) (which we will prove appear with single-multiplicity), i.e, \(\nabla h\) belongs to the admissible class \(\mathcal{A}_{m_{\lambda} / 2 \pi}\) defined in Chapter 4, for which we can define \(W(\nabla h)\).

\begin{figure}
\includegraphics[alt={},max width=\textwidth]{https://cdn.mathpix.com/cropped/2dc3ac62-ec3d-49f7-8ef7-ddd579cb3e1e-141.jpg?height=743&width=1338&top_left_y=426&top_left_x=348}
\captionsetup{labelformat=empty}
\caption{Figure 10.1. Blow up to the Abrikosov lattice}
\end{figure}

Inserting this change of scales into the energy \(\mathcal{F}_{\varepsilon}\), we find
\[
\mathcal{F}_{\varepsilon}\left(u, A_{1, \varepsilon}\right)=\frac{1}{2} \int_{\Omega_{\varepsilon}^{\prime}}\left|\nabla_{A^{\prime}} u^{\prime}\right|^{2}+h_{\mathrm{ex}}\left|\operatorname{curl} A^{\prime}-\mu_{0, \varepsilon}^{\prime}\right|^{2}+\frac{\left(1-\left|u^{\prime}\right|^{2}\right)^{2}}{2\left(\varepsilon^{\prime}\right)^{2}}-\frac{1}{2} \log \frac{1}{\varepsilon^{\prime}} \int_{\Omega_{\varepsilon}^{\prime}} \mu\left(u^{\prime}, A^{\prime}\right) .
\]

As always, the main result will be obtained by proving first a lower bound, and second a matching upper bound via an explicit construction.

\subsection*{10.2.2 Lower bound}

It is to be obtained by the abstract method presented in Section 5.1, applied on the large sets \(\omega_{0, \varepsilon}^{\prime}\), with the "local" energy being naturally
\[
f_{\varepsilon}(u, A)=\int_{\mathbb{R}^{2}} \chi\left[\frac{1}{2}\left|\nabla_{A} u\right|^{2}+\frac{h_{\mathrm{ex}}}{2}\left|\operatorname{curl} A-\mu_{0, \varepsilon}^{\prime}\right|^{2}+\frac{\left(1-|u|^{2}\right)^{2}}{4\left(\varepsilon^{\prime}\right)^{2}}-\frac{1}{2}\left|\log \varepsilon^{\prime}\right| \mu(u, A)\right],
\]
with \(\chi\) some smooth nonnegative cutoff function supported in \(B(0,1)\) and of integral 1. Note that this local energy does not depend on a centering point, it is translation-invariant, so we may apply the method of Section 5.1 dropping the dependence in the centering point \(x\). The energy outside of the coincidence set \(\omega_{0, \varepsilon}\) will simply be discarded, it is indeed negligible for minimizers.

In order to apply the abstract framework of Section 5.1, a first step is to show that if
\[
\forall R>0, \quad \int_{K_{R}} f_{\varepsilon}\left(\theta_{\lambda}\left(u_{\varepsilon}, A_{\varepsilon}\right)\right) d \lambda \leq C_{R}
\]
then \(\left(u_{\varepsilon}, A_{\varepsilon}\right)\) has a subsequence converging to some \((u, A)\) with
\[
\liminf _{\varepsilon \rightarrow 0} f_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right) \geq f(u, A) .
\]
We also recall that (10.13) is equivalent to
\[
\int_{\mathbb{R}^{2}} \chi * \mathbf{1}_{K_{R}}\left[\frac{1}{2}\left|\nabla_{A} u\right|^{2}+\frac{h_{\mathrm{ex}}}{2}\left|\operatorname{curl} A-\mu_{0, \varepsilon}^{\prime}\right|^{2}+\frac{\left(1-|u|^{2}\right)^{2}}{4\left(\varepsilon^{\prime}\right)^{2}}-\frac{1}{2}\left|\log \varepsilon^{\prime}\right| \mu(u, A)\right] \leq C_{R} .
\]

One of the important steps of the proof is to show that the energy density \(f_{\varepsilon}\) controls the number of vortices, so that an upper bound of the form (10.13) implies that the total degree of vortices in \(K_{R-1}\) is bounded by a constant (depending on \(C_{R}\) ). Such a bound then easily implies that
\[
\int_{K_{R-1}} \frac{1}{2}\left|\nabla_{A} u\right|^{2}+\frac{h_{\mathrm{ex}}}{2}\left|\operatorname{curl} A-\mu_{0, \varepsilon}^{\prime}\right|^{2}+\frac{\left(1-|u|^{2}\right)^{2}}{4\left(\varepsilon^{\prime}\right)^{2}} \leq C_{R}\left|\log \varepsilon^{\prime}\right| .
\]
As explained in Chapter 8, such an upper bound, which controls the number of vortices independently of \(\varepsilon^{\prime}\) makes our life much easier, since it puts us in the framework of [BBH, BR2], for which we can compute sharp and precise lower bounds (up to \(o(1)\) ) for the Ginzburg-Landau energy. It also completely rules out the possibility of vortices with degrees different from +1. This type of analysis leads to the following lower bound: if (10.13) holds with \(C_{R}\) replaced by \(C R^{2}\) and the second Ginzburg-Landau equation (7.13) holds, then up to extraction of a subsequence, we have that \(h^{\prime}\) converges to some \(h \in \mathcal{A}_{m_{\lambda} / 2 \pi}\) and
\[
\liminf _{\varepsilon \rightarrow 0} f_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right) \geq W(\nabla h, \chi)+\frac{\gamma}{2 \pi} m_{\lambda},
\]
where \(\gamma\) is the constant from [BBH Mi], and \(W\) is the precursor to the renormalized energy as in (4.11). The heuristic for this is quite natural: once the vortices, at points \(p\), have been shown to be of degree 1 and in bounded number, we split the positive part of the energy as
\[
\begin{aligned}
\int_{\mathbb{R}^{2}} \chi\left[\frac{1}{2}\left|\nabla_{A} u\right|^{2}\right. & \left.+\frac{h_{\mathrm{ex}}}{2}\left|\operatorname{curl} A-\mu_{0, \varepsilon}^{\prime}\right|^{2}+\frac{\left(1-|u|^{2}\right)^{2}}{4\left(\varepsilon^{\prime}\right)^{2}}\right] \\
& \geq \int_{\mathbb{R}^{2} \backslash \cup_{p} B(p, \eta)} \frac{1}{2} \chi\left|\nabla_{A} u\right|^{2}+\int_{\cup_{p} B(p, \eta) \backslash B\left(p, M \varepsilon^{\prime}\right)} \frac{1}{2} \chi\left|\nabla_{A} u\right|^{2} \\
& \quad+\int_{\cup_{p} B\left(p, M \varepsilon^{\prime}\right)} \chi\left[\frac{1}{2}\left|\nabla_{A} u\right|^{2}+\frac{h_{\mathrm{ex}}}{2}\left|\operatorname{curl} A-\mu_{0, \varepsilon}^{\prime}\right|^{2}+\frac{\left(1-|u|^{2}\right)^{2}}{4\left(\varepsilon^{\prime}\right)^{2}}\right] .
\end{aligned}
\]
Outside the \(B(p, M \varepsilon)\) with \(M\) large, we expect that \(|u| \simeq 1\) (which allowed us to discard some positive terms expected to be negligible). Then from the second

Ginzburg-Landau equation, as seen in Chapter 7, we have \(\left|\nabla_{A} u\right| \approx|\nabla h|\). In the annuli \(B(p, \eta) \backslash B(p, M \varepsilon)\), the energy is then expected to be bounded from below as in (8.3), which yields \(\pi \log \frac{\eta}{M \varepsilon^{\prime}}\) per vortex. In the "vortex cores" \(B(p, M \varepsilon)\) all the energy terms will matter, and the energy depends on the optimal radial profile for the Ginzburg-Landau energy, as given in [HH, Mi], which gives a contribution \(\gamma\) per vortex, in addition to the cost \(\pi \log M\). Combining all these terms, and multiplying by the number of vortices, which is expected to be \(m_{\lambda} / 2 \pi\) per unit volume, we formally get
\[
\begin{aligned}
f_{\varepsilon}(u, A) \geq \int_{\mathbb{R}^{2} \backslash \cup_{p} B(p, \eta)} \chi|\nabla h|^{2} & +\frac{\gamma}{2 \pi} m_{\lambda}+\sum_{p} \chi(p)\left(\pi \log \frac{\eta}{\varepsilon^{\prime}}-\pi \log \frac{1}{\varepsilon^{\prime}}\right) \\
& =\int_{\mathbb{R}^{2} \backslash \cup_{p} B(p, \eta)} \chi|\nabla h|^{2}+\sum_{p} \chi(p) \pi \log \eta+\frac{\gamma}{2 \pi} m_{\lambda}
\end{aligned}
\]
which, modulo taking the limit \(\eta \rightarrow 0\), is exactly the stated result.
We may then define \(f(h)=W(\nabla h, \chi)+\frac{\gamma}{2 \pi} m_{\lambda}\), condition (ii) of Section 5.1 is then satisfied, and it is also straightforward that \(f^{*}\) defined as in Theorem 5.1 satisfies
\[
\begin{array}{rl}
f^{*}(h)=\lim _{R \rightarrow \infty} \int_{K_{R}} & f(h(\lambda+\cdot)) d \lambda \\
& =\lim _{R \rightarrow \infty} \int_{K_{R}} W\left(\nabla h, \chi * \mathbf{1}_{K_{R}}\right)+\frac{\gamma}{2 \pi} m_{\lambda}=W(\nabla h)+\frac{\gamma}{2 \pi} m_{\lambda}
\end{array}
\]
where \(W\) is now the full renormalized energy as in Definition 4.3. This allows us to use the abstract framework of Section 5.1 except there is one major assumption which is not satisfied: namely the assumption (i) that \(f_{\varepsilon}\) must be bounded below by a constant independent of \(\varepsilon\). However this assumption can easily seen not to be true! What is true is only that \(f_{\varepsilon}\) is bounded below on average, but not pointwise. This causes one of the most serious and technical difficulties in the proof.

We point out that this problem does not occur in the truncation approach to Coulomb gases where one takes the \(R \rightarrow \infty\) limit before the \(\eta \rightarrow 0\) limit, which is one of the main advantages of that approach. By contrast, it occurs in the approach of renormalizing by first "cutting out holes" and letting \(\eta \rightarrow 0\). In the Ginzburg-Landau setting, we see no analogue of the truncation method that could remedy this, in particular due to the fact that the signs of vortices can a priori be arbitrary, which makes the monotonocity of the truncation break down. Instead, we rely on the ball construction lower bounds to remedy this (and this is a completely two-dimensional remedy, as is the ball construction). The lower bound stated in Theorem 8.1 do not suffice, rather we need the "improved lower bounds" that we introduced in SS5] and which are roughly explained at the end of Section 8.1.2. Thanks to these lower bounds, which are sharp up to a constant error per vortex, we are able to show that even though the energy density associated to \(f_{\varepsilon}\) is not bounded below pointwise, the negative part of \(f_{\varepsilon}\) (corresponding to the subtracted vortex costs) can be "displaced" into the positive part of \(f_{\varepsilon}\) in order to replace \(f_{\varepsilon}\)
by an equivalent energy density \(g_{\varepsilon}\) which is pointwise bounded below, without making too much error, in the sense that \(\left\|f_{\varepsilon}-g_{\varepsilon}\right\|_{\text {Lip }^{*}}\) is well controlled. We call this "mass displacement." For that we have to look for energy that compensates the negative \(-\pi\left|\log \varepsilon^{\prime}\right|\), and this energy is found in balls surrounded the vortices, as well as in annuli (as described at the end of Section 8.1.2) that can be up to distance \(O(1)\) away. This is done in [SS5], and at the same time it is shown that \(g_{\varepsilon}\) (hence \(f_{\varepsilon}\) ) controls the number of vortices, a crucial fact whose need we mentioned above.

\subsection*{10.2.3 Upper bound}

The upper bound, at least the one needed to construct a recovery sequence for minimizers, can be obtained with the same ideas as for the Coulomb gas in the proof of Proposition 6.6. There, we considered the support of the equilibrium measure and partitioned it into rectangles on which we pasted the "screened" minimizers obtained in Proposition 6.2, rescaled to have the proper density. In the Ginzburg-Landau context, this is easier since \(\mu_{0, \varepsilon}^{\prime}\) the analogue of the blown-up equilibrium measure, has a uniform density on its support. What we thus need to do is assume that this support \(\omega_{0, \varepsilon}^{\prime}\) is nice enough (has \(C^{1}\) boundary), which we can show is ensured for example by the strong requirement that \(\Omega\) be convex (we could certainly remove that condition and replace it by the assumption that \(\omega_{0, \varepsilon}\) has no cusps), and then partition it (up to a small boundary layer) into squares of size \(R \times R\). In each square we need to paste a solution of
\[
\begin{cases}-\Delta h=2 \pi \sum_{p \in \Lambda} \delta_{p}-m_{\lambda} & \text { in } K_{R} \\ \frac{\partial h}{\partial \nu}=0 & \text { on } \partial K_{R}\end{cases}
\]
with
\[
\limsup _{R \rightarrow \infty} \frac{W\left(\nabla h, \mathbf{1}_{K_{R}}\right)}{\left|K_{R}\right|} \leq \min _{\mathcal{A}_{m_{\lambda} / 2 \pi}} W .
\]
This is a screened minimizer of \(W\) over \(\mathcal{A}_{m_{\lambda} / 2 \pi}\). The fact that such an \(h\) can be found is proven in [SS6] and follows the same outline as the proof of Proposition 6.2 in the case of \(\mathcal{W}\), except that we do not need to first reduce to configurations with well-separated points (the screening can be accomplished for essentially generic configurations). It is however complicated by the lack of lower bound on the energy density associated to \(W(\cdot, \chi)\), which requires to go through another "mass displacement" to transform the energy density into one that is bounded below, just as we did for \(f_{\varepsilon}\) above. Once these screened minimizers are pasted to almost cover \(\omega_{0, \varepsilon}^{\prime}\), we obtain a resulting set of points (the vortices) and an associated vector field \(\nabla h\), which we extend by 0 outside \(\omega_{0, \varepsilon}\), and to which we add \(\nabla h_{0, \varepsilon}\). After projecting this vector field onto gradients (which can only decrease its energy, as seen in Step 5 of the proof of Proposition 6.6) and blowing down, this defines the test induced magnetic field \(h_{\varepsilon}\). Then there remains to build a corresponding \((u, A)\), which can be done as in the proof of the upper bound for Theorem 9.1. Because we now need the energy to be optimal at next order, we need to be more
precise near the vortex cores, and plug in exactly the optimal radial profiles for vortices which give the energy \(\gamma\) per point.

\subsection*{10.2.4 A statement of main result}

Modulo the technical difficulties mentioned above, for which we refer to SS5, SS6, we can state the main result which holds in the setting we chose to describe. The result can be written in complete \(\Gamma\)-convergence form. However for simplicity, we only state it as the analogue of Theorem 5.3, together with the consequences for minimizers as in Theorem 6.2.

Theorem 10.1 (Next order behavior of the Ginzburg-Landau functional [SS6]). Assume \(\Omega\) is convex and (9.2) holds. Let \(\left(u_{\varepsilon}, A_{\varepsilon}\right)\) be such that \(G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right) \leq\) \(G_{\varepsilon}^{0}+C h_{\mathrm{ex}}\), and let \(P_{\varepsilon}\) be the push-forward of the normalized Lebesgue measure on \(\omega_{0, \varepsilon}\) by
\[
x \mapsto \frac{1}{\sqrt{h_{\mathrm{ex}}}} \nabla h_{\varepsilon}\left(x+\frac{\cdot}{\sqrt{h_{\mathrm{ex}}}}\right)
\]
where \(h_{\varepsilon}\) is implicitly extended by 0 outside the domain \(\Omega\). Then, up to extraction of a subsequence, we have \(P_{\varepsilon} \rightarrow P\) in the weak sense of probabilities, where \(P\) is some probability measure concentrated on \(\mathcal{A}_{m_{\lambda} / 2 \pi}\) and
\[
G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right) \geq G_{\varepsilon}^{0}+h_{\mathrm{ex}}\left|\omega_{0, \varepsilon}\right|\left(\int W(\nabla h) d P(\nabla h)+\frac{m_{\lambda} \gamma}{2 \pi}\right)+o\left(h_{\mathrm{ex}}\right) .
\]
If in addition \(\left(u_{\varepsilon}, A_{\varepsilon}\right)\) minimizes \(G_{\varepsilon}\) then \(P\)-a.e \(\nabla h\) minimizes \(W\) over \(\mathcal{A}_{m_{\lambda} / 2 \pi}\) and
\[
G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right)=G_{\varepsilon}^{0}+h_{\mathrm{ex}}\left|\omega_{0, \varepsilon}\right|\left(\min _{\mathcal{A}_{m_{\lambda} / 2 \pi}} W+\frac{m_{\lambda} \gamma}{2 \pi}\right)+o\left(h_{\mathrm{ex}}\right) .
\]

As announced, this provides a next order expansion of the Ginzburg-Landau energy, in a similar fashion as what we have seen for Coulomb gases with an error \(o\left(h_{\mathrm{ex}}\right)\) which is also \(o(1)\) per vortex. Moreover, it connects the question of minimizing Ginzburg-Landau to that of minimizing \(W\). If Conjecture 1 (the conjecture that the triangular lattice minimizes \(W\) ) was proven, then it would rigorously justify why the Abrikosov lattice appears in experiments on superconductors. The result here says that almost all the blown up configurations ressemble minimizers of \(W\) as \(\varepsilon \rightarrow 0\). Using the method of [RNSe] (cf. end of Section 6.2) it should be possible to obtain a stronger result for all blow ups, i.e. a result of equidistribution of energy.

The assumption (9.2) has been made here for simplicity of presentation, the result in [SS6] is more general and works as long as the number of vortices diverges to infinity which happens as soon as \(h_{\mathrm{ex}}-H_{c_{1}} \gg \log |\log \varepsilon|\), and as long as \(h_{\mathrm{ex}} \ll \frac{1}{\varepsilon^{2}}\).

\section*{Bibliography}
[Abri] A. Abrikosov, On the magnetic properties of superconductors of the second type. Soviet Phys. JETP 5 (1957), 1174-1182.
[AB] L. Almeida, F. Bethuel, Topological methods for the Ginzburg-Landau Equations. J. Math. Pures Appl. (9) 77 (1998), no. 1, 1-49.
[AdHed] D. R. Adams, L. I. Hedberg, Function Spaces and Potential Theory, Springer, 1999.
[AizMa] M. Aizenman, P. Martin, Structure of Gibbs States of one Dimensional Coulomb Systems, Commun. Math. Phys. 78, 99-116 (1980).
[ABF] G. Akemann, J. Baik, P. Di Francesco, The Oxford Handbook of Random Matrix Theory, Oxford University Press, 2011.
[AJ] A. Alastuey, B. Jancovici, On the classical two-dimensional one-component Coulomb plasma. J. Physique 42 (1981), no. 1, 1-12.
[ACO] G. Alberti, R. Choksi, F. Otto, Uniform Energy Distribution for an Isoperimetric Problem With Long-range Interactions. Journal Amer. Math. Soc. 22, no 2 (2009), 569-605.
[AlMu] G. Alberti, S. Müller, A new approach to variational problems with multiple scales. Comm. Pure Appl. Math. 54, no. 7 (2001), 761-825.
\([\mathrm{Alm}]\) Almog, Y. On the bifurcation and stability of periodic solutions of the Ginzburg-Landau equations in the plane. SIAM J. Appl. Math. 61 (2000), no. 1, 149-171.
[AHM] Y. Ameur, H. Hedenmalm, N. Makarov, Fluctuations of eigenvalues of random normal matrices, Duke Math. J. 159 (2011), no. 1, 31-81.
[AHM2] Y. Ameur, H. Hedenmalm, N. Makarov, Random normal matrices and Ward identities, to appear in Annals Proba.
[AOC] Y. Ameur, J. Ortega-Cerdà, Beurling-Landau densities of weighted Fekete sets and correlation kernel estimates, J. Funct. Anal. 263 (2012), no. 7, 1825-1861.
[AGZ] G. W. Anderson, A. Guionnet, O. Zeitouni, An introduction to random matrices. Cambridge University Press, 2010.
[ASZ] S. N. Armstrong, S. Serfaty, O. Zeitouni, Remarks on a constrained optimization problem for the Ginibre ensemble, Potential Anal. 41, no 3, (2014), 945-958.
[Ba] Z. D. Bai, Circular law. Ann. Probab. 25 (1997), no. 1, 494-529.
[BJOS] S. Baldo, R. Jerrard, G. Orlandi, H.M. Soner, Vortex Density Models for Super-conductivity and Superfluidity. Comm. Math. Phys. 318 (2013), no. 1, 131-171
[BCS] J. Bardeen, L. Cooper, J. R. Schrieffer, Theory of superconductivity. Phys. Rev. (2) 108 (1957), 1175-1204.
[Bec] M. E. Becker, Multiparameter groups of measure-preserving transformations: a simple proof of Wiener's ergodic theorem. Ann Probab. 9, No 3 (1981), 504-509.
[BFG] F. Bekerman, A. Figalli, A. Guionnet, Transport maps for \(\beta\)-matrix models and universality, arXiv:1311.2315. (2013)
[BG] G. Ben Arous, A. Guionnet, Large deviations for Wigner's law and Voiculescu's non-commutative entropy, Probab. Theory Related Fields 108 (1997), no. 4, 517-542.
[BZ] G. Ben Arous, O. Zeitouni, Large deviations from the circular law. ESAIM Probab. Statist. 2 (1998), 123-134.
[BC] Berger, M. S.; Chen, Y. Y. Symmetric vortices for the nonlinear Ginzburg-Landau of superconductivity, and the nonlinear desingularization phenomenon. J. Funct. Anal. 82 (1989), no. 2, 259-295.
[Ber] R. J. Berman, Determinantal point processes and fermions on complex manifolds: large deviations and bosonization, arXiv:0812.4224.
[BBN] R. J. Berman, S. Boucksom, D. W. Nyström, Fekete points and convergence towards equilibrium measures on complex manifolds, Acta Mathematica, 207, no 1, 1-27 (2001).
[Bet] L. Bétermin, Renormalized Energy and Asymptotic Expansion of Optimal Logarithmic Energy on the Sphere, arXiv:1404.4485.
[BBH] F. Bethuel, H. Brezis, F. Hélein, Ginzburg-Landau Vortices, Birkhäuser, 1994.
[BBO] F. Bethuel, H. Brezis, G. Orlandi, Asymptotics for the Ginzburg-Landau equation in arbitrary dimensions. J. Funct. Anal. 186 (2001), no. 2, 432-520.
[BR1] F. Bethuel, T. Rivière, Vortices for a variational problem related to superconductivity. Ann. Inst. H. Poincaré Anal. Non Linéaire 12 (1995), no. 3, 243-303.
[BR2] F. Bethuel, T. Rivière, Vorticité dans les modèles de Ginzburg-Landau pour la supraconductivité, Séminaire sur les équations aux Dérivées Partielles, 1993-1994, Exp. No. XVI, École Polytech., Palaiseau, 1994.
[Bor] A. Borodin, Determinantal point processes, in Oxford Handbook of Random Matrix Theory, G. Akemann, J. Baik, and P. Di Francesco, eds. Oxford, 2011.
[BSe] A. Borodin, S. Serfaty, Renormalized Energy Concentration in Random Matrices, Comm. Math. Phys. 320, No 1, (2013), 199-244.
[BSi] A. Borodin, C. D. Sinclair, The Ginibre ensemble of real random matrices and its scaling limits. Comm. Math. Phys. 291 (2009), no. 1, 177-224.
[BoGui] G. Borot, A. Guionnet, Asymptotic expansion of \(\beta\) matrix models in the one-cut regime. Comm. Math. Phys. 317, No. 2, (2013), 447-483.
[BG2] G. Borot, A. Guionnet, Asymptotic expansion of \(\beta\) matrix models in the multi-cut regime. Comm. Math. Phys. 317 (2013), no. 2, 447ñ483.
[BEY1] P. Bourgade, L. Erdös, H.-T. Yau, Universality of general \(\beta\)-ensembles, Duke Math. J. 163, no. 6, (2014) 1127-1190.
[BEY2] P. Bourgade, L. Erdös, H. T. Yau, Bulk Universality of General \(\beta\)-ensembles with non-convex potential. J. Math. Phys. 53 (2012), no. 9, 095221.
[BYY] P. Bourgade, H. T. Yau, J. Yin, Local Circular Law for Random Matrices, to appear in Prob. Theor. Rel. Fields 159 (2014), no. 3-4, 545-595.
[BPT] D. Bourne, M. Peletier, F. Theil, Optimality of the triangular lattice for a particle system with Wasserstein interaction, Comm. Math. Phys. 329 (2014), no. 1, 117-140.
[Braides1] A. Braides, \(\Gamma\)-convergence for beginners, Oxford University Press, 2002.
[Braides2] A. Braides, A handbook of \(\Gamma\)-convergence, Handbook of Differential Equations. Stationary Partial Differential Equations, Volume 3 (M. Chipot and P. Quittner, eds.), Elsevier, 2006.
[Braides3] A. Braides, Local minimization, variational evolution and \(\Gamma\)-convergence. Lecture Notes in Mathematics 2094, Springer, 2014.
[BraDef] A. Braides, A. Defranceschi, Homogenization of multiple integrals, Oxford Univ. Press, 1998.
[BHS] J. S. Brauchart, D. P. Hardin, E. B. Saff, The next order term for optimal Riesz and logarithmic energy asymptotics on the sphere. Recent advances in orthogonal polynomials, special functions, and their applications, 31-61, Contemp. Math., 578, Amer. Math. Soc., Providence, RI, 2012.
[BraLie] H. J. Brascamp, E. H. Lieb, In: Functional integration and its applications, Clarendon Press, 1975.
[BrGr] J. S. Brauchart, P. J. Grabner, Distributing many points on spheres: minimal energy and designs, arXiv:1407.8282.
[Bre] H. Brezis, Problèmes unilatéraux. Jour. Math. Pures Appl. (9) 51 (1972), 1-168.
[BM] H. Brezis, P. Mironescu, Lifting in Sobolev spaces. J. Anal. Math. 80, (2000), 37-86.
[BN1] H. Brezis, L. Nirenberg, Degree theory and BMO. I: Compact manifolds without boundaries. Selecta Math. (N.S) 1 (1995), no. 2, 197-263.
[BN2] H. Brezis, L. Nirenberg, Degree theory and BMO. II. Compact manifolds with boundaries. With an appendix by the authors and Petru Mironescu. Selecta Math. (N.S.) 2 (1996), no. 3, 309-368.
[BrSer] H. Brezis, S. Serfaty, A variational formulation for the two-sided obstacle problem with measure data. Commun. Contemp. Math. 4 (2002), no. 2, 357-374.
[BST] S. G. Brush, H.L. Sahlin, E. Teller, Monte-Carlo study of a one-component plasma, J. Chem. Phys. 45, (1966), 2102-2118.
[Caff] L. Caffarelli, The obstacle problem revisited. J. Fourier Anal. Appl. 4 (1998), no. 4-5, 383-402.
[CaffKin] L. Caffarelli, D. Kinderlehrer, Potential methods in variational inequalities. J. Anal. Math. 37, (1980), 285-295.
[CSS] L. Caffarelli, S. Salsa, L. Silvestre, Regularity estimates for the solution and the free boundary of the obstacle problem for the fractional Laplacian. Inventiones Mathematicae. 171, Number 2 (2008)
[CaffSi] L. Caffarelli, L. Silvestre, An extension problem related to the fractional Laplacian. Comm. PDE 32, No. 8, (2007), 1245-1260.
[CLMP] E. Caglioti, P. L. Lions, C. Marchioro, M. Pulvirenti, A Special Class of Stationary Flows for Two-Dimensional Euler Equations: A Statistical Mechanics Description. Comm. Math. Phys. 143, 501-525 (1992).
[Cas] J. W. S. Cassels, On a problem of Rankin about the Epstein zeta-function. Proc. Glasgow Math. Assoc. 4 (1959), 73-80.
[CGZ] D. Chafaï, N. Gozlan, P-A. Zitt, First order global asymptotics for for confined particles with singular pair repulsion. Ann. Appl. Probab. 24 (2014), no. 6, 2371-2413.
[Chap1] S. J. Chapman, A hierarchy of models for type-II superconductors. SIAM Rev. 42 (2000), no. 4, 555-598.
[Chap2] S. J. Chapman, Nucleation of superconductivity in decreasing fields. Eur. J. Appl. Math. 5 (1994), part 1, 449-468; part 2, 468-494.
[CO] X. Chen, Y. Oshita, An application of the modular function in nonlocal variational problems. Arch. Rat. Mech. Anal. 186 (2007) 109-132.
[Cho] G. Choquet, Diamètre transfini et comparaison de diverses capacités, Technical report, Faculté des Sciences de Paris, (1958).
[CoKu] H. Cohn, A. Kumar, Universally optimal distribution of points on spheres. J. Amer. Math. Soc. 20 (2007), no. 1, 99-148.
[CM1] M. Comte, P. Mironescu, The behavior of a Ginzburg-Landau minimizer near its zeroes, Calc. Var. Partial Differential Equations 4 (1996), no. 4, 323-340.
[CM2] M. Comte, P. Mironescu, Minimizing properties of arbitrary solutions to the Ginzburg-Landau equation. Proc. Roy. Soc. Edinburgh Sect. A 129 (1999), no. 6, 1157-1169.
[CPRY] M. Correggi, F. Pinsker, N. Rougerie, J. Yngvason, Vortex phases of rotating superfluids, Journal of Physics: Conference Series 414, (2013), 012034.
[DalM] G. Dal Maso, An introduction to \(\Gamma\)-convergence, Progress in Nonlinear Differential Equations and their Applications, 8. Birkhäuser, 1993.
[DeG] P. G. DeGennes, Superconductivity of metal and alloys. Benjamin, New York and Amsterdam, 1966.
[D] P. Deift, Orthogonal Polynomials and Random Matrices: A Riemann-Hilbert Approach. Courant Lecture Notes in Mathematics, AMS, 1999.
[DG] P. Deift, D. Gioev, Random matrix theory: invariant ensembles and universality. Courant Lecture Notes in Mathematics, AMS, 2009.
[DZ] A. Dembo, O. Zeitouni, Large deviations techniques and applications, Springer-Verlag, 2010.
[DenH] F. Den Hollander, Large deviations. Fields Institute Monographs, 14. AMS, 2000.
[DS] J. D. Deuschel, D. W. Stroock, Large Deviations, AMS, 2001.
[Dia] P. H. Diananda, Notes on two lemmas concerning the Epstein zeta-function. Proc. Glasgow Math. Assoc. 6, (1964), 202-204.
[DGIL] P. Di Francesco, M. Gaudin, C. Itzykson, F. Lesage, Laughlin's wave functions, Coulomb gases and expansions of the discriminant. Internat. J. Modern Phys. A 9 (1994), no. 24,4257-4351.
[Doob] J. L. Doob, Classical potential theory and its probabilistic counterpart. Classics in Mathematics, Springer-Verlag, 2001.
[DGP] Q. Du, M. Gunzburger, J. S. Peterson, Analysis and approximation of the Ginzburg-Landau model of superconductivity. SIAM Rev. 34 (1992), no. 1, 54-81.
[DE] I. Dumitriu, A. Edelman, Matrix models for beta ensembles, J. Math. Phys. 43 (2002), 5830-5847.
[Dy] F. Dyson, Statistical theory of the energy levels of a complex system. Part I, J. Math. Phys. 3, 140-156 (1962); Part II, ibid. 157-185; Part III, ibid. 166-175
[Enno1] V. Ennola, A remark about the Epstein zeta function. Proc Glasg Math Assoc. 6, (1964), 198-201.
[Enno2] V. Ennola, On a problem about the Epstein zeta-function. Proc. Cambridge Philos. Soc. 60, 855-875, (1964).
[Eva] L.C. Evans, Weak convergence methods for nonlinear partial differential equations. Regional conference series in mathematics. AMS, 1990.
[EvGar] L. C. Evans, R. Gariepy, Measure theory and fine properties of functions, CRC Press, 1992.
[EPRSY] L. Erdös, S. Péché, J. A. Ramirez, B. Schlein, H.T. Yau, Bulk universality for Wigner matrices, Comm. Pure Appl. Math. 63, 895-925.
[ESY] L. Erdös, B. Schlein, H.T. Yau, Semicircle law on short scales and delocalization of eigenvectors for Wigner random matrices. Ann. Probab. 37 (2009), no. 3, 815-852.
[Fe] A. L. Fetter, Rotating trapped Bose-Einstein condensates, Rev. Modern Phys. 81, (2009), 647-691.
[Fo] P. J. Forrester, Log-gases and random matrices. London Mathematical Society Monographs Series, 34. Princeton University Press, 2010.
[FH1] S. Fournais, B. Helffer, On the third critical field in Ginzburg-Landau theory. Comm. Math. Phys. 266, 153-196 (2006).
[FH2] S. Fournais, B. Helffer, Spectral Methods in Surface Superconductivity, Progress in Nonlinear Differential Equations, Birkhäuser, 2010.
[FHSS] R. Frank, C. Hainzl, R. Seiringer, J. P. Solovej, Microscopic derivation of Ginzburg-Landau theory. J. Amer. Math. Soc. 25, No. 3, (2012), 667-713.
[Fre] J. Frehse, On the regularity of the solution of a second order variational inequality. Boll. Un. Mat. Ital. (4) 6 (1972), 312-315.
[Fri] A. Friedman, Variational principles and free-boundary problems, 2nd ed., Krieger, Malabar, FL, 1988.
[Fro] O. Frostman, Potentiel d'équilibre et capacité des ensembles avec quelques applications à la théorie des fonctions. Meddelanden Mat. Sem. Univ. Lund 3, 115 s (1935).
[Gin] J. Ginibre, Statistical ensembles of complex, quaternion, and real matrices. J. Math. Phys. 6 (1965), 440-449.
[GL] V. L. Ginzburg, L. D. Landau, Collected papers of L.D.Landau. Edited by D. Ter. Haar, Pergamon Press, Oxford 1965.
[GP] T. Giorgi, D. Phillips, The breakdown of superconductivity due to strong fields for the Ginzburg-Landau model. SIAM J. Math. Anal. 30 (1999), no. 2, 341-359.
[Gi] V. L. Girko, Circle law. Theory Probab. Appl. 29 (1984), 694-706.
[Gir] S. Girvin, Introduction to the fractional quantum Hall effect, Séminaire Poincaré 2, 54-74 (2004).
[GMS1] D. Goldman, C. Muratov, S. Serfaty, The Gamma-limit of the two-dimensional Ohta-Kawasaki energy. I. Droplet density, Arch. Rat. Mech. Anal. 210 (2013), no. 2, 581-613.
[GMS2] D. Goldman, C. Muratov, S. Serfaty, The Gamma-limit of the two-dimensional Ohta-Kawasaki energy. II. Droplet arrangement via the renormalized energy, Arch. Rat. Mech. Anal. 212 (2014), no. 2, 445-501.
[Gra] P. J. Grabner, Point sets of minimal energy. In Applications of Algebra and Number Theory (Lectures on the Occasion of Harald Niederreiter's 70th Birthday)(edited by G. Larcher, F. Pillichshammer, A. Winterhof, and C. Xing). Cambridge University Press (2014), to appear.
[GueSha] S. Gueron, I. Shafrir, On a Discrete Variational Problem Involving Interacting Particles. SIAM J. Appl. Math. 60 (2000), no. 1, 1-17.
[GS] S. Gustafson, I.M. Sigal, The Stability of Magnetic Vortices. Comm. Math. Phys. 212 (2000), 257-275.
[HS] Z. C. Han, I. Shafrir, Lower bounds for the energy of \(S^{1}\)-valued maps in perforated domains. J. Anal. Math. 66, (1995), 295-305.
[HMD] J. P. Hansen, R. McDonald, Theory of Simple Liquids, Academic Press, 2013.
[Ha] A. Hardy, A Note on Large Deviations for 2D Coulomb Gas with Weakly Confining Potential, Electron. Commun. Probab. 17 (2012), no. 19.
[HenMa] H. Hedenmalm, N. Makarov, Coulomb gas ensembles and Laplacian growth, Proc. London Math Soc. 106 (2013), 859-907.
[HH] R. M. Hervé, M. Hervé, Étude qualitative des solutions réelles d'une équation différentielle liée à l'équation de Ginzburg-Landau. Ann. Inst. H. Poincaré Anal. Non Linéaire 11 (1994), no. 4, 427-440.
[HKPV] J. B. Hough, M. Krishnapur, Y. Peres, B. Virág, Zeros of Gaussian analytic functions and determinantal point processes, University Lecture Series, 51. AMS, 2009.
[Huan] K. Huang, Statistical Mechanics, Wiley, 1987.
[Isa] V. Isakov, Inverse theorems on the smoothness of potentials, Diff. Eq. 11, (1976), 50-57.
[JaTau] A. Jaffe, C. Taubes, Vortices and monopoles. Progress in Physics, 2. Birkhäuser, Boston, 1980.
[Ja] B. Jancovici, Classical Coulomb systems: screening and correlations revisited. J. Statist. Phys. 80 (1995), no. 1-2, 445-459.
[JLM] B. Jancovici, J. Lebowitz, G. Manificat, Large charge fluctuations in classical Coulomb systems. J. Statist. Phys. 72 (1993), no. 3-4, 773-7.
[Je] R. L. Jerrard, Lower bounds for generalized Ginzburg-Landau functionals. SIAM J. Math. Anal. 30 (1999), no. 4, 721-746.
[JSo] R. L. Jerrard, H. M. Soner, The Jacobian and the Ginzburg-Landau energy. Calc. Var. Partial Differential Equations 14 (2002), no. 2, 151-191.
[JSt] R. L. Jerrard, P. Sternberg, Critical points via \(\Gamma\)-convergence: general theory and applications. J. Eur. Math. Soc. 11, No. 4, (2009), 705-753.
[JSp] R. L. Jerrard, D. Spirn, Refined Jacobian estimates for Ginzburg-Landau functionals. Indiana Univ. Math. J. 56, No. 1, (2007), 135-186.
[Jo] K. Johansson, On fluctuations of eigenvalues of random Hermitian matrices, Duke Math. J. 91 (1998), no. 1, 151-204.
\begin{itemize}
\item[] [Ki] M. K. Kiessling, Statistical mechanics of classical particles with logarithmic interactions. Comm. Pure Appl. Math. 46 (1993), no. 1, 27-56.
\item[] [KN] D. Kinderlehrer, L. Nirenberg, Regularity in free boundary problems, Ann. Sc. Norm. Sup. Pisa 4, (1977), 373-391.
\item[] [KS] D. Kinderlehrer, G. Stampacchia, An introduction to variational inequalities and their applications, Classics in Applied Mathematics, SIAM, 2000.
\item[] [Ko] W. König, Orthogonal polynomial ensembles in probability theory, Probab. Surv. 2 (2005), 385-447.
\item[] [Krish] M. Krishnapur, Overcrowding estimates for zeroes of planar and hyperbolic Gaussian analytic functions. J. Stat. Phys. 124 (2006), no. 6, 1399-1423.
\item[] [Ku] H. Kunz, The One-Dimensional Classical Electron Gas, Ann. Phys. 85, 303-335 (1974).
\item[] [La] H. J. Landau, Necessary density conditions for sampling and interpolation of certain entire functions, Acta Math. 117, (1967) 37-52.
\item[] [Lan] S. Lang, Elliptic functions, Graduate Texts in Mathematics, 112. Springer, 1987.
\item[] [Leb] T. Leblé, A Uniqueness Result for Minimizers of the 1D Log-gas Renormalized Energy, arXiv:1408.2283.
\item[] [LS] T. Leblé, S. Serfaty, Large Deviations Principle for Empirical Fields of Log and Riesz gases, in preparation.
\item[] [Le1] A. Lenard, Exact statistical mechanics of a one-dimensional system with Coulomb forces. J. Math. Phys. 2, 1961, 682-693.
\item[] [Le2] A. Lenard, Exact statistical mechanics of a one-dimensional system with Coulomb forces. III. Statistics of the electric field, J. Math. Phys. 4, (1963), 533-543.
\item[] [LevOrC] N. Lev, J. Ortega-Cerdà, Equidistribution Estimates for Fekete Points on Complex Manifolds. arXiv:1210.8059.
\item[] [LNSS] M. Lewin, P.T. Nam, S. Serfaty, J.P. Solovej, Bogoliubov spectrum of interacting Bose gases, to appear in Comm. Pure Appl. Math.
\item[] [LiLo] E.H. Lieb, M. Loss, Analysis, Graduate Studies in Mathematics 14, AMS, Providence, 1997.
\item[] [Lie2] E.H. Lieb, private communication.
\item[] [LN] E. H. Lieb, H. Narnhofer, The thermodynamic limit for jellium. J. Statist. Phys. 12 (1975), 291-310.
\item[] [LieOx] E. H. Lieb, S. Oxford, Improved lower bound on the indirect Coulomb energy, Int. J. Quant. Chem. 19, (1981), 427-439.
\item[] [LieSei1] E. H. Lieb, R. Seiringer, The stability of matter in quantum mechanics, Cambridge University Press, Cambridge, 2010.
\item[] [LieSei2] E. H. Lieb, R. Seiringer, Derivation of the Gross-Pitaevskii equation for rotating Bose gases, Comm. Math. Phys 264 (2006), 505-537.
\item[] [LR] F. H. Lin, T. Rivière, Complex Ginzburg-Landau equations in high dimensions and codimension two area minimizing currents. J. Eur. Math. Soc. 1 (1999), no. 3, 237-311.
\end{itemize}
[MS] Manton, N.; Sutcliffe, P. Topological solitons. Cambridge monographs on mathematical physics. Cambridge University Press, 2004.
[Mar] M. Mariani, A Gamma-convergence approach to large deviations, arXiv:1204.0640.
[Me] M. L. Mehta, Random matrices. Third edition. Elsevier/Academic Press, 2004.
[Mi] P. Mironescu, Les minimiseurs locaux pour l'équation de Ginzburg-Landau sont à symétrie radiale. C. R. Acad. Sci. Paris, Ser. I 323 (1996), no 6, 593-598.
[Mon] R. Monneau, A brief overview on the obstacle problem. European Congress of Mathematics, 303-312, Progr. Math., 202, Birkhäuser, Basel, 2001
[Mont] H. L. Montgomery, Minimal Theta functions. Glasgow Math J. 30, (1988), No. 1, 75-85, (1988).
[NSV] F. Nazarov, M. Sodin, A. Volberg, The Jancovici-Lebowitz-Manificat law for large fluctuations of random complex zeroes. Comm. Math. Phys. 284 (2008), no. 3, 833-865.
[Ons] L. Onsager, Electrostatic interaction of molecules, J. Phys. Chem. 43, 189-196 (1939).
[OSP] B. Osgood, R. Philipps, P. Sarnak, Extremal of determinants of Laplacians, J. Func. Anal. 80, 148-211, (1988).
[PaRi] F. Pacard, T. Rivière, Linear and nonlinear aspects of vortices. Progress in Nonlinear Partial Differential Equations and Their Applications, vol. 39. Birkhäuser Boston, Boston, 2000.
[PenSm] O. Penrose, E.R. Smith, Thermodynamic Limit for Classical Systems with Coulomb Interactions in a Constant External Field, Comm. Math. Phys. 26, 53-77 (1972).
[PS] M. Petrache, S. Serfaty, Next Order Asymptotics and Renormalized Energy for Riesz Interactions, arXiv:1409.7543.
[PeHi] D. Petz, F. Hiai, Logarithmic energy as an entropy functional, Advances in differential equations and mathematical physics, 205-221, Contemp. Math., 217, Amer. Math. Soc., Providence, RI, 1998.
[Plo1] B. Plohr, The existence, regularity, and behaviour at infinity of isotropic solutions of classical gauge field theories. Doctoral Dissertation, Princeton University, 1980.
[Plo2] Plohr, B. The Behavior at Infinity of Isotropic Vortices and Monopoles B. Plohr, J. Math. Phys., 22 (1981), 2184-2190.
[Ra] C. Radin, The ground state for soft disks. J. Statist. Phys., 26 (1981), 365-373.
[Ran] R. A. Rankin, A minimum problem for the Epstein zeta function,. Proc. Glasgow Math. Assoc, 1 (1953), 149-158.
[Rid] B. Rider, Deviations from the circular law, Probab. Theory Related Fields 130 (2004), no. 3, 337-367.
[Ri] T. Rivière, Line vortices in the U(1)-Higgs model. ESAIM Contr. Optim. Calc. Var. 1 (1995/1996), 77-167.
[RNSe] S. Rota Nodari, S. Serfaty, Renormalized energy equidistribution and local charge balance in 2D Coulomb systems, to appear in Inter. Math. Research Notices.
[RouSe] N. Rougerie, S. Serfaty, Higher Dimensional Coulomb Gases and Renormalized Energy Functionals, to appear in Comm. Pure Appl. Math.
[RSY1] N. Rougerie, S. Serfaty, J. Yngvason, Quantum Hall states of bosons in rotating anharmonic traps, Physical Review A, 87, 023618 (2013).
[RSY2] N. Rougerie, S. Serfaty, J. Yngvason, Quantum Hall phases and plasma analogy in rotating trapped Bose gases, J. Stat. Phys. 154 (2014), no. 1-2, 2-50.
[SK] E. Saff, A. Kuijlaars, Distributing many points on a sphere. Math. Intelligencer 19 (1997), no. 1, 5-11.
[SaTo] E. Saff, V. Totik, Logarithmic potentials with external fields, Springer-Verlag, 1997.
[SST] D. Saint-James, G. Sarma, E. J. Thomas, Type-II superconductivity. Pergamon Press, Oxford, 1969.
[Sak] M. Sakai, Quadrature domains, Lecture Notes in Mathematics Vol. 934, Springer-Verlag, 1982.
[Sa] E. Sandier, Lower bounds for the energy of unit vector fields and applications. J. Funct. Anal. 152 (1998), No. 2, 379-403.
[Sa2] E. Sandier, Ginzburg-Landau minimizers from \(\mathbb{R}^{N+1}\) to \(\mathbb{R}^{N}\) and minimal connections. Indiana Univ. Math. J. 50 (2001), no. 4, 1807-1844.
[SS1] E. Sandier, S. Serfaty, Global Minimizers for the Ginzburg-Landau Functional below the First critical Magnetic Field. Annales Inst. H. Poincaré, Anal. non linéaire 17, (2000), No 1, 119-145.
[SS2] E. Sandier, S. Serfaty, A rigorous derivation of a free-boundary problem arising in superconductivity. Ann. Sci. École Norm. Sup. (4) 33 (2000), no. 4, 561-592.
[SS3] E. Sandier, S. Serfaty, Gamma-convergence of gradient flows with applications to Ginzburg-Landau, Comm. Pure Appl. Math, 57 (2004), 1627-1672.
[SS4] E. Sandier, S. Serfaty, Vortices in the Magnetic Ginzburg-Landau Model, Birkhäuser, 2007.
[SS5] E. Sandier, S. Serfaty, Improved Lower Bounds for Ginzburg-Landau Energies via Mass Displacement, Analysis \& PDE 4-5 (2011), 757-795.
[SS6] E. Sandier, S. Serfaty, From the Ginzburg-Landau model to vortex lattice problems, Comm. Math. Phys. 313 (2012), 635-743.
[SS7] E. Sandier, S. Serfaty, 2D Coulomb Gases and the Renormalized Energy, to appear in Annals of Proba.
[SS8] E. Sandier, S. Serfaty, 1D Log Gases and the Renormalized Energy: Crystallization at Vanishing Temperature, to appear in Proba. Theor. Rel. Fields.
[SM] R. Sari, D. Merlini, On the \(\nu\)-dimensional one-component classical plasma: the thermodynamic limit problem revisited. J. Statist. Phys. 14 (1976), no. 2, 91-100.
[SaSt] P. Sarnak, A. Strömbergsson, Minima of Epstein's zeta function and heights of flat tori, Invent. Math. 165, no. 1, 115-151 (2006).
[Sc] D. G. Schaeffer, A stability theorem for the Obstacle Problem, Adv. in Math. 16 (1975), 34-47.
[Shch1] M. Shcherbina, Orthogonal and symplectic matrix models: universality and other properties, Comm. Math. Phys. 307, (2011), no. 3, 761-790.
[Shch2] M. Shcherbina, Fluctuations of linear eigenvalue statistics of \(\beta\) matrix models in the multi-cut regime. J. Stat. Phys. 151 (2013), no. 6, 1004-1034.
[Shch3] M. Shcherbina, Change of variables as a method to study general \(\beta\)-models: bulk universality, arXiv:1310.7835.
[Se1] S. Serfaty, Local Minimizers for the Ginzburg-Landau Energy near Critical Magnetic Field, part I, Comm. Contemp. Math., 1 , No. 2, (1999), 213-254.
[SeTi] S. Serfaty, I. Tice, Lorentz Space Estimates for the Coulombian Renormalized Energy, Commun. Contemp. Math. 14 (2012), no. 4, 1250027.
[Sim] B. Simon, The Christoffel-Darboux kernel, in "Perspectives in PDE, Harmonic Analysis and Applications," a volume in honor of V.G. Maz'ya's 70th birthday, Proc. Symp. Pure Math. 79 (2008), 295-335.
[Sti] S.M. Stishov, Does the phase transition exist in the one-component plasma model? Jour. Exp. Theor. Phys. Lett. 67, No. 1, (1998), 90-94.
[Th] F. Theil, A proof of crystallization in two dimensions. Comm. Math. Phys. 262 (2006), No. 1, 209-236.
[Ti] M. Tinkham, Introduction to superconductivity. Second edition. McGraw-Hill, New York, 1996.
[TS] S. Torquato, F. H. Stillinger, Local density fluctuations, hyperuniformity, and order metrics, Phys. Rev. E 68, (2003), 041113.
[VV] B. Valkó, B. Virág, Continuum limits of random matrices and the Brownian carousel. Invent. Math. 177 (2009), no. 3, 463-508.
[Wi1] E. Wigner, On the interaction of electrons in metals, Phys. Rev. 46, 1002 (1934).
[Wi] E. Wigner, Characteristic vectors of bordered matrices with infinite dimensions, Ann. Math. 62, (1955), 548-564.