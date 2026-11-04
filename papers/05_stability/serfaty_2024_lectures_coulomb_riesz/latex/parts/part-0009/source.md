Proof. Step 1: the case of excess energy. We denote \(\Omega=Q_{R} \cap U\) and \(\stackrel{\circ}{\Omega}=Q_{R-2 \tilde{\ell}} \cap U\). Recalling the definition of \(\mathcal{A}_{n}\) in (8.3.21), and letting \(M \geq 1\) be a constant to be determined below, we define
\[
\mathcal{B}_{n}:=\left\{X_{N} \in \mathcal{A}_{n}, \int_{\square_{L}}{ }_{\Omega}\left|\nabla u_{\tilde{\mathrm{r}}}\right|^{2} \leq M \mathcal{C} \chi(\beta) L^{\mathrm{d}}\right\},
\]
where for each configuration, \(u\) is defined as solving (7.1.1) over \(U\) and \(\tilde{\mathrm{r}}\) is as in (7.1.24) relative to \(\square_{L}\). If \(X_{N} \in \mathcal{B}_{n}^{c}\) then
\[
\int_{\square_{L} \backslash \Omega}\left|\nabla u_{\tilde{\mathbf{r}}}\right|^{2}>M \mathcal{C} \chi(\beta) L^{\mathrm{d}},
\]
and view of the definition (7.1.23) and (7.1.36) we then have that
\[
\begin{aligned}
\mathrm{F}^{\square_{L}}\left(X_{N}, \mu, U\right)+C_{0} \# I_{\square_{L}} \geq \mathrm{F}^{\stackrel{\circ}{\Omega}}\left(X_{N}, \mu, U\right)+\frac{1}{4 \mathrm{c}_{\mathrm{d}}} \int_{\square_{L} \backslash \stackrel{\circ}{\Omega}}\left|\nabla u_{\tilde{\mathrm{r}}}\right|^{2} & \\
& \geq \mathrm{F}^{\stackrel{\circ}{\Omega}}\left(X_{N}, \mu, U\right)+\frac{M \mathcal{C} \chi(\beta) L^{\mathrm{d}}}{4 \mathrm{c}_{\mathrm{d}}} .
\end{aligned}
\]
We deduce that
\[
\begin{aligned}
& \mathbb{E}_{\mathbb{Q}_{\beta}(U, \mu)}\left(\exp \left(\frac{\beta}{2}\left(\mathrm{~F}^{\square_{L}}(\cdot, \mu, U)+C_{0} \# I_{\square_{L}}\right)\right) \mathbf{1}_{\mathcal{B}_{n}^{c}}\right) \\
& \quad \geq \exp \left(\frac{\beta}{2} \frac{M \mathcal{C} \chi(\beta) L^{\mathrm{d}}}{4 \mathrm{c}_{\mathrm{d}}}\right) \mathbb{E}_{\mathbb{Q}_{\beta}(U, \mu)}\left(\exp \left(\frac{\beta}{2} \mathrm{~F}^{̊}(\cdot, \mu, U)\right) \mathbf{1}_{\mathcal{B}_{n}^{c}}\right) .
\end{aligned}
\]
It follows from (8.3.22) that
\[
\mathbb{E}_{\mathbb{Q}_{\beta}(U, \mu)}\left(\exp \left(\frac{\beta}{2} \mathrm{~F}^{\AA}(\cdot, \mu, U)\right) \mathbf{1}_{\mathcal{B}_{n}^{c}}\right) \leq \gamma_{n},
\]
with \(\sum_{n=0}^{N} \gamma_{n} \leq \exp \left(-\mathcal{C} \beta \chi(\beta) R^{\mathrm{d}}\right)\), provided \(M\) is chosen large enough, depending only on \(\mathrm{d}, m,\|\mu\|_{L^{\infty}}\). We henceforth fix \(M\).

\section*{Step 2: the case of good energy bounds.}

We now wish to estimate the same quantity in the event \(\mathcal{B}_{n}\). First we note that being in \(\mathcal{B}_{n}\) implies a control of \(S\left(X_{n}, u\right)\) defined as in (7.2.6) or (7.2.7) by \(M \mathcal{C} \chi(\beta) L^{\mathrm{d}}\).

We next wish to choose \(\tilde{\ell}=\tilde{\epsilon} R\) with \(\tilde{\epsilon}<\frac{1}{4}\) to be determined later, and \(\ell=\epsilon \tilde{\ell}\) with \(0 \leq \epsilon \leq 1\), satisfying
\[
\ell^{\mathrm{d}+1} \geq \frac{C M \mathcal{C} \chi(\beta) L^{\mathrm{d}}}{\tilde{\ell}}
\]
with \(C\) as in (8.3.5). This way, choosing \(s=M \mathcal{C} \chi(\beta) L^{\mathrm{d}}\), the screenability condition (8.3.5) is verified for \(u\). To apply Proposition 8.2, we also need
\[
\max \left(\beta^{-\frac{1}{\mathrm{~d}-\mathrm{s}}} \mathbf{1}_{\mathrm{d} \leq 2}, 1\right) \leq \tilde{\epsilon} R
\]
and
\[
M \mathcal{C} \chi(\beta) L^{\mathrm{d}}<c \tilde{\ell}^{2} R^{\mathrm{d}-1} .
\]

Using (7.1.25), Lemma 7.17 (which applies since \(u\) is screenable) and (7.1.36), we have
\[
\begin{aligned}
\frac{\beta}{2} \mathrm{~F}^{\stackrel{\circ}{\Omega}}\left(X_{N}, U\right)-\beta \mathrm{F}\left(X_{N}, U\right) & \leq \frac{\beta}{2} \mathrm{~F}^{\stackrel{\circ}{\Omega}}\left(X_{N}, U\right)-\beta \mathrm{F}^{\Omega}\left(X_{N}, U\right)-\beta \mathrm{F}^{U \backslash \Omega}\left(X_{N}, U\right) \\
& \leq \frac{\beta}{2} \mathrm{~F}^{\circ}\left(X_{N}, U\right)-\frac{\beta}{2} \mathrm{~F}^{\Omega}\left(X_{N}, U\right)-\frac{\beta}{2} \mathrm{~F}^{\Omega}\left(X_{N}, U\right)-\beta \mathrm{F}^{U \backslash \Omega}\left(X_{N}, U\right) \\
& \leq-\frac{\beta}{2} \mathrm{~F}^{\Omega \backslash \AA}\left(X_{N}, U\right)-\frac{\beta}{2} \mathrm{~F}^{\Omega}\left(X_{N}, U\right)-\beta \mathrm{F}^{U \backslash \Omega}\left(X_{N}, U\right) \\
& \leq-\frac{\beta}{2} \mathrm{~F}^{\Omega}\left(X_{N}, U\right)-\beta \mathrm{F}^{U \backslash \Omega}\left(X_{N}, U\right)+\frac{\beta}{2} C_{0} n \\
& \leq-\frac{\beta}{2} \mathrm{G}_{U}^{\text {inn }}\left(\left.X_{N}\right|_{\Omega}, \Omega\right)-\beta \mathrm{G}_{U}^{\text {out }}\left(\left.X_{N}\right|_{U \backslash \Omega}, U \backslash \Omega\right)+\frac{\beta}{2} C_{0} n .
\end{aligned}
\]
Thus,
\[
\begin{aligned}
& \mathbb{E}_{\mathbb{Q}_{\beta}(\mu, U)}\left(\exp \left(\frac{\beta}{2} \mathrm{~F}^{\stackrel{\circ}{\Omega}}(\cdot, U)\right) \mathbf{1}_{\mathcal{B}_{n}}\right) \\
&= \frac{1}{N^{N} \mathrm{~K}_{\beta}(\mu, U)} \int_{\mathcal{B}_{n}} \exp \left(\frac{\beta}{2} \mathrm{~F}^{\stackrel{\circ}{\Omega}}\left(X_{N}, U\right)-\beta \mathrm{F}\left(X_{N}, U\right)\right) d \mu^{\otimes N} \\
& \leq \frac{1}{N^{N} \mathrm{~K}_{\beta}(\mu, U)} \frac{N!}{n!(N-n)!} \int_{\Omega^{n} \cap \mathcal{B}_{n}^{-}} \exp \left(-\frac{\beta}{2} \mathrm{G}_{U}^{\text {inn }}(\cdot, \Omega)+\frac{\beta}{2} C_{0} n\right) d \mu^{\otimes n} \\
& \quad \times \int_{(U \backslash \Omega)^{N-n} \cap \mathcal{B}_{n}^{+}} \exp \left(-\beta \mathrm{G}_{U}^{\text {out }}(\cdot, U \backslash \Omega)\right) d \mu^{\otimes(N-n)}
\end{aligned}
\]
Inserting (8.3.11) applied in \(\Omega\) (with \(\beta / 2\) instead of \(\beta\) ) and in \(U \backslash \Omega\) and using Remark 8.4, we deduce that, for \(\eta\) satisfying (7.2.14),
\[
\begin{aligned}
& \mathbb{E}_{\mathbb{Q}_{\beta}(\mu, U)}\left(\exp \left(\frac{\beta}{2}\left(\mathrm{~F}^{̊}(\cdot, U)\right)\right) \mathbf{1}_{\mathcal{B}_{n}}\right) \\
& \quad \leq \frac{1}{N^{N} \mathrm{~K}_{\beta}(\mu, U)} \frac{N!}{\overline{\mathrm{n}!(N-\overline{\mathrm{n}})!}} C \overline{\mathrm{n}}^{\overline{\mathrm{n}}}(N-\overline{\mathrm{n}})^{N-\overline{\mathrm{n}}} \mathrm{~K}_{\beta / 2}(\Omega, \mu) \mathrm{K}_{\beta}(\mu, U \backslash \Omega) \exp \left(\beta \varepsilon_{e}+\varepsilon_{v}+\frac{\beta}{2} C_{0} n\right)
\end{aligned}
\]
with
\[
\varepsilon_{e}:=C\left(\ell \frac{M \mathcal{C} \chi(\beta) L^{\mathrm{d}}}{\tilde{\ell}}+R^{\mathrm{d}-1} \tilde{\ell} \chi(\beta)+|n-\overline{\mathrm{n}}|\right)
\]
and
\[
\varepsilon_{v}:=C\left(\frac{M \mathcal{C} \chi(\beta) L^{\mathrm{d}}}{\ell \tilde{\ell}}+\frac{R^{\mathrm{d}-1}}{\tilde{\ell}}+\frac{\left(M \mathcal{C} \chi(\beta) L^{\mathrm{d}}\right)^{2}}{\tilde{\ell}^{3} R^{\mathrm{d}-1}}+\eta R^{\mathrm{d}-1}+\log \frac{\tilde{\ell}}{\eta}\right),
\]
where we used the choice \(s:=M \mathcal{C} \chi(\beta) L^{\mathrm{d}}\). We may also bound from below \(\mathrm{K}_{\beta}(\mu, U)\) using (7.1.17) applied with the sets \(\Omega\) and \(U \backslash \Omega\), which yields
\[
\frac{N!\overline{\mathrm{n}}^{\overline{\mathrm{n}}}(N-\overline{\mathrm{n}})^{N-\overline{\mathrm{n}}}}{N^{N} \mathrm{~K}_{\beta}(\mu, U) \overline{\mathrm{n}!}(N-\overline{\mathrm{n}})!} \mathrm{K}_{\beta / 2}(\mu, \Omega) \mathrm{K}_{\beta}(\mu, U \backslash \Omega) \leq \frac{\mathrm{K}_{\beta / 2}(\mu, \Omega)}{\mathrm{K}_{\beta}(\mu, \Omega)} .
\]
Inserting into the above, we obtain that
\[
\mathbb{E}_{\mathbb{Q}_{\beta}(\mu, U)}\left(\exp \left(\frac{\beta}{2} \mathrm{~F}^{\stackrel{\circ}{\Omega}}(\cdot, U)\right) \mathbf{1}_{\mathcal{B}_{n}}\right) \leq C \frac{\mathrm{~K}_{\beta / 2}(\mu, \Omega)}{\mathrm{K}_{\beta}(\mu, \Omega)} \exp \left(\beta \varepsilon_{e}+\varepsilon_{v}+\frac{\beta}{2} C_{0} n\right) .
\]

We now search for the smallest \(\tilde{\ell}\) and \(\eta\) such that the terms of \(\beta \varepsilon_{e}+\varepsilon_{v}\) (except those involving \(n\) and \(\overline{\mathrm{n}}\) ) are \(\leq \beta \chi(\beta) \frac{\mathcal{C}}{8} R^{\mathrm{d}}\) that is
\[
\left\{\begin{array}{l}
C \frac{M \mathcal{C} \chi(\beta) L^{\mathrm{d}} \ell}{\tilde{\ell}} \leq \frac{\mathcal{C}}{8} \chi(\beta) R^{\mathrm{d}}, \\
C R^{\mathrm{d}-1} \tilde{\ell} \chi(\beta) \leq \frac{\mathcal{C}}{8} \chi(\beta) R^{\mathrm{d}}, \\
C \frac{M \mathcal{C} \chi(\beta) L^{\mathrm{d}}}{\ell \tilde{\ell}} \leq \frac{\mathcal{C}}{8} \beta \chi(\beta) R^{\mathrm{d}}, \\
C \frac{R^{\mathrm{d}-1}}{\tilde{\ell}} \leq \frac{\mathcal{C}}{8} \beta \chi(\beta) R^{\mathrm{d}}, \\
C \frac{\left(M \mathcal{C} \chi(\beta) L^{\mathrm{d}}\right)^{2}}{\tilde{\ell}^{3} R^{\mathrm{d}-1}} \leq \frac{\mathcal{C}}{8} \beta \chi(\beta) R^{\mathrm{d}} \\
\eta R^{\mathrm{d}-1} \leq \beta \frac{\mathcal{C}}{8} \chi(\beta) R^{\mathrm{d}} \\
\log \frac{\tilde{\ell}}{\eta} \leq \frac{\mathcal{C}}{8} \beta \chi(\beta) R^{\mathrm{d}},
\end{array}\right.
\]
and also (8.3.30), (8.3.31), (8.3.32), and (7.2.14) are satisfied. With our choice \(R \leq L \leq 2 R\) and \(\ell=\epsilon \tilde{\ell}, \tilde{\ell}=\tilde{\epsilon} R\), after direct computations we find that, leaving aside the conditions on \(\eta\), these reduce to:
\[
\left\{\begin{array}{l}
C \epsilon M \leq \frac{1}{8} \\
C \tilde{\epsilon} \leq \frac{\mathcal{C}}{8} \\
\frac{C M}{\epsilon \tilde{\epsilon}^{2}} \leq \frac{\beta}{8} R^{2} \\
\frac{C}{\tilde{\epsilon}} \leq \frac{\mathcal{C}}{8} \beta \chi(\beta) R^{2} \\
C M^{2} \mathcal{C} \chi(\beta) \leq \frac{\beta}{8} R^{2} \tilde{\epsilon}^{3} \\
\epsilon^{\mathrm{d}+1} \tilde{\epsilon}^{\mathrm{d}+2} R^{2} \geq C M \mathcal{C} \chi(\beta) \\
\tilde{\epsilon} R \geq \max \left(\beta^{-\frac{1}{\mathrm{~d}-\mathrm{s}}} \mathbf{1}_{\mathrm{d} \leq 2}, 1\right) \\
C M \mathcal{C} \chi(\beta)<\tilde{\epsilon}^{2} R
\end{array}\right.
\]
for some constant \(C>0\) large enough, and depending only on \(\mathrm{d}, m\) and \(\|\mu\|_{L^{\infty}}\). We can take \(\epsilon\) small enough that the first condition is realized. We can then make the other conditions realized by requiring
\[
\left\{\begin{array}{l}
R^{2} \min \left(\beta \chi(\beta)^{-1}, 1\right) \geq C^{\prime} \\
\tilde{\epsilon}=C^{\prime \prime} \max \left(\left(R^{2} \beta \chi(\beta)^{-1}\right)^{-1 / 3}, R^{-\frac{2}{\mathrm{~d}+2}}\right)
\end{array}\right.
\]
where \(C^{\prime}, C^{\prime \prime}\) are large enough constants depending on the other parameters. Choosing then \(\eta=\min (1, \beta) \frac{m}{4\|\mu\|_{L^{\infty}}} \ell \leq \min (1, \beta) \frac{\tilde{\ell}}{4}\), and inspecting the definition (5.2.27), we find that in all dimensions the conditions on \(\eta\) are also satisfied, up to making the constants larger if necessary.

Combining (8.3.35) with (8.3.29), we obtain the result. \(\square\)

We now can complete the proof of the local laws.
Proof of Theorem 8.2. We first note that it is enough to prove the local law result in hyperrectangles \(Q_{R} \in \mathcal{Q}_{R}\) (as in Definition 7.13), with sides parallel to those of \(U\) and even more generally in \(Q_{R-2 \tilde{\ell}}\) if \(\tilde{\ell}<\frac{1}{4} R\), with \(R \geq \rho_{\beta}\). Also, if \(U\) is a hyperrectangle, thanks to a similar reasoning, we may ignore the condition in Definition 7.14 about the faces of \(\partial\left(Q_{R} \cap U\right)\) being sufficiently far from the parallel faces of \(U\) (see also the discussion in the proof of Theorem 8.1) .

Indeed, thanks to the lower bound on \(\mu\), general cubes of size \(R \geq \rho_{\beta}\) can be covered by a finite number of such hyperrectangles. The proof then proceeds by a bootstrap on the scales: we wish to show that if
\[
\log \mathbb{E}_{\mathbb{Q}_{\beta}(\mu, U)}\left(\exp \left(\frac{\beta}{2}\left(\mathrm{~F}^{\square_{L}(x)}(\cdot, U)+C_{0} \# I_{\square_{L}(x)}\right)\right)\right) \leq \mathcal{C} \beta \chi(\beta) L^{\mathrm{d}},
\]
for any \(\square_{L}(x)\) sufficiently far from \(\partial \Lambda\), then if \(\frac{3}{4} L \geq R \geq \frac{1}{2} L\), and as long as \(R\) is large enough, we have
\[
\log \mathbb{E}_{\mathbb{Q}_{\beta}(\mu, U)}\left(\exp \left(\frac{\beta}{2}\left(\mathrm{~F}^{\left.Q_{R-2 \tilde{\ell}}(\cdot, U)+C_{0} \# I_{Q_{R}}\right)}\right)\right) \leq \mathcal{C} \beta \chi(\beta) R^{\mathrm{d}} .\right.
\]
By iteration, this will clearly imply the result: indeed rewriting \(\mathbb{E}_{\mathbb{Q}_{\beta}(\mu, U)}\left(\exp \left(\frac{\beta}{2}(\mathrm{~F}(\cdot, U))\right)\right)\) as \(\frac{\mathrm{K}_{\beta / 2}(\mu, U)}{\mathrm{K}_{\beta}(\mu, U)}\) as in the proof of Corollary 5.19, and using (7.1.54), we have that (8.3.36) holds for \(L \geq \frac{1}{2} N^{\frac{1}{\mathrm{~d}}}\) up to changing \(\mathcal{C}\) if necessary. Without loss of generality, we may now assume for the rest of the proof that \(L \leq \frac{1}{2} N^{\frac{1}{\mathrm{~d}}}\).

To make sure that the constants are independent of \(\beta\) and \(R\), we have used the notation \(\mathcal{C}\), and we wish to prove (8.3.37) with the same constant \(\mathcal{C}\) as in (8.3.36). In the sequel, unless specified, all constants \(C>0\) will be independent of \(\mathcal{C}\), i.e. they may depend only on \(\mathrm{d}, m\) and \(\|\mu\|_{L^{\infty}}\).

Let us now consider \(Q_{R} \in \mathcal{Q}_{R}\), denote \(\overline{\mathrm{n}}=\mu\left(Q_{R} \cap U\right)\) and as previously, denote by \(\mathcal{A}_{n}\) the event that \(X_{N}\), a configuration of \(N\) points in \(U\), has \(n\) points in \(Q_{R} \cap U\). We wish to control
\[
\begin{aligned}
& \mathbb{E}_{\mathbb{Q}_{\beta}(\mu, U)}\left(\exp \left(\frac{\beta}{2}\left(\mathrm{~F}_{R-2 \tilde{\ell}}^{Q_{R}}(\cdot, U)+C_{0} n\right)\right)\right) \\
& \quad=\sum_{n=0}^{N} \exp \left(\frac{\beta}{2} C_{0} n\right) \mathbb{E}_{\mathbb{Q}_{\beta}(\mu, U)}\left(\exp \left(\frac{\beta}{2}\left(\mathrm{~F}_{R-2 \tilde{\ell}}^{Q_{R}}(\cdot, U)\right) 1_{\mathcal{A}_{n}}\right)\right) .
\end{aligned}
\]
The terms in the sum for which \(n\) is close to \(\overline{\mathrm{n}}\), more precisely \(|n-\overline{\mathrm{n}}| \leq K R^{\mathrm{d}-\frac{1}{2}}\) are easily treated using (8.3.27). The terms for which \(|n-\overline{\mathrm{n}}|>K R^{\mathrm{d}-\frac{1}{2}}\) will be handled separately and controlled by energy-excess considerations.

To apply Proposition 8.6 we need \(Q_{R+\tilde{\ell}}\) to be included in a cube \(\square_{L}\) in which the local laws hold and at distance \(\geq \tilde{\ell}\) as in (8.3.24) from \(\partial \Lambda\). At the first iteration, \(L\) is of order \(N^{\frac{1}{\mathrm{~d}}}\) and \(R \geq \frac{1}{2} L\) so we need
\[
\operatorname{dist}\left(Q_{R}, \partial \Lambda\right) \geq C^{\prime \prime} \max \left(\left(\frac{N^{\frac{1}{\mathrm{~d}}}}{\max \left(1, \beta^{-\frac{1}{2}} \chi(\beta)^{\frac{1}{2}}\right)}\right)^{-\frac{2}{3}} N^{\frac{1}{\mathrm{~d}}}, N^{\frac{1}{\mathrm{~d}+2}}\right) .
\]

At further iterations, to have \(Q_{R+\tilde{\ell}}\) be included in \(\square_{L}\), we need a further distance of
\[
C^{\prime \prime} \max \left(\left(\frac{R}{\max \left(1, \beta^{-\frac{1}{2}} \chi(\beta)^{\frac{1}{2}}\right)}\right)^{-\frac{2}{3}} R, R^{1-\frac{2}{\mathrm{~d}+2}}\right) .
\]
Since \(R\) is multiplied by a factor in \(\left[\frac{1}{2}, \frac{3}{4}\right]\) at each step, summing the series over the iterations gives a total distance
\[
C^{\prime \prime \prime} \max \left(\left(\frac{N^{\frac{1}{\mathrm{~d}}}}{\max \left(1, \beta^{-\frac{1}{2}} \chi(\beta)^{\frac{1}{2}}\right)}\right)^{-\frac{2}{3}} N^{\frac{1}{\mathrm{~d}}}, N^{\frac{1}{\mathrm{~d}+2}}\right)
\]
hence a condition of the form (8.3.1) suffices.
Step 1: the bad event. We claim that in the bad event \(|\overline{\mathrm{n}}-n|>K R^{\mathrm{d}-\frac{1}{2}}\), we have
\[
\mathrm{F}^{Q_{R+3}}\left(X_{N}, U\right)-\mathrm{F}^{Q_{R}}\left(X_{N}, U\right) \geq C R^{1-\mathrm{d}}|\overline{\mathrm{n}}-n|^{2}-C \# I_{Q_{R+3} \backslash Q_{R}}
\]
where \(C>0\) depends only on \(\|\mu\|_{L^{\infty}}\) and d. Assuming this, and changing \(C_{0}\) to the larger constant in (8.3.38) if necessary, we then write
\[
\begin{aligned}
& \text { 3.39) } \mathbb{E}_{\mathbb{Q}_{\beta}(\mu, U)}\left(\exp \left(\frac{\beta}{2}\left(\mathrm{~F}^{Q_{R}}(\cdot, U)+C_{0} n\right)\right) \mathbf{1}_{\mathcal{A}_{n}}\right) \\
& \leq \mathbb{E}_{\mathbb{Q}_{\beta}(\mu, U)}\left(\exp \left(\frac{\beta}{2}\left(\mathrm{~F}^{Q_{R+3}}(\cdot, U)+C_{0} \# I_{Q_{R+3} \backslash Q_{R}}+C_{0} n\right)\right) \mathbf{1}_{\mathcal{A}_{n}}\right) \exp \left(-\frac{\beta}{2} C R^{1-\mathrm{d}}|\overline{\mathrm{n}}-n|^{2}\right) \\
& \leq \mathbb{E}_{\mathbb{Q}_{\beta}(\mu, U)}\left(\exp \left(\frac{\beta}{2}\left(\mathrm{~F}^{Q_{R+3}}(\cdot, U)+C_{0} \# I_{Q_{R+3}}\right)\right) \mathbf{1}_{\mathcal{A}_{n}}\right) \exp \left(-\frac{\beta}{2} C R^{1-\mathrm{d}}|\overline{\mathrm{n}}-n|^{2}\right) .
\end{aligned}
\]
Since \(L \leq 2 R\) and \(|\overline{\mathrm{n}}-n|>K R^{\mathrm{d}-\frac{1}{2}}\), we now see that if we choose \(K=C \sqrt{\mathcal{C} \chi(\beta)}\) where \(C>0\) is large enough and depends only on \(C, C_{0}\) and d, the exponent in the second term in the right-hand side is at most \(-\mathcal{C} \beta \chi(\beta) L^{\mathrm{d}}\).

On the other hand, using Lemma 7.17, (7.1.25) and (7.1.36), we may check that
\[
\mathrm{F}^{Q_{R+3}}(\cdot, U)+C_{0} \# I_{Q_{R+3}} \leq \mathrm{F}^{\square_{L}}(\cdot, U)+C_{0} \# I_{\square_{L}},
\]
hence in view of (8.3.39) and the assumption that (8.3.36) satisfied in a cube \(\square_{L}\) containing \(Q_{R+3}\), we may then bound
\[
\begin{aligned}
& \quad \sum_{n,|\overline{\mathrm{n}}-n|>K R^{\mathrm{d}-\frac{1}{2}}} \log \mathbb{E}_{\mathbb{Q}_{\beta}(\mu, U)}\left(\exp \left(\frac{\beta}{2}\left(\mathrm{~F}^{Q_{R}}(\cdot, U)+C_{0} n\right)\right) \mathbf{1}_{\mathcal{A}_{n}}\right) \\
& \quad \leq \exp \left(-\mathcal{C} \beta \chi(\beta) L^{\mathrm{d}}\right) \sum_{n=0}^{N} \mathbb{E}_{\mathbb{Q}_{\beta}(\mu, U)}\left(\exp \left(\frac{\beta}{2}\left(\mathrm{~F}^{\square_{L}}(\cdot, U)+\beta C_{0} \# I_{\square_{L}}\right)\right) \mathbf{1}_{\mathcal{A}_{n}}\right) \leq 1 .
\end{aligned}
\]

To prove the claim, in view of (5.2.20) we may write
\[
C \int_{Q_{R+2} \backslash Q_{R+1}}\left|\nabla u_{\hat{\mathrm{r}}}\right|^{2} \geq C R^{1-\mathrm{d}}\left(|n-\overline{\mathrm{n}}|-C\|\mu\|_{L^{\infty}} R^{\mathrm{d}-1}\right)^{2} \geq c R^{1-\mathrm{d}}|\overline{\mathrm{n}}-n|^{2}
\]
if \(K\) is chosen large enough (depending on d and \(\|\mu\|_{L^{\infty}}\) ), where \(c>0\) is a constant depending only on \(\mathrm{d}, m\) and \(\|\mu\|_{L^{\infty}}\). In view of (7.1.25) we have
\[
\mathrm{F}^{Q_{R+3}}\left(X_{N}, U\right)-\mathrm{F}^{Q_{R}}\left(X_{N}, U\right) \geq \mathrm{F}^{Q_{R+3} \backslash Q_{R}}\left(X_{N}, U\right) .
\]

By (7.1.36), we may write that
\[
C \mathrm{~F}^{Q_{R+3} \backslash Q_{R}}\left(X_{N}, U\right) \geq \int_{Q_{R+3} \backslash Q_{R}}\left|\nabla u_{\tilde{\mathrm{r}}}\right|^{2}-C \# I_{Q_{R+3} \backslash Q_{R}}
\]
where \(u_{\tilde{\mathbf{r}}}\) is computed with respect to \(Q_{R+3} \backslash Q_{R}\). But by definition \(\int_{Q_{R+3} \backslash Q_{R}}\left|\nabla u_{\tilde{\mathbf{r}}}\right|^{2}\) is larger than \(\int_{Q_{R+2} \backslash Q_{R+1}}\left|\nabla u_{\hat{\mathbf{r}}}\right|^{2}\) with this time \(\hat{\mathbf{r}}\) computed with respect to \(U\), which is bounded below by (8.3.41). Inserting into (8.3.42) we thus conclude (8.3.38).
Step 2: the good event. We next consider the terms for which \(|\overline{\mathrm{n}}-n| \leq K R^{\mathrm{d}-\frac{1}{2}}\). For those, we may apply Proposition 8.6 (at least if \(R>C\) with \(C\) made large enough). We need to assume (8.3.23). In view of (8.3.27) we may thus write
\[
\begin{aligned}
& \sum_{|n-\overline{\mathrm{n}}| \leq K R^{\mathrm{d}-\frac{1}{2}}} \mathbb{E}_{\mathbb{Q}_{\beta}(\mu, U)}\left(\exp \left(\frac{\beta}{2}\left(\mathrm{~F}^{Q_{R-2 \tilde{\ell}}(\cdot, U)}+C_{0} n\right)\right) \mathbf{1}_{\mathcal{A}_{n}}\right) \\
& \quad \leq \sum_{n=\overline{\mathrm{n}}-K R^{\mathrm{d}-\frac{1}{2}}}^{\overline{\mathrm{n}}+K R^{\mathrm{d}-\frac{1}{2}}} \exp \left(\beta\left(\frac{\mathcal{C}}{4} \chi(\beta) R^{\mathrm{d}}+|n-\overline{\mathrm{n}}|+C_{0} n\right)\right) \frac{\mathrm{K}_{\beta / 2}\left(\mu, Q_{R}\right)}{\mathrm{K}_{\beta}\left(\mu, Q_{R}\right)}+\gamma_{n} \exp \left(\frac{\beta}{2} C_{0} n\right) .
\end{aligned}
\]
Recalling the choice of \(K\) as \(C \sqrt{\mathcal{C} \chi(\beta)}\) and using that \(\overline{\mathrm{n}}=\mu\left(Q_{R}\right) \leq\|\mu\|_{L^{\infty}} R^{\mathrm{d}}\), we have that if \(|n-\overline{\mathrm{n}}| \leq K R^{\mathrm{d}-\frac{1}{2}}\) and \(R \geq \mathcal{C} \chi(\beta)\), we have \(K R^{\mathrm{d}-\frac{1}{2}} \leq C R^{\mathrm{d}}\) and \(n \leq C R^{\mathrm{d}}\), with \(C\) depending only on \(\mathrm{d}, m,\|\mu\|_{L^{\infty}}\). But \(R \geq \mathcal{C} \chi(\beta)\) is satisfied as soon as (8.3.23) holds (up to changing \(C^{\prime}\) if necessary).

Using (8.3.26) and using (7.1.54) to bound the ratio of partition functions, we deduce that, for every \(R\) satisfying (8.3.23),
\[
\begin{aligned}
& \sum_{n=\overline{\mathrm{n}}-K R^{\mathrm{d}-1 / 2}}^{\overline{\mathrm{n}}} \mathbb{E}_{\mathbb{Q}_{\beta}(\mu, U)}^{\mathrm{d}-1 / 2}\left(\exp \left(\frac{\beta}{2}\left(\mathrm{~F}^{\left.Q_{R-2 \tilde{\ell}}(\cdot, U)+C_{0} n\right)}\right) \mathbf{1}_{\mathcal{A}_{n}}\right)\right. \\
& \leq C R^{\mathrm{d}} \exp \left(\beta\left(\frac{3 \mathcal{C}}{8} \chi(\beta) R^{\mathrm{d}}+C_{0} C R^{\mathrm{d}}\right)\right) \exp \left(C \beta \chi(\beta) R^{\mathrm{d}}\right)+\exp \left(\beta C_{0} C R^{\mathrm{d}}-\mathcal{C} \beta \chi(\beta) R^{\mathrm{d}}\right) .
\end{aligned}
\]
Making \(\mathcal{C}\) larger if necessary (compared to the constants \(C_{0}, C\) appearing here) we deduce
\[
\begin{aligned}
\sum_{n=\overline{\mathrm{n}}-K R^{\mathrm{d}-1}}^{\overline{\mathrm{n}}+K R^{\mathrm{d}-1}} \mathbb{E}_{\mathbb{Q}_{\beta}(\mu, U)}\left(\operatorname { e x p } \left(\frac{\beta}{2}\left(\mathrm{~F}^{\left.Q_{R-2 \tilde{\ell}}(\cdot, U)+C_{0} n\right)}\right)\right.\right. & \left.\mathbf{1}_{\mathcal{A}_{n}}\right) \\
& \leq \exp \left(\beta \frac{\mathcal{C}}{2} \chi(\beta) R^{\mathrm{d}}+C \log R\right) .
\end{aligned}
\]
The logarithmic term can then be absorbed using that \(R \geq \rho_{\beta}\).
Combining (8.3.40) and (8.3.43), we conclude that (8.3.37) holds. This yields that for any \(\square_{R}(x)\) satisfying (8.3.1), the estimate (8.3.3) holds. \(\square\)

\subsection*{8.4. Consequences of the local laws and almost additivity}
8.4.1. Direct corollaries. Since the electric energy F controls discrepancies and linear statistics, we can immediately deduce controls on such quantities. These discrepancy controls are not expected to be sharp, but they already provide a form of rigidity of the particles numbers. We refer to Section 5.3.2 for the better discrepancy estimates due to Thoma and
obtained by isotropic averaging, and to Section 10.3 for the best-to-date two-dimensional hyperuniformity (or variance of the number of points) result of Leblé [Leb23].

Corollary 8.7 (Discrepancy controls). Assume the hypotheses of Theorem 8.2 for \(\square_{R}(x)\) with \(R \geq \rho_{\beta}\) and let \(B\) be a ball such that \(2 B \subseteq \square_{R}(x)\). There exists \(C>0\) depending only on \(\mathrm{d}, m\) and \(\|\mu\|_{L^{\infty}}\) such that letting
\[
D:=\int_{B}\left(\sum_{i=1}^{N} \delta_{x_{i}}-d \mu\right),
\]
we have
\[
\log \mathbb{E}_{\mathbb{Q}_{\beta}(\mu, U)}\left(\exp \left(\frac{\beta}{C} \chi(\beta)^{1 / 3} R^{2(1-\mathrm{d})} \rho_{\beta}^{\mathrm{d}-2 / 3} D^{2}\right)\right) \leq C \beta \chi(\beta) \rho_{\beta}^{\mathrm{d}},
\]
and
\[
\log \mathbb{E}_{\mathbb{Q}_{\beta}(\mu, U)}\left(\exp \left(\frac{\beta}{C} \frac{D^{2}}{R^{\mathrm{d}-2}} \min \left(1, \frac{|D|}{R^{\mathrm{d}}}\right)\right)\right) \leq C \beta \chi(\beta) R^{\mathrm{d}} .
\]

Proof. We may suppose \(x=0\). First, we observe that by choice of \(C_{0}\) and (7.1.36) we have for any \(R \geq \rho_{\beta}\),
\[
\log \mathbb{E}_{\mathbb{Q}_{\beta}(\mu, U)}\left(\exp \left(\frac{1}{2 C} \beta \int_{\square_{R}}\left|\nabla u_{\tilde{\mathrm{r}}}\right|^{2}\right)\right) \leq C \beta \chi(\beta) R^{\mathrm{d}}
\]
where \(\tilde{\mathrm{r}}\) is computed with respect to \(\partial \square_{R}\). We next may use either first (5.2.20)-(5.2.21) or second (4.4.8)-(4.4.7) (after suitable blow-up) to deduce from this a control of the discrepancy, after noting that these inequalities apply as well to \(u\) instead of \(h_{N}\).

In the first way we cover \(\square_{R+2} \backslash \square_{R-2}\) by at most \(O\left(\left(R / \rho_{\beta}\right)^{\mathrm{d}-1}\right)\) cubes \(Q_{k}\) of size \(\rho_{\beta}\). Applying (8.4.3) for the cubes \(Q_{k}\) and using the generalized Hölder inequality
\[
\mathbb{E}\left(f_{1} \ldots f_{k}\right) \leq \prod_{i=1}^{k} \mathbb{E}\left(f_{i}^{k}\right)^{\frac{1}{k}},
\]
which can be proved by induction, we find
\[
\log \mathbb{E}_{\mathbb{Q}_{\beta}(\mu, U)}\left(\exp \left(C^{-1} \beta\left(\frac{R}{\rho_{\beta}}\right)^{1-\mathrm{d}} \int_{\square_{R+\rho_{\beta}} \backslash \square_{R-\rho_{\beta}}}\left|\nabla u_{\tilde{\mathrm{r}}}\right|^{2}\right)\right) \leq C \beta \chi(\beta) \rho_{\beta}^{\mathrm{d}},
\]
for some constants \(C\) depending only on \(\mathrm{d}, m\) and \(\|\mu\|_{L^{\infty}}\). In view of (5.2.20)-(5.2.21), we then have that for all \(1 \leq \delta \leq \rho_{\beta}\),
\[
\left|\int_{\square_{R}} \sum_{i=1}^{N} \delta_{x_{i}}-d \mu\right|^{2} \leq C\|\mu\|_{L^{\infty}}^{2} R^{2(\mathrm{~d}-1)} \delta^{2}+C \frac{R^{\mathrm{d}-1}}{\delta} \int_{\square_{R+\rho_{\beta}} \backslash \square_{R-\rho_{\beta}}}\left|\nabla u_{\tilde{\mathrm{r}}}\right|^{2} .
\]
Choosing \(\delta=\left(\chi(\beta) \rho_{\beta}\right)^{1 / 3}\) and inserting into (8.4.5), we find (8.4.1).
In the second way, we simply bound \(\int_{B_{2 R}}\left|\nabla u_{\tilde{\mathbf{r}}}\right|^{2}\) using (8.4.3). Inserting into (4.4.8)-(4.4.7) directly yields (8.4.2). \(\square\)

The second corollary is a control on linear statistics for Lipschitz functions. It follows from the combination of (8.4.3) and (7.1.38) applied in \(\mathbb{R}^{d}\). In Chapter 9, we will see how to
obtain a better control by the transport method, but under a stronger regularity assumption on the test function.

Corollary 8.8 (Linear statistics control). Under the same assumptions as Theorem 8.2, if \(\varphi\) is a 1-Lipschitz function supported in \(\square_{R}(x)\), then
\[
\left|\log \mathbb{E}_{\mathbb{Q}_{\beta}(\mu, U)}\left(\exp \frac{\beta}{C R^{\mathrm{d}}}\left(\int_{\mathbb{R}^{\mathrm{d}}} \varphi\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mu\right)\right)^{2}\right)\right| \leq C \beta \chi(\beta) R^{\mathrm{d}},
\]
for some \(C>0\) depending only on \(\mathrm{d}, m\) and \(\|\mu\|_{L^{\infty}}\).
The final corollary is a control of minimal distances, direct consequence of (7.1.35) and (8.3.3) applied with \(R=\rho_{\beta}\).
Corollary 8.9 (Minimal distance control). Under the same assumptions as Theorem 8.2, for any point \(x_{i}\) of the (blown-up) configuration at distance \(\geq d_{0}\) from \(\partial \Lambda \cap U\), denoting
\[
\mathrm{r}_{i}=\min \left(\min _{j \neq i}\left|x_{i}-x_{j}\right|, \frac{1}{4}\right)
\]
we have
\[
\left|\log \mathbb{E}_{\mathbb{Q}_{\beta}(\mu, U)}\left(\exp \left(\frac{\beta}{2} \mathrm{~g}\left(\mathrm{r}_{i}\right)\right)\right)\right| \leq C \beta \chi(\beta) \rho_{\beta}^{\mathrm{d}} .
\]

The fact that (8.4.1) gives a bound on all the moments of the number of points in a compact set centered at \(x\) satisfying (8.3.1) yields that if \(x\) is far enough from \(\partial \Lambda\), the law of the point configuration \(\left\{x_{1}-x, \ldots, x_{N}-x\right\}_{N}\) converges as \(N \rightarrow \infty\), up to extraction of a subsequence, to a limiting point process with simple points and finite correlation functions of all order. As mentioned in Section 5.3.2, the overcrowding estimates of Theorem 5.3 from [Tho24] give an easier proof of subsequential convergence to a limiting point process, which in additions works up to the boundary.
8.4.2. Almost additivity of the free energy. As explained in Section 8.1, the reasoning of the bootstrap proof of the local laws also yields the almost additivity of the free energy up to surface errors.

Proposition 8.10 (Almost additivity of the free energy). Assume \(\mathrm{d} \geq 1\) and \(\mathrm{s}=\mathrm{d}-2\). Let \(U\) be an open subset of \(\mathbb{R}^{\mathrm{d}}\) with bounded and piecewise \(C^{1}\) boundary and \(\mu\) be a bounded nonnegative density such that \(\mu(U)=N\) is an integer. Assume that \(\mu \geq m>0\) in a set \(\Lambda\). If \(\mathrm{s} \leq 0\) and \(U\) is unbounded, assume in addition that (5.2.28), (5.2.29) and (5.2.37) hold. Assume \(\hat{U}\) is a subset of \(\Lambda\) at distance \(\geq d_{0}\) from \(\partial \Lambda\) with \(d_{0}\) as in (8.3.2), and is a disjoint union of \(p\) hyperrectangles \(Q_{i}\) belonging to \(\mathcal{Q}_{R}\), with \(R \geq \rho_{\beta}\) satisfying
\[
R \geq \rho_{\beta}+\left(\frac{1}{\beta \chi(\beta)} \log \frac{R^{\mathrm{d}-1}}{\rho_{\beta}^{\mathrm{d}-1}}\right)^{\frac{1}{\mathrm{~d}}} .
\]
Then there exists \(C>0\), depending only on \(\mathrm{d}, m\) and \(\|\mu\|_{L^{\infty}}\), such that
\[
\begin{aligned}
& \left|\log \mathrm{K}_{\beta}\left(\mu, \mathbb{R}^{\mathrm{d}}\right)-\left(\log \mathrm{K}_{\beta}\left(\mu, \mathbb{R}^{\mathrm{d}} \backslash \hat{U}\right)+\sum_{i=1}^{p} \log \mathrm{~K}_{\beta}\left(\mu, Q_{i}\right)\right)\right| \\
& \quad \leq C p\left(\beta R^{\mathrm{d}-1} \rho_{\beta} \chi(\beta)+\beta^{1-\frac{1}{\mathrm{~d}}} \chi(\beta)^{1-\frac{1}{\mathrm{~d}}}\left(\log \frac{R}{\rho_{\beta}}\right)^{\frac{1}{\mathrm{~d}}} R^{\mathrm{d}-1}\right) .
\end{aligned}
\]

If \(U\) is a subset of \(\Lambda\) equal to a disjoint union of \(p\) hyperrectangles \(Q_{i}\) belonging to \(\mathcal{Q}_{R}\), with \(R \geq \rho_{\beta}\) satisfying (8.4.8), \(N_{i}=\mu\left(Q_{i}\right)\), then we have,
\[
\left|\log \mathrm{K}_{\beta}(\mu, U)-\sum_{i=1}^{p} \log \mathrm{~K}_{\beta}\left(\mu, Q_{i}\right)\right| \leq C p\left(\beta R^{\mathrm{d}-1} \chi(\beta) \rho_{\beta}+\beta^{1-\frac{1}{\mathrm{~d}}} \chi(\beta)^{1-\frac{1}{\mathrm{~d}}}\left(\log \frac{R}{\rho_{\beta}}\right)^{\frac{1}{\mathrm{~d}}} R^{\mathrm{d}-1}\right),
\]
with \(C\) as above.
Proof. We only need to prove upper bounds for \(\log \mathrm{K}_{\beta}\left(\mathbb{R}^{\mathrm{d}}\right)\) and \(\log \mathrm{K}_{\beta}(U)\), since the matching lower bounds are direct consequences of (7.1.17), Stirling's formula and the control (8.4.14) below.

We recall that by Theorem 8.2 the local laws hold down to scale \(\rho_{\beta}\) in \(U=\mathbb{R}^{\mathrm{d}}\). In particular, for any cube □ in \(\hat{U}\) of size \(r \geq \rho_{\beta}\), we have
\[
\log \mathbb{E}_{\mathbb{Q}_{\beta}\left(\mu, \mathbb{R}^{\mathrm{d}}\right)}\left(\exp \left(\frac{1}{2 C} \beta \int_{\square}\left|\nabla u_{\tilde{\mathrm{r}}}\right|^{2}\right)\right) \leq C r^{\mathrm{d}} \beta \chi(\beta) .
\]
Let \(Q_{1}\) be the first rectangle in the list, and let us denote by \(n\) the number of points a configuration has in \(Q_{1}\) and by \(\overline{\mathrm{n}}=\mu\left(Q_{1}\right)\). Let us also define
\[
\hat{Q}_{1}:=\left\{x \in Q_{1}, \operatorname{dist}\left(x, \partial Q_{1}\right) \leq r\right\}
\]
and
\[
\mathcal{B}:=\left\{X_{N} \in\left(\mathbb{R}^{\mathrm{d}}\right)^{N}:|n-\overline{\mathrm{n}}| \leq \varepsilon, \quad \sup _{x} \int_{\hat{Q}_{1} \cap \square_{r}(x)}\left|\nabla u_{\tilde{\mathrm{r}}}\right|^{2} \leq M \chi(\beta) r^{\mathrm{d}}\right\}
\]
where we let
\[
\varepsilon:=M\left(R^{\mathrm{d}-1} \sqrt{\chi(\beta) \rho_{\beta}}\right)
\]
and \(M>0\) is to be selected below. The first condition \(|n-\overline{\mathrm{n}}| \leq \varepsilon\) in the definition of \(\mathcal{B}\) has large probability in view of (8.4.1). For the second condition, by a covering argument we have \(O\left(\frac{R^{\mathrm{d}-1}}{r^{\mathrm{d}-1}}\right)\) conditions to satisfy and each of them has probability of the complement bounded by \(\exp \left(-\frac{M}{C} \beta \chi(\beta) r^{\mathrm{d}}\right)\) if \(M\) is large enough, in view of (8.4.11). Using a union bound we thus have
\[
\mathbb{Q}_{\beta}(\mu)\left[\mathcal{B}^{c}\right] \leq C \frac{R^{\mathrm{d}-1}}{r^{\mathrm{d}-1}} \exp \left(-\frac{M}{C} \beta \chi(\beta) r^{\mathrm{d}}\right)
\]
and this is \(\leq \frac{1}{2}\) if
\[
C \frac{R^{\mathrm{d}-1}}{r^{\mathrm{d}-1}} \exp \left(-\frac{M}{C} \beta \chi(\beta) r^{\mathrm{d}}\right) \leq \frac{1}{2}
\]
so we choose
\[
r=\rho_{\beta}+\left(\frac{1}{\beta \chi(\beta)} \log \frac{R^{\mathrm{d}-1}}{\rho_{\beta}^{\mathrm{d}-1}}\right)^{\frac{1}{\mathrm{~d}}}
\]
which satisfies the condition if \(M\) is large enough. In view of the definitions (5.2.10) and (5.2.11), it follows that
\[
N^{-N} \int_{\mathcal{B}^{c}} \exp (-\beta \mathrm{F}(\cdot)) d \mu^{\otimes N}=\mathrm{K}_{\beta}(\mu) \mathbb{Q}_{\beta}(\mu)\left[\mathcal{B}^{c}\right] \leq \frac{1}{2} \mathrm{~K}_{\beta}(\mu) .
\]

We thus have
\[
\begin{aligned}
& \frac{N^{N}}{2} \mathrm{~K}_{\beta}(\mu) \leq \int_{\mathcal{B}} \exp (-\beta \mathrm{F}(\cdot, \mu)) d \mu^{\otimes N} \\
& \quad \leq \sum_{n=\overline{\mathrm{n}}-\varepsilon}^{\overline{\mathrm{n}}+\varepsilon} \frac{N!}{n!(N-n)!} \int_{\mathcal{B}} \exp \left(-\beta \mathrm{G}_{\mathbb{R}^{\mathrm{d}}}^{\mathrm{inn}}\left(\cdot, Q_{1}\right)\right) d \mu^{\otimes n} \int_{\mathcal{B}} \exp \left(-\beta \mathrm{G}_{\mathbb{R}^{\mathrm{d}}}^{\text {out }}\left(\cdot, \mathbb{R}^{\mathrm{d}} \backslash Q_{1}\right)\right) d \mu^{\otimes(N-n)},
\end{aligned}
\]
where for the second line we subdivided the event over the possible values of \(n\) and applied Lemma 7.17.

We now apply the results of Corollary 8.5 with \(L=r\) to \(Q_{1}\) and \(\mathbb{R}^{\mathbf{d}} \backslash Q_{1}\), combined with Remark 8.4. For that we check that (8.3.19) is satisfied since \(r \geq \rho_{\beta}\), and obtain
\[
\begin{aligned}
\mathrm{K}_{\beta}(\mu) \leq & 2 \mathrm{~K}_{\beta}\left(\mu, Q_{1}\right) \mathrm{K}_{\beta}\left(\mu, \mathbb{R}^{\mathrm{d}} \backslash Q_{1}\right) \sum_{n=\overline{\mathrm{n}}-\varepsilon}^{\overline{\mathrm{n}}+\varepsilon} \frac{N!N^{-N}}{\overline{\mathrm{n}}!(N-\overline{\mathrm{n}})!} \overline{\mathrm{n}}^{\overline{\mathrm{n}}}(N-\overline{\mathrm{n}})^{N-\overline{\mathrm{n}}} \\
& \quad \times \exp \left(C \beta\left(R^{\mathrm{d}-1} r \chi(\beta) M+\varepsilon\right)-\log \min (1, \beta)+\frac{M^{2} \chi(\beta)^{2} R^{\mathrm{d}-1}}{r}\right) .
\end{aligned}
\]
Next, using Stirling's formula we have
\[
\frac{N!N^{-N} \overline{\mathrm{n}}^{\overline{\mathrm{n}}}(N-\overline{\mathrm{n}})^{N-\overline{\mathrm{n}}}}{\overline{\mathrm{n}}!(N-\overline{\mathrm{n}})!} \leq C \sqrt{\frac{N}{2 \pi \overline{\mathrm{n}}(N-\overline{\mathrm{n}})}} \leq C
\]
and we deduce
\[
\begin{aligned}
\mathrm{K}_{\beta}(\mu) \leq \log \mathrm{K}_{\beta}( & \left.\mu, Q_{1}\right)+\log \mathrm{K}_{\beta}\left(\mu, \mathbb{R}^{\mathrm{d}} \backslash Q_{1}\right) \\
& \quad+C+\log \varepsilon+C \beta\left(M R^{\mathrm{d}-1} r \chi(\beta)+\varepsilon\right)-\log \min (1, \beta)+\frac{M^{2} \chi(\beta)^{2} R^{\mathrm{d}-1}}{r} .
\end{aligned}
\]
Since
\[
r \geq \rho_{\beta} \geq \max \left(1, \chi(\beta)^{\frac{1}{2}} \beta^{-\frac{1}{2}}\right) \geq 1
\]
we have \(\frac{\chi(\beta)}{r} \leq \beta r\) so we may absorb the last term into \(\beta M R^{\mathrm{d}-1} r \chi(\beta)\). Also, since \(r \geq \rho_{\beta} \geq 1\) and \(\chi(\beta) \geq 1\), by definition of \(\varepsilon\) we may absorb \(\varepsilon\) into \(M R^{\mathrm{d}-1} r \chi(\beta)\). Since \(R \geq \rho_{\beta} \geq \sqrt{\chi(\beta)}\), we have \(\varepsilon=M R^{\mathrm{d}-1} \sqrt{\chi(\beta) \rho_{\beta}} \leq C R^{\mathrm{d}}\), so inserting the definition of \(r\), we have obtained
\[
\begin{aligned}
\log \mathrm{K}_{\beta}(\mu) & \leq \log \mathrm{K}_{\beta}\left(\mu, Q_{1}\right)+\log \mathrm{K}_{\beta}\left(\mu, U \backslash Q_{1}\right) \\
& +C\left(\log R-\log \min (1, \beta)+\beta R^{\mathrm{d}-1} \rho_{\beta} \chi(\beta)+\beta^{1-\frac{1}{\mathrm{~d}}} \chi(\beta)^{1-\frac{1}{\mathrm{~d}}} R^{\mathrm{d}-1}\left(\log \frac{R}{\rho_{\beta}}\right)^{\frac{1}{\mathrm{~d}}}\right) .
\end{aligned}
\]
Finally, since \(R \geq \rho_{\beta} \geq C \chi(\beta)^{\frac{1}{2}} \beta^{-\frac{1}{2}}\) we have that, for every \(R \geq \rho_{\beta}\),
\[
\log R \leq C \beta \chi(\beta) \rho_{\beta} R^{\mathrm{d}-1},
\]
and in view of (5.2.27) we also have \(-\log \min (1, \beta) \leq C \beta R^{\mathrm{d}-1} \rho_{\beta} \chi(\beta)\), which allows us to absorb the \(\log R\) and \(\log \beta\) terms into the others.

We may now iterate this by bounding \(\log \mathrm{K}_{\beta}\left(\mu, \mathbb{R}^{\mathrm{d}} \backslash \cup_{i=1}^{j} Q_{i}\right)\) in the same way thanks to the local laws up to the boundary of Theorem 8.3. This yields (8.4.9).

The proof of (8.4.10) is analogous, using that the local laws hold up to the boundary for \(\mathbb{Q}_{\beta}(\mu, U)\). \(\square\)

Fixing \(\mu\) to be the constant 1 and restricting to \(R\) such that \(R^{\mathrm{d}}\) is an integer, we can then assert that \(-\frac{\log \mathrm{K}_{\beta}\left(1, \square_{R}\right)}{\beta R^{\mathrm{d}}}\) has a finite limit as \(R \rightarrow \infty\), which we denote \(f_{\mathrm{d}}(\beta)\). Moreover, the convergence is at speed \(R^{-1}\). This is the analogue with temperature of Theorem 8.1(1).

Theorem 8.3 (Free energy expansion, Neumann jellium case). Assume \(\mathrm{d} \geq 1\) and \(\mathrm{s}=\) \(\mathrm{d}-2\). There exists a function \(f_{\mathrm{d}}:(0, \infty) \rightarrow \mathbb{R}\) and a constant \(C>0\) depending only on d such that
\[
-C \leq f_{\mathrm{d}}(\beta) \leq C \chi(\beta)
\]
\[
f_{\mathrm{d}} \text { is locally Lipschitz in }(0, \infty) \text { with }\left|f_{\mathrm{d}}^{\prime}(\beta)\right| \leq \frac{C \chi(\beta)}{\beta},
\]
and such that if \(R^{\mathrm{d}}\) is an integer we have
\[
\left|-\frac{\log \mathrm{K}_{\beta}\left(1, \square_{R}\right)}{\beta R^{\mathrm{d}}}-f_{\mathrm{d}}(\beta)\right| \leq C\left(\chi(\beta) \frac{\rho_{\beta}}{R}+\frac{\beta^{-\frac{1}{\mathrm{~d}}} \chi(\beta)^{1-\frac{1}{\mathrm{~d}}}}{R} \log ^{\frac{1}{\mathrm{~d}}} \frac{R}{\rho_{\beta}}\right)
\]
where \(\rho_{\beta}\) is as in (8.0.2).
Note that in dimension 1 an explicit formula for \(f_{\mathrm{d}}(\beta)\) in terms of the first eigenvalue of a Fröbenius operator was provided in [Kun74]. In particular, that formula implies that \(f_{\mathrm{d}}(\beta)\) is analytic in \(\beta\) and thus the one-dimensional jellium has no phase transitions. We will use this fact for the proof of the CLT in Chapter 10.

By scaling, if instead \(\mu=m\) a constant, we obtain that letting \(Q^{\prime}=m^{\frac{1}{\mathrm{~d}}} Q\) is a hyperrectangle,
\[
\mathrm{F}\left(X_{N}, m, Q\right)= \begin{cases}m^{\frac{\mathrm{s}}{\mathrm{~d}}} \mathrm{~F}\left(m^{\frac{1}{\mathrm{~d}}} X_{N}, 1, Q^{\prime}\right) & \text { if } \mathrm{s} \neq 0, \\ \mathrm{~F}\left(m^{\frac{1}{\mathrm{~d}}} X_{N}, 1, Q^{\prime}\right)-\frac{m|Q|}{2 \mathrm{~d}} \log m & \text { if } \mathrm{s}=0 .\end{cases}
\]
Thus, we have that
\[
\mathrm{K}_{\beta}(m, Q)=m^{-m|Q|} \mathrm{K}_{\beta m^{\mathrm{s} / \mathrm{d}}}\left(1, Q^{\prime}\right) \exp \left(\frac{\beta}{2 \mathrm{~d}}|Q| m \log m \mathbf{1}_{\mathrm{s}=0}\right),
\]
and we deduce from (8.4.17) that
\[
\lim _{R \rightarrow \infty}-\frac{\log \mathrm{K}_{\beta}\left(m, \square_{R}\right)}{\beta R^{\mathrm{d}}}=m^{1+\frac{\mathrm{s}}{\mathrm{~d}}} f_{\mathrm{d}}\left(\beta m^{\frac{\mathrm{s}}{\mathrm{~d}}}\right)+\left(\frac{1}{\beta}-\frac{1}{2 \mathrm{~d}} \mathbf{1}_{\mathrm{s}=0}\right) m \log m .
\]

This then allows to deduce the free energy for a general \(\mu\) by using the almost additivity after splitting the support of \(\mu\) into hypercubes small enough that \(\mu\) is almost constant in each.

Proof of Theorem 8.3. Let us first start by treating the case of a cube \(\square_{R}\) with \(R^{\mathrm{d}}\) integer. In view of (7.1.17) and Stirling's formula, we have
\[
\frac{1}{\beta} \log \mathrm{~K}_{\beta}\left(1, \square_{2 R}\right) \geq O\left(\frac{\log N}{\beta}\right)+\frac{2^{\mathrm{d}}}{\beta} \log \mathrm{~K}_{\beta}\left(1, \square_{R}\right) .
\]
Thus, denoting \(\phi(R)=\frac{\log \mathrm{K}_{\beta}\left(1, \square_{R}\right)}{\beta R^{\mathrm{d}}}\), this means that
\[
\phi(2 R) \geq \phi(R)+O\left(\frac{\log R}{\beta R^{\mathrm{d}}}\right)
\]
and summing these relations we have
\[
\phi(\infty) \geq \phi(R)+O\left(\sum_{k=1}^{\infty} \frac{\log R}{\beta 2^{k} R^{\mathrm{d}}}\right),
\]
that is,
\[
\phi(R) \leq \phi(\infty)+O\left(\frac{\log R}{\beta R^{\mathrm{d}}}\right) .
\]
On the other hand, in view of (8.4.10), we have
\[
\mathrm{K}_{\beta}\left(1, \square_{2 R}\right) \leq 2^{\mathrm{d}} \log \mathrm{~K}_{\beta}\left(1, \square_{R}\right)+C \beta R^{\mathrm{d}}\left(\frac{\chi(\beta)}{R}\left(\rho_{\beta}+\beta^{-\frac{1}{\mathrm{~d}}} \chi(\beta)^{-\frac{1}{\mathrm{~d}}} \log ^{\frac{1}{\mathrm{~d}}} \frac{R}{\rho_{\beta}}\right)\right),
\]
that is,
\[
\phi(2 R) \leq \phi(R)+C\left(\frac{\chi(\beta)}{R}\left(\rho_{\beta}+\beta^{-\frac{1}{\mathrm{~d}}} \chi(\beta)^{-\frac{1}{\mathrm{~d}}} \log ^{\frac{1}{\mathrm{~d}}} \frac{R}{\rho_{\beta}}\right)\right) .
\]
Summing these relations, we conclude just as above that
\[
\phi(\infty) \leq \phi(R)+O\left(\frac{\chi(\beta)}{R}\left(\rho_{\beta}+\beta^{-\frac{1}{\mathrm{~d}}} \chi(\beta)^{-\frac{1}{\mathrm{~d}}} \log ^{\frac{1}{\mathrm{~d}}} \frac{R}{\rho_{\beta}}\right)\right) .
\]
Denoting by \(-f_{\mathrm{d}}(\beta)\) the value \(\phi(\infty)\) and recalling (8.4.14), we have the desired bound by combining (8.4.19) and (8.4.21).

In view of (5.2.3) and (5.2.38) applied with \(\mu=1\) and \(U=\square_{R}\), we also have \(-C \chi(\beta) \leq\) \(\phi(R) \leq C\) with \(C\) independent of \(\beta\), which implies that \(-C \leq f_{\mathrm{d}}(\beta) \leq C \chi(\beta)\).

To check that \(f_{\mathrm{d}}\) is locally Lipschitz, let us observe that
\[
\begin{aligned}
\log \frac{\mathrm{K}_{\beta+\delta}\left(1, \square_{R}\right)}{\mathrm{K}_{\beta}\left(1, \square_{R}\right)} & =\log \mathbb{E}_{\mathbb{Q}_{\beta}\left(1, \square_{R}\right)}\left(\exp \left(-\delta \mathrm{F}\left(\cdot, 1, \square_{R}\right)\right)\right) \\
& \leq \frac{2|\delta|}{\beta} \log \mathbb{E}_{\mathbb{Q}_{\beta}\left(1, \square_{R}\right)}\left(\exp \left(\frac{1}{2} \beta \mathrm{~F}\left(\cdot, 1, \square_{R}\right)\right)\right) \\
& \leq C|\delta| \chi(\beta) R^{\mathrm{d}},
\end{aligned}
\]
using Hölder's inequality and (8.3.3). Dividing by \(\beta R^{\mathrm{d}}\) and sending \(R \rightarrow \infty\) yields (8.4.16). \(\square\)

\section*{CHAPTER 9}

\section*{The transport method and free energy expansions}

In this chapter, we return to the normal scale, we continue to specialize in the Coulomb case, and wish to analyze fluctuations of linear statistics i.e. quantities of the form
\[
\operatorname{Fluct}_{\mu}(\xi):=\sum_{i=1}^{N} \xi\left(x_{i}\right)-N \int_{\mathbb{R}^{d}} \xi d \mu,
\]
for \(\xi\) a regular enough function, and where \(\mu\) is the reference measure, typically the equilibrium or thermal equilibrium measure, satisfying (4.1.1). We recall that a first, nonoptimal, bound on fluctuations was given in (5.2.64). We will now see how to obtain a finer bound.

The starting point is to reexpress the Laplace transform (or moment generating function) of \(\operatorname{Fluct}_{\mu}(\xi)\). This approach was pioneered by Johansson [Joh98]. Indeed, to show that a random variable is often bounded, it suffices to show that its Laplace transform is. To show that a random variable converges to a Gaussian, it suffices to show that its Laplace transform converges to that of a Gaussian.

By definition of the Gibbs measure (1.1.5), letting \(V_{t}:=V+t \xi\), we have
\[
\begin{aligned}
& \mathbb{E}_{\mathbb{P}_{N, \beta}}\left(e^{-\beta t N^{1-\frac{\mathrm{s}}{\mathrm{~d}}} \sum_{i=1}^{N} \xi\left(x_{i}\right)}\right) \\
& =\frac{1}{Z_{N, \beta}(V)} \int \exp \left(-\beta N^{-\frac{\mathrm{s}}{\mathrm{~d}}}\left(\frac{1}{2} \sum_{i \neq j} \mathrm{~g}\left(x_{i}-x_{j}\right)+N \sum_{i=1}^{N}(V+t \xi)\left(x_{i}\right)\right)\right)=\frac{Z_{N, \beta}\left(V_{t}\right)}{Z_{N, \beta}(V)},
\end{aligned}
\]
thus, understanding fluctuations via the Laplace transform leads to understanding ratios of partition functions. To do so, we may first use the splitting with respect to the equilibrium measure or the thermal equilibrium measure, as in (5.1.7) or (5.1.14), and we are thus led to comparing reduced partition functions \(\mathrm{K}_{N, \beta}\). This brings us to the question of estimating the change in reduced partition function, or in free energy, under a perturbation of the external potential \(V\), or equivalently under a perturbation of the reference measure.

The evaluation of the ratio of partition functions will be done in two different ways:
(i) the first way is to view the perturbed measure as the push-forward of the reference measure by a transport map. For that we introduce a transport method, which allows to evaluate the change in partition function when making a perturbation of the equilibrium measure.
(ii) the second way is to estimate the partition function for general equilibrium measures by using the almost additivity of Chapter 8, partitioning the domain into small cubes in which the equilibrium measure is almost constant, and using (i) to estimate the error made in each cube.
Comparing the two ways of estimating the partition function then allows to deduce an improved estimate.

In this chapter, we start with introducing the transport method, which allows to evaluate the change in partition function and other quantities under the variation induced by a
transport, which we call a "transport calculus". The quantities from Chapter 6 will naturally appear in the form
\[
\frac{d}{d t} \log \mathrm{~K}_{N, \beta}\left(\mu_{t}\right)=-\beta N^{-\frac{\mathrm{s}}{\mathrm{~d}}} \mathbb{E}_{\mathbb{Q}_{N, \beta}\left(\mu_{t}\right)}\left(\mathrm{A}_{1}\left(X_{N}, \mu_{t}, \psi_{t}\right)\right)
\]
where \(\mu_{t}\) is the transport of \(\mu_{0}\) along the flow of \(\psi_{t}\). The term \(\mathrm{A}_{1}\), which is defined in (6.1.3) involves a singular kernel, except in very special cases in \(\mathrm{d}=1\) such as log gases that we will discuss below, and the commutator estimate of Theorem 6.1 will play a major role in estimating it. This part is not restricted to the Coulomb case, but works in the Riesz case as well.

We will then show how to deduce free energy expansions for general (nonhomogeneous) equilibrium measures, taking advantage of the almost additivity of the energy. This is where we restrict to the Coulomb case.

In the next chapter, we will leverage on the two expansions of the free energy to study fluctuations and obtain a central limit theorem (CLT) in one and two dimensions.

The transport method to obtain the CLT was pioneered in [LS18]. It has also been used in [BLS18] for the one-dimensional log case, [Leb21] for the sine- \(\beta\) process, in [LZ21] to obtain a local CLT for the two-dimensional Coulomb gas, and in [LLZ24] to analyze the maximum of the log-gas potential. Finding the appropriate transport map is equivalent to the inversion of the "master operator" in work on one-dimensional log gases such as [BG13,BG24]. The transport method and the terms \(\mathrm{A}_{1}\) that appear via it are also a substitute for the Dyson-Schwinger equations in these contexts.

We present here the method with an improved version over the more recent presentation of [Ser20a], including adding the treatment of the Coulomb \(\mathrm{d}=1\) case.

\subsection*{9.1. Transport calculus}

We recall the definition of general reduced Gibbs measures (5.1.13).
We wish to understand, with the help of the quantities of (6.1.3) in Chapter 6, the variations of energy, free energy and other quantities along a transport, which we call a transport calculus. For that we will exploit the Eulerian/Lagrangian correspondence.

Definition 9.1 (Push-forward of a measure). If \(X\) and \(Y\) are measurable spaces, and \(\mu\) a measure on \(X, \Phi\) a measurable map from \(X\) to \(Y\), the push forward of \(\mu\) by \(\Phi\) is defined as the measure on \(Y\) such that \(\Phi \# \mu(A)=\mu\left(\Phi^{-1}(A)\right)\) for any set measurable set \(A\) in \(Y\). In particular, if \(f\) is a measurable function on \(Y\), we have
\[
\int_{Y} f(y) d(\Phi \# \mu)(y)=\int_{X} f(\Phi(x)) d \mu(x)
\]

Let \(\psi_{t}: \mathbb{R}^{\mathrm{d}} \rightarrow \mathbb{R}^{\mathrm{d}}\) be a Lipschitz vector field depending continuously on a "time" parameter \(t \in[0,1]\). Let us define the flow \(\Phi_{t}: \mathbb{R}^{\mathrm{d}} \rightarrow \mathbb{R}^{\mathrm{d}}\) to be the solution to
\[
\left\{\begin{array}{l}
\frac{d \Phi_{t}}{d t}(x)=\psi_{t}\left(\Phi_{t}(x)\right) \\
\Phi_{0}(x)=x
\end{array}\right.
\]
This flow is well-defined for \(t \in[0,1]\) by standard ODE theory. Moreover, it is standard and easy to check that if \(\mu\) is a probability density then the push-forward
\[
\mu_{t}:=\Phi_{t} \# \mu
\]
solves
\[
\partial_{t} \mu_{t}+\operatorname{div}\left(\psi_{t} \mu_{t}\right)=0 .
\]
Indeed, let \(\varphi\) be a test-function, by definition of the push-forward and by (9.1.2), we have
\[
\int \varphi \partial_{t} \mu_{t}=\partial_{t} \int \varphi d \mu_{t}=\partial_{t} \int \varphi\left(\Phi_{t}(x)\right) d \mu(x)=\int \nabla \varphi\left(\Phi_{t}(x)\right) \cdot \psi_{t}\left(\Phi_{t}(x)\right) d \mu(x)=\int \nabla \varphi \cdot \psi_{t} d \mu_{t} .
\]
This is the Eulerian formulation, as opposed to the Lagrangian formulation (9.1.2) which follows "particles trajectories."

The next proposition provides the main results of differentiation of energy and free energy along a transport in terms of the quantities of Chapter 6. We recall the notation \(\mathrm{A}_{n}\) from (6.1.2), in particular that
\[
\begin{aligned}
\left.\frac{d^{n}}{d t^{n}}\right|_{t=0} \mathrm{~F}_{N}\left((I+t v)^{\oplus N}\right. & \left.\left(X_{N}\right),(I+t v)_{\#} \mu\right)=\mathrm{A}_{n}\left(X_{N}, \mu, v\right) \\
& =\frac{1}{2} \int_{\left(\mathbb{R}^{d}\right)^{2} \backslash \triangle} \nabla^{\otimes n} \mathrm{~g}(x-y):(v(x)-v(y))^{\otimes n} d\left(\sum_{i=1}^{N} \delta_{x_{i}}-N \mu\right)^{\otimes 2}(x, y),
\end{aligned}
\]
and \(\mathrm{K}_{N, \beta}\) and \(\mathbb{Q}_{N, \beta}\) from (5.1.12), (5.1.13). We will also make use of the Hölder semi-norms as in (4.0.1)
\[
|\varphi|_{C^{\alpha}}=\sup _{x, y} \frac{|\varphi(x)-\varphi(y)|}{|x-y|^{\alpha}} .
\]

Proposition 9.2 (Transport calculus). Let \(\mu\) be a probability density on \(\mathbb{R}^{\mathrm{d}}\) satisfying (4.1.1). Let \(\psi_{t}, t \in[0,1]\), be a Lipschitz vector field, and \(\Phi_{t}\) solve (9.1.2), and let \(\mu_{t}\) be as in (9.1.3). Let us abuse notation by also denoting \(\Phi_{t}\left(X_{N}\right)=\left(\Phi_{t}\left(x_{1}\right), \ldots, \Phi_{t}\left(x_{N}\right)\right)\) for any \(X_{N} \in\left(\mathbb{R}^{\mathrm{d}}\right)^{N}\). For any \(t \in[0,1]\), we have
\[
\begin{aligned}
& \frac{d}{d t} \mathrm{~F}_{N}\left(\Phi_{t}\left(X_{N}\right), \Phi_{t} \# \mu\right)=\mathrm{A}_{1}\left(\Phi_{t}\left(X_{N}\right), \mu_{t}, \psi_{t}\right), \\
& \frac{d}{d t} \mathrm{~A}_{1}\left(\Phi_{t}\left(X_{N}\right), \mu_{t}, \psi_{t}\right)=\mathrm{A}_{2}\left(\Phi_{t}\left(X_{N}\right), \mu_{t}, \psi_{t}\right),
\end{aligned}
\]
or more generally, for any \(n \geq 0\),
\[
\left.\frac{d^{n}}{d t^{n}} \mathrm{~F}_{N}\left(\Phi_{t}\left(X_{N}\right), \Phi_{t} \# \mu\right)=\mathrm{A}_{n}\left(\Phi_{t}\left(X_{N}\right), \mu_{t}, \psi_{t}\right)\right) .
\]
Moreover,
\[
\frac{d}{d t} \log \mathrm{~K}_{N, \beta}\left(\mu_{t}\right)=-\beta N^{-\frac{\mathrm{s}}{\mathrm{~d}}} \mathbb{E}_{\mathbb{Q}_{N, \beta}\left(\mu_{t}\right)}\left(\mathrm{A}_{1}\left(X_{N}, \mu_{t}, \psi_{t}\right)\right) .
\]
Letting \(G\left(X_{N}, t\right)\) be a general function of \(X_{N}\) and \(t\), we have
\[
\begin{aligned}
\frac{d}{d t} \mathbb{E}_{\mathbb{Q}_{N, \beta}\left(\mu_{t}\right)}\left(G\left(X_{N}, t\right)\right)= & -\beta N{ }^{\frac{\mathrm{s}}{\mathrm{~d}}} \operatorname{Cov}_{\mathbb{Q}_{N, \beta}\left(\mu_{t}\right)}\left[G\left(X_{N}, t\right), A_{1}\left(X_{N}, \mu_{t}, \psi_{t}\right)\right] \\
& +\mathbb{E}_{\mathbb{Q}_{N, \beta}\left(\mu_{t}\right)}\left(\nabla_{X_{N}} G\left(X_{N}, t\right) \cdot\left(\psi_{t}\right)^{\otimes N}+\partial_{t} G\left(X_{N}, t\right)\right),
\end{aligned}
\]
where Cov denotes the covariance.

As an example of application, combining (9.1.9) and (9.1.8), we may find that
\[
\begin{aligned}
& \frac{d^{2}}{d t^{2}} \log \mathrm{~K}_{N, \beta}\left(\mu_{t}\right) \\
& \quad=\left(\beta N^{-\frac{\mathrm{s}}{\mathrm{~d}}}\right)^{2} \operatorname{Var}_{\mathbb{Q}_{N, \beta}\left(\mu_{t}\right)}\left(\mathrm{A}_{1}\left(X_{N}, \mu_{t}, \psi_{t}\right)\right)-\beta N^{-\frac{\mathrm{s}}{\mathrm{~d}}} \mathbb{E}_{\mathbb{Q}_{N, \beta}\left(\mu_{t}\right)}\left(\mathrm{A}_{2}\left(X_{N}, \mu_{t}, \psi_{t}\right)\right),
\end{aligned}
\]
where Var denotes the variance.
Here, the fact that we have reduced (thanks to the use of the thermal equilibrium measure) to partition functions expressed relative to \(\mu^{\otimes N}\) and not the Lebesgue measure, is very convenient for the proof, see in particular the crucial computation (9.1.13) below.

Proof. By semi-group property of the flow \(\Phi_{t}\), we have
\[
\Phi_{t+h}(x)=\left(I+h \psi_{t}\right)\left(\Phi_{t}(x)\right)+o(h), \quad \text { as } h \rightarrow 0,
\]
and also
\[
\mu_{t+h}=\left(I+h \psi_{t}\right) \# \mu_{t}+o(h), \quad \text { as } h \rightarrow 0 .
\]
Thus by definition (6.1.2), we find that (9.1.5) holds. The proof of (9.1.6) and (9.1.7) is analogous.

Let \(\phi_{h}\) be a diffeomorphism from \(\mathbb{R}^{d}\) to \(\mathbb{R}^{d}\) (extended into one from \(\left(\mathbb{R}^{d}\right)^{N}\) to itself). By (5.1.12) and the change of variables \(y=\phi_{h}(x)\) (or by definition of the push-forward) we have
\[
\begin{aligned}
\frac{\mathrm{K}_{N, \beta}\left(\phi_{h} \# \mu\right)}{\mathrm{K}_{N, \beta}(\mu)} & =\frac{1}{\mathrm{~K}_{N, \beta}(\mu)} \int_{\left(\mathbb{R}^{\mathrm{d}}\right)^{N}} \exp \left(-\beta N^{-\frac{\mathrm{s}}{\mathrm{~d}}} \mathrm{~F}_{N}\left(X_{N}, \phi_{h} \# \mu\right)\right) d\left(\phi_{h} \# \mu\right)^{\otimes N}\left(X_{N}\right) \\
& =\frac{1}{\mathrm{~K}_{N, \beta}(\mu)} \int_{\left(\mathbb{R}^{\mathrm{d}}\right)^{N}} \exp \left(-\beta N^{-\frac{\mathrm{s}}{\mathrm{~d}}} \mathrm{~F}_{N}\left(\phi_{h}\left(X_{N}\right), \phi_{h} \# \mu\right)\right) d \mu^{\otimes N}\left(X_{N}\right) \\
& =\mathbb{E}_{\mathbb{Q}_{N, \beta}(\mu)}\left(\exp \left(-\beta N^{-\frac{\mathrm{s}}{\mathrm{~d}}}\left(\mathrm{~F}_{N}\left(\phi_{h}\left(X_{N}\right), \phi_{h} \# \mu\right)-\mathrm{F}_{N}\left(X_{N}, \mu\right)\right)\right)\right)
\end{aligned}
\]
Applying to \(\mu=\mu_{t}\) and \(\phi_{h}=\left(I+h \psi_{t}\right)\), letting \(h \rightarrow 0\), since (9.1.12) holds we obtain in view of (9.1.5) the relation (9.1.8).

Let us now turn to (9.1.9). We have
\[
\begin{aligned}
\frac{d}{d t} \mathbb{E}_{\mathbb{Q}_{N, \beta}\left(\mu_{t}\right)}\left(G\left(X_{N}, t\right)\right)= & -\frac{1}{\mathrm{~K}_{N, \beta}\left(\mu_{t}\right)^{2}} \frac{d}{d t} \mathrm{~K}_{N, \beta}\left(\mu_{t}\right) \int_{\left(\mathbb{R}^{\mathrm{d}}\right)^{N}} e^{-\beta N^{-\frac{\mathrm{s}}{\mathrm{~d}} \mathrm{~F}_{N}\left(X_{N}, \mu_{t}\right)}} G\left(X_{N}, t\right) d \mu_{t}^{\otimes N}\left(X_{N}\right) \\
& +\frac{1}{\mathrm{~K}_{N, \beta}\left(\mu_{t}\right)} \frac{d}{d t} \int_{\left(\mathbb{R}^{\mathrm{d}}\right)^{N}} e^{-\beta N^{-\frac{\mathrm{s}}{\mathrm{~d}} \mathrm{~F}_{N}\left(X_{N}, \mu_{t}\right)}} G\left(X_{N}, t\right) d \mu_{t}^{\otimes N}\left(X_{N}\right)
\end{aligned}
\]
The first term in the right-hand side is equal to
\[
\left(-\frac{d}{d t} \log \mathrm{~K}_{N, \beta}\left(\mu_{t}\right)\right) \mathbb{E}_{\mathbb{Q}_{N, \beta}\left(\mu_{t}\right)}\left(G\left(X_{N}, t\right)\right)
\]
for which we insert (9.1.8) to find it is equal to
\[
\beta N^{-\frac{\mathrm{s}}{\mathrm{~d}}} \mathbb{E}_{\mathbb{Q}_{N, \beta}\left(\mu_{t}\right)}\left(\mathrm{A}_{1}\left(X_{N}, \mu_{t}, \psi_{t}\right)\right) \mathbb{E}_{\mathbb{Q}_{N, \beta}\left(\mu_{t}\right)}\left(G\left(X_{N}, t\right)\right) .
\]
By a change of variables as above, the second term in (9.1.14) is equal to
\[
\left.\frac{1}{\mathrm{~K}_{N, \beta}\left(\mu_{t}\right)} \frac{d}{d h}\right|_{h=0} \int_{\left(\mathbb{R}^{\mathrm{d}}\right)^{N}} e^{-\beta N^{-\frac{\mathrm{s}}{\mathrm{~d}}} \mathrm{~F}_{N}\left(\phi_{h}\left(X_{N}\right), \phi_{h} \# \mu_{t}\right)} G\left(\phi_{h}\left(X_{N}\right), t+h\right) d \mu_{t}^{\otimes N}\left(X_{N}\right)
\]
and in view of (9.1.5), this is
\[
\mathbb{E}_{\mathbb{Q}_{N, \beta}\left(\mu_{t}\right)}\left(-\beta N^{-\frac{\mathrm{s}}{\mathrm{~d}}} \mathrm{~A}_{1}\left(X_{N}, \mu_{t}, \psi_{t}\right) G\left(X_{N}, t\right)\right)+\mathbb{E}_{\mathbb{Q}_{N, \beta}\left(\mu_{t}\right)}\left(\nabla_{X_{N}} G\left(X_{N}, t\right) \cdot\left(\psi_{t}\right)^{\otimes N}+\partial_{t} G\right) .
\]
Combining all these relations, we find (9.1.9). \(\square\)

Remark 9.3 (The case of \(\beta\)-ensembles). In the particular case of one-dimensional log gases \(\mathrm{d}=1, \mathrm{~s}=0\), we have
\[
\mathrm{A}_{1}\left(X_{N}, \mu, \psi\right)=\iint_{\mathbb{R} \times \mathbb{R} \backslash \triangle} \frac{\psi(x)-\psi(y)}{x-y} d\left(\sum_{i=1}^{N} \delta_{x_{i}}-N \mu\right)(x) d\left(\sum_{i=1}^{N} \delta_{x_{i}}-N \mu\right)(y)
\]
and the kernel involved in the integration \(\frac{\psi(x)-\psi(y)}{x-y}\), is regular if \(\psi\) is regular enough, contrarily to all other cases with \(\mathrm{s} \geq 0\) for which it is always singular. Moreover, one may rewrite the above as
\[
\mathrm{A}_{1}\left(X_{N}, \mu, \psi\right)=\iint_{\mathbb{R} \times \mathbb{R}} \frac{\psi(x)-\psi(y)}{x-y} d\left(\sum_{i=1}^{N} \delta_{x_{i}}-N \mu\right)(x) d\left(\sum_{i=1}^{N} \delta_{x_{i}}-N \mu\right)(y)-\sum_{i=1}^{N} \psi^{\prime}\left(x_{i}\right)
\]
and the double integral on the right-hand side can be seen as a bilinear statistics with respect to the regular test function \(\frac{\psi(x)-\psi(y)}{x-y}\). As we will see for instance in (10.1.4), fluctuations can themselves be reexpressed via ratio of partition functions, and fluctuations for regular functions are (in this case) of order 1 with respect to \(N\). Thus, integrating (9.1.8), after finding the appropriate transport field \(\psi_{t}{ }^{1}\) we can deduce that
\[
\begin{aligned}
\log \mathrm{K}_{N, \beta}\left(\mu_{1}\right)-\log \mathrm{K}_{N, \beta}\left(\mu_{0}\right)=\beta \int_{0}^{1} \mathbb{E}_{\mathbb{Q}_{N, \beta}\left(\mu_{t}\right)} & \left(\sum_{i=1}^{N} \psi_{t}^{\prime}\left(x_{i}\right)\right) d t+O(1) \\
& =\beta N \int_{0}^{1} \int_{\mathbb{R}} \psi_{t}^{\prime}(x) d \mu_{t}(x) d t+O(1)
\end{aligned}
\]
which already gives the correct leading order to the free energy difference. In addition, since free energy differences encode fluctuations (again, via (10.1.4) or variants), the form of the leading order term allows to deduce the leading order (of order 1) of the expectation and variance of fluctuations of regular linear statistics. By a Fourier trick which changes double fluctuations into single fluctuation, one can then plug back this estimate for fluctuations into (9.1.15) to obtain the next order in the expansion of \(\mathrm{A}_{1}\), i.e. an expansion to \(o(1)\), hence an expansion to \(o(1)\) of (9.1.16), which in turns provides the order \(1 / N\) term in the expansion of fluctuations. This can be iterated to arbitrary order, providing expansions to all powers of \(1 / N\) of both free energy and fluctuations, provided \(\psi\) (hence in fact \(V\) ) has enough derivatives. This is described in more detail in [BLS18, Appendix A] and is a reinterpretation of what is accomplished in the "topological recursion" of [BG13].

With this result at hand, we can take advantage of the commutator estimate of Theorem 6.1 which, in view of (6.1.3), states that \({ }^{2}\)
\[
\left|\mathrm{A}_{1}\left(X_{N}, \mu, \psi\right)\right| \leq C\|\nabla \psi\|_{L^{\infty}}\left(\mathrm{F}_{N}\left(X_{N}, \mu\right)+\left(\frac{N \log N}{2 \mathrm{~d}}\right) \mathbf{1}_{\mathrm{s}=0}+C N^{1+\frac{\mathrm{s}}{\mathrm{~d}}}\right)
\]

\footnotetext{
\({ }^{1}\) which is equivalent to inverting a "master operator" as alluded to above.
\({ }^{2}\) We note that \(\lambda\) in that theorem and its proof can simply be replaced by \(N^{-1 / \mathrm{d}}\)
}
with \(C\) depending only on d,s and \(\|\mu\|_{L^{\infty}}\). In view of Proposition 9.2 this allows to bound the variation of the energy (or free energy) along a transport by the energy itself. Moreover, since the commutator estimate can be localized, we can combine this with the local laws to obtain localized bounds.

Here is an example of use where we deduce a control on the variation of energy along a transport via an ODE argument.

Corollary 9.4. Assume \(\mu\) is a bounded probability density satisfying (4.1.1). Let \(\psi_{t}, t \in[0,1]\) be a Lipschitz vector field, and \(\Phi_{t}\) solve (9.1.2), and \(\mu_{t}\) be as in (9.1.3). Let \(C_{0}\) be chosen large enough in view of (4.5.5) so that
\[
\Xi(t):=\mathrm{F}_{N}^{\Omega}\left(\Phi_{t}\left(X_{N}\right), \mu_{t}\right)+\left(\frac{\# I_{N}}{4} \log N\right) \mathbf{1}_{\mathrm{d}=2}+C_{0} \# I_{\Omega} N^{\frac{\mathrm{s}}{\mathrm{~d}}} \geq 0 .
\]
Assume that \(\Omega\) contains a \(2 N^{-1 / \mathrm{d}}\)-neighborhood of the support of \(\psi_{t}\) and that \(\Phi_{t}\) maps \(\Omega\) to itself for every \(t \in[0, \tau]\). Then we have
\[
\forall t \in[0, \tau], \quad \Xi(t) \leq \exp \left(C \int_{0}^{t}\left|\psi_{s}\right|_{C^{1}} d s\right) \Xi(0),
\]
where \(C\) depends only on \(\mathrm{s}, \mathrm{d}\).
Proof. First we note that \(\Phi_{t}\) coincides with the identity map outside \(\Omega\) and that \(\mu_{t}\) defined by (9.1.3) coincides with \(\mu\) outside \(\Omega\), for each \(t \in[0, \tau]\). Examining the definition of \(\mathrm{F}_{N}^{\Omega}\) in (4.5.2) and comparing to (4.2.2) (the equality case with \(\eta_{i}=\mathrm{r}_{i}\) ), and using the fact that \(\Phi_{t}=I\) in \(\Omega^{c}\), we deduce that
\[
\Xi^{\prime}(t)=\frac{d}{d t} \mathrm{~F}_{N}\left(\Phi_{t}\left(X_{N}\right), \mu_{t}\right) .
\]
In view of (9.1.5) we thus obtain
\[
\Xi^{\prime}(t)=\mathrm{A}_{1}\left(\Phi_{t}\left(X_{N}\right), \mu_{t}, \psi_{t}\right)
\]
and combining with (9.1.17), we deduce
\[
\Xi^{\prime}(t) \leq C\left|\psi_{t}\right|_{C^{1}} \Xi(t),
\]
with \(C>0\) depending only of d and s, after making \(C_{0}\) larger if necessary. Applying Gronwall's lemma to the function \(\Xi\), we deduce the result. \(\square\)

We finish with stating the adaptation of the transport calculus when working instead with the standard equilibrium measure and the definitions (5.1.5), (5.1.6). The main difference is that a Jacobian term appears.

Lemma 9.5 (Transport calculus, usual equilibrium measure). Let \(\mu\) be a probability density satisfying (4.1.1). Let \(\psi_{t}, t \in[0,1]\) be a Lipschitz vector field, and \(\Phi_{t}\) solve (9.1.2), and \(\mu_{t}\) be as in (9.1.3). Let \(\zeta_{t}: \mathbb{R}^{\mathrm{d}} \rightarrow \mathbb{R}\) be space-time Lipschitz. We have, for any \(t \in[0,1]\),
\[
\begin{array}{r}
\frac{d}{d t} \log \tilde{\mathrm{~K}}_{N, \beta}\left(\mu_{t}, \zeta_{t}\right)=\mathbb{E}_{\mathbb{Q}_{N, \beta}\left(\mu_{t}, \zeta_{t}\right)}\left(-\beta N^{-\frac{\mathrm{s}}{\mathrm{~d}}}\left(\mathrm{~A}_{1}\left(X_{N}, \mu_{t}, \psi_{t}\right)+N \sum_{i=1}^{N} \partial_{t} \zeta_{t}\left(x_{i}\right)+\nabla \zeta_{t} \cdot \psi_{t}\left(x_{i}\right)\right)\right. \\
\left.+\sum_{i=1}^{N} \operatorname{div} \psi_{t}\left(x_{i}\right)\right) .
\end{array}
\]

Proof. Let \(\phi_{h}\) be a diffeomorphism from \(\mathbb{R}^{\mathrm{d}}\) to \(\mathbb{R}^{\mathrm{d}}\) (extended into one from \(\left(\mathbb{R}^{\mathrm{d}}\right)^{N}\) to itself) with nonnegative Jacobian. By the change of variables \(y_{i}=\phi_{h}\left(x_{i}\right)\), we have
\[
\begin{aligned}
& \frac{\tilde{\mathrm{K}}_{N, \beta}\left(\phi_{h} \# \mu_{t}, \zeta_{t+h}\right)}{\tilde{\mathrm{K}}_{N, \beta}\left(\mu_{t}, \zeta_{t}\right)} \\
& =\frac{1}{\tilde{\mathrm{~K}}_{N, \beta}\left(\mu_{t}, \zeta_{t}\right)} \int_{\left(\mathbb{R}^{\mathrm{d}}\right)^{N}} e^{-\beta N^{-\frac{\mathrm{s}}{\mathrm{~d}}}\left(\mathrm{~F}_{N}\left(\phi_{h}\left(X_{N}\right), \phi_{h} \# \mu_{t}\right)+N \sum_{i=1}^{N} \zeta_{t+h}\left(\phi_{h}\left(x_{i}\right)\right)\right)} \operatorname{det} D \phi_{h}\left(X_{N}\right) d X_{N} \\
& =\mathbb{E}_{\mathbb{Q}_{N, \beta}\left(\mu_{t}, \zeta_{t}\right)}\left(e^{-\beta N^{-\frac{\mathrm{s}}{\mathrm{~d}}}\left(\mathrm{~F}_{N}\left(\phi_{h}\left(X_{N}\right), \phi_{h} \# \mu_{t}\right)-\mathrm{F}_{N}\left(X_{N}, \mu_{t}\right)+N \sum_{i=1}^{N} \zeta_{t+h}\left(\phi_{h}\left(x_{i}\right)\right)-\zeta_{t}\left(x_{i}\right)\right)+\sum_{i=1}^{N} \log \operatorname{det} D \phi_{h}\left(x_{i}\right)}\right) .
\end{aligned}
\]
Applying to \(\phi_{h}=I+h \psi_{t}\), letting \(h \rightarrow 0\) and using (9.1.5) we deduce (9.1.20). \(\square\)

\subsection*{9.2. Application: Lipschitzness of the free energy}

Let start by defining a blown-down version of the Neumann partition function of (7.1.13). Let \(U\) be an open subset of \(\mathbb{R}^{\mathrm{d}}\) with piecewise \(C^{1}\) boundary. Let \(\mu\) be a nonnegative density with \(N \int_{U} \mu=\overline{\mathrm{n}}\), an integer. Following (5.2.8) we let
\[
\mathrm{F}_{N}\left(X_{N}, \mu, U\right):=N^{\frac{\mathrm{s}}{\mathrm{~d}}} \mathrm{~F}\left(X_{N}^{\prime}, \mu^{\prime}, U^{\prime}\right)-\left(\frac{\overline{\mathrm{n}}}{2 \mathrm{~d}} \log N\right) \mathbf{1}_{\mathrm{s}=0}
\]
with F as in (7.1.22) and ( \(X_{N}^{\prime}, \mu^{\prime}, U^{\prime}\) ) the blown-up quantities \(X_{N}^{\prime}=N^{1 / \mathrm{d}} X_{N}, \mu^{\prime}(x)=\) \(\mu\left(x N^{-1 / \mathrm{d}}\right)\) and \(U^{\prime}=N^{1 / \mathrm{d}} U\). We then let
\[
\mathrm{K}_{N, \beta}(\mu, U):=\int_{U^{N}} \exp \left(-\beta N^{-\frac{\mathrm{s}}{\mathrm{~d}}} \mathrm{~F}_{N}\left(X_{N}, \mu, U\right)\right) d \mu^{\otimes N}\left(X_{N}\right),
\]
and note that it coincides with (5.1.12) when \(U=\mathbb{R}^{\mathrm{d}}\) so that \(\mathrm{K}_{N, \beta}(\mu)=\mathrm{K}_{N, \beta}\left(\mu, \mathbb{R}^{\mathrm{d}}\right)\). We also denote
\[
\bar{d}_{0}:=C N^{-\frac{1}{\mathrm{~d}}} \max \left(\left(\frac{N^{\frac{1}{\mathrm{~d}}}}{\max \left(1, \beta^{-\frac{1}{2}} \chi(\beta)^{\frac{1}{2}}\right)}\right)^{-\frac{2}{3}} N^{\frac{1}{\mathrm{~d}}}, N^{\frac{1}{\mathrm{~d}+2}}\right)
\]
the blown-down of the distance \(d_{0}\) of (8.3.2).
In Theorem 8.3, we proved the convergence of the Neumann partition function for growing cubes in the case where the background measure \(\mu\) is constant. In order to understand the free energy for nonhomogeneous background, we want to proceed by approximation, reducing to the case of a constant one after showing that \(\log \mathrm{K}_{N, \beta}(Q, \mu)\) varies little if \(\mu\) varies little.

The method consists in using an explicit transport \(\psi_{t}\) that transports \(\mu_{0}\) into \(\mu_{1}\) as in (9.1.3) and using the transport calculus. We start by an elementary lemma that allows us to work with linear interpolants within this framework.

Lemma 9.6. Let \(\mu_{0}\) and \(\mu_{1}\) be two probability densities on \(\mathbb{R}^{\mathrm{d}}\) and let \(\mu_{s}=(1-s) \mu_{0}+s \mu_{1}\) be their linear interpolant. Assume that for \(s \in[0,1], \psi_{s}\) is a Lipschitz vector field on \(\mathbb{R}^{\mathrm{d}}\), depending continuously on \(s\), and satisfying
\[
-\operatorname{div}\left(\psi_{s} \mu_{s}\right)=\mu_{1}-\mu_{0} .
\]
Then defining \(\Phi_{s}\) as in (9.1.2), we have that \(\mu_{s}=\Phi_{s} \# \mu_{0}\).

Proof. Let \(\bar{\mu}_{s}=\Phi_{s} \# \mu_{0}\) as defined in (9.1.3). The argument consists in showing that by uniqueness, we must have \(\mu_{s}=\bar{\mu}_{s}\). As seen in (9.1.4), \(\bar{\mu}_{s}\) solves
\[
\partial_{s} \bar{\mu}_{s}+\operatorname{div}\left(\psi_{s} \bar{\mu}_{s}\right)=0 .
\]
On the other hand, \(\mu_{s}\) solves
\[
\partial_{s} \mu_{s}=\mu_{1}-\mu_{0}=-\operatorname{div}\left(\psi_{s} \mu_{s}\right) .
\]
So \(\mu_{s}\) and \(\bar{\mu}_{s}\) solve the same linear continuity equation. Since \(\psi_{s}\) is Lipschitz, this equation enjoys uniqueness (for instance take \(u_{s}=\mu_{s}-\bar{\mu}_{s}\) and check that \(\frac{d}{d s} \int u_{s}(x) \varphi\left(\Phi_{s}(x)\right) d x=0\) for all test functions \(\varphi\) ), hence \(\bar{\mu}_{s}=\mu_{s}\), as desired. \(\square\)

We use this to evaluate the change in \(\log \mathrm{K}_{N, \beta}\left(\mathbb{R}^{\mathrm{d}}, \mu\right)\) when \(\mu\) varies only in a hyperrectangle \(Q_{\ell}\). The change is controlled by the energy via the commutator estimate, which is then combined with the local laws to control the energy when on mesoscales. For that reason, we restrict to the Coulomb case and place the same assumptions as for the local laws.

Proposition 9.7 (Variation of free energy - global case). Assume \(\mathrm{d} \geq 1\) and \(\mathrm{s}=\mathrm{d}-2\). Assume \(C \geq \ell \geq \rho_{\beta} N^{-1 / \mathrm{d}}\). Let \(\mu_{0}, \mu_{1}\) be two nonnegative Lipschitz densities bounded above and below by positive constants in a set \(\Lambda\). If \(\mathrm{s} \leq 0\), assume in addition that (5.2.28), (5.2.29) and (5.2.37) hold for \(\mu_{0}\) and \(\mu_{1}\). Let \(Q_{\ell}\) be a hyperrectangle of sidelengths in \([\ell, 2 \ell]\) included in \(\Lambda\). If \(\ell \ll 1\) as \(N \rightarrow \infty\), assume also that \(\operatorname{dist}\left(Q_{\ell}, \partial \Lambda\right) \geq \bar{d}_{0}\) as in (9.2.2).

Assume that
\[
\mu_{1}-\mu_{0}=-\Delta \xi
\]
for some \(C^{3}\) function \(\xi\), and that \(Q_{\ell}\) contains a \(2 N^{-1 / \mathrm{d}}\)-neighborhood of the support of \(\xi\).
Then
\[
\left|\log \mathrm{K}_{N, \beta}\left(\mu_{1}, \mathbb{R}^{\mathrm{d}}\right)-\log \mathrm{K}_{N, \beta}\left(\mu_{0}, \mathbb{R}^{\mathrm{d}}\right)\right| \leq C \beta \chi(\beta) N \ell^{\mathrm{d}}\left(\left(\left|\mu_{0}\right|_{C^{1}}+|\xi|_{C^{3}}\right)|\xi|_{C^{1}}+|\xi|_{C^{2}}\right) .
\]
where \(C\) depends only on d and the upper and lower bounds for \(\mu_{0}\) and \(\mu_{1}\) and the constants in the assumptions.

Proof. Consider the linear interpolant \(\mu_{s}=(1-s) \mu_{0}+s \mu_{1}\), and
\[
\psi_{s}:=\frac{\nabla \xi}{\mu_{s}} .
\]
By definition, \(\psi_{s}\) is Lipschitz, and \(Q_{\ell}\) contains a \(2 N^{-1 / \mathrm{d}}\)-neighborhood of its support, and \(\psi_{s}\) solves (9.2.3). We can estimate
\[
\left|\psi_{s}\right|_{C^{1}} \leq C\left(\left\|\frac{1}{\mu_{s}}\right\|_{L^{\infty}}^{2}\left|\mu_{s}\right|_{C^{1}}|\xi|_{C^{1}}+\left\|\frac{1}{\mu_{s}}\right\|_{L^{\infty}}|\xi|_{C^{2}}\right) \leq C\left(\left(\left|\mu_{0}\right|_{C^{1}}+|\xi|_{C^{3}}\right)|\xi|_{C^{1}}+|\xi|_{C^{2}}\right)
\]
where \(C\) depends on d and the upper and lower bounds for \(\mu_{0}\) and \(\mu_{1}\). By combining Lemma 9.6 and (9.1.8) in Proposition 9.2, we obtain
\[
\frac{d}{d s} \log \mathrm{~K}_{N, \beta}\left(\mathbb{R}^{\mathrm{d}}, \mu_{s}\right)=\mathbb{E}_{\mathbb{Q}_{N, \beta}\left(\mu_{s}\right)}\left(-\beta N^{-\frac{\mathrm{s}}{\mathrm{~d}}} \mathrm{~A}_{1}\left(X_{N}, \mu_{s}, \psi_{s}\right)\right) .
\]

Inserting the commutator estimate of Theorem 6.1, we obtain
\[
\begin{aligned}
& \left|\frac{d}{d s} \log \mathrm{~K}_{N, \beta}\left(\mathbb{R}^{\mathrm{d}}, \mu_{s}\right)\right| \\
& \quad \leq C\left|\psi_{s}\right|_{C^{1}} \mathbb{E}_{\mathbb{Q}_{N, \beta}\left(\mu_{s}\right)}\left(-\beta N^{-\frac{\mathrm{s}}{\mathrm{~d}}}\left(\mathrm{~F}_{N}^{Q_{\ell}}\left(X_{N}, \mu_{s}\right)+\left(\frac{\# I_{Q_{\ell}} \log N}{2 \mathrm{~d}}\right) \mathbf{1}_{\mathrm{s}=0}+C \# I_{Q_{\ell}} N^{\frac{\mathrm{s}}{\mathrm{~d}}}\right)\right) .
\end{aligned}
\]
Inserting (9.2.5), the rescaling formula as in (5.2.8) and using the local laws (8.3.3) which hold in \(Q_{\ell}\) (if \(\ell\) is not small they hold automatically by (5.2.62)), we deduce that
\[
\left|\frac{d}{d s} \log \mathrm{~K}_{N, \beta}\left(\mathbb{R}^{\mathrm{d}}, \mu_{s}\right)\right| \leq C \beta \chi(\beta) N \ell^{\mathrm{d}}\left(\left(\left|\mu_{0}\right|_{C^{1}}+|\xi|_{C^{3}}\right)|\xi|_{C^{1}}+|\xi|_{C^{2}}\right) .
\]
Integrating between 0 and 1 gives the result. \(\square\)

