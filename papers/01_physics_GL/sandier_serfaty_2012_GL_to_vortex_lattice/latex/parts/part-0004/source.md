Now if \(j \in H_{\varepsilon}^{i}\) then \(d_{p}\left(j, J_{i}\right)<\eta_{3}\) and we deduce from (4.69) that for every \(\lambda \in K_{R_{\varepsilon}} \backslash \Gamma(j)\) we have
\[
d_{\mathcal{B}}\left(\delta_{\theta_{\lambda} j}, \delta_{\theta_{\lambda} J_{i}}\right)<\varepsilon .
\]

Using (4.81) together with Lemmas 4.18, 4.17, and the bound (4.66), we deduce from (4.68) that \(d_{\mathcal{B}}\left(P, P^{\prime \prime \prime}\right)<C \varepsilon(|\log \varepsilon|+1)\), where
\[
P^{\prime \prime \prime}=\sum_{1 \leq i \leq N_{\varepsilon}} p_{i} f_{K_{R_{\varepsilon}}} \delta_{\theta_{\lambda} J_{i}} d \lambda, \quad \text { where } \quad p_{i}=P\left(H_{\varepsilon}^{i}\right)
\]
We now replace \(p_{i}\) in the definition (4.82) by
\[
\frac{n_{i}}{q_{\varepsilon}{ }^{2}}, \quad \text { where } \quad n_{i}=\left[q_{\varepsilon}{ }^{2} p_{i}\right] .
\]
Then \(\sum_{i=1}^{N_{\varepsilon}} n_{i} \leq q_{\varepsilon}{ }^{2}\) and
\[
\sum_{1 \leq i \leq N_{\varepsilon}}\left|\frac{n_{i}}{q_{\varepsilon}^{2}}-p_{i}\right|<\frac{N_{\varepsilon}}{q_{\varepsilon}^{2}}<\eta_{0} .
\]
Then Lemma 4.17 implies that \(d_{\mathcal{B}}\left(P, P^{(4)}\right)<C \varepsilon(|\log \varepsilon|+1)\) where
\[
P^{(4)}=\sum_{1 \leq i \leq N_{\varepsilon}} \frac{n_{i}}{q_{\varepsilon}^{2}} \int_{K_{R_{\varepsilon}}} \delta_{\theta_{\lambda} J_{i}} d \lambda .
\]

Now we let \(K_{\varepsilon}=\left[-q_{\varepsilon} R_{\varepsilon}, q_{\varepsilon} R_{\varepsilon}\right]^{2}\), and \(n_{0}:=q_{\varepsilon}{ }^{2}-\sum_{i=1}^{N_{\varepsilon}} n_{i}\), so that \(\sum_{i=0}^{N_{\varepsilon}} n_{i}=q_{\varepsilon}{ }^{2}\). Then we divide \(K_{\varepsilon}\) in a collection \(\mathcal{L}_{\varepsilon}\) of \(q_{\varepsilon}{ }^{2}\) identical subrectangles which are translates of \(K_{R_{\varepsilon}}\), and for each \(0 \leq i \leq N_{\varepsilon}\) we choose \(n_{i}\) subrectangles in an arbitrary way and call the collection of these subrectangles \(\mathcal{L}_{\varepsilon, i}\), so that \(\left\{\mathcal{L}_{\varepsilon, i}\right\}_{0 \leq i \leq N_{\varepsilon}}\) is a partition of \(\mathcal{L}_{\varepsilon}\).

Let us call \(J_{i, R_{\varepsilon}}\) the currents obtained from \(J_{i}\) using Proposition 4.2. They satisfy (4.76) and (4.78). We claim that, as a consequence of the latter, we have for any \(L \in \mathcal{L}_{\varepsilon, i}\) that
\[
j^{\prime}=J_{i, R_{\varepsilon}} \text { on } K_{R_{\varepsilon}} \Longrightarrow d_{\mathcal{B}}\left(\int_{K_{R_{\varepsilon}}} \delta_{\theta_{\lambda} J_{i}} d \lambda, \int_{K_{R_{\varepsilon}}} \delta_{\theta_{\lambda} j^{\prime}} d \lambda\right)<C \varepsilon(|\log \varepsilon|+1)
\]
This goes as follows: (i) Using (4.66) and Lemma 4.17, integrating on \(\left.K_{\left(1-\eta_{0}\right) R_{\varepsilon}} \backslash \Gamma_{( } J_{i}\right)\) instead of \(K_{R_{\varepsilon}}\) induces an error of \(C \varepsilon\). (ii) From (4.78), and (4.79) applied to \(\theta_{\lambda} J_{i}\) by \(\theta_{\lambda} j^{\prime}\) we have \(d_{\mathcal{B}}\left(\delta_{\theta_{\lambda} J_{i}}, \delta_{\theta_{\lambda} j^{\prime}}\right)<\varepsilon\) and thus in view of Lemma 4.19 we may replace \(\theta_{\lambda} J_{i}\) by \(\theta_{\lambda} j^{\prime}\) in the integral with an error of \(C \varepsilon|\log \varepsilon|\) at most. (iii) Using (4.66) and Lemma 4.17 again, we may integrate back on \(K_{R_{\varepsilon}}\) rather than on \(\left.K_{\left(1-\eta_{0}\right) R_{\varepsilon}} \backslash \Gamma_{( } J_{i}\right)\), with an additional error of \(C \varepsilon\). this proves (4.86).

Then combining (4.86) with (4.85) and \(d_{\mathcal{B}}\left(P, P^{(4)}\right)<C \varepsilon(|\log \varepsilon|+1\) ), using Lemma 4.19 we find \(d_{\mathcal{B}}\left(P, P^{(5)}\right)<C \varepsilon(|\log \varepsilon|+1)\), where
\[
P^{(5)}=\sum_{1 \leq i \leq N_{\varepsilon}} \frac{n_{i}}{q_{\varepsilon}^{2}} \int_{K_{R_{\varepsilon}}} \delta_{\theta_{\lambda} \tilde{J}_{i, R_{\varepsilon}}} d \lambda
\]
and \(\tilde{J}_{i, R_{\varepsilon}}\) is an arbitrary field in \(L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)\) such that \(\tilde{J}_{i, R_{\varepsilon}}=J_{i, R_{\varepsilon}}\) on \(K_{R_{\varepsilon}}\), the constant \(C\) being independent of the choice of \(\tilde{J}_{i, R_{\varepsilon}}\).

We chose above an arbitrary \(J_{0}\) in \(\mathcal{A}_{1}\) such that \(W_{K}\left(J_{0}\right)<+\infty\). Let the sum in (4.87) range over \(0 \leq i \leq N_{\varepsilon}\) instead of \(1 \leq i \leq N_{\varepsilon}\), this defines a measure \(P^{(6)}\) such that, by (4.80),
\[
\left\|P^{(5)}-P^{(6)}\right\| \leq \frac{n_{0}}{q_{\varepsilon}{ }^{2}} \leq \eta_{0},
\]
where we have used (4.84) and the fact that \(1-\sum_{i} p_{i}=P\left(H_{\varepsilon}{ }^{c}\right)<\eta_{0}\), from (4.82), (4.65). Hence using Lemma 4.17 we have \(d_{\mathcal{B}}\left(P^{(5)}, P^{(6)}\right)<\varepsilon\) and then \(d_{\mathcal{B}}\left(P, P^{(6)}\right)<C \varepsilon(|\log \varepsilon|+1)\).

We now define the vector field \(j_{\varepsilon}: \mathbb{R}^{2} \rightarrow \mathbb{R}^{2}\) by letting \(j_{\varepsilon}(x)=J_{i, R_{\varepsilon}}\left(x-x_{L}\right)\) on every \(L \in \mathcal{L}_{\varepsilon, i}, 0 \leq i \leq N_{\varepsilon}\) - where \(x_{L}\) is the center of \(L\) and thus \(L=x_{L}+K_{R_{\varepsilon}}\) - and by requiring \(j_{\varepsilon}\) to be \(K_{\varepsilon}\)-periodic. For every \(L \in \mathcal{L}_{\varepsilon, i}\) we have \(j_{\varepsilon}\left(x_{L}+\cdot\right)=J_{i, R_{\varepsilon}}\) on \(K_{R_{\varepsilon}}\), therefore we may choose \(\tilde{J}_{i, R_{\varepsilon}}=j_{\varepsilon}\left(x_{L}+\cdot\right)\) in (4.87) and then
\[
\int_{K_{\varepsilon}} \delta_{\theta_{\lambda} j_{\varepsilon}} d \lambda=\sum_{\substack{0 \leq i \leq N_{\varepsilon} \\ L \in \mathcal{L}_{\varepsilon, i}}} \int_{L} \delta_{\theta_{\lambda} j_{\varepsilon}} d \lambda=\sum_{\substack{0 \leq i \leq N_{\varepsilon} \\ L \in \overline{\mathcal{L}}_{\varepsilon, i}}} \int_{K_{R_{\varepsilon}}} \delta_{\theta_{\lambda} j_{\varepsilon}\left(x_{L}+\cdot\right)} d \lambda=\sum_{0 \leq i \leq N_{\varepsilon}} n_{i} \int_{K_{R_{\varepsilon}}} \delta_{\theta_{\lambda} \tilde{J}_{i, R_{\varepsilon}}} d \lambda .
\]
Therefore we may summarize the discussion concerning \(P^{(5)}, P^{(6)}\) by writing
\[
d_{\mathcal{B}}\left(P, P^{(6)}\right)<C \varepsilon(|\log \varepsilon|+1), \quad P^{(6)}=\int_{K_{\varepsilon}} \delta_{\theta_{\lambda} j_{\varepsilon}} d \lambda .
\]

Note that since \(J_{i, R_{\varepsilon}}=0\) outside \(K_{R_{\varepsilon}}\), and \(J_{i, R_{\varepsilon}} \cdot \tau=0\) on \(\partial K_{R_{\varepsilon}}\) we have, in \(K_{\varepsilon}\),
\[
j_{\varepsilon}=\sum_{\substack{1 \leq i \leq N_{\varepsilon} \\ L \in \mathcal{L}_{\varepsilon, i}}} J_{i, R_{\varepsilon}}\left(\cdot-x_{L}\right), \quad \operatorname{curl} j_{\varepsilon}=2 \pi \sum_{p \in \Lambda_{\varepsilon}} \delta_{p}-1, \quad j_{\varepsilon} \cdot \tau=0 \text { on } \partial K_{\varepsilon} .
\]
where \(\Lambda_{\varepsilon}\) is a finite subset of the interior of \(K_{\varepsilon}\). This completes the construction of \(j_{\varepsilon}\).
Estimate of the energy. We have
\[
W\left(j_{\varepsilon}, \mathbf{1}_{K_{\varepsilon}}\right)=\sum_{\substack{0 \leq i \leq N_{\varepsilon} \\ L \in \mathcal{L}_{\varepsilon, i}}} W\left(J_{i, R_{\varepsilon}}\left(\cdot-x_{L}\right), \mathbf{1}_{L}\right)=\sum_{\substack{0 \leq i \leq N_{\varepsilon} \\ L \in \mathcal{L}_{\varepsilon, i}}} W\left(J_{i, R_{\varepsilon}}, \mathbf{1}_{K_{R_{\varepsilon}}}\right) .
\]
From (4.76) applied to the \(J_{i}\) 's we deduce that
\[
W\left(j_{\varepsilon}, \mathbf{1}_{K_{\varepsilon}}\right) \leq\left|K_{R_{\varepsilon}}\right| \sum_{i=0}^{N_{\varepsilon}} n_{i}\left(W_{K}\left(J_{i}\right)+C \varepsilon\right) .
\]
Now from (4.84) and the fact that \(1-\sum_{i} p_{i}=P\left(H_{\varepsilon}{ }^{c}\right)<\varepsilon\) we deduce that \(n_{0} \leq N_{\varepsilon}+q_{\varepsilon}{ }^{2} \varepsilon\), and then from (4.80) that \(n_{0} \leq C \varepsilon q_{\varepsilon}{ }^{2}\), where we have included \(W_{K}\left(J_{0}\right)\) in the constant. This and (4.91), together with the estimates (4.84), (4.80) and the definition of \(p_{i}\) in (4.82), implies that
\[
W\left(j_{\varepsilon}, \mathbf{1}_{K_{\varepsilon}}\right) \leq q_{\varepsilon}^{2}\left|K_{R_{\varepsilon}}\right|\left(\sum_{i=1}^{N_{\varepsilon}} P\left(H_{\varepsilon}^{i}\right) W_{K}\left(J_{i}\right)+C \varepsilon\right),
\]
and then from (4.70), and since \(\left|K_{\varepsilon}\right|=q_{\varepsilon}{ }^{2}\left|K_{R_{\varepsilon}}\right|\), that
\[
W\left(j_{\varepsilon}, \mathbf{1}_{K_{\varepsilon}}\right) \leq\left|K_{\varepsilon}\right|\left(\int_{H_{\varepsilon}} W_{K}(j) d P(j)+C \varepsilon\right) \leq\left|K_{\varepsilon}\right|\left(\int W_{K}(j) d P(j)+C \varepsilon\right),
\]
using (4.65) and the fact from Proposition 4.1 that \(W_{K}\) is bounded below.
Choosing a sequence \(\{\varepsilon\} \rightarrow 0\) we thus obtain a sequence \(\{R\}\) tending to \(+\infty\), where \(R=q_{\varepsilon} R_{\varepsilon}\) and a sequence of currents \(\left\{j_{R}\right\}\), where \(j_{R}=j_{\varepsilon}\) such that (4.7) is satisfied - this is
(4.90) - and \(\limsup _{R \rightarrow \infty} \frac{W\left(j_{R}, \mathbf{1}_{K_{R}}\right)}{\left|K_{R}\right|} \leq \int W_{K}(j) d P(j)\) - this is (4.92). Moreover from (4.89) we have \(P_{R} \rightarrow P\), using the notations of Corollary 4.5. Thus Corollary 4.5 is proved.

