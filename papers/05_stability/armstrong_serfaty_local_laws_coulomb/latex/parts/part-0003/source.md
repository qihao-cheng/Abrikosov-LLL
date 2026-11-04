To prove the claim, in view of (B.10) we may write
\[
C \int_{Q_{R+2} \backslash Q_{R+1}}\left|\nabla u_{\widetilde{\mathrm{r}}}\right|^{2} \geq C R^{1-\mathrm{d}}\left(|n-\mathrm{n}|-C\left(1+\|\mu\|_{L^{\infty}}\right) R^{\mathrm{d}-1}\right)^{2} \geq c R^{1-\mathrm{d}}|\mathrm{n}-n|^{2}
\]
if \(K\) is chosen large enough (depending on d and \(\Lambda\) ), where \(c>0\) is a constant depending only on \(\mathrm{d}, m\) and \(\Lambda\). In view of (3.3) we have
\[
\mathrm{F}^{Q_{R+3}}\left(X_{\bar{N}}, U\right)-\mathrm{F}^{Q_{R}}\left(X_{\bar{N}}, U\right) \geq \mathrm{F}^{Q_{R+3} \backslash Q_{R}}\left(X_{\bar{N}}, U\right) .
\]
By (B.8), we may write that
\[
C \mathrm{~F}^{Q_{R+3} \backslash Q_{R}}\left(X_{\bar{N}}, U\right) \geq \int_{Q_{R+3} \backslash Q_{R}}\left|\nabla u_{\widetilde{\mathbf{r}}}\right|^{2}-C \mathcal{N}_{Q_{R+3}}
\]
where \(u_{\widetilde{\mathrm{r}}}\) is computed with respect to \(Q_{R+3} \backslash Q_{R}\). But by definition \(\int_{Q_{R+3} \backslash Q_{R}}\left|\nabla u_{\widetilde{\mathbf{r}}}\right|^{2}\) is larger than \(\int_{Q_{R+2} \backslash Q_{R-1}}\left|\nabla u_{\widetilde{\mathbf{r}}}\right|^{2}\) with this time \(\widetilde{\widetilde{\mathrm{r}}}\) computed with respect to \(U\), which is bounded below by (5.10). Inserting into (5.11) we thus conclude (5.7).
Step 2: the good event. We next consider the terms for which \(|\mathrm{n}-n| \leq K R^{\mathrm{d}-\frac{1}{2}}\). For those, we may apply Proposition 4.5 (at least if \(R>C\) with \(C\) made large enough). We need to assume (4.26). In view of (4.30) we may thus write
\[
\begin{aligned}
& \sum_{|n-\mathrm{n}| \leq K R^{\mathrm{d}-\frac{1}{2}}} \mathbb{E}_{\mathrm{Q}(U)}\left(\exp \left(\frac{\beta}{2}\left(\mathrm{~F}^{Q_{R-2 \widetilde{\ell}}(\cdot, U)+C_{0} n}\right)\right) 1_{\mathcal{A}_{n}}\right) \\
& \quad \leq \sum_{n=\mathrm{n}-K R^{\mathrm{d}-\frac{1}{2}}}^{\mathrm{n}+K R^{\mathrm{d}-\frac{1}{2}}} \exp \left(\beta\left(\frac{\mathcal{C}}{4} \chi(\beta) R^{\mathrm{d}}+|n-\mathrm{n}|+C_{0} n\right)\right) \frac{\mathrm{K}^{\frac{\beta}{2}}\left(Q_{R}\right)}{\mathrm{K}^{\beta}\left(Q_{R}\right)}+\gamma_{n} \exp \left(\frac{\beta}{2} C_{0} n\right) .
\end{aligned}
\]
Recalling the choice of \(K\) as \(C \sqrt{\mathcal{C} \chi(\beta)}\) and using that \(\mathrm{n}=\mu\left(Q_{R}\right) \leq \Lambda R^{\mathrm{d}}\), we have that if \(|n-\mathrm{n}| \leq K R^{\mathrm{d}-\frac{1}{2}}\), then if \(R \geq \mathcal{C} \chi(\beta)\), we have \(K R^{\mathrm{d}-\frac{1}{2}} \leq C R^{\mathrm{d}}\) and \(n \leq C R^{\mathrm{d}}\), with \(C\) depending only on \(\mathrm{d}, m, \Lambda\).

Using (4.29), and the fact that, by (3.10) and (3.13),
\[
\log \left(\frac{\mathrm{K}^{\beta / 2}\left(Q_{R}\right)}{\mathrm{K}^{\beta}\left(Q_{R}\right)}\right) \leq C \beta \chi(\beta) R^{\mathrm{d}}+C R^{\mathrm{d}-1} \min \left(1, \beta^{\frac{1}{\mathrm{~d}-2}}\right),
\]
we deduce that, for every \(R \geq \mathcal{C} \chi(\beta)\),
\[
\begin{aligned}
& \sum_{n=\mathrm{n}-K R^{\mathrm{d}-1 / 2}}^{\mathrm{n}+K R^{\mathrm{d}-1 / 2}} \mathbb{E}_{\mathrm{Q}(U)}\left(\exp \left(\frac{\beta}{2}\left(\mathrm{~F}^{\left.Q_{R-2 \widetilde{\ell}}(\cdot, U)+C_{0} n\right)}\right) \mathbf{1}_{\mathcal{A}_{n}}\right)\right. \\
& \leq 2 R^{\mathrm{d}} \exp \left(\beta\left(\frac{3 \mathcal{C}}{8} \chi(\beta) R^{\mathrm{d}}+C_{0} C R^{\mathrm{d}}\right)\right) \exp \left(C \beta \chi(\beta) R^{\mathrm{d}}+C \min \left(\beta^{\frac{1}{\mathrm{~d}-2}}, 1\right) R^{\mathrm{d}-1}\right) \\
& \quad+\exp \left(\beta C_{0} C R^{\mathrm{d}}-\mathcal{C} \beta \chi(\beta) R^{\mathrm{d}}\right) .
\end{aligned}
\]
Making \(\mathcal{C}\) larger if necessary (compared to the constants \(C_{0}, C\) appearing here) we deduce
\[
\begin{aligned}
& \sum_{n=\mathrm{n}-K R^{\mathrm{d}-1}}^{\mathrm{n}+} \mathbb{E}_{\mathrm{Q}(U)}^{\mathrm{d}-1}\left(\exp \left(\frac{\beta}{2}\left(\mathrm{~F}^{\left.Q_{R-2 \widetilde{\ell}}(\cdot, U)+C_{0} n\right)}\right) \mathbf{1}_{\mathcal{A}_{n}}\right)\right. \\
& \quad \leq \exp \left(\beta \frac{\mathcal{C}}{2} \chi(\beta) R^{\mathrm{d}}+C \min \left(\beta^{\frac{1}{\mathrm{~d}-2}}, 1\right) R^{\mathrm{d}-1}+C \log R\right) .
\end{aligned}
\]
The term in \(\min \left(\beta^{\frac{1}{\mathrm{~d}-2}}, 1\right) R^{\mathrm{d}-1}\) can be absorbed into \(\beta \chi(\beta) R^{\mathrm{d}}\) if we assume in addition that \(R \geq C \beta^{\frac{1}{\mathrm{~d}-2}-1}\) (for dimension \(\mathrm{d} \geq 3\) ), this condition itself is implied by \(R>C \beta^{-\frac{1}{2}}\) if \(\mathrm{d}=3,4\). The logarithmic term can then also be absorbed using (5.2).
Step 3: Conclusion. Combining (5.9) and (5.13), we conclude that (5.6) holds and this finishes the proof. \(\square\)

Corollary 5.2. Assume the hypotheses of Proposition 5.1 for \(\square_{R}(x)\) with \(R \geq \rho_{\beta}\) as in (5.2) and let \(B\) be a ball such that \(2 B \subseteq \square_{R}(x)\). There exists \(C>0\) depending only on \(\mathrm{d}, m\) and \(\Lambda\) such that
\[
\log \mathbb{E}_{\mathrm{Q}(U)}\left(\exp \left(\frac{\beta}{C} R^{2(1-\mathrm{d})} \rho_{\beta}^{\mathrm{d}-1}\left(\int_{\square_{R}} \sum_{i=1}^{\bar{N}} \delta_{x_{i}}-d \mu\right)^{2}\right)\right) \leq C \beta \chi(\beta) \rho_{\beta}^{\mathrm{d}},
\]
and letting
\[
D:=\int_{B}\left(\sum_{i=1}^{N} \delta_{x_{i}}-d \mu\right)
\]
we have
\[
\log \mathbb{E}_{\mathrm{Q}(U)}\left(\exp \left(\frac{\beta}{C} \frac{D^{2}}{R^{\mathrm{d}-2}} \min \left(1, \frac{|D|}{R^{\mathrm{d}}}\right)\right)\right) \leq C \beta \chi(\beta) R^{\mathrm{d}} .
\]
Proof. We may suppose \(x=0\). First, we observe that by choice of \(C_{0}\) and (B.8) we have for any \(R \geq \rho_{\beta}\)
\[
\log \mathbb{E}_{\mathrm{Q}(U)}\left(\exp \left(\frac{1}{2 C} \beta \int_{\square_{R}}\left|\nabla u_{\widetilde{\mathrm{r}}}\right|^{2}\right)\right) \leq C \beta \chi(\beta) R^{\mathrm{d}}
\]
where \(\widetilde{\widetilde{r}}\) is computed with respect to \(\partial \square_{R}\). We next may use either first (B.9)-(B.10) or second (B.11)-(B.12) to deduce from this a control of the discrepancy.

In the first way we cover \(\square_{R+2} \backslash \square_{R-2}\) by at most \(O\left(\left(R / \rho_{\beta}\right)^{\mathrm{d}-1}\right)\) cubes \(Q_{k}\) of size \(\rho_{\beta}\). Applying (5.16) for the cubes \(Q_{k}\) and using the generalized Hölder inequality
\[
\mathbb{E}\left(f_{1} \ldots f_{k}\right) \leq \prod_{i=1}^{k} \mathbb{E}\left(f_{i}^{k}\right)^{\frac{1}{k}},
\]
which can be proved by induction, we find
\[
\log \mathbb{E}_{Q(U)}\left(\exp \left(C^{-1} \beta\left(\frac{R}{\rho_{\beta}}\right)^{1-\mathrm{d}} \int_{\square_{R+\rho_{\beta}} \backslash \square_{R-\rho_{\beta}}}\left|\nabla u_{\widetilde{\mathrm{r}}}\right|^{2}\right)\right) \leq C \beta \chi(\beta) \rho_{\beta}^{\mathrm{d}},
\]
for some constants \(C\) depending only on \(\mathrm{d}, m\) and \(\Lambda\). In view of (B.9)-(B.10), we then bound
\[
\left|\int_{\square_{R}} \sum_{i=1}^{N} \delta_{x_{i}}-d \mu\right|^{2} \leq C\|\mu\|_{L^{\infty}}^{2} R^{2(\mathrm{~d}-1)}+C R^{\mathrm{d}-1} \int_{\square_{R+1} \backslash \square_{R-1}}\left|\nabla u_{\widetilde{\mathrm{r}}}\right|^{2} .
\]
Inserting into (5.18), we find (5.14).
In the second way, we simply bound \(\int_{B_{2 R}}\left|\nabla u_{\widetilde{r}}\right|^{2}\) using (5.16). Inserting into (B.11)-(B.12) directly yields (5.15). \(\square\)
5.1. Conclusion: proof of Theorem 1. We apply Proposition 5.1 in \(U=\mathbb{R}^{\mathrm{d}}\), since (5.1) is then automatically satisfied, it yields that for any \(\square_{R}(x)\) satisfying (1.16), the estimate (5.4) holds. Then (1.18) and (1.19) follow from Corollary 5.2. The bound (1.20) follows from the combination of (5.4) and (B.15) applied in \(\mathbb{R}^{d}\). Finally, (1.21) is a consequence of (B.7) and (5.4) applied with \(R=\rho_{\beta}\).

Remark 5.3. We note that similarly, all the results of Theorem 1 hold for the Neumann Gibbs measure \(\mathrm{Q}(U)\) of (2.34) for any \(U\) and they can also be proven to hold for the Dirichlet Gibbs measure \(\mathrm{P}_{N}(U)\) of (2.35) away from the boundary.
5.2. Proof of Corollary 1.1. Let us recall the setup for point processes, following [LS1]. We denote by \(\mathcal{X}(A)\) the set of local finite point configurations on \(A \subseteq \mathbb{R}^{\mathrm{d}}\) or equivalently the set of non-negative, purely atomic Radon measures on A giving an integer mass to singletons. We use \(\mathcal{C}\) for denoting a point configuration and we will write \(\mathcal{C}\) for \(\sum_{p \in \mathcal{C}} \delta_{p}\) and \(|\mathcal{C}|(A)\) for the number of points of the configuration in \(A\). We endow \(\mathcal{X}\left(\mathbb{R}^{\mathrm{d}}\right)\) with the topology induced by the topology of weak convergence of Radon measure (also known as vague convergence or convergence against compactly supported continuous functions), and we define the following distance on \(\mathcal{X}\) :
\[
d_{\mathcal{X}}\left(\mathcal{C}, \mathcal{C}^{\prime}\right)=\sum_{k=1}^{\infty} \frac{1}{2^{k}} \frac{\sup \left\{\int_{\square_{k}} f d\left(\mathcal{C}-\mathcal{C}^{\prime}\right),\|\nabla f\|_{L^{\infty}\left(\mathbb{R}^{\mathrm{d}}\right)} \leq 1\right\}}{|\mathcal{C}|\left(\square_{k}\right)+\left|\mathcal{C}^{\prime}\right|\left(\square_{k}\right)} .
\]
The subsets \(\mathcal{X}(A)\) inherit the induced topology and distance. As seen in [LS1, Lemma 2.1], the space \(\mathcal{X}(A)\) is then a Polish space.

