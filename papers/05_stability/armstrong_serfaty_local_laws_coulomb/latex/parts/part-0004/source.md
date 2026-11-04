Lemma B.1. Let u solve
\[
-\Delta u=\mathrm{c}_{\mathrm{d}}\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mu\right) \quad \text { in } U,
\]
and let \(u_{\vec{\alpha}}, u_{\vec{\eta}}\) be as in (2.15). Assume \(\alpha_{i} \leq \eta_{i}\) for each \(i\). Letting \(I_{N}\) denote \(\left\{i, \alpha_{i} \neq \eta_{i}\right\}\), assume that for each \(i \in I_{N}\) we have \(B\left(x_{i}, \eta_{i}\right) \subseteq U\) (or \(\frac{\partial u}{\partial \nu}=0\) on \(\partial U \cap B\left(x_{i}, \eta_{i}\right)\) and \(U\) is convex). Then
\[
\begin{aligned}
& \int_{U}\left|\nabla u_{\vec{\eta}}\right|^{2}-\mathrm{c}_{\mathrm{d}} \sum_{i=1}^{N} \mathrm{~g}\left(\eta_{i}\right)-2 \mathrm{c}_{\mathrm{d}} \sum_{i=1}^{N} \int_{U} \mathbf{f}_{\eta_{i}}\left(x-x_{i}\right) d \mu \\
& \quad-\left(\int_{U}\left|\nabla u_{\vec{\alpha}}\right|^{2}-\mathrm{c}_{\mathrm{d}} \sum_{i=1}^{N} \mathrm{~g}\left(\alpha_{i}\right)-2 \mathrm{c}_{\mathrm{d}} \sum_{i=1}^{N} \int_{U} \mathbf{f}_{\alpha_{i}}\left(x-x_{i}\right) d \mu\right) \leq 0,
\end{aligned}
\]
with equality if the \(B\left(x_{i}, \eta_{i}\right)\) 's are disjoint from all the other \(B\left(x_{j}, \eta_{j}\right)\) 's for each \(i \in I_{N}\). Moreover, if \(\eta_{i} \geq \widetilde{\mathrm{r}}_{i}\) for each \(i\), and \(\eta_{i}=\widetilde{\mathrm{r}}_{i}=\frac{1}{4}\) if \(\operatorname{dist}\left(x_{i}, \partial \Omega \backslash \partial U\right) \leq \frac{1}{2}\), we have
\[
\begin{aligned}
& \sum_{\substack{i, x_{i}, x_{j} \in \Omega, i \neq j, \operatorname{dist}\left(x_{i}, \partial \Omega \backslash \partial U\right) \geq 1, \operatorname{dist}\left(x_{j}, \partial \Omega \backslash \partial U\right) \geq 1}}\left(\mathrm{~g}\left(x_{i}-x_{j}\right)-\mathrm{g}\left(\eta_{i}\right)\right)_{+} \\
& \leq \mathrm{F}^{\Omega}\left(X_{N}, U\right)-\frac{1}{2 \mathrm{c}_{\mathrm{d}}}\left(\int_{\Omega}\left|\nabla u_{\vec{\eta}}\right|^{2}-\mathrm{c}_{\mathrm{d}} \sum_{i, x_{i} \in \Omega} \mathrm{~g}\left(\eta_{i}\right)-2 \mathrm{c}_{\mathrm{d}} \sum_{i, x_{i} \in \Omega} \int_{U} \mathbf{f}_{\eta_{i}}\left(x-x_{i}\right) d \mu\right) .
\end{aligned}
\]
Proof. For any \(\alpha \leq \eta\), let us denote \(\mathbf{f}_{\alpha, \eta}\) for \(\mathbf{f}_{\alpha}-\mathbf{f}_{\eta}\) and note that \(\mathbf{f}_{\alpha, \eta}\) vanishes outside \(B(0, \eta)\) and
\[
\mathrm{g}(\eta)-\mathrm{g}(\alpha) \leq \mathbf{f}_{\alpha, \eta} \leq 0
\]
while, in view of (2.13)
\[
-\Delta \mathbf{f}_{\alpha, \eta}=\mathrm{c}_{\mathrm{d}}\left(\delta_{0}^{(\eta)}-\delta_{0}^{(\alpha)}\right) .
\]
Using the fact that from (2.15) we have
\[
u_{\vec{\eta}}(x)-u_{\vec{\alpha}}(x)=\sum_{i \in I_{N}} \mathbf{f}_{\alpha_{i}, \eta_{i}}\left(x-x_{i}\right),
\]
we may compute
\[
\begin{aligned}
T & :=\int_{U}\left|\nabla u_{\vec{\eta}}\right|^{2}-\int_{U}\left|\nabla u_{\vec{\alpha}}\right|^{2}=2 \int_{U}\left(\nabla u_{\vec{\eta}}-\nabla u_{\vec{\alpha}}\right) \cdot \nabla u_{\vec{\alpha}}+\int_{U}\left|\nabla u_{\vec{\eta}}-\nabla u_{\vec{\alpha}}\right|^{2} \\
& =2 \sum_{i \in I_{N}} \int_{U} \nabla \mathbf{f}_{\alpha_{i}, \eta_{i}}\left(x-x_{i}\right) \cdot \nabla u_{\vec{\alpha}}+\sum_{i, j \in I_{N}} \int_{U} \nabla \mathbf{f}_{\alpha_{i}, \eta_{i}}\left(x-x_{i}\right) \cdot \nabla \mathbf{f}_{\alpha_{j}, \eta_{j}}\left(x-x_{j}\right) .
\end{aligned}
\]
If \(B\left(x_{i}, \eta_{i}\right) \subseteq U\) the function \(\mathbf{f}_{\alpha_{i}, \eta_{i}}\left(x-x_{i}\right)\) vanishes on \(\partial U\), and we can integrate by parts without getting any boundary contribution. If not but we instead assume \(\frac{\partial u}{\partial \nu}=0\) and \(U\) convex, then in view of (2.15) and the definition of \(\mathbf{f}_{\alpha, \eta}\), the boundary term contributions are
\[
\sum_{i \in I_{N}} \int_{\partial U} \mathbf{f}_{\alpha_{i}, \eta_{i}}\left(x-x_{i}\right) \sum_{j \in I_{N}}\left(-\frac{\partial \mathbf{f}_{\alpha_{j}}}{\partial \nu}\left(x-x_{j}\right)-\frac{\partial \mathbf{f}_{\eta_{j}}}{\partial \nu}\left(x-x_{j}\right)\right) .
\]
Since \(\mathbf{f}_{\alpha}\) is always radial nonincreasing and since we consider \(U\) which is convex, the outer normal derivatives involved are always nonpositive, and since \(\mathbf{f}_{\alpha, \eta} \leq 0\), these boundary contributions are \(\leq 0\).

With the help of (B.1) and (B.4) we thus obtain in all cases
\[
\begin{aligned}
T \leq & 2 \mathrm{c}_{\mathrm{d}} \sum_{i \in I_{N}} \int_{U} \mathbf{f}_{\alpha_{i}, \eta_{i}}\left(x-x_{i}\right)\left(\sum_{j=1}^{N} \delta_{x_{j}}^{\left(\alpha_{j}\right)}-d \mu\right)+\mathrm{c}_{\mathrm{d}} \sum_{i, j \in I_{N}} \int_{U} \mathbf{f}_{\alpha_{i}, \eta_{i}}\left(x-x_{i}\right)\left(\delta_{x_{j}}^{\left(\eta_{j}\right)}-\delta_{x_{j}}^{\left(\alpha_{j}\right)}\right) \\
= & \mathrm{c}_{\mathrm{d}} \sum_{i \in I_{N}} \int_{U} \mathbf{f}_{\alpha_{i}, \eta_{i}}\left(x-x_{i}\right)\left(\sum_{j=1}^{N} \delta_{x_{j}}^{\left(\alpha_{j}\right)}+\delta_{x_{j}}^{\left(\eta_{j}\right)}\right)-2 \mathrm{c}_{\mathrm{d}} \sum_{i \in I_{N}} \int_{\alpha_{i}, \eta_{i}}\left(x-x_{i}\right) d \mu \\
= & \sum_{j=1}^{N} \sum_{i \in I_{N}, i \neq j} \mathrm{c}_{\mathrm{d}} \int_{\mathbb{R}^{\mathrm{d}}} \mathbf{f}_{\alpha_{i}, \eta_{i}}\left(x-x_{i}\right) d\left(\delta_{x_{j}}^{\left(\alpha_{j}\right)}+\delta_{x_{j}}^{\left(\eta_{j}\right)}\right)+\mathrm{c}_{\mathrm{d}} \sum_{i \in I_{N}} \int_{\mathbb{R}^{\mathrm{d}}} \mathbf{f}_{\alpha_{i}, \eta_{i}}\left(x-x_{i}\right) d\left(\delta_{x_{i}}^{\left(\alpha_{i}\right)}+\delta_{x_{i}}^{\left(\eta_{i}\right)}\right) \\
& -2 \mathrm{c}_{\mathrm{d}} \sum_{i \in I_{N}} \int_{U} \mathbf{f}_{\alpha_{i}, \eta_{i}}\left(x-x_{i}\right) d \mu .
\end{aligned}
\]
Since \(\mathbf{f}_{\alpha_{i}, \eta_{i}} \leq 0\), the first term in the right-hand side is nonpositive, and is zero if the \(B\left(x_{i}, \eta_{i}\right)\) 's with \(i \in I_{N}\) are disjoint from the other balls. For the diagonal terms, we note that
\[
\int_{U} \mathbf{f}_{\alpha_{i}, \eta_{i}}\left(x-x_{i}\right)\left(\delta_{x_{i}}^{\left(\alpha_{i}\right)}+\delta_{x_{i}}^{\left(\eta_{i}\right)}\right)=-\left(\mathrm{g}\left(\alpha_{i}\right)-\mathrm{g}\left(\eta_{i}\right)\right)
\]
by definition of \(\mathbf{f}_{\alpha, \eta}\) and the fact that \(\delta_{0}^{(\alpha)}\) is a measure of mass 1 on \(\partial B(0, \alpha)\). Since \(\mathbf{f}_{\alpha_{i}, \eta_{i}}=\) \(\mathbf{f}_{\alpha_{i}}-\mathbf{f}_{\eta_{i}}\) this finishes the proof of (B.2).

