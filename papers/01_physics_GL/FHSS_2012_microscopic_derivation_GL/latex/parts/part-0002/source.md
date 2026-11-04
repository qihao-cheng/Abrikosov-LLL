Lemma 6. For some \(0<C<\infty\) we have
\[
\begin{aligned}
\|\alpha\|_{4} \geq & {\left[h^{4-d} \int_{\mathcal{C}}|\psi(x)|^{4} d x \int_{\mathbb{R}_{d}} \widehat{\alpha}_{0}(q)^{4} \frac{d q}{(2 \pi)^{d}}-C h^{5-d}\|\psi\|_{H^{1}(\mathcal{C})}^{4}\right]_{+}^{1 / 4} } \\
& -C h^{1-d / 4}\|\psi\|_{2}^{1 / 2}\left(1+C h^{1-d / 4}\|\psi\|_{4}\right)^{1 / 2}
\end{aligned}
\]
where \([\cdot]_{+}=\max \{0, \cdot\}\) denotes the positive part.
Proof. By the triangle inequality,
\[
\|\alpha\|_{4} \geq h\left\|\alpha_{0} \psi\right\|_{4}-\left\|\xi_{0}\right\|_{4} .
\]
We can bound the last term as \(\left\|\xi_{0}\right\|_{4}^{2} \leq\left\|\xi_{0}\right\|_{\infty}\left\|\xi_{0}\right\|_{2}\). Recall that we have already shown that \(\left\|\xi_{0}\right\|_{2} \leq O(h)\|\alpha\|_{2} \leq O\left(h^{2-d / 2}\right)\|\psi\|_{2}\). Note that we cannot bound the \(\infty\)-norm simply by the 2 -norm, since the norms \(\|\cdot\|_{p}\) defined via the trace per unit volume in (3.1) are, in general, not monotone decreasing in \(p\). We can, however, use that \(\left\|\xi_{0}\right\|_{\infty} \leq\|\alpha\|_{\infty}+h\left\|\alpha_{0} \psi\right\|_{\infty}\) and that \(\|\alpha\|_{\infty} \leq 1\) for any admissible state. Moreover, we claim that
\[
\left\|\alpha_{0} \psi\right\|_{\infty} \leq C_{\nu}\|\psi\|_{4} h^{-d / 4}\left(\int_{\mathbb{R}^{d}}\left|\alpha_{0}(x)(1+|x|)^{\nu}\right|^{4 / 3} d x\right)^{3 / 4}
\]
for \(\nu>d\); that the latter integral is finite follows from the last statement in Proposition 2, which says that \(\alpha_{0}(\cdot)(1+|\cdot|)^{\nu}\) is in \(L^{2}\left(\mathbb{R}^{d}\right)\) for any \(\nu>0\).

Eq. (6.50) can be obtained with the aid of Young's inequality [17, Thm. 4.2], as we now explain. With \(\chi\) denoting the characteristic function of the unit cube, and \(\chi_{j}(x)=\chi(x-j)\) for \(j \in \mathbb{Z}^{d}\), we have, for any \(f, g \in L^{2}\left(\mathbb{R}^{d}\right)\),
\[
\begin{aligned}
& \left.\left|\langle f| \alpha_{0} \psi\right| g\right\rangle \mid \\
& \leq h^{-d} \sum_{j, k \in \mathbb{Z}^{d}}\left(1+\frac{[|j-k|-\sqrt{d}]_{+}}{h}\right)^{-\nu} \\
& \quad \times \int_{\mathbb{R}^{d}}\left|\chi_{j}(x) f(x) \alpha_{0}\left(\frac{x-y}{h}\right)\left(1+\frac{|x-y|}{h}\right)^{\nu} \psi(y) \chi_{k}(y) g(y)\right| d x d y \\
& \leq C h^{-d / 4} \sum_{j, k \in \mathbb{Z}^{d}}\left(1+\frac{[|j-k|-\sqrt{d}]_{+}}{h}\right)^{-\nu}\left\|\chi_{j} f\right\|_{2}\left\|\chi_{k} g\right\|_{2}\|\psi\|_{L^{4}(\mathcal{C})}\left\|\alpha_{0}(1+|\cdot|)^{\nu}\right\|_{4 / 3},
\end{aligned}
\]
where we used Young's inequality in the second step. We can further bound \(\left\|\chi_{j} f\right\|_{2}\left\|\chi_{k} g\right\|_{2} \leq \lambda\left\|\chi_{j} f\right\|_{2}^{2}+\lambda^{-1}\left\|\chi_{k} g\right\|_{2}^{2}\) for \(\lambda>0\). After doing the sum over \(j\)
and \(k\) and optimizing over \(\lambda\), we thus have
\[
\begin{aligned}
& \left.\left|\langle f| \alpha_{0} \psi\right| g\right\rangle \mid \\
& \leq C h^{-d / 4}\|f\|_{2}\|g\|_{2} \sum_{j \in \mathbb{Z}^{d}}\left(1+\frac{[|j|-\sqrt{d}]_{+}}{h}\right)^{-\nu}\|\psi\|_{L^{4}(\mathcal{C})}\left\|\alpha_{0}(1+|\cdot|)^{\nu}\right\|_{4 / 3},
\end{aligned}
\]
which yields (6.50).
We have thus shown that
\[
\left\|\xi_{0}\right\|_{4}^{2} \leq C h^{2-d / 2}\|\psi\|_{2}\left(1+C h^{1-d / 4}\|\psi\|_{4}\right) .
\]
It remains to investigate the first term in (6.49). A short calculation shows that
\[
\left\|\alpha_{0} \psi\right\|_{4}^{4}=h^{-d} \sum_{p_{1}, p_{2}, p_{3}} \widehat{\psi}\left(p_{1}\right) \widehat{\psi}^{*}\left(p_{2}\right) \widehat{\psi}\left(p_{3}\right) \widehat{\psi}^{*}\left(-p_{1}-p_{2}-p_{3}\right) F\left(h p_{1}, h p_{2}, h p_{3}\right),
\]
where
\[
F\left(p_{1}, p_{2}, p_{3}\right)=\int_{\mathbb{R}^{3}} \widehat{\alpha}_{0}(q) \widehat{\alpha}_{0}\left(q+p_{1}\right) \widehat{\alpha}_{0}\left(q+p_{1}+p_{2}\right) \widehat{\alpha}_{0}\left(q+p_{1}+p_{2}+p_{3}\right) \frac{d q}{(2 \pi)^{d}} .
\]
Note that \(F\) is bounded. In fact,
\[
\left|F\left(p_{1}, p_{2}, p_{3}\right)\right| \leq(2 \pi)^{-d}\left\|\widehat{\alpha}_{0}\right\|_{4}^{4} .
\]
To see that this is finite, one can use that \(\left|\widehat{\alpha}_{0}(p)\right| \leq C|t(p)| /\left(1+p^{2}\right)\) (from the definition (1.17)) and that \(t \in L^{q}\) with \(q\) as in Proposition 2. In the same way, one can show that \(F\) has a bounded derivative, and hence
\[
\left|F\left(p_{1}, p_{2}, p_{3}\right)-F(0,0,0)\right| \leq C\left(\left|p_{1}\right|+\left|p_{2}\right|+\left|p_{3}\right|\right) .
\]

We are left with giving a bound on
\[
\begin{aligned}
& \sum_{p_{1}, p_{2}, p_{3}}\left|\widehat{\psi}\left(p_{1}\right) \widehat{\psi}^{*}\left(p_{2}\right) \widehat{\psi}\left(p_{3}\right) \widehat{\psi}^{*}\left(-p_{1}-p_{2}-p_{3}\right)\right|\left|p_{1}\right| \\
\leq & \left(\sum_{p}|\widehat{\psi}(p)|^{2}|p|^{2}\right)^{2}\left(\sum_{p}\left|\sum_{p_{2}, p_{3}}\right| \widehat{\psi}^{*}\left(p_{2}\right) \widehat{\psi}\left(p_{3}\right) \widehat{\psi}^{*}\left(-p-p_{2}-p_{3}\right)| |^{2}\right)^{1 / 2} \\
= & \left(\int_{\mathcal{C}}|\nabla \psi(x)|^{2} d x\right)^{1 / 2}\left(\int_{\mathcal{C}}|\widetilde{\psi}(x)|^{6} d x\right)^{1 / 2},
\end{aligned}
\]
where \(\widetilde{\psi}\) is the function whose Fourier transform equals \(|\widehat{\psi}|\). For \(d \leq 3\), we can use the Sobolev inequality
\[
\left(\int_{\mathcal{C}}|\widetilde{\psi}(x)|^{6} d x\right)^{1 / 3} \leq C\|\widetilde{\psi}\|_{H^{1}(\mathcal{C})}^{2}=C\|\psi\|_{H^{1}(\mathcal{C})}^{2} .
\]
Hence
\[
\left\|\alpha_{0} \psi\right\|_{4}^{4} \geq h^{-d} \int_{\mathcal{C}}|\psi(x)|^{4} d x \int_{\mathbb{R}^{d}} \widehat{\alpha}_{0}(q)^{4} \frac{d q}{(2 \pi)^{d}}-C h^{1-d}\|\psi\|_{H^{1}(\mathcal{C})}^{4},
\]
and this completes the proof. \(\square\)

We have already shown that \(\|\nabla \psi\|_{2} \leq C\|\psi\|_{2}\), which also implies that \(\|\psi\|_{4} \leq\) \(C\|\psi\|_{2}\) via Sobolev's inequality for functions on the torus. If we use also that \(\|\psi\|_{4} \geq\|\psi\|_{2}\) (since the norms of \(\psi\) are defined via integration over the unit cube \(\mathcal{C}\) ), we conclude from (6.48) that \(\|\alpha\|_{4} \geq C h^{1-d / 4}\left(\|\psi\|_{2}-C\|\psi\|_{2}^{1 / 2}\right)\) for \(h\) small
enough. In combination with (6.35) and (6.41) this implies that \(\|\psi\|_{2} \leq C\). This shows that the \(H^{1}\) norm of \(\psi\) is indeed uniformly bounded.

It follows that \(\|\xi\|_{2} \leq O\left(h^{2-d / 2}\right)\). To conclude the proof of (6.1), we need to show that also \(\|\xi\|_{H^{1}} \leq O\left(h^{2-d / 2}\right)\), i.e., \(\|\nabla \xi\|_{2} \leq O\left(h^{1-d / 2}\right)\). We have
\[
\xi(x, y)=\xi_{0}(x, y)+\frac{1}{2}(\psi(x)-\psi(y)) \frac{h^{1-d}}{(2 \pi)^{d / 2}} \alpha_{0}\left(h^{-1}(x-y)\right) .
\]
From the definition (6.37) it follows easily that \(\left\|\xi_{0}\right\|_{H^{1}} \leq O\left(h^{2-d / 2}\right)\), since
\[
\begin{aligned}
\left\|\xi_{0}\right\|_{H^{1}}^{2} & \leq C \int_{\mathcal{C}}\left\langle\xi_{0}(\cdot, y)\right| K_{T}^{0,0}+V\left(h^{-1}(\cdot-y)\right)+1\left|\xi_{0}(\cdot, y)\right\rangle d y \\
& \leq C\left(h^{2}\|\alpha\|_{2}^{2}+\left\|\xi_{0}\right\|_{2}^{2}\right) \leq O\left(h^{4-d}\right)
\end{aligned}
\]
using (6.35). Recall that the definition of the \(H^{1}\) norm in (2.14) is not symmetric, hence this does not immediately imply a bound on the \(H^{1}\) norm of \(\xi\). However, we can estimate
\[
h^{2(1-d)} \int_{\mathcal{C}}|\nabla \psi(x)|^{2} \int_{\mathbb{R}^{d}}\left|\alpha_{0}\left(h^{-1}(x-y)\right)\right|^{2} d x d y \leq O\left(h^{2-d}\right)
\]
Finally
\[
\begin{aligned}
& h^{-2 d} \int_{\mathcal{C} \times \mathbb{R}^{d}}|\psi(x)-\psi(y)|^{2}\left|\nabla \alpha_{0}\left(h^{-1}(x-y)\right)\right|^{2} d x d y \\
& =4 h^{-d} \sum_{p \in(2 \pi \mathbb{Z})^{d}}|\widehat{\psi}(p)|^{2} \int_{\mathbb{R}^{d}}\left|\nabla \alpha_{0}(x)\right|^{2} \sin ^{2}\left(\frac{1}{2} h p \cdot x\right) d x \leq O\left(h^{2-d}\right)
\end{aligned}
\]
since the \(H^{1}\) norm of \(\psi\) is bounded and \(\int\left|\nabla \alpha_{0}\right|^{2}|x|^{2} d x\) is finite, as shown in Proposition 2 in Section 4. This proves the claim.