Now let \(\beta\) be fixed and let \(x\) be a point as in the statement of the corollary. Let \(P_{N}\) denote the the push-forward of \(\mathbb{P}_{N, \beta}\) under the map from \(\left(\mathbb{R}^{\mathrm{d}}\right)^{N}\) to \(\mathcal{X}\left(\mathbb{R}^{\mathrm{d}}\right)\) given be
\[
\left(x_{1}, \ldots, x_{N}\right) \mapsto \sum_{i=1}^{N} \delta_{x_{i}-x} .
\]

We wish to show that \(P_{N}\) is tight. Indeed, since \(\mathcal{X}(A)\) is Polish, Prokhorov's theorem will then imply the existence of a convergent subsequence for the topology on \(\mathcal{X}(A)\). Let now \(\mathcal{N}_{k}\) denote the map \(\mathcal{C} \mapsto|\mathcal{C}|\left(\square_{k}\right)\), i.e. \(\mathcal{N}_{k}(\mathcal{C})\) gives the number of points of \(X\) in \(\square_{k}\). By (1.19), we have that for any \(k\), if \(M\) is large enough,
\[
\mathbb{P}_{N, \beta}\left(\mathcal{N}_{k}\left(\left\{x_{1}-x, \ldots, x_{N}-x\right\}\right) \geq M k^{\mathrm{d}}\right) \leq \exp \left(-C_{\beta} M^{2} k^{\mathrm{d}+2}\right)
\]
or in other words, by definition of \(P_{N}\),
\[
P_{N}\left(\mathcal{N}_{k}(\mathcal{C}) \geq M R^{\mathrm{d}}\right) \leq \exp \left(-C_{\beta} M^{2} k^{\mathrm{d}+2}\right) .
\]
It follows that letting \(K_{M}=\cap_{k=1}^{\infty}\left\{\mathcal{C}, \mathcal{N}_{k}(\mathcal{C}) \leq M R^{\mathrm{d}}\right\}\),
\[
P_{N}\left(K_{M}\right) \geq 1-\frac{1}{M},
\]
hence to conclude that \(P_{N}\) is tight, it suffices to justify that \(K_{M}\) is compact in \(\mathcal{X}\left(\mathbb{R}^{\mathrm{d}}\right)\). Let \(\left(\mathcal{C}_{n}\right)_{n}\) be a sequence of point configurations in \(K_{M}\). By definition \(\left|\mathcal{C}_{n}\right|\left(\square_{k}\right)\) is bounded uniformly by some \(p_{k}\) independent of \(n\) for each \(k\), hence by compactness of \(\square_{k}^{p_{k}}\), we may find a subsequence such that \(\mathcal{C}_{n}\) converges in \(\mathcal{X}\left(\square_{1}\right)\), and by diagonal extraction we may find a subsequence of \(n\) such that \(\mathcal{C}_{n}\) converges in \(\mathcal{X}\left(\square_{k}\right)\) for each \(k\). By definition of the distance (5.19), this implies that (after extraction) \(\mathcal{C}_{n}\) converges in \(\mathcal{X}\left(\mathbb{R}^{\mathrm{d}}\right)\). This proves that \(K_{M}\) is compact and finishes the proof of convergence of \(P_{N}\) up to extraction.

The fact that the points are simple under the limiting process is a consequence of (1.21). The finiteness of the moments of all order then follows in view of the bound of all moments of the number of points, provided by (1.19).

\section*{6. Leveraging on the local laws: free energy estimates}
6.1. An almost additivity result. We next prove a general subadditivity result that makes use of the local laws. Comparing it with the a priori superadditivity result of (3.8) gives additivity up to an error.

Proposition 6.1. Assume that \(0<m \leq \mu \leq \Lambda\) in \(\Sigma\). Assume \(\widehat{U}\) is a subset of \(\Sigma\) at distance \(d \geq d_{0}\) from \(\partial \Sigma\) with \(d_{0}\) as in (5.3), and is a disjoint union of \(p\) hyperrectangles \(Q_{i}\) belonging to \(\mathcal{Q}_{R}\), with \(R \geq \rho_{\beta}\) satisfying
\[
R \geq \rho_{\beta}+\left(\frac{1}{\beta \chi(\beta)} \log \frac{R^{\mathrm{d}-1}}{\rho_{\beta}^{\mathrm{d}-1}}\right)^{\frac{1}{\mathrm{~d}}}
\]
and in addition, if \(\mathrm{d} \geq 4\),
\[
R \geq \max \left(\beta^{\frac{1}{\mathrm{~d}-2}-1}, 1\right) N^{\frac{1}{\mathrm{~d}}} d^{-1} .
\]
Then there exists \(C\), depending only on \(\mathrm{d}, m\) and \(\Lambda\), such that
\[
\begin{aligned}
& \left|\log \mathrm{K}\left(\mathbb{R}^{\mathrm{d}}\right)-\left(\log \mathrm{K}\left(\mathbb{R}^{\mathrm{d}} \backslash \widehat{U}\right)+\sum_{i=1}^{p} \log \mathrm{~K}\left(Q_{i}\right)\right)\right| \\
& \quad \leq C p\left(\beta R^{\mathrm{d}-1} \rho_{\beta} \chi(\beta)+\beta^{1-\frac{1}{\mathrm{~d}}} \chi(\beta)^{1-\frac{1}{\mathrm{~d}}}\left(\log \frac{R}{\rho_{\beta}}\right)^{\frac{1}{\mathrm{~d}}} R^{\mathrm{d}-1}\right) .
\end{aligned}
\]

If \(U\) is a subset of \(\Sigma\) equal to a disjoint union of \(p\) hyperrectangles \(Q_{i}\) belonging to \(\mathcal{Q}_{R}\), with \(R \geq \rho_{\beta}\) satisfying (6.1), \(N_{i}=\mu\left(Q_{i}\right)\), then we have, with \(C\) as above,
\[
\left|\log \mathrm{K}(U)-\sum_{i=1}^{p} \log \mathrm{~K}\left(Q_{i}\right)\right| \leq C p\left(\beta R^{\mathrm{d}-1} \chi(\beta) \rho_{\beta}+\beta^{1-\frac{1}{\mathrm{~d}}} \chi(\beta)^{1-\frac{1}{\mathrm{~d}}}\left(\log \frac{R}{\rho_{\beta}}\right)^{\frac{1}{\mathrm{~d}}} R^{\mathrm{d}-1}\right) .
\]
Proof. We will only prove upper bounds for \(\log \mathrm{K}\left(\mathbb{R}^{d}\right)\) and \(\log \mathrm{K}(U)\), since the matching lower bounds are direct consequences of (3.8), Stirling's formula and the control (6.8) below.

We recall that the local laws hold down to scale \(\rho_{\beta}\) in \(U=\mathbb{R}^{\mathrm{d}}\). In particular, for any cube □ in \(\widehat{U}\) of size \(r \geq \rho_{\beta}\), we have
\[
\log \mathbb{E}_{Q\left(\mathbb{R}^{\mathrm{d}}\right)}\left(\exp \left(\frac{1}{2 C} \beta \int_{\square}\left|\nabla u_{\widetilde{\mathrm{r}}}\right|^{2}\right)\right) \leq C r^{\mathrm{d}} \beta \chi(\beta) .
\]
Let \(Q_{1}\) be the first rectangle in the list, and let us denote by \(n\) the number of points a configuration has in \(Q_{1}\) and by \(\mathrm{n}=\mu\left(Q_{1}\right)\). Let us also define
\[
\widehat{Q}_{1}:=\left\{x \in Q_{1}, \operatorname{dist}\left(x, \partial Q_{1}\right) \leq r\right\}
\]
and
\[
\mathcal{B}:=\left\{X_{N} \in\left(\mathbb{R}^{\mathrm{d}}\right)^{N}:|n-\mathrm{n}| \leq \varepsilon, \quad \sup _{x} \int_{\widehat{Q}_{1} \cap \square_{r}(x)}\left|\nabla u_{\widetilde{\mathrm{r}}}\right|^{2} \leq M \chi(\beta) r^{\mathrm{d}}\right\}
\]
where we let
\[
\varepsilon:=M\left(R^{\mathrm{d}-1} \sqrt{\chi(\beta) \rho_{\beta}}\right)
\]
and \(M>0\) is to be selected below. The first condition \(|n-\mathrm{n}| \leq \varepsilon\) in the definition of \(\mathcal{B}\) has large probability in view of (5.14). For the second condition, by a covering argument we have \(\frac{R^{\mathrm{d}-1}}{r^{\mathrm{d}-1}}\) conditions to satisfy and each of them has probability of the complement bounded by \(\exp \left(-M \beta \chi(\beta) r^{\mathrm{d}}\right)\) if \(M\) is large enough, in view of (6.5). Using a union bound we thus have
\[
\mathbf{Q}\left(\mathbb{R}^{\mathrm{d}}\right)\left[\mathcal{B}^{c}\right] \leq \frac{R^{\mathrm{d}-1}}{r^{\mathrm{d}-1}} \exp \left(-M \beta \chi(\beta) r^{\mathrm{d}}\right)
\]
and this is \(\leq \frac{1}{2}\) if
\[
\frac{R^{\mathrm{d}-1}}{r^{\mathrm{d}-1}} \exp \left(-M \beta \chi(\beta) r^{\mathrm{d}}\right) \leq \frac{1}{2}
\]
so we choose
\[
r=M \rho_{\beta}+\left(\frac{1}{\beta \chi(\beta)} \log \frac{R^{\mathrm{d}-1}}{\rho_{\beta}^{\mathrm{d}-1}}\right)^{\frac{1}{\mathrm{~d}}}
\]
which satisfies the condition if \(M\) is large enough. It follows that
\[
N^{-N} \int_{\mathcal{B}^{c}} \exp (-\beta \mathrm{F}(\cdot)) d \mu^{\otimes N}=\mathrm{Q}\left(\mathbb{R}^{\mathrm{d}}\right)\left[\mathcal{B}^{c}\right] \mathrm{K}\left(\mathbb{R}^{\mathrm{d}}\right) \leq \frac{1}{2} \mathrm{~K}\left(\mathbb{R}^{\mathrm{d}}\right) .
\]

We thus have
\[
\begin{aligned}
& \frac{N^{N}}{2} \mathrm{~K}\left(\mathbb{R}^{\mathrm{d}}\right) \leq \int_{\mathcal{B}} \exp (-\beta \mathrm{F}(\cdot)) d \mu^{\otimes N} \\
& \quad \leq \sum_{n=\mathrm{n}-\varepsilon}^{\mathrm{n}+\varepsilon} \frac{N!}{n!(N-n)!} \int_{\mathcal{B}} \exp \left(-\beta \mathrm{H}_{\mathbb{R}^{\mathrm{d}}}\left(\cdot, Q_{1}\right)\right) d \mu^{\otimes n} \int_{\mathcal{B}} \exp \left(-\beta \mathrm{H}_{\mathbb{R}^{\mathrm{d}}}\left(\cdot, \mathbb{R}^{\mathrm{d}} \backslash Q_{1}\right)\right) d \mu^{\otimes(N-n)},
\end{aligned}
\]
where for the second line we subdivided the event over the possible values of \(n\) and applied (3.2).