We may next apply this in \(\Omega\) to \(u\) solution of (2.22) with \(\eta_{i}=\widetilde{\mathrm{r}}_{i}\) and \(\alpha_{i} \leq \widetilde{\mathrm{r}}_{i}\) with \(\alpha_{i}=\widetilde{\mathrm{r}}_{i}\) when \(\operatorname{dist}\left(x_{i}, \partial \Omega \backslash \partial U\right) \leq 1\). With this choice, by definition of \(\widetilde{\mathrm{r}}_{i}\) in (2.23) we are sure that \(B\left(x_{i}, \eta_{i}\right)\) does not intersect any \(B\left(x_{j}, \eta_{j}\right)\) if \(i \in I_{N}\) and \(j \neq i\). We are thus in the equality case and in view of the definition (2.24) we find that
\[
\mathrm{F}^{\Omega}\left(X_{N}, U\right)=\frac{1}{2 \mathrm{c}_{\mathrm{d}}}\left(\int_{\Omega}\left|\nabla u_{\alpha}\right|^{2}-\mathrm{c}_{\mathrm{d}} \sum_{i, x_{i} \in \Omega} \mathrm{~g}\left(\alpha_{i}\right)\right)-\sum_{i, x_{i} \in \Omega} \int_{U} \mathbf{f}_{\alpha_{i}}\left(x-x_{i}\right) d \mu(x)+\sum_{i, x_{i} \in \Omega} \mathrm{~h}\left(x_{i}\right) .
\]

We now define \(\mathrm{g}_{\eta}=\min (\mathrm{g}, \mathrm{g}(\eta))\) and note that \(\mathbf{f}_{\alpha, \eta}=\mathrm{g}_{\eta}-\mathrm{g}_{\alpha}\). To prove (B.3) we apply again the previous result in \(\Omega\) to the same \(u\) with \(\alpha_{i}\) as above, and this time \(\eta_{i} \geq \widetilde{\mathrm{r}}_{i}\) with equality if \(\operatorname{dist}\left(x_{i}, \partial \Omega \backslash \partial U\right) \leq \frac{1}{2}\). We return to the nonpositive first term in the right-hand side of (B.5) and bound it above and below by
\[
\begin{aligned}
& \mathrm{c}_{\mathrm{d}} \sum_{i \neq j}\left(\mathrm{~g}_{\eta_{i}}\left(\left|x_{i}-x_{j}\right|+\alpha_{j}\right)-\mathrm{g}\left(\left|x_{i}-x_{j}\right|-\alpha_{j}\right)\right)_{-} \leq \sum_{i \neq j} \mathrm{c}_{\mathrm{d}} \int_{\mathbb{R}^{\mathrm{d}}} \mathbf{f}_{\alpha_{i}, \eta_{i}}\left(x-x_{i}\right) d \delta_{x_{j}}^{\left(\alpha_{j}\right)} \\
& \leq \sum_{i \neq j} \mathrm{c}_{\mathrm{d}} \int_{\mathbb{R}^{\mathrm{d}}}\left(\mathrm{~g}_{\eta_{i}}\left(x-x_{i}\right)-\mathrm{g}_{\alpha_{i}}\left(x-x_{i}\right)\right) d \delta_{x_{j}}^{\left(\alpha_{j}\right)} \leq \sum_{i \neq j} \mathrm{c}_{\mathrm{d}} \int_{\mathbb{R}^{\mathrm{d}}}\left(\mathrm{~g}\left(\eta_{i}\right)-\mathrm{g}_{\alpha_{i}}\left(\left|x_{i}-x_{j}\right|+\alpha_{j}\right)\right)_{-},
\end{aligned}
\]
where we used the fact that \(\mathrm{g}_{\alpha}\) is radial decreasing. Combining the previous relations, we find
\[
\begin{aligned}
& \mathrm{c}_{\mathrm{d}} \sum_{x_{i}, x_{j} \in \Omega, i \neq j}\left(\mathrm{~g}_{\alpha_{i}}\left(\left|x_{i}-x_{j}\right|+\alpha_{j}\right)-\mathrm{g}\left(\eta_{i}\right)\right)_{+} \\
& \quad \leq\left(\int_{\Omega}\left|\nabla u_{\vec{\alpha}}\right|^{2}-\mathrm{c}_{\mathrm{d}} \sum_{i, x_{i} \in \Omega} \mathrm{~g}\left(\alpha_{i}\right)-2 \mathrm{c}_{\mathrm{d}} \sum_{i, x_{i} \in \Omega} \int_{U} \mathbf{f}_{\alpha_{i}}\left(x-x_{i}\right) d \mu\right) \\
& \quad-\left(\int_{\Omega}\left|\nabla u_{\vec{\eta}}\right|^{2}-\mathrm{c}_{\mathrm{d}} \sum_{i, x_{i} \in \Omega} \mathrm{~g}\left(\eta_{i}\right)-2 \mathrm{c}_{\mathrm{d}} \sum_{i, x_{i} \in \Omega} \int_{U} \mathbf{f}_{\eta_{i}}\left(x-x_{i}\right) d \mu\right) .
\end{aligned}
\]
Letting all \(\alpha_{i} \rightarrow 0\) if \(\operatorname{dist}\left(x_{i}, \partial \Omega \backslash \partial U\right) \geq 1\) we find \(\mathrm{F}^{\Omega}\left(X_{N}, U\right)\) in the right-hand side in view of (B.6) (up to \(\left.\sum \mathrm{h}\left(x_{i}\right)\right)\) and \(\mathrm{c}_{\mathrm{d}} \sum\left(\mathrm{g}\left(\left|x_{i}-x_{j}\right|\right)-\mathrm{g}\left(\eta_{i}\right)\right)_{+}\)in the left-hand side. This finishes the proof. \(\square\)
B.2. Local energy controls. We now show how the quantities based on F control the energy and the number of points locally. We will state all the results for \(\mathrm{F}^{\Omega}\) and \(\widetilde{\widetilde{r}}\), of course it implies them also for F and \(\widehat{\mathrm{r}}\).

The following result shows that despite the cancellation between the two possibly very large terms \(\int_{\mathbb{R}^{\mathrm{d}}}\left|\nabla u_{\vec{\eta}}\right|^{2}\) and \(\mathrm{c}_{\mathrm{d}} \sum_{i=1}^{N} \mathrm{~g}\left(\eta_{i}\right)\), when choosing \(\eta_{i}=\mathrm{r}_{i}\) we may control each of these two terms by the energy. It is adapted from [LS2, Lemma 2.7].

Lemma B.2. There exist \(C>0\) depending only on d and \(\|\mu\|_{L^{\infty}}\) such that for any configuration \(X_{N}\) in \(U\) and \(u\) corresponding via (2.22), and for any \(\Omega \subseteq U\),
\[
\sum_{i, x_{i} \in \Omega} \mathrm{~g}\left(\widetilde{\widetilde{r}}_{i}\right) \leq 2 \mathrm{~F}^{\Omega}\left(X_{N}, U\right)+C \#\left(\left\{X_{N}\right\} \cap \Omega\right)
\]
and
\[
\int_{\Omega}\left|\nabla u_{\widetilde{r}_{i}}\right|^{2} \leq 4 \mathrm{c}_{\mathrm{d}} \mathrm{~F}^{\Omega}\left(X_{N}, U\right)+C \#\left(\left\{X_{N}\right\} \cap \Omega\right)
\]
with \(\widetilde{\widetilde{r}}\) as in (2.25) and computed with respect to \(\Omega\).
Remark B.3. With the same proof, we can prove analogous results for \(\mathrm{H}_{U}\) and G.
Proof. Let us proceed as in Lemma B. 1 with \(\eta_{i}=\frac{1}{4} \min \left(1, \operatorname{dist}\left(x_{i}, \partial U \cap \Omega\right)\right)\) and \(\alpha_{i}=\widetilde{\mathrm{r}}_{i}\). We note that the assumptions of the lemma are verified in \(\Omega\) since the size of the balls intersecting \(\partial \Omega\) is not changed and \(\alpha_{i} \leq \eta_{i}\) for each \(i\). We obtain as in (B.5) that
\[
\begin{aligned}
T:=\int_{\Omega}\left|\nabla u_{\vec{\eta}}\right|^{2}- & c_{\mathrm{d}} \sum_{i, x_{i} \in \Omega} \mathrm{~g}\left(\eta_{i}\right)-2 \mathrm{c}_{\mathrm{d}} \int_{\Omega} \mathbf{f}_{\eta_{i}}\left(x-x_{i}\right) d \mu \\
& \quad-\left(\int_{\Omega}\left|\nabla u_{\vec{\alpha}}\right|^{2}-\mathrm{c}_{\mathrm{d}} \sum_{i=1}^{N} \mathrm{~g}\left(\alpha_{i}\right)-2 \mathrm{c}_{\mathrm{d}} \int_{\Omega} \mathbf{f}_{\alpha_{i}}\left(x-x_{i}\right) d \mu\right) \\
& \quad \leq \mathrm{c}_{\mathrm{d}} \sum_{i, j \neq i} \int_{\Omega} \mathbf{f}_{\alpha_{i}, \eta_{i}}\left(x-x_{i}\right)\left(\sum_{j} \delta_{x_{j}}^{\left(\alpha_{j}\right)}+\delta_{x_{j}}^{\left(\eta_{j}\right)}\right) .
\end{aligned}
\]

