\footnotetext{
\({ }^{1}\) At this point we could also choose \(N\) to be \(\frac{1}{2 \pi} \nu_{\varepsilon}^{\prime}\left(\Omega_{\varepsilon}^{\prime}\right)\) i.e. the total degree of \(u_{\varepsilon}\). Then the term in factor of \(c_{\varepsilon, N}\) in (6.18) is 0, and we still have (6.19). We may then proceed with an unchanged proof of the lower bound with that \(N\). Alternatively, we may analyse further the positive term \(c_{\varepsilon, N} \int_{\Omega_{\varepsilon}^{\prime}}\left(d \nu_{\varepsilon}^{\prime}-m_{\varepsilon} \mathbf{1}_{\omega_{\varepsilon}^{\prime}}\right)\) that has been discarded.
}
and the same bound is true for \(\left(g_{\varepsilon}^{\prime}\right)_{0}^{+}\left(\widehat{\Omega_{\varepsilon}^{\prime} \backslash \omega_{\varepsilon}^{\prime}} \cap\{\xi>1 / 2\}\right)\), using (6.4). We have thus obtained that the negative terms in the right-hand side of (6.22) can be absorbed (since \(\|\nabla \xi\|_{\infty} \leq C \ell_{\varepsilon}=o(1)\) ) in the positive terms of (6.21) and (6.23). There remains to absorb the negative term of the right-hand side of (6.23).
Moreover for any \(n>0\) and letting \(A_{n}=\{\xi>1-1 / n\}\) we have if \(\varepsilon\) is small enough that \(\widehat{A_{n}^{c}} \subset A_{2 n}^{c}\) and \(C /|\log \varepsilon|<1 / 4 n\). Thus, splitting into \(A_{n}\) and \(A_{n}^{c}\), and using the fact that \(\left(g_{\varepsilon}^{\prime}\right)_{0}^{-} \leq C\) and (6.4) we have
\[
\int_{\Omega_{\varepsilon}^{\prime} \backslash \tilde{\omega}_{\varepsilon}} \xi d\left(g_{\varepsilon}^{\prime}\right)_{0}^{-} \leq \frac{C}{|\log \varepsilon|} e_{\varepsilon}^{\prime}\left(A_{2 n}^{c}\right)+\left(g_{\varepsilon}^{\prime}\right)_{0}^{-}\left(A_{n} \backslash \tilde{\omega}_{\varepsilon}\right) \leq \frac{1}{2} \int(1-\xi) e_{\varepsilon}^{\prime}+C\left|A_{n} \backslash \tilde{\omega}_{\varepsilon}\right| .
\]
Using the fact that \(\|\nabla \xi\|_{\infty}=o(1)\), and the fact that \(\left(g_{\varepsilon}^{\prime}\right)_{1} \geq 0\) outside \(\omega_{\varepsilon}^{\prime}\) and is bounded below by \(-C\) in \(\omega_{\varepsilon}^{\prime} \backslash \tilde{\omega}_{\varepsilon}^{\prime}\) we deduce from (6.21)-(6.26) that for any \(n>0\)
\[
F_{\varepsilon}^{\prime}\left(u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}\right) \geq\left(g_{\varepsilon}^{\prime}\right)_{0}\left(\tilde{\omega}_{\varepsilon}^{\prime}\right)+\left(g_{\varepsilon}^{\prime}\right)_{1}\left(\tilde{\omega}_{\varepsilon}^{\prime}\right)-C\left|A_{n} \backslash \tilde{\omega}_{\varepsilon}\right|+o(|\log \varepsilon|) .
\]
Then (6.11) follows by dividing by \(\left|\omega_{\varepsilon}^{\prime}\right|\) and taking the limit first as \(\varepsilon \rightarrow 0\) and then as \(n \rightarrow+\infty\), noting that from (5.15), (5.3), (1.36), we have
\[
A_{n} \backslash \tilde{\omega}_{\varepsilon}=\left\{x \in \omega_{\varepsilon}^{\prime} \mid d\left(x, \omega_{\varepsilon}^{\prime c}\right)<2\right\} \cup\left\{x \in \omega_{\varepsilon}^{\prime} \left\lvert\, m_{\varepsilon, N}<\frac{h_{\varepsilon, N}\left(\ell_{\varepsilon} x\right)}{h_{\mathrm{ex}}}<m_{\varepsilon, N}+\frac{\left|\log \varepsilon^{\prime}\right|}{2 n}\right.\right\}
\]
and thus - using Lemma 5.6, (5.21) - that \(\limsup _{\varepsilon \rightarrow 0} \frac{\left|A_{n}\right| \tilde{\omega}_{\varepsilon} \mid}{|\log \varepsilon|}\) tends to 0 as \(n \rightarrow+\infty\).
3. For notational simplicity, we assume \(x_{\varepsilon}^{\prime}=0\). Since \(\left(g_{\varepsilon}^{\prime}\right)_{1}\) is bounded below, \(\int_{\mathbf{U}_{R}} g_{\varepsilon}^{\prime}\) being bounded above independently of \(\varepsilon\) for any \(R>0\) implies that the same is true for \(\int_{\mathbf{U}_{R}}\left(g_{\varepsilon}^{\prime}\right)_{0}\) hence (6.7) is satisfied and from item 7 in Theorem 6 we deduce the convergence of the currents (locally weak \(L^{p}\) ), vorticities \(\left(W_{\text {loc }}^{-1, p}\right)\) and fields (weak \(L_{\text {loc }}^{2}\) ) to \(j, \nu\) and \(h\) satisfying curl \(j=\nu-h\). Since we assume (1.47) we have \(\operatorname{div} j\left(u_{\varepsilon}, A_{\varepsilon}\right)=0\). But a direct computation (see Lemma 5.9) gives \(\operatorname{div} j_{1, \varepsilon}=\operatorname{div} j\left(u_{\varepsilon}, A_{\varepsilon}\right)+\operatorname{div}((1-\) \(\left.\left.\left|u_{\varepsilon}\right|^{2}\right) \nabla^{\perp} h_{\varepsilon, N}\right)=0\) in \(\omega_{\varepsilon, N}\) since \(\nabla h_{\varepsilon, N}=0\) in \(\omega_{\varepsilon, N}\). At the blown-up scale this means that when \(d\left(0,\left(\omega_{\varepsilon}^{\prime}\right)^{c}\right) \rightarrow+\infty\), we have for any \(R>0\) and \(\varepsilon\) small enough div \(j_{\varepsilon}^{\prime}=0\) in \(B_{R}\). We deduce that div \(j_{\varepsilon}^{\prime} \rightarrow 0\) strongly in \(W_{\text {loc }}^{-1, p}\left(\mathbb{R}^{2}\right)\) and thus div \(j=0\). Since \(\operatorname{curl} j_{\varepsilon}^{\prime}=\mu_{\varepsilon}^{\prime}+\operatorname{curl} A_{\varepsilon}^{\prime}\) we also have that \(\operatorname{curl} j_{\varepsilon}^{\prime}\) is compact in \(W_{\operatorname{loc}}^{-1, p}\left(\mathbb{R}^{2}\right)\) for \(p<2\). It follows that \(j_{\varepsilon}^{\prime}\) is compact in \(L_{\text {loc }}^{p}\) and the convergence of \(j_{\varepsilon}^{\prime}\) is strong.
Moreover we have
\[
\limsup _{\varepsilon \rightarrow 0} f_{\mathbf{U}_{R}}\left(\frac{1}{\ell_{\varepsilon}^{2}}\left(\operatorname{curl} A_{\varepsilon}^{\prime}-m_{\varepsilon} \mathbf{1}_{\omega_{\varepsilon}^{\prime}}\right)^{2}-\frac{1}{2}\left(\operatorname{curl} A_{\varepsilon}^{\prime}\right)^{2}\right)<+\infty
\]
for every \(R>0\), from which we easily deduce that the limit \(h\) of \{curl \(\left.A_{\varepsilon}^{\prime}\right\}_{\varepsilon}\) is equal to \(m_{\lambda}\), where \(\lambda \in\left[\lambda_{\Omega},+\infty\right]\) is the limit of \(h_{\mathrm{ex}} /|\log \varepsilon|\). Indeed under the hypothesis \(d\left(0,\left(\omega_{\varepsilon}^{\prime}\right)^{c}\right) \rightarrow+\infty\), we have \(m_{\varepsilon} \mathbf{1}_{\omega_{\varepsilon}^{\prime}}\left(x_{\varepsilon}^{\prime}+\cdot\right) \rightarrow m_{\lambda}\) locally from (5.12). We thus have \(\operatorname{curl} j=\nu-m_{\lambda}\).
4. Again we assume \(x_{\varepsilon}^{\prime}=0\). The hypothesis that \(\limsup _{\varepsilon \rightarrow 0} f_{\mathbf{U}_{R}} g_{\varepsilon}^{\prime}\) is bounded above independently of \(R\) implies as above that the same is true for \(\lim \sup _{\varepsilon \rightarrow 0} f_{\mathbf{U}_{R}}\left(g_{\varepsilon}^{\prime}\right)_{0}\).

Then item 8 of Theorem 6 applies and we obtain (6.8), hence (6.15), and from (6.9) we get
\[
\liminf _{\varepsilon \rightarrow 0} \int \frac{\chi_{\mathbf{U}_{R}}}{\left|\mathbf{U}_{R}\right|} d\left(g_{\varepsilon}^{\prime}\right)_{0} \geq \frac{W\left(j, \chi_{\mathbf{U}_{R}}\right)}{\left|\mathbf{U}_{R}\right|}+\frac{1}{2} \int_{\mathbf{U}_{R}} m_{\lambda}^{2}+\frac{\gamma}{2 \pi} \int_{\mathbf{U}_{R}} m_{\lambda}+o_{R}(1),
\]
where \(\lim _{R \rightarrow+\infty} o_{R}(1)=0\). On the other hand (6.27) implies that curl \(A_{\varepsilon}^{\prime} \rightarrow m_{\lambda}\) locally strongly in \(L^{2}\), hence
\[
\liminf _{\varepsilon \rightarrow 0} \int \frac{\chi \mathbf{U}_{R}}{\left|\mathbf{U}_{R}\right|} d\left(g_{\varepsilon}^{\prime}\right)_{1} \geq-\frac{1}{2} m_{\lambda}^{2}
\]
Together with (6.28), this proves (6.16).
To prove that \(j \in \mathcal{A}_{m_{\lambda}}\) we integrate \(\operatorname{curl} j=\nu-m_{\lambda}\) over \(B_{R+t}\) and \(B_{R-t}\) to obtain
\[
\pi m_{\lambda}(R-t)^{2}+\int_{\partial B_{R-t}} j \cdot \tau=\nu\left(B_{R-t}\right) \leq \nu\left(B_{R}\right) \leq \nu\left(B_{R+t}\right)=\pi m_{\lambda}(R+t)^{2}+\int_{\partial B_{R+t}} j \cdot \tau .
\]
Then, a mean-value argument and (6.15), with \(p=1\), allow to deduce the existence of \(t \in[0, \sqrt{R}]\) such that
\[
\int_{\partial B_{R-t} \cup \partial B_{R-t}}|j| \leq C R^{3 / 2}
\]
and we deduce that \(\nu\left(B_{R}\right) \sim \pi m_{\lambda} R^{2}\) as \(R \rightarrow+\infty\), and so \(j \in \mathcal{A}_{m_{\lambda}}\). \(\square\)

It remains to prove item 2 in all generality using Theorem 6.
Proof of item 2 in Proposition 6.1 in the general case. Recall that from its definition (5.15), \(\zeta_{\varepsilon}^{\prime}\) achieves its maximum \(\frac{1}{2}\left|\log \varepsilon^{\prime}\right|\) on \(\omega_{\varepsilon}^{\prime}\), and is equal to \(c_{\varepsilon, N}\) on \(\partial \Omega_{\varepsilon}^{\prime}\). Thus
\[
\xi=2 \frac{\zeta_{\varepsilon}^{\prime}}{\left|\log \varepsilon^{\prime}\right|}
\]
achieves its maximum 1 on \(\omega_{\varepsilon}^{\prime}\) and its minimum \(c_{\varepsilon, N} /\left|\log \varepsilon^{\prime}\right|\), which from (5.12) is \(o(1)\), on \(\partial \Omega_{\varepsilon}^{\prime}\).

