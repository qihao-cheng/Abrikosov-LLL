We define a current \(\hat{\jmath}_{\varepsilon}\) as follows. First we note that since \(\left|\mathcal{K}_{i}\right|,\left|\omega_{\varepsilon}\right| \in 2 \pi \ell_{\varepsilon}^{\prime 2} \mathbb{N}\), we have \(\left|\hat{\omega}_{\varepsilon}\right| \in 2 \pi \ell_{\varepsilon}^{\prime 2} \mathbb{N}\). Then, using Corollary 7.4 we may - we omit the cumbersome details - find disjoint measurable sets \(\mathcal{C}_{1}, \ldots, \mathcal{C}_{n}\) and \(y_{i} \in \mathcal{C}_{i}\) such that, for some \(c, C>0\) independent of \(R, \varepsilon\),
\[
\mathbf{1}_{\hat{\omega}_{\varepsilon}}=\sum_{i} \mathbf{1}_{\mathcal{C}_{i}}, \quad\left|\mathcal{C}_{i}\right|=2 \pi \ell_{\varepsilon}^{\prime 2}, \quad B\left(y_{i}, c \ell_{\varepsilon}^{\prime}\right) \subset \mathcal{C}_{i} \subset B\left(y_{i}, C \ell_{\varepsilon}^{\prime}\right) .
\]
We let \(j_{i}=-\nabla^{\perp} f_{i}\), where
\[
\begin{cases}-\Delta f_{i}=2 \pi \delta_{y_{i}}-m_{\varepsilon} h_{\mathrm{ex}} \mathbf{1}_{C_{i}} & \text { in } B\left(y_{i}, C \ell_{\varepsilon}^{\prime}\right) \\ \partial_{\nu} f_{i}=0 & \text { on } \partial B\left(y_{i}, C \ell_{\varepsilon}^{\prime}\right),\end{cases}
\]
and then, letting \(j_{i}=0\) on \(\mathbb{R}^{2} \backslash B\left(y_{i}, C \ell_{\varepsilon}^{\prime}\right)\), we let \(\hat{\jmath}_{\varepsilon}=\sum_{i=1}^{n} j_{i}\). We have, letting \(\widehat{\Lambda}=\) \(\left\{y_{1}, \ldots, y_{n}\right\}\),
\[
\operatorname{curl} \hat{\jmath}_{\varepsilon}=2 \pi \sum_{p \in \widehat{\Lambda}} \delta_{p}-m_{\varepsilon} h_{\mathrm{ex}} \mathbf{1}_{\hat{\omega}_{\varepsilon}} .
\]
Finally we let \(j_{\varepsilon}=\tilde{\jmath}_{\varepsilon}+\hat{\jmath}_{\varepsilon}, \Lambda=\widetilde{\Lambda} \cup \widehat{\Lambda}\). We have
Proposition 7.5. The current \(j_{\varepsilon}\) satisfies
\[
\begin{cases}\operatorname{curl} j_{\varepsilon}=2 \pi \sum_{p \in \Lambda} \delta_{p}-h_{\mathrm{ex}} m_{\varepsilon} \mathbf{1}_{\omega_{\varepsilon}} & \text { in } \mathbb{R}^{2} \\ j_{\varepsilon}=0 & \text { on } \mathbb{R}^{2} \backslash \Omega .\end{cases}
\]
Moreover
\[
\limsup _{\eta \rightarrow 0} \frac{1}{m_{\varepsilon} h_{\mathrm{ex}}\left|\omega_{\varepsilon}\right|}\left(\frac{1}{2} \int_{\Omega \backslash \cup_{p \in \Lambda} B\left(p, \eta \ell_{\varepsilon}^{\prime}\right)}\left|j_{\varepsilon}\right|^{2}+\pi \# \Lambda \log \eta\right) \leq \frac{W\left(j_{R}, \mathbf{1}_{K_{R}}\right)}{R^{2}}+o_{\varepsilon}(1),
\]
where \(\lim _{\varepsilon \rightarrow 0} o_{\varepsilon}(1)=0\).
Finally, there exists \(\eta_{0}>0\) such that for any \(\varepsilon\) small enough, any \(p \in \Lambda\) and any \(q \in\) \([1,+\infty)\) we have
\[
\left\|j_{\varepsilon}-\nabla^{\perp} \log |\cdot-p|\right\|_{L^{q}\left(B\left(p, \eta_{0} \ell_{\varepsilon}^{\prime}\right)\right)} \leq C_{q} \ell_{\varepsilon}^{\prime \frac{2}{q}-1} .
\]

Proof. The fact that \(\operatorname{curl} j_{\varepsilon}=2 \pi \sum_{p \in \Lambda} \delta_{p}-h_{\mathrm{ex}} m_{\varepsilon}\) is obvious, and \(j_{\varepsilon}=0\) on \(\Omega^{c}\) follows from the definition of \(j_{\varepsilon}\) and the fact that \(d\left(\omega_{\varepsilon}, \Omega^{c}\right) \geq C \ell_{\varepsilon}^{\prime}\) if \(\varepsilon\) is small enough. This is a consequence of the fact that on \(\omega_{\varepsilon}\) we have \(h_{\varepsilon, N}=m_{\varepsilon, N} h_{\mathrm{ex}}\) while on \(\partial \Omega\) we have \(h_{\varepsilon, N}=h_{\mathrm{ex}}\). The difference is
\[
\Delta=h_{\mathrm{ex}}\left(m_{0, \varepsilon}-m_{\varepsilon, N}+1-m_{0, \varepsilon}\right)=c_{\varepsilon, N}+\frac{1}{2}\left|\log \varepsilon^{\prime}\right| \approx \frac{1}{2}\left|\log \varepsilon^{\prime}\right|,
\]
using (5.12). It follows using (5.20) that \(d\left(\omega_{\varepsilon}, \Omega^{c}\right) \geq \sqrt{\left|\log \varepsilon^{\prime}\right| / h_{\mathrm{ex}}} \gg \ell_{\varepsilon}^{\prime}\).
We estimate \(\hat{\jmath}_{\varepsilon}\). From (7.6), \(f_{i}(y)=-\log \left|y-y_{i}\right|+g_{i}\left(\left(y-y_{i}\right) / \ell_{\varepsilon}^{\prime}\right)\), where \(g_{i}\) solves \(\Delta g_{i}(x)=\mathbf{1}_{\mathcal{C}_{i}}\left(y_{i}+\ell_{\varepsilon}^{\prime} x\right)\) in \(B(0, C)\) and \(\partial_{\nu} g_{i}=0\) on \(\partial B(0, C)\). Since \(\mathbf{1}_{\mathcal{C}_{i}} \in L^{\infty}\), elliptic regularity implies that \(\left\|\nabla g_{i}\right\|_{L^{q}} \leq C_{q}\) for every \(q \in[1,+\infty)\). We easily deduce that
\[
\left\|j_{i}-\nabla^{\perp} \log \left|\cdot-y_{i}\right|\right\|_{L^{q}\left(B\left(y_{i}, C \ell_{\varepsilon}^{\prime}\right)\right)} \leq C_{q} \ell_{\varepsilon}^{\prime^{\frac{2}{q}}-1} .
\]
Since \(j_{i}=0\) outside \(B\left(y_{i}, C \ell_{\varepsilon}^{\prime}\right)\) we deduce
\[
\left\|j_{i}\right\|_{L^{q}\left(\mathbb{R}^{2} \backslash B\left(y_{i}, c \ell_{\varepsilon}^{\prime}\right)\right)} \leq C_{q} \ell_{\varepsilon}^{\prime \frac{2}{q}-1}\left(1+c^{2-q}\right),
\]
\[
\left\|j_{i}\right\|_{L^{2}\left(\mathbb{R}^{2} \backslash B\left(y_{i}, c \ell_{\varepsilon}^{\prime}\right)\right)} \leq C\left(1+\log \frac{1}{c}\right) .
\]
Then we compute estimates for \(\tilde{\jmath}_{\varepsilon}\). Since \(j_{R}\) is defined independently of \(\varepsilon\), there exists \(\eta_{0}>0\) (depending on \(R\) ) which bounds from below the distances between the points in \(\Lambda_{R}\) and between \(\Lambda_{R}\) and \(\partial K_{R}\). Since \(\operatorname{div} j_{R}=0\) in \(K_{R}\) we have that \(\left\|j_{R}-\nabla^{\perp} \log |\cdot-y|\right\|_{L^{q}\left(B\left(y, \eta_{0}\right)\right)} \leq C_{q}\) for any \(y \in \Lambda_{R}\) and moreover \(j_{R} \in C_{\text {loc }}^{\infty}\left(K_{R} \backslash \Lambda_{R}\right)\). It follows that \(\forall y \in \widetilde{\Lambda}\) and \(\forall q \in[1,+\infty)\) we have
\[
\left\|\tilde{\jmath}_{\varepsilon}-\nabla^{\perp} \log \mid \cdot-y\right\|_{L^{q}\left(B\left(y, \eta_{0} \ell_{\varepsilon}^{\prime}\right)\right)} \leq C_{q} \ell_{\varepsilon}^{\prime \frac{2}{q}-1} .
\]
Moreover, since \(j_{R}\) is uniformly locally bounded in \(L^{q^{\prime}}\), for every \(q^{\prime} \in[1,2)\), we have for every \(x \in \mathbb{R}^{2}\) and every \(M>0\)
\[
\left\|\tilde{\jmath}_{\varepsilon}\right\|_{L^{q^{\prime}}\left(B\left(x, M \ell_{\varepsilon}^{\prime}\right)\right)} \leq C_{q^{\prime}} M^{\frac{2}{q^{\prime}}} \ell_{\varepsilon}^{\prime \frac{2}{q^{\prime}}-1} .
\]

We are ready to derive estimates for \(j_{\varepsilon}=\tilde{\jmath}_{\varepsilon}+\sum_{i=1}^{n} j_{i}\). First we note that from (7.5) we have that \(\left|y_{i}-y_{j}\right|\) and \(d\left(y_{i}, \tilde{\omega}_{\varepsilon}\right)\) are bounded below by \(c \ell_{\varepsilon}^{\prime}\), if \(i \neq j\), therefore since \(\operatorname{Supp} j_{i} \subset B\left(y_{i}, C \ell_{\varepsilon}^{\prime}\right)\) and \(\operatorname{Supp} \tilde{\jmath}_{\varepsilon} \subset \tilde{\omega}_{\varepsilon}\) the overlap number of the supports of \(\tilde{\jmath}_{\varepsilon}\) and the \(j_{i}\) 's is bounded by a constant \(C\) independent of \(R, \varepsilon\). Moreover \(\tilde{\omega}_{\varepsilon}\) is included in the complement of \(\cup_{i} B\left(y_{i}, c \ell_{\varepsilon}^{\prime}\right)\).

We have \(\int_{\mathbb{R}^{2}} \hat{\jmath}_{\varepsilon} \cdot \tilde{\jmath}_{\varepsilon}=\sum_{i} \int_{\mathbb{R}^{2}} j_{i} \cdot \tilde{\jmath}_{\varepsilon}\), but the number of \(i\) 's for which the integrals above are nonzero is bounded by \(C \frac{\left|\operatorname{Supp} \tilde{\jmath}_{\varepsilon} \cap \operatorname{Supp} \hat{\jmath}_{\varepsilon}\right|}{\ell_{\varepsilon}^{\prime 2}}\) since \(\operatorname{Supp} \tilde{\jmath}_{\varepsilon} \cap \operatorname{Supp} \hat{\jmath}_{\varepsilon} \subset\left\{d\left(x, \omega_{\varepsilon}^{c}\right) \leq C \ell_{\varepsilon}^{\prime}\right\}\) and using Proposition 5.6, item 4. Applying Hölder's inequality to each of these nonzero integrals, and using (7.11), (7.14), we deduce
\[
\int_{\mathbb{R}^{2}} \hat{\jmath}_{\varepsilon} \cdot \tilde{\jmath}_{\varepsilon} \leq C \frac{\left|\operatorname{Supp} \tilde{\jmath}_{\varepsilon} \cap \operatorname{Supp} \hat{\jmath}_{\varepsilon}\right|}{\ell_{\varepsilon}^{\prime 2}} \times C_{q} \ell_{\varepsilon}^{\prime \frac{2}{q}-1} \times C_{q^{\prime}} \ell_{\varepsilon}^{\prime \frac{2}{q^{\prime}}-1} \leq C m_{\varepsilon} h_{\mathrm{ex}} o_{\varepsilon}(1),
\]

Note that still from Proposition 5.6, item 4, \(\left|\hat{\omega}_{\varepsilon}\right|=o_{\varepsilon}(1)\left|\omega_{\varepsilon}\right|\) and, since \(\# \widehat{\Lambda}=\ell_{\varepsilon}^{\prime-2}(2 \pi)^{-1}\left|\hat{\omega}_{\varepsilon}\right|\) and from (7.10) applied with \(q=2\) and (7.12), we deduce
\[
\left.\left.\left|\frac{1}{2} \int_{\mathbb{R}^{2} \backslash \cup_{p \in \widehat{\Lambda}} B\left(p, \eta \ell_{\varepsilon}^{\prime}\right)}\right| \widehat{\jmath}_{\varepsilon}\right|^{2}+\pi \# \widehat{\Lambda} \log \eta\left|\leq C \# \widehat{\Lambda} \leq C m_{\varepsilon} h_{\mathrm{ex}}\right| \hat{\omega}_{\varepsilon}\left|=o_{\varepsilon}(1) h_{\mathrm{ex}}\right| \omega_{\varepsilon} \right\rvert\, .
\]
Also, since by definition
\[
W\left(j_{R}, \mathbf{1}_{K_{R}}\right)=\lim _{\eta \rightarrow 0}\left(\frac{1}{2} \int_{K_{R} \backslash \cup_{p \in \Lambda_{R}} B(p, \eta)}\left|j_{R}\right|^{2}+\pi \#\left(\Lambda_{R} \cap K_{R}\right) \log \eta\right),
\]
we have, multiplying by the number of squares in \(\tilde{\omega}_{\varepsilon}\), which is \(\left|\tilde{\omega}_{\varepsilon}\right| \ell_{\varepsilon}^{\prime-2} / R^{2}=h_{\mathrm{ex}} m_{\varepsilon}\left|\tilde{\omega}_{\varepsilon}\right| / R^{2}\), that
\[
\lim _{\eta \rightarrow 0} \frac{1}{m_{\varepsilon} h_{\mathrm{ex}}\left|\tilde{\omega}_{\varepsilon}\right|}\left(\frac{1}{2} \int_{\mathbb{R}^{2} \backslash \cup_{p \in \widetilde{\Lambda}} B\left(p, \eta \ell_{\varepsilon}^{\prime}\right)}\left|\tilde{\jmath}_{\varepsilon}\right|^{2}+\pi \# \widetilde{\Lambda} \log \eta\right)=\frac{W\left(j_{R}, \mathbf{1}_{K_{R}}\right)}{R^{2}},
\]
and the limit is uniform in \(\varepsilon\) since, despite the notation, the left-hand side only depends on \(R\). From (7.15), (7.16) and (7.17) we deduce
\[
\limsup _{\eta \rightarrow 0} \frac{1}{m_{\varepsilon} h_{\mathrm{ex}}\left|\omega_{\varepsilon}\right|}\left(\frac{1}{2} \int_{\mathbb{R}^{2} \backslash \cup_{p \in \Lambda} B\left(p, \eta \ell_{\varepsilon}^{\prime}\right)}\left|j_{\varepsilon}\right|^{2}+\pi \# \Lambda \log \eta\right) \leq\left(\frac{W\left(j_{R}, \mathbf{1}_{K_{R}}\right)}{R^{2}} \frac{\left|\tilde{\omega}_{\varepsilon}\right|}{\left|\omega_{\varepsilon}\right|}+o_{\varepsilon}(1)\right),
\]
and this holds uniformly in \(\varepsilon\). Since \(\left|\hat{\omega}_{\varepsilon}\right|=o_{\varepsilon}(1)\left|\omega_{\varepsilon}\right|\), which implies that \(\left|\tilde{\omega}_{\varepsilon}\right|=\left(1-o_{\varepsilon}(1)\right)\left|\omega_{\varepsilon}\right|\), we obtain (7.8). Then (7.9) follows from (7.10), (7.13). \(\square\)

\subsection*{7.3 Definition of the test-configuration}

We next find \(A_{1, \varepsilon}\) such that \(\operatorname{curl} A_{1, \varepsilon}=m_{\varepsilon} h_{\mathrm{ex}} \mathbf{1}_{\omega_{\varepsilon}}=\mu_{\varepsilon, N}\), and set
\[
A_{\varepsilon}=A_{1, \varepsilon}+\nabla^{\perp} h_{\varepsilon, N} .
\]
To define \(u_{\varepsilon}\), we start by defining its phase \(\varphi_{\varepsilon}\) by requiring
\[
\nabla \varphi_{\varepsilon}=A_{1, \varepsilon}+j_{\varepsilon} .
\]
Indeed, denoting by \(\Theta\) the phase of \(\prod_{p \in \Lambda} \frac{z-p}{|z-p|}\), we have by (7.7)
\[
\operatorname{curl}\left(A_{1, \varepsilon}+j_{\varepsilon}-\nabla \Theta\right)=\mu_{\varepsilon, N}+2 \pi \sum_{p \in \Lambda} \delta_{p}-m_{\varepsilon} h_{\mathrm{ex}} \mathbf{1}_{\omega_{\varepsilon}}-2 \pi \sum_{p \in \Lambda} \delta_{p}=0,
\]
therefore \(A_{1, \varepsilon}+j_{\varepsilon}-\nabla \Theta\) is the gradient of a function \(\psi\), we may then let \(\varphi_{\varepsilon}=\Theta+\psi\), this function is well-defined modulo \(2 \pi\) in \(\Omega \backslash \Lambda\) and satisfies (7.18). Hence \(e^{i \varphi_{\varepsilon}}\) is well-defined in \(\Omega \backslash \Lambda\) and \(\nabla \varphi_{\varepsilon}=A_{1, \varepsilon}+j_{\varepsilon}\).

Fixing \(M>1\), we then define
\[
\begin{gathered}
u_{\varepsilon}(x)=e^{i \varphi_{\varepsilon}(x)} \quad \text { in } \Omega \backslash \cup_{p \in \Lambda} B(p, M \varepsilon) \\
u_{\varepsilon}(x)=\frac{1}{f(M)} f\left(\frac{|x-p|}{\varepsilon}\right) e^{i \varphi(x)} \text { in } B(p, M \varepsilon),
\end{gathered}
\]
where \(f\) is the modulus of the unique radial degree-one vortex \(u_{0}(r, \theta)=f(r) e^{i \theta}\) (see [BBH, Mi, HH]). \(f\) is increasing from 0 to \(M\), so that in particular we deduce \(\left|u_{\varepsilon}\right| \leq 1\) everywhere.

This construction is possible since, for fixed \(R\), the distances between the points in \(\Lambda\) are bounded below by \(\eta_{0} \ell_{\varepsilon}^{\prime}\) (for some \(\eta_{0}\) possibly smaller than the one used before) and \(\ell_{\varepsilon}^{\prime}=\frac{1}{\sqrt{m_{\varepsilon} h_{\mathrm{ex}}}} \gg \varepsilon\) since we assume \(h_{\mathrm{ex}} \ll \frac{1}{\varepsilon^{2}}\). The test-configuration ( \(u_{\varepsilon}, A_{\varepsilon}\) ) is now defined and there remains to evaluate its energy and show that it satisfies (7.2), respectively (7.3).

\subsection*{7.4 Splitting of the energy of ( \(u_{\varepsilon}, A_{\varepsilon}\) )}

According to Proposition 5.3, we have the relation
\[
G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right)=G_{\varepsilon}^{N}+F_{\varepsilon}\left(u_{\varepsilon}, A_{1, \varepsilon}\right)-\int_{\Omega}\left(1-\left|u_{\varepsilon}\right|^{2}\right)\left|\nabla h_{\varepsilon, N}\right|^{2},
\]
where
\[
\begin{aligned}
F_{\varepsilon}\left(u_{\varepsilon}, A_{1, \varepsilon}\right)=\frac{1}{2} \int_{\Omega}\left|\nabla_{A_{1, \varepsilon}} u\right|^{2} & +\left(\operatorname{curl} A_{1, \varepsilon}-\mu_{\varepsilon, N}\right)^{2}+\frac{\left(1-\left|u_{\varepsilon}\right|^{2}\right)^{2}}{2 \varepsilon^{2}} \\
& \quad+\int_{\Omega}\left(h_{\varepsilon, N}-h_{\mathrm{ex}}-c_{\varepsilon, N}\right) \mu\left(u_{\varepsilon}, A_{1, \varepsilon}\right)+c_{\varepsilon, N} \int_{\Omega}\left(\mu\left(u_{\varepsilon}, A_{1, \varepsilon}\right)-\mu_{\varepsilon, N}\right) .
\end{aligned}
\]

First we observe that \(\int_{\Omega}\left(1-\left|u_{\varepsilon}\right|^{2}\right)\left|\nabla h_{\varepsilon, N}\right|^{2}=0\) since \(\nabla h_{\varepsilon, N}=0\) in \(\omega_{\varepsilon}\) and \(\left|u_{\varepsilon}\right|=1\) outside \(\cup_{p \in \Lambda} B(p, M \varepsilon)\), which is included in \(\omega_{\varepsilon}\) if \(\varepsilon\) is small enough. Thus \(G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right)=\) \(G_{\varepsilon}^{N}+F_{\varepsilon}\left(u_{\varepsilon}, A_{1, \varepsilon}\right)\). There remains to evaluate \(F_{\varepsilon}\left(u_{\varepsilon}, A_{1, \varepsilon}\right)\). By definition
\[
\begin{aligned}
\mu\left(u_{\varepsilon}, A_{1, \varepsilon}\right)=\operatorname{curl}\left(i u_{\varepsilon}, \nabla_{A_{1, \varepsilon}} u_{\varepsilon}\right)+\operatorname{curl} A_{1, \varepsilon}=\operatorname{curl}\left(\left|u_{\varepsilon}\right|^{2}\left(\nabla \varphi_{\varepsilon}-A_{1, \varepsilon}\right)\right) & +\mu_{\varepsilon, N} \\
& =\operatorname{curl}\left(\left|u_{\varepsilon}\right|^{2} j_{\varepsilon}\right)+\mu_{\varepsilon, N} .
\end{aligned}
\]
Since \(j_{\varepsilon}=0\) on \(\Omega^{c}\), we have \(\int_{\Omega} \mu\left(u_{\varepsilon}, A_{1, \varepsilon}\right)=\int_{\Omega} \mu_{\varepsilon, N}=2 \pi N\). Moreover, a direct computation shows that \(\mu(u, A)=0\) where \(|u| \equiv 1\) so \(\mu\left(u_{\varepsilon}, A_{1, \varepsilon}\right)\) is supported in \(\omega_{\varepsilon}\), where \(h_{\varepsilon, N}-h_{\mathrm{ex}}-c_{\varepsilon, N}=\) \(-\frac{1}{2}\left|\log \varepsilon^{\prime}\right|\) (see (5.3)), so we deduce
\[
\int_{\Omega}\left(h_{\varepsilon, N}-h_{\mathrm{ex}}-c_{\varepsilon, N}\right) \mu\left(u_{\varepsilon}, A_{1, \varepsilon}\right)+c_{\varepsilon, N} \int_{\Omega}\left(\mu\left(u_{\varepsilon}, A_{1, \varepsilon}\right)-\mu_{\varepsilon, N}\right)=-\pi N\left|\log \varepsilon^{\prime}\right| .
\]
On the other hand, by choice of \(\varphi_{\varepsilon}\),
\[
\int_{\Omega}\left|\nabla_{A_{1, \varepsilon}} u_{\varepsilon}\right|^{2}=\int_{\Omega}|\nabla| u_{\varepsilon}| |^{2}+\int_{\Omega}\left|u_{\varepsilon}\right|^{2}\left|\nabla \varphi_{\varepsilon}-A_{1, \varepsilon}\right|^{2}=\int_{\Omega}|\nabla| u_{\varepsilon}| |^{2}+\int_{\Omega}\left|u_{\varepsilon}\right|^{2}\left|j_{\varepsilon}\right|^{2} .
\]
Recalling that \(\operatorname{curl} A_{1, \varepsilon}-\mu_{\varepsilon, N}=0\), we are thus led to
\[
G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right)=G_{\varepsilon}^{N}-\pi N\left|\log \varepsilon^{\prime}\right|+\frac{1}{2} \int_{\Omega}\left|u_{\varepsilon}\right|^{2}\left|j_{\varepsilon}\right|^{2}+|\nabla| u_{\varepsilon}| |^{2}+\frac{\left(1-\left|u_{\varepsilon}\right|^{2}\right)^{2}}{2 \varepsilon^{2}} .
\]
It remains to estimate the terms on the right-hand side.
Lemma 7.6 (Energy in \(B(p, M \varepsilon)\) ). For every \(p \in \Lambda\), we have
\[
\frac{1}{2} \int_{B(p, M \varepsilon)}\left|u_{\varepsilon}\right|^{2}\left|j_{\varepsilon}\right|^{2}+|\nabla| u_{\varepsilon}| |^{2}+\frac{\left(1-\left|u_{\varepsilon}\right|^{2}\right)^{2}}{2 \varepsilon^{2}}=\pi \log M+\gamma+o_{M}(1)+o_{\varepsilon}(1)
\]
where \(o_{M}(1) \rightarrow 0\) as \(M \rightarrow \infty\) and \(o_{\varepsilon}(1) \rightarrow 0\) as \(\varepsilon \rightarrow 0\), and \(\gamma\) is the constant of (1.52).
Proof. From (1.52), and since \(u_{0}(r, \theta)=f(r) e^{i \theta}\), we have
\[
\gamma=\lim _{M \rightarrow+\infty}\left(\frac{1}{2} \int_{0}^{M}\left(f^{\prime 2}+\frac{f^{2}}{r^{2}}+\frac{\left(1-f^{2}\right)^{2}}{2}\right) 2 \pi r d r-\pi \log M\right) .
\]

On the other hand, from (7.9) in Proposition 7.5 and since \(\left|u_{\varepsilon}\right| \leq 1\), we have for any \(p \in \Lambda\), by Hölder's inequality
\[
\begin{aligned}
& \int_{B(p, M \varepsilon)}\left|u_{\varepsilon}\right|^{2}\left|j_{\varepsilon}-\nabla^{\perp} \log \right| \cdot-p| |^{2} \leq \\
& \qquad|B(p, M \varepsilon)|^{1-\frac{2}{q}}\left\|j_{\varepsilon}-\nabla^{\perp} \log \mid \cdot-p\right\|_{L^{q}(B(p, M \varepsilon))}^{2} \leq\left(\frac{M \varepsilon}{\ell_{\varepsilon}^{\prime}}\right)^{2-\frac{4}{q}}=o_{\varepsilon}(1),
\end{aligned}
\]
choosing \(q>2\) and since \(\ell_{\varepsilon}^{\prime} \gg \varepsilon\). Moreover, choosing \(q>2\) and \(\frac{1}{q}+\frac{1}{q^{\prime}}=1\), we have by Hölder again
\[
\begin{aligned}
& \left.\left|\int_{B(p, M \varepsilon)}\right| u_{\varepsilon}\right|^{2} \nabla^{\perp} \log |\cdot-p| \cdot\left(j_{\varepsilon}-\nabla^{\perp} \log |\cdot-p|\right) \mid \leq \\
& \quad\left\|j_{\varepsilon}-\nabla^{\perp} \log |\cdot-p|\right\|_{L^{q}(B(p, M \varepsilon))}\left\|\frac{1}{|x|}\right\|_{L^{q^{\prime}}(B(0, \varepsilon))} \leq C\left(\ell_{\varepsilon}^{\prime}\right)^{\frac{2}{q}-1} \varepsilon^{\frac{2}{q^{\prime}}-1}=o_{\varepsilon}(1)
\end{aligned}
\]
where we used (7.9) and the fact that \(\ell_{\varepsilon}^{\prime} \gg \varepsilon\) by (1.48). Finally, since
\[
\int_{B(p, M \varepsilon)}\left|u_{\varepsilon}\right|^{2}\left|\nabla^{\perp} \log \right| \cdot-p| |^{2}=\int_{B(p, M \varepsilon)} \frac{f^{2}(|x| / \varepsilon)}{|x|^{2}} d x
\]
we deduce that for each \(p \in \Lambda\),
\[
\int_{B(p, M \varepsilon)}\left|u_{\varepsilon}\right|^{2}\left|j_{\varepsilon}\right|^{2}=\int_{B(0, M \varepsilon)} \frac{f^{2}(|x| / \varepsilon)}{|x|^{2}}+o_{\varepsilon}(1) .
\]
Following [SS4] p. 210, we deduce that (7.20) holds. \(\square\)

Next, we consider the energy in the annuli \(B\left(p, \ell_{\varepsilon}^{\prime} \eta\right) \backslash B(p, M \varepsilon)\), which are disjoint when \(\eta<\eta_{0}\).

Lemma 7.7 (Energy in the annuli). For every \(p \in \Lambda\), we have
\[
\frac{1}{2} \int_{B\left(p, \ell_{\varepsilon}^{\prime} \eta\right) \backslash B(p, M \varepsilon)}\left|u_{\varepsilon}\right|^{2}\left|j_{\varepsilon}\right|^{2}+|\nabla| u_{\varepsilon}| |^{2}+\frac{\left(1-\left|u_{\varepsilon}\right|^{2}\right)^{2}}{2 \varepsilon^{2}} \leq \pi \log \frac{\eta \ell_{\varepsilon}^{\prime}}{M \varepsilon}+C \eta .
\]
Proof. Since \(\left|u_{\varepsilon}\right|=1\) on the annulus \(A=B\left(p, \ell_{\varepsilon}^{\prime} \eta\right) \backslash B(p, M \varepsilon)\) only the first term in (7.21) needs to be bounded. Using (7.9) in Proposition 7.5 we have for \(q>2\)
\[
\left.\int_{A}\left|j_{\varepsilon}-\nabla^{\perp} \log \right| \cdot-p\left\|^{2} \leq|A|^{1-\frac{2}{q}}\right\| j_{\varepsilon}-\nabla^{\perp} \log \right\rvert\, \cdot-p \|_{L^{q}(A)}^{2} \leq C_{q} \eta^{2-\frac{4}{q}} .
\]
A similar argument yields, for any \(q^{\prime} \in[1,2)\),
\[
\left|\int_{A}\left(j_{\varepsilon}-\nabla^{\perp} \log |\cdot-p|\right) \cdot \nabla^{\perp} \log \right| \cdot-p| | \leq C_{q^{\prime}} \eta^{\frac{2}{q^{\prime}}-1} .
\]
We deduce, choosing for instance \(q=4, q^{\prime}=1\) above,
\[
\frac{1}{2} \int_{A}\left|j_{\varepsilon}\right|^{2} \leq \frac{1}{2} \int_{A}\left|\nabla^{\perp} \log \right| \cdot-p \|^{2}+C \eta=\pi \log \frac{\eta \ell_{\varepsilon}^{\prime}}{M \varepsilon}+C \eta,
\]
proving (7.21). \(\square\)

From (7.19), (7.8), (7.20), (7.21), and letting \(M \rightarrow+\infty, \eta \rightarrow 0\), we deduce, since \(m_{\varepsilon} \rightarrow m_{\lambda}\) as \(\varepsilon \rightarrow 0\) and since \(2 \pi N=m_{\varepsilon} h_{\mathrm{ex}}\left|\omega_{\varepsilon}\right|\) and \(\frac{\ell_{\varepsilon}^{\prime}}{\varepsilon}=\frac{1}{\sqrt{m_{\varepsilon} \varepsilon^{\prime}}}\) that for any \(R>0\)
\[
G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right) \leq G_{\varepsilon}^{N}+N\left(\pi \log \frac{1}{\sqrt{m_{\lambda}}}+\gamma\right)+2 \pi N \frac{W\left(j_{R}, \mathbf{1}_{K_{R}}\right)}{\left|K_{R}\right|}+o_{\varepsilon}(N) .
\]
We recall our choice of \(j_{R}\). To prove item 1 of the theorem \(j_{R}\) was the result of applying Corollary 4.4 to a minimizer of \(W\), hence from (4.6) was such that
\[
\limsup _{R \rightarrow \infty} \frac{W\left(j_{R}, \mathbf{1}_{K_{R}}\right)}{\left|K_{R}\right|} \leq \min _{\mathcal{A}_{1}} W,
\]
so that letting \(R \rightarrow \infty\) in (7.22) we find
\[
G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right) \leq G_{\varepsilon}^{N}+N\left(2 \pi\left(\min _{\mathcal{A}_{1}} W-\frac{1}{4} \log m_{\lambda}\right)+\gamma+o(1)\right) .
\]
In view of (1.12), this proves (7.2).
To prove item 2 of the theorem, we chose \(j_{R}\) given by Corollary 4.5 applied to \(\bar{P}\), so that, using (7.4),
\[
\limsup _{R \rightarrow \infty} \frac{W\left(j_{R}, \mathbf{1}_{K_{R}}\right)}{\left|K_{R}\right|} \leq \int W_{K}(j) d \bar{P}(j)=\frac{1}{m_{\lambda}} \int W_{K}(j) d P(j)+\frac{1}{4} \log m_{\lambda} .
\]
By letting \(R \rightarrow \infty\) in (7.22), the result (7.3) follows.
To conclude the proof of the theorem, it remains to show that \(P_{\varepsilon} \rightarrow P\), where \(P_{\varepsilon}\) is the push-forward of the normalized Lebesgue measure on \(\omega_{\varepsilon, N}\) by \(x \mapsto \frac{1}{\sqrt{h_{\mathrm{ex}}}} j\left(u_{\varepsilon}, A_{\varepsilon}\right)\left(x+\frac{\cdot}{\sqrt{h_{\mathrm{ex}}}}\right)\). Equivalently it suffices to show that \(\bar{P}_{\varepsilon} \rightarrow \bar{P}\) where \(\bar{P}_{\varepsilon}\) is the push-forward of the normalized Lebesgue measure on \(\omega_{\varepsilon, N}\) by \(x \mapsto \frac{1}{\sqrt{m_{\lambda} h_{\mathrm{ex}}}} j\left(u_{\varepsilon}, A_{\varepsilon}\right)\left(x+\frac{}{\sqrt{m_{\lambda} h_{\mathrm{ex}}}}\right)\). Let \(\Phi\) be a continuous function on \(L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)\). By definition
\[
\int \Phi(j) d \bar{P}_{\varepsilon}(j)=\int_{\omega_{\varepsilon, N}} \Phi\left(\frac{1}{\sqrt{m_{\lambda} h_{\mathrm{ex}}}} j\left(u_{\varepsilon}, A_{\varepsilon}\right)\left(x+\frac{\cdot}{\sqrt{m_{\lambda} h_{\mathrm{ex}}}}\right)\right) d x .
\]
For any \(\eta>0\), we also have
\[
\int \Phi(j) d \bar{P}_{\varepsilon}(j)=\int_{\left\{\text {dist }\left(x, \partial \tilde{\omega}_{\varepsilon} \geq \eta\right)\right\}} \Phi\left(\frac{1}{\sqrt{m_{\lambda} h_{\mathrm{ex}}}} j\left(u_{\varepsilon}, A_{\varepsilon}\right)\left(x+\frac{\cdot}{\sqrt{m_{\lambda} h_{\mathrm{ex}}}}\right)\right) d x+o_{\eta}(1)
\]
where \(o_{\eta}(1) \rightarrow 0\) as \(\eta \rightarrow 0\). On the other hand by definition of \(\left(u_{\varepsilon}, A_{\varepsilon}\right), j\left(u_{\varepsilon}, A_{\varepsilon}\right)=j_{\varepsilon}+\) \(\left(\left|u_{\varepsilon}\right|^{2}-1\right) j_{\varepsilon}-\left|u_{\varepsilon}\right|^{2} \nabla^{\perp} h_{\varepsilon, N}\). But \(h_{\varepsilon, N}\) is constant in \(\omega_{\varepsilon, N}\), and \(\left(\left|u_{\varepsilon}\right|^{2}-1\right) j_{\varepsilon} \rightarrow 0\) in \(L^{p}\) so we deduce that in \(\left\{\right.\) dist \(\left.\left(x, \partial \tilde{\omega_{\varepsilon}}\right) \geq \eta\right\}\) we have \(\frac{1}{\sqrt{m_{\lambda} h_{\mathrm{ex}}}} j\left(u_{\varepsilon}, A_{\varepsilon}\right)\left(x+\frac{}{\sqrt{m_{\lambda} h_{\mathrm{ex}}}}\right) \rightarrow j_{R}\) in \(L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)\), as \(\varepsilon \rightarrow 0\). It follows that
\[
\int \Phi(j) d \bar{P}_{\varepsilon}(j)=\int_{K_{R}} \Phi\left(j_{R}(x .)\right) d x+o_{\varepsilon}(1)+o_{\eta}(1)=\int \Phi(j) d P_{R}(j)+o_{\varepsilon}(1)+o_{\eta}(1)
\]
where we have used the periodicity of \(j_{R}\), and where \(P_{R}\) is as in Corollary 4.5. But \(P_{R} \rightarrow \bar{P}\) as \(R \rightarrow \infty\) so letting \(\varepsilon \rightarrow 0, \eta \rightarrow 0\), and \(R \rightarrow+\infty\), we obtain the desired result.