\section*{Part II \\ From Ginzburg-Landau to the renormalized energy}

\section*{5 The energy-splitting formula and the blow up}

In this section, we return to the Ginzburg-Landau energy and prove an algebraic splitting formula on it already discussed in Section 1.8, as well as results on the splitting function. We recall that if \(\lim _{\varepsilon \rightarrow 0} h_{\mathrm{ex}} /|\log \varepsilon|>\lambda_{\Omega}\), then \(h_{0, \varepsilon}\) may be used as the splitting function. Only when the limit is equal to \(\lambda_{\Omega}\) does one need to use \(h_{\varepsilon, N}\) with \(N \neq N_{0}\) instead.

We recall \(h_{0, \varepsilon}\) is the minimizer of (1.35) and \(h_{\varepsilon, N}\) is given by (1.40). We also introduce the notation of the appendix: for \(m \in(-\infty, 1], H_{m}\) denotes the minimizer of
\[
\min _{h-1 \in H_{0}^{1}(\Omega)}(1-m) \int_{\Omega}|-\Delta H+H|+\frac{1}{2} \int_{\Omega}|\nabla H|^{2}+|H-1|^{2} .
\]
\(H_{m}\) is the solution of an obstacle problem and its properties are studied in the appendix. In particular \(H_{m} \geq m\) and \(-\Delta H_{m}+H_{m}=m \mathbf{1}_{\omega_{m}}\), where \(\omega_{m}=\left\{H_{m}=m\right\}\) is the so-called coincidence set. We have

Lemma 5.1. For any \(0 \leq N \leq \frac{|\Omega| h_{\mathrm{ex}}}{2 \pi}\) there exists a unique \(m \in\left[1-\frac{1}{2 \lambda_{\Omega}}, 1\right]\) (and conversely) such that \(h_{\varepsilon, N}=h_{\mathrm{ex}} H_{m}\), and \(m\) and \(N\) are related by \(2 \pi N=h_{\mathrm{ex}} m\left|\omega_{m}\right|\). Moreover \(m\) and \(\left|\omega_{m}\right|\) are continuous increasing functions of \(N\).

Proof. The minimization problem (1.40) has a unique minimizer \(h_{\varepsilon, N}\) by convexity. On the other hand, by the theory of Lagrange multipliers, \(h_{\varepsilon, N}\) is the minimizer of
\[
\min _{h-h_{\mathrm{ex}} \in H_{0}^{1}(\Omega)} \frac{1}{2} \int_{\Omega}|\nabla h|^{2}+\left|h-h_{\mathrm{ex}}\right|^{2}+\lambda \int_{\Omega}|-\Delta h+h|
\]
for some number \(\lambda\) characterized by the fact that the unique minimizer satisfies \(\int_{\Omega}|-\Delta h+h|=2 \pi N\). But this minimizer is precisely \(h_{\mathrm{ex}} H_{m}\) with \(m\) such that \(2 \pi N=\) \(h_{\mathrm{ex}} m\left|\omega_{m}\right|\) hence \(h_{\varepsilon, N}=h_{\mathrm{ex}} H_{m}\). From Proposition A.1, \(m \mapsto\left|\omega_{m}\right|\) is continuous increasing and one to one from \(I=\left[1-\frac{1}{2 \lambda_{\Omega}}, 1\right]\) to \([0,|\Omega|]\), hence if \(2 \pi N\) is between 0 and \(h_{\mathrm{ex}}|\Omega|\), then there exists a unique \(m \in I\) such that \(h_{\varepsilon, N}=h_{\mathrm{ex}} H_{m}\), and \(m\) is a continuous increasing function of \(2 \pi N / h_{\mathrm{ex}}\) - hence of \(N\) - characterized by \(m\left|\omega_{m}\right|=2 \pi N h_{\mathrm{ex}}\), and obviously \(\left|\omega_{m}\right|\) is too. \(\square\)

We will denote by \(m_{\varepsilon, N}\) the \(m\) corresponding to \(h_{\varepsilon, N}\), and note that
\[
0<1-\frac{1}{2 \lambda_{\Omega}} \leq m_{\varepsilon, N} \leq 1 .
\]

It follows from Lemma 5.1 that \(h_{\varepsilon, N}\) is also the solution to an obstacle problem, hence \(h_{\varepsilon, N} \in C^{1,1}\) (see [Fr]) and satisfies \(h_{\mathrm{ex}} m_{\varepsilon, N} \leq h_{\varepsilon, N} \leq h_{\mathrm{ex}}\) and
\[
\mu_{\varepsilon, N}:=-\Delta h_{\varepsilon, N}+h_{\varepsilon, N}=m_{\varepsilon, N} h_{\mathrm{ex}} \mathbf{1}_{\omega_{\varepsilon, N}}, \quad \text { where } \quad \omega_{\varepsilon, N}=\left\{h_{\varepsilon, N}=h_{\mathrm{ex}} m_{\varepsilon, N}\right\} .
\]
Note that \(\mu_{\varepsilon, N}(\Omega)=2 \pi N\).
We will also let
\[
c_{\varepsilon, N}:=h_{\mathrm{ex}}\left(m_{\varepsilon, N}-m_{0, \varepsilon}\right)=h_{\mathrm{ex}} m_{\varepsilon, N}-h_{\mathrm{ex}}+\frac{1}{2}\left|\log \varepsilon^{\prime}\right| .
\]
It is immediate from (1.48), (5.2) that
\[
c_{\varepsilon, N}=O\left(h_{\mathrm{ex}}\right) .
\]
The minimizer \(h_{0, \varepsilon}\) of (1.35) is equal to \(h_{\varepsilon, N_{0}}\), where \(N_{0}\) is given by (1.38). Moreover, we recall (see (1.36)) that \(h_{0, \varepsilon}=h_{\mathrm{ex}}-\frac{1}{2}\left|\log \varepsilon^{\prime}\right|\) on its coincidence set, hence \(h_{\mathrm{ex}} m_{\varepsilon, N_{0}}=h_{\mathrm{ex}}-\frac{1}{2}\left|\log \varepsilon^{\prime}\right|\) and \(c_{\varepsilon, N_{0}}=0\).

On the other hand \(H_{m}\) is increasing with respect to \(m\), see Proposition A.1, hence if \(m_{1} \leq m_{2}\) then \(H_{m_{1}} \leq H_{m_{2}}\) (see Proposition A. 1 in the appendix) so
\[
c_{\varepsilon, N} \geq 0 \quad \text { if } N \geq N_{0} \quad c_{\varepsilon, N} \leq 0 \quad \text { if } N \leq N_{0} .
\]
We will be most interested in the cases where \(N\) is one of the two integers closest to \(N_{0}\).

\subsection*{5.1 Energy-splitting}

Let \(h_{\mu}\), a "splitting function", be any function such that \(\mu:=-\Delta h_{\mu}+h_{\mu} \in L^{2}(\Omega)\) and \(h_{\mu}=h_{\mathrm{ex}}\) on \(\partial \Omega\). Let
\[
A_{1}=A-\nabla^{\perp} h_{\mu} .
\]
Then,
Lemma 5.2. For any \((u, A)\) and \(h_{\mu}\) as above we have
\[
\begin{aligned}
& G_{\varepsilon}(u, A)=\frac{1}{2}\left\|h_{\mu}-h_{\mathrm{ex}}\right\|_{H^{1}(\Omega)}^{2}+\frac{1}{2} \int_{\Omega}\left(|u|^{2}-1\right)\left|\nabla h_{\mu}\right|^{2}+ \\
& \quad+\frac{1}{2} \int_{\Omega}\left|\nabla_{A_{1}} u\right|^{2}+\left(\operatorname{curl} A_{1}-\mu\right)^{2}+\frac{\left(1-|u|^{2}\right)^{2}}{2 \varepsilon^{2}}+\int_{\Omega}\left(h_{\mu}-h_{\mathrm{ex}}\right)\left(\mu\left(u, A_{1}\right)-\mu\right)
\end{aligned}
\]
Proof. From (5.5), we have
\[
\left|\nabla_{A} u\right|^{2}=\left|\nabla_{A_{1}} u\right|^{2}-2 \nabla^{\perp} h_{\mu} \cdot j\left(u, A_{1}\right)+|u|^{2}\left|\nabla h_{\mu}\right|^{2},
\]
where we have used the notation \(j(u, A)=\left(i u, \nabla_{A} u\right)\). Also, since \(\operatorname{curl} A=\operatorname{curl} A_{1}+\Delta h_{\mu}=\) \(\operatorname{curl} A_{1}-\mu+h_{\mu}\), we may write
\[
\left(\operatorname{curl} A-h_{\mathrm{ex}}\right)^{2}=\left(h_{\mu}-h_{\mathrm{ex}}\right)^{2}+2\left(\operatorname{curl} A_{1}-\mu\right)\left(h_{\mu}-h_{\mathrm{ex}}\right)+\left(\operatorname{curl} A_{1}-\mu\right)^{2} .
\]

Replacing in (1.22) and integrating by parts the term \(\nabla^{\perp} h_{\mu} \cdot j\left(u, A_{1}\right)\), using the fact that \(h_{\mu}=h_{\mathrm{ex}}\) on \(\partial \Omega\), we find
\[
\begin{aligned}
& \quad G_{\varepsilon}(u, A)=\frac{1}{2}\left\|h_{\mu}-h_{\mathrm{ex}}\right\|_{H^{1}(\Omega)}^{2}+\frac{1}{2} \int_{\Omega}\left(|u|^{2}-1\right)\left|\nabla h_{\mu}\right|^{2}+ \\
& +\frac{1}{2} \int_{\Omega}\left|\nabla_{A_{1}} u\right|^{2}+\left(\operatorname{curl} A_{1}-\mu\right)^{2}+\frac{\left(1-|u|^{2}\right)^{2}}{2 \varepsilon^{2}}+\int_{\Omega}\left(h_{\mu}-h_{\mathrm{ex}}\right)\left(\operatorname{curl} j\left(u, A_{1}\right)+\operatorname{curl} A_{1}-\mu\right) .
\end{aligned}
\]
This yields (5.6), using the fact that \(\mu\left(u, A_{1}\right)=\operatorname{curl} j\left(u, A_{1}\right)+\operatorname{curl} A_{1}\). \(\square\)