We let
\[
E_{1}=\left\{x \in \Omega_{\varepsilon}^{\prime}, \xi>1-\delta\right\}, \quad E_{2}=\left\{x \in \Omega_{\varepsilon}^{\prime}, \xi>1-2 \delta\right\},
\]
and recall that
\[
\tilde{\omega}_{\varepsilon}^{\prime}=\left\{x \in \omega_{\varepsilon}^{\prime}, \operatorname{dist}\left(x,\left(\omega_{\varepsilon}^{\prime}\right)^{c}\right) \geq 2\right\} .
\]

We will need the following lemma.
Lemma 6.2. For any \(M>0\) and \(\varepsilon\) small enough there exist \(\delta>0\) such that
\[
\delta>\frac{M}{\left|\log \varepsilon^{\prime}\right|}, \quad \widehat{E}_{1} \subset E_{2}, \quad\left|\tilde{\omega}_{\varepsilon}^{\prime}\right|>M\left|\widehat{E}_{2} \backslash \tilde{\omega}_{\varepsilon}^{\prime}\right| .
\]

Proof. First we treat the case where \(h_{\mathrm{ex}} /|\log \varepsilon| \rightarrow \lambda \in\left(\lambda_{\Omega},+\infty\right]\). In this case, using (5.21) in Proposition 5.6 we find
\[
\lim _{\delta \rightarrow 0} \frac{\left|\left\{1-2 \delta h_{\mathrm{ex}} /\left|\log \varepsilon^{\prime}\right|<\xi<1\right\}\right|}{\left|\omega_{\varepsilon}^{\prime}\right|}=0,
\]
uniformly with respect to \(\varepsilon \leq \varepsilon_{0}\), if \(\varepsilon_{0}\) is small enough. Since \(h_{\mathrm{ex}} /\left|\log \varepsilon^{\prime}\right|\) has the same limit as \(h_{\mathrm{ex}} /|\log \varepsilon|\), it is bounded away from 0 as \(\varepsilon \rightarrow 0\). We deduce easily that \(\delta\) may be chosen small enough so that
\[
\frac{\left|\left\{1-3 \delta h_{\mathrm{ex}} /\left|\log \varepsilon^{\prime}\right|<\xi<1\right\}\right|}{\left|\omega_{\varepsilon}^{\prime}\right|} \leq \frac{2}{M},
\]
for any \(\varepsilon \leq \varepsilon_{0}\).
Then we note, since from (5.15) we have \(|\nabla \xi| \leq\left|\log \varepsilon^{\prime}\right|^{-\frac{1}{2}}\), that \(\widehat{E}_{1} \subset E_{2}\) holds for \(\varepsilon\) small enough, as well as \(\widehat{E}_{2} \subset\left\{1-3 \delta h_{\mathrm{ex}} /\left|\log \varepsilon^{\prime}\right|<\xi\right\}\). It follows, in view of (6.30) and since \(\omega_{\varepsilon}^{\prime}=\{\xi=1\}\), that for \(\varepsilon\) small enough
\[
\frac{\left|\widehat{E}_{2} \backslash \omega_{\varepsilon}^{\prime}\right|}{\left|\omega_{\varepsilon}^{\prime}\right|} \leq \frac{2}{M} .
\]
To conclude we note that \(\left|\omega_{\varepsilon}^{\prime}\right| \tilde{\omega}_{\varepsilon}^{\prime}\left|\leq\left|\left\{d\left(x, \partial \omega_{\varepsilon}^{\prime}\right) \leq 2 \ell_{\varepsilon}\right\}\right|=o\left(\left|\omega_{\varepsilon}^{\prime}\right|\right)\right.\), where we have used (5.21) and scaled. Thus if \(\varepsilon\) is small enough and using (6.31) we find \(\left|\tilde{\omega}_{\varepsilon}^{\prime}\right|>M\left|\widehat{E}_{2} \backslash \tilde{\omega}_{\varepsilon}^{\prime}\right|\).

If \(h_{\mathrm{ex}} /|\log \varepsilon| \rightarrow+\infty\) then we choose \(\delta=1 / 2\). As above, \(\|\nabla \xi\|_{\infty} \rightarrow 0\) implies that \(\widehat{E}_{1} \subset E_{2}\) for \(\varepsilon\) small enough, and of course \(\delta>M /\left|\log \varepsilon^{\prime}\right|\) is satisfied for \(\varepsilon\) small enough depending on \(M\). Moreover (5.19) implies that \(d\left(\omega_{\varepsilon}, \Omega^{c}\right) \rightarrow 0\) as \(\varepsilon \rightarrow 0\), and \(d\left(\tilde{\omega}_{\varepsilon},\left(\omega_{\varepsilon}\right)^{c}\right)=2 \ell_{\varepsilon} \rightarrow 0\) as well. Therefore \(\left|\Omega \backslash \tilde{\omega}_{\varepsilon}\right|=o\left(\left|\tilde{\omega}_{\varepsilon}\right|\right)\) and after scaling \(\left|\Omega_{\varepsilon}^{\prime} \backslash \tilde{\omega}_{\varepsilon}^{\prime}\right|=o\left(\left|\tilde{\omega}_{\varepsilon}^{\prime}\right|\right)\), and in particular \(\left|\widehat{E}_{2}\right| \tilde{\omega}_{\varepsilon}^{\prime} \mid=o\left(\left|\tilde{\omega}_{\varepsilon}^{\prime}\right|\right)\).

If \(h_{\mathrm{ex}} /|\log \varepsilon| \rightarrow \lambda_{\Omega}\), we choose \(\delta=c L_{\varepsilon}^{2}\) with \(c>0\) independent of \(\varepsilon\) to be chosen small enough depending on \(M\). From (5.22) applied with \(M=\frac{c}{2 \lambda_{\Omega}}\) and \(\delta=\frac{\eta}{2 \lambda_{\Omega}}\), and rewritten in terms of
\[
\xi(x)=1-2 \frac{h_{\varepsilon, N}\left(\ell_{\varepsilon} x\right)-\min _{\Omega} h_{\varepsilon, N}}{\left|\log \varepsilon^{\prime}\right|}
\]
we deduce that
\[
1-\xi(x) \leq c L_{\varepsilon}^{2} \frac{h_{\mathrm{ex}}}{\lambda_{\Omega}\left|\log \varepsilon^{\prime}\right|} \Longrightarrow U_{Q}\left(\frac{\ell_{\varepsilon} x-x_{0}}{L_{\varepsilon}}\right) \leq \frac{c+\eta}{2 \lambda_{\Omega}} .
\]
Therefore, since \(\delta=c L_{\varepsilon}^{2}\) and \(\lambda_{\Omega}=\lim _{\varepsilon} h_{\mathrm{ex}} /\left|\log \varepsilon^{\prime}\right|\), for any \(\eta>0\) and if \(\varepsilon\) is small enough then
\[
1-\xi(x) \leq 2 \delta \Longrightarrow U_{Q}\left(\frac{\ell_{\varepsilon} x-x_{0}}{L_{\varepsilon}}\right) \leq \frac{c+\eta}{2 \lambda_{\Omega}} .
\]
Since \(\ell_{\varepsilon} / L_{\varepsilon} \rightarrow 0\) from Proposition 5.6 this in turn implies that if \(\varepsilon\) is small enough and \(|y|<1\) then
\[
U_{Q}\left(\frac{\ell_{\varepsilon} x-x_{0}}{L_{\varepsilon}}+\frac{\ell_{\varepsilon}}{L_{\varepsilon}} y\right)<\frac{c+2 \eta}{2 \lambda_{\Omega}} .
\]
Using (5.22) again, this implies that \(\xi(x+y)>1-2(c+3 \eta) L_{\varepsilon}^{2}\). Choosing \(\eta=c / 6\) we have proven that \(\widehat{E_{2}} \subset\{\xi>1-3 \delta\}\) if \(\varepsilon\) is small enough. Similarly, we may prove that \(\widehat{E_{2}^{c}} \subset\{\xi<1-\delta\}=E_{1}^{c}\). We further deduce that, as \(\varepsilon \rightarrow 0\),
\[
\left|\widehat{E_{2}}\right|<\left(\frac{L_{\varepsilon}}{\ell_{\varepsilon}}\right)^{2}\left|\left\{U_{Q}<\frac{c}{2 \lambda_{\Omega}}\right\}\right|+o\left(\frac{L_{m}}{\ell_{\varepsilon}}\right)^{2} .
\]

Moreover from item 4 in Proposition 5.6 we have \(|\tilde{\omega}| \sim\left(\frac{L_{m}}{\ell_{\varepsilon}}\right)^{2}\). With (6.32), and since \(\left|\left\{U_{Q}<\frac{2 c}{\lambda_{\Omega}}\right\}\right| \rightarrow\left|E_{Q}\right|=1\) as \(c \rightarrow 0\), and \(\tilde{\omega} \subset \widehat{E_{2}}\), we deduce that \(\left|\widehat{E_{2}}\right| \tilde{\omega}|/|\tilde{\omega}|\) can be made arbitrarily small by choosing \(c\), and then \(\varepsilon\), small enough. This proves (6.29) and the lemma. \(\square\)

Returning to our proof, we start from (6.20), and we bound from below
\[
\int_{\Omega_{\varepsilon}^{\prime}} e_{\varepsilon}^{\prime}-\zeta_{\varepsilon}^{\prime} d \nu_{\varepsilon}^{\prime}
\]
Let \(C_{0}\) be the constant in (6.6) i.e. such that for any set \(E \subset \Omega_{\varepsilon}^{\prime}\)
\[
\left|\nu_{\varepsilon}\right|(E) \leq \frac{C_{0}}{|\log \varepsilon|} e_{\varepsilon}(\widehat{E})
\]
and assume that \(C_{0}>2\).
For notational simplicity we now write \(\Omega, e, \nu, g, \Omega, \tilde{\omega}_{\varepsilon}, \zeta\) instead of \(\Omega_{\varepsilon}^{\prime}, e_{\varepsilon}^{\prime}, \nu_{\varepsilon}^{\prime},\left(g_{\varepsilon}^{\prime}\right)_{0}, \omega_{\varepsilon}^{\prime}\), \(\tilde{\omega}_{\varepsilon}^{\prime}, \zeta_{\varepsilon}^{\prime}\) and we let \(f=e-\frac{1}{2}\left|\log \varepsilon^{\prime}\right| \nu\). Since \(\xi=o(1)\) on \(\partial \Omega\) and \(\|\nabla \xi\|_{\infty}=o(1)\) (recall (5.12), (5.17)), for any \(\eta>0\) and \(\varepsilon\) small enough there exists a smooth positive cut-off function \(\chi \leq 1\) such that \(|\nabla \chi| \leq \eta\), such that \(\chi=0\) on \(\left\{\xi(x) \leq \frac{1}{8 C_{0}}\right\}\) and such that \(\chi=1\) on \(\left\{\xi(x) \geq \frac{1}{4 C_{0}}\right\}\). Moreover, \(\{x \mid d(x, \partial \Omega) \leq 2\} \subset\left\{\xi \leq \frac{1}{8 C_{0}}\right\}\).