\section*{7. Proof of Theorem 1: Lower Bound, Part B}

We now conclude the proof of the lower bound of Theorem 1. For convenience, we shall divide the proof into 2 steps.
7.1. Step 1. Let \(\Gamma\) be a state with \(\mathcal{F}^{\mathrm{BCS}}(\Gamma) \leq \mathcal{F}^{\mathrm{BCS}}\left(\Gamma_{0}\right)\). In the previous section, we have shown that the off-diagonal part \(\alpha\) of \(\Gamma\) can be decomposed in the form (6.1). Given \(\psi\) defined in (6.1) and some \(\epsilon>0\), define \(\psi_{<}\)via its Fourier transform
\[
\widehat{\psi}_{<}(p)=\widehat{\psi}(p) \theta\left(\epsilon h^{-1}-|p|\right),
\]
where \(\theta(t)=1\) for \(t \geq 1\), and 0 otherwise. The function \(\psi_{<}\)is thus smooth, and \(\left\|\psi_{<}\right\|_{H^{2}} \leq C\left(1+\epsilon h^{-1}\right)\) since \(\psi\) is bounded in \(H^{1}\). We shall choose \(h<\epsilon<1\).

Let also \(\psi_{>}=\psi-\psi_{<}\). Since \(\psi\) is bounded in \(H^{1}\), the \(L^{2}(\mathcal{C})\) norm of \(\psi_{>}\)is bounded by \(O\left(h \epsilon^{-1}\right)\). We absorb the part \(\frac{1}{2}\left(\psi_{>}(x)+\psi_{>}(y)\right) \alpha_{0}\left(h^{-1}(x-y)\right)\) into \(\xi\), and write
\[
\alpha(x, y)=\frac{1}{2}\left(\psi_{<}(x)+\psi_{<}(y)\right) \frac{h^{1-d}}{(2 \pi)^{d / 2}} \alpha_{0}\left(h^{-1}(x-y)\right)+\sigma(x, y)
\]
where
\[
\sigma(x, y)=\xi(x, y)+\frac{1}{2}\left(\psi_{>}(x)+\psi_{>}(y)\right) \frac{h^{1-d}}{(2 \pi)^{d / 2}} \alpha_{0}\left(h^{-1}(x-y)\right) .
\]

In the previous section, we have shown that \(\|\xi\|_{H^{1}} \leq O\left(h^{2-d / 2}\right)\). From the bound \(\left\|\psi_{>}\right\|_{2} \leq O\left(h \epsilon^{-1}\right)\) it thus follows that \(\|\sigma\|_{2} \leq O\left(h^{2-d / 2} \epsilon^{-1}\right)\). Note that we cannot conclude the same bound for the \(H^{1}\) norm of \(\sigma\), however.

As in (2.1), let \(\Delta=-\frac{1}{2}\left(\psi_{<}(x) t(-i h \nabla)+t(-i h \nabla) \psi_{<}(x)\right)\). Its integral kernel is given in (5.2), with \(\psi\) replaced by \(\psi_{<}\). Let \(H_{\Delta}\) be the corresponding Hamiltonian defined in (2.5). We can write
\[
\begin{aligned}
& \mathcal{F}^{\mathrm{BCS}}(\Gamma)-\mathcal{F}^{\mathrm{BCS}}\left(\Gamma_{0}\right) \\
&=-\frac{T}{2} \operatorname{Tr}\left[\ln \left(1+e^{-\beta H_{\Delta}}\right)-\ln \left(1+e^{-\beta H_{0}}\right)\right] \\
&-h^{2-2 d} \int_{\mathcal{C} \times \mathbb{R}^{d}} V\left(h^{-1}(x-y)\right) \frac{1}{4}\left|\psi_{<}(x)+\psi_{<}(y)\right|^{2}\left|\alpha_{0}\left(h^{-1}(x-y)\right)\right|^{2} \frac{d x d y}{(2 \pi)^{d}} \\
&+\frac{1}{2} T \mathcal{H}\left(\Gamma, \Gamma_{\Delta}\right)+\int_{\mathcal{C} \times \mathbb{R}^{d}} V\left(h^{-1}(x-y)\right)|\sigma(x, y)|^{2} d x d y,
\end{aligned}
\]
where \(\mathcal{H}\) denotes again the relative entropy defined in (6.5).
The terms in the first two lines on the right side of (7.4) have already been calculated. The first term is estimated in Theorem 2, and a bound on the second term was derived in Section 5 on the upper bound. The error in replacing \(\beta\) with \(\beta_{c}\) is as for the upper bound. Using the uniform upper bound on the \(H^{1}\) norm of \(\psi_{<}\), as well as \(\left\|\psi_{<}\right\|_{H^{2}} \leq C \epsilon / h\), we obtain the lower bound
\[
\begin{aligned}
\mathcal{F}^{\mathrm{BCS}}(\Gamma)-\mathcal{F}^{\mathrm{BCS}}\left(\Gamma_{0}\right) \geq & h^{4-d}\left(\mathcal{E}^{\mathrm{GL}}\left(\psi_{<}\right)-B_{3}-C\left(h+\epsilon^{2}\right)\right) \\
& +\frac{1}{2} T \mathcal{H}\left(\Gamma, \Gamma_{\Delta}\right)+\int_{\mathcal{C} \times \mathbb{R}^{d}} V\left(h^{-1}(x-y)\right)|\sigma(x, y)|^{2} d x d y .
\end{aligned}
\]
It remains to show that the terms in the last line of (7.5) are negligible, i.e., of higher order than \(h^{4-d}\), for an appropriate choice of \(\epsilon \ll 1\). This will be accomplished in the next step.
7.2. Step 2. We again employ Lemma 3 to get a lower bound on the relative entropy \(\mathcal{H}\left(\Gamma, \Gamma_{\Delta}\right)\). It implies that
\[
T \mathcal{H}\left(\Gamma, \Gamma_{\Delta}\right) \geq \operatorname{Tr}\left[\frac{H_{\Delta}}{\tanh \frac{1}{2} \beta H_{\Delta}}\left(\Gamma-\Gamma_{\Delta}\right)^{2}\right] .
\]
As in the proof of Lemma 4, we shall use the fact that \(x \mapsto \sqrt{x} / \tanh \sqrt{x}\) is an operator monotone function.

An application of Schwarz's inequality yields
\[
H_{\Delta}^{2} \geq(1-\eta) H_{0}^{2}-\eta^{-1}\|\Delta\|_{\infty}^{2}
\]
for any \(\eta>0\). To bound \(H_{0}^{2}\) we proceed as in the proof of Lemma 4, specifically using (6.15) and (6.31), which states that \([-i \nabla A(x)-i A(x) \nabla]^{2} \leq C\left(1-\nabla^{2}\right)\). The choice \(\epsilon=O(h)\) in (6.15) yields the lower bound
\[
H_{0}^{2} \geq(1-O(h))\left[-h^{2} \nabla^{2}-\mu\right]^{2} \otimes \mathbb{I}_{\mathbb{C}^{2}}-C h .
\]