Using the particular choice of splitting function \(h_{\mu}=h_{\varepsilon, N}\) in Lemma 5.2, we obtain the following result:

Proposition 5.3. Let \(0 \leq N \leq \frac{h_{\mathrm{ex}}|\Omega|}{2 \pi}\) and let \(h_{\varepsilon, N}\) be the corresponding minimizer of (1.40), then for any \((u, A)\), denoting \(A_{1, \varepsilon}=A-\nabla^{\perp} h_{\varepsilon, N}\), and using the notation (1.41) we have
\[
G_{\varepsilon}(u, A)=G_{\varepsilon}^{N}+F_{\varepsilon}\left(u, A_{1, \varepsilon}\right)-\frac{1}{2} \int_{\Omega}\left(1-|u|^{2}\right)\left|\nabla h_{\varepsilon, N}\right|^{2},
\]
where
\[
\begin{aligned}
F_{\varepsilon}(u, A)=\frac{1}{2} \int_{\Omega}\left|\nabla_{A} u\right|^{2}+ & \left(\operatorname{curl} A-\mu_{\varepsilon, N}\right)^{2}+\frac{\left(1-|u|^{2}\right)^{2}}{2 \varepsilon^{2}} \\
& +\int_{\Omega}\left(h_{\varepsilon, N}-h_{\mathrm{ex}}-c_{\varepsilon, N}\right) \mu(u, A)+c_{\varepsilon, N} \int_{\Omega}\left(\mu(u, A)-\mu_{\varepsilon, N}\right)
\end{aligned}
\]
Proof. In (5.6), we replace \(\int_{\Omega}\left(h_{\varepsilon, N}-h_{\mathrm{ex}}\right)\left(\mu\left(u, A_{1, \varepsilon}\right)-\mu_{\varepsilon, N}\right)\) by using the fact that by definition of \(h_{\varepsilon, N}\), on the support of \(\mu_{\varepsilon, N}, h_{\varepsilon, N}-h_{\mathrm{ex}}=h_{\mathrm{ex}} m_{\varepsilon, N}-h_{\mathrm{ex}}=-\frac{1}{2}\left|\log \varepsilon^{\prime}\right|+c_{\varepsilon, N}\) and \(\int_{\Omega} \mu_{\varepsilon, N}=2 \pi N\). \(\square\)

Note that the functional \(F_{\varepsilon}\) depends on \(N\) but for simplicity we will not denote that dependence.

\subsection*{5.2 Dependence on \(N\)}

We have the following
Lemma 5.4. For \(N \in\left[0, \frac{|\Omega| h_{\mathrm{ex}}}{2 \pi}\right]\) we have
\[
\frac{d G_{\varepsilon}^{N}}{d N}=2 \pi h_{\mathrm{ex}}\left(m-m_{0, \varepsilon}\right)
\]
where \(m\) is the one-to-one function of \(N\) given by Lemma 5.1. Moreover, \(G_{\varepsilon}^{N}\) is minimized uniquely at \(N_{0}\) and minimized among integers at \(N_{0}^{-}\)or \(N_{0}^{+}\)(or both) where \(N_{0}^{-}\)is the largest integer below \(N_{0}\) and \(N_{0}^{+}\)the smallest integer above.

Proof. From (1.41) and Lemma 5.1 we have
\[
G_{\varepsilon}^{N}=\pi N\left|\log \varepsilon^{\prime}\right|+\frac{1}{2} h_{\mathrm{ex}}{ }^{2}\left\|H_{m}-1\right\|_{H^{1}(\Omega)}^{2}
\]
where \(m\) and \(N\) are related by \(2 \pi N=h_{\mathrm{ex}} m\left|\omega_{m}\right|\). On the other hand, since \(H_{m}\) minimizes (5.1) we have
\[
(1-m) \frac{2 \pi N}{h_{\mathrm{ex}}}+\frac{1}{2}\left\|H_{m}-1\right\|_{H^{1}(\Omega)}^{2} \leq(1-m) \frac{2 \pi N^{\prime}}{h_{\mathrm{ex}}}+\frac{1}{2}\left\|H_{m^{\prime}}-1\right\|_{H^{1}(\Omega)}^{2}
\]
where \(2 \pi N^{\prime}=h_{\mathrm{ex}} m^{\prime}\left|\omega_{m^{\prime}}\right|\). Reversing the roles of \(m\) and \(m^{\prime}\) and taking \(m^{\prime}=m+\delta\) with \(\delta \rightarrow 0\), we obtain
\[
\frac{d}{d m}\left\|H_{m}-1\right\|_{H^{1}(\Omega)}^{2}=\frac{4 \pi}{h_{\mathrm{ex}}}(m-1) \frac{d N}{d m}
\]
(in the sense of \(B V\) derivatives). Inserting into (5.10) we deduce
\[
\frac{d G_{\varepsilon}^{N}}{d N}=\pi\left|\log \varepsilon^{\prime}\right|+2 \pi h_{\mathrm{ex}}(m-1)=2 \pi h_{\mathrm{ex}}\left(m-1+\frac{\left|\log \varepsilon^{\prime}\right|}{2 h_{\mathrm{ex}}}\right)
\]
hence the result (5.9) in view of (1.36). But \(m_{0, \varepsilon}\) is the \(m\) that corresponds to \(N_{0}\). It immediately follows with the monotonicity of \(N \mapsto m\) that \(G_{\varepsilon}^{N}\) is decreasing in [0, \(N_{0}\) ], increasing in \(\left[N_{0}, \frac{|\Omega| h_{\mathrm{ex}}}{2 \pi}\right]\), hence minimized at \(N_{0}\), and minimized among integers at \(N_{0}^{-}\)or \(N_{0}^{+}\). \(\square\)

For the rest of Section 5 and Section 6, \(N \in\left\{N_{0}^{-}, N_{0}^{+}\right\}\). Since \(2 \pi N_{0}=\int_{\Omega} \mu_{0, \varepsilon} \leq\) \(|\Omega|\left(h_{\mathrm{ex}}-\frac{1}{2}\left|\log \varepsilon^{\prime}\right|\right)\), see (1.37), it is clear that \(N_{0}^{-} \leq N_{0}^{+}<\frac{|\Omega| h_{\mathrm{ex}}}{2 \pi}\) so Lemma 5.1 applies and the corresponding \(h_{\varepsilon, N}\) are well-defined. We also record the following

Lemma 5.5. If \(N_{0} \gg 1\) and \(N \in\left\{N_{0}^{-}, N_{0}^{+}\right\}\)then
\[
\lim _{\varepsilon \rightarrow 0} \frac{c_{\varepsilon, N}}{\left|\log \varepsilon^{\prime}\right|}=0 \quad \lim _{\varepsilon \rightarrow 0} m_{\varepsilon, N}=m_{\lambda},
\]
where \(\lambda=\lim _{\varepsilon \rightarrow 0} \frac{h_{\mathrm{ex}}}{|\log \varepsilon|}\) and \(m_{\lambda}=1-\frac{1}{2 \lambda}\).
Proof. First we recall that \(m_{0, \varepsilon}=1-\frac{\left|\log \varepsilon^{\prime}\right|}{2 h_{\mathrm{ex}}}\), hence by definition of \(\lambda\), we have \(\lim _{\varepsilon \rightarrow 0} m_{0, \varepsilon}=\) \(m_{\lambda}\).

Assume that \(N=N_{0}^{+}\). We use the fact, seen in Lemma 5.1, that \(m\) and \(\left|\omega_{m}\right|\) are increasing functions of \(N\). Thus, since \(N_{0} \leq N \leq N_{0}+1\), we have \(\left|\omega_{\varepsilon, N}\right| \geq\left|\omega_{0, \varepsilon}\right|\) and, using
\[
0 \leq m_{\varepsilon, N}-m_{0, \varepsilon}=\frac{2 \pi N_{0}^{+}}{h_{\mathrm{ex}}\left|\omega_{\varepsilon, N}\right|}-\frac{2 \pi N_{0}}{h_{\mathrm{ex}}\left|\omega_{0, \varepsilon}\right|} \leq \frac{2 \pi N_{0}^{+}}{h_{\mathrm{ex}}\left|\omega_{0, \varepsilon}\right|}-\frac{2 \pi N_{0}}{\leq\left|\omega_{0, \varepsilon}\right|} \leq \frac{2 \pi}{h_{\mathrm{ex}}\left|\omega_{0, \varepsilon}\right|}=\frac{m_{0, \varepsilon}}{N_{0}} \leq \frac{1}{N_{0}},
\]
because we always have \(m \leq 1\). Since we are in the regime \(N_{0} \gg 1\), we find that \(m_{\varepsilon, N}\) and \(m_{0, \varepsilon}\) have the same limit, that is \(m_{\lambda}\). The case \(N=N_{0}^{-}\)is treated analogously, and we deduce in both cases
\[
\left|m_{\varepsilon, N}-m_{0, \varepsilon}\right| \leq O\left(\frac{1}{N_{0}}\right) .
\]

Assume then that \(h_{\mathrm{ex}} \leq O(|\log \varepsilon|)\), from (5.3) and (5.13), we deduce \(c_{\varepsilon, N}=o\left(h_{\mathrm{ex}}\right)\), which proves (5.12). If \(h_{\mathrm{ex}} \gg|\log \varepsilon|\), then \(m_{0, \varepsilon} \sim 1\) and \(2 \pi N_{0} \sim h_{\mathrm{ex}}|\Omega|\) hence combining with (5.3) and (5.13), we find \(c_{\varepsilon, N}=O(1)\) which also implies the result in this case. \(\square\)

\subsection*{5.3 Blow-up procedure}

We write for simplicity \(\omega_{\varepsilon}\) instead \(\omega_{\varepsilon, N}\) and \(m_{\varepsilon}\) instead of \(m_{\varepsilon, N}\), when the precise value of \(N \in\left\{N_{0}^{-}, N_{0}^{+}\right\}\)does not need to appear explicitly.

Assume (1.48) holds. Let
\[
\ell_{\varepsilon}=\frac{1}{\sqrt{h_{\mathrm{ex}}}},
\]
and, assuming \(0 \in \omega_{\varepsilon} \subset \Omega\), write \(x=\ell_{\varepsilon} x^{\prime}\). Under this change of coordinates the domain \(\Omega\) becomes \(\Omega_{\varepsilon}^{\prime}\) and the subdomain \(\omega_{\varepsilon}\) becomes \(\omega_{\varepsilon}^{\prime}\), both becoming infinitely large as \(\varepsilon \rightarrow 0\) - this is obvious for \(\Omega_{\varepsilon}^{\prime}\) and for \(\omega_{\varepsilon}^{\prime}\), it is proven to be a consequence of (1.48) in Proposition 5.6 below. We call \(F_{\varepsilon}^{\prime}\) the expression of \(F_{\varepsilon}\left(u, A_{1, \varepsilon}\right)\) (see (5.8)) in terms of the rescaled unknowns \(u^{\prime}\left(x^{\prime}\right)=u(x)\) and \(A^{\prime}\left(x^{\prime}\right)=\ell_{\varepsilon} A_{1, \varepsilon}(x)\). It is given by
\[
\begin{aligned}
\left.F_{\varepsilon}^{\prime}\left(u^{\prime}, A^{\prime}\right)=\frac{1}{2} \int_{\Omega_{\varepsilon}^{\prime}}\left|\nabla_{A^{\prime}} u^{\prime}\right|^{2}+\frac{1}{\ell_{\varepsilon}^{2}} \right\rvert\, & \operatorname{curl} A^{\prime}-\left.m_{\varepsilon} \mathbf{1}_{\omega_{\varepsilon}^{\prime}}\right|^{2}+\frac{\left(1-\left|u^{\prime}\right|^{2}\right)^{2}}{2\left(\varepsilon^{\prime}\right)^{2}} \\
& -\int_{\Omega_{\varepsilon}^{\prime}} \zeta_{\varepsilon}^{\prime} \mu\left(u^{\prime}, A^{\prime}\right)+c_{\varepsilon, N} \int_{\Omega_{\varepsilon}^{\prime}}\left(\mu\left(u^{\prime}, A^{\prime}\right)-m_{\varepsilon} \mathbf{1}_{\omega_{\varepsilon}^{\prime}}\right),
\end{aligned}
\]
where \(\varepsilon^{\prime}, \zeta_{\varepsilon}{ }^{\prime}\) are given by
\[
\varepsilon^{\prime}=\frac{\varepsilon}{\ell_{\varepsilon}}, \quad \zeta_{\varepsilon}^{\prime}\left(x^{\prime}\right)=h_{\mathrm{ex}}-h_{\varepsilon, N}(x)+c_{\varepsilon, N} .
\]
We also define the blown-up current in \(\Omega_{\varepsilon}^{\prime}\)
\[
j_{\varepsilon}^{\prime}=\operatorname{curl}\left(i u^{\prime}, \nabla_{A^{\prime}} u^{\prime}\right)
\]
and the blow-up measure \(\mu_{\varepsilon}^{\prime}=\mu\left(u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}\right)\) and extend them by 0 outside \(\Omega_{\varepsilon}^{\prime}\). Note that \(j_{\varepsilon}^{\prime}\left(x^{\prime}\right)=\ell_{\varepsilon} j_{1, \varepsilon}\left(\ell_{\varepsilon} x^{\prime}\right)\) if \(j_{1, \varepsilon}\) denotes the current \(\left(i u_{\varepsilon}, \nabla_{A_{1, \varepsilon}} u_{\varepsilon}\right)\) in the original variables.