We then note that since \(f=e-\frac{1}{2}\left|\log \varepsilon^{\prime}\right| \nu\) and \(\zeta=\frac{1}{2}\left|\log \varepsilon^{\prime}\right| \xi\), we may write
\[
e-\zeta \nu=(1-\chi)\left(e-\frac{1}{2} \xi\left|\log \varepsilon^{\prime}\right| \nu\right)+\chi(\xi(f-g)+\xi g+(1-\xi) e) .
\]
Step 1: We first study
\[
\begin{aligned}
& \int_{\Omega} \chi(\xi d(f-g)+\xi d g+(1-\xi) e) \\
& \quad=\int_{\tilde{\omega}} \chi \xi d g+\left(\int_{(\tilde{\omega})^{c}} \chi \xi d g_{+}+\int_{\Omega} \chi(1-\xi) e\right)+\left(\int_{\Omega} \chi \xi d(f-g)-\int_{(\tilde{\omega})^{c}} \chi \xi d g_{-}\right) .
\end{aligned}
\]
The first parenthesis on the right-hand side contains positive terms, while the second one contains negative terms. We use (6.4), (6.6) to bound from below the negative terms, and use the positive terms to balance them. From (6.35) and (6.5) (applied with \(\eta=1\) ), and since \(\chi=\xi=1\) on \(\tilde{\omega}\) by construction and \(\chi=0\) on \{dist \((x, \partial \Omega) \geq 2\}\), we have
\[
\int_{\Omega} \chi(\xi d(f-g)+\xi d g+(1-\xi) e) \geq \int_{\tilde{\omega}} d g+\frac{3}{4} \int_{\Omega} \chi(1-\xi) e+\frac{1}{2} \int_{(\tilde{\omega})^{c}} \chi \xi d g_{+}+I_{1}+I_{2},
\]
where
\[
\begin{aligned}
I_{1} & =-C \int_{\Omega} \widehat{\nabla(\chi \xi)} d g_{+}+\frac{1}{4} \int_{(\tilde{\omega})^{c}} \chi \xi d g_{+}+\frac{1}{8} \int_{\Omega} \chi(1-\xi) e \\
I_{2} & =-C \int_{\Omega} \widehat{\nabla(\chi \xi)} d|\nu|-\int_{(\tilde{\omega})^{c}} \chi \xi d g_{-}+\frac{1}{4} \int_{(\tilde{\omega})^{c}} \chi \xi d g_{+}+\frac{1}{8} \int_{\Omega} \chi(1-\xi) e
\end{aligned}
\]

We first study \(I_{1}\). Since \(\nabla(\chi \xi)=0\) in \(\omega\), we have \(\{\widehat{\nabla(\chi \xi)} \neq 0\} \subset(\tilde{\omega})^{c}\). In addition \(|\nabla(\chi \xi)| \leq \eta\) if \(\varepsilon\) is small enough since \(|\chi| \leq 1,|\xi| \leq 1,|\nabla \chi| \leq \eta\) and \(|\nabla \xi|=o(1)\). Thus, noting that \(\chi=1\) on \(\left\{\xi \geq \frac{1}{2}\right\}\),
\[
\begin{aligned}
2 \int_{\Omega} \widehat{\nabla(\chi \xi)} d g_{+} \leq \eta \int_{(\tilde{\omega})^{c} \cap\left\{\xi \geq \frac{1}{2}\right\}} d g_{+}+\eta \int_{(\tilde{\omega})^{c} \cap\left\{\xi \leq \frac{1}{2}\right\}} & d g_{+} \\
& \leq \eta \int_{(\tilde{\omega})^{c} \cap\left\{\xi \geq \frac{1}{2}\right\}} \xi \chi d g_{+}+C \eta \int_{\Omega}(1-\xi) e
\end{aligned}
\]
where we have used (6.4). We thus obtain, choosing \(\eta\) small enough,
\[
I_{1} \geq-\frac{1}{8} \int_{\Omega}(1-\chi)(1-\xi) e .
\]

We turn to \(I_{2}\) and split the negative contributions over \(E_{2}\) and \(E_{2}^{c}\). Using Lemma 6.2, choosing \(M\) large enough and using (6.4), (6.6) and the above, we have
\[
\int_{E_{2}^{c}}\left(\widehat{\nabla(\chi \xi)} d|\nu|+\chi \xi d g_{-}\right) \leq \frac{C e\left(\widehat{E_{2}^{c}}\right)}{\left|\log \varepsilon^{\prime}\right|} \leq \frac{1}{8} \int_{\widehat{E_{2}^{c}}}(1-\xi) e
\]
since \(\widehat{E_{2}^{c}} \subset E_{1}^{c}\) and \(\delta>M /\left|\log \varepsilon^{\prime}\right|\).
On the other hand, using (6.6) with \(\eta=1\) and the fact that \(\nabla(\xi \chi)=0\) in \(\tilde{\omega}\) and \(|\nabla(\chi \xi)| \leq \eta+o(1)\) we have, since \(\widehat{E_{2} \backslash \omega} \subset \widehat{E}_{2} \backslash \tilde{\omega}\) and by choosing \(\eta\) small enough,
\[
\int_{E_{2}} \widehat{\nabla(\chi \xi)} d|\nu| \leq C \eta \int_{\widehat{E_{2}} \backslash \tilde{\omega}}\left(d g_{+}+1\right) \leq \frac{1}{4} \int_{\tilde{\omega}^{c}} \chi \xi d g_{+}+C \eta\left|\widehat{E_{2}} \backslash \tilde{\omega}\right|,
\]
while using the fact that \(g\) is bounded below (hence \(g_{-} \leq C\) ), we have
\[
\int_{\tilde{\omega}^{c} \cap E_{2}} \chi \xi d g_{-} \leq C\left|E_{2} \backslash \tilde{\omega}\right| .
\]
Combining all the above, we deduce that choosing \(\eta\) small enough we have, if \(\varepsilon\) is small, that
\[
I_{2} \geq-\frac{1}{8} \int_{\Omega}(1-\chi)(1-\xi) e-C\left|\widehat{E}_{2} \backslash \tilde{\omega}\right| .
\]
From Lemma 6.2, it follows that \(\forall M>0\) and \(\varepsilon\) small enough, \(I_{2} \geq-\frac{C}{M}|\tilde{\omega}|-\frac{1}{8} \int_{\Omega}(1-\chi)(1-\xi) e\).
Inserting the bounds for \(I_{1}\) and \(I_{2}\) into (6.36) we find
\[
\begin{aligned}
\int_{\Omega} \chi(\xi d(f-g)+\xi d g+(1-\xi) e) \geq g(\tilde{\omega})+\frac{3}{4} \int_{\Omega} \chi & (1-\xi) e+\frac{1}{2} \int_{(\tilde{\omega})^{c}} \chi \xi d g_{+} \\
& -\frac{1}{4} \int_{\Omega}(1-\chi)(1-\xi) e-\frac{C}{M}|\tilde{\omega}|
\end{aligned}
\]

Step 2: We examine \(\int_{\Omega}(1-\chi)\left(e-\frac{1}{2} \xi\left|\log \varepsilon^{\prime}\right| d \nu\right)\). Since \(|\xi| \leq \frac{1}{4 C_{0}}\) on the support of \(1-\chi\) we have there
\[
e-\frac{1}{2} \xi\left|\log \varepsilon^{\prime}\right| \nu \geq e-\frac{1}{8 C_{0}}\left|\log \varepsilon^{\prime}\right||\nu| .
\]

On the other hand, from item 2 of Theorem 6 we have \(g_{+} \leq e+\frac{1}{2}\left|\log \varepsilon^{\prime}\right||\nu|\) hence on the support of \(1-\chi\) we have
\[
e-\frac{1}{2} \xi\left|\log \varepsilon^{\prime}\right| \nu \geq\left(1-\frac{1}{4 C_{0}}\right) e+\frac{g_{+}}{4 C_{0}}-\frac{2}{8 C_{0}}\left|\log \varepsilon^{\prime}\right||\nu|
\]
and thus
\[
\int_{\Omega}(1-\chi)\left(e-\frac{1}{2} \xi\left|\log \varepsilon^{\prime}\right| d \nu\right) \geq\left(1-\frac{1}{4 C_{0}}\right) \int_{\Omega}(1-\chi) e+\frac{1}{4 C_{0}}\left(\int_{\Omega}(1-\chi)\left(d g_{+}-\left|\log \varepsilon^{\prime}\right| d|\nu|\right)\right) .
\]

Step 3: Inserting the above and (6.37) in (6.34) we obtain
\[
\begin{aligned}
\int_{\Omega} e-\zeta d \nu \geq g(\tilde{\omega})+\frac{3}{4} \int_{\Omega} \chi(1-\xi) e & +\frac{1}{2} \int_{(\tilde{\omega})^{c}} \chi \xi d g_{+} \\
-\frac{1}{4} \int_{\Omega}(1-\chi)(1-\xi) e- & \frac{C}{M}|\tilde{\omega}|+\left(1-\frac{1}{4 C_{0}}\right) \int_{\Omega}(1-\chi) e \\
& +\frac{1}{4 C_{0}} \int_{\Omega}(1-\chi) d g_{+}-\frac{\left|\log \varepsilon^{\prime}\right|}{4 C_{0}} \int_{\Omega}(1-\chi) d|\nu|
\end{aligned}
\]
Since \(0 \leq 1-\xi \leq 1+c_{\varepsilon, N} /\left|\log \varepsilon^{\prime}\right|=1+o(1)\), and \(C_{0}>2\) we have
\[
\begin{aligned}
& -\frac{1}{4} \int_{\Omega}(1-\chi)(1-\xi) e+\frac{3}{4} \int_{\Omega} \chi(1-\xi) e+\left(1-\frac{1}{4 C_{0}}\right) \int_{\Omega}(1-\chi) e \\
& \quad \geq\left((1+o(1))\left(1-\frac{1}{4 C_{0}}\right)-\frac{1}{4}\right) \int_{\Omega}(1-\chi)(1-\xi) e+\frac{3}{4} \int_{\Omega} \chi(1-\xi) e \geq \frac{1}{2} \int_{\Omega}(1-\xi) e .
\end{aligned}
\]
On the other hand, by (6.33) and choice of \(\chi\) we have
\[
\frac{\left|\log \varepsilon^{\prime}\right|}{4 C_{0}} \int_{\Omega}(1-\chi) d|\nu| \leq \frac{1}{4} \int_{\left\{\widehat{\left.\xi<\frac{1}{4 C_{0}}\right\}}\right.} e
\]
Since \(|\nabla \xi|=o(1)\) we know that \(\left\{\widehat{\xi<\frac{1}{4 C_{0}}}\right\} \subset\left\{\xi<\frac{1}{4}\right\}\) for \(\varepsilon\) small enough and thus
\[
\frac{\left|\log \varepsilon^{\prime}\right|}{4 C_{0}} \int_{\Omega}(1-\chi) d|\nu| \leq \frac{1}{3} \int_{\Omega}(1-\xi) e .
\]
We have obtained
\[
\begin{array}{r}
-\frac{1}{4} \int_{\Omega}(1-\chi)(1-\xi) e+\frac{3}{4} \int_{\Omega} \chi(1-\xi) e+\left(1-\frac{1}{4 C_{0}}\right) \int_{\Omega}(1-\chi) e-\frac{\left|\log \varepsilon^{\prime}\right|}{4 C_{0}} \int_{\Omega}(1-\chi) d|\nu| \\
\geq \frac{1}{6} \int_{\Omega}(1-\xi) e \geq 0
\end{array}
\]
For the terms in (6.38) involving \(g, g_{+}\), we use the fact that \(\xi>\frac{1}{8 C_{0}}\) on the support of \(\chi\) :
\[
g(\tilde{\omega})+\frac{1}{4 C_{0}} \int_{\Omega}(1-\chi) d g_{+}+\frac{1}{2} \int_{(\tilde{\omega})^{c}} \chi \xi d g_{+} \geq \frac{1}{16 C_{0}} g_{+}(\Omega)-g_{-}(\tilde{\omega})
\]

We may also bound this term below by \(g(\tilde{\omega})\). Combining with (6.39) and (6.38) we are led either to
\[
\int_{\Omega} e-\zeta d \nu \geq g(\tilde{\omega})-\frac{C}{M}|\tilde{\omega}|,
\]
where \(M\) can be arbitrarily large, or, using \(g_{-} \leq C\) and keeping \(\frac{1}{6} \int(1-\xi) e\), to
\[
\int_{\Omega} e-\zeta d \nu \geq \frac{1}{16 C_{0}} g_{+}(\Omega)-C|\tilde{\omega}|+\frac{1}{6} \int_{\Omega}(1-\xi) e
\]