\section*{A Additional results on the obstacle problem}

Here we gather a few results on the obstacle problem that we need at various places in the paper. Although these results may be known to experts, we have not been able to find them in the literature, so they may be of independent interest. We focus on the particular type of obstacle problem we are concerned with, which is an obstacle problem with constant obstacle. More precisely, letting \(\Omega\) be any smooth bounded domain in \(\mathbb{R}^{2}\), for any \(m \in(-\infty, 1]\) we denote by \(H_{m}\) the minimizer of
\[
\min _{H-1 \in H_{0}^{1}(\Omega)}(1-m) \int_{\Omega}|-\Delta H+H|+\frac{1}{2} \int_{\Omega}|\nabla H|^{2}+|H-1|^{2}
\]
By convex duality and the maximum principle (cf. [Br, BS]) it is equivalent to the obstacle problem
\[
\min _{\substack{H-1 \in H_{0}^{1}(\Omega) \\ H \geq m}} \frac{1}{2} \int_{\Omega}|\nabla H|^{2}+H^{2}
\]
We also define the coincidence set
\[
\omega_{m}=\left\{x \in \Omega \mid H_{m}(x)=m\right\} .
\]
For general references on obstacle problems we refer for example to [KS]. (A.2) is a standard obstacle problem where the obstacle is constant and equal to \(m\), and we are interested in the properties of the coincidence set \(\omega_{m}\) as \(m\) varies. It is known that
\[
-\Delta H_{m}+H_{m}=m \mathbf{1}_{\omega_{m}} .
\]