The function \(h_{\varepsilon, N}\) is in \(C^{1,1}(\Omega)\) and equal to \(h_{\mathrm{ex}}\) on \(\partial \Omega\). It attains its minimum \(h_{\mathrm{ex}} m_{\varepsilon, N}\) on \(\omega_{\varepsilon, N}\). From (5.3), (5.15)
\[
c_{\varepsilon, N}=\min _{\Omega}\left(h_{\varepsilon, N}-h_{\mathrm{ex}}\right)+\frac{1}{2}\left|\log \varepsilon^{\prime}\right|, \quad \zeta_{\varepsilon}^{\prime}\left(x^{\prime}\right)=\frac{1}{2}\left|\log \varepsilon^{\prime}\right|-h_{\varepsilon, N}(x)+\min _{\Omega} h_{\varepsilon, N},
\]
thus \(\zeta_{\varepsilon}{ }^{\prime} \in C^{1,1}\left(\Omega_{\varepsilon}^{\prime}\right), \zeta_{\varepsilon}{ }^{\prime}=c_{\varepsilon, N}\) on \(\partial \Omega_{\varepsilon}^{\prime}\) and \(\zeta_{\varepsilon}{ }^{\prime}\) attains its maximum on \(\omega_{\varepsilon}^{\prime}\). Moreover
\[
\max _{\Omega_{\varepsilon}^{\prime}} \zeta_{\varepsilon}^{\prime}=\frac{1}{2}\left|\log \varepsilon^{\prime}\right|, \quad\left\|\nabla \zeta_{\varepsilon}^{\prime}\right\|_{\infty} \leq C \sqrt{\left|\log \varepsilon^{\prime}\right|},
\]
this last assertion following from (5.20) in Proposition 5.6 below.

\subsection*{5.4 Additional results on the splitting function}

In this subsection, we adapt some results from the appendix that we will need below. In the appendix we introduce an ellipse \(E_{Q}\) of measure 1 and a function \(U_{Q} \geq 0\) defined in \(\mathbb{R}^{2}\) such that
\[
\Delta U_{Q}=\frac{\Delta Q}{2} \mathbf{1}_{\mathbb{R}^{2} \backslash E_{Q}}, \quad\left\{U_{Q}=0\right\}=E_{Q},
\]
where \(Q\) is the quadratic form \(D^{2} h_{0}\left(x_{0}\right)\) as introduced in (1.31).
The following proposition can be applied to \(N \in\left\{N_{0}, N_{0}^{-}, N_{0}^{+}\right\}\). In either case we denote by \(\omega_{\varepsilon}\) the associated coincidence set, and by \(\omega_{\varepsilon}^{\prime}\) its blow-up.

Proposition 5.6. Assume (1.48) holds. Let \(h_{\varepsilon, N}\) be as above with \(\left|N-N_{0}\right| \leq 1\).
\begin{itemize}
\item[1.] We have \(N_{0} \gg 1\), and if \(h_{\mathrm{ex}}-H_{c_{1}} \ll|\log \varepsilon|\) then \(N_{0} \ll h_{\mathrm{ex}}\) and
\[
h_{\mathrm{ex}}-H_{c_{1}} \sim \lambda_{\Omega} N_{0} \log \frac{h_{\mathrm{ex}}}{N_{0}} .
\]
\item[2.] For every \(x \in \Omega\)
\[
d\left(x, \omega_{\varepsilon}\right) \leq C \sqrt{\frac{\left|\log \varepsilon^{\prime}\right|}{h_{\mathrm{ex}}}}, \quad\left|\Omega \backslash \omega_{\varepsilon}\right| \leq C \sqrt{\frac{\left|\log \varepsilon^{\prime}\right|}{h_{\mathrm{ex}}}} .
\]
Moreover
\[
\left\|\nabla h_{\varepsilon, N}\right\|_{L^{\infty}(\Omega)} \leq C \sqrt{h_{\mathrm{ex}}\left|\log \varepsilon^{\prime}\right|} .
\]
\item[3.] If \(K\) is any compact subset of \(\left(\lambda_{\Omega},+\infty\right)\),
\[
\lim _{\delta \rightarrow 0} \frac{\left|\left\{x \mid d\left(x, \partial \omega_{\varepsilon}\right)<\delta\right\}\right|}{\left|\omega_{\varepsilon}\right|}=0, \quad \lim _{\delta \rightarrow 0} \frac{\left|\left\{h_{\mathrm{ex}} m_{\varepsilon, N}<h_{\varepsilon, N}<h_{\mathrm{ex}} m_{\varepsilon, N}+\delta h_{\mathrm{ex}}\right\}\right|}{\left|\omega_{\varepsilon}\right|}=0
\]
uniformly with respect to \(\varepsilon\) such that \(\frac{h_{\mathrm{ex}}}{|\log \varepsilon|} \in K\).
\item[4.] If \(h_{\mathrm{ex}} /|\log \varepsilon| \rightarrow \lambda_{\Omega}\) then there exists \(\left\{L_{\varepsilon}\right\}_{\varepsilon}\) such that for any \(\delta, M>0\) and if \(\varepsilon\) is small enough
\[
\begin{aligned}
\left\{\frac{h_{\varepsilon, N}-\min _{\Omega} h_{\varepsilon, N}}{h_{\mathrm{ex}} L_{\varepsilon}^{2}}\right. & \geq M\} \subset x_{0}+L_{\varepsilon}\left\{U_{Q} \geq M-\delta\right\}, \\
\left\{\frac{h_{\varepsilon, N}-\min _{\Omega} h_{\varepsilon, N}}{h_{\mathrm{ex}} L_{\varepsilon}^{2}} \leq M\right\} & \subset x_{0}+L_{\varepsilon}\left\{U_{Q} \leq M+\delta\right\}, \\
\left\{d\left(x, \omega_{Q}{ }^{c}\right)>\delta L_{\varepsilon}\right\} & \subset \omega_{\varepsilon} \subset\left\{d\left(x, \omega_{Q}\right)<\delta L_{\varepsilon}\right\},
\end{aligned}
\]
where \(\omega_{Q}=x_{0}+L_{\varepsilon} E_{Q}\) and \(x_{0}\) is defined in (1.31). Moreover there is a constant \(C_{\Omega}\) depending only on \(\Omega\) such that
\[
L_{\varepsilon}^{2}\left|\log L_{\varepsilon}\right| \sim C_{\Omega} \frac{h_{\mathrm{ex}}-\lambda_{\Omega}|\log \varepsilon|}{h_{\mathrm{ex}}} .
\]
In particular \(\frac{\log |\log \varepsilon|}{|\log \varepsilon|} \ll L_{\varepsilon}^{2}\left|\log L_{\varepsilon}\right|\) and \(\ell_{\varepsilon} \ll L_{\varepsilon}\), and from (5.22)
\[
L_{\varepsilon}^{2}\left|\omega_{Q}\right| \sim\left|\omega_{\varepsilon}\right|, \quad\left\{x \mid d\left(x, \partial \omega_{\varepsilon}\right) \leq \delta \ell_{\varepsilon}\right\} \ll\left|\omega_{\varepsilon}\right| .
\]
\item[5.] For any \(R>0\),
\[
\left|\left\{x \mid d\left(x,\left(\omega_{\varepsilon}^{\prime}\right)^{c}\right)>R\right\}\right| \sim\left|\omega_{\varepsilon}^{\prime}\right|
\]
as \(\varepsilon \rightarrow 0\), i.e. \(\omega_{\varepsilon}^{\prime}\) satisfies (1.14).
\end{itemize}
6. We have
\[
G_{\varepsilon}^{N}=G_{\varepsilon}^{N_{0}}+O\left(\frac{h_{\mathrm{ex}}}{N_{0}}\right) \leq C h_{\mathrm{ex}}\left|\log \varepsilon^{\prime}\right| .
\]
If \(|\log \varepsilon|^{4} \ll h_{\mathrm{ex}} \ll \frac{1}{\varepsilon^{2}}\),
\[
G_{\varepsilon}^{N}=\frac{1}{2} h_{\mathrm{ex}}|\Omega|\left|\log \varepsilon^{\prime}\right|+o\left(h_{\mathrm{ex}}\right) .
\]
Proof. Proof of item 1: We apply Proposition A. 1 to \(m_{0, \varepsilon}=1-\frac{\left|\log \varepsilon^{\prime}\right|}{2 h_{\mathrm{ex}}}\). We denote by \(L_{\varepsilon}\) the \(L_{m}\) corresponding to \(m_{0, \varepsilon}\) given by Proposition A.1. In particular we have \(\left|\omega_{0, \varepsilon}\right| \sim L_{\varepsilon}^{2}\). In that proposition \(\underline{h}_{0}\) denotes min \(h_{0}\) and is equal to \(1-\frac{1}{2 \lambda_{\Omega}}\). Moreover \(h_{\mathrm{ex}}-\lambda_{\Omega}|\log \varepsilon| \gg \log |\log \varepsilon|\) is equivalent to \(\frac{1}{2\left(1-m_{0, \varepsilon}\right)}-\frac{1}{2\left(1-\underline{h}_{0}\right)} \gg \frac{\log |\log \varepsilon|}{|\log \varepsilon|}\) which in turn is equivalent to \(m_{0, \varepsilon}-\underline{h}_{0} \gg\) \(\frac{\log |\log \varepsilon|}{|\log \varepsilon|}\). From (A.7)
\[
L_{\varepsilon}^{2}\left|\log L_{\varepsilon}\right| \sim 2 \pi\left(m_{0, \varepsilon}-\underline{h}_{0}\right) / \underline{h}_{0}=\frac{2 \pi}{\underline{h}_{0}}\left(\frac{1}{2 \lambda_{\Omega}}-\frac{\left|\log \varepsilon^{\prime}\right|}{2 h_{\mathrm{ex}}}\right) .
\]
Then, since \(\left|\omega_{0, \varepsilon}\right| \sim L_{\varepsilon}^{2}\) and \(N_{0}=h_{\mathrm{ex}} m_{0, \varepsilon}\left|\omega_{0, \varepsilon}\right|\) we have \(L_{\varepsilon}^{2}\left|\log L_{\varepsilon}\right| \sim \frac{1}{2}\left|\omega_{0, \varepsilon}\right||\log | \omega_{0, \varepsilon}| | \sim\) \(\frac{1}{2} \frac{N_{0}}{m_{0, \varepsilon} h_{\mathrm{ex}}}\left|\log \frac{N_{0}}{m_{0, \varepsilon} h_{\mathrm{ex}}}\right|\) and inserting into (5.27) we find
\[
\frac{1}{2} \frac{N_{0}}{m_{0, \varepsilon} h_{\mathrm{ex}}}\left|\log \frac{N_{0}}{m_{0, \varepsilon} h_{\mathrm{ex}}}\right| \sim \frac{2 \pi}{\underline{h}_{0}}\left(\frac{1}{2 \lambda_{\Omega}}-\frac{\left|\log \varepsilon^{\prime}\right|}{2 h_{\mathrm{ex}}}\right)=\frac{\pi}{\lambda_{\Omega} \underline{h}_{0} h_{\mathrm{ex}}}\left(h_{\mathrm{ex}}-\lambda_{\Omega}|\log \varepsilon|+\frac{1}{2} \log h_{\mathrm{ex}}\right) .
\]
It follows, since \(m_{0, \varepsilon} \geq \underline{h}_{0}>0\), that if (1.48) holds, we must have \(N_{0} \gg 1\), for otherwise the left-hand side is \(O(\log |\log \varepsilon|)\) while the right-hand side is \(\gg \log |\log \varepsilon|\). Moreover, if \(h_{\mathrm{ex}}-H_{c_{1}} \ll|\log \varepsilon|\) then \(m_{0, \varepsilon} \sim 1-\frac{1}{2 \lambda_{\Omega}}=\underline{h}_{0}\) and inserting into (5.28) and rearranging terms, we obtain \(N_{0} \ll h_{\mathrm{ex}}\) and (5.18).