Assume first that \(x_{i}\) is such that \(\operatorname{dist}\left(x_{i}, \partial U \cap \Omega\right) \geq 1\) and \(\widetilde{\breve{r}}_{i}<1 / 20\). Then \(\operatorname{dist}\left(x_{i}, \partial \Omega \backslash \partial U\right) \geq 1\) and \(\widetilde{\widetilde{r}}_{i}=\widetilde{\mathbf{r}}_{i}=\mathbf{r}_{i}=\frac{1}{4} \min _{j \neq i}\left|x_{i}-x_{j}\right|\), in view of the definitions of \(\widetilde{\mathbf{r}}_{i}\) and \(\widetilde{\mathbf{r}}_{i}\). Using that \(\mathbf{f}_{\alpha_{i}, \eta_{i}} \leq 0\) we may bound
\[
\int \mathbf{f}_{\alpha_{i}, \eta_{i}}\left(x-x_{i}\right) \sum_{j \neq i}\left(\delta_{x_{j}}^{\left(\alpha_{j}\right)}+\delta_{x_{j}}^{\left(\eta_{j}\right)}\right) \leq \int \mathbf{f}_{\alpha_{i}, \eta_{i}}\left(x-x_{i}\right) \sum_{j, x_{j} \text { nearest neighbor to } x_{i}} \delta_{x_{j}}^{\left(\alpha_{j}\right)} .
\]
We then note that \(\mathbf{f}_{\alpha_{i}, \eta_{i}}\left(x-x_{i}\right)=\mathrm{g}_{\eta_{i}}\left(x-x_{i}\right)-\mathrm{g}_{\alpha_{i}}\left(x-x_{i}\right) \leq \mathrm{g}\left(\eta_{i}\right)-\mathrm{g}_{\mathrm{r}_{i}}\left(x-x_{i}\right)\) (with the notation as in the previous proof) using the definition of \(\alpha_{i}\). For \(x_{j}\) nearest neighbor to \(x_{i}\) we have \(\left|x_{i}-x_{j}\right|=4 \mathrm{r}_{i}<1 / 5\), hence also \(\operatorname{dist}\left(x_{j}, \partial \Omega \backslash \partial U\right) \geq \frac{1}{2}\) by the triangle inequality, which implies by definition of \(\widetilde{\mathrm{r}}_{j}\) that \(\widetilde{\mathrm{r}}_{j} \leq \frac{1}{4} \min _{k \neq j}\left|x_{k}-x_{j}\right| \leq \mathrm{r}_{i}<1 / 20\). The support of \(\delta_{x_{j}}^{\left(\alpha_{j}\right)}=\delta_{x_{j}}^{\left(\widetilde{r}_{j}\right)}\) is thus contained in \(B\left(x_{i}, 5 \mathrm{r}_{i}\right)\), where \(\mathrm{gr}_{i}\left(x-x_{i}\right) \geq \mathrm{g}\left(5 \mathrm{r}_{i}\right)\) by monotonicity of g . We thus find that the right-hand side is bounded above in this case by
\[
\mathrm{g}\left(\eta_{i}\right)-\mathrm{g}\left(5 \mathrm{r}_{i}\right)=\mathrm{g}\left(\eta_{i}\right)-\mathrm{g}\left(5 \widetilde{\widetilde{r}}_{i}\right) .
\]
On the other hand, if \(\widetilde{\widetilde{r}}_{i} \geq 1 / 20\) then \(5 \widetilde{\mathrm{r}}_{i} \geq \eta_{i}\) and the same bound is true as well since the left-hand side is nonpositive. If \(\operatorname{dist}\left(x_{i}, \partial U \cap \Omega\right) \leq 1\) and \(\widetilde{\widetilde{r}}_{i}=\mathrm{r}_{i} \leq 1 / 20\) then the same reasoning as above applies. If on the contrary \(\operatorname{dist}\left(x_{i}, \partial U \cap \Omega\right) \leq 1\) and \(\widetilde{\widetilde{r}}_{i}<\mathbf{r}_{i}\), then \(\widetilde{\widetilde{r}}_{i}=\frac{1}{4} \operatorname{dist}\left(x_{i}, \partial U \cap \Omega\right)=\eta_{i}\) and \(\mathrm{g}\left(\eta_{i}\right)-\mathrm{g}\left(\widetilde{\mathrm{r}}_{i}\right) \geq 0\), so the result holds as well.

Summing over \(i\), we have thus obtained that
\[
T \leq c_{d} \sum_{i, x_{i} \in \Omega}\left(g\left(\eta_{i}\right)-g\left(5 \widetilde{\widetilde{r}}_{i}\right)\right) .
\]

On the other hand, by definition of \(T\) and choice of \(\alpha_{i}\) and \(\eta_{i}\), we may also write
\[
\begin{aligned}
T \geq-\int_{\Omega}\left|\nabla u_{\widetilde{r}_{i}}\right|^{2}+\mathrm{c}_{\mathrm{d}} & \sum_{i, x_{i} \in \Omega} \mathrm{~g}\left(\widetilde{\mathrm{r}}_{i}\right)+2 \mathrm{c}_{\mathrm{d}} \sum_{i, x_{i} \in \Omega} \int_{\Omega} \mathbf{f}_{\widetilde{r}_{i}}\left(x-x_{i}\right) d \mu \\
& \quad-2 \mathrm{c}_{\mathrm{d}} \sum_{i, x_{i} \in \Omega} \int_{\Omega} \mathbf{f}_{\eta_{i}}\left(x-x_{i}\right) d \mu-\mathrm{c}_{\mathrm{d}} \sum_{i, x_{i} \in \Omega} \mathrm{~g}\left(\eta_{i}\right) \\
& \quad \geq-2 \mathrm{c}_{\mathrm{d}}\left(\mathrm{~F}^{\Omega}\left(X_{N}, U\right)-\sum_{i, x_{i} \in \Omega} \mathrm{~h}\left(x_{i}\right)\right)-\mathrm{c}_{\mathrm{d}} \sum_{i, x_{i} \in \Omega} \mathrm{~g}\left(\eta_{i}\right) .
\end{aligned}
\]
Combining the two relations we deduce
\[
\mathrm{F}^{\Omega}\left(X_{N}, U\right)-\sum_{i, x_{i} \in \Omega} \mathrm{~h}\left(x_{i}\right) \geq-\sum_{i, x_{i} \in \Omega} \mathrm{~g}\left(\eta_{i}\right)+\frac{1}{2} \sum_{i, x_{i} \in \Omega} \mathrm{~g}\left(5 \widetilde{\widetilde{r}}_{i}\right)
\]
By definition of h (2.20) and choice of \(\eta_{i}\) we have \(\sum_{i, x_{i} \in \Omega} \mathrm{~h}\left(x_{i}\right)-\mathrm{g}\left(\eta_{i}\right) \geq-C \#\left(\left\{X_{N}\right\} \cap \Omega\right)\) and we deduce
\[
\sum_{i, x_{i} \in \Omega} \mathrm{~g}\left(\widetilde{\widetilde{r}}_{i}\right) \leq 2 \mathrm{~F}^{\Omega}\left(X_{N}, U\right)+C \#\left(\left\{X_{N}\right\} \cap \Omega\right)
\]
which proves (B.7). In addition, applying (B.3) (with simply zero left-hand side) with \(\eta_{i}=\widetilde{\widetilde{r}}_{i}\) we have
\[
\mathrm{F}^{\Omega}\left(X_{N}, U\right) \geq \frac{1}{2 \mathrm{c}_{\mathrm{d}}}\left(\int_{\Omega}\left|\nabla u_{\widetilde{r}_{i}}\right|^{2}-\mathrm{c}_{\mathrm{d}} \sum_{i, x_{i} \in \Omega} \mathrm{~g}\left(\widetilde{\mathrm{r}}_{i}\right)-2 \mathrm{c}_{\mathrm{d}} \sum_{i, x_{i} \in \Omega} \int_{\Omega}{\underset{\widetilde{\widetilde{r}}}{\tilde{r}}}_{i}\left(x-x_{i}\right) d \mu\right)
\]
hence (B.8) follows after rearranging terms and using (6.18). \(\square\)

We turn to showing how the energy controls the fluctuations. The next lemma is adapted from previous results, such as [RS]. The first result (B.10) allows to treat the case of an excess of points and control it using only the energy outside the set, while (B.9) allows to treat the case of a deficit of points and control it using only the energy inside the set. The last two results provide improvements when considering balls and using the energy in a larger set.

Lemma B. 4 (Control of charge discrepancies). Let \(X_{N}\) be a configuration in \(U\), let \(u\) be associated via (2.22), and let \(\Omega\) be a set of finite perimeter included in \(U\). We have
\[
\left|\min \left(\int_{\Omega} \sum_{i=1}^{N} \delta_{x_{i}}-\int_{\Omega} d \mu, 0\right)\right| \leq C\|\mu\|_{L^{\infty}}|\partial \Omega|+C|\partial \Omega|^{\frac{1}{2}}\left\|\nabla u_{\widetilde{\mathrm{r}}}\right\|_{L^{2}(\{x \in \Omega, \operatorname{dist}(x, \partial \Omega) \leq 1\})},
\]
with \(\widetilde{\widetilde{r}}\) computed with respect to any set containing \(\Omega\), and if in addition \(\Omega\) is at distance \(\geq 1\) from \(\partial U\),
\[
\max \left(\int_{\Omega} \sum_{i=1}^{N} \delta_{x_{i}}-\int_{\Omega} d \mu, 0\right) \leq C\|\mu\|_{L^{\infty}}|\partial \Omega|+C|\partial \Omega|^{\frac{1}{2}}\left\|\nabla u_{\widetilde{\mathrm{r}}}\right\|_{L^{2}(\{x \notin \Omega, \operatorname{dist}(x, \partial \Omega) \leq 1\})},
\]
where \(C\) depends only on d .
Let \(B_{R} \subseteq U\) be a ball of sidelength \(R>2\) and let
\[
D=\int_{B_{R}} \sum_{i=1}^{N} \delta_{x_{i}}-\int_{B_{R}} d \mu .
\]
If \(D \leq 0\) then
\[
\frac{D^{2}}{R^{\mathrm{d}-2}}\left|\min \left(1, \frac{D}{\|\mu\|_{L^{\infty}\left(B_{R}\right)} R^{\mathrm{d}}}\right)\right| \leq C \int_{B_{R}}\left|\nabla u_{\widetilde{\mathrm{r}}}\right|^{2},
\]
and if \(D \geq 0\) and \(B_{2 R} \subseteq U\)
\[
\frac{D^{2}}{R^{\mathrm{d}-2}} \min \left(1, \frac{D}{\|\mu\|_{L^{\infty}\left(B_{2 R}\right)} R^{\mathrm{d}}}\right) \leq C \int_{B_{2 R}}\left|\nabla u_{\widetilde{\mathrm{r}}}\right|^{2}
\]
where \(C\) depends only on d .
Proof. Let \(\chi\) be a smooth nonnegative function equal to 1 at distance \(\leq \frac{1}{2}\) from \(\Omega\) and vanishing at distance \(\geq 1\) from \(\Omega\) outside that set. Let \(\xi\) be a smooth nonnegative function equal to 1 for points in \(\Omega\) at distance \(\geq 1\) from \(\partial \Omega\), and vanishing outside \(\Omega\). Their gradient can be bounded by \(C\) and \(\|\nabla \chi\|_{L^{2}}\) and \(\|\nabla \xi\|_{L^{2}}\) can be bounded by \(C|\partial \Omega|^{\frac{1}{2}}\). Since \(\widetilde{\widetilde{r}}_{i} \leq \frac{1}{4}\) for each \(i\), we have
\[
\int \xi \sum_{i=1}^{N} \delta_{x_{i}}^{\left(\widetilde{r}_{i}\right)} \leq \int_{\Omega} \sum_{i=1}^{N} \delta_{x_{i}} \leq \int \chi \sum_{i=1}^{N} \delta_{x_{i}}^{\left(\widetilde{r}_{i}\right)} .
\]
Using (2.22), integrating by parts, using the fact that \(\partial_{\nu} u_{\widetilde{\mathrm{r}}}=0\) on \(\partial U\) and the Cauchy-Schwarz inequality, we find
\[
\left|\int_{\Omega} \chi d\left(\sum_{i=1}^{N} \delta_{x_{i}}^{\widetilde{\Upsilon}_{i}}-\mu\right)\right| \leq \frac{1}{\mathrm{c}_{\mathrm{d}}}\|\nabla \chi\|_{L^{2}}\left\|\nabla u_{\widetilde{\mathrm{r}}}\right\|_{L^{2}(\operatorname{supp} \nabla \chi)} \leq C|\partial \Omega|^{\frac{1}{2}}\left\|\nabla u_{\widetilde{\mathrm{r}}}\right\|_{L^{2}(\operatorname{supp} \nabla \chi)}
\]
and the same for \(\xi\). Meanwhile
\[
\left|\int_{\mathbb{R}^{d}}\left(\mathbf{1}_{\Omega}-\chi\right) d \mu\right| \leq C|\partial \Omega|\|\mu\|_{L^{\infty}}
\]
and the same for \(\xi\). Let us now first assume that \(\int_{\Omega} \sum_{i=1}^{N} \delta_{x_{i}}-\int_{\Omega} d \mu \geq 0\). Then in view of (B.13) and the above, we have
\[
\begin{aligned}
0 \leq \int_{\Omega} \sum_{i=1}^{N} \delta_{x_{i}}-\int_{\Omega} d \mu \leq \int_{\Omega} \chi\left(\sum_{i=1}^{N} \delta_{x_{i}}^{\widetilde{\widetilde{r}}_{i}}-d \mu\right) & +O\left(|\partial \Omega|\|\mu\|_{L^{\infty}}\right) \\
& \leq C|\partial \Omega|^{\frac{1}{2}}\left\|\nabla u_{\widetilde{\widetilde{r}}}\right\|_{L^{2}(\operatorname{supp} \nabla \chi)}+C|\partial \Omega|\|\mu\|_{L^{\infty}}
\end{aligned}
\]
In all cases, the result (B.10) follows. The proof of (B.9) is similar.
Let us now turn to (B.11) and (B.12), following [RS, Lemma 4.6]. We first consider the case that \(D>0\) and note that if
\[
R+\eta \leq t \leq T:=\min \left(2 R,\left((R+\eta)^{\mathrm{d}}+\frac{D}{C\|\mu\|_{L^{\infty}\left(B_{2 R}\right)}}\right)^{\frac{1}{\mathrm{~d}}}\right)
\]
with \(C\) well-chosen, we have
\[
\begin{aligned}
-\int_{\partial B_{t}} \frac{\partial u_{\widetilde{r}}}{\partial \nu} & \left.=-\int_{B_{t}} \Delta u_{\widetilde{r}}=\mathrm{c}_{\mathrm{d}} \int_{B_{t}}\left(\sum_{i=1}^{N} \delta_{x_{i}}^{\widetilde{\mathrm{r}}_{i}}\right)-d \mu\right) \\
& \geq \mathrm{c}_{\mathrm{d}}\left(D-\int_{B_{t} \backslash B_{R}} d \mu\right) \geq \mathrm{c}_{\mathrm{d}} D-C\|\mu\|_{L^{\infty}}\left(t^{\mathrm{d}}-R^{\mathrm{d}}\right) \geq \frac{\mathrm{c}_{\mathrm{d}}}{2} D,
\end{aligned}
\]
if we choose the same \(C\) in (B.14) depending only on d. By the Cauchy-Schwarz inequality, the previous estimate, and explicit integration, there holds
\[
\begin{aligned}
\int_{B_{2 R}}\left|\nabla u_{\widetilde{\mathrm{r}}}\right|^{2} & \geq \int_{R+\eta}^{T} \frac{1}{\left|\partial B_{t}\right|}\left(\int_{\partial B_{t}} \frac{\partial u_{\widetilde{\mathbf{r}}}}{\partial \nu}\right)^{2} d t \\
& \geq C D^{2} \int_{R+\eta}^{T} t^{-(\mathrm{d}-1)} d t=C D^{2}(\mathrm{~g}(R+\eta)-\mathrm{g}(T)),
\end{aligned}
\]
with \(C\) depending only on d. Inserting the definition of \(T\) and rearranging terms, one easily checks that we obtain (B.12). There remains to treat the case where \(D \leq 0\). This time, we let
\[
T \leq t \leq R-\eta, \quad T:=\left((R-\eta)^{\mathrm{d}}-\frac{D}{C\|\mu\|_{L^{\infty}\left(B_{R}\right)}}\right)^{\frac{1}{\mathrm{~d}}}
\]
and if \(C\) is well-chosen we have
\[
\begin{aligned}
-\int_{\partial B_{t}} \frac{\partial u_{\widetilde{r}}}{\partial \nu} & \left.=-\int_{B t} \Delta u_{\widetilde{\mathrm{r}}}=\mathrm{c}_{\mathrm{d}} \int_{B t}\left(\sum_{i=1}^{N} \delta_{x_{i}}^{\widetilde{\mathrm{r}}_{\mathrm{i}}}\right)-d \mu\right) \\
& \leq \mathrm{c}_{\mathrm{d}}\left(D+\int_{B_{R} \backslash B_{r}} d \mu\right) \leq \frac{\mathrm{c}_{\mathrm{d}}}{2} D
\end{aligned}
\]
and the rest of the proof is analogous, integrating from \(T\) to \(R-\eta\). \(\square\)