Note that the regularity of \(\omega_{m}\) for fixed \(m\) is well-known (see [Caf, BK] or the survey [Mo]), however this is not sufficient for our purposes, since we need estimates which are uniform in \(m\). More precisely let us define \(h_{0}\) to be the minimizer of the unconstrained problem, i.e. the solution of
\[
\begin{cases}-\Delta h_{0}+h_{0}=0 & \text { in } \Omega \\ h_{0}=1 & \text { on } \partial \Omega,\end{cases}
\]
and set
\[
\underline{h}_{0}=\min _{\Omega} h_{0} .
\]
Then the situation is as follows:
\begin{itemize}
\item[1.] If \(m<\underline{h}_{0}\) then \(\omega_{m}=\varnothing\) and \(H_{m}=h_{0}\). Thus
\[
\underline{h}_{0}=1-\frac{1}{2 \lambda_{\Omega}}
\]
where \(\lambda_{\Omega}\) is as in Section 1.6.
\item[2.] If \(\underline{h}_{0}<m \leq 1\) then \(\omega_{m} \neq \varnothing\). Moreover, as \(m \nearrow 1, \omega_{m} \rightarrow \Omega\), and as \(m \searrow \underline{h}_{0}, \omega_{m}\) reduces to the set of points where \(h_{0}\) achieves its minimum \(\underline{h}_{0}\). If we assume in addition that \(\underline{h}_{0}\) is achieved at a unique point \(x_{0}\) then as \(m \searrow \underline{h}_{0}, \omega_{m}\) is expected to shrink down to \(x_{0}\) in an ellipse shape.
\end{itemize}