Proof of item 2. From (1.36), \(m_{0, \varepsilon}=1-\frac{\left|\log \varepsilon^{\prime}\right|}{2 h_{\mathrm{ex}}}\) hence using Proposition A. 1 we have \(\left\|\nabla h_{0, \varepsilon}\right\|_{\infty}=h_{\mathrm{ex}}\left\|\nabla H_{m_{0, \varepsilon}}\right\|_{\infty} \leq C \sqrt{h_{\mathrm{ex}}\left|\log \varepsilon^{\prime}\right|}\). If \(\left|N-N_{0}\right| \leq 1\) then from (5.12) we have \(\left|m_{0, \varepsilon}-m_{\varepsilon, N}\right| \ll\left|\log \varepsilon^{\prime}\right| / h_{\mathrm{ex}}\) and therefore \(m_{\varepsilon, N} \leq 1-\frac{\left|\log \varepsilon^{\prime}\right|}{h_{\mathrm{ex}}}\) for \(\varepsilon\) small enough. Proposition A. 1 applied to \(m_{\varepsilon, N}\) yields the same bound for \(\nabla h_{\varepsilon, N}\), and (5.19) follows similarly from Proposition A. 1 using \(m_{\varepsilon, N} \leq 1-\frac{\left|\log \varepsilon^{\prime}\right|}{h_{\mathrm{ex}}}\).

Proof of item 3. First note that if \(h_{\mathrm{ex}} /|\log \varepsilon|\) is bounded above as \(\varepsilon \rightarrow 0\) then \(|\log \varepsilon| \sim\) \(\left|\log \varepsilon^{\prime}\right|\) hence \(h_{\mathrm{ex}} /\left|\log \varepsilon^{\prime}\right|\) is bounded as well. Moreover, since \(\left|\log \varepsilon^{\prime}\right| \leq|\log \varepsilon|\), if \(h_{\mathrm{ex}} /|\log \varepsilon| \geq\) \(\alpha>\lambda_{\Omega}\) then \(h_{\mathrm{ex}} /\left|\log \varepsilon^{\prime}\right| \geq \alpha\) hence if \(h_{\mathrm{ex}} /|\log \varepsilon|\) belongs to a compact subset \(K\) of \(\left(\lambda_{\Omega},+\infty\right)\), then \(h_{\mathrm{ex}} /\left|\log \varepsilon^{\prime}\right|\) belong to a (different) compact subset \(K^{\prime}\) of \(\left(\lambda_{\Omega},+\infty\right)\). But, from (1.36), if this is the case then \(m_{0, \varepsilon}\) belongs to a compact subset \(\tilde{K}\) of \(\left(\underline{h}_{0}, 1\right)\). Then from (5.12) and if \(\varepsilon\) is small enough the same is true of \(m_{\varepsilon, N}\), and the result follows from Proposition A. 1 applied to \(m_{\varepsilon, N}\).

Proof of items 4,5. This is again Proposition A.1. Indeed \(h_{\mathrm{ex}} /|\log \varepsilon| \rightarrow \lambda_{\Omega}\) implies that \(m_{0, \varepsilon} \rightarrow \underline{h}_{0}=1-\frac{1}{2 \lambda_{\Omega}}\) hence \(\lim _{\varepsilon \rightarrow 0} m_{\varepsilon, N}=\underline{h}_{0}\) and (A.7) holds, and for any \(\delta, M>0\), (A.8) also if \(\varepsilon\) is small enough. It is easy to check using (5.12), (1.36) and (A.3) that (A.7) implies (5.23), and (5.22) is (A.8) since \(h_{\varepsilon, N}-\min _{\Omega} h_{\varepsilon, N}=h_{\mathrm{ex}}\left(H_{m_{\varepsilon, N}}-m_{\varepsilon, N}\right)\).

To prove (5.24) we distinguish the case \(m_{\varepsilon, N} \rightarrow \underline{h}_{0}\) from the case where \(m_{\varepsilon, N}\) is bounded away from \(\underline{h}_{0}\). In the latter and using Proposition A.1, \(\left|\omega_{\varepsilon, N}\right|\) is bounded away from 0 and
\[
\frac{\left|\left\{x \mid d\left(x,\left(\omega_{\varepsilon}^{\prime}\right)^{c}\right)>R\right\}\right|}{\left|\omega_{\varepsilon}^{\prime}\right|}=\frac{\left|\omega_{R}\right|}{\left|\omega_{\varepsilon}\right|}, \quad \text { where } \omega_{R}=\left\{x \mid d\left(x, \omega_{\varepsilon}^{c}\right)>R \ell_{\varepsilon}\right\} .
\]
Since \(R \ell_{\varepsilon} \rightarrow 0\) we have \(\left|\omega_{R}\right|-\left|\omega_{\varepsilon}\right| \rightarrow 0\), proving (5.24) in this case.
If \(m_{\varepsilon, N} \rightarrow \underline{h}_{0}\) then \(m_{0, \varepsilon} \rightarrow \underline{h}_{0}\), i.e. \(h_{\mathrm{ex}} /\left|\log \varepsilon^{\prime}\right| \rightarrow \lambda_{\Omega}\), or equivalently \(h_{\mathrm{ex}} /|\log \varepsilon| \rightarrow \lambda_{\Omega}\). Then \(L_{\varepsilon} \gg \ell_{\varepsilon}\) and therefore, using (5.22),
\[
\left\{d\left(x, \omega_{Q}{ }^{c}\right)>\delta L_{\varepsilon}\right\} \subset \omega_{R} \subset\left\{d\left(x, \omega_{Q}\right)<\delta L_{\varepsilon}\right\}
\]
holds for any \(R, \delta>0\) if \(\varepsilon\) is small enough. It follows, since \(\left|\omega_{Q}\right|=L_{\varepsilon}^{2}\), that
\[
\left|\omega_{R}\right| \sim\left|\omega_{Q}\right|
\]
as \(\varepsilon \rightarrow 0\) for any \(R>0\), which implies in particular (5.24).
Proof of item 6. Combining (5.9) with (5.13) it follows that
\[
\left|G_{\varepsilon}^{N}-G_{\varepsilon}^{N_{0}}\right|=\left|\int_{N_{0}}^{N} 2 \pi h_{\mathrm{ex}}\left(m-m_{0, \varepsilon}\right)\right| \leq \frac{2 \pi h_{\mathrm{ex}}}{N_{0}}
\]
where we have used the fact that \(N \mapsto m\) is increasing and \(\left|N-N_{0}\right| \leq 1\).
The upper bound part of (5.26) follows from (5.25) by noting that
\[
\left|\log \varepsilon^{\prime}\right| \int \mu_{0, \varepsilon}+\left\|h_{0, \varepsilon}-h_{\mathrm{ex}}\right\|_{H^{1}}^{2} \leq|\Omega|\left|\log \varepsilon^{\prime}\right|,
\]
which follows from the minimality of \(H_{m_{0, \varepsilon}}\) in (5.1), using 1 as a test function. Finally, for the lower bound part of (5.26) we note that from (5.19)
\[
\begin{aligned}
\left|\log \varepsilon^{\prime}\right| \int \mu_{0, \varepsilon}+\left\|h_{0, \varepsilon}-h_{\mathrm{ex}}\right\|_{H^{1}}^{2} & \geq\left|\log \varepsilon^{\prime}\right|\left|\omega_{0, \varepsilon}\right| m_{0, \varepsilon} \\
& \geq\left|\log \varepsilon^{\prime}\right|\left(|\Omega|-C \sqrt{\frac{\left|\log \varepsilon^{\prime}\right|}{h_{\mathrm{ex}}}}\right)\left(1-\frac{\left|\log \varepsilon^{\prime}\right|}{2 h_{\mathrm{ex}}}\right) \\
& \geq\left|\log \varepsilon^{\prime}\right||\Omega|+o\left(h_{\mathrm{ex}}\right),
\end{aligned}
\]
if \(h_{\mathrm{ex}} \gg|\log \varepsilon|^{4}\). \(\square\)

Remark 5.7. In (5.18), we have recovered the formula (9.88) from [SS4].

\subsection*{5.5 A priori bounds}

Lemma 5.8. If ( \(u_{\varepsilon}, A_{\varepsilon}\) ) minimizes \(G_{\varepsilon}\) then
\[
G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right) \leq C h_{\mathrm{ex}}\left|\log \varepsilon^{\prime}\right| .
\]
Moreover, for any \(\left(u_{\varepsilon}, A_{\varepsilon}\right)\) satisfying (5.29) we have, if \(N \in\left\{N_{0}^{-}, N_{0}^{+}\right\}\),
\[
G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right)=G_{\varepsilon}^{N}+F_{\varepsilon}\left(u_{\varepsilon}, A_{1, \varepsilon}\right)+o(N),
\]
where \(F_{\varepsilon}\) is defined in (5.8).

Proof. The a priori bound (5.29) is a consequence of the upper bound in Theorem 7, see Corollary 7.1. For the other relation we observe that, since \(\nabla h_{\varepsilon, N}\) is supported in \(\Omega \backslash \omega_{\varepsilon}\), it follows from (5.20)-(5.19) that
\[
\int_{\Omega}\left|\nabla h_{\varepsilon, N}\right|^{4} \leq C h_{\mathrm{ex}}{ }^{3 / 2}\left|\log \varepsilon^{\prime}\right|^{5 / 2} .
\]
We then claim that
\[
\int_{\Omega}\left(1-|u|^{2}\right)\left|\nabla h_{\varepsilon, N}\right|^{2}=o\left(h_{\mathrm{ex}}\left|\omega_{\varepsilon, N}\right|\right) .
\]
Indeed we have \(\int_{\Omega}\left(1-|u|^{2}\right)^{2} \leq \varepsilon^{2} G_{\varepsilon}(u, A) \leq C \varepsilon^{2} h_{\mathrm{ex}}\left|\log \varepsilon^{\prime}\right|\). Applying the Cauchy-Schwarz inequality, it follows from (5.31) that
\[
\int_{\Omega}\left(1-|u|^{2}\right)\left|\nabla h_{\varepsilon, N}\right|^{2} \leq C \varepsilon \sqrt{h_{\mathrm{ex}}\left|\log \varepsilon^{\prime}\right|\left\|\nabla h_{\varepsilon, N}\right\|_{L^{4}}^{2} \leq C \varepsilon h_{\mathrm{ex}}{ }^{5 / 4}\left|\log \varepsilon^{\prime}\right|^{7 / 4}} .
\]
If \(h_{\mathrm{ex}} \leq C|\log \varepsilon|\) this is \(o(1)\) hence \(o(N)\). If \(|\log \varepsilon| \ll h_{\mathrm{ex}} \ll 1 / \varepsilon^{2}\) then \(h_{\mathrm{ex}}\left|\omega_{\varepsilon, N}\right| \sim h_{\mathrm{ex}}|\Omega|\) and this is also \(o\left(h_{\mathrm{ex}}\left|\omega_{\varepsilon, N}\right|\right)\). (5.32) is proven, since we recall that \(2 \pi N=m_{\varepsilon, N} h_{\mathrm{ex}}\left|\omega_{\varepsilon, N}\right|\) with (5.2). Then (5.30) follows from (5.7). \(\square\)