We now apply the results of Corollary 4.3 with \(L=r\) to \(Q_{1}\) and \(\mathbb{R}^{\mathbf{d}} \backslash Q_{1}\), combined with Remark 4.4. For that we check that (4.20) is satisfied since \(r \geq \rho_{\beta}\), and obtain
\[
\begin{aligned}
\mathrm{K}\left(\mathbb{R}^{\mathrm{d}}\right) \leq & 2 \mathrm{~K}\left(Q_{1}\right) \mathrm{K}\left(\mathbb{R}^{\mathrm{d}} \backslash Q_{1}\right) \sum_{n=\mathrm{n}-\varepsilon}^{\mathrm{n}+\varepsilon} \frac{N!N^{-N}}{n!(N-n)!} n^{n}(N-n)^{N-n} \\
& \times \exp \left(C \beta\left(R^{\mathrm{d}-1} r \chi(\beta) M+\varepsilon\right)+\frac{M^{2} \chi(\beta)^{2} R^{\mathrm{d}-1}}{r}\right) .
\end{aligned}
\]
Next, using Stirling's formula we have
\[
\frac{N!N^{-N} n^{n}(N-n)^{N-n}}{n!(N-n)!} \leq C \sqrt{\frac{N}{2 \pi n(N-n)}} \leq C
\]
and we deduce
\[
\begin{aligned}
& \log \mathrm{K}\left(\mathbb{R}^{\mathrm{d}}\right) \\
& \quad \leq \log \mathrm{K}\left(Q_{1}\right)+\log \mathrm{K}\left(\mathbb{R}^{\mathrm{d}} \backslash Q_{1}\right)+C+\log \varepsilon+\beta\left(M R^{\mathrm{d}-1} r \chi(\beta)+\varepsilon\right)+\frac{M^{2} \chi(\beta)^{2} R^{\mathrm{d}-1}}{r} .
\end{aligned}
\]
Since
\[
r \geq \rho_{\beta} \geq \max \left(1, \chi(\beta)^{\frac{1}{2}} \beta^{-\frac{1}{2}}\right) \geq 1
\]
we have \(\frac{\chi(\beta)}{r} \leq \beta r\) so we may absorb the last term. Also, since \(r \geq \rho_{\beta} \geq 1\) and \(\chi(\beta) \geq 1\), by definition of \(\varepsilon\) we may absorb \(\varepsilon\) into \(M R^{\mathrm{d}-1} r \chi(\beta)\). Since \(R \geq \rho_{\beta} \geq \sqrt{\chi(\beta)}\), we have \(R^{\mathrm{d}-1} \sqrt{\chi(\beta) \rho_{\beta}} \leq C R^{\mathrm{d}}\), so inserting the definition of \(r\), we find
\[
\begin{aligned}
& \log \mathrm{K}\left(\mathbb{R}^{\mathrm{d}}\right) \\
& \leq \log \mathrm{K}\left(Q_{1}\right)+\log \mathrm{K}\left(U \backslash Q_{1}\right)+C \log R+C \beta R^{\mathrm{d}-1} \rho_{\beta} \chi(\beta)+C \beta^{1-\frac{1}{\mathrm{~d}}} R^{\mathrm{d}-1}\left(\log \frac{R}{\rho_{\beta}}\right)^{\frac{1}{\mathrm{~d}}} \chi(\beta)^{1-\frac{1}{\mathrm{~d}}}
\end{aligned}
\]
Finally, since \(R \geq \rho_{\beta} \geq C \chi(\beta)^{\frac{1}{2}} \beta^{-\frac{1}{2}}\) we have that, for every \(R \geq \rho_{\beta}\),
\[
\log R \leq C \beta \chi(\beta) \rho_{\beta} R^{\mathrm{d}-1},
\]
which allows us to absorb the \(\log R\) term into the others.
We may now iterate this by bounding \(\log \mathrm{K}\left(\mathbb{R}^{\mathrm{d}} \backslash \cup_{i=1}^{j} Q_{i}\right)\) in the same way thanks to the local laws up to the boundary of Proposition 5.1. For this we check that for every \(j \leq p\), \(\mathbb{R}^{\mathrm{d}} \backslash \cup_{i=1}^{j} Q_{i}\) is a set satisfying the assumptions of the proposition, in particular (5.1): indeed,
\[
\mu\left(\mathbb{R}^{\mathrm{d}} \backslash \cup_{i=1}^{j} Q_{i}\right) \geq \frac{m d N^{1-\frac{1}{\mathrm{~d}}}}{C}
\]
where we recall \(d \geq d_{0}\), while
\[
\left|\partial\left(\mathbb{R}^{\mathrm{d}} \backslash \cup_{i=1}^{j} Q_{i}\right)\right| \leq C p R^{\mathrm{d}-1} \leq C \frac{N}{R^{\mathrm{d}}} R^{\mathrm{d}-1}=C \frac{N}{R}
\]
hence the condition (5.1) if (6.2) holds. This yields (6.3).
The proof of (6.4) is analogous, using that the local laws hold up to the boundary for \(\mathrm{Q}(U)\) and that for any union of hyperrectangles in \(\mathcal{Q}_{R}\) with \(R \geq \rho_{\beta}\) we have \(\min \left(1, \beta^{\frac{1}{\mathrm{~d}-2}}\right)|\partial U| \leq\) \(C \beta \mu(U)\), for some \(C>0\) depending only on \(\mathrm{d}, m, \Lambda\), hence (5.1) is also satisfied. \(\square\)
6.2. Free energy for uniform densities on hyperrectangles: proof of Theorem 2. We are now ready to compute \(\log \mathrm{K}\left(Q_{R}\right)\) when the density is constant in a rectangle \(Q_{R}\), taking advantage of the superaddivity of \(\log \mathrm{K}\) and the almost additivity provided by (6.4). We reintroduce the \(\mu\) dependence in the notation \(\mathrm{K}(U, \mu)\).

Proposition 6.2. There exists a function \(f_{\mathrm{d}}\) on \((0,+\infty]\) and a constant \(C>0\), depending only on d , such that the following hold:
\begin{itemize}
\item[-] for every \(\beta>0\),
\[
-C \leq f_{\mathrm{d}}(\beta) \leq C \chi(\beta) .
\]
\item[-] \(f_{\mathrm{d}}\) is locally Lipschitz in \((0,+\infty)\) with
\end{itemize}
\[
\left|f_{\mathrm{d}}^{\prime}(\beta)\right| \leq \frac{C \chi(\beta)}{\beta} .
\]
\begin{itemize}
\item[-] if \(Q_{R} \in \mathcal{Q}_{R}\) and \(R \geq \rho_{\beta}\) satisfies
\end{itemize}
\[
R \geq \rho_{\beta}+\left(\frac{1}{\beta \chi(\beta)} \log \frac{R^{\mathrm{d}-1}}{\rho_{\beta}^{\mathrm{d}-1}}\right)^{\frac{1}{\mathrm{~d}}},
\]
then
\[
\left|\frac{\log \mathrm{K}\left(Q_{R}, 1\right)}{\beta\left|Q_{R}\right|}+f_{\mathrm{d}}(\beta)\right| \leq C\left(\frac{\chi(\beta)}{R}\left(\rho_{\beta}+\beta^{-\frac{1}{\mathrm{~d}}} \chi(\beta)^{-\frac{1}{\mathrm{~d}}} \log ^{\frac{1}{\mathrm{~d}}} \frac{R}{\rho_{\beta}}\right)\right) .
\]

Proof. We first start by treating the case of a cube \(\square_{R}\) with \(R^{\mathrm{d}}\) integer. In view of (3.8), we have
\[
\frac{1}{\beta} \log \mathrm{~K}\left(\square_{2 R}, 1\right) \geq O\left(\frac{\log N}{\beta}\right)+\frac{2^{\mathrm{d}}}{\beta} \log \mathrm{~K}\left(\square_{R}, 1\right) .
\]
Thus, denoting \(\phi(R)=\frac{\log \mathrm{K}\left(\square_{R}, 1\right)}{\beta R^{\mathrm{d}}}\), this means that
\[
\phi(2 R) \geq \phi(R)+O\left(\frac{\log R}{\beta R^{\mathrm{d}}}\right)
\]
and summing these relations we have
\[
\phi(\infty) \geq \phi(R)+O\left(\sum_{k=1}^{\infty} \frac{\log R}{\beta 2^{k} R}\right),
\]
that is,
\[
\phi(R) \leq \phi(\infty)+O\left(\frac{\log R}{\beta R^{\mathrm{d}}}\right) .
\]

On the other hand, in view of (6.4), we have
\[
\mathrm{K}\left(\square_{2 R}, 1\right) \leq 2^{\mathrm{d}} \log \mathrm{~K}\left(\square_{R}, 1\right)+C \beta R^{\mathrm{d}}\left(\frac{\chi(\beta)}{R}\left(\rho_{\beta}+\beta^{-\frac{1}{\mathrm{~d}}} \chi(\beta)^{-\frac{1}{\mathrm{~d}}} \log ^{\frac{1}{\mathrm{~d}}} \frac{R}{\rho_{\beta}}\right)\right),
\]
that is,
\[
\phi(2 R) \leq \phi(R)+C\left(\frac{\chi(\beta)}{R}\left(\rho_{\beta}+\beta^{-\frac{1}{\mathrm{~d}}} \chi(\beta)^{-\frac{1}{\mathrm{~d}}} \log ^{\frac{1}{\mathrm{~d}}} \frac{R}{\rho_{\beta}}\right)\right) .
\]
Summing these relations, we conclude just as above that
\[
\phi(\infty) \leq \phi(R)+O\left(\frac{\chi(\beta)}{R}\left(\rho_{\beta}+\beta^{-\frac{1}{\mathrm{~d}}} \chi(\beta)^{-\frac{1}{\mathrm{~d}}} \log ^{\frac{1}{\mathrm{~d}}} \frac{R}{\rho_{\beta}}\right)\right) .
\]
Denoting by \(-f_{\mathrm{d}}(\beta)\) the value \(\phi(\infty)\) and recalling (6.8), we have the desired bounds for \(Q_{R}=\square_{R}\) by combining (6.12) and (6.14). We may then generalize to \(Q_{R} \in \mathcal{Q}_{R}\) by another application of the sub/superaddivity of (3.8) and (6.4) and the a priori bounds (3.10) and (3.13).

In view of (3.10) and (3.13) applied with \(\mu=1\) and \(U=\square_{R}\), we also have \(-C \chi(\beta) \leq\) \(\phi(R) \leq C\) with \(C\) independent of \(\beta\). This implies that \(-C \leq f_{\mathrm{d}}(\beta) \leq C \chi(\beta)\).

To prove that \(f_{\mathrm{d}}\) is locally Lipschitz, let us temporarily highlight the \(\beta\)-dependence and compute
\[
\begin{aligned}
\log \frac{\mathrm{K}^{\beta+\delta}\left(\square_{R}\right)}{\mathrm{K}^{\beta}\left(\square_{R}\right)} & =\log \mathbb{E}_{\mathrm{Q}\left(\square_{R}\right)}\left(\exp \left(-\delta \mathrm{F}\left(\cdot, \square_{R}\right)\right)\right) \\
& \leq \frac{2|\delta|}{\beta} \log \mathbb{E}_{\mathrm{Q}\left(\square_{R}\right)}\left(\exp \left(\frac{1}{2} \beta \mathrm{~F}\left(\cdot, \square_{R}\right)\right)\right) \\
& \leq C|\delta| \chi(\beta) R^{\mathrm{d}},
\end{aligned}
\]
using Hölder's inequality and (5.4). Dividing by \(\beta R^{\mathrm{d}}\) and sending \(R \rightarrow \infty\) yields (6.10). \(\square\)

The proof of Theorem 2 is now complete.
We may scale the formula (6.11) to obtain the limit for any uniform density: we have if \(Q \in \mathcal{Q}_{R}\) and \(Q^{\prime}=m^{\frac{1}{\mathrm{~d}}} Q\).
\[
\mathrm{F}\left(X_{N}, m, Q\right)= \begin{cases}m^{1-\frac{2}{\mathrm{~d}} \mathrm{~F}}\left(m^{\frac{1}{\mathrm{~d}}} X_{N}, 1, Q^{\prime}\right) & \text { if } \mathrm{d} \geq 3, \\ \mathrm{~F}\left(m^{\frac{1}{\mathrm{~d}}} X_{N}, 1, Q^{\prime}\right)-\frac{m|Q|}{4} \log m & \text { if } \mathrm{d}=2 .\end{cases}
\]
Thus, highlighting the \(\beta\) dependence, we have that
\[
\mathrm{K}^{\beta}(Q, m)=m^{-m|Q|} \mathrm{K}^{\beta m^{1-\frac{2}{\mathrm{~d}}}}\left(Q^{\prime}, 1\right) \exp \left(\frac{\beta}{4}|Q| m \log m \mathbf{1}_{\mathrm{d}=2}\right) .
\]
It follows that
\[
\frac{\log \mathrm{K}^{\beta}(Q, m)}{\beta|Q|}=m^{2-\frac{2}{\mathrm{~d}}} \frac{\log \mathrm{~K}^{\beta m^{1-\frac{2}{\mathrm{~d}}}}\left(Q^{\prime}, 1\right)}{\beta m^{1-\frac{2}{\mathrm{~d}}}\left|Q^{\prime}\right|}+\frac{1}{\beta}\left(-m \log m+\frac{\beta}{4} m \log m \mathbf{1}_{\mathrm{d}=2}\right) .
\]

Using the result (6.11), we deduce that
\[
\begin{aligned}
\frac{\log \mathrm{K}^{\beta}\left(Q_{R}, m\right)}{\beta\left|Q_{R}\right|}=- & m^{2-\frac{2}{\mathrm{~d}}} f_{\mathrm{d}}\left(\beta m^{1-\frac{2}{\mathrm{~d}}}\right)-\frac{m}{\beta} \log m+\frac{1}{4} m(\log m) \mathbf{1}_{\mathrm{d}=2} \\
& +O\left(\frac{\chi(\beta)}{R}\left(\rho_{\beta}+\beta^{-\frac{1}{\mathrm{~d}}} \chi(\beta)^{-\frac{1}{\mathrm{~d}}} \log ^{\frac{1}{\mathrm{~d}}} \frac{R}{\rho_{\beta}}\right)\right),
\end{aligned}
\]
where the implicit constant in the \(O(\cdot)\) depends only on d and \(m\).
6.3. Case of a varying \(\mu\). In [Se3] we will obtain precise expansions for the expansion of log K when \(\mu\) varies, however in preparation for Theorem 3, we give a first rougher estimate that we deduce from (6.15) combined with (6.3). For this, we will need to assume some regularity of \(\mu\).