Our task here is to establish more precisely this behaviour, in particular obtain some uniform estimates of convergence of \(\omega_{m}\) (after blow-up at a suitable scale) to an ellipse. We recall that we make the assumption (1.31). It is standard (see [ST]) that there exists an ellipse \(E_{Q}\) of measure 1 and a nonnegative function \(U_{Q}\) defined in \(\mathbb{R}^{2}\) such that
\[
\Delta U_{Q}=\frac{\Delta Q}{2} \mathbf{1}_{\mathbb{R}^{2} \backslash E_{Q}}, \quad\left\{U_{Q}=0\right\}=E_{Q} .
\]
One may check that this \(U_{Q}\) is unique and that
\[
U_{Q}=\mathrm{Cst}+\frac{Q}{2}-\frac{\Delta Q}{4 \pi} \log * \mathbf{1}_{E_{Q}} .
\]
This ellipse will be shown to be the limit of the coincidence sets \(\omega_{m}\) as \(m \searrow \underline{h}_{0}\), rescaled at a scale \(L_{m}\) which is not completely obvious to guess since it contains a logarithmic factor, more precisely
\[
L_{m} \sim \sqrt{\frac{\pi\left(m-\underline{h}_{0}\right)}{\underline{h}_{0}\left|\log \left(m-\underline{h}_{0}\right)\right|}} \quad \text { as } m \searrow \underline{h}_{0} .
\]
Our main result is the following.
Proposition A.1. Let \(H_{m}\) be as above the minimizer of (A.2). The following holds.
\begin{itemize}
\item[1.] The coincidence set \(\omega_{m}\) is empty if \(m<\underline{h}_{0}\) and has positive measure if \(m>\underline{h}_{0} . H_{m}\) is increasing with \(m\), the coincidence set \(\omega_{m}\) as well, and \(m \mapsto m\left|\omega_{m}\right|\) is a continuous, strictly increasing bijection from \(\left[\underline{h}_{0}, 1\right]\) to \([0,|\Omega|]\).
\item[2.] If \(K\) is any compact subset of \(\left(\underline{h}_{0}, 1\right)\) then, uniformly with respect to \(m \in K\),
\[
\lim _{\delta \rightarrow 0} \frac{\left|\left\{x \mid d\left(x, \partial \omega_{m}\right)<\delta\right\}\right|}{\left|\omega_{m}\right|}=0, \quad \lim _{\delta \rightarrow 0} \frac{\left|\left\{m<H_{m}<m+\delta\right\}\right|}{\left|\omega_{m}\right|}=0 .
\]
\item[3.] For any \(\delta>0\), if \(1-m\) is small enough then \(x \in \Omega \backslash \omega_{m}\) implies that \(d(x, \partial \Omega)^{2}<\) \((1-m)(2+\delta)\). In particular there exists a constant \(C\) depending only on \(\Omega\) such that
\[
\left|\Omega \backslash \omega_{m}\right| \leq C \sqrt{1-m} \quad\left\|\nabla H_{m}\right\|_{L^{\infty}(\Omega)} \leq C \sqrt{1-m} .
\]
\item[4.] Assuming (1.31), there is a length \(L_{m}\) such that
\[
L_{m}{ }^{2}\left|\log L_{m}\right| \sim 2 \pi\left(m-\underline{h}_{0}\right) / \underline{h}_{0} \quad \text { as } m \rightarrow \underline{h}_{0}
\]
and such that for any \(M, \delta>0\), if \(m\) is sufficiently close to \(\underline{h}_{0}\) then
\[
\begin{gathered}
\left\{d\left(x, \omega_{Q}{ }^{c}\right)>\delta L_{m}\right\} \subset \omega_{m} \subset\left\{d\left(x, \omega_{Q}\right)<\delta L_{m}\right\}, \\
\left\{\frac{H_{m}-m}{L_{m}{ }^{2}} \leq M\right\} \subset x_{0}+L_{m}\left\{U_{Q} \leq M+\delta\right\}, \\
\left\{\frac{H_{m}-m}{L_{m}{ }^{2}} \geq M\right\} \subset x_{0}+L_{m}\left\{U_{Q} \geq M-\delta\right\} .
\end{gathered}
\]
where \(\omega_{Q}=x_{0}+L_{m} E_{Q}\). In particular \(\left|\omega_{m}\right| \sim L_{m}{ }^{2}\) as \(m \rightarrow \underline{h}_{0}\).
\end{itemize}