We also note some consequences of the second Ginzburg-Landau equation (1.47).
Lemma 5.9. Assume that ( \(u_{\varepsilon}, A_{\varepsilon}\) ) satisfies (1.47). Then, letting \(A_{1, \varepsilon}=A_{\varepsilon}-\nabla^{\perp} h_{\varepsilon, N}\) and \(j_{1, \varepsilon}=j\left(u_{\varepsilon}, A_{1, \varepsilon}\right)\), we have
\[
\begin{gathered}
\left\|\operatorname{div} j_{1, \varepsilon}\right\|_{H^{-1}(\Omega)}=o(N) \\
\left\|\operatorname{curl} j_{1, \varepsilon}-\mu\left(u_{\varepsilon}, A_{\varepsilon}\right)+\operatorname{curl} A_{1, \varepsilon}\right\|_{H^{-1}(\Omega)}=o(N) .
\end{gathered}
\]
Proof. By definition of \(j_{1, \varepsilon}\) and \(A_{1, \varepsilon}\) we have \(j_{1, \varepsilon}=\left(i u_{\varepsilon}, \nabla_{A_{\varepsilon}} u_{\varepsilon}\right)-\left|u_{\varepsilon}\right|^{2} \nabla^{\perp} h_{\varepsilon, N}\). It follows that \(\operatorname{div} j_{1, \varepsilon}=\operatorname{div}\left(i u_{\varepsilon}, \nabla_{A_{\varepsilon}} u_{\varepsilon}\right)+\operatorname{div}\left(\left(1-\left|u_{\varepsilon}\right|^{2}\right) \nabla^{\perp} h_{\varepsilon, N}\right)\). If (1.47) is satisfied then \(\operatorname{div}\left(i u_{\varepsilon}, \nabla_{A_{\varepsilon}} u_{\varepsilon}\right)=0\) and \(\operatorname{div} j_{1, \varepsilon}=\operatorname{div}\left(\left(1-\left|u_{\varepsilon}\right|^{2}\right) \nabla^{\perp} h_{\varepsilon, N}\right)\). On the other hand, combining (5.32) with \(\left|u_{\varepsilon}\right| \leq 1\) we find
\[
\int_{\Omega}\left(1-\left|u_{\varepsilon}\right|^{2}\right)^{2}\left|\nabla h_{\varepsilon, N}\right|^{2}=o(N) .
\]
It follows that
\[
\left\|\operatorname{div} j_{1, \varepsilon}\right\|_{H^{-1}(\Omega)}=o(\sqrt{N}) .
\]
By direct calculation we have \(\mu\left(u_{\varepsilon}, A_{1, \varepsilon}\right)-\mu\left(u_{\varepsilon}, A_{\varepsilon}\right)=\operatorname{curl}\left(\left(\left|u_{\varepsilon}\right|^{2}-1\right) \nabla^{\perp} h_{\varepsilon, N}\right)\) and since \(\mu\left(u, A_{1, \varepsilon}\right)=\operatorname{curl} j_{1, \varepsilon}+\operatorname{curl} A_{1, \varepsilon}\), (5.33) follows again from (5.34). \(\square\)

\section*{6 Proof of Theorem 4, lower bound}

In this section we state the key result from [SS3] which we need in order to apply the framework of Section 2 to the minimization of the Ginzburg-Landau functional as explained in Section 1.8. In paragraphs 2 (resp. paragraph 3) we use it to derive the lower bound part of Theorems 4, 5 in the case of moderate (resp. high) applied fields. In paragraph 4 we prove Theorems 4 and 5 assuming the upper bound of Theorem 7, proven in Section 7.

\subsection*{6.1 Mass displacement}

There are two problems which arise when trying to apply the abstract scheme described in Section 2 to the Ginzburg-Landau energy. The first, and less problematic one, is that \(F_{\varepsilon}\) is not translation invariant. Indeed \(\mathbf{1}_{\omega_{\varepsilon}^{\prime}}\) and \(\zeta_{\varepsilon}^{\prime}\) are constant only in the subdomain \(\omega_{\varepsilon}^{\prime}\). Therefore we need to reduce to integrating on \(\omega_{\varepsilon}^{\prime}\) rather than \(\Omega_{\varepsilon}^{\prime}\).

The second, more delicate problem, is that the integrand in \(F_{\varepsilon}\) is not positive, and not even expected to be bounded below uniformly as \(\varepsilon \rightarrow 0\) : Each vortex creates in \(F_{\varepsilon}\) two terms which get infinitely large as \(\varepsilon \rightarrow 0\) and which balance each other. To capture the difference in the limit we need to absorb the negative part in the positive part to obtain an essentially positive integrand (this will by the way solve in essence the first issue). Note that the cancellation is not a pointwise cancellation of the different terms: While the negative contribution is very concentrated near each vortex, the positive one is more spread out.

The method, introduced in [SS3] is the same that we used in Proposition 4.9 in a simpler setting, so the reader can refer to that section for an idea of it.

Let us denote the free energy functional
\[
G_{\varepsilon}^{0}(u, A)=\int_{\Omega_{\varepsilon}} e_{\varepsilon}, \quad e_{\varepsilon}=\frac{1}{2}\left|\nabla_{A} u\right|^{2}+\frac{1}{2}(\operatorname{curl} A)^{2}+\frac{1}{4 \varepsilon^{2}}\left(1-|u|^{2}\right)^{2},
\]
where \(\Omega_{\varepsilon}\) is a smooth domain depending on \(\varepsilon\) and large as \(\varepsilon \rightarrow 0\).
We now state the result of [SS3] for the sake of completeness. It contains (in a slightly different form) Theorems 1 and 2, as well as Corollary 1.1 of [SS3].

First, \(f_{+}\)and \(f_{-}\)will denote the positive and negative parts of a function or measure, both being positive functions or measures. If \(f\) and \(g\) are two measures, we will write \(f \leq g\) in the sense of measures to mean that \(g-f\) is a positive measure.

For any set \(E\) in the plane, \(\widehat{E}\) will denote the 1-tubular neighborhood of \(E\) in \(\Omega_{\varepsilon}\) i.e.
\[
\widehat{E}=\left\{x \in \Omega_{\varepsilon}, \operatorname{dist}(x, E) \leq 1\right\} .
\]
This way
\[
\widehat{\partial \Omega_{\varepsilon}}=\left\{x \in \Omega_{\varepsilon}, \operatorname{dist}\left(x, \partial \Omega_{\varepsilon}\right) \leq 1\right\} .
\]
For any function \(v\) on \(\Omega_{\varepsilon}\) we denote (notice the absolute value)
\[
\widehat{v}(x)=\sup _{y \in B(x, 1) \cap \Omega_{\varepsilon}}|v(y)| .
\]
Note that here the choice of the number 1 is arbitrary.
Theorem 6 ([SS3]). Let \(\left\{\Omega_{\varepsilon}\right\}_{\varepsilon>0}\) be a family of bounded open sets in \(\mathbb{R}^{2}\). Assume that \(\left\{\left(u_{\varepsilon}, A_{\varepsilon}\right)\right\}_{\varepsilon}\), where \(\left(u_{\varepsilon}, A_{\varepsilon}\right)\) is defined over \(\Omega_{\varepsilon}\), satisfies for some \(0<\beta<1\) small enough
\[
G_{\varepsilon}^{0}\left(u_{\varepsilon}, A_{\varepsilon}\right) \leq \varepsilon^{-\beta} .
\]

Then for any small enough \(\varepsilon\), there exists a measure \(g_{\varepsilon}\) defined over \(\Omega_{\varepsilon}\) and a measure \(\nu_{\varepsilon}\) depending only on \(u_{\varepsilon}\) of the form \(2 \pi \sum_{i} d_{i} \delta_{a_{i}}\) for some points \(a_{i} \in \Omega_{\varepsilon}\) and some integers \(d_{i}\) such that, \(C\) denoting a generic constant independent of \(\varepsilon\) :
1. We have
\[
\left\|\mu\left(u_{\varepsilon}, A_{\varepsilon}\right)-\nu_{\varepsilon}\right\|_{\left(C_{0}^{0,1}\left(\Omega_{\varepsilon}\right)\right)^{*}} \leq C \sqrt{\varepsilon} G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right),
\]
\begin{itemize}
\item[2.] The following inequality holds
\[
-C \leq g_{\varepsilon} \leq e_{\varepsilon}+\frac{1}{2}|\log \varepsilon|\left(\nu_{\varepsilon}\right)_{-} .
\]
\item[3.] For any measurable set \(E \subset \Omega_{\varepsilon}\),
\[
\left(g_{\varepsilon}\right)_{-}(E) \leq C \frac{e_{\varepsilon}(\widehat{E})}{|\log \varepsilon|}, \quad\left(g_{\varepsilon}\right)_{+}(E) \leq C e_{\varepsilon}(\widehat{E}) .
\]
\item[4.] Letting
\[
f_{\varepsilon}=e_{\varepsilon}-\frac{1}{2}|\log \varepsilon| \nu_{\varepsilon},
\]
for every Lipschitz function \(\xi\) vanishing on \(\partial \Omega_{\varepsilon}\) and every \(0<\eta \leq 1\) we have
\[
\int_{\Omega_{\varepsilon}} \xi d\left(f_{\varepsilon}-g_{\varepsilon}\right) \leq C \int_{\Omega_{\varepsilon}} \widehat{\nabla} \xi\left[d\left|\nu_{\varepsilon}\right|+(\beta+\eta) d\left(g_{\varepsilon}\right)_{+}+\frac{|\log \eta|^{2}}{\eta} d x\right]+C \int_{\widehat{\partial \Omega_{\varepsilon}}} \widehat{\xi} e_{\varepsilon} .
\]
\item[5.] For any measurable set \(E \subset \Omega_{\varepsilon}\) and every \(0<\eta \leq 1\) we have
\[
\left|\nu_{\varepsilon}\right|(E) \leq C\left(\eta\left(g_{\varepsilon}\right)_{+}(\widehat{E})+\frac{1}{\eta}|\widehat{E}|+\frac{e_{\varepsilon}\left(\widehat{E} \cap \widehat{\partial \Omega_{\varepsilon}}\right)}{|\log \varepsilon|}\right), \quad\left|\nu_{\varepsilon}\right|(E) \leq C \frac{e_{\varepsilon}(\widehat{E})}{|\log \varepsilon|} .
\]
\item[6.] Assuming \(\left|u_{\varepsilon}\right| \leq 1\) in \(\Omega_{\varepsilon}\), then for every ball \(B_{R}\) of radius \(R\) such that \(B_{R+C} \subset \Omega_{\varepsilon}\) and every \(p<2\),
\[
\int_{B_{R}}\left|j_{\varepsilon}\right|^{p} \leq C_{p}\left(\left(g_{\varepsilon}\right)_{+}\left(B_{R+C}\right)+R^{2}\right) .
\]
\item[7.] Assume \(\left|u_{\varepsilon}\right| \leq 1\), that dist \(\left(0, \partial \Omega_{\varepsilon}\right) \rightarrow+\infty\) as \(\varepsilon \rightarrow 0\) and that for any \(R>0\)
\[
\limsup _{\varepsilon \rightarrow 0} g_{\varepsilon}\left(\mathbf{U}_{R}\right)<+\infty,
\]
where \(\mathbf{U}_{R}\) is any family satisfying (1.4)-(1.5).
Then, up to extraction of a subsequence and for any \(p<2\), the vorticities \(\left\{\mu\left(u_{\varepsilon}, A_{\varepsilon}\right)\right\}_{\varepsilon}\) converge in \(W_{\text {loc }}^{-1, p}\left(\mathbb{R}^{2}\right)\) to a measure \(\nu\) of the form \(2 \pi \sum_{p \in \Lambda} \delta_{p}\), where \(\Lambda\) is a discrete subset of \(\mathbb{R}^{2}\), the currents \(\left\{j\left(u_{\varepsilon}, A_{\varepsilon}\right)\right\}_{\varepsilon}\) converge weakly in \(L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)\) to \(j\), and the induced fields \(\left\{\operatorname{curl} A_{\varepsilon}\right\}_{\varepsilon}\) converge weakly in \(L_{\text {loc }}^{2}\left(\mathbb{R}^{2}\right)\) to \(h\) which are such that
\[
\operatorname{curl} j=\nu-h, \quad \text { in } \mathbb{R}^{2} .
\]
\item[8.] If we replace the assumption (6.13) by the stronger assumption
\[
\limsup _{\varepsilon \rightarrow 0} g_{\varepsilon}\left(\mathbf{U}_{R}\right)<C R^{2},
\]
where \(C\) is independent of \(R\), then the limit \(j\) of the currents satisfies, for any \(p<2\),
\[
\limsup _{R \rightarrow+\infty} f_{\mathbf{U}_{R}}|j|^{p} d x<+\infty .
\]
Moreover for every family \(\chi_{\mathbf{U}_{R}}\) satisfying (1.3) we have
\[
\liminf _{\varepsilon \rightarrow 0} \int_{\mathbb{R}^{2}} \frac{\chi \mathbf{U}_{R}}{\left|\mathbf{U}_{R}\right|} d g_{\varepsilon} \geq\left(\frac{W\left(j, \chi_{\mathbf{U}_{R}}\right)}{\left|\mathbf{U}_{R}\right|}+\frac{1}{2} \int_{\mathbf{U}_{R}} h^{2}+\frac{\gamma}{2 \pi} f_{\mathbf{U}_{R}} h\right)+o_{R}(1),
\]
where \(\gamma\) is the constant in (1.52) and \(o_{R}(1)\) is a function tending to 0 as \(R \rightarrow+\infty\).
\end{itemize}