Step 4: Conclusion. We return to (6.20) and recall that the letter \(g\) stood for \(\left(g_{\varepsilon}^{\prime}\right)_{0}\). We deduce from (6.40)
\[
F_{\varepsilon}^{\prime}\left(u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}\right) \geq\left(g_{\varepsilon}^{\prime}\right)_{0}\left(\tilde{\omega}_{\varepsilon}^{\prime}\right)+\left(g_{\varepsilon}^{\prime}\right)_{1}\left(\Omega_{\varepsilon}^{\prime}\right)-\frac{C}{M}\left|\tilde{\omega}_{\varepsilon}^{\prime}\right|+o(1) .
\]
Since \(\left(g_{\varepsilon}^{\prime}\right)_{1} \geq 0\) on \(\Omega_{\varepsilon}^{\prime} \backslash \omega_{\varepsilon}^{\prime}\), since \(\left(g_{\varepsilon}^{\prime}\right)_{1} \geq-C\) on \(\omega_{\varepsilon}^{\prime}\) and since \(\left|\omega_{\varepsilon}^{\prime} \backslash \tilde{\omega}_{\varepsilon}^{\prime}\right|=o\left(\left|\omega_{\varepsilon}^{\prime}\right|\right)\), we have \(\left(g_{\varepsilon}^{\prime}\right)_{1}\left(\Omega_{\varepsilon}^{\prime}\right) \geq\left(g_{\varepsilon}^{\prime}\right)_{1}\left(\tilde{\omega}_{\varepsilon}^{\prime}\right)+o\left(\omega_{\varepsilon}^{\prime}\right)\). Then we deduce from (6.40), letting \(\varepsilon \rightarrow 0\) and then \(M \rightarrow+\infty\), that
\[
F_{\varepsilon}^{\prime}\left(u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}\right) \geq g_{\varepsilon}^{\prime}\left(\tilde{\omega}_{\varepsilon}^{\prime}\right)+o\left(\left|\omega_{\varepsilon}^{\prime}\right|\right),
\]
proving (6.11).
To prove (6.12) we combine (6.41) with item 6 in Theorem 6 to obtain
\[
F_{\varepsilon}^{\prime}\left(u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}\right) \geq \frac{1}{C_{p}} \int_{\left\{d\left(x,\left(\Omega_{\varepsilon}^{\prime}\right)^{c}\right) \geq C\right\}}\left|j_{\varepsilon}^{\prime}\right|^{p}-C\left|\tilde{\omega}_{\varepsilon}^{\prime}\right|+\frac{1}{6} \int_{\Omega_{\varepsilon}^{\prime}}(1-\xi) e_{\varepsilon}^{\prime} .
\]
This proves the first inequality in (6.12), noting that \((1-\xi) \geq 1 / 2\) on \(\left\{d\left(x,\left(\Omega_{\varepsilon}^{\prime}\right)^{c}\right) \geq C\right\}\) if \(\varepsilon\) is small enough and that \(e_{\varepsilon}^{\prime} \geq \frac{1}{2}\left|j_{\varepsilon}^{\prime}\right|^{2}\). Finally, from (6.40),
\[
F_{\varepsilon}^{\prime}\left(u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}\right) \geq\left(g_{\varepsilon}^{\prime}\right)_{0}\left(\tilde{\omega}_{\varepsilon}^{\prime}\right)+\left(g_{\varepsilon}^{\prime}\right)_{1}\left(\Omega_{\varepsilon}^{\prime}\right)+o\left(\left|\omega_{\varepsilon}^{\prime}\right|\right),
\]
and it is straightforward to check that
\[
\left(g_{\varepsilon}^{\prime}\right)_{1} \geq \begin{cases}\frac{1}{2 \ell_{\varepsilon}{ }^{2}}\left(\operatorname{curl} A_{\varepsilon}^{\prime}-m_{\varepsilon}\right)^{2} & \text { on } \omega_{\varepsilon}^{\prime} \\ \frac{1}{2 \ell_{\varepsilon}{ }^{2}}\left(\operatorname{curl} A_{\varepsilon}^{\prime}\right)^{2} & \text { on } \Omega_{\varepsilon}^{\prime} \backslash \omega_{\varepsilon}^{\prime} .\end{cases}
\]
Therefore
\[
\left(g_{\varepsilon}^{\prime}\right)_{1}\left(\Omega_{\varepsilon}^{\prime}\right) \geq \int_{\Omega_{\varepsilon}^{\prime}} \frac{\left(\operatorname{curl} A_{\varepsilon}^{\prime}-m_{\varepsilon}\right)^{2}}{2 \ell_{\varepsilon}^{2}}-C\left|\omega_{\varepsilon}^{\prime}\right|,
\]
which together with (6.42) finishes the proof of (6.12). \(\square\)

\subsection*{6.2 The case of small applied field}

Here, by small applied field we mean fields \(h_{\mathrm{ex}}\) that satisfy the assumptions of Proposition 6.1. We are ready to define the appropriate space and \(\Gamma\)-converging functions to apply the scheme described in Section 2. We choose \(X=L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right) \times \mathcal{M}_{0}\), where \(\mathcal{M}_{0}\) denotes the set of measures \(\mu\) such that \(\mu+C\) is a positive locally bounded measure on \(\mathbb{R}^{2},-C\) being the constant bounding from below \(g_{\varepsilon}\) in item 1 of Proposition 6.1. We consider on \(L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)\) the strong topology and on \(\mathcal{M}_{0}\) that of weak convergence. The space of positive measures
equipped with the weak convergence is metrizable hence the space \(X\) is a Polish space. We will typically denote by x an element of \(X\).

There is a natural action \(\theta\) of \(\mathbb{R}^{2}\) on \(X\) by translations:
\[
\theta_{\lambda}(j(\cdot), g(\cdot))=(j(\lambda+\cdot), g(\lambda+\cdot))
\]
which is clearly continuous with respect to the couple \((j, g)\) as well as with respect to \(\lambda\).
Denoting as above \(\omega_{\varepsilon}^{\prime}\) the rescaled coincidence set, we know from Lemma 5.6 that it satisfies (1.14). Now consider \(\left\{\left(u_{\varepsilon}, A_{\varepsilon}\right)\right\}_{\varepsilon}\) satisfying the hypothesis of Proposition 6.1, then the proposition provides us with measures \(g_{\varepsilon}^{\prime}\) defined on \(\Omega_{\varepsilon}^{\prime}\). We also have the rescaled current \(j_{\varepsilon}^{\prime}=\operatorname{curl}\left(i u_{\varepsilon}^{\prime}, \nabla_{A_{\varepsilon}^{\prime}} u_{\varepsilon}^{\prime}\right)\) where \(\left(u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}\right)\) are as in Proposition 6.1. We define functions \(\left\{\mathbf{f}_{\varepsilon}\right\}_{\varepsilon}\) on \(X\) as follows.

Having chosen a smooth positive function \(\chi: \mathbb{R}^{2} \rightarrow \mathbb{R}\) with support in the unit ball and integral equal to 1 , we let
\[
\mathbf{f}_{\varepsilon}(\mathbf{x})= \begin{cases}\int \chi(y-x) d g_{\varepsilon}^{\prime}(y) & \text { if } \exists x \in \omega_{\varepsilon}^{\prime} \text { s.t. } \mathbf{x}=\left(j_{\varepsilon}^{\prime}(x+\cdot), g_{\varepsilon}^{\prime}(x+\cdot)\right) \\ +\infty & \text { otherwise. }\end{cases}
\]
Note that since \(j_{\varepsilon}^{\prime}\) and \(g_{\varepsilon}^{\prime}\) vanish outside a compact set, there is at most one \(x\) such that \(\mathbf{x}=\left(j_{\varepsilon}^{\prime}(x+\cdot), g_{\varepsilon}^{\prime}(x+\cdot)\right)\) unless \(\mathbf{x}=0\), in which case we let \(\mathbf{f}_{\varepsilon}(\mathbf{x})=+\infty\).

The third statement of Proposition 6.1 implies that \(\left\{\mathbf{f}_{\varepsilon}\right\}_{\varepsilon}\) satisfies the requirement of coercivity (1.15). Indeed assume that \(\left\{\mathbf{x}_{\varepsilon}\right\}_{\varepsilon}\) is a sequence in \(X\) such that
\[
\limsup _{\varepsilon \rightarrow 0} \int_{B_{R}} \mathbf{f}_{\varepsilon}\left(\theta_{\lambda} \mathbf{x}_{\varepsilon}\right) d \lambda<+\infty
\]
for every \(R>0\), then in particular this integral is finite if \(\varepsilon\) is small enough, which implies that \(\mathbf{f}_{\varepsilon}\left(\theta_{\lambda} \mathbf{x}_{\varepsilon}\right)<+\infty\) for almost every \(\lambda \in B_{R}\). Thus there exists \(\left\{x_{\varepsilon}\right\}_{\varepsilon}\) such that \(\mathbf{x}_{\varepsilon}=\) \(\left(j_{\varepsilon}^{\prime}\left(x_{\varepsilon}+\cdot\right), g_{\varepsilon}^{\prime}\left(x_{\varepsilon}+\cdot\right)\right)\) and \(\lambda+x_{\varepsilon} \in \omega_{\varepsilon}^{\prime}\) for almost every \(\lambda \in B_{R}\), when \(\varepsilon\) is small enough. In particular the distance of \(x_{\varepsilon}\) to \(\mathbb{R}^{2} \backslash \omega_{\varepsilon}^{\prime}\) is larger than \(R\) for \(\varepsilon\) small enough, and (6.43) reads
\[
\forall R>0, \quad \limsup _{\varepsilon \rightarrow 0} \int_{B_{R}} \int \chi\left(y-\lambda-x_{\varepsilon}\right) d g_{\varepsilon}^{\prime}(y) d \lambda<+\infty .
\]
Integrating first w.r.t. \(\lambda\) we find
\[
\limsup _{\varepsilon \rightarrow 0} \int \chi_{R}\left(y-x_{\varepsilon}\right) d g_{\varepsilon}^{\prime}(y)<+\infty,
\]
where \(\chi_{R}=\chi * \mathbf{1}_{B_{R}}\).
Since \(g_{\varepsilon}^{\prime}\) is bounded from below independently of \(\varepsilon\), and since \(\chi_{R}\) is a positive function equal to 1 on \(B_{R-1}\), this implies that the second part of (6.13) is satisfied. Thus, up to a subsequence, the currents \(j_{\varepsilon}^{\prime}\left(x_{\varepsilon}+\cdot\right)\) converge in \(L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)\). Going to a further subsequence, \(\left\{g_{\varepsilon}^{\prime}\left(x_{\varepsilon}+\cdot\right)\right\}_{\varepsilon}\) converges in \(\mathcal{M}\).

Finally, \(\chi\) was chosen smooth, it is clear that the \(\Gamma\)-liminf requirement (1.16) is satisfied if we define the function \(\mathbf{f}\) on \(X\) by
\[
\mathbf{f}(j, g)=\int \chi d g .
\]
Now Theorem 3 applies and combined with Proposition 6.1 gives:

Proposition 6.3. Assume that \(\left\{\left(u_{\varepsilon}, A_{\varepsilon}\right)\right\}_{\varepsilon}\) satisfy (1.47) and
\[
G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right) \leq \min _{N \in\left\{N_{0}^{-}, N_{0}^{+}\right\}} G_{\varepsilon}^{N}+C N_{0}
\]
for some constant \(C\), and assume \(h_{\mathrm{ex}}\) satisfy the hypothesis of Proposition 6.1 and (5.29). Let \(\left(u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}\right)\) and \(N\) be as in Proposition 6.1. Using the notation above, and letting \(P_{\varepsilon}\) be the probability measure on \(L_{\mathrm{loc}}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)\) which is the push-forward of the normalized uniform measure on \(\omega_{\varepsilon}^{\prime}\) by the map \(x \mapsto j_{\varepsilon}^{\prime}(x+\cdot)\), we have the following.
\begin{itemize}
\item[1.] A subsequence of \(\left\{P_{\varepsilon}\right\}_{\varepsilon}\) weakly converges to a translation-invariant probability measure \(P\) on \(L_{\mathrm{loc}}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)\) such that \(P\)-a.e. \(j \in \mathcal{A}_{m_{\lambda}}\).
\item[2.] For any family \(\left\{\mathbf{U}_{R}\right\}_{R>0}\) satisfying (1.4), (1.5), we have
\[
\liminf _{\varepsilon \rightarrow 0} \frac{F_{\varepsilon}^{\prime}\left(u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}\right)}{\left|\omega_{\varepsilon}^{\prime}\right|} \geq \int W_{U}(j) d P(j)+m_{\lambda} \frac{\gamma}{2 \pi}
\]
and
\[
G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right) \geq G_{\varepsilon}^{N}+N\left(\frac{2 \pi}{m_{\lambda}} \int W_{U}(j) d P(j)+\gamma+o(1)\right) .
\]
\end{itemize}