The operator monotonicity thus implies that
\[
\begin{aligned}
K_{T}^{0,0} \otimes \mathbb{I}_{\mathbb{C}^{2}} & \leq \frac{(1-\eta-O(h))^{-1 / 2} \sqrt{H_{\Delta}^{2}+\eta^{-1}\|\Delta\|_{\infty}^{2}+C h}}{\tanh \left[\frac{1}{2} \beta(1-\eta-O(h))^{-1 / 2} \sqrt{H_{\Delta}^{2}+\eta^{-1}\|\Delta\|_{\infty}^{2}+C h}\right]} \\
& \leq(1-\eta-O(h))^{-1 / 2} \frac{\sqrt{H_{\Delta}^{2}+\eta^{-1}\|\Delta\|_{\infty}^{2}+C h}}{\tanh \left[\frac{1}{2} \beta \sqrt{H_{\Delta}^{2}+\eta^{-1}\|\Delta\|_{\infty}^{2}+C h}\right]} \\
& \leq(1-\eta-O(h))^{-1 / 2}\left(1+\frac{1}{4} \beta^{2}\left(\eta^{-1}\|\Delta\|_{\infty}^{2}+C h\right)\right) \frac{H_{\Delta}}{\tanh \frac{1}{2} \beta H_{\Delta}}
\end{aligned}
\]
for \(0<\eta<1\). With the choice \(\eta=O\left(\|\Delta\|_{\infty}\right)\) this gives
\[
\frac{H_{\Delta}}{\tanh \frac{1}{2} \beta H_{\Delta}} \geq\left(1-O\left(h+\|\Delta\|_{\infty}\right)\right) K_{T}^{0,0} \otimes \mathbb{I}_{\mathbb{C}^{2}} .
\]
In particular, we infer from (7.6) that
\[
\frac{T}{2} \mathcal{H}\left(\Gamma, \Gamma_{\Delta}\right) \geq\left(1-O\left(h+\|\Delta\|_{\infty}\right)\right) \operatorname{Tr}\left[K_{T}^{0,0}\left(\alpha-\alpha_{\Delta}\right)\left(\bar{\alpha}-\bar{\alpha}_{\Delta}\right)\right],
\]
where \(\alpha_{\Delta}\) denotes again the upper off-diagonal entry of \(\Gamma_{\Delta}\).
From the definition of \(\Delta\), we see that
\[
\|\Delta\|_{\infty} \leq h\left\|\psi_{<}\right\|_{\infty}\|t\|_{\infty} .
\]
Moreover, since the Fourier transform of \(\psi_{<}\)is supported in the ball \(|p| \leq \epsilon / h\),
\[
\begin{aligned}
\left\|\psi_{<}\right\|_{\infty} \leq \sum_{p}\left|\widehat{\psi}_{<}(p)\right| & \leq\left\|\psi_{<}\right\|_{H^{1}(\mathcal{C})}\left(\sum_{|p| \leq \epsilon h^{-1}} \frac{1}{1+p^{2}}\right)^{1 / 2} \\
& \leq C \times\left\{\begin{aligned}
1 & \text { for } d=1 \\
\sqrt{\ln (\epsilon / h)} & \text { for } d=2 \\
\sqrt{\epsilon / h} & \text { for } d=3 .
\end{aligned}\right.
\end{aligned}
\]

Recall the decomposition (7.2) of \(\alpha\), and define \(\phi\) by
\[
\alpha_{\Delta}=\frac{h}{2}\left(\psi_{<}(x) \widehat{\alpha}_{0}(-i h \nabla)+\widehat{\alpha}_{0}(-i h \nabla) \psi_{<}(x)\right)+\phi .
\]
We thus have
\[
\alpha-\alpha_{\Delta}=\sigma-\phi .
\]
Since \(\left\|\psi_{<}\right\|_{H^{2}} \leq O(\epsilon / h)\), Theorem 3 implies that \(\|\phi\|_{H^{1}} \leq O\left(\epsilon h^{2-d / 2}\right)\). From the positivity of \(K_{T}^{0,0}\) we conclude that
\[
\operatorname{Tr}\left[K_{T}^{0,0}(\sigma-\phi)(\bar{\sigma}-\bar{\phi})\right] \geq \operatorname{Tr} K_{T}^{0,0} \sigma \bar{\sigma}-2 \operatorname{Re} \operatorname{Tr} K_{T}^{0,0} \bar{\sigma} \phi .
\]

The terms quadratic in \(\sigma\) are thus
\[
(1-\delta) \operatorname{Tr} K_{T}^{0,0} \sigma \bar{\sigma}+\int_{\mathcal{C} \times \mathbb{R}^{d}} V\left(h^{-1}(x-y)\right)|\sigma(x, y)|^{2} d x d y
\]
with \(\delta=O\left(h+\|\Delta\|_{\infty}\right)\). Pick some \(\widetilde{\delta} \geq 0\) with \(\delta+\widetilde{\delta} \leq 1 / 2\), and write
\[
\begin{aligned}
(1-\delta) K_{T}^{0,0}+V & =\widetilde{\delta} K_{T}^{0,0}+(1-2 \delta-2 \widetilde{\delta})\left(K_{T}^{0,0}+V\right)+(\delta+\widetilde{\delta})\left(K_{T}^{0,0}+2 V\right) \\
& \geq \widetilde{\delta} K_{T}^{0,0}-2 D T_{c} h^{2}-C(\delta+\widetilde{\delta}),
\end{aligned}
\]
where we have used that \(V\) is relatively form-bounded with respect to \(K_{T}^{0,0}\) to bound the last term, and \(K_{T}^{0,0} \geq K_{T_{c}}^{0,0}-2\left(T_{c}-T\right)=K_{T_{c}}^{0,0}-2 h^{2} D T_{c}\) to bound the second. Using also that \(K_{T}^{0,0} \geq-h^{2} \nabla^{2}-\mu\), we thus conclude that
\[
\begin{aligned}
& (1-\delta) \operatorname{Tr} K_{T}^{0,0} \sigma \bar{\sigma}+\int_{\mathcal{C} \times \mathbb{R}^{d}} V\left(h^{-1}(x-y)\right)|\sigma(x, y)|^{2} d x d y \\
& \geq \widetilde{\delta}\left(\|\sigma\|_{H^{1}}^{2}-(C+\mu+1)\|\sigma\|_{2}^{2}\right)-\left(C \delta+2 D T_{c} h^{2}\right)\|\sigma\|_{2}^{2}
\end{aligned}
\]
Recall that \(\|\sigma\|_{2} \leq O\left(h^{2-d / 2} / \epsilon\right)\). We shall choose \(\widetilde{\delta}=0\) if the first parenthesis on the right side of (7.19) is less than \(\frac{1}{2}\|\sigma\|_{H^{1}}^{2}\) (and, in particular, if it is negative), while \(\widetilde{\delta}=O(1)\) in the opposite case, i.e., when \(\|\sigma\|_{H_{1}}^{2} \geq 2(C+\mu+1)\|\sigma\|_{2}^{2}\). In the latter case we shall have the positive term \(\widetilde{\delta}\|\sigma\|_{H^{1}}^{2} / 2\) at our disposal, which will be used in (7.22) below.

We are left with estimating the last term in (7.16). It can be bounded by the product of the \(H^{1}\) norms of \(\sigma\) and \(\phi\). This turns out not to be good enough, however. Recall from (7.3) that \(\sigma\) is a sum of two terms, \(\xi\) and \(\sigma-\xi\), where the latter is proportional to \(\psi_{>}\), and \(\|\xi\|_{H^{1}} \leq O\left(h^{2-d / 2}\right)\). Moreover, as the proof of Theorem 3 in Section 9 shows, \(\phi\) is the sum of two terms, \(\eta_{1}\) and \(\phi-\eta_{1}\), with \(\eta_{1}\) defined in (9.4) (with \(\psi\) replaced by \(\psi_{<}\)) and \(\left\|\phi-\eta_{1}\right\|_{H^{1}} \leq O\left(h^{3-d / 2}\right)\). Now
\[
\operatorname{Tr} K_{T}^{0,0}(\bar{\sigma}-\bar{\xi}) \eta_{1}=0
\]
as can be seen by writing out the trace in momentum space and using that \(\widehat{\psi}_{<}\)and \(\widehat{\psi}_{>}\)have disjoint support. Hence
\[
\begin{aligned}
\operatorname{Re} \operatorname{Tr} K_{T}^{0,0} \bar{\sigma} \phi & \leq C\left(\|\xi\|_{H^{1}}\|\phi\|_{H^{1}}+\|\sigma\|_{H^{1}}\left\|\phi-\eta_{1}\right\|_{H^{1}}\right) \\
& \leq O\left(\epsilon h^{4-d}\right)+O\left(h^{3-d / 2}\right)\|\sigma\|_{H^{1}} .
\end{aligned}
\]
In the case \(\|\sigma\|_{H^{1}} \leq C\|\sigma\|_{2}\) (corresponding to \(\widetilde{\delta}=0\) above) we can further bound \(\|\sigma\|_{H^{1}} \leq O\left(h^{2-d / 2} / \epsilon\right)\). In the opposite case, where \(\widetilde{\delta}=O(1)\), we can use the positive term \(\widetilde{\delta}\|\sigma\|_{H^{1}}^{2} / 2\) from before and bound
\[
\frac{\widetilde{\delta}}{2}\|\sigma\|_{H^{1}}^{2}-O\left(h^{3-d / 2}\right)\|\sigma\|_{H^{1}} \geq-O\left(h^{6-d}\right),
\]
which thus leads to an even better bound.
In combination with (7.5) these bounds show that
\[
h^{d-4}\left(\mathcal{F}^{\mathrm{BCS}}(\Gamma)-\mathcal{F}^{\mathrm{BCS}}\left(\Gamma_{0}\right)\right) \geq \mathcal{E}^{\mathrm{GL}}\left(\psi_{<}\right)-B_{3}-C e
\]
where
\[
e=h+\epsilon^{2}+\epsilon+\frac{h}{\epsilon}+\frac{h}{\epsilon^{2}} \times\left\{\begin{array}{cc}
1 & \text { for } d=1 \\
\sqrt{\ln (\epsilon / h)} & \text { for } d=2 \\
\sqrt{\epsilon / h} & \text { for } d=3
\end{array}\right.
\]
The choice \(\epsilon=h^{1 / 3}\) for \(d=1, \epsilon=h^{1 / 3}[\ln (1 / h)]^{1 / 6}\) for \(d=2\) and \(\epsilon=h^{1 / 5}\) for \(d=3\), respectively, leads to
\[
e \leq C \times\left\{\begin{array}{cc}
h^{1 / 3} & \text { for } d=1 \\
h^{1 / 3}[\ln (1 / h)]^{1 / 6} & \text { for } d=2 \\
h^{1 / 5} & \text { for } d=3 .
\end{array}\right.
\]

The completes the lower bound to the BCS energy. The statement (1.15) about the minimizer follows immediately from (7.23) and (7.2).

\section*{8. Proof of Theorem 2}

For simplicity, we prove Theorem 2 only in the case \(d=3\). The cases \(d=1\) and \(d=2\) are very similar and are left to the reader.

Note that the function \(f\) in (2.6) is real analytic and has a bounded derivative. The second and higher derivatives decay exponentially. In particular, the following lemma applies. It will be used repeatedly in the proof of Theorem 2.

For a general smooth function \(f: \mathbb{R} \rightarrow \mathbb{R}\), let \(\left[a_{1}, \ldots, a_{N}\right]_{f}\) denote the divided differences [3], defined recursively via
\[
[a]_{f}=f(a), \quad\left[a_{1}, a_{2}\right]_{f}=\frac{f\left(a_{1}\right)-f\left(a_{2}\right)}{a_{1}-a_{2}}
\]
and
\[
\left[a_{1}, a_{2}, \ldots, a_{N}\right]_{f}=\frac{\left[a_{1}, \ldots, a_{N-1}\right]_{f}-\left[a_{2}, \ldots, a_{N}\right]_{f}}{a_{1}-a_{N}}
\]
is case \(a_{1} \neq a_{N}\). The extension to coinciding arguments is simply by continuity. In case of distinct arguments,
\[
\left[a_{1}, a_{2}, \ldots, a_{N}\right]_{f}=\sum_{j=1}^{N} f\left(a_{j}\right) \prod_{i, i \neq j}\left(a_{j}-a_{i}\right)^{-1} .
\]
In case \(f\) is analytic in a neighborhood of the real axis, we have
\[
\left[a_{1}, \ldots, a_{N}\right]_{f}=\frac{1}{2 \pi i} \int_{\Gamma} f(z) \prod_{k=1}^{N} \frac{1}{z-a_{k}} d z
\]
with \(\Gamma\) a contour enclosing all the \(a_{i}\).
Lemma 7. Let \(f\) be a smooth function on \(\mathbb{R}\) satisfying \(\left|f^{(n)}(x)\right| \leq C(1+|x|)^{1-n}\) for \(1 \leq n \leq N-1\). Then, for \(N \geq 3\), there is finite constant \(C_{N}>0\) such that
\[
\left[a_{1}, \ldots, a_{N}\right]_{f} \leq \frac{C_{N}}{1+\max _{i}\left\{\left|a_{i}\right|\right\}} \quad \text { for all } a_{i} \in \mathbb{R} .
\]
Moreover, for all \(1 \leq n<N\) there is a finite constant \(C_{N}^{\prime}>0\) such that if, \(a_{i} \leq-\lambda \leq 0\) for all \(1 \leq i \leq n\) and \(a_{i} \geq \lambda \geq 0\) for all \(n+1 \leq i \leq N\), then
\[
\left[a_{1}, \ldots, a_{N}\right]_{f} \leq \frac{C_{N}^{\prime}}{(1+\lambda)^{N-2}} .
\]
Proof. We first prove (8.6). Using Feynman's formula
\[
\begin{aligned}
{\left[a_{1}, \ldots, a_{N}\right]_{f} } & =(N-1)!\int_{[0,1]^{N}}\left[\sum_{i=1}^{N} c_{i} a_{i}, \ldots, \sum_{i=1}^{N} c_{i} a_{i}\right]_{f} \delta\left(1-\sum_{i=1}^{N} c_{i}\right) \prod_{k=1}^{N} d c_{k} \\
& =\int_{[0,1]^{N}} f^{(N-1)}\left(\sum_{i=1}^{N} c_{i} a_{i}\right) \delta\left(1-\sum_{i=1}^{N} c_{i}\right) \prod_{k=1}^{N} d c_{k}
\end{aligned}
\]
we see that \(\left[a_{1}, \ldots, a_{N}\right]\) is uniformly bounded for \(N \geq 2\). Hence it suffices to consider the case \(\lambda \geq 1\). Similarly, a simple change of variables shows that
\[
\begin{aligned}
& {\left[a_{1}, \ldots, a_{N}\right]_{f}} \\
& =\int_{0}^{1} \int_{[0,1]^{N}} f^{(N-1)}\left(\gamma \sum_{i=1}^{n} c_{i} a_{i}+(1-\gamma) \sum_{i=n+1}^{N} c_{i} a_{i}\right) \\
& \quad \times \gamma^{n-1}(1-\gamma)^{N-n-1} \delta\left(1-\sum_{i=1}^{n} c_{i}\right) \delta\left(1-\sum_{i=n+1}^{N} c_{i}\right) \prod_{k=1}^{N} d c_{k} d \gamma
\end{aligned}
\]
and hence it is sufficient to consider the case \(a_{1}=\cdots=a_{n}=a\) and \(a_{n+1}=\cdots=\) \(a_{N}=b\). In this special case, we have
\[
[a, \ldots, a, b, \ldots, b]_{f}=\frac{1}{(n-1)!(m-1)!}\left(\frac{\partial}{\partial a}\right)^{n-1}\left(\frac{\partial}{\partial b}\right)^{m-1} \frac{f(a)-f(b)}{a-b},
\]
where \(m=N-n\). Note that \(a \leq-\lambda \leq-1\) and \(b \geq \lambda \geq 1\). The result now follows easily from our assumptions on \(f\).

Let \(\kappa=\max _{i}\left|a_{i}\right|\). To prove (8.5), we may again assume that \(\kappa \geq 1\). If \(\max _{i} a_{i}-\) \(\min _{i} a_{i} \leq \kappa / 2\), then either \(a_{i} \geq \kappa / 2\) for all \(i\) or \(a_{i} \leq-\kappa / 2\) for all \(i\), and the result follows from (8.7). If, on the other hand, \(\max _{i} a_{i}-\min _{i} a_{i} \geq \kappa / 2\), the result follows immediately from the definition (8.2), with \(\min _{i} a_{i}\) in place of \(a_{1}\) and \(\max _{i} a_{i}\) in place of \(a_{N}\), using the boundedness of the numerator. \(\square\)

What the lemma says is that \(\left[a_{1}, a_{2}, \ldots, a_{N}\right]_{f}\) decays at least as fast as the inverse of its largest argument. If all the arguments get large, but in opposite directions, than the decay is at least as fast as the \((N-2)\) th power of the inverse.

Let now \(f\) denote the function defined in (2.6). It is analytic in the strip \(|\operatorname{Im} z|<\) \(\pi\). This leads to the following contour integral representation.

Lemma 8. For \(R>0\), let \(\Gamma_{R}\) be the contour \(\left\{r-i \frac{\pi}{2 \beta}, r \in[-R, R]\right\} \cup\left\{-r+i \frac{\pi}{2 \beta}, r \in\right.\) \([-R, R]\}\). Then
\[
f\left(\beta H_{\Delta}\right)-f\left(\beta H_{0}\right)=\lim _{R \rightarrow \infty} \frac{1}{2 \pi i} \int_{\Gamma_{R}} f(\beta z)\left(\frac{1}{z-H_{\Delta}}-\frac{1}{z-H_{0}}\right) d z
\]
where the limit holds in the weak sense, i.e., for expectation values with functions in \(C_{0}^{\infty}\left(\mathbb{R}^{d}\right) \oplus C_{0}^{\infty}\left(\mathbb{R}^{d}\right)\).

Since \(f\) is unbounded, it is important to take the difference of the two operators \(f\left(\beta H_{\Delta}\right)\) and \(f\left(\beta H_{0}\right)\). The representation (8.10) would not hold for the individual terms alone. We shall write, for simplicity,
\[
f\left(\beta H_{\Delta}\right)-f\left(\beta H_{0}\right)=\frac{1}{2 \pi i} \int_{\Gamma} f(\beta z)\left(\frac{1}{z-H_{\Delta}}-\frac{1}{z-H_{0}}\right) d z
\]
where \(\Gamma\) is the contour \(z=r \pm i \frac{\pi}{2 \beta}, r \in \mathbb{R}\). This equality has to be understood as the weak limit (8.10).

Proof. For fixed \(\lambda \in \mathbb{R}\), we have
\[
\lim _{R \rightarrow \infty} \frac{1}{2 \pi i} \int_{\Gamma_{R}} f(\beta z) \frac{1}{z-\lambda} d z=f(\beta \lambda)-\frac{1}{2}
\]
and the limit is uniform on bounded sets in \(\lambda\). For functions \(\phi\) in the range of \(\theta\left(\lambda-\left|H_{\Delta}\right|\right)\) for some \(\lambda>0\), this implies that
\[
\lim _{R \rightarrow \infty} \frac{1}{2 \pi i} \int_{\Gamma_{R}} f(\beta z)\langle\phi|\left(z-H_{\Delta}\right)^{-1}|\phi\rangle d z=\langle\phi| f\left(\beta H_{\Delta}\right)-\frac{1}{2}|\phi\rangle
\]
Since the operators \(\int_{\Gamma_{R}} f(\beta z)\left(z-H_{\Delta}\right)^{-1} d z\) are bounded, in absolute value, by \(C\left(1+\left|H_{\Delta}\right|\right)\), uniformly in \(R\), the limit extends to all functions \(\phi\) in the form domain of \(1+\left|H_{\Delta}\right|\). The same argument applies with \(H_{0}\) in place of \(H_{\Delta}\). The form domains of \(1+\left|H_{\Delta}\right|\) and \(1+\left|H_{0}\right|\) are equal since \(\Delta\) is bounded, and contain \(C_{0}^{\infty}\left(\mathbb{R}^{d}\right) \oplus C_{0}^{\infty}\left(\mathbb{R}^{d}\right)\). This completes the proof. \(\square\)

The diagonal entries of the 2 × 2 matrix-valued operator \(f\left(\beta H_{\Delta}\right)-f\left(\beta H_{0}\right)\) are complex conjugates of each other. This follows from the unitary equivalence (5.3) and the fact that \(f(-z)=f(z)-z\). The unitary \(U\) in (5.3) interchanges the diagonal entries, hence the upper left entry of \(f\left(\beta H_{\Delta}\right)-f\left(\beta H_{0}\right)\) equals the lower right entry of
\[
\begin{aligned}
U f\left(\beta H_{\Delta}\right) U^{\dagger}-U f\left(\beta H_{0}\right) U^{\dagger} & =f\left(-\beta \bar{H}_{\Delta}\right)-f\left(-\beta \bar{H}_{0}\right) \\
& =f\left(\beta \bar{H}_{\Delta}\right)-f\left(\beta \bar{H}_{0}\right)-\beta\left(\bar{H}_{\Delta}-\bar{H}_{0}\right) \\
& =\overline{f\left(\beta H_{\Delta}\right)}-\overline{f\left(\beta H_{0}\right)}-\beta\left(\bar{H}_{\Delta}-\bar{H}_{0}\right) .
\end{aligned}
\]
Since the diagonal entries of \(H_{\Delta}-H_{0}\) are zero, this proves the claim. In particular, the diagonal entries of \(f\left(\beta H_{\Delta}\right)-f\left(\beta H_{0}\right)\) have the same trace, and hence it suffices to study the upper left diagonal entry, which we denote by \([\cdot]_{11}\).

Let \(k\) denote the operator
\[
k=(-i h \nabla+h A(x))^{2}-\mu-h^{2} W(x) .
\]
The resolvent identity and the fact that
\[
\delta:=H_{\Delta}-H_{0}=\left(\begin{array}{cc}
0 & \Delta \\
\bar{\Delta} & 0
\end{array}\right)
\]
is off-diagonal (as an operator-valued 2 × 2 matrix) implies that
\[
\left[\frac{1}{z-H_{\Delta}}-\frac{1}{z-H_{0}}\right]_{11}=I_{1}+I_{2}+I_{3}
\]
where
\[
\begin{gathered}
I_{1}=\frac{1}{z-k} \Delta \frac{1}{z+\bar{k}} \Delta^{\dagger} \frac{1}{z-k}, \\
I_{2}=\frac{1}{z-k} \Delta \frac{1}{z+\bar{k}} \Delta^{\dagger} \frac{1}{z-k} \Delta \frac{1}{z+\bar{k}} \Delta^{\dagger} \frac{1}{z-k},
\end{gathered}
\]
and
\[
I_{3}=\left[\frac{1}{z-H_{\Delta}}\right]_{11} \Delta \frac{1}{z+\bar{k}} \Delta^{\dagger} \frac{1}{z-k} \Delta \frac{1}{z+\bar{k}} \Delta^{\dagger} \frac{1}{z-k} \Delta \frac{1}{z+\bar{k}} \Delta^{\dagger} \frac{1}{z-k} .
\]
We shall first give a bound on the contribution of \(I_{3}\) to the integral in (8.11).
Lemma 9.
\[
\left\|\int_{\Gamma} f(\beta z) I_{3} d z\right\|_{1} \leq C h^{6-d}\|\psi\|_{H^{1}(\mathcal{C})}^{6}\|t\|_{6}^{6} .
\]

Proof. By the triangle inequality
\[
\left\|\int_{\Gamma} f(\beta z) I_{3} d z\right\|_{1} \leq \int_{\Gamma}|f(\beta z)|\left\|I_{3}\right\|_{1}|d z| .
\]
Using Hölder's inequality (3.9) and \(\left|z-H_{\Delta}\right| \geq \pi /(2 \beta)\) for \(z \in \Gamma\), we obtain the bound
\[
\left\|I_{3}\right\|_{1} \leq \frac{4 \beta}{\pi}\|\Delta\|_{6}^{6}\left\|(z-k)^{-1}\right\|_{\infty}^{3}\left\|(z+\bar{k})^{-1}\right\|_{\infty}^{3} .
\]
Moreover, since \(k \geq-\mu-h^{2}\|W\|_{\infty}\),
\[
\left\|(z-k)^{-1}\right\|_{\infty} \leq C \times\left\{\begin{array}{cl}
1 & \text { for } r \gg 1 \\
O\left(|r|^{-1}\right) & \text { for } r \ll-1
\end{array}\right.
\]
for \(z=r \pm i \pi /(2 \beta)\), and hence
\[
\left\|I_{3}\right\|_{1} \leq \frac{C}{1+|z|^{3}}\|\Delta\|_{6}^{6} .
\]
It is important to get a decay faster than \(|z|^{-2}\) since we are integrating against the function \(\left|\ln \left(1+e^{-\beta z}\right)\right|\) which grows linearly as \(z \rightarrow-\infty\). We conclude that
\[
\int_{\Gamma}|f(\beta z)|\left\|I_{3}\right\|_{1}|d z| \leq C\|\Delta\|_{6}^{6}
\]
We can further bound \(\|\Delta\|_{6} \leq(2 \pi)^{-d / 6}\|\psi\|_{6} h^{1-d / 6}\|t\|_{6}\), according to the triangle inequality and (3.11). Finally, \(\|\psi\|_{6} \leq C\|\psi\|_{H^{1}(\mathcal{C})}\) for \(d \leq 3\), by Sobolev's inequality for functions on the torus. This completes the proof. \(\square\)

We continue with the bound on \(I_{2}\). Recall the definition of the divided differences (8.1)-(8.2).

Lemma 10. The operator \(\int_{\Gamma} f(\beta z) I_{2} d z\) is locally trace class, and
\[
\begin{aligned}
& \left\lvert\, \frac{1}{2 \pi i} \operatorname{Tr} \int_{\Gamma} f(\beta z) I_{2} d z-\right. \\
& h^{4-d} \sum_{p_{1}, p_{2}, p_{3} \in(2 \pi \mathbb{Z})^{d}} \widehat{\psi}\left(p_{1}\right) \widehat{\psi}^{*}\left(p_{2}\right) \widehat{\psi}\left(p_{3}\right) \widehat{\psi}^{*}\left(-p_{1}-p_{2}-p_{3}\right) F\left(h p_{1}, h p_{2}, h p_{3}\right) \mid \\
& \leq C h^{5-d}\|t\|_{6}^{4}\|\psi\|_{H^{1}(\mathcal{C})}^{4}
\end{aligned}
\]
where the function \(F\) is given by
\[
\begin{aligned}
& F\left(p_{1}, p_{2}, p_{3}\right) \\
& =\beta^{4} \int_{\mathbb{R}^{d}} \prod_{i=1}^{4} \frac{t\left(q+\sum_{j=1}^{i-1} p_{i}\right)+t\left(q+\sum_{j=1}^{i} p_{j}\right)}{2}\left[a_{3}, a_{3}, a_{1},-a_{2},-a_{0}\right]_{f} \frac{d q}{(2 \pi)^{d}}
\end{aligned}
\]
and where we introduced the notation \(a_{i}=\beta\left(\left(q+\sum_{j=1}^{i} p_{i}\right)^{2}-\mu\right)\) and \(p_{4}:=-p_{1}-\) \(p_{2}-p_{3}\).

One can actually show that (8.27) holds with \(h^{6-d}\) in place of \(h^{5-d}\) in the error term. This requires substantially more effort, however, and hence we omit the proof for the sake of brevity.

Proof. The resolvent identity reads
\[
\frac{1}{z-k}=\frac{1}{z-k_{0}}+\frac{1}{z-k_{0}}\left(k-k_{0}\right) \frac{1}{z-k},
\]
where
\[
k_{0}=-h^{2} \nabla^{2}-\mu,
\]
and hence
\[
k-k_{0}=h^{2} W(x)+h^{2} A(x)^{2}-i h^{2} \nabla \cdot A(x)-i h^{2} A(x) \cdot \nabla .
\]
We apply this to the first factor in \(I_{2}\) in (8.19). Using again the Hölder inequality (3.9), we can bound
\[
\begin{aligned}
& \left\|\left(\frac{1}{z-k}-\frac{1}{z-k_{0}}\right) \Delta \frac{1}{z+\bar{k}} \Delta^{\dagger} \frac{1}{z-k} \Delta \frac{1}{z+\bar{k}} \Delta^{\dagger} \frac{1}{z-k}\right\|_{1} \\
& \leq\left\|\frac{1}{z-k_{0}}\left(k-k_{0}\right)\right\|_{\infty}\|\Delta\|_{6}^{4}\left\|(z-k)^{-1}\right\|_{\infty}^{3}\left\|(z+\bar{k})^{-1}\right\|_{6}^{2} .
\end{aligned}
\]

Using our assumptions on \(A\) and \(W\), it is easy to see that, for \(z=r \pm i \pi /(2 \beta)\),
\[
\left\|\frac{1}{z-k_{0}}\left(-i h^{2} \nabla A(x)-i h^{2} A(x) \nabla\right)\right\|_{\infty} \leq C h \times\left\{\begin{array}{cl}
\sqrt{1+|r|} & \text { for } r \gg 1 \\
\frac{1}{\sqrt{1+|r|}} & \text { for } r \ll-1
\end{array}\right.
\]
and also
\[
\left\|\frac{1}{z-k_{0}}\left(h^{2} W(x)+h^{2} A(x)^{2}\right)\right\|_{\infty} \leq C h^{2} \times\left\{\begin{array}{cl}
1 & \text { for } r \gg 1 \\
\frac{1}{1+|r|} & \text { for } r \ll-1 .
\end{array}\right.
\]
As in the proof of Lemma 9 we can use (8.24) to bound \(\left\|(z-k)^{-1}\right\|_{\infty}\). Moreover, it is not difficult to see that
\[
\left\|(z-k)^{-1}\right\|_{p} \leq C h^{-d / p} \times\left\{\begin{array}{cl}
r^{(d-2) /(2 p)} & \text { for } r \gg 1 \\
|r|^{-1+d /(2 p)} & \text { for } r \ll-1
\end{array}\right.
\]
for \(d / 2<p \leq \infty\), generalizing (8.24). This follows from noting that \(k\) can be replaced by \(k_{0}\) for a bound, since their spectrum agrees up to \(o(1)\). With \(k_{0}\) in place of \(k\), the result follows from evaluating the corresponding integral. In case \(k\) is replaced by \(-\bar{k}\), a similar bound holds, with the estimates for \(r \gg 1\) and \(r \ll-1\) interchanged.

For \(d=3\), we hence end up with a function that decays like \(|r|^{-10 / 3}\) for negative \(r\) and \(r^{-1}\) for positive \(r\). Since we integrate against a function that decays exponentially for positive \(r\) and increases linearly for negative \(r\), the remaining contour integral is finite. We conclude that (8.32), multiplied by \(f(\beta z)\) and integrated over \(\Gamma\), is bounded by \(C h^{1-d / 3}\|\Delta\|_{6}^{4}\). As in the proof of Lemma 9, we can bound \(\|\Delta\|_{6} \leq C\|\psi\|_{H^{1}(\mathcal{C})} h^{1-d / 6}\|t\|_{6}\). We have thus obtained a bound on the error made by replacing the first factor \((z-k)^{-1}\) in \(I_{2}\) by \(\left(z-k_{0}\right)^{-1}\).

In exactly the same way we proceed with the remaining factors \((z-k)^{-1}\) and \((z+\bar{k})^{-1}\) in \(I_{2}\). The only difference is that \(k\) might now be replaced by \(k_{0}\) in the factors we have already treated, but this does not affect the bounds. Also the number of + and - terms is different, but we still get a decay of at least \(|r|^{-7 / 3}\) for negative \(r\), which is sufficient for the contour integral to converge.

The final result is that
\[
\begin{aligned}
& \left\|\int_{\Gamma} f(\beta z)\left[I_{2}-\frac{1}{z-k_{0}} \Delta \frac{1}{z+k_{0}} \Delta^{\dagger} \frac{1}{z-k_{0}} \Delta \frac{1}{z+k_{0}} \Delta^{\dagger} \frac{1}{z-k_{0}}\right] d z\right\|_{1} \\
& \leq O\left(h^{5-d}\right)\|\psi\|_{H^{1}(\mathcal{C})}^{4} .
\end{aligned}
\]
Proceeding as above, one shows that the remaining term on the left side of (8.36) is trace class. An explicit computation of the trace per unit volume yields the desired result. \(\square\)

Let us now look at the behavior of \(F\left(p_{1}, p_{2}, p_{3}\right)\) for small arguments. We have
\[
[a, a, a,-a,-a]_{f}=\frac{1}{16 a} g_{1}(a)
\]
with \(g_{1}\) defined in (2.8). With \(a=\beta\left(q^{2}-\mu\right)\) we thus have
\[
F(0,0,0)=\frac{\beta^{3}}{16} \int_{\mathbb{R}^{d}} t(q)^{4} \frac{g_{1}\left(\beta\left(q^{2}-\mu\right)\right)}{q^{2}-\mu} \frac{d q}{(2 \pi)^{d}}
\]

Lemma 11. For some constant \(C\) depending on the \(L^{6}\) norm of \(t\) and its derivatives up to order four,
\[
\left|F\left(p_{1}, p_{2}, p_{3}\right)-F(0,0,0)\right| \leq C\left(p_{1}^{2}+p_{2}^{2}+p_{3}^{2}\right) .
\]
Proof. We will first show that \(F\) is bounded. Using Hölder's inequality, we can bound
\[
\left|F\left(p_{1}, p_{2}, p_{3}\right)\right| \leq \beta^{4} \prod_{i=1}^{4} \frac{S_{i}+S_{i+1}}{2}
\]
where \(S_{5}:=S_{1}\) and
\[
S_{i}^{4}=\int_{\mathbb{R}^{d}}\left|t\left(q+\sum_{j=1}^{i-1} p_{i}\right)\right|^{4}\left|\left[a_{3}, a_{3}, a_{1},-a_{2},-a_{0}\right]_{f}\right| \frac{d q}{(2 \pi)^{d}}
\]
for \(1 \leq i \leq 4\). The last factor in the integrand is bounded by a constant times \(\left(1+\beta\left(q+\sum_{j=1}^{i-1} p_{i}\right)^{2}\right)^{-1}\), for any \(1 \leq i \leq 4\), as the bound (8.5) from Lemma 7 shows. A further application of Hölder's inequality thus shows that \(S_{i}\) is bounded by \(\|t\|_{6}\).

It is thus sufficient to consider the case \(\left|p_{i}\right| \leq C\) for all \(i \in\{1,2,3\}\). We write
\[
t(q+p)=t(q)+p \cdot \nabla t(q)+\int_{0}^{1}(p \cdot \nabla)^{2} t(q+s p)(1-s) d s
\]
and also, using partial fractions (or, equivalently, (8.2)),
\[
\begin{aligned}
& {\left[\beta\left((q+p)^{2}-\mu\right), a, b, c, d\right]_{f}} \\
& =\left[\beta\left(q^{2}-\mu\right), a, b, c, d\right]_{f}+\beta\left(2 p \cdot q+p^{2}\right)\left[\beta\left((q+p)^{2}-\mu\right), \beta\left(q^{2}-\mu\right), a, b, c, d\right]_{f} .
\end{aligned}
\]
We expand all these factors to second order in \(p\) and, in particular, iterate (8.43) once more. Using the fact that the derivatives of \(t\) are in \(L^{6}\), as well as the decay bound (8.6) of Lemma 7 we can proceed as above, using Hölder's inequality, to arrive at the result. Note that all terms linear in \(p\) integrate to zero since \(t\) is reflection-symmetric. \(\square\)

We have
\[
\sum_{p_{1}, p_{2}, p_{3} \in(2 \pi \mathbb{Z})^{d}} \widehat{\psi}\left(p_{1}\right) \widehat{\psi}^{*}\left(p_{2}\right) \widehat{\psi}\left(p_{3}\right) \widehat{\psi}^{*}\left(-p_{1}-p_{2}-p_{3}\right)=\int_{\mathcal{C}}|\psi(x)|^{4} d x
\]
With the aid of the Schwarz inequality for the \(p_{1}\) sum and Sobolev's inequality, we can bound, similarly to (6.58)-(6.59),
\[
\sum_{p_{1}, p_{2}, p_{3} \in(2 \pi \mathbb{Z})^{d}} p_{1}^{2}\left|\widehat{\psi}^{*}\left(p_{1}\right) \widehat{\psi}^{*}\left(p_{2}\right) \widehat{\psi}\left(p_{3}\right) \widehat{\psi}\left(-p_{1}-p_{2}-p_{3}\right)\right| \leq C\|\psi\|_{H^{2}}\|\psi\|_{H^{1}}^{3} .
\]
Equal bounds hold with \(p_{1}^{2}\) replaced by \(p_{2}^{2}\) and \(p_{3}^{2}\), respectively. Hence we arrive at the result
\[
\begin{aligned}
& \left.\left.\left|\frac{1}{2 \pi i} \operatorname{Tr} \int_{\Gamma} f(\beta z) I_{2} d z-h^{4-d} F(0,0,0) \int_{\mathcal{C}}\right| \psi(x)\right|^{4} d x \right\rvert\, \\
& \leq C h^{5-d}\|\psi\|_{H^{1}(\mathcal{C})}^{4}+C h^{6-d}\|\psi\|_{H^{2}}\|\psi\|_{H^{1}}^{3}
\end{aligned}
\]
with \(F(0,0,0)\) given in (8.38). The term involving \(F(0,0,0)\) gives rise to the last term in (2.12).

We are left with examining the contribution of \(I_{1}\) to the integral in (8.11).
Lemma 12. The operator \(\int_{\Gamma} f(\beta z) I_{1} d z\) is locally trace class.
The proof of Lemma 12 is somewhat technical and will be given in the appendix.
Using the resolvent identity (8.29) we can write \(I_{1}=I_{1}^{a}+I_{1}^{b}+I_{1}^{c}+I_{1}^{d}\), where
\[
I_{1}^{a}=\frac{1}{z-k_{0}} \Delta \frac{1}{z+k_{0}} \Delta^{\dagger} \frac{1}{z-k_{0}}
\]
and
\[
\begin{aligned}
I_{1}^{b}= & \frac{1}{z-k_{0}}\left(k-k_{0}\right) \frac{1}{z-k_{0}} \Delta \frac{1}{z+k_{0}} \Delta^{\dagger} \frac{1}{z-k_{0}} \\
& +\frac{1}{z-k_{0}} \Delta \frac{1}{z+k_{0}}\left(k_{0}-\bar{k}\right) \frac{1}{z+k_{0}} \Delta^{\dagger} \frac{1}{z-k_{0}} \\
& +\frac{1}{z-k_{0}} \Delta \frac{1}{z+k_{0}} \Delta^{\dagger} \frac{1}{z-k_{0}}\left(k-k_{0}\right) \frac{1}{z-k_{0}} .
\end{aligned}
\]
The part \(I_{1}^{c}\) consists of 6 terms involving two \(\left(k_{0}-k\right)\) factors. Explicitly,
\[
\begin{aligned}
I_{1}^{c}= & \frac{1}{z-k_{0}}\left(k-k_{0}\right) \frac{1}{z-k_{0}}\left(k-k_{0}\right) \frac{1}{z-k_{0}} \Delta \frac{1}{z+k_{0}} \Delta^{\dagger} \frac{1}{z-k_{0}} \\
& +\frac{1}{z-k_{0}} \Delta \frac{1}{z+k_{0}}\left(k_{0}-\bar{k}\right) \frac{1}{z+k_{0}}\left(k_{0}-\bar{k}\right) \frac{1}{z+k_{0}} \Delta^{\dagger} \frac{1}{z-k_{0}} \\
& +\frac{1}{z-k_{0}} \Delta \frac{1}{z+k_{0}} \Delta^{\dagger} \frac{1}{z-k_{0}}\left(k-k_{0}\right) \frac{1}{z-k_{0}}\left(k-k_{0}\right) \frac{1}{z-k_{0}} \\
& +\frac{1}{z-k_{0}}\left(k-k_{0}\right) \frac{1}{z-k_{0}} \Delta \frac{1}{z+k_{0}}\left(k_{0}-\bar{k}\right) \frac{1}{z+k_{0}} \Delta^{\dagger} \frac{1}{z-k_{0}} \\
& +\frac{1}{z-k_{0}}\left(k-k_{0}\right) \frac{1}{z-k_{0}} \Delta \frac{1}{z+k_{0}} \Delta^{\dagger} \frac{1}{z-k_{0}}\left(k-k_{0}\right) \frac{1}{z-k_{0}} \\
& +\frac{1}{z-k_{0}} \Delta \frac{1}{z+k_{0}}\left(k_{0}-\bar{k}\right) \frac{1}{z+k_{0}} \Delta^{\dagger} \frac{1}{z-k_{0}}\left(k-k_{0}\right) \frac{1}{z-k_{0}} .
\end{aligned}
\]
Finally, \(I_{1}^{d}\) contains all the rest.

A straightforward computation of the trace and the contour integral shows that
\[
\frac{1}{2 \pi i} \operatorname{Tr} \int_{\Gamma} f(\beta z) I_{1}^{a} d z=h^{2-d} \sum_{p \in(2 \pi \mathbb{Z})^{d}}|\widehat{\psi}(p)|^{2} G(h p),
\]
where
\[
G\left(p_{1}\right)=\beta^{2} \int_{\mathbb{R}^{d}} \frac{\left(t\left(q+p_{1}\right)+t(q)\right)^{2}}{4}\left[a_{1}, a_{1},-a_{0}\right]_{f} \frac{d q}{(2 \pi)^{d}} .
\]
Here, we use the notation introduced in Lemma 10, Explicitly, \(G(p)\) equals
\[
-\frac{\beta}{4} \int_{\mathbb{R}^{d}} \frac{(t(q+p)+t(q))^{2}}{4} \frac{\tanh \left(\frac{1}{2} \beta\left((q+p)^{2}-\mu\right)\right)+\tanh \left(\frac{1}{2} \beta\left(q^{2}-\mu\right)\right)}{(q+p)^{2}+q^{2}-2 \mu} \frac{d q}{(2 \pi)^{d}} .
\]

Lemma 13. The function \(G\) in (8.49) is bounded, twice differentiable at zero, and
\[
\left|G(p)-G(0)-\frac{1}{2}(p \cdot \nabla)^{2} G(0)\right| \leq C|p|^{4}
\]
for some constant \(C\) depending only on \(\int_{\mathbb{R}^{d}} t(q)^{2}\left(1+q^{2}\right)^{-1} d q\) and the \(L^{6}\) norm of \(t\) and its derivatives up to order four.

When inserted into (8.48), the term \(C|p|^{4}\) thus yields an error of the order \(h^{6-d}\|\psi\|_{H^{2}}^{2}\).

Proof. It follows from (8.5) of Lemma 7 that
\[
\left|\left[a_{1}, a_{1},-a_{0}\right]_{f}\right| \leq \frac{C}{1+q^{2}+(p+q)^{2}},
\]
hence \(G\) is bounded by \(\int_{\mathbb{R}^{d}} t(q)^{2}\left(1+q^{2}\right)^{-1} d q\), which is finite by our assumption (2.4) on \(t\). To prove (8.51), it thus suffices to consider the case \(|p| \leq C\).

We expand \(t(q+p)\) up to fourth order in \(p\). Similarly, we write \(a_{1}=a_{0}+\beta\left(2 p_{1}\right.\). \(q+p_{1}^{2}\) ) and expand the brackets, using the resolvent identity. The decay of the resulting expression for large \(q\) is governed by (8.6). Using in addition that \(t\) is reflection symmetric and satisfies (2.3), the result follows in a straightforward way from Hölder's inequality. We omit the details. \(\square\)

Recall the definition of the \(g_{i}\) in (2.7)-(2.9). We have
\[
G(0)=-\frac{\beta^{2}}{4} \int_{\mathbb{R}^{d}} t(q)^{2} g_{0}\left(\beta\left(q^{2}-\mu\right)\right) \frac{d q}{(2 \pi)^{d}},
\]
which gives rise to the expression in (2.11). Using integration by parts,
\[
\begin{aligned}
(p \cdot \nabla)^{2} G(0)= & -\frac{\beta^{2}}{8} \int_{\mathbb{R}^{d}} t(q)\left[(p \cdot \nabla)^{2} t\right](q) g_{0}\left(\beta\left(q^{2}-\mu\right)\right) \frac{d q}{(2 \pi)^{d}} \\
& +\frac{\beta^{4}}{4} \int_{\mathbb{R}^{d}}(p \cdot q)^{2} t(q)^{2} g_{2}\left(\beta\left(q^{2}-\mu\right)\right) \frac{d q}{(2 \pi)^{d}} \\
& +\frac{\beta^{3} p^{2}}{8} \int_{\mathbb{R}^{d}} t(q)^{2} g_{1}\left(\beta\left(q^{2}-\mu\right)\right) \frac{d q}{(2 \pi)^{d}} .
\end{aligned}
\]

We proceed with \(I_{1}^{b}\) and insert (8.31). We treat successively the terms proportional to \(W\), to \(A^{2}\), and to \(A\). After doing the contour integration and evaluating the trace per unit volume, the six terms proportional to \(W\) are
\[
h^{4-d} \sum_{p_{1}, p_{2} \in(2 \pi \mathbb{Z})^{d}} \widehat{\psi}^{*}\left(p_{1}\right) \widehat{\psi}\left(p_{2}\right) \widehat{W}\left(-p_{1}-p_{2}\right) L\left(h p_{1}, h p_{2}\right),
\]
where
\[
L\left(p_{1}, p_{2}\right)=\beta^{3} \int_{\mathbb{R}^{d}} L\left(p_{1}, p_{2}, q\right) \frac{d q}{(2 \pi)^{d}}
\]
and
\[
\begin{aligned}
L\left(p_{1}, p_{2}, q\right)= & \frac{1}{4}\left(t(q)+t\left(q+p_{1}\right)\right)\left(t\left(q+p_{1}\right)+t\left(q+p_{1}+p_{2}\right)\right) \\
& \times\left(\left[a_{0}, a_{0}, a_{2},-a_{1}\right]_{f}+\left[a_{0}, a_{2}, a_{2},-a_{1}\right]_{f}+\left[a_{0}, a_{2},-a_{1},-a_{1}\right]_{f}\right) .
\end{aligned}
\]
Since
\[
[a, a, a,-a]_{f}=\frac{1}{8} g_{1}(a)
\]
we have
\[
L(0,0)=\frac{\beta^{3}}{4} \int_{\mathbb{R}^{d}} t(q)^{2} g_{1}\left(\beta\left(q^{2}-\mu\right)\right) \frac{d q}{(2 \pi)^{d}} .
\]
In the same way as in Lemma 13, one proves that
Lemma 14. The function \(L\) is bounded, with
\[
\left|L\left(p_{1}, p_{2}\right)-L(0,0)\right| \leq C\left(p_{1}^{2}+p_{2}^{2}\right)
\]
for some constant \(C>0\).
The contribution of this term is thus
\[
h^{4-d} L(0,0) \int_{\mathcal{C}} W(x)|\psi(x)|^{2} d x+O\left(h^{6-d}\right)\|\psi\|_{H^{2}}^{2}
\]
where we have used a simple Schwarz inequality to bound the error term, as well as the fact that \(W \in L^{2}(\mathcal{C})\) and that \(|\widehat{\psi}(p)| \leq C\|\psi\|_{H^{2}}\) for all \(p \in(2 \pi \mathbb{Z})^{d}\).

We obtain the same contribution with \(A(x)^{2}\) in place of \(W(x)\). The terms linear \(\operatorname{in} A\) are given by
\[
h^{3-d} \sum_{p_{1}, p_{2} \in(2 \pi \mathbb{Z})^{d}} \widehat{\psi}^{*}\left(p_{1}\right) \widehat{\psi}\left(p_{2}\right) \widehat{A}\left(-p_{1}-p_{2}\right) \cdot \int_{\mathbb{R}^{d}} L\left(h p_{1}, h p_{2}, q\right)\left(2 q+h p_{1}+h p_{2}\right) \frac{d q}{(2 \pi)^{d}} .
\]
For small \(h\), we have
\[
\int_{\mathbb{R}^{d}} L\left(h p_{1}, h p_{2}, q\right)\left(2 q+h p_{1}+h p_{2}\right) \frac{d q}{(2 \pi)^{d}}=h \mathbb{K}\left(p_{2}-p_{1}\right)+O\left(h^{2}\right),
\]
where \(\mathbb{K}\) is a symmetric \(d \times d\) matrix with entries
\[
\mathbb{K}_{i j}=\frac{1}{2} L(0,0) \delta_{i j}+\frac{\beta^{4}}{4} \int_{\mathbb{R}^{d}} t(q)^{2} q_{i} q_{j} g_{2}\left(\beta\left(q^{2}-\mu\right)\right) \frac{d q}{(2 \pi)^{d}} .
\]
Hence the leading term is
\[
h^{4-d} 2 \operatorname{Re} \int_{\mathcal{C}} \psi(x)^{*} A(x) \cdot \mathbb{K}(-i \nabla \psi(x)) d x
\]
The remainder can be bounded by
\[
C h^{5-d} \sum_{p_{1}, p_{2} \in(2 \pi \mathbb{Z})^{d}}\left|\widehat{\psi}^{*}\left(p_{1}\right) \widehat{\psi}\left(p_{2}\right) \widehat{A}\left(-p_{1}-p_{2}\right)\right|\left(p_{1}^{2}+p_{2}^{2}\right) \leq C h^{5-d}\|\psi\|_{H^{1}(\mathcal{C})}^{2}
\]
using that \(|\widehat{A}(p) \| p|\) is summable by assumption.

We proceed with \(I_{1}^{c}\). First, there is the contribution of the terms linear in \(A\) in both factors \(k-k_{0}\). These we have to calculate explicitly to leading order in \(h\), and then bound the remainder. They contribute
\[
h^{4-d} \frac{\beta^{4}}{2} \sum_{i, j=1}^{d} \int_{\mathcal{C}}|\psi(x)|^{2} A_{i}(x) A_{j}(x) d x \int_{\mathbb{R}^{d}} t(q)^{2} q_{i} q_{j} g_{2}\left(\beta\left(q^{2}-\mu\right)\right) \frac{d q}{(2 \pi)^{d}}
\]
plus terms of order \(O\left(h^{5-d}\right)\|\psi\|_{H^{1}}^{2}\) and higher. In combination, (8.61) for \(W\) and \(A^{2}\), (8.67) and (8.54) give all the terms in (2.12) except for the last, which came from \(F(0,0,0)\) in (8.38).

For the other terms, we use (8.33) and (8.34), and bound all expressions involving \(z\) with \(\infty\)-norms. We always get enough decay in either the positive or the negative \(z\)-direction. Only decay in one direction is needed, as \(z\) can be replaced by \(-z\), which follows from the fact that the resulting expressions are zero if \(f(\beta z)\) is replaced by \(f(\beta z)-f(-\beta z)=\beta z\). (Compare with the discussion at the end of the proof of Lemma 12 in the appendix.) The same is true for \(I_{1}^{d}\). We omit the details. The final result is then that
\[
\frac{1}{2 \pi i} \operatorname{Tr} \int_{\Gamma} f(\beta z)\left(I_{1}^{c}+I_{1}^{d}\right) d z=(8.67)+O\left(h^{5-d}\right)\|\psi\|_{H^{1}}^{2}
\]
This completes the proof of Theorem 2.

\section*{9. Proof of Theorem 3}

As in the proof of Theorem 2, we restrict out attention to the case \(d=3\), and leave the cases \(d=1\) and \(d=2\) to the reader.

Since the function
\[
\rho(z)=\frac{1}{1+e^{z}}
\]
is analytic in the strip \(|\operatorname{Im} z|<\pi\), we can write \(\alpha_{\Delta}\) with the aid of a contour integral representation as
\[
\alpha_{\Delta}=\frac{1}{2 \pi i} \int_{\Gamma} \rho(\beta z)\left[\frac{1}{z-H_{\Delta}}\right]_{12} d z
\]
where \(\Gamma\) is the contour \(\operatorname{Im} z= \pm \pi /(2 \beta)\), and \([\cdot]_{12}\) denotes the upper off-diagonal entry of an operator-valued \(2 \times 2\) matrix. The integral in (9.2) has to be suitably understood as a weak limit, similarly to (8.10).

Using the resolvent identity and the definitions of \(\Delta\) and \(\varphi\) in (2.1) and (2.15), respectively, we find that
\[
\alpha_{\Delta}=\frac{h}{2}(\psi(x) \varphi(-i h \nabla)+\varphi(-i h \nabla) \psi(x))+\sum_{j=1}^{3} \eta_{j},
\]
where
\[
\begin{aligned}
\eta_{1} & =\frac{h}{4 \pi i} \int_{\Gamma} \rho(\beta z)\left(\frac{1}{z-k_{0}}\left[\psi, k_{0}\right] \frac{t}{z^{2}-k_{0}^{2}}+\frac{t}{z^{2}-k_{0}^{2}}\left[\psi, k_{0}\right] \frac{1}{z+k_{0}}\right) d z \\
\eta_{2} & =\frac{1}{2 \pi i} \int_{\Gamma} \rho(\beta z) \frac{1}{z-k_{0}}\left(\left(k-k_{0}\right) \frac{1}{z-k} \Delta+\Delta \frac{1}{z+k_{0}}\left(k_{0}-\bar{k}\right)\right) \frac{1}{z+\bar{k}} d z
\end{aligned}
\]
and
\[
\eta_{3}=\frac{1}{2 \pi i} \int_{\Gamma} \rho(\beta z) \frac{1}{z-k} \Delta \frac{1}{z+\bar{k}} \Delta^{\dagger} \frac{1}{z-k} \Delta\left[\frac{1}{z-H_{\Delta}}\right]_{22} d z,
\]
with \(t\) being short for the operator \(t(-i h \nabla)\). In the following three lemmas we give bounds on these three operators.

Lemma 15.
\[
\left\|\eta_{1}\right\|_{H^{1}} \leq C h^{3-d / 2}\|\psi\|_{H^{2}(\mathcal{C})} .
\]
Proof. The \(H^{1}\) norm of \(\eta_{1}\) is given by
\[
\left\|\eta_{1}\right\|_{H^{1}}^{2}=h^{2-d} \sum_{p \in(2 \pi \mathbb{Z})^{d}}|\widehat{\psi}(p)|^{2} J(h p),
\]
where
\[
\begin{aligned}
J(p)=\frac{\beta^{4}}{4} \int_{\mathbb{R}^{d}} & \left((q+p)^{2}-q^{2}\right)^{2}\left(1+(q+p)^{2}\right) \\
& \times\left|t(q)\left[a_{0},-a_{0}, a_{1}\right]_{\rho}+t(p+q)\left[-a_{0}, a_{1},-a_{1}\right]_{\rho}\right|^{2} \frac{d q}{(2 \pi)^{d}} .
\end{aligned}
\]
Here, we use again the notation \([\cdot]_{\rho}\) for the divided differences (8.1)-(8.2), and \(a_{0}=\beta\left(q^{2}-\mu\right)\) and \(a_{1}=\beta\left((q+p)^{2}-\mu\right)\), as in the proof of Theorem 2. Since
\[
[a, a,-a]_{\rho}=-[a,-a,-a]_{\rho}=\frac{\rho(-a)-\rho(a)}{4 a^{2}}+\frac{\rho^{\prime}(a)}{2 a}=\frac{1+2 a e^{a}-e^{2 a}}{4 a^{2}\left(1+e^{a}\right)^{2}},
\]
the integrand in (9.9) vanishes like the fourth power of \(p\) for small \(p\). In fact, using Lemma 7 and our assumptions on the regularity of \(t\) it is easy to see that \(J(p) \leq C|p|^{4}\), which yields the desired bound. \(\square\)

We proceed with a bound on the \(H^{1}\) norm of \(\eta_{2}\).
Lemma 16.
\[
\left\|\eta_{2}\right\|_{H^{1}} \leq C h^{3-d / 2}\|\psi\|_{H^{1}(\mathcal{C})} .
\]
Proof. We split \(\eta_{2}\) into three parts, \(\eta_{2}^{a}, \eta_{2}^{b}\) and \(\eta_{2}^{c}\), where
\[
\begin{aligned}
\eta_{2}^{a}=-\frac{h^{2}}{2 \pi} \int_{\Gamma} \rho(\beta z) \frac{1}{z-k_{0}} & \left((\nabla \cdot A+A \cdot \nabla) \frac{1}{z-k_{0}} \Delta\right. \\
& \left.+\Delta \frac{1}{z+k_{0}}(\nabla \cdot A+A \cdot \nabla)\right) \frac{1}{z+k_{0}} d z
\end{aligned}
\]
\[
\begin{aligned}
\eta_{2}^{b}=\frac{h^{2}}{2 \pi i} \int_{\Gamma} \rho(\beta z) \frac{1}{z-k_{0}} & \left((-i \nabla \cdot A-i h A \cdot \nabla) \frac{1}{z-k_{0}}\left(k-k_{0}\right) \frac{1}{z-k} \Delta\right. \\
& +(-i \nabla \cdot A-i A \cdot \nabla) \frac{1}{z-k_{0}} \Delta \frac{1}{z+k_{0}}\left(k_{0}-\bar{k}\right) \\
& \left.+\Delta \frac{1}{z+k_{0}}(-i \nabla \cdot A-i A \cdot \nabla) \frac{1}{z+k_{0}}\left(k_{0}-\bar{k}\right)\right) \frac{1}{z+\bar{k}} d z
\end{aligned}
\]
and
\[
\eta_{2}^{c}=\frac{h^{2}}{2 \pi i} \int_{\Gamma} \rho(\beta z) \frac{1}{z-k_{0}}\left(\left(W+|A|^{2}\right) \frac{1}{z-k} \Delta-\Delta \frac{1}{z+k_{0}}\left(W+|A|^{2}\right)\right) \frac{1}{z+\bar{k}} .
\]

We start by considering the first term in \(\eta_{2}^{c}\). The square of the \(H^{1}\) norm of the integrand can be bounded by
\[
\begin{aligned}
\operatorname{Tr} & {\left[\frac{1-h^{2} \nabla^{2}}{\left|z-k_{0}\right|^{2}}\left(W+|A|^{2}\right) \frac{1}{z-k} \Delta \frac{1}{|z+\bar{k}|^{2}} \Delta^{\dagger} \frac{1}{\bar{z}-k}\left(W+|A|^{2}\right)\right] } \\
& \leq\|\Delta\|_{6}^{2}\left\|W+|A|^{2}\right\|_{\infty}^{2}\left\|\frac{1-h^{2} \nabla^{2}}{\left|z-k_{0}\right|^{2}}\right\|_{\infty}\left\|(z-k)^{-1}\right\|_{\infty}^{2}\left\|(z+\bar{k})^{-1}\right\|_{3}^{2} .
\end{aligned}
\]
The latter expression decays like \(|z|^{-3+(d-2) / 3}\) for negative \(\operatorname{Re} z\). Hence the resulting contour integral is finite, and we arrive at the bound \(C h^{2-d / 3}\|\Delta\|_{6} \leq\) \(C h^{3-d / 2}\|\psi\|_{H^{1}(\mathcal{C})}\) for the \(H^{1}\) norm.

For the second term in \(\eta_{2}^{c}\) we proceed similarly. It is important to first notice that
\[
\frac{1}{1+e^{\beta z}}=1-\frac{1}{1+e^{-\beta z}}
\]
however, and that the 1 does not contribute anything but integrates to zero. Proceeding as above, we conclude that
\[
\left\|\eta_{2}^{c}\right\|_{H^{1}}^{2} \leq C h^{6-d}\|\psi\|_{H^{1}(\mathcal{C})}^{2} .
\]
The \(H^{1}\) norm of \(\eta_{2}^{b}\) can be bounded in essentially the same way, and we omit the details. The result is that also
\[
\left\|\eta_{2}^{b}\right\|_{H^{1}}^{2} \leq C h^{6-d}\|\psi\|_{H^{1}(\mathcal{C})}^{2}
\]
holds
At first sight, the \(H^{1}\) norm of \(\eta_{2}^{a}\) appears to be of order \(h^{2-d / 2}\) instead of \(h^{3-d / 2}\). Note, however, that if we commute \(A(x)\) and \(\psi(x)\) to the left in both terms, the resulting integral is zero due to the antisymmetry (9.10). Hence \(\eta_{2}^{a}\) can be written as an integral over sums of various terms involving commutators of \(A(x)\) and \(\psi(x)\) with functions of \(-i \nabla\), and hence an additional factor of \(h\) is gained. In fact, the \(H^{1}\) norm of \(\eta_{2}^{a}\) can be written as
\[
\left\|\eta_{2}^{a}\right\|_{H^{1}}^{2}=h^{4-d} \sum_{p_{1}, p_{2}, p_{3} \in(2 \pi \mathbb{Z})^{d}} \widehat{\psi}\left(p_{1}\right) \widehat{\psi}^{*}\left(p_{2}\right) \widehat{A}\left(p_{3}\right) \cdot \mathbb{M}\left(h p_{1}, h p_{2}, h p_{3}\right) \widehat{A}\left(-p_{1}-p_{2}-p_{3}\right),
\]
where \(\mathbb{M}\) is a \(d \times d\) matrix-valued function which can easily be calculated explicitly. An analysis as in the proof of Lemma [15, using the antisymmetry (9.10), shows that
\[
\left\|\mathbb{M}\left(p_{1}, p_{2}, p_{3}\right)\right\| \leq C\left(p_{1}^{2}+p_{2}^{2}+p_{3}^{2}\right) .
\]
Under our assumption that \(|\widehat{A}(p)|(1+|p|)\) is summable, this implies the result
\[
\left\|\eta_{2}^{a}\right\|_{H^{1}} \leq C h^{3-d / 2}\|\psi\|_{H^{1}(\mathcal{C})} .
\] \(\square\)

Finally we bound the \(H^{1}\) norm of \(\eta_{3}\).
Lemma 17.
\[
\left\|\eta_{3}\right\|_{H^{1}} \leq C h^{3-d / 2}\|\psi\|_{H^{1}(\mathcal{C})}^{3} .
\]

Proof. Since \(H_{\Delta}\) is self-adjoint, \(\left[\left(z-H_{\Delta}\right)^{-1}\right]_{22}\) is bounded by \(2 \beta / \pi\) for \(z \in \Gamma\). Using Hölder's inequality, we can bound the square of the \(H^{1}\) norm of the integrand by
\[
\frac{4 \beta^{2}}{\pi^{2}}\|\Delta\|_{6}^{6}\left\|(z-k)^{-1}\right\|_{\infty}^{2}\left\|(z+k)^{-1}\right\|_{\infty}^{2}\left\|\sqrt{1-h^{2} \nabla^{2}}(z-k)^{-1}\right\|_{\infty}^{2} .
\]
This expression decays like \(|z|^{-3}\) for \(\operatorname{Re} z<0\), and like \(|z|^{-1}\) for \(\operatorname{Re} z>0\). Hence
\[
\left\|\eta_{3}\right\|_{H^{1}}^{2} \leq C\|\Delta\|_{6}^{6} \leq C h^{6-d}\|\psi\|_{H^{1}(\mathcal{C})}^{6} .
\] \(\square\)

This completes the proof of Theorem 3.

\section*{Appendix A. Proof of Lemma 12}

In this appendix, we shall give the proof that the operator
\[
B=\int_{\Gamma} f(\beta z) \frac{1}{z-k} \Delta \frac{1}{z+\bar{k}} \Delta^{\dagger} \frac{1}{z-k} d z
\]
is locally trace class. As in the proof of Theorem 2, we will focus our attention on the case \(d=3\). Using the resolvent identity, we split \(B\) into three parts, \(B=\sum_{i=1}^{3} B_{i}\), with
\[
\begin{gathered}
B_{1}=\int_{\Gamma} f(\beta z) \frac{1}{z-k_{0}} \Delta \frac{1}{z+\bar{k}} \Delta^{\dagger} \frac{1}{z-k_{0}} d z \\
B_{2}=\int_{\Gamma} f(\beta z) \frac{1}{z-k_{0}}\left(k-k_{0}\right) \frac{1}{z-k} \Delta \frac{1}{z+\bar{k}} \Delta^{\dagger} \frac{1}{z-k} d z
\end{gathered}
\]
and
\[
B_{3}=\int_{\Gamma} f(\beta z) \frac{1}{z-k_{0}} \Delta \frac{1}{z+\bar{k}} \Delta^{\dagger} \frac{1}{z-k}\left(k-k_{0}\right) \frac{1}{z-k_{0}} d z .
\]
We shall show that each individual piece is locally trace class.
We shall start with \(B_{2}\). Using Hölder's inequality, the trace norm of the integrand is bounded by \(|f(\beta z)|\) times
\[
\left\|\frac{1}{z-k_{0}}\left(k-k_{0}\right)\right\|_{\infty}\|\Delta\|_{6}^{2}\left\|(z-k)^{-1}\right\|_{p}\left\|\left(z-k_{0}\right)^{-1}\right\|_{p}\left\|(z+\bar{k})^{-1}\right\|_{q}
\]
with \(2 / p+1 / q=2 / 3\). We shall choose \(q^{-1}=2 / 3-\epsilon\) for some \(0<\epsilon<1 / 6\). The bounds (8.33)-(8.35) then imply that (A.5) increases as \(|z|^{1 / 2-\epsilon}\) for \(\operatorname{Re} z>0\), and decreases like \(|z|^{-13 / 6+\epsilon}\) for \(\operatorname{Re} z<0\). Since \(|f(\beta z)|\) decays exponentially for \(\operatorname{Re} z>0\) and increases linearly for \(\operatorname{Re} z<0\), the contour integral is absolutely convergent. This shows that \(B_{2}\) is locally trace class. In exactly the same way, one shows that also \(B_{3}\) is locally trace class.

For the remaining term \(B_{1}\) it is not possible to take the trace norm of the integrand and obtain a convergent integral. Hence we have to argue differently. We again use the resolvent identity to write
\[
\begin{aligned}
\frac{1}{z+\bar{k}}= & \frac{1}{z+k_{0}}+\frac{1}{z+k_{0}}\left(k_{0}-\bar{k}\right) \frac{1}{z+k_{0}}+\frac{1}{z+k_{0}}\left(k_{0}-\bar{k}\right) \frac{1}{z+k_{0}}\left(k_{0}-\bar{k}\right) \frac{1}{z+k_{0}} \\
& +\frac{1}{z+k_{0}}\left(k_{0}-\bar{k}\right) \frac{1}{z+k_{0}}\left(k_{0}-\bar{k}\right) \frac{1}{z+k_{0}}\left(k_{0}-\bar{k}\right) \frac{1}{z+\bar{k}}
\end{aligned}
\]
and, correspondingly, write \(B_{1}=B_{1}^{a}+B_{1}^{b}+B_{1}^{c}+B_{1}^{d}\).

We start with \(B_{1}^{a}\). Recall that \(\Delta\) is the sum of two terms,
\[
\Delta=-\frac{h}{2}(\psi(x) t(-i h \nabla)+t(-i h \nabla) \psi(x)) .
\]
By expanding \(\psi\) in a Fourier series, we can use the triangle inequality to bound
\[
\left\|B_{1}^{a}\right\|_{1} \leq \frac{h^{2}}{4} \sum_{p_{1}, p_{2} \in(2 \pi \mathbb{Z})^{d}}\left|\widehat{\psi}\left(p_{1}\right)\right|\left|\widehat{\psi}\left(p_{2}\right)\right|\left\|D_{p_{1}, p_{2}}\right\|_{1}
\]
where
\[
\begin{aligned}
D_{p_{1}, p_{2}}=\int_{\Gamma} & f(\beta z) e^{-i p_{1} \cdot x} \frac{1}{z-k_{0}}\left(e^{i p_{1} \cdot x} t(-i h \nabla)+t(-i h \nabla) e^{i p_{1} \cdot x}\right) \frac{1}{z+k_{0}} \\
& \times\left(t(-i h \nabla) e^{-i p_{2} \cdot x}+e^{-i p_{2} \cdot x} t(-i h \nabla)\right) \frac{1}{z-k_{0}} e^{i p_{2} \cdot x} d z
\end{aligned}
\]
Note that \(D_{p_{1}, p_{2}}\) is translation invariant. That is, \(D_{p_{1}, p_{2}}=D_{p_{1}, p_{2}}(-i h \nabla)\) is a multiplication operator in Fourier space, given by
\[
\begin{aligned}
D_{p_{1}, p_{2}}(q)= & \left(t(q)+t\left(q+h p_{1}\right)\right)\left(t(q)+t\left(q+h p_{2}\right)\right) \\
& \times\left[-\beta\left(q^{2}-\mu\right), \beta\left(\left(q+h p_{1}\right)^{2}-\mu\right), \beta\left(\left(q+h p_{2}\right)^{2}-\mu\right)\right]_{f} .
\end{aligned}
\]
Its local trace norm thus equals
\[
\left\|D_{p_{1}, p_{2}}\right\|_{1}=h^{-d} \int_{\mathbb{R}^{d}}\left|D_{p_{1}, p_{2}}(q)\right| \frac{d q}{(2 \pi)^{d}} .
\]
A simple Schwarz inequality and an application of (8.5) show that
\[
\left\|D_{p_{1}, p_{2}}\right\|_{1} \leq C h^{-d} \int_{\mathbb{R}^{d}} \frac{t(q)^{2}}{1+q^{2}} d q
\]
independently of \(p_{1}\) and \(p_{2}\). Finally, we can bound \(\sum_{p}|\widehat{\psi}(p)| \leq C\|\psi\|_{H^{2}}\) for \(d \leq 3\). We have thus shown that
\[
\left\|B_{1}^{a}\right\|_{1} \leq C h^{2-d}\|\psi\|_{H^{2}}^{2} \int_{\mathbb{R}^{d}} \frac{t(q)^{2}}{1+q^{2}} d q .
\]
This concludes the bound on the trace norm of \(B_{1}^{a}\).
The term \(B_{1}^{b}\) will be treated very similarly. Recall from (8.31) that \(k_{0}-\bar{k}\) is given by the sum of four terms. Let us first look at the two terms linear in \(A\). We expand both \(\psi\) and \(A\) in a Fourier series, and conclude that
\[
\left\|B_{1}^{b}\right\|_{1} \leq \frac{h^{3}}{4} \sum_{p_{1}, p_{2}, p_{3} \in(2 \pi \mathbb{Z})^{d}}\left|\widehat{\psi}\left(p_{1}\right)\right|\left|\widehat{\psi}\left(p_{2}\right)\right|\left|\widehat{A}\left(p_{3}\right)\right|\left\|G_{p_{1}, p_{2}, p_{3}}\right\|_{1}
\]
where \(G_{p_{1}, p_{2}, p_{3}}(-i h \nabla)\) is a multiplication operator in Fourier space, given by
\[
\begin{aligned}
& G_{p_{1}, p_{2}, p_{3}}(q)= \\
& \left(t(q)+t\left(q+h p_{1}\right)\right)\left(t\left(q-h p_{3}\right)+t\left(q+h p_{2}-h p_{3}\right)\right)\left(2 q-h p_{3}\right) \\
& \times\left[-\beta\left(q^{2}-\mu\right),-\beta\left(\left(q-h p_{3}\right)^{2}-\mu\right), \beta\left(\left(q+h p_{1}\right)^{2}-\mu\right), \beta\left(\left(q+h\left(p_{2}-p_{3}\right)\right)^{2}-\mu\right)\right]_{f} .
\end{aligned}
\]

To bound its trace norm, we can again use the bounds on the divided differences given in Lemma 7. We shall also need the following additional bound. From the definition (8.2) it follows that if \(f\) is Lipschitz continuous, then
\[
\left|\left[a_{1}, a_{2}, a_{3}, a_{4}\right]_{f}\right| \leq \frac{C}{\left|a_{1}-a_{4}\right|}\left(\frac{1}{\left|a_{1}-a_{3}\right|}+\frac{1}{\left|a_{2}-a_{4}\right|}\right) .
\]
If we apply this with \(a_{1} \leq a_{2} \leq 0 \leq a_{3} \leq a_{4}\), we obtain the upper bound \(C /\left(b_{1} b_{2}\right)\), where \(b_{1}\) and \(b_{2}\) are, respectively, the largest and second largest among the numbers \(\left\{\left|a_{1}\right|,\left|a_{2}\right|,\left|a_{3}\right|,\left|a_{4}\right|\right\}\). In combination with (8.5) one easily obtains the bound
\[
\begin{aligned}
& \left|\left[-\beta\left(q^{2}-\mu\right),-\beta\left(\left(q-h p_{3}\right)^{2}-\mu\right), \beta\left(\left(q+h p_{1}\right)^{2}-\mu\right), \beta\left(\left(q+h\left(p_{2}-p_{3}\right)\right)^{2}-\mu\right)\right]_{f}\right| \\
& \leq \frac{C}{1+q^{2}} \frac{1}{1+\max \left\{\left(q-h p_{3}\right)^{2},\left(q+h p_{1}\right)^{2},\left(q+h p_{2}-h p_{3}\right)^{2}\right\}} .
\end{aligned}
\]
A simple Schwarz inequality then shows that the trace norm of \(G_{p_{1}, p_{2}, p_{3}}\) is bounded by \(C\left(1+\left|p_{3}\right|\right)\) for some constant \(C\) independent of \(p_{1}, p_{2}\) and \(p_{3}\). Since both \(|\widehat{\psi}(p)|\) and \(|\widehat{A}(p)|(1+|p|)\) are summable, this shows that this part of \(B_{1}^{b}\) is locally trace class. The other part, where the term quadratic in \(A\) and the term with \(W\) in \(k_{0}-\bar{k}\) are taken into account, can be treated in the same way, using our assumption that \(|\widehat{W}(p)|\) is summable.

The same method can be used to show that \(B_{1}^{c}\) is locally trace class. One simply expands all multiplication operators in Fourier series, and then bounds the resulting translation invariant operator. We omit the details.

We are left with the term \(B_{1}^{d}\). We first note that since
\[
f(\beta z)=f(-\beta z)+\beta z
\]
we can replace \(f(\beta z)\) by \(f(-\beta z)\) in the integrand without changing the integral, since the expression with \(\beta z\) in place of \(f(\beta z)\) integrates to zero, as can be easily be seen from (8.4), for instance. We can bound the trace norm of the integrand with the aid of Hölder's inequality and (8.33)-(8.35) by a constant times \(|z|^{-13 / 6}\) for \(\operatorname{Re} z>0\), and \(|z|^{1 / 2}\) for \(\operatorname{Re} z<0\), respectively. Since we are integrating against a function that decays exponentially for negative \(\operatorname{Re} z\) and increases linearly for positive \(\operatorname{Re} z\), the integral is absolutely convergent. This proves that \(B_{1}^{d}\) is locally trace class.

Acknowledgments. Part of this work was carried out at the Erwin Schrödinger Institute for Mathematical Physics in Vienna, Austria, and the authors are grateful for the support and hospitality during their visit. R.S. would also like to thank the Departamento de Fisica at the Pontificia Universidad Católica de Chile for their hospitality. Financial support via U.S. NSF grants DMS-0800906 (C.H.) and PHY-0845292 (R.S.) and a grant from the Danish council for independent research (J.P.S.) is gratefully acknowledged.

\section*{References}
\begin{itemize}
\item[] [1] M. Abramowitz, I.A. Stegun, Handbook of mathematical functions, Dover (1964).
\item[] [2] J. Bardeen, L. Cooper, J. Schrieffer, Theory of Superconductivity, Phys. Rev. 108, 1175-1204 (1957).
\item[] [3] W.F. Donoghue, Monotone Matrix Functions and Analytic Continuation, Springer (1974).
\item[] [4] S. Fournais, B. Helffer, Spectral Methods in Surface Superconductivity, Birkhäuser (2010).
\end{itemize}
\begin{itemize}
\item[] [5] R.L. Frank, C. Hainzl, S. Naboko, R. Seiringer, The critical temperature for the BCS equation at weak coupling, J. Geom. Anal. 17, 559-568 (2007).
\item[] [6] P.G. de Gennes, Superconductivity of Metals and Alloys, Westview Press (1966).
\item[] [7] V.L. Ginzburg, L.D. Landau, On the theory of superconductivity, Zh. Eksp. Teor. Fiz. 20, 1064-1082 (1950).
\item[] [8] L.P. Gor'kov, Microscopic derivation of the Ginzburg-Landau equations in the theory of superconductivity, Zh. Eksp. Teor. Fiz. 36, 1918-1923 (1959); English translation Soviet Phys. JETP 9, 1364-1367 (1959).
\item[] [9] C. Hainzl, E. Hamza, R. Seiringer, J.P. Solovej, The BCS functional for general pair interactions, Commun. Math. Phys. 281, 349-367 (2008).
\item[] [10] C. Hainzl, M. Lewin, R. Seiringer, A nonlinear theory for relativistic electrons at positive temperature, Rev. Math. Phys. 20, 1283-1307 (2008).
\item[] [11] C. Hainzl, R. Seiringer, Critical temperature and energy gap in the BCS equation, Phys. Rev. B 77, 184517 (2008).
\item[] [12] C. Hainzl, R. Seiringer, The BCS critical temperature for potentials with negative scattering length. Lett. Math. Phys. 84, 99-107 (2008).
\item[] [13] C. Hainzl, R. Seiringer, Spectral properties of the BCS gap equation of superfluidity, in: Mathematical Results in Quantum Mechanics, proceedings of QMath10, Moeciu, Romania, September 10-15, 2007, World Scientific (2008).
\item[] [14] B. Helffer, D. Robert, Calcul fonctionnel par la transformation de Mellin et opérateurs admissibles, J. Funct. Anal. 53, 246-268 (1983).
\item[] [15] A.J. Leggett, Diatomic Molecules and Cooper Pairs, in: Modern trends in the theory of condensed matter, A. Pekalski, R. Przystawa, eds., Springer (1980).
\item[] [16] A.J. Leggett, Quantum Liquids, Oxford (2006).
\item[] [17] E.H. Lieb, M. Loss, Analysis, \(2^{\text {nd }}\) ed., Amer. Math. Soc. (2001).
\item[] [18] E.H. Lieb, R. Seiringer, The Stability of Matter in Quantum Mechanics, Cambridge (2010).
\item[] [19] M. Reed, B. Simon, Methods of Modern Mathematical Physics. IV. Analysis of Operators, Academic Press (1978).
\item[] [20] D. Robert, Autour de l'approximation semi-classique, Progress in Mathematics 68, Birkhäuser (1987).
\item[] [21] E. Sandier, S. Serfaty, Vortices in the Magnetic Ginzburg-Landau Model, Birkhäuser (2006).
\item[] [22] B. Simon, Trace ideals and their applications, \(2^{\text {nd }}\) ed., Amer. Math. Soc. (2005).
\item[] [23] W. Thirring, Quantum Mathematical Physics, \(2^{\text {nd }}\) ed., Springer (2002).
\end{itemize}
(Rupert L. Frank) Department of Mathematics, Princeton University, Princeton, NJ 08544, USA
E-mail address: rlfrank@math.princeton.edu
(Christian Hainzl) Mathematisches Institut, Universität Tübingen, Auf der Morgenstelle 10, 72076 Tübingen, Germany
E-mail address: christian.hainzl@uni-tuebingen.de
(Robert Seiringer) Department of Mathematics and Statistics, McGill University, 805
Sherbrooke Street West, Montreal, qC H3A 2K6, Canada
E-mail address: rseiring@math.mcgill.ca
(Jan Philip Solovej) Department of Mathematics, University of Copenhagen, Universitetsparken 5, DK-2100 Copenhagen, Denmark
E-mail address: solovej@math.ku.dk