The main point is that \(g_{\varepsilon}\) is a modification of \(f_{\varepsilon}=e_{\varepsilon}-\frac{1}{2}|\log \varepsilon| \nu_{\varepsilon}\) with a small error (measured by (6.5)) which, contrarily to \(f_{\varepsilon}\), is bounded below according to item 2.

Now, using the notation of Section 5, we blow up at the scale \(\ell_{\varepsilon}=\sqrt{h_{\mathrm{ex}}}\), letting \(x^{\prime}=\ell_{\varepsilon} x\), \(\varepsilon^{\prime}=\varepsilon / \ell_{\varepsilon}\), and
\[
u_{\varepsilon}^{\prime}\left(x^{\prime}\right)=u_{\varepsilon}(x), \quad A_{\varepsilon}^{\prime}\left(x^{\prime}\right)=\ell_{\varepsilon}\left(A_{\varepsilon}(x)-\nabla^{\perp} h_{\varepsilon, N}(x)\right) .
\]
Then we deduce from Theorem 6 applied in \(\left\{\Omega_{\varepsilon}^{\prime}\right\}_{\varepsilon}\) to \(\left\{\left(u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}\right)\right\}_{\varepsilon}\)
Proposition 6.1. Assume that as \(\varepsilon \rightarrow 0\)
\[
\frac{h_{\mathrm{ex}}}{|\log \varepsilon|} \rightarrow \lambda \in\left[\lambda_{\Omega},+\infty\right], \quad \log |\log \varepsilon| \ll h_{\mathrm{ex}}-\lambda_{\Omega}|\log \varepsilon| \quad \text { and } \quad h_{\mathrm{ex}} \leq \frac{1}{\varepsilon^{\beta}},
\]
where \(\beta\) is small enough, and that \(G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right) \leq C h_{\mathrm{ex}}\left|\log \varepsilon^{\prime}\right|\). We also assume that (1.47) holds. Then there exists \(N \in\left\{N_{0}^{-}, N_{0}^{+}\right\}\)such that there exist measures \(\left\{g_{\varepsilon}^{\prime}\right\}_{\varepsilon}\) defined on \(\Omega_{\varepsilon}^{\prime}\) satisfying the following four properties, for any family \(\left\{\mathbf{U}_{R}\right\}_{R}\) of sets satisfying (1.4), (1.5) and any family of functions \(\left\{\chi_{\mathbf{U}_{R}}\right\}_{R}\) satisfying (1.3).
\begin{itemize}
\item[1.] \(g_{\varepsilon}^{\prime}\) is bounded below by a - not necessarily positive - constant \(C\) independent of \(\varepsilon\).
\item[2.] Defining \(F_{\varepsilon}^{\prime}\) as in (5.14) we have, writing \(\omega_{\varepsilon}^{\prime}\) for \(\omega_{\varepsilon, N}^{\prime}\) and letting \(\tilde{\omega}_{\varepsilon}^{\prime}=\left\{x \mid d\left(x, \omega_{\varepsilon}^{\prime c}\right) \geq\right.\) \(2\}\),
\[
\liminf _{\varepsilon \rightarrow 0} \frac{F_{\varepsilon}^{\prime}\left(u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}\right)-g_{\varepsilon}^{\prime}\left(\tilde{\omega}_{\varepsilon}^{\prime}\right)}{\left|\omega_{\varepsilon}^{\prime}\right|} \geq 0 .
\]
and for any \(1 \leq p<2\),
\[
\int_{\Omega_{\varepsilon}^{\prime}}\left|j_{\varepsilon}^{\prime}\right|^{p} \leq C_{p}\left(F_{\varepsilon}^{\prime}\left(u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}\right)+\left|\omega_{\varepsilon}^{\prime}\right|\right), \frac{1}{\ell_{\varepsilon}^{2}} \int_{\Omega_{\varepsilon}^{\prime}}\left|\operatorname{curl} A_{\varepsilon}^{\prime}-m_{\varepsilon} \mathbf{1}_{\omega_{\varepsilon}^{\prime}}\right|^{2} \leq C\left(F_{\varepsilon}^{\prime}\left(u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}\right)+\left|\omega_{\varepsilon}^{\prime}\right|\right),
\]
where \(j_{\varepsilon}^{\prime}:=\left(i u_{\varepsilon}^{\prime}, \nabla_{A_{\varepsilon}^{\prime}} u_{\varepsilon}^{\prime}\right)\).
\item[3.] If \(\left\{x_{\varepsilon}^{\prime}\right\}_{\varepsilon}\) satisfies dist \(\left(x_{\varepsilon}^{\prime},\left(\omega_{\varepsilon}^{\prime}\right)^{c}\right) \rightarrow+\infty\) and
\[
\forall R>0, \limsup _{\varepsilon \rightarrow 0} g_{\varepsilon}^{\prime}\left(x_{\varepsilon}^{\prime}+\mathbf{U}_{R}\right)<+\infty,
\]
then, up to extraction of a subsequence, the translated vorticities \(\left\{\mu_{\varepsilon}^{\prime}\left(x_{\varepsilon}^{\prime}+\cdot\right)\right\}_{\varepsilon}\) - where \(\mu_{\varepsilon}^{\prime}:=\mu\left(u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}\right)\) - converge in \(W_{\text {loc }}^{-1, p}\left(\mathbb{R}^{2}\right)\) to a measure \(\nu\) of the form \(2 \pi \sum_{p \in \Lambda} \delta_{p}\), where \(\Lambda\) is a discrete subset of \(\mathbb{R}^{2}\), and the translated currents \(\left\{j_{\varepsilon}^{\prime}\left(x_{\varepsilon}^{\prime}+\cdot\right)\right\}_{\varepsilon}\) converge in \(L_{\mathrm{loc}}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)\) for any \(p<2\) to \(j\) such that \(\operatorname{div} j=0\) and \(\operatorname{curl} j=\nu-m_{\lambda}\).
\item[4.] If, in addition, we assume that there exists \(C>0\) such that for any \(R>0\)
\[
\limsup _{\varepsilon \rightarrow 0} \frac{g_{\varepsilon}^{\prime}\left(x_{\varepsilon}^{\prime}+\mathbf{U}_{R}\right)}{\left|\mathbf{U}_{R}\right|}<C,
\]
then \(j \in \mathcal{A}_{m_{\lambda}}\) ( \(\mathcal{A}_{m_{\lambda}}\) is defined in Definition 1.1) and
\[
\limsup _{R \rightarrow+\infty} f_{\mathbf{U}_{R}}|j|^{p} d x<+\infty,
\]
and
\[
\liminf _{R \rightarrow \infty} \liminf _{\varepsilon \rightarrow 0} \frac{1}{\left|\mathbf{U}_{R}\right|} \int \chi \mathbf{U}_{R}\left(x-x_{\varepsilon}^{\prime}\right) d g_{\varepsilon}^{\prime}(x) \geq \limsup _{R \rightarrow \infty} \frac{W\left(j, \chi_{\mathbf{U}_{R}}\right)}{\left|\mathbf{U}_{R}\right|}+\frac{\gamma}{2 \pi} m_{\lambda} .
\]
\end{itemize}

Proof of Proposition 6.1. We apply Theorem 6 to \(\left\{\left(u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}\right)\right\}\) on \(\Omega_{\varepsilon}^{\prime}\). First, we check that (6.2) holds. Since \(A_{\varepsilon}^{\prime}\left(x^{\prime}\right)=\ell_{\varepsilon}\left(A_{\varepsilon}-\nabla^{\perp} h_{\varepsilon, N}\right)(x)\),
\[
\begin{aligned}
G_{\varepsilon^{\prime}}^{0}\left(u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}\right)=\frac{1}{2} \int_{\Omega}\left|\nabla_{A_{\varepsilon}-\nabla^{\perp} h_{\varepsilon, N}} u_{\varepsilon}\right|^{2} & +\ell_{\varepsilon}^{2}\left(\operatorname{curl} A_{\varepsilon}-\Delta h_{\varepsilon, N}\right)^{2}+\frac{\left(1-\left|u_{\varepsilon}\right|^{2}\right)^{2}}{2 \varepsilon^{2}} \\
& \leq 2 G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right)+\int_{\Omega}\left|\nabla h_{\varepsilon, N}\right|^{2}+\frac{1}{h_{\mathrm{ex}}}\left|h_{\mathrm{ex}}+\mu_{\varepsilon, N}-h_{\varepsilon, N}\right|^{2},
\end{aligned}
\]
using the fact that \(-\Delta h_{\varepsilon, N}=\mu_{\varepsilon, N}-h_{\varepsilon, N}\). If \(N \in\left\{N_{0}^{-}, N_{0}^{+}\right\}\), then (5.25) implies that \(\left\|h_{\mathrm{ex}}-h_{\varepsilon, N}\right\|_{H^{1}}^{2} \leq C h_{\mathrm{ex}}\left|\log \varepsilon^{\prime}\right|\), while
\[
\int_{\Omega} \frac{\mu_{\varepsilon, N}^{2}}{h_{\mathrm{ex}}}=\int_{\Omega} h_{\mathrm{ex}} m_{\varepsilon}^{2} \leq C h_{\mathrm{ex}} .
\]
Therefore, if \(h_{\mathrm{ex}} \leq \varepsilon^{-\beta}\) and \(G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right) \leq C h_{\mathrm{ex}}\left|\log \varepsilon^{\prime}\right|\), then \(G_{\varepsilon^{\prime}}^{0}\left(u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}\right) \leq C \varepsilon^{-2 \beta}\) if \(\varepsilon\) is small enough. We conclude by noting that if \(h_{\mathrm{ex}} \leq \varepsilon^{-\frac{1}{2}}\) then \(\varepsilon^{\prime} \leq \varepsilon^{3 / 4}\) hence if \(\beta\) is small enough, Theorem 6 applies.