Remark 6.4. We claim that under the hypothesis of this proposition, the limit of \(P_{\varepsilon}\) which is the image of the normalized Lebesgue measure on \(\omega_{\varepsilon}^{\prime}\) by the map
\[
\varphi: x \mapsto j_{\varepsilon}^{\prime}(\cdot-x)
\]
is unchanged if, in the definition of \(\varphi\), we replace \(A_{\varepsilon}^{\prime}(y)=\ell_{\varepsilon}\left(A_{\varepsilon}\left(x+\ell_{\varepsilon} y\right)-\nabla^{\perp} h_{\varepsilon, N}\left(x+\ell_{\varepsilon} y\right)\right)\) by \(\ell_{\varepsilon} A_{\varepsilon}\left(x+\ell_{\varepsilon} y\right)\), i.e. define \(P_{\varepsilon}\) as in Theorem 5.

Indeed, denote by \(\psi\) the corresponding modification of \(\varphi\) and by \(Q_{\varepsilon}\) the ensuing modification of \(P_{\varepsilon}\). From (1.14), there exists \(\tilde{\omega}_{\varepsilon}^{\prime}\) such that \(\tilde{\omega}_{\varepsilon}^{\prime}+B_{R} \subset \omega_{\varepsilon}^{\prime}\) for any \(R>0\) if \(\varepsilon\) is small enough, and such that \(\left|\tilde{\omega}_{\varepsilon}^{\prime}\right| \sim\left|\omega_{\varepsilon}^{\prime}\right|\). Since \(\tilde{\omega}_{\varepsilon}^{\prime} \subset \omega_{\varepsilon}^{\prime}\) and \(\left|\tilde{\omega}_{\varepsilon}^{\prime}\right| \sim\left|\omega_{\varepsilon}^{\prime}\right|\), replacing \(\omega_{\varepsilon}^{\prime}\) by \(\tilde{\omega}_{\varepsilon}^{\prime}\) in the definition of either \(P_{\varepsilon}\) or \(Q_{\varepsilon}\) does not change their limit. Then, since \(\nabla^{\perp} h_{\varepsilon, N}\left(x+\ell_{\varepsilon} y\right)=0\) for any \(x \in \tilde{\omega}_{\varepsilon}^{\prime}\) and \(y \in B_{R}\) and if \(\varepsilon\) is small enough, we find that \(P_{\varepsilon}\) and \(Q_{\varepsilon}\), seen as measures on \(L^{p}\left(B_{R}\right)\), coincide if \(\varepsilon\) is small enough depending on \(R\). It follows that their limits in \(L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)\) are equal, proving the claim.

Proof of Proposition 6.3. It is immediate that \(\left(u_{\varepsilon}, A_{\varepsilon}\right)\) satisfies the hypotheses of Proposition 6.1. Let \(N\) be given by Proposition 6.1. By Lemma 5.8, we have, for that \(N, G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right)=\) \(G_{\varepsilon}^{N}+F_{\varepsilon}\left(u_{\varepsilon}, A_{1, \varepsilon}\right)+o(N)\). But from the upper bound assumption, \(G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right) \leq G_{\varepsilon}^{N}+C N_{0}\) so we deduce
\[
F_{\varepsilon}\left(u_{\varepsilon}, A_{1, \varepsilon}\right) \leq C N_{0} \simeq C N=O\left(h_{\mathrm{ex}}\left|\omega_{\varepsilon, N}\right|\right) .
\]
In blown-up coordinates, this means \(F_{\varepsilon}^{\prime}\left(u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}\right) \leq C\left|\tilde{\omega}_{\varepsilon}^{\prime}\right|\).
On the other hand, from (6.11) in Proposition 6.1, we have
\[
F_{\varepsilon}^{\prime}\left(u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}\right) \geq g_{\varepsilon}^{\prime}\left(\tilde{\omega}_{\varepsilon}^{\prime}\right)-o\left(\left|\tilde{\omega}_{\varepsilon}^{\prime}\right|\right),
\]
where we recall \(\tilde{\omega}_{\varepsilon}^{\prime}=\left\{d\left(x,\left(\omega_{\varepsilon}^{\prime}\right)^{c}\right) \geq 2\right\}\). Also, since \(\int \chi=1\), since \(\chi\) has support in \(B_{1}\) and since \(g_{\varepsilon}^{\prime}\) is bounded below,
\[
g_{\varepsilon}^{\prime}\left(\omega_{\varepsilon}^{\prime}\right) \geq \int_{\bar{\omega}_{\varepsilon}^{\prime}} \mathbf{f}_{\varepsilon}\left(\theta_{\lambda} j_{\varepsilon}^{\prime}, \theta_{\lambda} g_{\varepsilon}^{\prime}\right) d \lambda-o\left(\left|\omega_{\varepsilon}^{\prime}\right|\right)
\]
where \(\bar{\omega}_{\varepsilon}^{\prime}=\left\{d\left(x,\left(\omega_{\varepsilon}^{\prime}\right)^{c}\right) \geq 3\right\}\). Combining these facts, we have
\[
F_{\varepsilon}\left(j_{\varepsilon}^{\prime}, g_{\varepsilon}^{\prime}\right):=\int_{\bar{\omega}_{\varepsilon}^{\prime}} \mathbf{f}_{\varepsilon}\left(\theta_{\lambda} j_{\varepsilon}^{\prime}, \theta_{\lambda} g_{\varepsilon}^{\prime}\right) d \lambda \leq C
\]
and we now apply Theorem 3 to these functionals. We deduce that the measures \(\left\{Q_{\varepsilon}\right\}_{\varepsilon}\), where \(Q_{\varepsilon}\) is the image under
\[
x \mapsto\left(j_{\varepsilon}^{\prime}(x+\cdot), g_{\varepsilon}^{\prime}(x+\cdot)\right)
\]
of the uniform normalized probability measure on \(\bar{\omega}_{\varepsilon}^{\prime}\), converge to a translation invariant probability measure \(Q\) on \(X\) and
\[
\liminf _{\varepsilon \rightarrow 0} \frac{F_{\varepsilon}^{\prime}\left(u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}\right)}{\left|\bar{\omega}_{\varepsilon}^{\prime}\right|} \geq \int_{X}\left(\lim _{R \rightarrow+\infty} f_{\mathbf{U}_{R}} \mathbf{f}\left(\theta_{\lambda} \mathbf{x}\right)\right) d Q(\mathbf{x}) .
\]
Moreover, since from (1.14) we have \(\left|\omega_{\varepsilon}^{\prime}\right| \sim\left|\bar{\omega}_{\varepsilon}^{\prime}\right|\), we may replace \(\bar{\omega}_{\varepsilon}^{\prime}\) with \(\omega_{\varepsilon}^{\prime}\) in the definition of \(Q_{\varepsilon}\) and obtain the same limit. But, writing as above \(\chi_{\mathbf{U}_{R}}=\chi * \mathbf{1}_{\mathbf{U}_{R}}\), we have as above from (6.44)
\[
\lim _{R \rightarrow+\infty} \int_{\mathbf{U}_{R}} \mathbf{f}\left(\theta_{\lambda} \mathbf{x}\right) d \lambda=\lim _{R \rightarrow+\infty} \frac{1}{\left|\mathbf{U}_{R}\right|} \int \chi_{\mathbf{U}_{R}}(x) d g(x),
\]
where \(\mathbf{x}=(j, g)\). Now, if \(\mathbf{f}(\mathbf{x})\) is finite and x is in the support of \(Q\), then there exists (see Remark 1.6) a sequence \(\left\{x_{\varepsilon}\right\}_{\varepsilon}\) such that \(\left(j_{\varepsilon}^{\prime}\left(x_{\varepsilon}+\cdot\right), g_{\varepsilon}^{\prime}\left(x_{\varepsilon}+\cdot\right)\right)\) converges to \(\mathbf{x}\) in \(X\), with (6.14) satisfied with \(\mathbf{U}_{R}\). It follows from Proposition 6.1 that \(j \in \mathcal{A}_{m_{\lambda}}\) and that (6.16) is satisfied, thus
\[
\begin{aligned}
\lim _{R \rightarrow+\infty} \frac{1}{\left|\mathbf{U}_{R}\right|} \int \chi \mathbf{U}_{R}(x) d g(x)=\lim _{R \rightarrow+\infty} & \lim _{\varepsilon \rightarrow 0} \frac{1}{\left|\mathbf{U}_{R}\right|} \int \chi \mathbf{U}_{R}\left(x-x_{\varepsilon}\right) d g_{\varepsilon}^{\prime}(x) \\
& \geq \limsup _{R \rightarrow \infty} \frac{W\left(j, \chi \mathbf{U}_{R}\right)}{\left|\mathbf{U}_{R}\right|}+m_{\lambda} \frac{\gamma}{2 \pi}=W_{U}(j)+m_{\lambda} \frac{\gamma}{2 \pi} .
\end{aligned}
\]
Letting \(P_{\varepsilon}(j)\) and \(P(j)\) denote the marginals of the measures \(Q_{\varepsilon}\) and \(Q\) with respect to the first variable, we immediately deduce that \(P_{\varepsilon} \rightarrow P\) and that (6.45) is satisfied. Replacing (6.45) in (5.30) we find (6.46), since \(\left|\omega_{\varepsilon}^{\prime}\right|=h_{\mathrm{ex}}\left|\omega_{\varepsilon, N}\right|=\frac{2 \pi N}{m_{\varepsilon, N}}=\frac{2 \pi N}{m_{\lambda}}+o(N)\). \(\square\)

Remark 6.5. As in Remark 2.3 we can also obtain a result of equipartition of energy of \(F_{\varepsilon}^{\prime}\) on \(\omega_{\varepsilon}^{\prime}\).

\subsection*{6.3 The case of larger applied field}

We prove that the conclusions of Proposition 6.3 hold for larger fields as well, that is fields which do not satisfy the assumptions of Proposition 6.1. The technical difficulty is that the applied field is too large to have the energy upper bound that is needed to apply the result of Theorem 6, so we use the strategy of [SS4] Chapter 8: average over smaller balls where most of the time the local energy is small enough to apply Theorem 6 and the result for small applied fields. Note that in this regime, by item 6 in Proposition 5.6 we have for \(N \in\left\{N_{0}^{-}, N_{0}^{+}\right\}\), \(G_{\varepsilon}^{N}=G_{\varepsilon}^{N_{0}}+o\left(h_{\mathrm{ex}}\right)=\frac{1}{2}|\Omega| h_{\mathrm{ex}}\left|\log \varepsilon^{\prime}\right|+o\left(h_{\mathrm{ex}}\right)\).