The main technique is the construction of barriers:
Lemma A.2. Let \(H_{m}\) be as above. Let \(h\) be a continuous function.
Interior barrier. If \(h \geq H_{m}\) on \(\partial \Omega\), if \(h \geq m\) in \(\Omega\) and if \(-\Delta h+h \geq 0\) in \(\Omega\), then
\[
h \geq H_{m} \text { in } \Omega \text {, in particular }\{h=m\} \subset \omega_{m} \text {. }
\]
Exterior barrier. If \(h \leq H_{m}\) on \(\partial \Omega\), if \(h \geq m\) in \(\Omega\) and if \(-\Delta h+h \leq m \mathbf{1}_{\{h=m\}}\) in \(\Omega\), then
\[
h \leq H_{m} \text { in } \Omega \text {, in particular } \omega_{m} \subset\{h=m\} \text {. }
\]

Both assertions are easy and standard applications of the maximum principle.
We now turn to the proof of the proposition. First recall that from a well known result of J. Frehse ([Fr]), \(H_{m}\) is \(C^{1,1}\) and, as a consequence, \(-\Delta H_{m}+H_{m}=m \mathbf{1}_{\omega_{m}}\).

Proof of 1). If \(m<\beta\), then \(H_{m}+(\beta-m)\) is an interior barrier for \(h_{\beta}\), thus \(\omega_{m} \subset \omega_{\beta}\) (hence \(\omega_{m}\) is increasing in \(m\) ). If \(m<\underline{h}_{0}\) then \(h_{0}\) is an exterior barrier for \(H_{m}\) hence \(\omega_{m}=\varnothing\). If \(m>\underline{h}_{0}\) and \(\omega_{m}\) is negligible, then \(-\Delta H_{m}+H_{m}=m \mathbf{1}_{\omega_{m}}=0\) in \(\Omega\) and \(H_{m}=1\) on \(\partial \Omega\) hence \(H_{m}=h_{0}\), which is impossible. By Lemma A. 2 too, for \(m \leq m^{\prime}\) we have \(H_{m} \leq H_{m^{\prime}} \leq H_{m}+\left(m^{\prime}-m\right)\), so \(H_{m}\) is increasing in \(m\), and also \(H_{m^{\prime}} \rightarrow H_{m}\) uniformly in \(\Omega\) as \(m^{\prime}\) tends to \(m\) from above, and then in the distributions sense too. Hence, using \(-\Delta\left(H_{m^{\prime}}-H_{m}\right)+\left(H_{m^{\prime}}-H_{m}\right) \geq m \mathbf{1}_{\omega_{m^{\prime}} \backslash \omega_{m}}\), we find that \(\left|\omega_{m^{\prime}} \backslash \omega_{m}\right|\) tends to zero as \(m^{\prime} \rightarrow m\). It follows that \(m \mapsto m\left|\omega_{m}\right|\) is a continuous strictly increasing function of \(m\). For \(m=\underline{h}_{0}\) it is equal to 0, while for \(m=1\), it is immediate that \(H_{m}=1\) and \(\omega_{m}=\Omega\), so \(m \mapsto m\left|\omega_{m}\right| \operatorname{maps}\left[\underline{h}_{0}, 1\right]\) to \([0,|\Omega|]\) bijectively. \(\square\)