Lemma 6.3. Assume \(\mu\left(Q_{R}\right)\) is an integer. Let \(\bar{\mu}\) be another measure with \(\bar{\mu}\left(Q_{R}\right)=\mu\left(Q_{R}\right)\) and assume that both \(\mu\) and \(\bar{\mu}\) have densities bounded below by \(m\) and above by \(\Lambda\). Then there exists \(C>0\) depending only on \(\mathrm{d}, m\) and \(\Lambda\) such that
\[
\begin{aligned}
\left|\log \frac{\mathrm{K}\left(Q_{R}, \mu\right)}{\mathrm{K}\left(Q_{R}, \bar{\mu}\right)}\right| \leq & C \beta R^{\mathrm{d}+2}\|\mu-\bar{\mu}\|_{L^{\infty}\left(Q_{R}\right)}^{2}+C\|\mu-\bar{\mu}\|_{L^{\infty}\left(Q_{R}\right)}\left(\beta \sqrt{\chi(\beta)} R^{\mathrm{d}+1}+R^{\mathrm{d}}\right) \\
& +C\|\mu\|_{C^{0, \kappa}} \sqrt{\chi(\beta)} R^{\mathrm{d}}+\frac{C}{\beta} .
\end{aligned}
\]
Proof. Let us denote \(\bar{N}=\mu\left(Q_{R}\right)\). Let \(\mathrm{Q}\left(Q_{R}\right)\) denote the Gibbs measure for the density \(\bar{\mu}\). We have
\[
\frac{\mathrm{K}\left(Q_{R}, \mu\right)}{\mathrm{K}\left(Q_{R}, \bar{\mu}\right)}=\mathbb{E}_{\mathrm{Q}\left(Q_{R}\right)}\left(\exp \left(\beta\left(\mathrm{F}\left(X_{\bar{N}}, \bar{\mu}\right)-\mathrm{F}\left(X_{\bar{N}}, \mu\right)\right)+\sum_{i=1}^{\bar{N}}(\log \mu-\log \bar{\mu})\left(x_{i}\right)\right)\right) .
\]
Then from (2.21) we have
\[
\left|\mathrm{F}\left(X_{\bar{N}}, \bar{\mu}, Q_{R}\right)-\mathrm{F}\left(X_{\bar{N}}, \mu, Q_{R}\right)\right| \leq \int_{Q_{R}}|\nabla w|^{2}+2 \int_{Q_{R}}|\nabla w|\left|\nabla u_{\widehat{\mathrm{r}}}\right|+\|\mu-\bar{\mu}\|_{L^{\infty}} \sum_{i=1}^{\bar{N}} \int\left|\mathrm{f}_{\hat{\mathrm{r}}_{i}}\right|,
\]
where \(u\) is the solution to (2.22) with \(\bar{\mu}\), and \(w\) is the mean-zero solution to
\[
\begin{cases}-\Delta w=\mu-\bar{\mu} & \text { in } Q_{R} \\ \frac{\partial w}{\partial \nu}=0 & \text { on } \partial Q_{R} .\end{cases}
\]
Using (B.8) and since \(\widetilde{\mathrm{r}}=\widehat{\mathrm{r}}\) in this instance, we have
\[
\int_{Q_{R}}\left|\nabla u_{\widehat{\mathrm{r}}}\right|^{2} \leq C\left(\mathrm{~F}\left(X_{\bar{N}}, Q_{R}, \bar{\mu}\right)+C R^{\mathrm{d}}\right)
\]
while testing (6.17) against \(w\) and using Poincaré's inequality allows to show that
\[
\int_{Q_{R}}|\nabla w|^{2} \leq C R^{\mathrm{d}+2}\|\mu-\bar{\mu}\|_{L^{\infty}\left(Q_{R}\right)}^{2},
\]
and the third term can be bounded by \(R^{\mathrm{d}}\|\mu-\bar{\mu}\|_{L^{\infty}\left(Q_{R}\right)}\) using that
\[
\int_{\mathbb{R}^{d}}\left|\mathbf{f}_{\alpha}\right| \leq C \alpha^{2}
\]
with \(C\) depending only on d. For the \(\log \mu\) terms we write
\[
\sum_{i=1}^{\bar{N}}(\log \mu-\log \bar{\mu})\left(x_{i}\right)=\int_{Q_{R}}(\log \mu-\log \bar{\mu}) d \bar{\mu}+\int_{Q_{R}}(\log \mu-\log \bar{\mu}) d\left(\sum_{i=1}^{\bar{N}} \delta_{x_{i}}-\bar{\mu}\right)
\]
Let us denote \(\omega_{\bar{N}}\) for \(\sum_{i=1}^{\bar{N}} \delta_{x_{i}}-\bar{\mu}\). By interpolation between Hölder spaces we have
\[
\left\|\omega_{\bar{N}}\right\|_{\left(C^{0, \kappa}\right)^{*}} \leq\left\|\omega_{\bar{N}}\right\|_{\left(C^{0}\right)^{*}}^{1-\kappa}\left\|\omega_{\bar{N}}\right\|_{\left(C^{0,1}\right)^{*}}^{\kappa} \leq C \bar{N}^{1-\kappa}\left\|\omega_{\bar{N}}\right\|_{\left(C^{0,1}\right)^{*}}^{\kappa} \leq C R^{\mathrm{d}(1-\kappa)}\left\|\omega_{\bar{N}}\right\|_{\left(C^{0,1}\right)^{*}}^{\kappa},
\]
hence using the local law (1.20) we have
\[
\left|\log \mathbb{E}_{\mathrm{Q}\left(Q_{R}\right)}\left(\exp \frac{\beta}{C}\left\|\omega_{\bar{N}}\right\|_{\left(C^{0, \kappa}\right)^{*}}^{2}\right)\right| \leq C \beta \chi(\beta) R^{2 \mathrm{~d}} .
\]
Using now that \(x \leq \varepsilon \beta x^{2}+\frac{1}{4 \beta \varepsilon}\) we deduce that for every \(\varepsilon \leq \frac{1}{C}\) with \(C\) from the above inequality, we have
\[
\begin{aligned}
&\left|\log \mathbb{E}_{\mathrm{Q}\left(Q_{R}\right)}\left(\exp \left(\int_{Q_{R}} \varphi \omega_{\bar{N}}\right)\right)\right| \leq \log \mathbb{E}_{\mathrm{Q}\left(Q_{R}\right)}\left(\exp \left(\varepsilon \beta\left(\int_{Q_{R}} \varphi \omega_{\bar{N}}\right)^{2}+\frac{1}{4 \beta \varepsilon}\right)\right) \\
& \leq \frac{1}{4 \beta \varepsilon}+C \varepsilon \beta \chi(\beta) R^{2 \mathrm{~d}}\|\varphi\|_{C^{0, \kappa}}^{2}
\end{aligned}
\]
where we have used Hölder's inequality and (6.19). Optimizing over \(\varepsilon \leq 1\) and applying to \(\varphi=\log \mu-\log \bar{\mu}\), we deduce that
\[
\left|\log \mathbb{E}_{\mathrm{Q}\left(Q_{R}\right)}\left(\exp \left(\int_{Q_{R}}(\log \mu-\log \bar{\mu}) \omega_{\bar{N}}\right)\right)\right| \leq C\|\mu\|_{C^{0, \kappa}} \sqrt{\chi(\beta)} R^{\mathrm{d}}+\frac{C}{\beta} .
\]
It follows that
\[
\left|\log \mathbb{E}_{\mathrm{Q}\left(Q_{R}\right)}\left(\exp \left(\sum_{i=1}^{N}(\log \mu-\log \bar{\mu})\left(x_{i}\right)\right)\right)\right| \leq C R^{\mathrm{d}}\|\mu-\bar{\mu}\|_{L^{\infty}}+C\|\mu\|_{C^{0, \kappa}} \sqrt{\chi(\beta)} R^{\mathrm{d}}+\frac{C}{\beta} .
\]
Combining these estimates with the local law (5.4) we deduce that for every \(\lambda\), we have
\[
\begin{aligned}
\left|\log \frac{\mathrm{K}\left(Q_{R}, \mu\right)}{\mathrm{K}\left(Q_{R}, \bar{\mu}\right)}\right| \leq & C \lambda \beta \chi(\beta) R^{\mathrm{d}}+\left(\frac{C}{\lambda}+1\right) \beta R^{\mathrm{d}+2}\|\mu-\bar{\mu}\|_{L^{\infty}\left(Q_{R}\right)}^{2}+C \beta R^{\mathrm{d}}\|\mu-\bar{\mu}\|_{L^{\infty}} \\
& +C R^{\mathrm{d}}\|\mu-\bar{\mu}\|_{L^{\infty}}+C\|\mu\|_{C^{0, \kappa}} \sqrt{\chi(\beta)} R^{\mathrm{d}}+\frac{C}{\beta} .
\end{aligned}
\]
Optimizing over \(\lambda\) yields the result. \(\square\)

Proposition 6.4. Assume \(\|\mu\|_{C^{0, \kappa}} \leq C N^{-\frac{\kappa}{\mathrm{d}}}\) for some \(\kappa>0\), and \(R \gg \rho_{\beta}\) as \(N \rightarrow \infty\). Then, as \(N \rightarrow \infty\),
\[
\log \mathrm{K}\left(Q_{R}, \mu\right)=-\beta \int_{Q_{R}} \mu^{2-\frac{2}{\mathrm{~d}}} f_{\mathrm{d}}\left(\beta \mu^{1-\frac{2}{\mathrm{~d}}}\right)+\left(\frac{\beta}{4} \mathbf{1}_{\mathrm{d}=2}-1\right) \int_{Q_{R}} \mu \log \mu+o\left((1+\beta) R^{\mathrm{d}}\right),
\]
where the term \(o(\cdot)\) on the right side is independent of \(\beta\).
Proof. For any \(r \in\left[\rho_{\beta}, R\right]\), we may partition \(Q_{R}\) into cubes \(Q_{i}\) belonging to \(\mathcal{Q}_{r}\). In view of (6.4) we obtain
\[
\log \mathrm{K}\left(Q_{R}, \mu\right)=\sum_{i=1}^{p} \log \mathrm{~K}\left(Q_{i}, \mu\right)+O\left(\beta \chi(\beta) \frac{R^{\mathrm{d}}}{r}\left(\rho_{\beta}+\beta^{-\frac{1}{\mathrm{~d}}} \chi(\beta)^{-\frac{1}{\mathrm{~d}}} \log ^{\frac{1}{\mathrm{~d}}} \frac{r}{\rho_{\beta}}\right)\right) .
\]

Using (6.16), letting \(\bar{\mu}_{i}\) denote the average of \(\mu\) in \(Q_{i}\), we then obtain
\[
\begin{aligned}
\log \mathrm{K}\left(Q_{R}, \mu\right)=\sum_{i=1}^{p} & \log \mathrm{~K}\left(Q_{i}, \bar{\mu}_{i}\right)+O\left(\beta \chi(\beta) \frac{R^{\mathrm{d}}}{r}\left(\rho_{\beta}+\beta^{-\frac{1}{\mathrm{~d}}} \chi(\beta)^{-\frac{1}{\mathrm{~d}}} \log ^{\frac{1}{\mathrm{~d}}} \frac{r}{\rho_{\beta}}\right)\right) \\
& +O\left(\beta R^{\mathrm{d}}\left(r^{2+2 \kappa} N^{-\frac{2 \kappa}{\mathrm{~d}}}+C N^{-\frac{\kappa}{\mathrm{d}}}\left(\sqrt{\chi(\beta)} r^{\kappa+1}+\frac{r^{\kappa} N^{-\frac{\kappa}{\mathrm{d}}}}{\beta}\right)\right)+\frac{1}{\beta}\right)
\end{aligned}
\]
For \(R \gg \rho_{\beta}\) we have \(\frac{1}{\beta} \ll R^{\mathrm{d}}\) hence we check that we may choose \(\rho_{\beta} \ll r \ll R\) such that the right-hand side errors are \(o\left((1+\beta) R^{\mathrm{d}}\right)\). Inserting also (6.15) and using the Lipschitz bound on \(f_{\mathrm{d}}\) (6.10), we obtain (6.20). \(\square\)

\section*{7. The Large Deviations Principle: the proof of Theorem 3}

First we note that the assumption \(\operatorname{dist}\left(x, \partial \operatorname{supp} \mu_{V}\right) \geq C \theta^{-1 / 2}\) and the fact that \(\mu_{V} \in C^{0, \kappa}\) ensure in view of [ASe] that \(\mu_{\theta}\) is also in \(C^{0, \kappa}\) in \(\square_{R}(x)\). Translated to the blown up scale, this gives us a bound by \(C N^{-\kappa / \mathrm{d}}\) for the \(C^{0, \kappa}\) norm of \(\mu=\mu_{\theta}^{\prime}\) so that we may apply Proposition 6.4. Since we assumed that \(R \ll N^{\frac{1}{\mathrm{~d}}}\) this also implies that, as \(N \rightarrow \infty\),
\[
\left\|\mu-\mu_{V}\left(x_{0}\right)\right\|_{L^{\infty}\left(\square_{2 R}\left(N^{1 / \mathrm{d}} x_{0}\right)\right)} \leq o(1) .
\]