Proposition 6.6. Assume that
\[
|\log \varepsilon|^{4} \ll h_{\mathrm{ex}} \ll 1 / \varepsilon^{2}
\]
and that \(G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right) \leq \frac{h_{\mathrm{ex}}}{2}|\Omega|\left|\log \varepsilon^{\prime}\right|+C h_{\mathrm{ex}}\). We also assume that \(\left|u_{\varepsilon}\right| \leq 1\) and that \(A_{\varepsilon}\) is a critical point of \(G_{\varepsilon}\left(u_{\varepsilon}, \cdot\right)\). Then, using the same notation as in Propositions 6.1 and 6.3, we have, for any \(U\)
\[
G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right) \geq \frac{1}{2}|\Omega| h_{\mathrm{ex}}\left|\log \varepsilon^{\prime}\right|+|\Omega| h_{\mathrm{ex}}\left(\int W_{U}(j) d P(j)+\frac{\gamma}{2 \pi}+o(1)\right),
\]
and \(P\)-a.e. \(j \in \mathcal{A}_{1}\).
Step 1: Blow-up. The proof follows the ideas in Chapter 8 of [SS4, SS5]. We recall the rescaling formula from there. Define \(\tilde{x}=x / \sigma\) and
\[
\tilde{u}_{\varepsilon}(\tilde{x})=u_{\varepsilon}(x), \quad \tilde{A}_{\varepsilon}(\tilde{x})=\sigma A_{\varepsilon}(x), \quad \tilde{\Omega}=\frac{\Omega}{\sigma}, \quad \tilde{\varepsilon}=\frac{\varepsilon}{\sigma}, \quad \tilde{h}_{\mathrm{ex}}=\sigma^{2} h_{\mathrm{ex}} .
\]
Then, denoting \(B_{x}^{\sigma}=B(x, \sigma)\), we have up to translation \(G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}, B_{x}^{\sigma}\right)=\tilde{G}_{\varepsilon}\left(\tilde{u}_{\varepsilon}, \tilde{A}_{\varepsilon}, B_{\tilde{x}}^{1}\right)\), where \(G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}, B_{x}^{\sigma}\right)\) denotes the Ginzburg-Landau energy restricted to \(B_{x}^{\sigma}\), and
\[
\tilde{G}_{\varepsilon}\left(\tilde{u}_{\varepsilon}, \tilde{A}_{\varepsilon}, B_{1}\right)=\frac{1}{2} \int_{B_{1}}\left|\nabla_{\tilde{A}_{\varepsilon}} \tilde{u}_{\varepsilon}\right|^{2}+\frac{1}{\sigma^{2}}\left(\operatorname{curl} \tilde{A}_{\varepsilon}-\tilde{h}_{\mathrm{ex}}\right)^{2}+\frac{\left(1-\left|\tilde{u}_{\varepsilon}\right|^{2}\right)^{2}}{2 \tilde{\varepsilon}^{2}} .
\]

As in [SS4], Chap 8, if \(|\log \varepsilon|^{4} \ll h_{\mathrm{ex}} \ll 1 / \varepsilon^{2}\) we may choose \(\sigma \ll 1\) such that
\[
\tilde{h}_{\mathrm{ex}}=(\log \tilde{\varepsilon})^{4} \quad|\log \tilde{\varepsilon}| \sim\left|\log \varepsilon^{\prime}\right|,
\]
so that \(\sigma^{2} \log ^{4} \frac{1}{\sigma}=\varepsilon^{2} h_{\mathrm{ex}}\). \(\square\)

Step 2: Fubini. We give a formulation of the energy which follows from Fubini's theorem:
\[
G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}, \Omega\right)=\int_{x \in \mathbb{R}^{2}} \frac{G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}, B_{x}^{\sigma} \cap \Omega\right)}{\left|B_{x}^{\sigma}\right|} .
\]
Note that if we restrict the integration to the set \(\Omega_{\sigma}\) of those \(x\) 's such that \(B_{x}^{\sigma} \subset \Omega\), then we have an inequality.

For \(x \in \Omega_{\sigma}\) we define \(P_{\varepsilon}^{x}\) to be the push-forward of the normalized Lebesgue measure on \(B_{x}^{\sigma}\) by the map \(x \mapsto j_{\varepsilon}^{\prime}\left(\frac{x}{\ell_{\varepsilon}}+\cdot\right)\), where again \(j_{\varepsilon}^{\prime}=\left(i u_{\varepsilon}^{\prime}, \nabla_{A_{\varepsilon}^{\prime}} u_{\varepsilon}^{\prime}\right)\), and \(u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}\) are as in (6.10). It is an element of \(\mathcal{P}\), the set of probability measures on \(X=L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)\). On \(\mathcal{P}\) we define the function
\[
\mathbf{f}_{\varepsilon}(P)= \begin{cases}\frac{G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}, B_{x}^{\sigma}\right)}{\left|B_{x}^{\sigma}\right|}-\frac{h_{\mathrm{ex}}}{2}\left|\log \varepsilon^{\prime}\right| & \text { if } \exists x \in \Omega_{\sigma} \text { s.t. } P=P_{\varepsilon}^{x} \\ +\infty & \text { otherwise } .\end{cases}
\]
We also define \(Q_{\varepsilon}\) to be the push-forward under \(x \mapsto P_{\varepsilon}^{x}\) of the normalized Lebesgue measure on \(\Omega_{\sigma}\). It is a probability measure on \(\mathcal{P}\). Now (6.49) becomes, after subtracting \(\frac{h_{\mathrm{ex}}}{2}\left|\Omega_{\sigma}\right|\left|\log \varepsilon^{\prime}\right|\),
\[
G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}, \Omega\right)-\frac{h_{\mathrm{ex}}}{2}\left|\Omega_{\sigma}\right|\left|\log \varepsilon^{\prime}\right|=\left|\Omega_{\sigma}\right| \int_{\mathcal{P}} \mathbf{f}_{\varepsilon}(P) d Q_{\varepsilon}(P) .
\]

Note that since \(\left|\Omega \backslash \Omega_{\sigma}\right|=O(\sigma)\), and since \(\sigma\left|\log \varepsilon^{\prime}\right|=o(1)\) - this easily follows from (6.48) - we deduce from the above that
\[
G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}, \Omega\right)-\frac{h_{\mathrm{ex}}}{2}|\Omega|\left|\log \varepsilon^{\prime}\right|=o\left(h_{\mathrm{ex}}\right)+\left|\Omega_{\sigma}\right| \int_{\mathcal{P}} \mathbf{f}_{\varepsilon}(P) d Q_{\varepsilon}(P) .
\] \(\square\)

Step 3: \(\Gamma\)-convergence of \(\frac{1}{h_{\mathrm{ex}}} \mathbf{f}_{\varepsilon}\). Assume that \(P_{\varepsilon}\) is a probability measure such that \(\mathbf{f}_{\varepsilon}\left(P_{\varepsilon}\right) \leq\) \(C h_{\mathrm{ex}}\) and that \(P_{\varepsilon} \in \mathcal{P}\) converges to \(P\). Then since \(\mathbf{f}_{\varepsilon}\left(P_{\varepsilon}\right)<\infty\), there exists for each \(\varepsilon\) some \(x_{\varepsilon} \in \Omega_{\sigma}\) such that \(P_{\varepsilon}=P_{\varepsilon}^{x_{\varepsilon}}\) and
\[
\begin{aligned}
\mathbf{f}_{\varepsilon}\left(P_{\varepsilon}\right) & =\frac{G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}, B_{x_{\varepsilon}}^{\sigma}\right)}{\left|B^{\sigma}\right|}-\frac{h_{\mathrm{ex}}}{2}\left|\log \varepsilon^{\prime}\right| \\
& =\frac{1}{\sigma^{2}}\left(\frac{\tilde{G}_{\varepsilon}\left(\tilde{u}_{\varepsilon}, \tilde{A}_{\varepsilon}, B_{\tilde{x}_{\varepsilon}}^{1}\right)}{\left|B_{1}\right|}-\frac{\sigma^{2} h_{\mathrm{ex}}}{2}\left|\log \varepsilon^{\prime}\right|\right) \\
& =\frac{1}{\sigma^{2}}\left(\frac{\tilde{G}_{\varepsilon}\left(\tilde{u}_{\varepsilon}, \tilde{A}_{\varepsilon}, B_{\tilde{x}_{\varepsilon}}^{1}\right)}{\left|B_{1}\right|}-\frac{\tilde{h}_{\mathrm{ex}}}{2}\left|\log \varepsilon^{\prime}\right|\right) .
\end{aligned}
\]
Since \(\mathbf{f}_{\varepsilon}\left(P_{\varepsilon}\right) \leq C h_{\mathrm{ex}}\) we get \(\tilde{G}_{\varepsilon}\left(\tilde{u}_{\varepsilon}, \tilde{A}_{\varepsilon}, B_{\tilde{x}_{\varepsilon}}^{1}\right) \leq C\left(h_{\mathrm{ex}} \sigma^{2}+h_{\mathrm{ex}} \sigma^{2}\left|\log \varepsilon^{\prime}\right|\right)=C \tilde{h}_{\mathrm{ex}}\left(1+\left|\log \varepsilon^{\prime}\right|\right)\) and in view of (6.48), note that \(\varepsilon^{\prime}=\varepsilon \sqrt{h_{\mathrm{ex}}}=\tilde{\varepsilon} \sqrt{\tilde{h}_{\mathrm{ex}}}\), we may apply Proposition 6.3 with \(\varepsilon\) replaced by \(\tilde{\varepsilon}, h_{\mathrm{ex}}\) by \(\tilde{h}_{\mathrm{ex}}\), etc. This way we find that, \(\tilde{N}\) being given by Proposition 6.3, \(\tilde{P}\) is concentrated on \(\mathcal{A}_{1}\) and that
\[
\begin{aligned}
\tilde{G}_{\varepsilon}\left(\tilde{u}_{\varepsilon}, \tilde{A}_{\varepsilon}, B_{\tilde{x}_{\varepsilon}}^{1}\right) \geq \frac{1}{2}\left\|h_{\tilde{\varepsilon}, \tilde{N}}-\tilde{h}_{\mathrm{ex}}\right\|_{H^{1}\left(B_{\tilde{x}_{\varepsilon}}^{1}\right)}^{2} & +\pi \tilde{N}\left|\log \varepsilon^{\prime}\right| \\
& +\tilde{h}_{\mathrm{ex}}\left|\omega_{\tilde{\varepsilon}}\right|\left(\int W_{U}(j) d \tilde{P}(j)+\frac{\gamma}{2 \pi}+o(1),\right)
\end{aligned}
\]
where \(h_{\tilde{\varepsilon}, \tilde{N}}\) is the solution of the obstacle problem (1.35), replacing \(\Omega\) with \(B_{\tilde{x}_{\varepsilon}}^{1}, h_{\mathrm{ex}}\) with \(\tilde{h}_{\mathrm{ex}}\) and \(\varepsilon\) with \(\tilde{\varepsilon}\); and \(\mu_{\tilde{\varepsilon}, \tilde{N}}=-\Delta h_{\tilde{\varepsilon}, \tilde{N}}+h_{\tilde{\varepsilon}, \tilde{N}}, \omega_{\tilde{\varepsilon}}=\operatorname{Supp}\left(\mu_{\tilde{\varepsilon}, \tilde{N}}\right)\). We can further check, since \(\tilde{h}_{\mathrm{ex}}=|\log \tilde{\varepsilon}|^{4}\), that from (5.19), (5.26) in Proposition 5.6, we have, as \(\tilde{\varepsilon} \rightarrow 0\),
\[
\left|\omega_{\tilde{\varepsilon}}\right|=\left|B_{1}\right|+o(1) \quad\left\|h_{\tilde{\varepsilon}, \tilde{N}}-\tilde{h}_{\mathrm{ex}}\right\|_{H^{1}}^{2}+\pi \tilde{N}\left|\log \varepsilon^{\prime}\right|=\frac{1}{2} \tilde{h}_{\mathrm{ex}}\left|B_{1}\right|\left|\log \varepsilon^{\prime}\right|+o\left(\tilde{h}_{\mathrm{ex}}\right) .
\]