Proof of 2). Let \(\omega_{m, \delta}=\left\{x \mid d\left(x, \partial \omega_{m}\right)<\delta\right\}\). Then it is true that \(\lim _{\delta \rightarrow 0}\left|\omega_{m, \delta}\right|=0\), indeed \(\cap_{\delta>0} \omega_{m, \delta}=\partial \omega_{m}\) and \(\left|\partial \omega_{m}\right|=0\), see [BK]. From the previous step \(\lim _{\delta \rightarrow 0}\left|\omega_{m+\delta} \backslash \omega_{m-\delta}\right|=0\). Thus for any \(\varepsilon>0\) and any \(m \in K\) there exists \(\beta>m\) such that \(\left|\omega_{\beta} \backslash \omega_{m}\right|<\varepsilon\) and then there exists \(\delta>0\) such that \(\left|\omega_{\beta, \delta}\right|<\varepsilon\) and \(\left|\omega_{m, \delta}\right|<\varepsilon\). Then for any \(m^{\prime} \in[m, \beta]\), it holds that
\[
\omega_{m^{\prime}, \delta} \subset \omega_{m, \delta} \cup\left(\omega_{\beta} \backslash \omega_{m}\right) \cup \omega_{\beta, \delta}
\]
hence \(\left|\omega_{m^{\prime}, \delta}\right|<3 \varepsilon\). Then by the compactness of \(K, \lim _{\delta \rightarrow 0}\left|\omega_{m, \delta}\right|=0\) uniformly in \(m \in K\), which is what we want since from 1) we have that \(\inf _{m \in K}\left|\omega_{m}\right|>0\).

Similarly, we have \(\cap_{\delta>0}\left\{m<H_{m}<m+\delta\right\}=\varnothing\) and, since \(m^{\prime} \geq m\) implies \(H_{m} \leq H_{m^{\prime}} \leq\) \(H_{m}+\left(m^{\prime}-m\right)\), we have
\[
\left\{m^{\prime}<H_{m^{\prime}}<m^{\prime}+\delta\right\} \subset\left\{m<H_{m}<m^{\prime}+\delta\right\} .
\]
Thus for any \(m \in K\) and \(\varepsilon>0\), taking \(\delta\) such that \(\left|\left\{m<H_{m}<m+2 \delta\right\}\right|<\varepsilon\) we find \(\left|\left\{m^{\prime}<H_{m^{\prime}}<m^{\prime}+\delta\right\}\right|<\varepsilon\) for any \(m^{\prime} \in[m, m+\delta]\) and it follows as above that \(\lim _{\delta \rightarrow 0} \mid\{m<\) \(\left.H_{m}<m+\delta\right\} \mid=0\) uniformly in \(m \in K\). \(\square\)

Proof of 3). We let \(d(x)=d(x, \partial \Omega)\) and
\[
h(x)= \begin{cases}(1-m) \frac{(d-\eta)^{2}}{\eta^{2}}+m & \text { if } d(x) \leq \eta \\ m & \text { if } d(x)>\eta .\end{cases}
\]

We claim that if \(\eta\) is well-chosen and \(1-m\) is small enough, the function \(h\) is an interior barrier for \(H_{m}\). Indeed \(h(x)=f \circ d\) hence \(\Delta h=f^{\prime \prime}(d)|\nabla d|^{2}+f^{\prime}(d) \Delta d\) with
\[
f^{\prime}(d)=\frac{2(1-m)}{\eta^{2}}(d-\eta) \mathbf{1}_{d \leq \eta}, \quad f^{\prime \prime}(d)=\frac{2(1-m)}{\eta^{2}} \mathbf{1}_{d \leq \eta} .
\]
In addition we have \(|\nabla d|=1\) and \(|\Delta d| \leq \kappa_{\Omega}\), where \(\kappa_{\Omega}\) is the maximum of the curvature on \(\partial \Omega\). Thus \(-\Delta h+h\) is trivially positive on \(\{d \geq \eta\}\) while on the set \(\{d<\eta\}\) we have
\[
-\Delta h+h \geq-2 \frac{1-m}{\eta^{2}}-2 \frac{1-m}{\eta} \kappa_{\Omega}+m .
\]
Letting \(\eta^{2}=(2+\delta)(1-m)\), the right-hand side is positive for \(m\) close enough to 1 (depending on \(\delta\) ). Then \(h\) is an interior barrier for \(H_{m}\) and we deduce that \(\left\{d^{2}>(2+\delta)(1-m)\right\} \subset \omega_{m}\). The first result in (A.6), i.e. \(|\Omega| \omega_{m} \mid \leq C \sqrt{1-m}\), follows immediately, for some appropriate \(C\) depending on \(\Omega\). The second assertion is a consequence of the first one, together with the estimate
\[
\left\|H_{m}\right\|_{C^{1,1}(\Omega)} \leq C,
\]
with \(C\) independent of \(m\) (see [BK]). Indeed, either \(x \in \omega_{m}\) and then \(\nabla H_{m}(x)=0\), or \(x \notin \omega_{m}\) and since there exists \(y \in \omega_{m}\) such that \(|x-y| \leq C \sqrt{1-m}\), the \(C^{1,1}\) estimate implies that
\[
\left|\nabla H_{m}(x)\right| \leq\left|\nabla H_{m}(y)\right|+C \sqrt{1-m}=C \sqrt{1-m} .
\] \(\square\)

Proof of 4). Let \(\omega_{Q}=x_{0}+L_{m} E_{Q}\), for some \(L_{m}\) to be specified below, and define \(h\) to be the solution of \(-\Delta h+h=m \mathbf{1}_{\omega_{Q}}\) in \(\Omega\) and \(h=1\) on \(\partial \Omega\). Then we may express \(h\) as
\[
h(x)=m \int G_{\Omega}(x, y) \mathbf{1}_{\omega_{Q}}(y) d y+h_{0}(x)
\]
where \(G_{\Omega}(\cdot, y)\) is the solution of \(-\Delta G_{\Omega}+G_{\Omega}=\delta_{y}\) in \(\Omega\) and \(G_{\Omega}=0\) on \(\partial \Omega\). We further split \(G_{\Omega}\) as
\[
G_{\Omega}(x, y)=-\frac{1}{2 \pi} \log |x-y|+S_{\Omega}(x, y),
\]
where \(S_{\Omega}(\cdot, y)\) solves \(-\Delta S_{\Omega}+S_{\Omega}=(2 \pi)^{-1} \log |\cdot-y|\) in \(\Omega\), thus is \(C^{1}\) locally in \(\Omega\).
Replacing accordingly in the expression of \(h\) and writing \(x=x_{0}+L_{m} x^{\prime}\), we obtain (using the fact that the volume of \(E_{Q}\) is 1)
\[
h(x)=\underline{h}_{0}-\frac{m}{2 \pi} L_{m}{ }^{2} \log L_{m}+L_{m}{ }^{2} m S_{\Omega}\left(x_{0}, x_{0}\right)+L_{m}{ }^{2}\left(\frac{1}{2} Q\left(x^{\prime}\right)-\frac{m}{2 \pi} \log * \mathbf{1}_{E_{Q}}\left(x^{\prime}\right)\right)+R(x),
\]
where
\[
R(x)=\left(h_{0}(x)-\underline{h}_{0}-\frac{1}{2} L_{m}{ }^{2} Q\left(x^{\prime}\right)\right)+m \int\left(S_{\Omega}(x, y)-S_{\Omega}\left(x_{0}, x_{0}\right)\right) \mathbf{1}_{\omega_{Q}}(y) d y .
\]
The first term in \(R(x)\) is the remainder of the Taylor expansion of order 2 of \(h_{0}\) at \(x_{0}\). It is therefore \(O\left(\left|x-x_{0}\right|^{3}\right)\) and its derivatives are \(O\left(\left|x-x_{0}\right|^{2}\right)\) since \(h_{0}\) is analytic. Since \(\left|\omega_{Q}\right|=L_{m}{ }^{2}\) and since \(y \in \omega_{Q} \Longrightarrow\left|y-x_{0}\right| \leq C L_{m}\), the second term in \(R(x)\) is clearly \(O\left(L_{m}{ }^{2}\left|x-x_{0}\right|\right)\) and, since \(S_{\Omega}\) is \(C^{1}\), differentiating under the integral sign shows its derivatives are \(O\left(L_{m}{ }^{2}\right)\).