We consider \(P\) a probability measure on infinite point configurations, stationary, with intensity \(\mu_{V}\left(x_{0}\right)\), and \(B(P, \varepsilon)\) a ball for some distance that metrizes the weak topology. By exponential tightness (see [LS1, Sec. 4]) it suffices to prove a weak LDP, i.e. relative to balls \(B(P, \varepsilon)\).

We thus focus on proving upper and lower bounds on \(\log \mathfrak{P}_{N, \beta}^{x_{0}, R}(B(P, \varepsilon))\). For simplicity, let us denote \(\square_{R}\) for \(\square_{R}\left(N^{1 / \mathrm{d}} x_{0}\right)\).
Step 1: reducing to good number of points and good energy. Since \(R\) is large enough, we may include \(\square_{R}\) in a hyperrectangle \(Q_{R} \in \mathcal{Q}_{R}\) such that \(\left|Q_{R}\right|-\left|\square_{R}\right|=O\left(R^{\mathrm{d}-1}\right)=o\left(R^{\mathrm{d}}\right)\).

Let us denote by \(n\) the number of points a configuration has in \(Q_{R}\) and by \(\mathrm{n}=\mu\left(Q_{R}\right)\) which is an integer. Since we assume \(R \gg \rho_{\beta} \geq C \max \left(\beta^{-\frac{1}{2}} \chi(\beta)^{\frac{1}{2}}, 1\right)\), for \(\sigma\) small enough we have \(R^{2-3 \sigma} \geq \chi(\beta)\) hence in view of the local law (1.19) and (5.16) we may write that for some \(\sigma>0\)
\[
\mathbb{P}_{N, \beta}\left(|n-\mathrm{n}| \geq R^{\mathrm{d}-\sigma}\right) \leq \exp \left(-C \beta R^{\mathrm{d}+1}\right)
\]
and
\[
\mathbb{P}_{N, \beta}\left(\sup _{x} \int_{\square_{R^{1+\sigma / \mathrm{d}}}}\left|\nabla \widetilde{\widetilde{r}}^{2}\right|^{2} \geq C \chi(\beta) R^{\mathrm{d}+\sigma}\right) \leq \exp \left(-\chi(\beta) \beta R^{\mathrm{d}+\sigma}\right)
\]
for some \(C\) large enough independent of \(R\) and \(\beta\). Hence we may restrict the study to the event
\[
\mathcal{B}=\left\{|n-\mathrm{n}| \leq R^{\mathrm{d}-\sigma}, \sup _{x} \int_{\square_{R^{1+\sigma / \mathrm{d}}}}\left|\nabla u_{\widetilde{\mathrm{r}}}\right|^{2} \leq \chi(\beta) R^{\mathrm{d}+\sigma}\right\},
\]
since the complement has a probability which is negligible in the speed we are interested in.

Step 2: upper bound. We recall that \(i_{N}^{x_{0}, R}\) is defined in (1.31). Using (3.3) and (3.2) (recall \(\mathrm{G}=\mathrm{H}_{\mathbb{R}^{\mathrm{d}}}\) ), we have
\[
\begin{aligned}
& \mathfrak{P}_{N, \beta}^{x_{0}, R}\left(B(P, \varepsilon) \cap i_{N}^{x_{0}, R}(\mathcal{B})\right) \\
& \quad=\frac{1}{N^{N} \mathrm{~K}\left(\mathbb{R}^{\mathrm{d}}\right)} \int_{i_{N}^{x_{0}, R}\left(X_{N}\right) \in B(P, \varepsilon) \cap \mathcal{B}} \exp \left(-\beta G\left(X_{N}, \mathbb{R}^{\mathrm{d}}\right)\right) d \mu^{\otimes N}\left(X_{N}\right) \\
& \quad \leq \frac{1}{N^{N} \mathrm{~K}\left(\mathbb{R}^{\mathrm{d}}\right)} \int_{i_{N}^{x_{0}, R}\left(X_{N}\right) \in B(P, \varepsilon) \cap \mathcal{B}} \exp \left(-\beta \mathrm{G}\left(\left.X_{N}\right|_{Q_{R}}, Q_{R}\right)-\beta \mathrm{G}\left(\left.X_{N}\right|_{Q_{R}^{c}}, Q_{R}^{c}\right)\right) d \mu^{\otimes N}\left(X_{N}\right)
\end{aligned}
\]
Splitting up the events as in the proof of Proposition 5.1 with \(n\) being the number of points of the configuration which belong to \(Q_{R}\), and using that \(i_{N}^{x_{0}, R}\left(X_{N}\right)\) depends only on the configuration in \(\square_{R}\) hence in \(Q_{R}\), we may then write
\[
\begin{aligned}
& \mathfrak{P}_{N, \beta}^{x_{0}, R}\left(B(P, \varepsilon) \cap i_{N}^{x_{0}, R}(\mathcal{B})\right) \\
& \leq \frac{1}{N^{N} \mathrm{~K}\left(\mathbb{R}^{\mathrm{d}}\right)} \sum_{n=\mathrm{n}-R^{\mathrm{d}-\sigma}}^{\mathrm{n}+R^{\mathrm{d}-\sigma}} \frac{N!}{n!(N-n)!} \int_{\mathcal{B}_{n} \cap\left(Q_{R}^{c}\right)^{N-n}} \exp \left(-\beta \mathrm{G}\left(\cdot, Q_{R}^{c}\right)\right) d \mu^{\otimes(N-n)} \\
& \quad \times \int_{i_{N}^{x_{0}, R}\left(X_{n}\right) \in B(P, \varepsilon)} \exp \left(-\beta \mathrm{G}\left(X_{n}, Q_{R}\right)\right) d \mu^{\otimes n}\left(X_{n}\right)
\end{aligned}
\]
where \(\mathcal{B}_{n}\) is \(\mathcal{B}\) intersected with the event that \(X_{N}\) has \(n\) points in \(Q_{R}\).
On the one hand, noting that \(\mathrm{H}_{\mathbb{R}^{\mathrm{d}}}=\mathrm{G}\), (4.21) applied with \(L\) such that \(R \gg L \gg \rho_{\beta}\) and combined with Remark 4.4 yields
\[
\begin{aligned}
& \int_{\mathcal{B}_{n} \cap\left(Q_{R}^{c}\right)^{N-n}} \exp \left(-\beta \mathrm{G}\left(\cdot, Q_{R}^{c}\right)\right) d \mu^{\otimes(N-n)} \\
& \quad \leq \frac{(N-n)!(N-\mathrm{n})^{N-\mathrm{n}}}{(N-\mathrm{n})!} \mathrm{K}\left(Q_{R}^{c}\right) \exp \left(C(\beta \chi(\beta)+1) o\left(R^{\mathrm{d}}\right)\right),
\end{aligned}
\]
with \(C\) independent of \(\beta\).
On the other hand, Proposition 2.4 in [Le2] (stated there for dimension 2 but extends with no change to general dimension) itself relying on [GeZ, Theorem 3.1] states that \({ }^{2}\) if \(m=\lim _{R \rightarrow \infty} \frac{n}{R^{\mathrm{d}}}\) then
\[
\lim _{\varepsilon \rightarrow 0} \lim _{R \rightarrow \infty} \frac{1}{R^{\mathrm{d}}} \log \frac{1}{n!} \mathcal{L}^{\otimes n}\left\{i_{N}^{x_{0}, R}\left(X_{n}\right) \in B(P, \varepsilon)\right\}=-\left(\operatorname{ent}\left[P \mid \Pi^{m}\right]-m+m \log m\right) .
\]
Therefore, we have
\[
\lim _{\varepsilon \rightarrow 0} \lim _{R \rightarrow \infty} \frac{1}{R^{\mathrm{d}}} \log \frac{1}{n!} \mu^{\otimes n}\left\{i_{N}^{x_{0}, R}\left(X_{n}\right) \in B(P, \varepsilon)\right\}=-\left(\operatorname{ent}\left[P \mid \Pi^{m}\right]-m\right)
\]
with \(m=\mu_{V}\left(x_{0}\right)\), in view of (7.1), the fact that \(\mathrm{n}=\mu\left(Q_{R}\right)\) and \(|n-\mathrm{n}|=o\left(R^{\mathrm{d}}\right)\). In what follows we continue to denote \(m\) for either \(\mu_{V}\left(x_{0}\right)\) or a generic point density (not to be confused with the lower bound for \(\mu\) that we had been using so far in the paper).

Moreover, the lower semi-continuity of the energy and the characterization of G by (2.26), the fact that \(\left|Q_{R}\right| \backslash\left|\square_{R}\right|=o\left(R^{\mathrm{d}}\right)\) ensure, see for instance [PS, Prop. 5.2] or proof of Proposition

\footnotetext{
\({ }^{2}\) in fact the factor \(\frac{1}{n!}\) was missing in [LS1, Le2]
}
4.6 in [Le2], that if \(i_{N}^{x_{0}, R}\left(X_{n}\right) \in B(P, \varepsilon)\) then
\[
\liminf _{N \rightarrow \infty} \frac{1}{R^{\mathrm{d}}} \mathrm{G}\left(X_{n}, Q_{R}\right) \geq \frac{1}{2} \widetilde{\mathbb{W}}^{m}(P)-o_{\varepsilon}(1) .
\]
Combining these facts and inserting them into (7.4) leads to
\[
\begin{aligned}
& \mathfrak{P}_{N, \beta}^{x_{0}, R}\left(B(P, \varepsilon) \cap i_{N}^{x_{0}, R}(\mathcal{B})\right) \\
& \leq \exp \left(-R^{\mathrm{d}}\left(\frac{\beta}{2} \widetilde{\mathbb{W}}^{m}(P)+\operatorname{ent}\left[P \mid \Pi^{m}\right]-m+(1+\beta) o_{\varepsilon, N}(1)+C \beta \chi(\beta) R^{-\sigma}\right)\right) \\
& \quad \times \frac{1}{N^{N} \mathrm{~K}\left(\mathbb{R}^{\mathrm{d}}\right)} \sum_{n=\mathrm{n}-R^{\mathrm{d}-\sigma}}^{\mathrm{n}+R^{\mathrm{d}-\sigma}} \frac{N!}{(N-\mathrm{n})!}(N-\mathrm{n})^{N-\mathrm{n}} \mathrm{~K}\left(Q_{R}^{c}\right) .
\end{aligned}
\]
On the other hand using (3.8), we have
\[
\mathrm{K}\left(\mathbb{R}^{\mathrm{d}}\right) \geq \frac{N!N^{-N}}{\mathrm{n}!(N-\mathrm{n})!\mathrm{n}^{-\mathrm{n}}(N-\mathrm{n})^{-(N-\mathrm{n})}} \mathrm{K}\left(Q_{R}\right) \mathrm{K}\left(Q_{R}^{c}\right),
\]
and inserting this into (7.5), we find
\[
\begin{aligned}
& \mathfrak{P}_{N, \beta}^{x_{0}, R}\left(B(P, \varepsilon) \cap i_{N}^{x_{0}, R}(\mathcal{B})\right) \\
& \quad \leq R^{\mathrm{d}-\sigma} \exp \left(-R^{\mathrm{d}}\left(\frac{\beta}{2} \widetilde{\mathbb{W}}^{m}(P)+\operatorname{ent}\left[P \mid \Pi^{m}\right]-m+(1+\beta) o_{\varepsilon, N}(1)\right)\right) \mathrm{K}\left(Q_{R}\right)^{-1} \mathrm{n}!\mathrm{n}^{-\mathrm{n}} \\
& \quad \leq \exp \left(-R^{\mathrm{d}}\left(\frac{\beta}{2} \widetilde{\mathbb{W}}^{m}(P)+\operatorname{ent}\left[P \mid \Pi^{m}\right]-m+(1+\beta) o_{\varepsilon, N}(1)\right)\right) \mathrm{K}\left(Q_{R}\right)^{-1} \exp (-\mathrm{n}+o(\mathrm{n})),
\end{aligned}
\]
where we used Stirling's formula and \(R \gg \rho_{\beta}\). To estimate \(\mathrm{K}\left(Q_{R}\right)\) we use (6.20) and the Lipschitz bound on \(f_{\mathrm{d}}\) to write, using again (7.1)
\[
\log \mathrm{K}\left(Q_{R}\right)=-\beta\left|Q_{R}\right| m^{2-\frac{2}{\mathrm{~d}}} f_{\mathrm{d}}\left(\beta m^{1-\frac{2}{\mathrm{~d}}}\right)+\left(\frac{\beta}{4} \mathbf{1}_{\mathrm{d}=2}-1\right)\left|Q_{R}\right| m \log m+o\left((1+\beta) R^{\mathrm{d}}\right) .
\]
Since \(\mathrm{n}=m\left|Q_{R}\right|+o\left(R^{\mathrm{d}}\right)\), we obtain
\[
\begin{aligned}
& \log \mathfrak{P}_{N, \beta}^{x_{0}, R}(B(P, \varepsilon)) \\
& \leq-R^{\mathrm{d}}\left(\frac{\beta}{2} \widetilde{\mathbb{W}}^{m}(P)+\operatorname{ent}\left[P \mid \Pi^{m}\right]-m^{2-\frac{2}{\mathrm{~d}}} \beta f_{\mathrm{d}}\left(\beta m^{1-\frac{2}{\mathrm{~d}}}\right)+\left(\frac{\beta}{4} \mathbf{1}_{\mathrm{d}=2}-1\right) m \log m\right) \\
& +(1+\beta) o_{\varepsilon, N}\left(R^{\mathrm{d}}\right)
\end{aligned}
\]
with \(m=\mu_{V}\left(x_{0}\right)\), which concludes the upper bound.
Step 3: lower bound. Retranscribed in our notation, [Le2, Lemma 5.1] shows that given any \(P\) such that \(\widetilde{\mathbb{W}}^{m}(P)+\operatorname{ent}\left[P \mid \Pi^{m}\right]\) is finite, we can construct a family \(A\) of configurations \(X_{\mathrm{n}}\) of n points in \(Q_{R}\) such that \(i_{N}^{x_{0}, R}\left(X_{\mathrm{n}}\right) \in B(P, \varepsilon)\) and
\[
\mathrm{F}\left(X_{\mathrm{n}}, Q_{R}\right) \leq R^{\mathrm{d}} \frac{\widetilde{\mathbb{W}}^{m}(P)}{2}+o\left(R^{\mathrm{d}}\right)
\]
uniformly on \(A\), and
\[
\log \left(\frac{1}{\mathrm{n}!} \mathcal{L}^{\otimes \mathrm{n}}(A)\right) \geq-R^{\mathrm{d}}\left(\operatorname{ent}\left[P \mid \Pi^{m}\right]-m+m \log m\right)+o\left(R^{\mathrm{d}}\right)
\]