In (6.52), \(\tilde{P}\) is such that \(\tilde{P}\)-a.e. \(j \in \mathcal{A}_{1}\), and is the limit of the probability measures \(\left\{P_{\tilde{\varepsilon}}\right\}_{\varepsilon}\). Using Remark 6.4, the measure \(\tilde{P}\) is the limit of the image of the normalized Lebesgue measure on \(\omega_{\tilde{\varepsilon}}\) by \(\varphi: x \mapsto j\left(u_{x}, A_{x}\right)\), where
\[
u_{x}(y)=\tilde{u}_{\varepsilon}\left(x+\ell_{\varepsilon} y\right)=u_{\varepsilon}\left(\sigma x+\ell_{\varepsilon} y\right), \quad A_{x}(y)=\ell_{\varepsilon} \tilde{A}_{\varepsilon}\left(x+\ell_{\varepsilon} y\right)=\ell_{\varepsilon} u_{\varepsilon}\left(\sigma x+\ell_{\varepsilon} y\right),
\]
while \(P_{\varepsilon}\) is the image of the normalized Lebesgue measure on \(B_{\tilde{x}_{\varepsilon}}^{\sigma}\) by the usual blow-up map \(x \mapsto j_{\varepsilon}^{\prime}(x+\cdot)\) which, changing the variable to \(\tilde{x}\), is equal to the image of the normalized Lebesgue measure on \(B_{\tilde{x}_{\varepsilon}}^{1}\) by \(\varphi\). From \(\left|\omega_{\tilde{\varepsilon}}\right| \sim\left|B_{1}\right|\) and \(\omega_{\tilde{\varepsilon}} \subset B_{\tilde{x}_{\varepsilon}}^{1}\), we then deduce that \(\left\{P_{\varepsilon}\right\}_{\varepsilon}\) and \(\left\{P_{\tilde{\varepsilon}}\right\}_{\varepsilon}\) have the same limit, i.e. that \(\tilde{P}=P\). Then (6.52), (6.53) yield
\[
\tilde{G}_{\varepsilon}\left(\tilde{u}_{\varepsilon}, \tilde{A}_{\varepsilon}, B_{1}^{\tilde{x}_{\varepsilon}}\right) \geq \frac{1}{2} \tilde{h}_{\mathrm{ex}}\left|B_{1}\right| \log \frac{1}{\tilde{\varepsilon} \sqrt{\tilde{h}_{\mathrm{ex}}}}+\tilde{h}_{\mathrm{ex}}\left|B_{1}\right|\left(\int W_{U}(j) d P(j)+\frac{\gamma}{2 \pi}\right)+o\left(\tilde{h}_{\mathrm{ex}}\right),
\]
where \(P=\lim _{\varepsilon} P_{\varepsilon}\) is concentrated on \(\mathcal{A}_{1}\). Then, from (6.51),
\[
\liminf _{\varepsilon \rightarrow 0} \frac{1}{h_{\mathrm{ex}}} \mathbf{f}_{\varepsilon}\left(P_{\varepsilon}\right) \geq \int W_{U}(j) d P(j)+\frac{\gamma}{2 \pi} .
\] \(\square\)

Step 4: \(\left\{Q_{\varepsilon}\right\}_{\varepsilon}\) is tight. A consequence of (6.54) and Proposition 4.1 below is that the function \(\mathbf{f}_{\varepsilon}\) is bounded below independently of \(\varepsilon\), thus the results of Section 2 apply. The measures \(Q_{\varepsilon}\) are regular from their definition hence given \(\delta>0\) there exists compact sets \(K_{\varepsilon}\) in \(\mathcal{P}\) such that \(Q_{\varepsilon}\left(K_{\varepsilon}\right)>1-\delta\), and since \(h_{\mathrm{ex}}{ }^{-1} \int \mathbf{f}_{\varepsilon}(P) d Q_{\varepsilon}(P)<C\) from (6.50) and the energy upper bound, we can also require that \(h_{\mathrm{ex}}{ }^{-1} \mathbf{f}_{\varepsilon}<1 / \delta\) on \(K_{\varepsilon}\).

Now assume \(P_{\varepsilon} \in K_{\varepsilon}\) for each \(\varepsilon>0\). Then \(\mathbf{f}_{\varepsilon}\left(P_{\varepsilon}\right) / h_{\mathrm{ex}}\) is bounded independently of \(\varepsilon\) and therefore from the previous step and after taking a subsequence, \(P_{\varepsilon} \rightarrow P\). This shows that the hypotheses of Lemma 2.1 are satisfied and thus that any subsequence of \(\left\{Q_{\varepsilon}\right\}_{\varepsilon}\) has a convergent subsequence. In addition, we deduce that \(Q\)-almost every \(P\) satisfies that \(P\)-almost every \(j \in \mathcal{A}_{1}\). \(\square\)

Step 5: Conclusion. Combining the convergence of \(\left\{Q_{\varepsilon}\right\}_{\varepsilon}\) and (6.54), we deduce with the help of Lemma 2.2 that
\[
\liminf _{\varepsilon \rightarrow 0} \frac{1}{h_{\mathrm{ex}}} \int \mathbf{f}_{\varepsilon}(P) d Q_{\varepsilon}(P) \geq \int\left(\int W_{U}(j) d P(j)\right) d Q(P)+\frac{\gamma}{2 \pi} .
\]
It remains to show that
\[
\int\left(\int W_{U}(j) d P(j)\right) d Q(P)=\int W_{U}(j) d \bar{P}(j)
\]
where \(\bar{P}=\lim _{\varepsilon} P_{\varepsilon}\) and \(P_{\varepsilon}\) is the push-forward of the normalized uniform measure on \(\omega_{\varepsilon}^{\prime}\) by the map \(x \mapsto j_{\varepsilon}^{\prime}(x+\cdot)\) where \(j_{\varepsilon}^{\prime}\) is the current defined from (6.10).

But, if \(\varphi\) is a continuous and bounded function on \(X\), by definition of \(Q_{\varepsilon}\) we have
\[
\int \varphi d P_{\varepsilon}=\int\left(\int \varphi d P\right) d Q_{\varepsilon}(P)+o(1)
\]
since \(\left|\omega_{\varepsilon}^{\prime}\right| \sim \Omega_{\sigma}\). Hence, passing to the limit, we find
\[
\int \varphi d \bar{P}=\int\left(\int \varphi d P\right) d Q(P)
\]
It is straightforward to check that this equality extends to positive measurable functions, and in particular to \(W\), which was proven to be measurable in Proposition 4.1. This proves (6.56). In addition since \(Q\) almost every \(P\) satisfies \(j \in \mathcal{A}_{1}\), and since \(\bar{P}=\int P d Q(P)\), we also have that \(\bar{P}\) almost every \(j \in \mathcal{A}_{1}\). Renaming \(\bar{P}\) by \(P\), and since \(\left|\Omega_{\sigma}\right| \sim|\Omega|\) as \(\varepsilon \rightarrow 0\), combining (6.50), (6.55) and (6.56) proves (6.47). \(\square\)

\subsection*{6.4 Proof of Theorem 5}

We may now combine the results of Propositions 6.3, 6.6, Lemma 5.8 and the upper bound of Theorem 7 below to prove Theorem 5.

Assertion 2 of the Theorem is part of Theorem 7 below.
For Assertion 1, in view of Remark 6.4, propositions 6.3 and 6.6 imply, for a suitable choice of \(N \in\left\{N_{0}^{-}, N_{0}^{+}\right\}\), the convergence of \(P_{\varepsilon}\) to a translation invariant measure \(P\) on \(L_{\text {loc }}^{p}\) such that (1.49) holds.

We next prove (1.50). We have seen in the subsections just above that the upper bound condition implies \(F_{\varepsilon}\left(u_{\varepsilon}, A_{1, \varepsilon}\right) \leq C h_{\mathrm{ex}}\left|\omega_{\varepsilon, N}\right|\) or, blowing-up, \(F_{\varepsilon}^{\prime}\left(u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}\right) \leq C\left|\omega_{\varepsilon}^{\prime}\right|\). We may write \(\mu\left(u_{\varepsilon}, A_{\varepsilon}\right)-\mu_{\varepsilon, N}=\operatorname{curl} j_{1, \varepsilon}+\alpha+\beta\), where
\[
\alpha=\operatorname{curl} A_{1, \varepsilon}-\mu_{\varepsilon, N}, \quad \beta=\mu\left(u_{\varepsilon}, A_{\varepsilon}\right)-\operatorname{curl} A_{1, \varepsilon}-\operatorname{curl} j_{1, \varepsilon} .
\]
From (6.12) we have \(\|\alpha\|_{L^{2}}^{2} \leq C\left(F_{\varepsilon}{ }^{\prime}+\left|\omega_{\varepsilon}^{\prime}\right|\right) \leq C h_{\mathrm{ex}}\left|\omega_{\varepsilon, N}\right|\), hence \(\|\alpha\|_{W^{-1, p}} \leq C \sqrt{N}\). The same bound holds for \(\beta\) from (5.33). Finally, from (6.12), we have \(\int\left|j^{\prime}\right|^{p} \leq C\left(F_{\varepsilon}^{\prime}+\left|\omega_{\varepsilon}^{\prime}\right|\right) \leq C N\). Rescaling this relation, we get
\[
\|j\|_{L^{p}(\Omega)} \leq h_{\mathrm{ex}}{ }^{\frac{1}{2}-\frac{1}{p}}\left\|j^{\prime}\right\|_{L^{p}\left(\Omega_{\varepsilon}^{\prime}\right)} \leq C h_{\mathrm{ex}}{ }^{\frac{1}{2}-\frac{1}{p}} N^{\frac{1}{p}} \leq C N^{\frac{1}{2}}
\]
where we have used the fact that \(N \leq \frac{h_{\mathrm{ex}}|\Omega|}{2 \pi} \leq C h_{\mathrm{ex}}\). Therefore \(\left\|\operatorname{curl} j_{1, \varepsilon}\right\|_{W^{-1, p}} \leq C \sqrt{N}\), which concludes the proof of (1.50).

It remains to prove the statement concerning minimizers \(\left\{\left(u_{\varepsilon}, A_{\varepsilon}\right)\right\}_{\varepsilon}\) of \(G_{\varepsilon}\). In the case of small applied fields \(h_{\mathrm{ex}} \leq \varepsilon^{-\beta}\), Corollary 7.1 gives \(G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right) \leq \min _{N \in\left\{N_{0}^{-}, N_{0}^{+}\right\}} G_{\varepsilon}^{N}+C N_{0}\) hence Proposition 6.3 applies. Comparing the lower bound (6.46) to the upper bound (7.2) in Theorem 7, we deduce that \(N\) minimizes the right-hand side and that
\[
\int W_{U}(j) d P(j) \leq \min _{\mathcal{A}_{m_{\lambda}}} W .
\]
Since \(P\) is supported on \(\mathcal{A}_{m_{\lambda}}\), we obtain that \(P\)-a.e. \(j\) minimizes \(W_{U}\) over \(\mathcal{A}_{m_{\lambda}}\). Since minimizers of \(W_{U}\) are independent of \(U\), we have the result.

In the case of large applied fields \(|\log \varepsilon|^{4} \ll \frac{1}{\varepsilon^{2}}\), Corollary 7.2 yields
\[
\min G_{\varepsilon} \leq \frac{h_{\mathrm{ex}}}{2}|\Omega|\left|\log \varepsilon^{\prime}\right|+|\Omega| h_{\mathrm{ex}}\left(\min _{\mathcal{A}_{1}} W+\frac{\gamma}{2 \pi}+o(1)\right),
\]
thus Proposition 6.6 applies and comparing the above to (6.47), we deduce that there is equality and that
\[
\int W_{U}(j) d P(j) \leq \min _{\mathcal{A}_{1}} W .
\]
We again deduce that \(P\)-almost every \(j\) minimizes \(W\) over \(\mathcal{A}_{1}\). From (5.26) in Proposition 5.6, we get that (1.49) holds.

Note that Theorem 5 implies Theorem 4 since, from (5.25) in Proposition 5.6, if \(h_{\mathrm{ex}}=\) \(\lambda|\log \varepsilon|\) with \(\lambda>\lambda_{\Omega}\) then \(G_{\varepsilon}^{N}-G_{\varepsilon}^{N_{0}}=O(1)\) as \(\varepsilon \rightarrow 0\).

Remark 6.7. If we had chosen from the beginning \(N=\bar{N}=\frac{1}{2 \pi} \nu_{\varepsilon}\left(\Omega_{\varepsilon}^{\prime}\right)\) as indicated in footnote in the proof of Proposition 6.1, the we would obtain the lower bound (1.49) with that \(\bar{N}\). Combining with the upper bound of Theorem 7 we may deduce that \(G_{\varepsilon}^{\bar{N}}=\min _{N \in \mathbb{N}} G_{\varepsilon}^{N}+\) \(o(\bar{N})+o\left(N_{0}\right)\). A careful examination of the variation of \(G_{\varepsilon}^{N}\) with \(N\), based on Lemma 5.4 should then allow to obtain that \(\bar{N}=N_{0}^{-}\)or \(N_{0}^{+}\)up to an error which is quantified by the examination of the growth of \(G_{\varepsilon}^{N}=G_{\varepsilon}^{N_{0}}\) (this is quite delicate, though). We expect this error to be 0 for small enough applied fields, in particular for \(h_{\mathrm{ex}}<H_{c_{1}}+O(\sqrt{|\log \varepsilon|})\).