Differentiating twice allows to bound its second derivatives by \(\left\|D^{2} S_{\Omega}\right\|_{L^{q}}\left\|\mathbf{1}_{\omega_{Q}}\right\|_{L^{q^{\prime}}}\) and using the equation satisfied by \(S_{\Omega}\) we have that \(\left\|D^{2} S_{\Omega}\right\|_{L^{q}}\) for every \(q<+\infty\), while \(\left\|\mathbf{1}_{\omega_{Q}}\right\|_{L^{q^{\prime}}}=\) \(L_{m}{ }^{\frac{2}{q^{\prime}}}\). Thus the second derivatives of the second term are bounded by \(C_{p} L_{m}{ }^{p}\), for every \(p<2\). To sum up, for any \(p<2\) we have
\[
R(x)=O\left(L_{m}^{3}+\left|x-x_{0}\right|^{3}\right), \nabla R(x)=O\left(L_{m}^{2}+\left|x-x_{0}\right|^{2}\right), \nabla^{2} R(x)=O\left(L_{m}^{p}+\left|x-x_{0}\right|\right) .
\]
Then we note that \(\frac{1}{2} Q-\frac{h_{0}}{2 \pi} \log * \mathbf{1}_{E_{Q}}\) is equal to \(U_{Q}+C_{\Omega, Q}\) where \(C_{\Omega, Q}\) is a constant. Indeed, note that since \(Q=D^{2} h_{0}\left(x_{0}\right)\) and \(-\Delta h_{0}+h_{0}=0\) we have \(\frac{1}{2} \Delta Q=\Delta h_{0}\left(x_{0}\right)=h_{0}\left(x_{0}\right)=\underline{h}_{0}\), and the claim follows from (A.4). Thus, if we choose for \(L_{m}\) a solution of the following equation
\[
m-\underline{h}_{0}=-\frac{\underline{h}_{0}}{2 \pi} L_{m}^{2} \log L_{m}+L_{m}^{2}\left(\underline{h}_{0} S_{\Omega}\left(x_{0}, x_{0}\right)+C_{\Omega, Q}\right),
\]
we have
\[
h(x)=m+L_{m}{ }^{2} U_{Q}\left(x^{\prime}\right)+R^{\prime}(x),
\]
where
\[
R^{\prime}(x)=R(x)+L_{m}{ }^{2}\left(\underline{h}_{0}-m\right)\left(\frac{1}{2 \pi} \log * \mathbf{1}_{E_{Q}}\left(x^{\prime}\right)+\frac{1}{2 \pi} \log L_{m}-S_{\Omega}\left(x_{0}, x_{0}\right)\right) .
\]
Since \(\left|\underline{h}_{0}-m\right| \leq C L_{m}{ }^{2} \log L_{m}\), we easily deduce that \(R^{\prime}\) satisfies the same properties as \(R\), i.e. (A.9). Returning to (A.10), since the term \(L_{m}{ }^{2} \log L_{m}\) dominates, we deduce that \(L_{m}{ }^{2}\left|\log L_{m}\right| \sim 2 \pi\left(m-\underline{h}_{0}\right) / \underline{h}_{0}\) as \(m \rightarrow \underline{h}_{0}\) and that (A.7) and (A.5) holds. From (A.11) and (A.9) for \(R^{\prime}\), we deduce that for any \(M, \delta>0\) and if \(m-\underline{h}_{0}\) is small enough, then
\[
\left\{U_{Q}<M-\delta\right\} \subset\left\{x^{\prime} \left\lvert\, \frac{h\left(x_{0}+L_{m} x^{\prime}\right)-m}{L_{m}{ }^{2}}<M\right.\right\} \subset\left\{U_{Q}<M+\delta\right\} .
\]
Indeed (A.9), (A.11) imply local uniform convergence of \(\frac{h\left(x_{0}+L_{m} x^{\prime}\right)-m}{L_{m}{ }^{2}}\) to \(U_{Q}\) as \(m-\underline{h}_{0}\) decreases to 0 , which implies that \(L_{m}\) decreases to 0 by (A.5). Thus it suffices to check that \(h\left(x_{0}+L_{m} x^{\prime}\right) \leq m+M L_{m}{ }^{2}\) implies a uniform bound for \(x^{\prime}\). This is the case because the equation satisfied by \(h\) implies that \(\left\|h-h_{0}\right\|_{\infty} \rightarrow 0\) as \(m \searrow \underline{h}_{0}\). Thus \(h(x) \leq m+M L_{m}{ }^{2}\) implies that \(x-x_{0}\) is small as \(m \searrow \underline{h}_{0}\). Then, \(\left|x-x_{0}\right|^{3}=o\left(\left|x-x_{0}\right|^{2}\right)=o\left(L_{m}{ }^{2}+L_{m}{ }^{2} U_{Q}\left(x^{\prime}\right)\right)\) since \(U_{Q}\left(x^{\prime}\right) \sim \frac{1}{2} Q\left(x^{\prime}\right)\) as \(\left|x^{\prime}\right| \rightarrow+\infty\). Therefore \(R^{\prime}(x)=o\left(L_{m}{ }^{2}+L_{m}{ }^{2} U_{Q}\left(x^{\prime}\right)\right)\) and we deduce from (A.11) a bound for \(U_{Q}\left(x^{\prime}\right)\), hence for \(x^{\prime}\). Note in particular that the minimum of \(h\left(x_{0}+L_{m} x^{\prime}\right)\) is achieved in a fixed compact set of \(\mathbb{R}^{2}\), and then (A.9), (A.11) yield
\[
\underline{h}:=\min _{\Omega} h=O\left(L_{m}{ }^{3}+m\right) .
\]

Next, we use \(h\) to construct an exterior and an interior barrier for \(H_{m}\). The exterior barrier is defined by \(h_{\text {out }}=\max \left(h-\delta L_{m}{ }^{2}, m\right)\). Where \(h_{\text {out }}=m\) it is obvious that \(-\Delta h_{\text {out }}+h_{\text {out }}=m\). Then by definition \(h_{\text {out }}(x) \neq m\) implies that \(h(x)-\delta L_{m}{ }^{2}>m\) and then from (A.11)-(A.9) if \(m-\underline{h}_{0}\) is small enough, we must have \(x \notin \omega_{Q}\) (recall that \(U_{Q}=0\) in \(E_{Q}\) ). Therefore where \(h_{\text {out }}>m\) we have
\[
-\Delta h_{\text {out }}+h_{\text {out }}=-\Delta h+h-\delta L_{m}{ }^{2}=-\delta L_{m}{ }^{2} .
\]

Therefore \(-\Delta h_{\text {out }}+h_{\text {out }} \leq m \mathbf{1}_{\left\{h_{\text {out }}=m\right\}}\). The other properties of exterior barriers are trivially verified by \(h_{\text {out }}\) thus \(h_{\text {out }} \leq H_{m}\) and then, using (A.12),
\[
\begin{gathered}
\omega_{m} \subset\left\{h_{\text {out }}=m\right\}=\left\{h \leq m+\delta L_{m}^{2}\right\} \subset\left\{x_{0}+L_{m} y \mid U_{Q}(y) \leq 2 \delta\right\} \\
\left\{H_{m} \leq m+M L_{m}^{2}\right\} \subset\left\{h_{\text {out }} \leq m+M L_{m}^{2}\right\} \subset\left\{h \leq m+(M+\delta) L_{m}^{2}\right\} \\
\subset\left\{x_{0}+L_{m} y \mid U_{Q}(y) \leq M+2 \delta\right\} .
\end{gathered}
\]

For the interior barrier, let \(\chi: \mathbb{R}_{+} \rightarrow \mathbb{R}_{+}\)be smooth and such that \(\chi=1\) in a neighborhood of 0 and \(\chi_{\mid[1,+\infty)}=0\). Then let \(\underline{h}=\min \left(m, \min _{\Omega} h\right)\) and
\[
h_{\mathrm{int}}(x)=m+(h(x)-\underline{h}) \varphi(x), \quad \varphi(x)=\chi\left(\frac{d\left(x, \omega_{Q}{ }^{c}\right)}{\delta L_{m}}\right) .
\]
We have \(-\Delta h_{\mathrm{int}}+h_{\mathrm{int}}=-\Delta h+m+h-\underline{h}=m-\underline{h} \geq 0\) on \(\omega_{Q}{ }^{c}\) and \(h_{\mathrm{int}}=1+(m-\underline{h}) \geq 1\) on \(\partial \Omega\). Moreover, \(h_{\text {int }} \geq m\). It remains to check that \(-\Delta h_{\text {int }}+h_{\text {int }} \geq 0\) in \(\omega_{Q}\).

Since \(U_{Q}=0\) on \(E_{Q}\) and using (A.11), (A.9), we have on \(\omega_{Q}\)
\[
\Delta h_{\mathrm{int}}=\varphi \Delta h+2 \nabla \varphi \cdot \nabla h+(h-\underline{h}) \Delta \varphi=O\left(L_{m}+\frac{L_{m}{ }^{2}}{\delta}+\frac{L_{m}{ }^{3}}{\delta^{2}}\right) .
\]
Indeed, since \(U_{Q}=0\) on \(\omega_{Q}\), we have \(h-\underline{h}=O\left(L_{m}{ }^{3}\right)\) and \(\nabla(h-\underline{h})=O\left(L_{m}{ }^{2}\right), \Delta(h-\underline{h})=\) \(O\left(L_{m}\right)\) in \(\omega_{Q}\). It follows that if \(m-\underline{h}_{0}\) is small enough depending on \(\delta\), then \(-\Delta h_{\text {int }}+h_{\text {int }} \geq\) \(m / 2\) in \(\omega_{Q}\), finishing the proof that \(h_{\text {int }}\) is an interior barrier for \(H_{m}\). Then \(h_{\text {int }} \geq H_{m}\) in \(\Omega\) and it follows easily using (A.12) that
\[
\begin{aligned}
\left\{d\left(x, \omega_{Q}{ }^{c}\right)>\delta L_{m}\right\} & \subset\left\{h_{\text {int }}=m\right\} \subset \omega_{m} \\
\left\{H_{m} \geq m+M L_{m}{ }^{2}\right\} \subset & \left\{h_{\text {int }} \geq m+M L_{m}{ }^{2}\right\}=\left\{h \geq m+M L_{m}{ }^{2}\right\} \\
& \subset\left\{x_{0}+L_{m} y \mid U_{Q}(y) \geq M-\delta\right\} .
\end{aligned}
\]
The relation \(\left\{h_{\text {int }} \geq m+M L_{m}{ }^{2}\right\}=\left\{h \geq m+M L_{m}{ }^{2}\right\}\) follows from the fact that \(h_{\text {int }}=h\) outside \(\omega_{Q}\) and that if \(m-\underline{h}_{0}\) is small, then both sets are disjoint from \(\omega_{Q}\) : Indeed if \(x \in \omega_{Q}\) then from (A.9), (A.11) we have \(h(x)-m=O\left(L_{m}{ }^{3}\right)\) and \(h_{\text {int }}(x)-m=O\left(L_{m}{ }^{3}\right)\) from (A.13). Then, (A.8) follows from (A.14), (A.15). The fact that \(\left|\omega_{m}\right| \sim L_{m}{ }^{2}\) as \(m \rightarrow \underline{h}_{0}\) is an easy consequence. \(\square\)