Applying this with \(m=\mu_{V}\left(x_{0}\right)\), we may thus write with the help of (3.5)
\[
\begin{aligned}
& \mathfrak{P}_{N, \beta}^{x_{0}, R}(B(P, \varepsilon)) \\
& \quad=\frac{1}{N^{N} \mathrm{~K}\left(\mathbb{R}^{\mathrm{d}}\right)} \int_{i_{N}^{x_{0}, R}\left(X_{N}\right) \in B(P, \varepsilon)} \exp \left(-\beta \mathrm{F}\left(X_{N}, \mathbb{R}^{\mathrm{d}}\right)\right) d \mu^{\otimes N}\left(X_{N}\right) \\
& \geq \frac{1}{N^{N} \mathrm{~K}\left(\mathbb{R}^{\mathrm{d}}\right)} \frac{N!}{\mathrm{n}!(N-\mathrm{n})!} \int_{\left(Q_{R}^{c}\right)^{N-\mathrm{n}}} \exp \left(-\beta \mathrm{F}\left(\cdot, Q_{R}^{c}\right)\right) d \mu^{\otimes(N-\mathrm{n})}\left(X_{N}\right) \\
& \quad \times \int_{A} \exp \left(-\beta \mathrm{F}\left(X_{\mathrm{n}}, Q_{R}\right)\right) d \mu^{\otimes \mathrm{n}}\left(X_{\mathrm{n}}\right) \\
& =\frac{1}{N^{N} \mathrm{~K}\left(\mathbb{R}^{\mathrm{d}}\right)} \frac{N!(N-\mathrm{n})!(N-\mathrm{n})^{-(N-\mathrm{n})}}{} \mathrm{K}\left(Q_{R}^{c}\right) \int_{A} \exp \left(-\beta \mathrm{F}\left(X_{\mathrm{n}}, Q_{R}\right)\right) d \mu^{\otimes \mathrm{n}}\left(X_{\mathrm{n}}\right)
\end{aligned}
\]
But in view of (6.3) we have
\[
\log \mathrm{K}\left(\mathbb{R}^{\mathrm{d}}\right)=\log \mathrm{K}\left(Q_{R}\right)+\log \mathrm{K}\left(Q_{R}^{c}\right)+o\left((1+\beta \chi(\beta)) R^{\mathrm{d}}\right)
\]
so we find, using also Stirling's formula, that
\[
\begin{aligned}
& \log \mathfrak{P}_{N, \beta}^{x_{0}, R}(B(P, \varepsilon)) \\
& \quad \geq-\mathrm{n}-\log \mathrm{K}\left(Q_{R}\right)-\frac{\beta}{2} R^{\mathrm{d}} \widetilde{\mathbb{W}}^{m}(P)+\beta o\left(R^{\mathrm{d}}\right)-R^{\mathrm{d}}\left(\operatorname{ent}\left[P \mid \Pi^{m}\right]-m\right)+o\left(R^{\mathrm{d}}\right)
\end{aligned}
\]
Inserting (7.6) to estimate \(\mathrm{K}\left(Q_{R}\right)\), we obtain
\[
\begin{aligned}
\log \mathfrak{P}_{N, \beta}^{x_{0}, R} & (B(P, \varepsilon)) \\
\geq- & R^{\mathrm{d}}\left(\frac{\beta}{2} \widetilde{\mathbb{W}}^{m}(P)+\operatorname{ent}\left[P \mid \Pi^{m}\right]-\beta m^{2-\frac{2}{\mathrm{~d}}} f_{\mathrm{d}}\left(\beta m^{1-\frac{2}{\mathrm{~d}}}\right)+\left(\frac{\beta}{4} \mathbf{1}_{\mathrm{d}=2}-1\right) m \log m\right) \\
& \quad+(1+\beta) o_{\varepsilon, N}\left(R^{\mathrm{d}}\right)
\end{aligned}
\]
Applying this to \(P\) a minimizer of \(\beta \widetilde{\mathbb{W}}^{m}(P)+\operatorname{ent}\left[P \mid \Pi^{m}\right]\) we deduce that
\[
\inf _{P}\left(\frac{\beta}{2} \widetilde{\mathbb{W}}^{m}(P)+\operatorname{ent}\left[P \mid \Pi^{m}\right]\right) \geq \beta m^{2-\frac{2}{\mathrm{~d}}} f_{\mathrm{d}}\left(\beta m^{1-\frac{2}{\mathrm{~d}}}\right)+\left(1-\frac{\beta}{4} 1_{\mathrm{d}=2}\right) m \log m,
\]
with \(m=\mu_{V}\left(x_{0}\right)\). We may write this for any \(m\), thus deducing that
\[
\inf \mathcal{F}_{\beta}^{1} \geq \beta f_{\mathrm{d}}(\beta) .
\]

Step 4: conclusion. By exponential tightness (see [LS1]), we then upgrade the conclusions of the previous steps to a strong LDP result: for any Borel set \(E\), it holds that, as \(N \rightarrow \infty\),
\[
\begin{aligned}
\log & \mathfrak{P}_{N, \beta}^{x_{0}, R}(E) \\
\leq & -\inf _{\bar{E}} R^{\mathrm{d}}\left(\frac{\beta}{2} \widetilde{\mathbb{W}}^{m}(P)+\operatorname{ent}\left[P \mid \Pi^{m}\right]-\beta m^{2-\frac{2}{\mathrm{~d}}} f_{\mathrm{d}}\left(\beta m^{1-\frac{2}{\mathrm{~d}}}\right)+\left(\frac{\beta}{4} \mathbf{1}_{\mathrm{d}=2}-1\right) m \log m\right) \\
& +(1+\beta) o\left(R^{\mathrm{d}}\right)
\end{aligned}
\]
and
\[
\begin{aligned}
\log & \mathfrak{P}_{N, \beta}^{x_{0}, R}(E) \\
\geq & -\inf _{\stackrel{\circ}{E}} R^{\mathrm{d}}\left(\frac{\beta}{2} \widetilde{\mathbb{W}}^{m}(P)+\operatorname{ent}\left[P \mid \Pi^{m}\right]-\beta m^{2-\frac{2}{\mathrm{~d}}} f_{\mathrm{d}}\left(\beta m^{1-\frac{2}{\mathrm{~d}}}\right)+\left(\frac{\beta}{4} 1_{\mathrm{d}=2}-1\right) m \log m\right) \\
& +(1+\beta) o\left(R^{\mathrm{d}}\right)
\end{aligned}
\]
Applying this relation to \(E\) equal the whole space, we find
\[
-\inf \left(\frac{\beta}{2} \widetilde{\mathbb{W}}^{m}(P)+\operatorname{ent}\left[P \mid \Pi^{m}\right]-\beta m^{2-\frac{2}{\mathrm{~d}}} f_{\mathrm{d}}\left(\beta m^{1-\frac{2}{\mathrm{~d}}}\right)+\frac{\beta}{4} m \log m \mathbf{1}_{\mathrm{d}=2}-m \log m\right) \geq 0 .
\]
When \(m=1\) we find \(\inf \mathcal{F}_{\beta}^{1} \leq \beta f_{\mathrm{d}}(\beta)\), which with (7.11) allows to prove the claim (which already follows from the result of [LS1]) that \(\min \mathcal{F}_{\beta}^{1}=\beta f_{\mathrm{d}}(\beta)\). With the scaling properties of \(\widetilde{\mathbb{W}}^{m}\) and ent \(\left[\cdot \mid \Pi^{m}\right]\) with respect to \(m\) (see [LS1]), we deduce that
\[
\inf \mathcal{F}_{\beta}^{m}=\beta m^{2-\frac{2}{\mathrm{~d}}} f_{\mathrm{d}}\left(\beta m^{1-\frac{2}{\mathrm{~d}}}\right)+\left(1-\frac{\beta}{4} \mathbf{1}_{\mathrm{d}=2}\right) m \log m .
\]
Inserting into (7.12) and (7.13), the stated LDP result follows if \(\beta\) is fixed. The generalization to \(\beta \rightarrow 0\) or \(\beta \rightarrow \infty\) is straightforward from (7.7) and (7.10). This concludes the proof of Theorem 3.

\section*{8. The case of energy minimizers}

To consider energy minimizers, we define an analogous quantity to the partition function
\[
\mathrm{K}^{\infty}(U, \mu)=\min _{X_{\bar{N}}} \mathrm{~F}\left(X_{\bar{N}}, U, \mu\right),
\]
with \(\bar{N}=\mu(U)\). In view of (3.5) we have that if \(U\) is partitioned into regions \(Q_{i}\), with \(\mu\left(Q_{i}\right)=N_{i}\) integer, then
\[
\mathbf{K}^{\infty}(U, \mu) \leq \sum_{i=1}^{p} \mathbf{K}^{\infty}\left(Q_{i}, \mu\right) .
\]

We have easy a priori bounds: if \(\bar{N}=\mu(U)\)
\[
-C \bar{N} \leq \mathrm{K}^{\infty}(U, \mu) \leq C \bar{N},
\]
with \(C>0\) depending only on \(\mathrm{d}, m\) and \(\Lambda\). Indeed, the lower bound follows from (B.8), while for the upper bound, we may deduce from (3.13) applied with \(\beta=1\) that there exists at least one \(X_{\bar{N}} \in U^{\bar{N}}\) such that \(\mathrm{F}\left(X_{\bar{N}}, U\right) \leq C \bar{N}\) for some \(C\) large enough.

Theorem 4. (1) (Neumann problems in cubes) Let \(\square_{R}\) be a cube of size \(R\) with \(R^{\mathrm{d}}=\bar{N}\) an integer. We have
\[
\left|\frac{\mathrm{K}^{\infty}\left(\square_{R}, 1\right)}{R^{\mathrm{d}}}-f_{\mathrm{d}}(\infty)\right| \leq \frac{C}{R}
\]
\begin{itemize}
\item[] where \(f_{\mathrm{d}}(\infty)=\frac{1}{2} \min \widetilde{\mathbb{W}^{1}}=\lim _{\beta \rightarrow \infty} f_{\mathrm{d}}(\beta)\) and \(C>0\) depends only on d. Moreover, if \(X_{\bar{N}}\) is a minimizer for \(\mathrm{K}^{\infty}\left(\square_{R}, 1\right)\), for any cube \(\square_{\ell}(x) \subseteq \square_{R}\), we have
\[
\left|\int_{\square_{\ell}(x)}\left(\sum_{i=1}^{\bar{N}} \delta_{x_{i}}-1\right)\right| \leq C \ell^{\mathrm{d}-1}
\]
and the energy is uniformly distributed in the sense that
\[
\mathrm{F}^{\square_{\ell}(x)}\left(X_{\bar{N}}, \square_{R}, 1\right)=\ell^{\mathrm{d}} f_{\mathrm{d}}(\infty)+O\left(\ell^{\mathrm{d}-1}\right) .
\]
\item[(2)] (Minimizers of the Coulomb gas energy). Assume that the equilibrium measure \(\mu_{V}\) satisfies \(m \leq \mu_{V} \leq \Lambda\) on its support and \(\mu_{V} \in C^{0, \kappa}\) on its support, for some \(\kappa>0\). If \(X_{N}\) minimizes \(\mathcal{H}_{N}\), if \(\square_{R}(x)\) is a cube of size \(R\) centered at \(x\) satisfying
\[
\operatorname{dist}\left(\square_{R}(x), \partial \operatorname{supp} \mu_{V}\right) \geq C N^{\frac{-2}{\mathrm{~d}(\mathrm{~d}+2)}}
\]
we have
\[
\left|\int_{\square_{R}(x)} \sum_{i=1}^{N} \delta_{x_{i}}-N \int_{\square_{R}(x)} d \mu_{V}\right| \leq C\left(N^{\frac{1}{\mathrm{~d}}} R\right)^{\mathrm{d}-1},
\]
and
\[
\mathrm{F}^{\square_{R}(x)}\left(X_{N}^{\prime}, \mu_{V}^{\prime}\right)=f_{\mathrm{d}}(\infty) \int_{\square_{R}(x)}\left(\mu_{V}^{\prime}\right)^{2-\frac{2}{\mathrm{~d}}}-\frac{1}{4} \mathbf{1}_{\mathrm{d}=2} \int_{\square_{R}(x)} \mu_{V}^{\prime} \log \mu_{V}^{\prime}+o\left(R^{\mathrm{d}}\right),
\]
where \(C\) and \(o\) depend only on \(\mathrm{d}, m\) and \(\Lambda\).
\end{itemize}