It gives us a spread out density \(\left(g_{\varepsilon}^{\prime}\right)_{0}\) of \(e_{\varepsilon}^{\prime}\) and a measure \(\nu_{\varepsilon}^{\prime}=2 \pi \sum_{i} d_{i} \delta_{a_{i}}\) depending only on \(u_{\varepsilon}^{\prime}\), hence on \(u_{\varepsilon}\), but not on our choice of \(N\). Noting that \(\frac{1}{2 \pi} \nu_{\varepsilon}^{\prime}\left(\Omega_{\varepsilon}^{\prime}\right)\) is an integer, we let
\[
\begin{cases}N=N_{0}^{+} & \text {if } \frac{1}{2 \pi} \nu_{\varepsilon}^{\prime}\left(\Omega_{\varepsilon}^{\prime}\right) \geq N_{0}^{+} \\ N=N_{0}^{-} & \text {if } \frac{1}{2 \pi} \nu_{\varepsilon}^{\prime}\left(\Omega_{\varepsilon}^{\prime}\right) \leq N_{0}^{-}\end{cases}
\]
and this is the choice of \(N\) we make from now on.
Testing \(\mu\left(u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}\right)-\nu_{\varepsilon}^{\prime}\) against \(\zeta_{\varepsilon}^{\prime}-c_{\varepsilon, N}\) which is in \(C_{0}^{0,1}\left(\Omega_{\varepsilon}^{\prime}\right)\), we find, in view of (5.14)
\[
\begin{aligned}
\left.F_{\varepsilon}^{\prime}\left(u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}\right)=\frac{1}{2} \int_{\Omega_{\varepsilon}^{\prime}}\left|\nabla_{A_{\varepsilon}^{\prime}} u_{\varepsilon}^{\prime}\right|^{2}+\frac{1}{\ell_{\varepsilon}^{2}} \right\rvert\, \operatorname{curl} & A_{\varepsilon}^{\prime}-\left.m_{\varepsilon} \mathbf{1}_{\omega_{\varepsilon}^{\prime}}\right|^{2}+\frac{\left(1-\left|u_{\varepsilon}^{\prime}\right|^{2}\right)^{2}}{2\left(\varepsilon^{\prime}\right)^{2}} \\
& -\int_{\Omega_{\varepsilon}^{\prime}} \zeta_{\varepsilon}{ }^{\prime} d \nu_{\varepsilon}^{\prime}+c_{\varepsilon, N} \int_{\Omega_{\varepsilon}^{\prime}}\left(d \nu_{\varepsilon}^{\prime}-m_{\varepsilon} \mathbf{1}_{\omega_{\varepsilon}^{\prime}}\right)+o(1)
\end{aligned}
\]
Note that \(m_{\varepsilon}\left|\omega_{\varepsilon}^{\prime}\right|=\mu_{\varepsilon, N}\left(\omega_{\varepsilon, N}\right)=2 \pi N\). But, from the choice (6.17), if \(\frac{1}{2 \pi} \nu_{\varepsilon}^{\prime}\left(\Omega_{\varepsilon}^{\prime}\right) \geq N_{0}^{+}\)then we have \(N=N_{0}^{+} \geq N_{0}\) and thus \(c_{\varepsilon, N} \geq 0\) by (5.4), hence
\[
c_{\varepsilon, N} \int_{\Omega_{\varepsilon}^{\prime}}\left(d \nu_{\varepsilon}^{\prime}-m_{\varepsilon} \mathbf{1}_{\omega_{\varepsilon}^{\prime}}\right) \geq 2 \pi c_{\varepsilon, N}\left(N_{0}^{+}-N\right)=0 .
\]
If on the other hand \(\frac{1}{2 \pi} \nu_{\varepsilon}^{\prime}\left(\Omega_{\varepsilon}^{\prime}\right) \leq N_{0}^{-}\)then by (5.4) we have \(c_{\varepsilon, N} \leq 0\) hence
\[
c_{\varepsilon, N} \int_{\Omega_{\varepsilon}^{\prime}}\left(d \nu_{\varepsilon}^{\prime}-m_{\varepsilon} \mathbf{1}_{\omega_{\varepsilon}^{\prime}}\right) \geq 2 \pi c_{\varepsilon, N}\left(N_{0}^{-}-N\right)=0
\]
So in both cases, the last term in (6.18) is nonnegative and we are led to
\[
F_{\varepsilon}^{\prime}\left(u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}\right) \geq \frac{1}{2} \int_{\Omega_{\varepsilon}^{\prime}}\left|\nabla_{A_{\varepsilon}^{\prime}} u_{\varepsilon}^{\prime}\right|^{2}+\frac{1}{\ell_{\varepsilon}^{2}}\left|\operatorname{curl} A_{\varepsilon}^{\prime}-m_{\varepsilon} \mathbf{1}_{\omega_{\varepsilon}^{\prime}}\right|^{2}+\frac{\left(1-\left|u_{\varepsilon}^{\prime}\right|^{2}\right)^{2}}{2\left(\varepsilon^{\prime}\right)^{2}}-\int_{\Omega_{\varepsilon}^{\prime}} \zeta_{\varepsilon}^{\prime} d \nu_{\varepsilon}^{\prime}+o(1) .
\]

To the spread out density \(\left(g_{\varepsilon}^{\prime}\right)_{0}\) we add
\[
\left(g_{\varepsilon}^{\prime}\right)_{1}=\frac{1}{\ell_{\varepsilon}^{2}}\left(\operatorname{curl} A_{\varepsilon}^{\prime}-m_{\varepsilon} \mathbf{1}_{\omega_{\varepsilon}^{\prime}}\right)^{2}-\frac{1}{2}\left(\operatorname{curl} A_{\varepsilon}^{\prime}\right)^{2}
\]
and call the result \(g_{\varepsilon}^{\prime}\). Using the notation (6.1) we may rewrite (6.19) as
\[
F_{\varepsilon}^{\prime}\left(u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}\right) \geq \int_{\Omega_{\varepsilon}^{\prime}} e_{\varepsilon}^{\prime}+\left(g_{\varepsilon}^{\prime}\right)_{1}-\int_{\Omega_{\varepsilon}^{\prime}} \zeta_{\varepsilon}^{\prime} d \nu_{\varepsilon}^{\prime}+o(1) .
\]

We now check that \(g_{\varepsilon}^{\prime}\) satisfies the required properties. Since \(m_{\varepsilon} \in(0,1]\) we have that \(\left(g_{\varepsilon}^{\prime}\right)_{1}\) is bounded below by a universal constant if, for instance, \(\ell_{\varepsilon}<1 / 2\), which is true for small \(\varepsilon\) since \(\lim _{\varepsilon \rightarrow 0} \ell_{\varepsilon}=0\).
\begin{itemize}
\item[1.] Since \(\left(g_{\varepsilon}^{\prime}\right)_{0}\) and \(\left(g_{\varepsilon}^{\prime}\right)_{1}\) are both bounded below by a constant independent of \(\varepsilon^{\prime}\), so is \(g_{\varepsilon}^{\prime}\).
\item[2.] Item 2 will be proven in full below. We prove here the case \(\lambda_{\Omega}<\lambda<+\infty\), which is technically simpler. Using \(f_{\varepsilon}^{\prime}=e_{\varepsilon}^{\prime}-\frac{1}{2}\left|\log \varepsilon^{\prime}\right| \nu_{\varepsilon}^{\prime}\), rewrite (6.20) as
\[
F_{\varepsilon}^{\prime}\left(u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}\right) \geq \int_{\Omega_{\varepsilon}^{\prime}} \xi d f_{\varepsilon}^{\prime}+\int_{\Omega_{\varepsilon}^{\prime}}(1-\xi) e_{\varepsilon}^{\prime}+\int_{\Omega_{\varepsilon}^{\prime}}\left(g_{\varepsilon}^{\prime}\right)_{1}+o(1),
\]
where \(\xi=2 \zeta_{\varepsilon}{ }^{\prime} /\left|\log \varepsilon^{\prime}\right|\). Then, from (6.5) applied to \(-\xi\) and since from (5.17), we have \(\xi=1\) on \(\omega_{\varepsilon}^{\prime}\), it follows that
\[
\int_{\Omega_{\varepsilon}^{\prime}} \xi d f_{\varepsilon}^{\prime} \geq \int_{\Omega_{\varepsilon}^{\prime}} \xi d\left(g_{\varepsilon}^{\prime}\right)_{0}-\|\nabla \xi\|_{\infty} \int_{\widehat{\Omega_{\varepsilon}^{\prime} \mid \omega_{\varepsilon}^{\prime}}} d\left(\left|\nu_{\varepsilon}^{\prime}\right|+\left(g_{\varepsilon}^{\prime}\right)_{0}^{+}\right)
\]
Since again \(\xi=1\) on \(\omega_{\varepsilon}^{\prime}\), we may write
\[
\int \xi d\left(g_{\varepsilon}^{\prime}\right)_{0}=\left(g_{\varepsilon}^{\prime}\right)_{0}\left(\tilde{\omega}_{\varepsilon}^{\prime}\right)+\int_{\Omega_{\varepsilon}^{\prime} \backslash \tilde{\omega}_{\varepsilon}^{\prime}} \xi d\left(g_{\varepsilon}^{\prime}\right)_{0}^{+}-\int_{\Omega_{\varepsilon}^{\prime} \backslash \tilde{\omega}_{\varepsilon}} \xi d\left(g_{\varepsilon}^{\prime}\right)_{0}^{-}
\]
Let \(A=\widehat{\Omega_{\varepsilon}^{\prime} \backslash \omega_{\varepsilon}^{\prime}} \cap\{\xi>1 / 2\}\). Since, from (5.17), \(\|\nabla \xi\|_{\infty} \leq C \ell_{\varepsilon}\), we have \(\widehat{A} \subset \tilde{A}:=\) \(\{\xi>1 / 4\} \backslash \tilde{\omega}_{\varepsilon}^{\prime}\) if \(\varepsilon\) is small enough. Using (6.6) with \(\eta=1\) we deduce that
\[
\left|\nu_{\varepsilon}^{\prime}\right|\left(\widehat{\Omega_{\varepsilon}^{\prime} \backslash \omega_{\varepsilon}^{\prime}} \cap\{\xi>1 / 2\}\right) \leq C\left(g_{\varepsilon}^{\prime}\right)_{0}^{+}(\tilde{A})+C\left|\Omega_{\varepsilon}^{\prime}\right| \leq C \int_{\Omega_{\varepsilon}^{\prime} \tilde{\omega}_{\varepsilon}^{\prime}} \xi d\left(g_{\varepsilon}^{\prime}\right)_{0}^{+}+C h_{\mathrm{ex}} .
\]
The same bound is trivially true for \(\left(g_{\varepsilon}^{\prime}\right)_{0}^{+}\left(\widehat{\Omega_{\varepsilon}^{\prime} \backslash \omega_{\varepsilon}^{\prime}} \cap\{\xi>1 / 2\}\right)\).
On the other hand, letting \(B=\widehat{\Omega_{\varepsilon}^{\prime} \backslash \omega_{\varepsilon}^{\prime}} \cap\{\xi \leq 1 / 2\}\), we have \(\xi<2 / 3\) on \(\widehat{B}\) if \(\varepsilon\) is small enough, therefore using (6.6) we find that
\[
\left|\nu_{\varepsilon}^{\prime}\right|\left(\widehat{\Omega_{\varepsilon}^{\prime} \backslash \omega_{\varepsilon}^{\prime}} \cap\{\xi \leq 1 / 2\}\right) \leq C e_{\varepsilon}(\{\xi<2 / 3\}) \leq C \int(1-\xi) e_{\varepsilon}^{\prime},
\]
\end{itemize}