\section*{7 Upper bound}

In this section, we use the notation of Section 5, in particular the definitions of \(h_{\varepsilon, N}, \omega_{\varepsilon, N} \ldots\) can be found there. We make here, and here only, the assumption that \(\Omega\) is convex. This guarantees the smoothness of the solutions to the obstacle problem (A.1), see below. We do not believe this is a serious restriction, but the possible presence of cusps in the coincidence set would certainly add technical difficulties to our construction.

We prove the upper bound matching the lower bound of Theorem 5 (recall the definition of \(G_{\varepsilon}^{N}\) in (1.41)):

Theorem 7. Assume that \(\Omega\) is convex and that (1.48) holds. Then for any family of integers \(\{N\}\) depending on \(\varepsilon\) and satisfying
\[
1 \ll N \leq \frac{|\Omega| h_{\mathrm{ex}}}{2 \pi}, \quad \text { as } \varepsilon \rightarrow 0
\]
the following holds:
\begin{itemize}
\item[1.] There exists \(\left(u_{\varepsilon}, A_{\varepsilon}\right)\) such that, as \(\varepsilon \rightarrow 0\),
\[
G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right) \leq G_{\varepsilon}^{N}+N\left(\frac{2 \pi}{m_{\lambda}} \min _{\mathcal{A}_{m_{\lambda}}} W+\gamma+o(1)\right),
\]
where \(\lambda \in\left[\lambda_{\Omega},+\infty\right]\) is the limit of \(h_{\mathrm{ex}} /|\log \varepsilon|\) as \(\varepsilon \rightarrow 0\), where \(\mathcal{A}_{m_{\lambda}}\) is as in Definition 1.1, and where \(\varepsilon^{\prime}=\varepsilon \sqrt{h_{\mathrm{ex}}}\).
\item[2.] Let \(1<p<2\) be given. For any probability \(P\) on \(L_{\mathrm{loc}}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)\) which is invariant under the action of translations and concentrated on \(\mathcal{A}_{m_{\lambda}}\), there exists \(\left(u_{\varepsilon}, A_{\varepsilon}\right)\) such that, letting \(P_{\varepsilon}\) be the push-forward of the normalized Lebesgue measure on \(\omega_{\varepsilon, N}\) by the map \(x \mapsto \frac{1}{\sqrt{h_{\mathrm{ex}}}} j\left(u_{\varepsilon}, A_{\varepsilon}\right)\left(x+\frac{}{\sqrt{h_{\mathrm{ex}}}}\right)\), we have as \(\varepsilon \rightarrow 0, P_{\varepsilon} \rightarrow P\) weakly and
\[
G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right) \leq G_{\varepsilon}^{N}+N\left(\frac{2 \pi}{m_{\lambda}} \int W_{K}(j) d P(j)+\gamma+o(1)\right) .
\]
\end{itemize}

Corollary 7.1. Under the same assumptions, we have
\[
\min G_{\varepsilon} \leq \min _{N \in\left\{N_{0}^{-}, N_{0}^{+}\right\}} G_{\varepsilon}^{N}+C N_{0} \leq C h_{\mathrm{ex}}\left|\log \varepsilon^{\prime}\right| .
\]
Proof. To obtain an upper bound, we apply the result above with \(N=N_{0}^{-}\)and \(N=N_{0}^{+}\) (recall that \(N_{0}\) is not necessarily an integer) and use (5.25) in Proposition 5.6. \(\square\)

Corollary 7.2. Under the same assumptions, if \(|\log \varepsilon|^{4} \ll h_{\mathrm{ex}} \ll \frac{1}{\varepsilon^{2}}\), we have
\[
\min G_{\varepsilon} \leq \frac{1}{2}|\Omega| h_{\mathrm{ex}}\left|\log \varepsilon^{\prime}\right|+h_{\mathrm{ex}}|\Omega|\left(\min _{\mathcal{A}_{1}} W+\frac{\gamma}{2 \pi}+o(1)\right) .
\]
Proof. This follows from (7.2) applied with \(N=N_{0}^{-}\), (5.26) in Proposition 5.6, \(\left|\omega_{\varepsilon, N}\right| \leq|\Omega|\) and \(\lambda=+\infty\). \(\square\)

We now prove Theorem 7.

\subsection*{7.1 Properties of \(\omega_{\varepsilon, N}\)}

The convexity of \(\Omega\) guarantees that the coincidence sets \(\left\{\omega_{m}\right\}_{m}\) for the minimizers of (A.1) are convex (Friedman-Phillips, [FP], see also [Ka], [DM]). Then the density criterion of Caffarelli [Caf] and regularity improvement of Kinderlehrer-Nirenberg [KN] and Isakov [Is] imply that it is in fact analytic for any \(m\). We state a density estimate which is uniform with respect to \(m \in\left(\underline{h}_{0}, 1\right]\). This is the only place where we use the assumption that \(\Omega\) is convex.

Lemma 7.3. Assume \(\Omega\) is convex (so that (1.31) is satisfied), and let \(L_{m}\) be as in Proposition A.1. Then there exists \(\alpha>0\) and \(r_{0}>0\) such that for any \(m \in\left(\underline{h}_{0}, 1\right]\), any \(r<r_{0}\), and any \(x \in \omega_{m}\)
\[
\frac{\left|\omega_{m} \cap B\left(x, L_{m} r\right)\right|}{\left|B\left(x, L_{m} r\right)\right|} \geq \alpha .
\]
Proof. We call \(d(r)\) the density ratio above. Since \(\omega_{m}\) is convex, \(r \mapsto d(r)\) is decreasing. But from Proposition A.1, the diameter of \(\omega_{m}\) is bounded by \(C L_{m}\) and \(\left|\omega_{m}\right| \geq c L_{m}^{2}\), where \(c, C>0\) are independent of \(m \in\left(\underline{h}_{0}, 1\right]\). Therefore \(d(C) \geq c / C^{2}\). Letting \(\alpha=c / C^{2}\) and \(r_{0}=C\) proves the lemma. \(\square\)

Now assume the hypothesis of Theorem 7 are satisfied. Then Lemma 5.1 applies and \(\mu_{\varepsilon, N}:=-\Delta h_{\varepsilon, N}+h_{\varepsilon, N}=m_{\varepsilon, N} h_{\mathrm{ex}} \mathbf{1}_{\omega_{\varepsilon, N}}\) where \(m_{\varepsilon, N}\) satisfies (5.2) and \(m_{\varepsilon, N} h_{\mathrm{ex}}\left|\omega_{\varepsilon, N}\right|=2 \pi N\). Let
\[
\ell_{\varepsilon}^{\prime}=\frac{1}{\sqrt{m_{\varepsilon, N} h_{\mathrm{ex}}}} .
\]
We have \(\left(\ell_{\varepsilon}^{\prime}\right)^{-2}\left|\omega_{\varepsilon, N}\right| \in 2 \pi \mathbb{N}\).
Rescaling the previous lemma we find
Corollary 7.4. There exists \(\alpha>0\) such that for any \(R>0\), any \(\varepsilon\) small enough depending on \(R\), and \(x \in \omega_{\varepsilon, N}\) we have \(\left|\omega_{\varepsilon, N} \cap B\left(x, R \ell_{\varepsilon}^{\prime}\right)\right| \geq \alpha\left|B\left(x, R \ell_{\varepsilon}^{\prime}\right)\right|\).

Proof. From Proposition 5.6 we have \(\ell_{\varepsilon}^{\prime} \ll L_{\varepsilon}\), where \(L_{\varepsilon}\) is the value of \(L_{m}\) corresponding to \(m=m_{\varepsilon, N}\). Thus, if \(\varepsilon\) is small enough, we have \(R \ell_{\varepsilon}^{\prime} \leq r_{0} L_{\varepsilon}\), and the previous lemma applies. \(\square\)

\subsection*{7.2 Definition of the test current}

The construction follows similar lines as [SS4], Chapters 7 and 10, but the estimates must be more precise as only an error of \(o(1)\) per vortex is allowed. From now on we assume (1.31), (1.48) and (7.1). We write for simplicity \(\omega_{\varepsilon}\) instead of \(\omega_{\varepsilon, N}\) and \(m_{\varepsilon}\) instead of \(m_{\varepsilon, N}\).

Let \(R \in 4 \pi \mathbb{N}\) be given. We tile \(\mathbb{R}^{2}\) in the obvious way by a collection \(\left\{\mathcal{K}_{i}\right\}_{i}\) of squares of sidelength \(2 R \ell_{\varepsilon}^{\prime}\). We let
\[
I=\left\{i, \mathcal{K}_{i} \subset \omega_{\varepsilon}, \operatorname{dist}\left(\mathcal{K}_{i}, \partial \omega_{\varepsilon}\right) \geq \ell_{\varepsilon}^{\prime}\right\}, \quad \tilde{\omega}_{\varepsilon}=\cup_{i \in I} \mathcal{K}_{i} \quad \hat{\omega}_{\varepsilon}=\omega_{\varepsilon} \backslash \tilde{\omega}_{\varepsilon} .
\]
To prove the first item of the theorem, we apply Corollary 4.4 to a minimizer of \(W\) to find \(j_{R}\) in \(K_{R}\) such that \(j_{R} \cdot \tau\) on \(\partial K_{R}\) where \(K_{R}=[-R, R]^{2}\). To prove the second item, let \(P\) concentrated on \(\mathcal{A}_{m_{\lambda}}\) be given, and let us define \(\bar{P}\) to be the push-forward of \(P\) under the rescaling \(j \mapsto \frac{1}{\sqrt{m_{\lambda}}} j\left(\frac{\cdot}{\sqrt{m_{\lambda}}}\right)\). Then \(\bar{P}\) is concentrated on \(\mathcal{A}_{1}\) and from (1.9), we have
\[
\int W_{K}(j) d \bar{P}(j)=\frac{1}{m_{\lambda}} \int W_{K}(j) d P(j)+\frac{1}{4} \log m_{\lambda}
\]

We then apply Corollary 4.5 to the probability \(\bar{P}\), it gives again a \(j_{R}\) in \(K_{R}\) such that \(j_{R} \cdot \tau=0\) on \(\partial K_{R}\). We continue the construction in the same way in either of these two cases.

We next extend \(j_{R}\) by periodicity to \(\mathbb{R}^{2}\) and, denoting by \(c_{0}\) the center of \(\mathcal{K}_{i_{0}}\), where \(i_{0} \in I\) is arbitrary, we let
\[
\tilde{\jmath}_{\varepsilon}(x)= \begin{cases}\frac{1}{\ell_{\varepsilon}^{\prime}} j_{R}\left(\frac{x-c_{0}}{\ell_{\varepsilon}^{\prime}}\right) & \text { in } \tilde{\omega}_{\varepsilon} \\ 0 & \text { in } \mathbb{R}^{2} \backslash \tilde{\omega}_{\varepsilon} .\end{cases}
\]
In particular, letting \(\widetilde{\Lambda}=\left(c_{0}+\ell_{\varepsilon}^{\prime} \Lambda_{R}\right) \cap \tilde{\omega}_{\varepsilon}\), where \(\Lambda_{R}\) denotes the support of \(\nu_{R}\), and since \(\tilde{\jmath}_{\varepsilon} \cdot \tau=0\) on \(\partial \tilde{\omega}_{\varepsilon}\), we have
\[
\operatorname{curl} \tilde{\jmath}_{\varepsilon}=2 \pi \sum_{p \in \widetilde{\Lambda}} \delta_{p}-m_{\varepsilon} h_{\mathrm{ex}} \mathbf{1}_{\tilde{\omega}_{\varepsilon}}, \quad \text { in } \mathbb{R}^{2}
\]