Remark 8.1. The explicit rate in (8.6) is the improvement compared to [RNS, PRN], in the same way (8.8) can be improved, see [Se3]. As in [RNS], we can also prove with the same method the same results on minimizers and the minimum of the renormalized energy \(\mathbb{W}^{1}\) of [RS, PS]. For instance the limit as \(R \rightarrow \infty\) that defines \(\mathbb{W}^{1}\) can be shown to be \(f_{\mathrm{d}}(\infty)\) with rate \(1 / R\) : the upper bound is by periodization of a minimizer for \(\mathrm{K}^{\infty}\) while the lower bound is obtained as in (8.13) to be combined with (8.4).
Proof. Step 1: bootstrap. Let \(\mu\) satisfy \(0<m \leq \mu \leq \Lambda\) in \(\Sigma\), let \(X_{N}^{0}\) be a minimizer of \(\mathrm{F}(\cdot, U)\) among configurations with \(\bar{N}\) points. We claim that if \(\square_{R}(x)\) satisfies the same assumptions as in Proposition 5.1, in particular (5.3) with \(\beta=\infty\) and if \(R\) is large enough, then
\[
\mathrm{F}^{\square}(x)\left(X_{\bar{N}}^{0}, U\right)+C_{0} \#\left(\left\{X_{N}^{0}\right\} \cap \square_{R}(x)\right) \leq C R^{\mathrm{d}}
\]
for some \(C\) depending only on d and \(\mu\). This is proven by a bootstrap: assume this is true for some \(L\) i.e. assume
\[
\mathrm{F}^{\square}(x)\left(X_{N}^{0}, U\right)+C_{0} \#\left(\left\{X_{N}^{0}\right\} \cap \square_{L}(x)\right) \leq \mathcal{C} L^{\mathrm{d}},
\]
we need to show it is true for \(R \geq L / 2\). Let us proceed as in the proof of Proposition 5.1, reducing to \(Q_{R} \in \mathcal{Q}_{R}\) and denoting by \(n=\#\left(\left\{X_{N}^{0}\right\} \cap \square_{R}(x)\right)\) and \(\mathrm{n}=\mu\left(Q_{R} \cap U\right)\). First by (8.10) and the choice of \(C_{0}\), we have from (B.8) and (B.9)-(B.10) that
\[
|n-\mathrm{n}| \leq C R^{\mathrm{d}-1}+C \sqrt{\mathcal{C}} R^{\mathrm{d}-\frac{1}{2}} .
\]
We then apply Proposition 4.1 with \(S\left(X_{\bar{N}}\right) \leq \mathcal{C} L^{\mathrm{d}}, \widetilde{\ell}=M L^{\mathrm{d}} R^{-\frac{\mathrm{d}(\mathrm{d}+1)}{\mathrm{d}+2}}, \ell=R^{\frac{\mathrm{d}}{\mathrm{d}+2}}\) and \(Z_{\mathrm{n}-n_{\mathcal{O}}}\) minimizing \(\mathrm{F}\left(\cdot, \widetilde{\mu}, n_{\mathcal{O}}\right)\) (recall that that minimum is bounded by the order of the volume,
see (8.3)). We may check that as soon as \(M\) is large enough and \(R\) is larger than some constant depending only on d and \(M, \ell \leq \tilde{\ell} \leq R\) and (4.10) is satisfied. The proposition yields in view of (8.11) and (8.10)
\[
\mathrm{K}^{\infty}\left(Q_{R}^{c}\right) \leq \mathrm{H}_{U}\left(\left.X_{\bar{N}}^{0}\right|_{Q_{R}^{c}} ^{c}, Q_{R}^{c}\right)+C\left(\frac{\mathcal{C}}{M} R^{\mathrm{d}}+R^{\mathrm{d}-1}+\sqrt{\mathcal{C}} R^{\mathrm{d}-\frac{1}{2}}\right) .
\]
Choosing \(M\) large enough, combining (3.2), (8.2), (8.3) and (8.12), it follows that
\[
\begin{aligned}
\mathrm{F}^{Q_{R}}\left(X_{N}^{0}, U\right)+\mathrm{H}_{U}\left(\left.X_{N}^{0}\right|_{Q_{R}^{c}}, Q_{R}^{c}\right) \leq \mathrm{F}\left(X_{N}^{0}, U\right)= & \mathrm{K}^{\infty}(U) \leq \mathrm{K}^{\infty}\left(Q_{R}\right)+\mathrm{K}^{\infty}\left(Q_{R}^{c}\right) \\
& \leq \mathrm{K}^{\infty}\left(Q_{R}\right)+\mathrm{H}_{U}\left(\left.X_{\bar{N}}^{0}\right|_{Q_{R}^{c}} ^{c}, Q_{R}^{c}\right)+\frac{1}{2} \mathcal{C} R^{\mathrm{d}} .
\end{aligned}
\]
Hence if \(R\) is large enough (depending on \(\mathcal{C}\) ), we have
\[
\mathrm{F}^{Q_{R}}\left(X_{N}^{0}, U\right) \leq \mathrm{K}^{\infty}\left(Q_{R}\right)+\frac{1}{2} \mathcal{C} R^{\mathrm{d}} .
\]
In view of (8.11) we have as well \(n \leq \frac{1}{2} \mathcal{C} R^{\mathrm{d}}\). With (8.3) this concludes the proof of (8.9).
Step 2: local laws. Now that we know (8.9) down to scale \(C\), we can use it to control \(|\mathrm{n}-n|\) by \(C R^{\mathrm{d}-1}\) with (B.9)-(B.10) and then return to (8.12) and upgrade it to have an error \(R^{\mathrm{d}-1}\), i.e. we find
\[
\mathrm{F}^{Q_{R}}\left(X_{N}^{0}, U\right) \leq \mathrm{K}^{\infty}\left(Q_{R}\right)+C R^{\mathrm{d}-1}
\]
and \(|n-\mathrm{n}| \leq C R^{\mathrm{d}-1}\). By Proposition 4.1 we also have
\[
\mathrm{K}^{\infty}\left(Q_{R}\right) \leq \mathrm{F}^{Q_{R}}\left(X_{N}^{0}, U\right)+C R^{\mathrm{d}-1},
\]
so
\[
\mathrm{F}^{Q_{R}}\left(X_{\bar{N}}^{0}, U, \mu\right)=\mathrm{K}^{\infty}\left(Q_{R}, \mu\right)+O\left(R^{\mathrm{d}-1}\right),
\]
with the \(O\) depending only on \(\mathrm{d}, m\) and \(\Lambda\).
Step 3: Energy expansion. We may use the well-known characterization
\[
-\frac{\log \mathrm{K}^{\beta}\left(Q_{R}\right)}{\beta}=\min _{P \in \mathcal{P}\left(Q_{R}^{\bar{N}}\right)} \int \mathrm{F}\left(X_{\bar{N}}, Q_{R}\right) d P\left(X_{\bar{N}}\right)+\frac{1}{\beta} \int P\left(X_{\bar{N}}\right) \log P\left(X_{\bar{N}}\right) d X_{\bar{N}}
\]
to write that for each fixed \(\bar{N}\)
\[
\lim _{\beta \rightarrow \infty}-\frac{\log \mathrm{K}^{\beta}\left(Q_{R}\right)}{\beta}=\min _{X_{\bar{N}}} \mathrm{~F}\left(X_{\bar{N}}, Q_{R}\right)=\mathrm{K}^{\infty}\left(Q_{R}\right) .
\]
We may thus compute \(\mathrm{K}^{\infty}\left(Q_{R}, 1\right)\) via (6.11) and find
\[
\mathrm{K}^{\infty}\left(Q_{R}, 1\right)=\left|Q_{R}\right| \lim _{\beta \rightarrow \infty} f_{\mathrm{d}}(\beta)+O\left(R^{\mathrm{d}-1}\right)
\]
where the limit exists in view of the form (1.30), and is equal to \(\frac{1}{2} \min \widetilde{\mathbb{W}^{1}}\). In the case of general \(\mu\) we find from (6.20) that if \(\|\mu\|_{C^{0, \kappa}} \leq C N^{-\frac{\kappa}{\mathrm{d}}}\) then
\[
\mathrm{K}^{\infty}\left(Q_{R}, \mu\right)=f_{\mathrm{d}}(\infty) \int_{Q_{R}} \mu^{2-\frac{2}{\mathrm{~d}}}-\frac{1}{4} \mathbf{1}_{\mathrm{d}=2} \int_{Q_{R}} \mu \log \mu+o\left(R^{\mathrm{d}}\right)
\]
as \(N \rightarrow \infty\).
Step 4: conclusion. The relation (8.4) has been proved. (8.6) follows from (8.14) applied with \(U=Q_{R}\) and \(\mu=1\), and (8.5) follows from (B.9) and (B.10) combined with (B.8).

We now turn to the proof of (2). (8.8) is a consequence of (8.15) and (8.4) applied with \(U=\mathbb{R}^{\mathrm{d}}, \mu=\mu_{V}^{\prime}\), and then a blow-down, and (8.7) follows from (B.9)-(B.10) combined with (B.8). \(\square\)

\section*{Appendix A. Estimates on Green functions}

In this appendix we prove the following estimate on the Neumann Green functions of a domain. (It may be known but we were not able to locate it in the literature.)

Proposition A.1. Let \(U\) be a Lipschitz domain (bounded or unbounded). Let \(G_{U}\) be the Neumann Green function relative to \(U\) with background \(\mu\left(\int_{U} \mu=1\right)\) i.e. solving
\[
\begin{cases}-\Delta G_{U}(x, y)=\mathrm{c}_{\mathrm{d}}\left(\delta_{y}-\mu\right) & \text { in } U \\ \frac{\partial G_{U}}{\partial \nu}=0 & \text { on } \partial U\end{cases}
\]
Then if \(\int \mathrm{g}(x-y) d \mu(y)<\infty\), up to addition of a constant to \(G_{U}\) we have \(\int_{U} G_{U}(x, y) d x=0\) and
\[
\sup _{x \in U}\left|G_{U}(x, y)-\mathrm{g}(x-y)+\int_{U} \mathrm{~g}(x-z) d \mu(z)\right| \leq C \min (\max (\mathrm{~g}(\operatorname{dist}(y, \partial U)), 1), \mathrm{g}(x-y))
\]
where \(C\) depends only on d and the Lipschitz type of \(U\).
Proof. First the upper bound by \(C \mathrm{~g}(x-y)\) is standard (one can also deduce it from integrating in time (A.9) below), so there remains to prove the other one. Let \(\Phi_{t}\) denote the heat kernel in dimension d
\[
\Phi_{t}(x)=\frac{1}{(4 \pi t)^{\frac{d}{2}}} \exp \left(-\frac{|x-y|^{2}}{4 t}\right) .
\]
First we claim that
\[
G_{U}(x, y)=\int_{0}^{\infty} w(t, x) d t
\]
where \(w\) solves
\[
\begin{cases}\partial_{t} w-\Delta w=0 & \text { in } U \\ w(0, x)=\mathrm{c}_{\mathrm{d}}\left(\delta_{y}-\mu\right) & \text { in } U \\ \frac{\partial w}{\partial \nu}=0 & \text { on } \partial U .\end{cases}
\]
To prove this, it suffices to write that
\[
\Delta_{x} \int_{0}^{\infty} w=\int_{0}^{\infty} \partial_{t} w d t=-w(0, x)=-\mathrm{c}_{\mathrm{d}}\left(\delta_{y}-\mu\right)
\]
Thus the Laplacian of both quantities in (A.2) is the same and so is their normal derivative on the boundary. The two functions must then coincide up to a constant, which we choose to be 0. Let us then set
\[
u(x, y)=\mathrm{c}_{\mathrm{d}}\left(\mathrm{~g}(x-y)-\int_{U} \mathrm{~g}(x-z) d \mu(z)\right) .
\]
Similarly as the previous claim, we may write
\[
u(x, y)=\mathrm{g} *\left(\delta_{y}-\mu\right)=\int_{0}^{\infty} \widetilde{w}(t, x) d t
\]
where
\[
\widetilde{w}(t, x):=\mathrm{c}_{\mathrm{d}} \int_{U} \Phi_{t}(x-z)\left(\delta_{y}-\mu\right)(z) .
\]
We thus turn to bounding
\[
G_{U}(x, y)-u(x, y)=\int_{0}^{\infty}(w(t, x)-\widetilde{w}(t, x)) d t
\]
For that we note that \(w-\widetilde{w}:=f\) solves
\[
\begin{cases}\partial_{t} f-\Delta f=0 & \text { in } U \\ f(0, x)=0 & \text { in } U \\ \frac{\partial f}{\partial \nu}=-\frac{\partial \widetilde{w}}{\partial \nu} & \text { on } \partial U\end{cases}
\]
We are going to break the integral in (A.5) into two pieces, from 0 to \(t_{*}:=\min \left(1, \operatorname{dist}^{2}(y, \partial U)\right)\) and from \(t_{*}\) to \(+\infty\).
Step 1: the bound on \(\left[0, t_{*}\right)\). Let \(T>0\). We consider the solution of the adjoint equation to (A.6), that is,
\[
\begin{cases}\partial_{t} h-\Delta h=0 & \text { in } U \\ h(0, x)=f(T, x) \eta(x) & \text { in } U \\ \frac{\partial h}{\partial \nu}=0 & \text { on } \partial U\end{cases}
\]
where \(\eta\) is a smooth cutoff function to be specified later satisfying \(\int \eta=1\). We may write that
\[
h(t, x)=p_{t} *(f(T, x) \eta)
\]
where \(p_{t}\) is the Neumann heat kernel relative to \(U\). As can be found in [GSC], in Lipschitz domains, we have estimates of the form
\[
p_{t}(x) \leq C t^{-\frac{\mathrm{d}}{2}} \exp \left(-C \frac{|x-y|^{2}}{t}\right)
\]
so that
\[
|h(T-t, x)| \leq\|f(T, \cdot)\|_{L^{\infty}(\operatorname{supp} \eta)} \sup _{z \in \operatorname{supp} \eta} \exp \left(-C \frac{|x-z|^{2}}{T-t}\right)(T-t)^{-\frac{\mathrm{d}}{2}} .
\]
We then compute using (A.6) and (A.7)
\[
\begin{aligned}
\partial_{t} \int_{U} f(t) h(T-t)=\int_{U} \Delta f(t) h(T-t)-\int_{U} f(t) \Delta h(T-t)= & \int_{\partial U} \frac{\partial f}{\partial \nu}(t) h(T-t) \\
& =-\int_{\partial U} \frac{\partial \widetilde{w}}{\partial \nu}(t) h(T-t) .
\end{aligned}
\]
Integrating between \(t=0\) and \(t=T\) and then using (A.10), it follows that
\[
\begin{aligned}
& \left|\int_{U} f^{2}(T, x) \eta(x)\right|=\left|\int_{0}^{T} \int_{\partial U} \frac{\partial \widetilde{w}}{\partial \nu}(t) h(T-t) d t\right| \\
& \quad \leq \int_{0}^{T} \int_{\partial U}\left|\frac{\partial \widetilde{w}}{\partial \nu}(t)\right|\|f(T, \cdot)\|_{L^{\infty}(\operatorname{supp} \eta)} \sup _{z \in \operatorname{supp} \eta} \exp \left(-C \frac{|x-z|^{2}}{T-t}\right)(T-t)^{-\frac{\mathrm{d}}{2}} d x d t .
\end{aligned}
\]

The quantity \(\frac{\partial \widetilde{w}}{\partial \nu}(t)\) can be computed explicitly from (A.4) which yields
\[
\left\|\frac{\partial \widetilde{w}}{\partial \nu}\right\|_{L^{\infty}(\partial U)} \leq C t^{-\frac{\mathrm{d}}{2}} \frac{\operatorname{dist}(y, \partial U)}{t} \exp \left(-\frac{\operatorname{dist}^{2}(y, \partial U)}{4 t}\right) \leq C t^{-\frac{\mathrm{d}}{2}-\frac{1}{2}} \exp \left(-\frac{\operatorname{dist}^{2}(y, \partial U)}{8 t}\right) .
\]
We thus obtain
\[
\begin{aligned}
& \left|\int_{U} f^{2}(T, x) \eta(x)\right| \leq C\|f(T, \cdot)\|_{L^{\infty}(\operatorname{supp} \eta)} \\
& \quad \times \int_{0}^{T} t^{-\frac{\mathrm{d}}{2}-\frac{1}{2}} \exp \left(-\frac{\operatorname{dist}^{2}(y, \partial U)}{8 t}\right)(T-t)^{-\frac{\mathrm{d}}{2}} \int_{\partial U} \sup _{z \in \operatorname{supp} \eta} \exp \left(-C \frac{|x-z|^{2}}{T-t}\right) d x d t
\end{aligned}
\]
Using the change of variables \(x^{\prime}=x(T-t)^{-\frac{1}{2}}\) and then \(s=\frac{\operatorname{dist}^{2}(y, \partial U)}{t}\) we obtain
\[
\begin{aligned}
& \left|\int_{U} f^{2}(T, x) \eta(x)\right| \\
& \leq C\|f(T, \cdot)\|_{L^{\infty}(\operatorname{supp} \eta)} \int_{0}^{T} t^{-\frac{\mathrm{d}}{2}-\frac{1}{2}} \exp \left(-\frac{\operatorname{dist}^{2}(y, \partial U)}{8 t}\right) d t \sup _{z \in \operatorname{supp} \eta} \int e^{-C\left|x^{\prime}-\frac{z}{\sqrt{T-t}}\right|^{2}} d x^{\prime} \\
& \quad \leq C\|f(T, \cdot)\|_{L^{\infty}(\operatorname{supp} \eta)} \operatorname{dist}(y, \partial U)^{1-\mathrm{d}} \int_{\frac{\operatorname{dist}^{2}(y, \partial U)}{T}}^{\infty} e^{-\frac{s}{8}} s^{\frac{\mathrm{d}-3}{2}} d s .
\end{aligned}
\]
We may write that for some constant \(C_{2} \geq C_{1}>0\)
\[
\begin{aligned}
& C_{1} e^{-\frac{\operatorname{dist}^{2}(y, \partial U)}{8 T}\left(\frac{\operatorname{dist}^{2}(y, \partial U)}{T}\right)^{\frac{\mathrm{d}-3}{2}}} \\
& \quad \leq \int_{\frac{\operatorname{dist}^{2}(y, \partial U)}{T}}^{2 \frac{\operatorname{dist}^{2}(y, \partial U)}{T}} e^{-\frac{s}{8}} s^{\frac{\mathrm{d}-3}{2}} d s \leq C_{2} e^{-\frac{\operatorname{dist}^{2}(y, \partial U)}{8 T}}\left(\frac{\operatorname{dist}^{2}(y, \partial U)}{T}\right)^{\frac{\mathrm{d}-3}{2}}
\end{aligned}
\]
and, by an integration by parts,
\[
\int_{2 \frac{\operatorname{dist}^{2}(y, \partial U)}{T}}^{\infty} e^{-\frac{s}{8}} s^{\frac{\mathrm{d}-3}{2}} d s=8 e^{-\frac{\operatorname{dist}^{2}(y, \partial U)}{4 T}}\left(2 \frac{\operatorname{dist}^{2}(y, \partial U)}{T}\right)^{\frac{\mathrm{d}-3}{2}}+4(\mathrm{~d}-3) \int_{2 \frac{\operatorname{dist}^{2}(y, \partial U)}{T}}^{\infty} e^{-\frac{s}{8}} s^{\frac{\mathrm{d}-5}{2}} d s .
\]

If we consider only \(T \leq \operatorname{dist}^{2}(y, \partial U)\), then the last term in the right-hand side can be absorbed into the quantity of (A.11) and we conclude that
\[
\int_{\frac{\operatorname{dist}^{2}(y, \partial U)}{T}}^{\infty} e^{-\frac{s}{8}} s^{\frac{\mathrm{d}-3}{2}} d s \leq C e^{-\frac{\operatorname{dist}^{2}(y, \partial U)}{8 T}}\left(\frac{\operatorname{dist}^{2}(y, \partial U)}{T}\right)^{\frac{\mathrm{d}-3}{2}}
\]
Inserting into the above, this implies that for \(T \leq t_{*}\),
\[
\left|\int_{U} f^{2}(T, x) \eta(x)\right| \leq C\|f(T, \cdot)\|_{L^{\infty}(\operatorname{supp} \eta)} \operatorname{dist}(y, \partial U)^{-2} e^{-\frac{\operatorname{dist}^{2}(y, \partial U)}{8 T}} T^{\frac{3-\mathrm{d}}{2}} .
\]
Choosing \(\eta\) to converge to \(\delta_{x_{0}}\) we deduce that
\[
\left|f\left(T, x_{0}\right)\right| \leq C \operatorname{dist}(y, \partial U)^{-2} e^{-\frac{\operatorname{dist}^{2}(y, \partial U)}{8 T}} T^{\frac{3-\mathrm{d}}{2}} .
\]
Since this is true for every \(t \leq t_{*}\) and every \(x_{0} \in U\) it follows that
\[
\int_{0}^{t_{*}}\|f(t, \cdot)\|_{L^{\infty}(U)} d t \leq C \operatorname{dist}(y, \partial U)^{-2} \int_{0}^{\min \left(1, \operatorname{dist}^{2}(y, \partial U)\right)} e^{-\frac{\operatorname{dist}^{2}(y, \partial U)}{8 t}} t^{\frac{3-\mathrm{d}}{2}} d t .
\]

With the change of variables \(s=t / \operatorname{dist}^{2}(y, \partial U)\), we are led to
\[
\int_{0}^{t_{*}}\|f(t, \cdot)\|_{L^{\infty}} d t \leq C \operatorname{dist}(y, \partial U)^{3-\mathrm{d}}
\]
This is \(\leq \mathrm{g}(\operatorname{dist}(y, \partial U))\) if \(\operatorname{dist}(y, \partial U) \leq 1\). If \(\operatorname{dist}(y, \partial U) \geq 1\) we do not perform the change of variables but instead bound the integral by \(\int_{0}^{1} \exp \left(-\frac{1}{8 t}\right) t^{\frac{3-\mathrm{d}}{2}} d t \leq C\) and find \(\operatorname{dist}(y, \partial U)^{-2} \leq\) \(C\). We conclude that
\[
\int_{0}^{t_{*}}\|f\|_{L^{\infty}(U)} \leq C(\max (\mathrm{~g}(\operatorname{dist}(y, \partial U), 1)) .
\]

Step 2: Bound on \(\left[t_{*},+\infty\right)\). We use that \(\widetilde{w}=\mathrm{c}_{\mathrm{d}} \Phi_{t} *\left(\delta_{y}-\mu\right)\) and \(w=\mathrm{c}_{\mathrm{d}} p_{t} *\left(\delta_{y}-\mu\right)\) with \(p_{t}\) the Neumann heat kernel as above that satisfies (A.9). It follows that
\[
\left|\int_{t_{*}}^{1}\|\widetilde{w}-w\|_{L^{\infty}(U)} d t\right| \leq C \int_{t_{*}}^{1} t^{-\frac{\mathrm{d}}{2}} d t \leq C \begin{cases}t_{*}^{1-\frac{\mathrm{d}}{2}} & \text { if } \mathrm{d} \geq 3 \\ -\log t_{*} & \text { if } \mathrm{d}=2 .\end{cases}
\]
On the other hand we may write, with \(u\) as in (A.3),
\[
\begin{aligned}
\int_{1}^{\infty} \widetilde{w} d t & =\mathrm{c}_{\mathrm{d}} \int_{1}^{\infty} \int_{U} \Phi_{t}(x-z)\left(\delta_{y}-\mu\right)(z)=-\int_{1}^{\infty} \int_{\mathbb{R}^{\mathrm{d}}} \Phi_{t}(x-z) \Delta u(z, y) d t \\
=-\int_{1}^{\infty} \int_{\mathbb{R}^{\mathrm{d}}} \Delta \Phi_{t}(x-z) u(z, y) d t & =-\int_{1}^{\infty} \int_{\mathbb{R}^{\mathrm{d}}} \partial_{t} \Phi_{t}(x-z) u(z, y) d t d z \\
=\int_{\mathbb{R}^{\mathrm{d}}} \Phi_{1}(x-z) u(z, y) d z & =\frac{1}{(4 \pi)^{\frac{\mathrm{d}}{2}}} \int_{\mathbb{R}^{\mathrm{d}}} \exp \left(-\frac{|x-z|^{2}}{4}\right) u(z, y) d z \leq C .
\end{aligned}
\]
In the same way, we find
\[
\begin{aligned}
\int_{1}^{\infty} w d t=-\int_{1}^{\infty} \int_{U} p_{t}(x-z) \Delta G_{U}(z, y) d t= & \int_{U} p_{1}(x-z) G_{U}(z, y) d z \\
& \leq C \int_{U} \exp \left(-\frac{|x-z|^{2}}{4}\right) G_{U}(z, y) d z \leq C
\end{aligned}
\]
by using the bound \(G_{U}(z, y) \leq C \mathrm{~g}(z-y)\).
Combining all these results and using the definition of \(t_{*}\), it follows that
\[
\sup _{x \in U}\left|G_{U}(x, y)-u(x, y)\right| \leq C(\max (\mathrm{~g}(\operatorname{dist}(y, \partial U)), 1))
\]
from which we deduce the result. \(\square\)

\section*{Appendix B. Auxiliary results on the energies}

We gather in this appendix some results that are similar to [PS, LS2]. The notation is as in Section 2.
B.1. Monotonicity results. We need the following result adapted from [PS, LS2] which expresses a monotonicity with respect to the truncation parameter.