The next lemma is similar to [LS2, Prop. 2.5].

Lemma B.5. Let \(\varphi\) be a Lipschitz function in \(U\) with bounded support. Let \(\Omega\) be an open set with finite perimeter containing a 1-neighborhood of the support of \(\varphi\) in \(U\). For any configuration \(X_{N}\) in \(U\), letting \(u\) be defined as in (2.22) (resp. \(v\) as in (2.27)), we have
(B.15)
\[
\left|\int_{\mathbb{R}^{d}} \varphi\left(\sum_{i=1}^{N} \delta_{x_{i}}-d \mu\right)\right| \leq C\|\nabla \varphi\|_{L^{\infty}(\Omega)}\left(\left(|\partial \Omega|^{\frac{1}{2}}+|\Omega|^{\frac{1}{2}}\right)\left\|\nabla u_{\widetilde{\mathbf{r}}}\right\|_{L^{2}(\Omega)}+|\Omega|\|\mu\|_{L^{\infty}(\Omega)}\right),
\]
(and resp. the same with \(v_{\widetilde{\Upsilon}}\) in place of \(u_{\widetilde{\Upsilon}}\) ), where \(C\) depends only on d and \(\widetilde{\widetilde{r}}\) is computed with respect to any set containing \(\Omega\).

Proof. We may find \(\chi\) a smooth cutoff function equal to 1 in a 1/2-neighborhood of the support of \(\varphi\) and equal to 0 outside \(\Omega\), such that \(\int|\nabla \chi|^{2} \leq C|\partial \Omega|\). Integrating (2.22) against \(\chi\) we thus get
\[
\left|\int \chi\left(\sum_{i=1}^{N} \delta_{x_{i}}^{\widetilde{\Upsilon}_{i}}-d \mu\right)\right| \leq \frac{1}{\mathrm{c}_{\mathrm{d}}}\|\nabla \chi\|_{L^{2}}\left\|\nabla u_{\widetilde{\mathrm{r}}}\right\|_{L^{2}(\Omega)} \leq C|\partial \Omega|^{\frac{1}{2}}\left\|\nabla u_{\widetilde{\widetilde{r}}}\right\|_{L^{2}(\Omega)},
\]
where \(C\) depends only on d. It follows that letting \(\# I\) denote the number of balls \(B\left(x_{i}, \frac{1}{4}\right)\) intersecting \(\Omega\), we also have
\[
\# I \leq \int_{\Omega} d \mu+C|\partial \Omega|^{\frac{1}{2}}\left\|\nabla u_{\widetilde{\mathrm{r}}}\right\|_{L^{2}(\Omega)} .
\]
Secondly, integrating (2.22) against \(\varphi\), we have
\[
\left|\int_{U}\left(\sum_{i=1}^{N} \delta_{x_{i}}^{\widetilde{\widetilde{r}}_{i}}-d \mu\right) \varphi\right|=\frac{1}{\mathrm{c}_{\mathrm{d}}}\left|\int_{U} \nabla u_{\widetilde{\mathrm{r}}} \cdot \nabla \varphi\right| \leq C|\Omega|^{\frac{1}{2}}\|\nabla \varphi\|_{L^{\infty}}\left\|\nabla u_{\widetilde{\mathrm{r}}}\right\|_{L^{2}(\Omega)} .
\]
On the other hand, since by definition \(\widetilde{\widetilde{r}}_{i} \leq \frac{1}{4}\) for each \(i\), we have
\[
\left|\int_{U}\left(\sum_{i=1}^{N}\left(\delta_{x_{i}}-\delta_{x_{i}}^{\widetilde{\widetilde{r}}_{i}}\right)\right) \varphi\right| \leq \# I\|\nabla \varphi\|_{L^{\infty}} .
\]
Combining this with (B.17) and (B.16), we get the result. \(\square\)

\section*{Appendix C. Proof of the screening result}

The goal of this appendix is to prove the screening result of Propositions 4.1. This follows from adapting and optimizing the procedure from [SS2, RS, PS], in particular [PS] simplified to the Coulomb case.

Let us first informally describe thing for the outer screening. We will work with "electric fields" \(E\) which are meant to be gradients of the potentials \(u\) of (2.22) or \(w\) of (2.30), or more generally to satisfy relations of the form
\[
-\operatorname{div} E=\mathrm{c}_{\mathrm{d}}\left(\sum_{i=1}^{n} \delta_{x_{i}}-\mu\right) .
\]
A truncated version of \(E\) can be defined just as in (2.14): for any \(E\) satisfying a relation of the form (C.1) we let
\[
E_{\widetilde{\mathbf{r}}}=E-\sum_{i=1}^{n} \nabla \mathbf{f}_{\widetilde{r}_{i}}\left(x-x_{i}\right)
\]
where \(\widetilde{\mathrm{r}}_{i}\) is as in (2.23).
Assume we are given a configuration \(X\) (with unspecified number of points) in a hyperrectangle, together with its electric field \(E\), and assume roughly that we control well its energy near the boundary of a hyperrectangle \(Q_{T}\) of sidelengths close to \(T\). The goal of the screening is to modify the configuration \(X\) and the electric field \(E\) only outside of \(Q_{T-1}\) and to extend them to a "screened" configuration \(X^{0}\) and a "screened" electric field \(E^{0}\) in \(Q_{T+\ell} \in \mathcal{Q}_{T+\ell}\) in such a way that
\[
\begin{cases}-\operatorname{div} E^{0}=\mathrm{c}_{\mathrm{d}}\left(\sum_{p \in X^{0}} \delta_{p}-\mu\right) & \text { in } Q_{T+\ell} \cap U \\ E^{0} \cdot \nu=0 & \text { on } \partial\left(Q_{T+\ell} \cap U\right)\end{cases}
\]
This implies in particular that the screened system is neutral, i.e the number of points of \(X^{0}\) must be equal to \(\mu\left(Q_{T+\ell} \cap U\right)\). We note that in the Neumann case where \(\Omega\) can intersect \(\partial U\), the desired boundary condition is already satisfied for the original field on \(\partial U\), so there is no need to modify it near \(\partial U\).

The screened electric field \(E^{0}\) may not be a gradient, however thanks to Lemma 3.4 its energy provides an upper bound for computing \(\mathrm{F}\left(X^{0}, Q_{T+\ell} \cap U\right)\). The goal of the construction is to show that we can build \(E^{0}\) and \(X^{0}\) without adding too much energy to that of the original configuration, which will allow to bound \(\mathrm{F}\left(X^{0}, Q_{T+\ell} \cap U\right)\) in terms of \(\mathrm{H}_{U}(X, \Omega)\). In order to accomplish this, we will split the region to be filled into cells where we solve appropriate elliptic problems and estimate the energies by elliptic regularity estimates. In order to "absorb" and screen the effect of the possibly rough data on \(\partial Q_{T}\), we need a certain distance \(\ell\), which has to be large enough in terms of the energy of \(E\), this leads to the "screenability condition" bound on \(\ell\), as previously mentioned.
C.1. Finding a good boundary. We focus on the outer screening proof, the proof of the inner case is analogous (for details of what to do near the corners, one may refer to [RNS]).

Assume then that \(\Omega=Q_{R} \cap U\). Since \(U\) is assumed to be a disjoint union of parallel hyperrectangles, \(\Omega\) is itself a hyperrectangle.

We are given a configuration \(X_{n}\) in \(Q_{R} \cap U\) with \(\tilde{\ell} \geq \ell \geq C\), and \(u\) is as in (4.1)
We set \(E=\nabla u\) with the notation \(E_{\widetilde{\mathrm{r}}}\) defined in (C.2). We also let
\[
M:=\int_{\left(Q_{T+4} \backslash Q_{T-4}\right) \cap U}\left|\nabla u_{\widetilde{\widehat{r}}}\right|^{2} .
\]
By a pigeonhole principle, there exists a \(T \in[R-2 \widetilde{\ell}, R-\widetilde{\ell}]\) such that
\[
\begin{gathered}
M:=\int_{\left(Q_{T+4} \backslash Q_{T-4}\right) \cap U}\left|\nabla u_{\widetilde{r}}\right|^{2} \leq \frac{S\left(X_{n}\right)}{\widetilde{\ell}} \\
M_{\ell}:=\max _{x} \int_{\left(Q_{T+4} \backslash Q_{T-4}\right) \cap \square_{\ell}(x) \cap U}\left|\nabla u_{\widetilde{r}}\right|^{2} \leq S^{\prime}\left(X_{n}\right),
\end{gathered}
\]
resp. with \(Q_{T+4} \backslash Q_{T-4}\).
We recall that on \(\partial U\) we have a zero Neumann boundary condition for \(u\) so the desired final condition is already satisfied there.

By a mean value argument we can find \(\Gamma\) a piecewise affine boundary (with slopes in a given set, alternating only at distances bounded above and below) of a set containing \(Q_{T} \cap U\) and contained in \(Q_{T+1} \cap U\) such that
\[
\int_{\Gamma \cap U}\left|E_{\breve{r}}\right|^{2} \leq C M, \quad \sup _{x} \int_{\Gamma \cap Q(x, \ell) \cap U}\left|E_{\breve{r}}\right|^{2} \leq C M_{\ell} .
\]

We note that as soon as \(\widetilde{\ell}\) is large enough, we only consider regions at distance \(\geq 1\) from \(\partial \Omega\), so there is no difference between \(\widetilde{\mathrm{r}}\) and \(\widetilde{\widetilde{r}}\) there.

We take it to be the boundary relative to \(U\) of a set containing \(Q_{T} \cap U\) and contained in \(Q_{T+1} \cap U\), and we then complete it by a subset \(\Gamma^{\prime}\) of \(\partial U\) in such a way that \(\Gamma \cup \Gamma^{\prime}\) then encloses a closed domain of \(\bar{U} \cap \bar{Q}_{T}\). We also recall that by assumption \(U\) is a union of hyperrectangles and that \(\partial Q_{R}\) is parallel to the sides of \(U\). In all cases we denote by \(\mathcal{O}\) (like "old") the part of \(Q_{T+1} \cap U\) delimited by \(\Gamma \cup \Gamma^{\prime}\) and by \(\mathcal{N}\) (like "new") the set \(\Omega \backslash \mathcal{O}\). We keep \(X_{n}\) and \(E\) unchanged in \(\mathcal{O}\) and discard the points of \(X_{n}\) in \(\mathcal{N}\) to replace them by new ones. We note that the good boundary \(\Gamma\) may intersect some \(B\left(x_{i}, \widetilde{\mathrm{r}}_{i}\right)\) balls centered at points of \(X_{n}\). These balls will need to be "completed", i.e. the contributions of \(\delta_{x_{i}}^{\left(\widetilde{r}_{i}\right)} \mathbf{1}_{Q_{T} \backslash \mathcal{O}}\) to be retained.
C.2. Preliminary lemmas. We start with a series of preliminary results which will be the building blocks for the construction of \(E^{0}\).

Lemma C. 1 (Correcting fluxes on rectangles). Let \(H\) be a hyperrectangle of \(\mathbb{R}^{\mathrm{d}}\) with sidelengths in \([\ell, C \ell]\) with \(C\) depending only on d . Let \(g \in L^{2}(\partial H)\). Then there exists a constant \(C\) depending only d such that the mean zero solution of
\[
\begin{cases}-\Delta h=\int_{\partial H} g & \text { in } H \\ \partial_{\nu} h=g & \text { on } \partial H\end{cases}
\]
satisfies the estimate
\[
\int_{H}|\nabla h|^{2} \leq C \ell \int_{\partial H}|g|^{2} .
\]
Proof. This is [RS, Lemma 5.8]. \(\square\)

The next lemma serves to complete the smeared charges which were "cut" into two pieces by the choice of the good boundary. The proof can be deduced from an inspection of that of [PS, Lemma 6.6].

Lemma C. 2 (Completing charges near the boundary). Let \(\mathcal{R}\) be a hyperrectangle in \(\mathbb{R}^{\mathrm{d}}\) of center 0 and sidelengths in \([a, C a]\) with \(C\) depending only on d . Let \(F\) be a face of \(\mathcal{R}\). Let \(X_{n}\) be a configuration of points contained in an 1/4-neighborhood of \(F\). Let \(c\) be a constant such that
\[
c|F|=\mathrm{c}_{\mathrm{d}} \int_{\mathcal{R}} \sum_{i \in X_{\mathcal{R}}} \delta_{x_{i}}^{\left(\widetilde{\mathrm{r}}_{i}\right)} .
\]
The mean-zero solution to
\[
\begin{cases}-\Delta h=\mathrm{c}_{\mathrm{d}} \sum_{p \in X} \delta_{p}^{\left(\widetilde{r}_{p}\right)} & \text { in } \mathcal{R}, \\ \partial_{\nu} h=0 & \text { on } \partial \mathcal{R} \backslash F, \\ \partial_{\nu} h=c & \text { on } F\end{cases}
\]
satisfies
\[
\int_{\mathcal{R}}|\nabla h|^{2} \leq C\left(n^{2} a^{2-\mathrm{d}}+\sum_{i \neq j} \mathrm{~g}\left(x_{i}-x_{j}\right)+\sum_{i=1}^{n} \mathrm{~g}\left(\widetilde{\mathrm{r}}_{i}\right)\right)
\]
where \(C\) depends only on \(\mathrm{d}, a, b\).

Proof. We split \(h=u+v\) where
\[
\begin{cases}-\Delta u=\mathrm{c}_{\mathrm{d}} \sum_{i} \delta_{x_{i}}^{\left(\vec{r}_{i}\right)}-c & \text { in } \mathcal{R} \\ \partial_{\nu} u=0 & \text { on } \partial \mathcal{R},\end{cases}
\]
and
\[
\begin{cases}-\Delta v=c \left\lvert\, \frac{|F|}{|\mathcal{R}|}\right. & \text { in } \mathcal{R} \\ \partial_{\nu} v=0 & \text { on } \partial \mathcal{R} \backslash F \\ \partial_{\nu} v=c & \text { on } F .\end{cases}
\]
The \(v\) part is explicitly computable and has energy bounded by \(C c^{2} a^{\mathrm{d}} \leq C \# X^{2} a^{2-\mathrm{d}}\). For the \(u\) part, we observe that
\[
u=c_{d} \sum_{i} \int G_{\mathcal{R}}(x, y) \delta_{x_{i}}^{\left(\widetilde{r}_{i}\right)}(y)
\]
where \(G_{\mathcal{R}}(x, y)\) is the Neumann Green function of the hyperrectangle with background 1, as in Proposition A.1. Using the estimate (A.1), we have
\[
G_{\mathcal{R}}(x, y) \leq C \mathrm{~g}(x-y)
\]
hence we deduce the result. \(\square\)

\section*{C.3. Main proof.}

We let \(I_{\partial}\) be the indices corresponding to the points of \(X_{n}\) whose smeared charges touch \(\Gamma\), i.e.
\[
I_{\partial}=\left\{i \in[1, n]: B\left(x_{i}, \widetilde{\mathrm{r}}_{i}\right) \cap \Gamma \neq \varnothing\right\}
\]
and define
\[
n_{\mathcal{O}}=\# I_{\partial}+\#\left(\left\{i, x_{i} \in \mathcal{O}\right\} \backslash I_{\partial}\right) .
\]
The goal of the construction is to place an additional \(\mathrm{n}-n_{\mathcal{O}}\) points in \(\left(Q_{R} \cap U\right) \backslash \mathcal{O}\), where \(\mathrm{n}=\mu\left(Q_{R} \cap U\right)\).

Next, we partition \(\left(Q_{R} \cap U\right) \backslash \mathcal{O}\) into hyperrectangles \(H_{k}\) (or intersections of hyperrectangles with \(\left(Q_{R} \cap U\right) \backslash \mathcal{O}\) ) with sidelengths \(\in[\ell / C, C \ell]\) for some positive constant \(C>0\) (we note that we may always make sure in the construction of \(\Gamma\) that the shapes formed by \(H_{k} \backslash \mathcal{O}\) are nondegenerate) in such a way that letting \(m_{k}\) be the constant such that
\[
c_{\mathrm{d}} m_{k}\left|H_{k}\right|=\int_{\Gamma \cap \partial H_{k}} E_{\widetilde{r}} \cdot \nu-n_{k},
\]
with \(\nu\) denoting the outer unit normal to \(\mathcal{O}\) and
\[
n_{k}:=\mathrm{c}_{\mathrm{d}} \int_{H_{k}} \sum_{i \in I_{\partial}} \delta_{x_{i}^{\prime}}^{\left(\widetilde{\mathrm{r}}_{i}\right)},
\]
we have \(\int_{H_{K}}\left(\mu+m_{k}\right) \in \mathbb{N}\). This is possible if \(\left|m_{k}\right|<\frac{1}{2} m\) (recall \(\mu \geq m\) ) and can be done by constructing successive strips as in Lemma 3.2, as soon as \(\ell>C\) for some \(C>0\) depending only on d and \(m\).

We will give below a condition for \(\left|m_{k}\right|<\frac{1}{2} m\). Now define
\[
\widetilde{\mu}=\mu+\sum_{k} \mathbf{1}_{H_{k}} m_{k} .
\]

Since
\[
n_{\mathcal{O}}=-\frac{1}{\mathrm{c}_{\mathrm{d}}} \int_{\Gamma} E_{\widetilde{\mathrm{r}}} \cdot \nu+\frac{1}{\mathrm{c}_{\mathrm{d}}} \sum_{k} n_{k}+\int_{\mathcal{O}} d \mu
\]
and \(\mathrm{n}=\mu(\Omega)\), in view of (C.12) we may check that
\[
\int_{\mathcal{N}} \widetilde{\mu}=\mathrm{n}-n_{\mathcal{O}} .
\]

Step 1: Defining \(E^{0}\).
We define \(E_{\breve{\Upsilon}}^{0}\) as a sum \(E_{1}+E_{2}+E_{3}\), some of these terms being zero except for \(H_{k}\) that has some boundary in common with \(\Gamma\), then denoted \(F_{k}\).

The first vector field contains the contribution of the completion of the smeared charges belonging to \(I_{\partial}\). We let
\[
E_{1}:=\sum_{k} \mathbf{1}_{H_{k}} \nabla h_{1, k}
\]
where \(h_{1, k}\) is the solution of
\[
\begin{cases}\left.-\Delta h_{1, k}=\mathrm{c}_{\mathrm{d}} \sum_{i \in I_{\partial}} \delta_{x_{i}}^{\widetilde{r}_{i}}\right) & \text { in } H_{k}, \\ \partial_{\nu} h_{1, k}=0 & \text { on } \partial H_{k} \backslash \Gamma, \\ \partial_{\nu} h_{1, k}=\frac{-n_{k}}{\left|F_{k}\right|} & \text { on } F_{k},\end{cases}
\]
We note that the definition of \(n_{k}\) makes this equation solvable.
The second vector field is defined to be \(E_{2}=\sum_{k} \mathbf{1}_{H_{k}} \nabla h_{2, k}\) with
\[
\begin{cases}-\Delta h_{2, k}=\mathrm{c}_{\mathrm{d}} m_{k} & \text { in } H_{k}, \\ \partial_{\nu} h_{2, k}=g_{k} & \text { on } \partial H_{k},\end{cases}
\]
where we let \(g_{k}=0\) if \(H_{k}\) has no face in common with \(\Gamma\) and otherwise
\[
g_{k}=-E_{\breve{r}} \cdot \nu+\frac{n_{k}}{\left|F_{k}\right|}
\]
with \(E_{\widetilde{\Upsilon}} \cdot \vec{\nu}\) taken with respect to the outer normal to \(\mathcal{O}\). We note that this is solvable in view of (C.12) and the definitions of \(n_{i}\).

The third vector field consists in the potential generated by a sampled configuration \(Z_{\mathrm{n}-n_{\mathcal{O}}}\) in \(Q_{R} \cap U \backslash \mathcal{O}\) : we let \(E_{3}=\nabla h_{3}\) where \(h_{3}\) solves
\[
\begin{cases}-\Delta h_{3}=\mathrm{c}_{\mathrm{d}}\left(\sum_{j=1}^{\mathrm{n}-n_{\mathcal{O}}} \delta_{z_{j}}-\widetilde{\mu}\right) & \text { in } \mathcal{N} \\ \partial_{\nu} h_{3}=0 & \text { on } \partial \mathcal{N} .\end{cases}
\]
We note that this equation is solvable since (C.13) holds. We then define in \(\mathcal{N}, E_{\widetilde{\mathrm{r}}}^{0}=\) \(\left(E_{1}+E_{2}+E_{3}\right) \mathbf{1}_{\mathcal{N}}+E_{\widetilde{\mathrm{r}}} \mathbf{1}_{\mathcal{O}}\) and \(Y_{\mathrm{n}}=\left\{X_{n}, B\left(x_{i}, \widetilde{\mathrm{r}}_{i}\right) \cap \mathcal{O} \neq \varnothing\right\} \cup\left\{Z_{\mathrm{n}-n_{\mathcal{O}}}\right\}\) Finally, we let
\[
E^{0}=E_{\widehat{\mathbf{r}}}^{0}+\sum_{i=1}^{\mathrm{n}} \nabla \mathbf{f}_{\overline{\mathbf{r}}_{i}}\left(x-y_{i}\right)
\]
where the \(\overline{\mathrm{r}}_{i}\) are the minimal distances as in (2.23) of \(Y_{\mathrm{n}}\). Note that for the points near \(\Gamma\), these may not correspond to the previous minimal distances for the configuration \(X_{n}\) or \(Z_{\mathrm{n}-n_{\mathcal{O}}}\), which is why we use a different notation.

We note that the normal components are always constructed to be continuous across interfaces, so that no divergence is created there, and so \(E^{0}\) thus defined satisfies
\[
\begin{cases}-\operatorname{div} E^{0}=\mathrm{c}_{\mathrm{d}}\left(\sum_{i \in Y_{\mathrm{n}}} \delta_{y_{i}}-\mu\right) & \text { in } \Omega \\ E^{0} \cdot \nu=0 & \text { on } \partial \Omega .\end{cases}
\]

Step 2: Controlling \(m_{k}\). First we control the \(n_{k}\). The results of Lemma B. 4 allow to show that
\[
n_{k}^{2} \leq C \int_{H_{k}}\left|E_{\widehat{r}}\right|^{2} \leq C M_{\ell}, \quad \sum_{k} n_{k}^{2} \leq C M .
\]
We note that it follows in the same way that \(\# I_{\partial} \leq C M \leq C \frac{S\left(X_{n}\right)}{\tilde{\ell}}\) with (C.4).
To control \(m_{k}\) we write that in view of (C.12) and (C.6)
\[
\left|m_{k}\right| \leq C \ell^{-\mathrm{d}} \int_{\Gamma \cap \partial H_{k}}\left|E_{\tilde{\mathrm{r}}}\right|+\left|n_{k}\right| \ell^{-\mathrm{d}} .
\]
Using the Cauchy-Schwarz inequality we bound
\[
\int_{\Gamma \cap \partial H_{k}}\left|E_{\breve{r}}\right| \leq \ell^{\frac{\mathrm{d}-1}{2}} M_{\ell}^{\frac{1}{2}} .
\]
We conclude that
\[
\left|m_{k}\right| \leq C \ell^{-\frac{\mathrm{d}}{2}-\frac{1}{2}} M_{\ell}^{\frac{1}{2}}+C \ell^{-\mathrm{d}} M_{\ell}^{\frac{1}{2}} \leq C \ell^{-\frac{\mathrm{d}}{2}-\frac{1}{2}} M_{\ell}^{\frac{1}{2}} .
\]
The condition \(\left|m_{k}\right|<\frac{1}{2} m\) thus is implied by
\[
C M_{\ell}^{\frac{1}{2}} \ell^{\frac{-\mathrm{d}-1}{2}}<\frac{1}{2} m .
\]
This is the screenability condition (4.4). As an alternate, we can also bound
\[
\left|\int_{\mathcal{N}} \mu-\widetilde{\mu}\right| \leq C \sum_{k}\left|m_{k}\right| \ell^{\mathrm{d}} \leq C \ell^{\frac{\mathrm{d}}{2}-\frac{1}{2}} M^{\frac{1}{2}}+C M \leq C \ell^{\mathrm{d}-1}+C \frac{S\left(X_{n}\right)}{\widetilde{\ell}}
\]
in view of (C.6) and (C.4), thus completing the proof of (4.5). In the same way, using Cauchy-Schwarz, we may also write that
\[
m_{k}^{2} \leq C \ell^{-2 \mathrm{~d}} \int_{\Gamma \cap \partial H_{k}}\left|E_{\breve{\Upsilon}}\right|^{2} \ell^{\mathrm{d}-1}+C n_{k}^{2} \ell^{-2 \mathrm{~d}}
\]
and thus
\[
\int_{\mathcal{N}}(\mu-\widetilde{\mu})^{2} \leq C \sum_{k} m_{k}^{2} \ell^{\mathrm{d}} \leq C \ell^{-1} \int_{\Gamma}\left|E_{\widetilde{\mathrm{r}}}\right|^{2}+M \ell^{-\mathrm{d}} \leq C \frac{S\left(X_{n}\right)}{\widetilde{\ell} \ell}
\]
in view of (C.4) and (C.6), thus proving (4.6).
Step 3: Estimating the energy of \(E^{0}\). To estimate the energy of \(E^{0}\) we need to evaluate \(\int_{\Omega}\left|E_{\bar{\Gamma}}^{0}\right|^{2}\). First, for \(E_{1}\) we use Lemma C. 2 and combine it with (B.3) applied with \(\eta_{i}=\frac{1}{4}\) to bound \(\sum_{p \neq q} \mathrm{~g}(p-q)\) by the energy in a slightly larger set, thus we are led to
\[
\int_{\mathcal{N}}\left|\left(E_{1}\right)_{\breve{r}}\right|^{2} \leq C\left(\sum_{k} n_{k}^{2}+C M\right) \leq C M,
\]
where we have used (C.3), (C.18), and the geometric properties of \(H_{k}\).

For \(E_{2}\) we use Lemma C. 1 to get
\[
\int_{H_{k}}\left|E_{2}\right|^{2} \leq C \ell\left(\int_{\partial H_{k} \cap \Gamma}\left|E_{\widehat{\Upsilon}}\right|^{2}+C n_{k}^{2}\right) .
\]
Summing over \(k\) and using (C.6), we obtain
\[
\sum_{k} \int_{H_{k}}\left|E_{2}\right|^{2} \leq C \ell M .
\]
For \(E_{3}\) we use that, by definition of F,
\[
\int_{\Omega \backslash \mathcal{O}}\left|\nabla h_{3, \widehat{r}}\right|^{2} \leq 2 \mathrm{c}_{\mathrm{d}}\left(\mathrm{~F}\left(Z_{\mathrm{n}-n_{\mathcal{O}}}, \widetilde{\mu}, \mathcal{N}\right)-\sum_{j=1}^{\mathrm{n}-n_{\mathcal{O}}} \mathrm{h}\left(z_{j}\right)\right)+\mathrm{c}_{\mathrm{d}} \sum_{j=1}^{\mathrm{n}-n_{\mathcal{O}}} \mathrm{g}\left(\widehat{\mathrm{r}}_{j}\right)+C\left(\mathrm{n}-n_{\mathcal{O}}\right)
\]
since \(\int_{\mathbb{R}^{\mathrm{d}}}\left|\mathbf{f}_{\eta}\right| \leq C\) for each \(\eta\) (see (6.18)). Since \(E=E_{\widehat{\mathrm{r}}}=\nabla u_{\widetilde{\mathrm{r}}}\) in \(\mathcal{O}\), we deduce that
\[
\begin{aligned}
\int_{\Omega}\left|E_{\widetilde{\mathrm{r}}}^{0}\right|^{2} \leq & \int_{\mathcal{O}}\left|\nabla u_{\widetilde{\mathrm{r}}}\right|^{2}+C \ell M+C\left(2 \mathrm{c}_{\mathrm{d}}\left(\mathrm{~F}\left(Z_{\mathrm{n}-n_{\mathcal{O}}}, \widetilde{\mu}, \mathcal{N}\right)-\sum_{j=1}^{\mathrm{n}-n_{\mathcal{O}}} \mathrm{h}\left(z_{j}\right)\right)+\mathrm{c}_{\mathrm{d}} \sum_{j=1}^{\mathrm{n}-n_{\mathcal{O}}} \mathrm{g}\left(\widetilde{\mathrm{r}}_{j}\right)\right) \\
& +C\left(\mathrm{n}-n_{\mathcal{O}}\right) .
\end{aligned}
\]
To estimate \(\mathrm{F}\left(Y_{\mathrm{n}}, \mu, \Omega\right)\) we use Lemma 3.4, the definition of F and (B.3), which tells us that to go from \(\widetilde{\mathrm{r}}\) (with possibly intersecting balls) to \(\overline{\mathrm{r}}\), we just need to add the "new interactions" \(\sum_{(i, j) \in J} \mathrm{~g}\left(x_{i}-z_{j}\right)\). This yields
\[
\begin{aligned}
\mathrm{F} & \left(Y_{\mathrm{n}}, \Omega\right) \\
& \frac{1}{2 \mathrm{c}_{\mathrm{d}}} \int_{\mathcal{O}}\left|\nabla u_{\widetilde{\mathrm{r}}}\right|^{2}-\frac{1}{2} \sum_{i=1}^{\mathrm{n}} \mathrm{~g}\left(\widehat{\mathrm{r}}_{i}\right)-\sum_{i=1}^{\mathrm{n}} \int_{\Omega} \mathrm{f}_{\widehat{r}_{i}}\left(y-y_{i}\right) d \mu(y)+C \sum_{(i, j) \in J} \mathrm{~g}\left(x_{i}-z_{j}\right) \\
& +\sum_{j=1}^{\mathrm{n}-n_{\mathcal{O}}} \mathrm{h}\left(z_{j}\right)+C \ell M+C\left(\mathrm{~F}\left(Z_{\mathrm{n}-n_{\mathcal{O}}}, \widetilde{\mu}, \mathcal{N}\right)-\sum_{j=1}^{\mathrm{n}-n_{\mathcal{O}}} \mathrm{h}\left(z_{j}\right)\right)+C \sum_{j=1}^{\mathrm{n}-n_{\mathcal{O}}} \mathrm{g}\left(\widehat{\mathrm{r}}_{j}\right)+C\left(\mathrm{n}-n_{\mathcal{O}}\right)
\end{aligned}
\]
Since on the other hand
\[
\mathrm{H}_{U}\left(X_{n}, \Omega\right)=\frac{1}{2 \mathrm{c}_{\mathrm{d}}}\left(\int_{\Omega}\left|\nabla u_{\breve{\mathrm{r}}}\right|^{2}-\mathrm{c}_{\mathrm{d}} \sum_{i=1}^{n} \mathrm{~g}\left(\widetilde{\mathrm{r}}_{i}\right)\right)-\sum_{i=1}^{n} \int_{\Omega} \mathrm{f}_{\widetilde{r}_{i}}\left(x-x_{i}\right) d \mu(x)
\]
it follows that
\[
\begin{aligned}
& \mathrm{F}\left(Y_{\mathrm{n}}, \mu, \Omega\right)-\mathrm{H}_{U}\left(X_{n}, \Omega\right) \\
& \leq-\frac{1}{2 \mathrm{c}_{\mathrm{d}}} \int_{\Omega \backslash \mathcal{O}}\left|\nabla u_{\widetilde{r}}\right|^{2}+\frac{1}{2} \sum_{\left\{i \in\{1, \ldots, n\}: x_{i} \notin \mathcal{O}\right\}} \mathrm{g}\left(\widetilde{\mathrm{r}}_{i}\right)+C \sum_{j=1}^{\mathrm{n}-n_{\mathcal{O}}} \mathrm{g}\left(\widehat{\mathrm{r}}_{j}\right)+C \ell M \\
& \quad+C \mathrm{~F}\left(Z_{\mathrm{n}-n_{\mathcal{O}}}, \widetilde{\mu}, \mathcal{N}\right)+C \sum_{(i, j) \in J} \mathrm{~g}\left(x_{i}-z_{j}\right)+C\left(n-n_{\mathcal{O}}\right)+C\left(\mathrm{n}-n_{\mathcal{O}}\right)
\end{aligned}
\]

On the other hand, since \(\mathcal{O}\) contains \(Q_{T-4} \cap \Omega\), we have
\[
\begin{aligned}
& \frac{1}{2 \mathrm{c}_{\mathrm{d}}}\left(\mathrm{c}_{\mathrm{d}} \sum_{\left\{i \in\{1, \ldots, n\}: x_{i} \notin \mathcal{O}\right\}} \mathrm{g}\left(\widetilde{\mathrm{r}}_{i}\right)-\int_{\Omega \backslash \mathcal{O}}\left|\nabla u_{\breve{\mathrm{r}}}\right|^{2}\right) \\
& \quad \leq \frac{1}{2 \mathrm{c}_{\mathrm{d}}} \int_{\left(Q_{T+4} \backslash Q_{T-4}\right) \cap U}\left|\nabla u_{\widetilde{\mathrm{r}}}\right|^{2}+\frac{1}{2 \mathrm{c}_{\mathrm{d}}}\left(\mathrm{c}_{\mathrm{d}} \sum_{\left\{i \in\{1, \ldots, n\}: x_{i} \notin \mathcal{O}\right\}} \mathrm{g}\left(\widetilde{\mathrm{r}}_{i}\right)-\int_{\Omega \backslash Q_{T-4}}\left|\nabla u_{\widetilde{\mathrm{r}}}\right|^{2}\right) \\
& \quad \leq \frac{M}{2 \mathrm{c}_{\mathrm{d}}}+C\left(n-n_{\mathcal{O}}\right),
\end{aligned}
\]
where we bounded the second term in the right-hand side by using Lemma B. 1 to change \(\widetilde{\mathrm{r}}\) into \(\frac{1}{4}\) and then bounded \(\sum \mathrm{g}\left(\frac{1}{4}\right)\) for \(x_{i} \notin \mathcal{O}\) by the number of points not in \(\mathcal{O}\). We may also write using (B.7) and using that \(\widehat{\mathrm{r}}=\widetilde{\widetilde{\mathrm{r}}}\) in this case,
\[
\sum_{j=1}^{\mathrm{n}-n_{\mathcal{O}}} \mathrm{g}\left(\widehat{r}_{j}\right) \leq C\left(\mathrm{~F}\left(Z_{\mathrm{n}-n_{\mathcal{O}}}, \widetilde{\mu}, \mathcal{N}\right)+\left(\mathrm{n}-n_{\mathcal{O}}\right)\right) .
\]
Inserting (C.23) and (C.24) into (C.22) and using (C.4), we find
\[
\begin{aligned}
\mathrm{F}\left(Y_{\mathrm{n}}, \mu, \Omega\right) & -\mathrm{H}_{U}\left(X_{n}, \Omega\right) \\
& \leq C \ell \frac{S\left(X_{n}\right)}{\widetilde{\ell}}+C \mathrm{~F}\left(Z_{\mathrm{n}-n_{\mathcal{O}}}, \widetilde{\mu}, \mathcal{N}\right)+C \sum_{(i, j) \in J} \mathrm{~g}\left(x_{i}-z_{j}\right)+C\left(|n-\mathrm{n}|+\left|\mathrm{n}-n_{\mathcal{O}}\right|\right)
\end{aligned} .
\]
Using (4.5) and \(\mu(\mathcal{N}) \leq C \widetilde{\ell} R^{\mathrm{d}-1}\) allows to bound the last term on the right side, and then we get (4.7).

\section*{References}
\begin{itemize}
\item[] [AJ] A. Alastuey, B. Jancovici, On the classical two-dimensional one-component Coulomb plasma. J. Physique 42 (1981), no. 1, 1-12.
\item[] [ACO] G. Alberti, R. Choksi, F. Otto, Uniform Energy Distribution for an Isoperimetric Problem With Longrange Interactions. J. Amer. Math. Soc. 22, no 2 (2009), 569-605.
\item[] [AHM] Y. Ameur, H. Hedenmalm, N. Makarov, Fluctuations of eigenvalues of random normal matrices, Duke Math. J. 159 (2011), no. 1, 31-81.
\item[] [AOC] Y. Ameur, J. Ortega-Cerdà, Beurling-Landau densities of weighted Fekete sets and correlation kernel estimates, J. Funct. Anal. 263 (2012), no. 7, 1825-1861.
\item[] [ASm] S. Armstrong, C. Smart, Quantitative stochastic homogenization of convex integral functionals. Ann. Sci. Ec. Norm. Supér., 48 (2016) 423-481.
\item[] [AKM1] S. Armstrong, T. Kuusi, J.-C. Mourrat, Mesoscopic higher regularity and subadditivity in elliptic homogenization, Comm. Math. Phys. 347 (2016), 315-361.
\item[] [AKM2] S. Armstrong, T. Kuusi, J.-C. Mourrat, Stochastic homogenization and large scale regularity. Grundlehren der Mathematischen Wissenschaften, Springer-Nature, 2019.
\item[] [ASe] S. Armstrong, S. Serfaty, Thermal approximation of the equilibrium measure and obstacle problem, arXiv:1912.13018.
\item[] [BBNY1] R. Bauerschmidt, P. Bourgade, M. Nikula, H. T. Yau, Local density for two-dimensional onecomponent plasma, Comm. Math. Phys. 356 (2017), no. 1, 189-230.
\item[] [BBNY2] R. Bauerschmidt, P. Bourgade, M. Nikula, H. T. Yau, The two-dimensional Coulomb plasma: quasifree approximation and central limit theorem, Adv. Theor. Math. Phys. 23 (2019), no.4, 841-1002.
\item[] [BLS] F. Bekerman, T. Leblé, S. Serfaty, CLT for Fluctuations of \(\beta\)-ensembles with general potential, Elec. J. Proba 23 (2018), paper no. 115, 31 pp.
\item[] [BL] F. Bekerman, A. Lodhia, Mesoscopic central limit theorem for general \(\beta\)-ensembles, Ann. Inst. Henri Poincaré, Probabilités et Statistiques 54, No 4 (2018), 1917-1938.
\end{itemize}
[BodG] T. Bodineau, A. Guionnet, About the stationary states of vortex systems, Ann. Inst. H. Poinc. Probab. Statist. 35 (1999), no. 2, 205-237.
[BEY1] P. Bourgade, L. Erdös, H.-T. Yau, Universality of general \(\beta\)-ensembles, Duke Math. J. 163 (2014), no. 6, 1127-1190.
[BEY2] P. Bourgade, L. Erdös, H. T. Yau, Bulk Universality of General \(\beta\)-ensembles with non-convex potential. J. Math. Phys. 53, No. 9, (2012), 095221.
[BorG1] G. Borot, A. Guionnet, Asymptotic expansion of \(\beta\) matrix models in the one-cut regime, Comm. Math. Phys. 317 (2013), 447-483.
[BorG2] G. Borot, A. Guionnet, Asymptotic expansion of beta matrix models in the multi-cut regime, arXiv:1303.1045.
[CLMP] E. Caglioti, P. L. Lions, C. Marchioro, M. Pulvirenti, A Special Class of Stationary Flows for Two-Dimensional Euler Equations: A Statistical Mechanics Description. Comm. Math. Phys. 143, 501-525 (1992).
[CDR] A. Campa, T. Dauxois, S. Ruffo, Statistical mechanics and dynamics of solvable models with long-range interactions, Physics Reports 480 (2009), 57-159.
[CFRW] T. Can, P. J. Forrester, G. Téllez, P. Wiegmann, Exact and Asymptotic Features of the Edge Density Profile for the One Component Plasma in Two Dimensions, J. Stat. Phys. (2015) 158:1147-1180.
[CHM] D. Chafai, A. Hardy, M. Maida, Concentration for Coulomb gases and Coulomb transport inequalities, J. Funct. Anal. 275 (2018) 1447-1483.
[Ch] S. Chatterjee, Rigidity of the 3D Hierarchical Coulomb Gas, to appear in Prob. Theor. Rel. Fields.
[Dy] F. Dyson, Statistical theory of the energy levels of a complex system. Part I, J. Math. Phys. 3, 140-156 (1962); Part II, ibid. 157-185; Part III, ibid. 166-175
[EHL] M. Erbar, M. Huesmann, T. Leblé. The one-dimensional log-gas free energy has a unique minimiser, to appear in Comm. Pure Appl. Math.
[Fo] P. J. Forrester, Log-gases and random matrices. London Mathematical Society Monographs Series, 34. Princeton University Press, 2010.
[FV] S. Friedli, Y. Velenik, Statistical Mechanics of Lattice Systems: a Concrete Mathematical Introduction, Cambridge University Press , 2017.
[Fr] O. Frostman, Potentiel d'équilibre et capacité des ensembles avec quelques applications à la théorie des fonctions. Meddelanden Mat. Sem. Univ. Lund 3, 115 s (1935).
[GS] S. Ganguly, S. Sarkar, Ground states and hyperuniformity of hierarchical Coulomb gas in all dimensions, to appear in Prob. Theor. Rel. Fields.
[GaZ1] D. Garcia-Zelada, Concentration for Coulomb gases on compact manifolds. Elec. Comm. Prob. 24 (2019), paper no. 12.
[GaZ2] D. Garcia-Zelada, A large deviation principle for empirical measures on Polish spaces: Application to singular Gibbs measures on manifolds, arXiv:1703.02680, to appear in Ann. Inst. Henri Poincaré.
[GeZ] H. O. Georgii, H. Zessin, Large deviations and the maximum entropy principle for marked point random fields, Probab. Theory Related Fields, 96, No 2 (1993), 177-204.
[Gin] J. Ginibre, Statistical ensembles of complex, quaternion, and real matrices. J. Math. Phys. 6 (1965), 440-449.
[Gir] S. Girvin, Introduction to the fractional quantum Hall effect, Séminaire Poincaré 2, 54-74 (2004).
[GLM1] C. Gruber, C. Lugrin, P. Martin, Equilibrium properties of classical systems with long-range forces. BBGKY equation, neutrality, screening, and sum rules, J. Stat. Phys. 22, No 2, (1980), 193-236.
[GLM2] C. Gruber, C. Lugrin, P. Martin, Equilibrium equations for classical systems with long range forces and application to the one dimensional Coulomb gas, Helvetica Phys. Acta 51 (1978).
[GSC] P. Gyrya, L. Saloff-Coste. Neumann and Dirichlet heat kernels in inner uniform domains. Astérisque 336, Société Mathématique de France, 2011.
[Ja] B. Jancovici, Classical Coulomb systems: screening and correlations revisited. J. Statist. Phys. 80 (1995), no. 1-2, 445-459.
[JLM] B. Jancovici, J. Lebowitz, G. Manificat, Large charge fluctuations in classical Coulomb systems. J. Statist. Phys. 72 (1993), no. 3-4, 773-7.
[Jo] K. Johansson, On fluctuations of eigenvalues of random Hermitian matrices, Duke Math. J. 91 (1998), no. 1, 151-204.
[Ki] M. K. Kiessling, Statistical mechanics of classical particles with logarithmic interactions. Comm. Pure Appl. Math. 46 (1993), no. 1, 27-56.
[KS] M. K. Kiessling, H. Spohn, A note on the eigenvalue density of random matrices. Comm. Math. Phys. 199 (1999), no. 3, 683-695.
[LLW] G. Lambert, M. Ledoux, C. Webb, Quantitative normal approximation of linear statistics of \(\beta\) -ensembles, Annals Proba. 47 (2019), no. 5, 2619-2685.
[La] R. B. Laughlin, Elementary theory : the incompressible quantum fluid, in The quantum Hall effect, Prange, R. E. and Girvin, S.M. (Eds.), Springer, 1987.
[Le1] T. Leblé, Logarithmic, Coulomb and Riesz energy of point processes, J. Stat. Phys, 162 (4), (2016) 887-923.
[Le2] T. Leblé, Local microscopic behavior for 2D Coulomb gases, Probab. Theory Relat. Fields 169, No, 3-4, (2017), 931-976.
[LS1] T. Leblé, S. Serfaty, Large Deviation Principle for Empirical Fields of Log and Riesz gases, Inventiones Math. 210, No. 3, 645-757.
[LS2] T. Leblé, S. Serfaty, Fluctuations of Two-Dimensional Coulomb Gases, GAFA 28 (2018), no. 2, 443-508.
[LSZ] T. Leblé, S. Serfaty, O. Zeitouni, Large deviations for the two-dimensional two-component plasma. Comm. Math. Phys. 350 (2017), no. 1, 301-360.
[LewLi] M. Lewin, E. H. Lieb, Improved Lieb-Oxford exchange-correlation inequality with gradient correction, Phys. Rev. A, 91 (2015), p. 022507.
[LLS] M. Lewin, E. H. Lieb, R. Seiringer, A floating Wigner crystal with no boundary charge fluctuations, Phys. Rev. B 100 (2019), 035127.
[LiLe] E. H. Lieb, J. Lebowitz. The constitution of matter: Existence of thermodynamics for systems composed of electrons and nuclei. Advances in Math. 9 (1972), 316-398.
[LN] E. H. Lieb, H. Narnhofer, The thermodynamic limit for jellium. J. Statist. Phys. 12 (1975), 291-310.
[Ma] P. Martin, Sum rules in charged fluids, Rev. Mod. Phys. 60 (1988), 1075.
[Me] M. L. Mehta, Random matrices. Third edition. Elsevier/Academic Press, 2004.
[MS] J. Messer, H. Spohn, Statistical mechanics of the isothermal Lane-Emden equation, J. Stat. Phys. 29 (1982), no. 3, 561-578.
[PRN] M. Petrache, S. Rota Nodari, Equidistribution of jellium energy for Coulomb and Riesz Interactions, Constr. Approx. 47, (2018), 163-210.
[PS] M. Petrache, S. Serfaty, Next Order Asymptotics and Renormalized Energy for Riesz Interactions, J. Inst. Math. Jussieu 16 (2017) No. 3, 501-569.
[RV] B. Rider, B. Virág, The noise in the circular law and the Gaussian free field, Int. Math. Res. Not. 2, (2007).
[RNS] S. Rota Nodari, S. Serfaty, Renormalized energy equidistribution and local charge balance in 2D Coulomb systems, Inter. Math. Res. Not. 11 (2015), 3035-3093.
[RS] N. Rougerie, S. Serfaty, Higher Dimensional Coulomb Gases and Renormalized Energy Functionals, Comm. Pure Appl. Math 69 (2016), 519-605.
[RSY] N. Rougerie, S. Serfaty, J. Yngvason, Quantum Hall phases and plasma analogy in rotating trapped Bose gases, J. Stat. Phys. 154 (2014), no. 1-2, 2-50.
[ST] E. Saff, V. Totik, Logarithmic potentials with external fields, Springer-Verlag, 1997.
[SS1] E. Sandier, S. Serfaty, From the Ginzburg-Landau model to vortex lattice problems, Comm. Math. Phys. 313 (2012), 635-743.
[SS2] E. Sandier, S. Serfaty, 2D Coulomb Gases and the Renormalized Energy, Annals of Proba, 43, no 4, (2015), 2026-2083.
[SS3] E. Sandier, S. Serfaty, 1D Log Gases and the Renormalized Energy: Crystallization at Vanishing Temperature, Proba. Theor. Rel. Fields, 162, no 3, (2015), 795-846.
[SM] R. Sari, D. Merlini, On the \(\nu\)-dimensional one-component classical plasma: the thermodynamic limit problem revisited. J. Statist. Phys. 14 (1976), no. 2, 91-100.
[Shch] M. Shcherbina, Fluctuations of linear eigenvalue statistics of \(\beta\) matrix models in the multi-cut regime, J. Stat. Phys. 151, (2013), 1004-1034.
[Sha] S. Shakirov, Exact solution for mean energy of 2d Dyson gas at \(\beta=1\), Phys. Lett. A 375, 984-989 (2011).
[Se1] S. Serfaty, Coulomb gases and Ginzburg-Landau vortices, Zurich Lectures in Advanced Mathematics, 70, Eur. Math. Soc., 2015.
[Se2] S. Serfaty, Mean Field Limit for Coulomb-Type Flows, to appear in Duke Math. J.
[Se3] S. Serfaty, Gaussian Fluctuations and Free Energy Expansion for 2D and 3D Coulomb Gases at Any Temperature, arXiv:2003.11704.
[STG] H. Stormer, D. Tsui, A. Gossard, The fractional quantum Hall effect, Reviews of Modern Physics 71, (1999), S298.
[To] S. Torquato, Hyperuniformity and its Generalizations, Phys. Rev. E 94 (2016) 022122.
(S. Armstrong) Courant Institute of Mathematical Sciences, New York University, 251 Mercer St., New York, NY 10012
Email address: scotta@cims.nyu.edu
(S. Serfaty) Courant Institute of Mathematical Sciences, New York University, 251 Mercer St., New York, NY 10012
Email address: serfaty@cims.nyu.edu