\section*{References}
\begin{itemize}
\item[] [ACO] G. Alberti, R. Choksi, F. Otto, Uniform Energy Distribution for an Isoperimetric Problem With Long-range Interactions. Journal Amer. Math. Soc. 22, no 2 (2009), 569-605.
\item[] [AM] G. Alberti, S. Müller, A new approach to variational problems with multiple scales. Comm. Pure Appl. Math. 54, no. 7 (2001), 761-825.
\item[] [AS] A. Aftalion, S. Serfaty, Lowest Landau level approach in superconductivity for the Abrikosov lattice close to \(H_{c_{2}}\). Selecta Math 13 (2007), no. 2, 183-202.
\item[] [Ay] H. Aydi, Doctoral Dissertation. Université Paris-12, 2004.
\end{itemize}
[AyS] H. Aydi, E. Sandier, Vortex analysis of the periodic Ginzburg-Landau model. Ann. Inst. H. Poincaré Anal. Non Linéaire 26 (2009), no. 4, 1223-1236.
[Be] M. E. Becker, Multiparameter groups of measure-preserving transformations: a simple proof of Wiener's ergodic theorem. Ann Probability 9, No 3 (1981), 504-509.
[BSS] L. Berlyand, E. Sandier, S. Serfaty, in preparation.
[BBH] F. Bethuel, H. Brezis, F. Hélein, Ginzburg-Landau Vortices, Birkhäuser, 1994.
[Bi] P. Billingsley, Convergence of probability measures. Second edition. Wiley \& Sons, New York, 1999.
[BoS] A. Borodin, S. Serfaty, Renormalized Energy Concentration in Random Matrices, preprint.
[Br] H. Brezis, Problèmes unilatéraux. J. Math. Pures Appl. (9), 51, (1972), 1-168.
[BK] H. Brezis, D. Kinderlehrer The smoothness of Solutions to Nonlinear Variational Inequalities. Indiana Univ. Math. J. 23 (1973/74), 831-844.
[BS] H. Brezis, S. Serfaty, A variational formulation for the two-sided obstacle problem with measure data. Commun. Contemp. Math. 4 (2002), no. 2, 357-374.
[Caf] L. Caffarelli, The regularity of free boundaries in higher dimensions. Acta Math. 139 (1977), no. 3-4, 155-184.
[CF] L.A. Caffarelli, A. Friedman, Convexity of solutions of semilinear elliptic equations, Duke Math. J. 52, Number 2 (1985), 431-456.
[Cas] J. W. S. Cassels, On a problem of Rankin about the Epstein zeta-function. Proc. Glasgow Math. Assoc. 4 (1959), 73-80.
[CO] X. Chen, Y. Oshita, An application of the modular function in nonlocal variational problems. Arch. Rat. Mech. Anal. 186 (2007) 109-132.
[Co] D. L. Cohn, Measure Theory, Birkhaüser, 1980.
[CK] H. Cohn, A. Kumar, Universally optimal distribution of points on spheres. J. Amer. Math. Soc. 20 (2007), no. 1, 99-148.
[DeG] P. G. DeGennes, Superconductivity of metal and alloys. Benjamin, New York and Amsterdam, 1966.
[Di] P. H. Diananda, Notes on two lemmas concerning the Epstein zeta-function. Proc. Glasgow Math. Assoc. 6, (1964), 202-204.
[DM] J. Dolbeault, R. Monneau, Convexity Estimates for Nonlinear Elliptic Equations and Application to Free Boundary Problems. Ann. Inst. H. Poincaré, Analyse Non Linéaire 19, No 6, 903-926 (2002).
[Du] R. Dudley, Real analysis and probability, Cambridge Studies in Advanced Mathematics, 74, Cambridge University Press, 2002.
[En1] V. Ennola, A remark about the Epstein zeta function. Proc Glasg Math Assoc. 6, (1964), 198-201.
[En2] V. Ennola, On a problem about the Epstein zeta-function. Proc. Cambridge Philos. Soc. 60 (1964), 855-875.
[FH1] S. Fournais, B. Helffer, On the third critical field in Ginzburg-Landau theory. Comm. Math. Phys. 266, 153-196 (2006).
[FH2] S. Fournais, B. Helffer, Spectral Methods in Surface Superconductivity, to appear in Progress in Nonlinear Differential Equations, Birkhäuser.
[Fr] J. Frehse, On the regularity of the solution of a second order variational inequality. Boll. Un. Mat. Ital. (4) 6 (1972), 312-315.
[FP] A. Friedman, D. Phillips, The free boundary of a semilinear elliptic equation. Trans. Amer. Math. Soc. 282 (1984), no. 1, 153-182.
[GMS1] D. Goldman, C. Muratov, S. Serfaty, The \(\Gamma\)-limit of the two dimensional Ohta-Kawasaki energy. Part I: Droplet density, http://arxiv.org/abs/1201.0222.
[GMS2] D. Goldman, C. Muratov, S. Serfaty, The \(\Gamma\)-limit of the two dimensional Ohta-Kawasaki energy. Part II: Derivation of the renormalized energy, in preparation.
[HH] R. M. Hervé, M. Hervé, Étude qualitative des solutions réelles d'une équation différentielle liée à l'équation de Ginzburg-Landau. Ann. Inst. H. Poincaré Anal. Non Linéaire 11 (1994), no. 4, 427-440.
[Is] V. M. Isakov, Inverse theorems on the smoothness of potentials. Differencial'nye Uravnenija 11 (1975), 66-74, 202.
[Je] R. L. Jerrard, Lower bounds for generalized Ginzburg-Landau functionals. SIAM J. Math. Anal. 30 (1999), no. 4, 721-746.
[JS] R. L. Jerrard, H. M. Soner, The Jacobian and the Ginzburg-Landau energy. Calc. Var. Partial Differential Equations 14 (2002), no. 2, 151-191.
[Ka] B. Kawohl, When are solutions to nonlinear elliptic boundary value problems convex?, Comm. PDE 10 (1985), 1213-1225.
[KN] D. Kinderlehrer, L. Nirenberg, Regularity in free boundary problems. Ann. Scuola Norm. Sup. Pisa Cl. Sci. (4) 4 (1977), no. 2, 373-391.
[KS] D. Kinderlehrer, G. Stampacchia, An introduction to variational inequalities and their applications, Pure and Applied Mathematics, 88. Academic Press, 1980.
[KL] N. Korevaar, J.L. Lewis, Convex solutions of certain elliptic equations have constant rank Hessians. Arch. Rational Mech. Anal. 97 (1987), No. 1, 19-32.
[La1] S. Lang, Elliptic functions, Springer-Verlag, New York, 1987.
[La2] S. Lang, Introduction to Arakelov theory, Springer-Verlag, New York, 1988.
[Mi] P. Mironescu, Les minimiseurs locaux pour l'équation de Ginzburg-Landau sont à symétrie radiale. C. R. Acad. Sci. Paris Sér. I Math. 323 (1996), no. 6, 593-598.
[Mo] R. Monneau, A brief overview on the obstacle problem. European Congress of Mathematics, Vol. II , 303-312, Progr. Math., 202, Birkhäuser, Basel, 2001
[Mont] H. L. Montgomery, Minimal Theta functions. Glasgow Math J. 30, (1988), No. 1, 75-85, (1988).
[Mu] C. Muratov, Droplet phases in non-local Ginzburg-Landau models with Coulomb repulsion in two dimensions, to appear in Comm. Math. Phys.
[Rad] C. Radin, The ground state for soft disks. J. Stat. Phys. 26 (2), (1981), 367-372.
[Ran] R. A. Rankin, A minimum problem for the Epstein zeta function,. Proc. Glasgow Math. Assoc, 1 (1953), 149-158.
[Ri] N. M. Rivière, Singular integrals and multiplier operators. Ark. Mat. 9, 243-278. (1971).
[ST] E. Saff, V. Totik, Logarithmic potentials with external fields, Springer-Verlag, Berlin, 1997.
[SST] D. Saint-James, G. Sarma, E. J. Thomas, Type-II superconductivity. Pergamon Press, Oxford, 1969.
[Sa] E. Sandier, Lower bounds for the energy of unit vector fields and applications. J. Funct. Anal. 152 (1998), No. 2, 379-403.
[SS1] E. Sandier, S. Serfaty, Global Minimizers for the Ginzburg-Landau Functional below the First critical Magnetic Field. Annales Inst. H. Poincaré, Anal. non linéaire 17, (2000), No 1, 119-145.
[SS2] E. Sandier, S. Serfaty, The decrease of bulk-superconductivity close to the second critical field in the Ginzburg-Landau model. SIAM J. Math. Anal. 34 (2003), No. 4, 939-956.
[SS3] E. Sandier, S. Serfaty, Improved Lower Bounds for Ginzburg-Landau Energies via Mass Displacement, to appear in Analysis and PDE, http://arxiv.org/abs/1011.4616.
[SS4] E. Sandier, S. Serfaty, Vortices in the Magnetic Ginzburg-Landau Model, Birkhäuser, 2007.
[SS5] Erratum to the above, available at www.ann.jussieu.fr/~serfaty/publis.html
[SS6] E. Sandier, S. Serfaty, 2D Coulomb Gases and the Renormalized Energy, preprint.
[SS7] E. Sandier, S. Serfaty, 1D Log Gases and the Renormalized Energy, in preparation.
[ST] S. Serfaty, I. Tice, Lorentz Space Estimates for the Coulombian Renormalized Energy, to appear in Comm. Contemp. Math.
[St] M. Struwe, On the asymptotic behavior of minimizers of the Ginzburg-Landau model in 2 dimensions. Diff. and Int. Equations 7 (1994). No 5-6, 1613-1624.
[Th] F. Theil, A proof of crystallization in two dimensions. Comm. Math. Phys. 262 (2006), No. 1, 209-236.
[Ti] M. Tinkham, Introduction to superconductivity. Second edition. McGraw-Hill, New York, 1996.

Etienne Sandier
Université Paris-Est,
LAMA - CNRS UMR 8050,
61, Avenue du Général de Gaulle, 94010 Créteil. France
\& Institut Universitaire de France
sandier@u-pec.fr
Sylvia Serfaty
UPMC Univ Paris 06, UMR 7598 Laboratoire Jacques-Louis Lions,
Paris, F-75005 France ;
CNRS, UMR 7598 LJLL, Paris, F-75005 France
\& Courant Institute, New York University
251 Mercer st, NY NY 10012, USA
serfaty@ann.jussieu.fr