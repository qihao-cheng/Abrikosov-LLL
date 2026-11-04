Proof. The proof follows the method of [SS3]. Throughout \(M=\|m\|_{\infty}\). We cover \(\mathbb{R}^{2}\) by the balls of radius \(1 / 4\) whose centers are in \(\frac{\mathbb{Z}}{4} \times \frac{\mathbb{Z}}{4}\). We call this cover \(\left\{U_{\alpha}\right\}_{\alpha}\) and \(\left\{x_{\alpha}\right\}_{\alpha}\) the centers. In each \(U_{\alpha} \cap \widehat{U}\) and for any \(r \in(0,1 / 4)\) we construct disjoint balls \(\mathcal{B}_{r}^{\alpha}\) using Proposition 4.6. Then choosing a small enough \(\rho \in(0,1 / 4)\) to be specified below, we may extract from \(\cup_{\alpha} \mathcal{B}_{\rho}^{\alpha}\)
a disjoint family which still covers \(\Lambda\) as follows: Denoting by \(\mathcal{C}\) a connected component of \(\cup_{\alpha} \mathcal{B}_{\rho}^{\alpha}\), we claim that there exists \(\alpha_{0}\) such that \(\mathcal{C} \subset U_{\alpha_{0}}\). Indeed if \(x \in \mathcal{C}\) and letting \(\ell\) be a Lebesgue number of the covering \(\left\{U_{\alpha}\right\}_{\alpha}\) (in our case \(\ell \leq 1 / 4\) ), there exists \(\alpha_{0}\) such that \(B(x, \ell) \subset U_{\alpha_{0}}\). If \(\mathcal{C}\) intersected the complement of \(U_{\alpha_{0}}\), there would exist a chain of balls connecting \(x\) to \(\left(U_{\alpha_{0}}\right)^{c}\), each of which would intersect \(U_{\alpha_{0}}\). Each of the balls in the chain would belong to some \(\mathcal{B}_{\rho}^{\beta}\) with \(\beta\) such that dist \(\left(U_{\beta}, U_{\alpha_{0}}\right) \leq 2 \rho<1 / 2\). Thus, calling \(k\) the maximum number of \(\beta\) 's such that dist \(\left(U_{\beta}, U_{\alpha_{0}}\right)<1 / 2\), the length of the chain is at most \(2 k \rho\) and thus \(\ell \leq 2 k \rho\). If we choose \(\rho<\ell / 2 k\), this is impossible and the claim is proven. Let us then choose \(\rho=\ell / 4 k\). By the above, each \(\mathcal{C}\) is included in some \(U_{\alpha}\).

Then, to obtain a disjoint cover of \(\Lambda\) from \(\cup_{\alpha} \mathcal{B}_{\rho}^{\alpha}\), we let \(\mathcal{C}\) run over all the connected components of \(\cup_{\alpha} \mathcal{B}_{\rho}^{\alpha}\) and for a given \(\mathcal{C}\) such that \(\mathcal{C} \subset U_{\alpha_{0}}\), we remove from \(\mathcal{C}\) the balls which do not belong to \(\mathcal{B}_{\rho}^{\alpha_{0}}\). We will still denote \(\mathcal{B}_{\rho}^{\alpha}\) the family with deleted balls, and let \(\mathcal{B}_{\rho}=\cup_{\alpha} \mathcal{B}_{\rho}^{\alpha}\). Then \(\mathcal{B}_{\rho}\) covers \(\Lambda\) and is disjoint.

We then proceed to the mass displacement. Note that by construction every ball in \(\mathcal{B}_{\rho}^{\alpha}\) is included in \(U_{\alpha}\).

From the last item of Proposition 4.6 applied to a ball \(B \in \mathcal{B}_{\rho}^{\alpha}\), if \(\eta\) is small enough then, letting \(B_{\eta}=B \backslash \cup_{p \in \Lambda} B(p, \eta)\), for any function \(\chi\) vanishing outside \(B \cap \widehat{U}\) we have
\[
\int_{B_{\eta}} \chi|j|^{2}-2 \pi\left(\log \frac{\rho}{n_{\alpha} \eta}-C M\right) \sum_{p \in B \cap \Lambda} \chi(p) \geq-C \nu(B)\|\nabla \chi\|_{L^{\infty}(B)},
\]
where \(n_{\alpha}=\nu\left(U_{\alpha}\right)\) and \(M=\|m\|_{\infty}\). Then applying Lemma 3.1 of [SS3] to
\[
f_{B, \eta}=\frac{1}{2}\left(|j|^{2} \mathbf{1}_{B_{\eta}}-\left(\log \frac{\rho}{n_{\alpha} \eta}-C M\right) 2 \pi \sum_{p \in B \cap \Lambda} \delta_{p}\right)
\]
we deduce the existence of a positive measure \(g_{B, \eta}\) such that \(\left\|f_{B, \eta}-g_{B, \eta}\right\| \leq C \nu(B)\), where the norm is that of the dual of the space Lip of Lipschitz functions in \(B\) which vanish outside \(B \cap \widehat{U}\). Now we let \(\eta \rightarrow 0\). Since \(g_{B, \eta} \geq 0\), it subsequentially converges to a positive measure \(g_{B}\) and for any \(\chi \in \operatorname{Lip}\),
\[
\left|\int \chi d g_{B}-W_{B}(j, \chi)\right| \leq C \nu(B)\|\nabla \chi\|_{L^{\infty}(B)}, \quad \text { where } \quad W_{B}(j, \chi)=\lim _{\eta \rightarrow 0} \int \chi d f_{B, \eta} .
\]

Next we note that, letting \(W^{\prime}(j, \chi)=W(j, \chi)-\sum_{B \in \mathcal{B}_{\rho}} W_{B}(j, \chi)\), we have
\[
W^{\prime}(j, \chi)=\int \chi d f^{\prime}, \quad \text { where } \quad f^{\prime}=\frac{1}{2}|j|^{2} \mathbf{1}_{U \backslash \mathcal{B}_{\rho}}+\pi \sum_{p \in \Lambda}\left(\log \frac{\rho}{n_{\alpha_{p}}}-C M\right) \delta_{p},
\]
where, denoting \(\Lambda_{\alpha}\) the set of \(p \in \Lambda\) belonging to a ball of \(\mathcal{B}_{\rho}^{\alpha}\), we define \(\alpha_{p}\) as the index \(\alpha\) such that \(p\) belongs to \(\Lambda_{\alpha}\).

We define a set \(C_{\alpha}\) as follows: recall that \(\rho\) was assumed equal to \(\ell / 4 k\), where \(\ell \leq 1 / 4\) and \(k\) bounds the number of \(\beta\) 's such that dist \(\left(U_{\beta}, U_{\alpha}\right)<1 / 2\) for any given \(\alpha\). Therefore the total radius of the balls in \(\mathcal{B}_{\rho}\) which are at distance less than \(\frac{1}{2}\) from \(U_{\alpha}\) is at most \(k \rho<1 / 16\). In particular, letting \(T_{\alpha}\) denote the set of \(t \in\left(\frac{1}{4}, \frac{1}{2}\right)\) such that the circle of center \(x_{\alpha}\) (where we recall \(x_{\alpha}\) is the center of \(U_{\alpha}\) ) and radius \(t\) does not intersect \(\mathcal{B}_{\rho}^{\alpha}\), we have \(\left|T_{\alpha}\right| \geq 3 / 16\). We let \(C_{\alpha}=\left\{x| | x-x_{\alpha} \mid \in T_{\alpha}\right\}\) and \(D_{\alpha}=U_{\alpha} \cup C_{\alpha}\). If \(U_{\alpha} \cap U \neq \varnothing\) then \(d\left(x_{\alpha}, U\right) \leq 1 / 4\) hence
\(B\left(x_{\alpha}, \frac{1}{2}\right) \subset \widehat{U}\). In particular, we have \(C_{\alpha} \subset D_{\alpha} \subset \widehat{U}\). Then there exists universal constants \(c>0\) and \(C\) such that
\[
\int_{C_{\alpha}}|j|^{2} \geq c n_{\alpha}^{2}-C M^{2} .
\]
To see this, apply the lower bound (4.8) on the circle \(S_{t}=\left\{\left|x-x_{\alpha}\right|=t\right\}\), i.e. with \(r_{B}=t\) and \(d_{B}=\#\left(\Lambda \cap B\left(x_{\alpha}, t\right)\right)\). Using \(d_{B} \geq n_{\alpha}\) and \(t \in\left(\frac{1}{8}, \frac{1}{2}\right)\) we deduce that \(\int_{S_{t}}|j|^{2} \geq \pi\left(n_{\alpha}\right)^{2}-\pi M n_{\alpha}\) and integrating with respect to \(t \in T_{\alpha}\) yields (4.15).

The overlap number of the sets \(\left\{C_{\alpha}\right\}_{\alpha}\), defined as the maximum number of sets to which a given \(x\) belongs is bounded by the overltap number of \(\left\{B\left(x_{\alpha}, 3 / 4\right)\right\}_{\alpha}\), call it \(k^{\prime}\). Then, letting
\[
f_{\alpha}=\frac{1}{2 k^{\prime}}|j|^{2} \mathbf{1}_{C_{\alpha}}+\pi \sum_{p \in \Lambda_{\alpha}}\left(\log \frac{\rho}{n_{\alpha}}-C M\right) \delta_{p},
\]
we have
\[
f^{\prime}-\sum_{\alpha} f_{\alpha} \geq|j|^{2} \mathbf{1}_{U \backslash \mathcal{B}_{\rho}}-\frac{1}{2 k^{\prime}}|j|^{2} \mathbf{1}_{C_{\alpha}} \geq \frac{1}{2}|j|^{2} \mathbf{1}_{U \backslash \mathcal{B}_{\rho}} \geq 0
\]
and, from (4.15),
\[
f_{\alpha}\left(D_{\alpha}\right)=\frac{1}{2 k^{\prime}} \int_{C_{\alpha}}|j|^{2}+\pi n_{\alpha}\left(\log \frac{\rho}{n_{\alpha}}-C M\right) \geq c n_{\alpha}^{2}-C\left(M^{2}+1\right),
\]
where the constants may have changed. We then apply [SS3] Lemma 3.2 over \(D_{\alpha}\) to \(f_{\alpha}+\) \(\frac{C\left(M^{2}+1\right)}{\left|D_{\alpha}\right|}\), where \(C\) is the constant in the right-hand side of (4.17). We deduce for any \(\alpha\) such that \(U_{\alpha} \cap U \neq \varnothing\) the existence of a measure \(g_{\alpha}\) supported in \(D_{\alpha}\) such that \(g_{\alpha} \geq-\frac{C\left(M^{2}+1\right)}{\left|D_{\alpha}\right|}\) and such that, for every Lipschitz function \(\chi\)
\[
\int \chi d\left(f_{\alpha}-g_{\alpha}\right) \leq C\|\nabla \chi\|_{L^{\infty}\left(D_{\alpha}\right)}\left(f_{\alpha}\right)_{-}\left(D_{\alpha}\right) \leq C n_{\alpha}\left(\log n_{\alpha}+C(M+1)\right)\|\nabla \chi\|_{L^{\infty}\left(D_{\alpha}\right)} .
\]
In particular, taking \(\chi=1\),
\[
g_{\alpha}\left(D_{\alpha}\right)=f_{\alpha}\left(D_{\alpha}\right) \geq c n_{\alpha}^{2}-C\left(M^{2}+1\right) .
\]
Now we let
\[
g=\sum_{B \in \mathcal{B}_{\rho}} g_{B}+\sum_{\substack{\alpha \text { s.t. } \\ U_{\alpha} \cap U \neq \varnothing}} g_{\alpha}+\left(f^{\prime}-\sum_{\alpha} f_{\alpha}\right) .
\]
The term \(g_{B}\) is positive for every \(B, f^{\prime}-\sum_{\alpha} f_{\alpha}\) is bounded below by (4.16), and \(\sum_{\alpha} g_{\alpha}\) is bounded below by \(-k^{\prime} C\left(M^{2}+1\right)\) since \(g_{\alpha} \geq-C\left(M^{2}+1\right)\). Thus \(g\) is bounded below by \(\frac{1}{2}|j|^{2} \mathbf{1}_{U \backslash \mathcal{B}_{\rho}}-C\left(M^{2}+1\right) \geq-C\left(M^{2}+1\right)\), and we have proved the first item. In addition, if \(\chi\) has support in \(U\) then
\[
\sum_{\alpha} \int \chi d f_{\alpha}=\sum_{\substack{\alpha \text { s.t. } \\ U_{\alpha} \cap U ́ \neq \varnothing}} \int \chi d f_{\alpha}
\]
hence
\[
\begin{aligned}
\int \chi d g=\int \chi d\left(\sum_{B} g_{B}+\sum_{\substack{\alpha \text { s.t. } \\
U_{\alpha} \cap U \neq \varnothing}}\left(g_{\alpha}-f_{\alpha}\right)+f^{\prime}\right)= & \\
& \sum_{B} \int \chi d g_{B}+\sum_{\substack{\alpha \text { s.t. } \\
U_{\alpha} \cap U \neq \varnothing}} \int \chi d\left(g_{\alpha}-f_{\alpha}\right)+W^{\prime}(j, \chi)
\end{aligned}
\]
hence in view of the definition of \(W^{\prime}\), (4.14) and (4.18),
\[
\begin{aligned}
\int \chi d g-W(j, \chi) & =\sum_{B \in \mathcal{B}_{\rho}}\left(\int \chi d g_{B}-W_{B}(j, \chi)\right)+\sum_{\substack{\alpha \text { s.t. } \\
U \alpha \cap U \neq \varnothing}} \int \chi d\left(g_{\alpha}-f_{\alpha}\right) \\
& \leq C\left(\sum_{B \in \mathcal{B}_{\rho}} \nu(B)\|\nabla \chi\|_{L^{\infty}(B)}+\sum_{\alpha} n_{\alpha}\left(\log n_{\alpha}+C(M+1)\right)\|\nabla \chi\|_{L^{\infty}\left(D_{\alpha}\right)}\right) .
\end{aligned}
\]
Then if we denote by \(A\) the set of \(\alpha\) 's such that \(\|\nabla \chi\|_{L^{\infty}\left(D_{\alpha}\right)} \neq 0\), and \(k\) is the overlap number of the \(U_{\alpha}\) 's,
\[
2 \pi \sum_{\alpha \in A} n_{\alpha} \leq k \nu\left(\cup_{\alpha \in A} U_{\alpha}\right),
\]
and \(x \in U_{\alpha}\) with \(\alpha \in A\) implies that \(\nabla \chi(y) \neq 0\) for some \(y \in D_{\alpha}\) hence \(B(x, 5 / 4) \cap \operatorname{Supp} \nabla \chi \neq\) \(\varnothing\). It follows that \(\sum_{\alpha \in A} n_{\alpha} \leq k n\), where \(n\) is defined after (4.12). Similarly, the sum of \(\nu(B)\) for \(B\) 's in \(\mathcal{B}_{\rho}\) such that \(\|\nabla \chi\|_{L^{\infty}(B)} \neq 0\) is less then \(2 \pi n\). Thus (4.20) may be rewritten as (4.12).

Finally, summing (4.19) for \(\alpha\) 's such that \(U_{\alpha} \cap E \neq \varnothing\) and recalling that \(g-\sum_{\alpha} g_{\alpha} \geq 0\), we easily deduce (4.13). \(\square\)

Remark 4.10. We have in fact proved the following stronger property on \(g\) : There exists \(\rho>0\) and a family \(\mathcal{B}_{\rho}\) of disjoint closed balls covering \(\Lambda\), such that the sum of the radii of the balls in \(\mathcal{B}_{\rho}\) intersected with any ball of radius 1 is bounded by \(C \rho<\frac{1}{2}\), and such that on \(\hat{U}\)
\[
g \geq-C\left(\|m\|_{\infty}^{2}+1\right)+\frac{1}{2}|j|^{2} \mathbf{1}_{U \backslash \mathcal{B}_{\rho}} .
\]

\subsection*{4.2 Application: proof of Proposition 4.1}

We start with
Lemma 4.11. Assume \(j \in \mathcal{A}_{1}\). Then, for any family \(\left\{\mathbf{U}_{R}\right\}_{R}\) satisfying (1.5) and \(R>C\), for any \(p>1\),
\[
\max \left\{\left|\nu\left(\mathbf{U}_{R}\right)-\left|\mathbf{U}_{R}\right|\right|, \nu\left(\widehat{\mathbf{U}_{R}}\right)-\nu\left(\mathbf{U}_{R}\right)\right\} \leq C\left(R^{\theta}+R^{\theta\left(1-\frac{1}{p}\right)}\right)\left(\|j\|_{L^{p}\left(\mathbf{U}_{R+C}\right)}+1\right),
\]
where \(\theta<2\) is the exponent in (1.5), and \(C\) only depends on the constants in (1.5).

Proof. Let \(d_{R}\) denote the signed distance to \(\partial \mathbf{U}_{R}\), i.e. \(d_{R}(x)=-d\left(x, \mathbf{U}_{R}{ }^{c}\right)\) if \(x \in \mathbf{U}_{R}\) and \(d_{R}(x)=d\left(x, \mathbf{U}_{R}\right)\) otherwise. Let \(\mathbf{U}_{R}{ }^{t}=\left\{x \mid d_{R}(x) \leq t.\right\}\).

Integrating (4.1) over \(\mathbf{U}_{R}{ }^{t}\) and using Hölder's inequality we find
\[
\left|\nu\left(\mathbf{U}_{R}^{t}\right)-\left|\mathbf{U}_{R}^{t}\right|\right|=\left|\int_{\partial \mathbf{U}_{R}^{t}} j \cdot \tau\right| \leq\left|\partial \mathbf{U}_{R}^{t}\right|^{1-\frac{1}{p}}\|j\|_{L^{p}\left(\partial \mathbf{U}_{R}^{t}\right)}
\]
Then, using the coarea formula,
\[
\int_{0}^{1}\left|\partial \mathbf{U}_{R}{ }^{t}\right| d t=\left|\mathbf{U}_{R}{ }^{1} \backslash \mathbf{U}_{R}\right|, \quad \int_{0}^{1}\|j\|_{L^{p}\left(\partial \mathbf{U}_{R}{ }^{t}\right)}^{p} d t=\|j\|_{L^{p}\left(\mathbf{U}_{R}{ }^{1} \backslash \mathbf{U}_{R}\right)}^{p}
\]
and from (1.5) there exists \(C>0\) such that \(\mathbf{U}_{R}{ }^{1} \subset \mathbf{U}_{R+C}\). Using a mean-value argument and (1.5) again there exists \(t \in(0,1)\) such that
\[
\left|\partial \mathbf{U}_{R}{ }^{t}\right| \leq C R^{\theta}, \quad\|j\|_{L^{p}\left(\partial \mathbf{U}_{R}{ }^{t}\right)}^{p} \leq 2\|j\|_{L^{p}\left(\mathbf{U}_{R}{ }^{1}\right)}^{p} \leq 2\|j\|_{L^{p}\left(\mathbf{U}_{R+C}\right)}^{p},
\]
and therefore
\[
\left|\nu\left(\mathbf{U}_{R}^{t}\right)-\left|\mathbf{U}_{R}^{t}\right|\right| \leq C R^{\theta\left(1-\frac{1}{p}\right)}\|j\|_{L^{p}\left(\mathbf{U}_{R+C}\right)} .
\]
A similar mean value argument yields the existence of \(s \in(-1,0)\) such that
\[
\left|\nu\left(\mathbf{U}_{R}^{s}\right)-\right| \mathbf{U}_{R}^{s}\left\|\leq C R^{\theta\left(1-\frac{1}{p}\right)}\right\| j \|_{L^{p}\left(\mathbf{U}_{R}\right)} .
\]
Since \(t \mapsto \nu\left(\mathbf{U}_{R}{ }^{t}\right)\) is increasing we deduce, since \(\mathbf{U}_{R-C} \subset \mathbf{U}_{R}{ }^{s}\),
\[
\nu\left(\mathbf{U}_{R}^{s}\right)-\left|\mathbf{U}_{R}^{s}\right| \leq \nu\left(\mathbf{U}_{R}\right)-\left|\mathbf{U}_{R}\right|+\left|\mathbf{U}_{R} \backslash \mathbf{U}_{R-C}\right| \leq \nu\left(\mathbf{U}_{R}^{t}\right)-\left|\mathbf{U}_{R}^{t}\right|+\left|\mathbf{U}_{R+C} \backslash \mathbf{U}_{R-C}\right|,
\]
which in view of (4.21)-(4.22) and (1.5) proves the bound for \(\left|\nu\left(\mathbf{U}_{R}\right)-\left|\mathbf{U}_{R}\right|\right|\). The bound for \(\nu\left(\widehat{\mathbf{U}_{R}}\right)-\nu\left(\mathbf{U}_{R}\right)\) follows easily since \(\mathbf{U}_{R} \subset \widehat{\mathbf{U}_{R}} \subset \mathbf{U}_{R+C}\). \(\square\)

Corollary 4.12. Assume that \(j \in \mathcal{A}_{1}\), that \(\left\{\mathbf{U}_{R}\right\}_{R},\left\{\mathbf{V}_{R}\right\}_{R}\) satisfy (1.5) and that \(c>0\) is such that \(\mathbf{U}_{c R} \subset \mathbf{V}_{R}\) for any \(R \geq 1\) (it is easy to show from (1.5) that such a \(c\) exists). We assume that either \(W_{U}(j)<+\infty\), or \(W_{V}(j)<+\infty\).

Then, denoting \(g_{\mathbf{U}_{R}}\) the result of applying Proposition 4.9 to \((j, \nu)\) in \(\mathbf{U}_{R}\), we have
\[
\lim _{R \rightarrow+\infty} \frac{1}{R^{2}}\left(\int_{\mathbf{U}_{c R}} \chi_{\mathbf{U}_{c R}} d g_{\mathbf{v}_{R}}-W\left(j, \chi_{\mathbf{U}_{c R}}\right)\right)=0
\]
In particular if \(\left\{\mathbf{V}_{R}\right\}_{R}=\left\{\mathbf{U}_{R}\right\}_{R}\), we may take \(c=1\) to obtain
\[
\lim _{R \rightarrow+\infty} \frac{1}{R^{2}}\left(\int_{\mathbf{U}_{R}} \chi_{\mathbf{U}_{R}} d g_{\mathbf{U}_{R}}-W\left(j, \chi_{\mathbf{U}_{R}}\right)\right)=0
\]
As a consequence, \(W_{U}\) does not depend on the particular choice of \(\chi_{\mathbf{U}_{R}}\) satisfying (1.3).
Remark 4.13. Let \(G \subset \mathcal{A}_{1}\) satisfy the hypothesis of Proposition 4.2 and let \(\left\{\mathbf{U}_{R}\right\}_{R}=\left\{K_{R}\right\}_{R}\). Then the convergence in (4.24) is uniform with respect to \(j \in G\).

Proof. Since \(W_{U}(j)<+\infty\) and \(j \in \mathcal{A}_{1}\), both \(W\left(j, \chi_{\mathbf{U}_{R}}\right)\) and \(\nu\left(\mathbf{U}_{R}\right)\) are \(O\left(R^{2}\right)\) as \(R \rightarrow \infty\). Applying Lemma 4.7 in \(\mathbf{U}_{R+C}\) we find, choosing some \(p \in(1,2)\), that \(\int_{\mathbf{U}_{R}}|j|^{p}=O\left(R^{2} \log R\right)\). Then, using Lemma 4.11, we have \(\left|\nu\left(\widehat{\mathbf{U}_{R}}\right)-\nu\left(\mathbf{U}_{R}\right)\right|=O\left(R^{\theta_{p}}\right)\) for some exponent \(\theta_{p} \in(0,2)\), and thus the same holds for \(\left|\nu\left(\mathbf{U}_{R}\right)-\nu\left(\mathbf{U}_{R-C}\right)\right|\). Inserting into (4.12) yields
\[
\left|\frac{W\left(j, \chi_{\mathbf{U}_{c R}}\right)}{\left|\mathbf{U}_{c R}\right|}-\int_{\mathbf{U}_{c R}} \chi_{\mathbf{U}_{c R}} d g_{\mathbf{V}_{R}}\right| \xrightarrow{R \rightarrow+\infty} 0
\]
hence (4.23), and (4.24) easily follows.
In view of (4.24), proving that the definition of \(W_{U}\) is independent of the choice of \(\left\{\chi_{\mathbf{U}_{R}}\right\}_{R}\) satisfying (1.3) now reduces to proving the same statement for
\[
\limsup _{R \rightarrow+\infty} f_{\mathbf{U}_{R}} \chi_{\mathbf{U}_{R}} d g_{\mathbf{U}_{R}} .
\]
But, since \(g_{\mathbf{U}_{R}} \geq-C\) and since \(\mathbf{U}_{R-C} \subset\left\{\chi_{\mathbf{U}_{R}}=1\right\}\),
\[
g_{\mathbf{U}_{R}}\left(\mathbf{U}_{R-C}\right)-C\left|\mathbf{U}_{R} \backslash \mathbf{U}_{R-C}\right| \leq \int_{\mathbf{U}_{R}} \chi \mathbf{U}_{R} d g_{\mathbf{U}_{R}} \leq g_{\mathbf{U}_{R}}\left(\mathbf{U}_{R}\right)+C\left|\mathbf{U}_{R} \backslash \mathbf{U}_{R-C}\right| .
\]
Dividing by \(\left|\mathbf{U}_{R}\right|\) and in view of (1.5) we obtain that
\[
\limsup _{R \rightarrow+\infty} \int_{\mathbf{U}_{R}} \chi_{\mathbf{U}_{R}} d g_{\mathbf{U}_{R}}=\limsup _{R \rightarrow+\infty} \frac{g_{\mathbf{U}_{R}}\left(\mathbf{U}_{R}\right)}{\left|\mathbf{U}_{R}\right|},
\]
which is clearly independent of \(\chi_{\mathbf{U}_{R}}\) and finite thanks to (4.24).
The proof of Remark 4.13 follows from the fact that under the hypothesis of Proposition 4.2 we clearly have bounds \(\nu\left(K_{R}\right)<C R^{2}\) and \(W\left(j, \chi_{K_{R}}\right)<C R^{2}\) which are uniform with respect to \(j \in G\) and thus that the convergence in (4.25) is uniform with respect to \(j \in G\) as well, when \(\left\{\mathbf{U}_{R}\right\}_{R}=\left\{K_{R}\right\}_{R}\). \(\square\)

We may now give the proof of Proposition 4.1, in several steps.
\(W_{U}\) is measurable. First we show that \(\mathcal{A}_{1}\) (recall Definition 1.1) is a Borel subset of \(X:=\) \(L_{\mathrm{loc}}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)\). For \(R, \varepsilon>0\) we let \(A_{R, \varepsilon}\) be the set of \(j \in L_{\mathrm{loc}}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)\) such that first curl \(j=\nu-1\) and \(\operatorname{div} j=0\), where the restriction of \(\nu\) to \(B_{2 R}\) is of the form \(2 \pi \sum_{i} \delta_{a_{i}}\) with \(a_{i} \in B_{R}\) and \(\left|a_{i}-a_{j}\right| \geq \varepsilon\) (in particular the sum is finite), and second \(\|j\|_{L^{p}\left(B_{2 R}\right)} \leq 1 / \varepsilon\). We also let
\[
A_{R, \varepsilon, C}=\left\{j \in A_{R, \varepsilon} \mid \nu\left(B_{R}\right) \leq C R^{2}\right\} .
\]
Clearly both \(A_{R, \varepsilon}\), and \(A_{R, \varepsilon, C}\) are closed. Noting that
\[
\mathcal{A}_{1}=\left(\cup_{C>1} \cap_{R>1} \cup_{\varepsilon>0} A_{R, \varepsilon, C}\right),
\]
we find that \(\mathcal{A}_{1}\) is a Borel subset of \(X\).
For \(j \in \mathcal{A}_{1}\) we have \(W(j)=\limsup _{R} W\left(j, \chi_{\mathbf{U}_{R}}\right) /\left|\mathbf{U}_{R}\right|\), hence proving that \(W\) is Borel reduces to proving that
\[
W_{\chi}: j \mapsto \begin{cases}W(j, \chi) & \text { if } j \in \mathcal{A}_{1} \\ +\infty & \text { otherwise }\end{cases}
\]
is Borel for any smooth, positive \(\chi\) with compact support.

This follows from Lemma 4.8. Choosing \(R>0\) such that \(\operatorname{Supp}(\chi) \subset B_{R}\) the lemma implies that \(W_{\chi}\) restricted to the closed set \(A_{R, \varepsilon}\) is continuous, therefore \(\left\{j \in A_{R, \varepsilon} \mid W_{\chi} \leq t\right\}\) is closed for any \(t\), and
\[
\left\{j \in \mathcal{A}_{1} \mid W_{\chi}(j) \leq t\right\}=\mathcal{A}_{1} \cap\left(\cap_{R>0} \cup_{\varepsilon>0}\left\{j \in A_{R, \varepsilon} \mid W_{\chi} \leq t\right\}\right)
\]
is Borel. \(\square\)
\(\inf _{\mathcal{A}_{1}} W_{U}\) is finite. The results of Section 3 for example show that \(\inf W_{U}<+\infty\). The fact that \(\inf W_{U}>-\infty\) is a direct consequence of Corollary 4.12 and the fact that for any \(R>0\) we have \(g_{\mathbf{U}_{R}} \geq-C\), where \(g_{\mathbf{U}_{R}}\) is the result of applying Proposition 4.9 on \(\mathbf{U}_{R}\). \(\square\)

Sub-level sets are compact up to translation, \(\min W_{U}\) is achieved. Consider a family \(\left\{\mathbf{V}_{R}\right\}_{R}\) satisfying (1.4)-(1.5) and consider a sequence \(\left\{\bar{\jmath}_{n}\right\}_{n}\) such that \(W_{V}\left(\bar{\jmath}_{n}\right) \leq \alpha\). In particular \(\bar{\jmath}_{n} \in \mathcal{A}_{1}\). Let \(\bar{\nu}_{n}\) be \(\operatorname{curl} \bar{\jmath}_{n}+1\). Then since \(\bar{\nu}_{n}\left(B_{R}\right)=O\left(R^{2}\right)\) and from the definition of \(W_{V}\) as a lim sup, for any fixed arbitrary \(C>0\) and any \(\theta>1\) there exists a sequence \(R_{n} \rightarrow+\infty\) such that
\[
\liminf _{n \rightarrow+\infty}\left(W_{V}\left(\bar{\jmath}_{n}\right)-\frac{W\left(\bar{\jmath}_{n}, \chi_{V_{R_{n}}}\right)}{\left|V_{R_{n}}\right|}\right) \geq 0, \quad \bar{\nu}_{n}\left(V_{R_{n}+C} \backslash V_{R_{n}-C}\right) \leq R_{n}{ }^{\theta} .
\]
Indeed, given \(n\), the second relation is satisfied by arbitrarily large \(R\) 's, using a mean value argument.

Now, letting \(V_{n}=V_{R_{n}}\), we apply Proposition 4.9 to \(\left(\bar{\jmath}_{n}, \bar{\nu}_{n}\right)\) with \(U=V_{n}\) and deduce the existence of a measure \(\bar{g}_{n} \geq-C\) satisfying the properties described there. The choice of \(\left\{R_{n}\right\}_{n}\) ensures that
\[
\liminf _{n \rightarrow+\infty} W_{V}\left(\bar{\jmath}_{n}\right) \geq \liminf _{n \rightarrow+\infty} \frac{W\left(\bar{\jmath}_{n}, \chi_{V_{n}}\right)}{\left|V_{n}\right|}=\liminf _{n \rightarrow+\infty} \int_{V_{n}} \chi_{V_{n}} d \bar{g}_{n},
\]
using (4.12).
Now we apply the abstract scheme described in Theorem 3. Let \(X=L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right) \times \mathcal{M}_{0}\), where \(\mathcal{M}_{0}\) is the space of Radon measures on \(\mathbb{R}^{2}\) bounded below by twice the fixed constant given by item 1 of Proposition 4.9 (this means that we are considering measures \(\mu\) such that \(\mu+C\) is a positive Radon measure), and the topology is that of convergence in \(L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)\) and weak convergence on \(\mathcal{M}_{0} . X\) is a Polish space, and on it we have the natural continuous action \(\theta_{\lambda}(j, g)=(j(\lambda+\cdot), g(\lambda+\cdot))\). We may check the hypotheses of Section 2 are satisfied. Then we choose a smooth positive \(\chi\) with compact support in \(B(0,1)\) and integral 1 , we let \(V_{n}^{\prime}=V_{R_{n}-C}\) where \(C\) is chosen (according to (1.5)) such that
\[
\chi_{V_{n}} \geq \chi * \mathbf{1}_{V_{n}^{\prime}} \text { everywhere } \text { and } \chi_{V_{n}}=\chi * \mathbf{1}_{V_{n}^{\prime}}=1 \text { in } V_{R_{n}-2 C}
\]
and define
\[
\mathbf{f}_{n}(j, g)= \begin{cases}\int \chi(y) d g(y) & \text { if there exists } \lambda \in V_{n}^{\prime} \text { such that }(j, g)=\theta_{\lambda}\left(\bar{\jmath}_{n}, \bar{g}_{n}\right) \\ +\infty & \text { otherwise. }\end{cases}
\]
We also let
\[
\mathbf{F}_{n}(j, g)=\int_{V_{n}^{\prime}} \mathbf{f}_{n}\left(\theta_{\lambda}(j, g)\right) d \lambda= \begin{cases}\frac{1}{\left|V_{n}^{\prime}\right|} \int \chi * \mathbf{1}_{V_{n}^{\prime}} d \bar{g}_{n} & \text { if }(j, g)=\left(\bar{\jmath}_{n}, \bar{g}_{n}\right) \\ +\infty & \text { otherwise. }\end{cases}
\]

Since \(\bar{g}_{n} \geq-C\), the property (4.27) implies that
\[
\int \chi_{V_{n}} d \bar{g}_{n} \geq\left|V_{n}^{\prime}\right| \mathbf{F}_{n}\left(\bar{\jmath}_{n}, \bar{g}_{n}\right)-O\left(R_{n}\right)
\]

Then we check the coercivity and \(\Gamma\)-liminf properties of \(\left\{\mathbf{f}_{n}\right\}_{n}\) as in (1.15)-(1.16). The latter is the trivial observation that if \(\left(j_{n}, g_{n}\right) \rightarrow(j, g)\) then for any subsequence (not relabeled) such that \(\left\{\mathbf{f}_{n}\left(j_{n}, g_{n}\right)\right\}_{n}\) is bounded we have
\[
\lim _{n \rightarrow \infty} \mathbf{f}_{n}\left(j_{n}, g_{n}\right)=\lim _{n \rightarrow+\infty} \int \chi d g_{n}=\mathbf{f}(j, g), \quad \text { where } \quad \mathbf{f}(j, g)=\int \chi d g .
\]
To prove coercivity, assume as in (1.15) that for every \(R\)
\[
\limsup _{n \rightarrow+\infty} \int_{B_{R}} \mathbf{f}_{n}\left(\theta_{\lambda}\left(j_{n}, g_{n}\right)\right) d \lambda<+\infty .
\]
Then for every \(R\), if \(n\) is large enough the integrand is finite a.e. hence there exists \(\lambda_{n} \in V_{n}^{\prime}\) such that \(\left(j_{n}, g_{n}\right)=\theta_{\lambda_{n}}\left(\bar{\jmath}_{n}, \bar{g}_{n}\right)\) and \(\lambda+\lambda_{n} \in V_{n}^{\prime}\) for almost every \(\lambda \in B_{R}\), i.e. \(\lambda_{n}+B_{R} \subset V_{n}^{\prime}\). Then (4.29) reads
\[
\limsup _{n \rightarrow+\infty} \int_{B_{R}} \int \chi\left(x-\lambda_{n}-\lambda\right) d \bar{g}_{n}(x) d \lambda=\int \chi * \mathbf{1}_{\lambda_{n}+B_{R}} d \bar{g}_{n}<+\infty,
\]
which is equivalent to saying that \(\left\{g_{n}=\bar{g}_{n}\left(\lambda_{n}+\cdot\right)\right\}_{n}\) is bounded in \(L^{1}\left(B_{R}\right)\) for every \(R\). This implies that a subsequence converges in \(\mathcal{M}_{0}\).

Then, in view of (4.13) this proves that \(\left\{\bar{\nu}_{n}\left(\lambda_{n}+\cdot\right)\right\}_{n}\) is locally bounded. Inserting this information into (4.12) we find that \(\left\{W\left(\bar{\jmath}_{n}\left(\lambda_{n}+\cdot\right), \chi_{R}\right)\right\}_{n}\) is bounded and then using Lemma 4.7 we deduce that \(\left\{\bar{\jmath}_{n}\left(\lambda_{n}+\cdot\right)\right\}_{n}\) is bounded in \(L^{p}\left(B_{R}\right)\) for any \(R\). Thus going to a further subsequence \(\left\{j_{n}=\bar{\jmath}_{n}\left(\lambda_{n}+\cdot\right)\right\}_{n}\) converges to \(j\) locally weakly in \(L^{p}\). Moreover \(\operatorname{div} j_{n}=0\) and by the above \(\operatorname{curl} j_{n}\) is locally bounded in the sense of measure, hence weakly compact in \(W_{\text {loc }}^{-1, p}\). By elliptic regularity it follows that the convergence of \(j_{n}\) to \(j\) is strong in \(L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)\). This proves coercivity.

We may now apply Theorem 3. Letting \(P_{n}\) be the image of the normalized Lebesgue measure on \(B_{n}^{\prime}\) by the map \(\lambda \mapsto \theta_{\lambda}\left(\bar{\jmath}_{n}, \bar{g}_{n}\right)\), there is a subsequence such that \(P_{n} \rightarrow P\), where \(P\) is a probability measure on \(X\) and
\[
\liminf _{n \rightarrow+\infty} \mathbf{F}_{n}\left(\bar{\jmath}_{n}, \bar{g}_{n}\right) \geq \int \mathbf{f}_{U}^{*}(j, g) d P(j, g), \quad \text { where } \quad \mathbf{f}_{U}^{*}(j, g)=\lim _{R \rightarrow+\infty} \int_{\mathbf{U}_{R}} \int \chi(x-\lambda) d g(x) d \lambda,
\]
for any family of open sets \(\left\{\mathbf{U}_{R}\right\}_{R>0}\) satisfying (1.4).
We claim that if \((j, g) \in \operatorname{Supp}(P)\) and \(\mathbf{f}_{U}^{*}(j, g) \leq+\infty\), then
\[
j \in \mathcal{A}_{1} \text { and } \mathbf{f}_{U}^{*}(j, g)=W_{U}(j) .
\]
Assuming this, and choosing \((j, g) \in \operatorname{Supp}(P)\) such that \(\mathbf{f}_{U}^{*}(j, g) \leq \liminf _{n} \mathbf{F}_{n}\left(\bar{\jmath}_{n}, \bar{g}_{n}\right)\) we obtain, using (4.26) and (4.28),
\[
\liminf _{n} W_{V}\left(\bar{\jmath}_{n}\right) \geq \liminf _{n} \mathbf{F}_{n}\left(\bar{\jmath}_{n}, \bar{g}_{n}\right) \geq W_{U}(j) .
\]

Choosing \(V=U\) shows that \(\inf _{\mathcal{A}_{1}} W_{U}\) is achieved. Taking for \(\bar{\jmath}_{n}\) a minimizing sequence for \(W_{V}\), it follows from (4.31) that \(\min _{\mathcal{A}_{1}} W_{V} \geq \min _{\mathcal{A}_{1}} W_{U}\), hence the value of \(\min _{\mathcal{A}_{1}} W_{U}\) is independent of \(U\).

We prove the claim (4.30). Since \(\mathbf{f}_{U}^{*}(j, g) \leq+\infty\), we have \(g\left(\mathbf{U}_{R}\right)<C\left|\mathbf{U}_{R}\right| \leq C R^{2}\) and thus \(\forall R>1\) there exists \(N_{R} \in \mathbb{N}\) such that \(n \geq N_{R}\) implies \(g_{n}\left(\mathbf{U}_{R}\right) \leq C R^{2}\). Using (4.13) this in turn implies that if \(n \geq N_{R}\) then \(\nu_{n}\left(\mathbf{U}_{R}\right) \leq C R^{2}\) and then, passing to the limit \(n \rightarrow \infty\), that \(\nu\left(\mathbf{U}_{R}\right) \leq C R^{2}\), so that in particular \(j \in \mathcal{A}_{1}\).

Moreover, still if \(n>N_{R}\), from \(g_{n}\left(\mathbf{U}_{R}\right), \nu_{n}\left(\mathbf{U}_{R}\right) \leq C R^{2}\) and using (4.12) we deduce that \(W\left(j_{n}, \chi_{\mathbf{U}_{R}}\right) \leq C R^{2} \log R\) and then, as in the proof of Corollary 4.12, that
\[
\left|W\left(j_{n}, \chi_{\mathbf{U}_{R}}\right)-\int \chi_{\mathbf{U}_{R}} d g_{n}\right| \leq o\left(R^{2}\right),
\]
for some \(\theta<2\). Passing to the liminf \(n \rightarrow \infty\) we obtain in view of Lemma 4.8 the same relation for \(j, g\). Dividing by \(\left|\mathbf{U}_{R}\right|\) - which is bounded below by \(c R^{2}\) for some \(c>0\) - and letting \(R \rightarrow+\infty\) we find that \(W_{U}(j)=\mathbf{f}_{U}^{*}(j, g)\), which finishes the proof of (4.30). \(\square\)

Independence w.r.t. the shape. We have just seen that if \(U\) and \(V\) refer to two families of sets, the infimum of \(W_{V}\) and \(W_{U}\) are both achieved and are equal. There remains to show that minimizers are also the same.

Consider \(j_{V}\) a minimizer of \(W_{V}\). By Corollary 4.12 we have for any \(\left\{\mathbf{U}_{R}\right\}_{R}\) satisfying (1.5),
\[
\lim _{R \rightarrow \infty} \frac{W\left(j_{V}, \chi_{\mathbf{U}_{R}}\right)}{\left|\mathbf{U}_{R}\right|}-\int_{\mathbf{U}_{R}} \chi_{\mathbf{U}_{R}} d g_{\mathbf{U}_{R}}=0
\]
where \(g_{\mathbf{U}_{R}}\) is the result of applying Proposition 4.9 in \(\mathbf{U}_{R}\). We deduce that
\[
\begin{aligned}
W_{U}\left(j_{V}\right)=\limsup _{R \rightarrow \infty} \int_{\mathbf{U}_{R}} \chi_{\mathbf{U}_{R}} d g_{\mathbf{U}_{R}} & =\limsup _{R \rightarrow \infty} \int \mathbf{f}(j, g) d P_{\mathbf{U}_{R}}(j, g) \geq \\
& \liminf _{R \rightarrow \infty} \int \mathbf{f}(j, g) d P_{\mathbf{U}_{R}}(j, g) \geq \int \mathbf{f}(j, g) d P_{U}(j, g),
\end{aligned}
\]
where \(\mathbf{f}(j, g)=\int \chi d g, \chi_{\mathbf{U}_{R}}=\mathbf{1}_{\mathbf{U}_{R-C}} * \chi\), and where \(P_{\mathbf{U}_{R}}\) is the image of the normalized Lebesgue measure on \(\mathbf{U}_{R-C}\) by \(\lambda \mapsto \theta_{\lambda}\left(j_{V}, g_{\mathbf{U}_{R}}\right)\). Moreover we have chosen a subsequence \(\{R\}\) such that \(\left\{P_{\mathbf{U}_{R}}\right\}_{R}\) converges to a probability measure \(P_{U}\).

Since \(P_{U}\) is \(\theta\)-invariant and using the ergodic theorem and (4.30) we get
\[
\int \mathbf{f}(j, g) d P_{U}(j, g)=\int \mathbf{f}_{U}^{*}(j, g) d P_{U}(j, g)=\int W_{U}(j) d P_{U}(j, g) \geq \min _{\mathcal{A}_{1}} W
\]
where \(W\) can be defined using any family of sets satisfying (1.4), (1.5), not necessarily the family \(U\). Together with (4.33) we get
\[
W_{U}\left(j_{V}\right)=\limsup _{R \rightarrow \infty} \int \mathbf{f}(j, g) d P_{\mathbf{U}_{R}}(j, g) \geq \int \mathbf{f}(j, g) d P_{U}(j, g)=\int W_{U}(j) d P_{U}(j, g)
\]
and this is bounded below by \(\min _{\mathcal{A}_{1}} W\). From the minimality of \(j_{V}\) and since \(\min W_{U}=\) min \(W_{V}\), applying (4.34) to \(\left\{\mathbf{U}_{R}\right\}_{R}=\left\{\mathbf{V}_{R}\right\}_{R}\) implies that there is equality everywhere and therefore
\[
\text { (i) } \limsup _{R} \int \mathbf{f} d P_{\mathbf{V}_{R}}=\int \mathbf{f} d P_{V} \text {, (ii) } P_{V} \text {-almost every } j \text { minimizes } W \text {. }
\]

Since \(\mathbf{f}\) is continuous and bounded below on the support of \(P_{\mathbf{V}_{R}}\) independently of \(R\),
\[
\limsup _{R} \int \mathbf{f} d P_{\mathbf{v}_{R}}=\int \mathbf{f} d P_{V} \Longleftrightarrow \sup _{R} \int_{\{\mathbf{f}>M\}} \mathbf{f} d P_{\mathbf{v}_{R}} \xrightarrow{M \rightarrow+\infty} 0
\]
Now choose \(c>0\) such that \(\mathbf{U}_{c R} \subset \mathbf{V}_{R-C}\) for every \(R \geq 1\) and let \(P_{\mathbf{V}_{R}}^{\prime}\) be the image of the normalized Lebesgue measure on \(\mathbf{U}_{c R}\) by \(\lambda \mapsto \theta_{\lambda}\left(j_{V}, g_{\mathbf{V}_{R}}\right)\). Then
\[
P_{\mathbf{v}_{R}} \geq \frac{\left|\mathbf{U}_{c R}\right|}{\left|\mathbf{V}_{R-C}\right|} P_{\mathbf{V}_{R}}^{\prime} \geq \delta P_{\mathbf{V}_{R}}^{\prime},
\]
for some \(\delta>0\) independent of \(R\) (this follows from (1.5)). It follows that
\[
\sup _{R} \int_{\{\mathbf{f}>M\}} \mathbf{f} d P_{\mathbf{V}_{R}}^{\prime} \xrightarrow{M \rightarrow+\infty} 0
\]
and then that, choosing a subsequence \(\{R\}\) such that \(P_{\mathbf{V}_{R}}^{\prime} \rightarrow P_{V}^{\prime}\), that \(\limsup _{R} \int \mathbf{f} d P_{\mathbf{V}_{R}}^{\prime}=\) \(\int \mathbf{f} d P_{V}^{\prime}\) (cf. [Bi, Du]).

Now we claim that the support of \(P_{V}^{\prime}\) is included in the support of \(P_{V}\). Indeed if \(\varphi \geq 0\) is continuous with compact support in (Supp \(P_{V}\) ) \({ }^{c}\), then \(\int \varphi d P_{\mathbf{V}_{R}} \rightarrow \int \varphi d P_{V}=0\) hence from (4.35)
\[
\delta \int \varphi d P_{\mathbf{V}_{R}}^{\prime} \xrightarrow{R \rightarrow \infty} 0
\]
and thus \(\int \varphi d P_{V}^{\prime}=\lim _{R} \int \varphi d P_{\mathbf{V}_{R}}^{\prime}=0\).
It follows that \(P_{V}^{\prime}\)-almost every \(j\) minimizes \(W_{U}\) and that
\[
\int \mathbf{f} d P_{\mathbf{V}_{R}}^{\prime} \xrightarrow{R \rightarrow \infty} \min W_{U} .
\]
But \(\int \mathbf{f} d P_{\mathbf{V}_{R}}^{\prime}=f_{\mathbf{U}_{c R}} \chi \mathbf{U}_{c R} d g_{\mathbf{V}_{R}}\) by definition of f and \(P_{\mathbf{V}_{R}}^{\prime}\) and using Corollary 4.12, we have that \(f_{\mathbf{U}_{c R}} \chi_{\mathbf{U}_{c R}} d\left(g_{\mathbf{V}_{R}}-g_{\mathbf{U}_{c R}}\right)\) tends to 0 as \(R \rightarrow+\infty\). Therefore \(\int \mathbf{f} d\left(P_{\mathbf{V}_{R}}^{\prime}-P_{\mathbf{U}_{c R}}\right)\) tends to 0 as well, which together with (4.36) and (4.34) yields
\[
W_{U}\left(j_{V}\right)=\limsup _{R \rightarrow+\infty} \int \mathbf{f} d P_{\mathbf{U}_{c R}}=\min _{\mathcal{A}_{1}} W_{U} .
\]
It follows that \(j_{V}\) minimizes \(W_{U}\). \(\square\)

\subsection*{4.3 Proof of Proposition 4.2 and Corollaries 4.4, 4.5}

The first lemma (whose proof is postponed to the end of the subsection) serves to extract a good boundary. We denote by \(W_{K}\) the renormalized energy relative to the family \(\left\{K_{R}=\right.\) \(\left.[-R, R]^{2}\right\}_{R}\).

Lemma 4.14. Let \(G\) satisfy the assumptions of Proposition 4.2. Then for any \(\gamma \in(0,1)\), any \(R\) large enough depending on \(\gamma\), and any \(p \in[1,2\) ) there exists, for any \(j \in G\), some \(t \in\left[R-2 R^{\gamma}, R-R^{\gamma}\right]\) such that
\[
\int_{\partial K_{t}}|j|^{p} \leq C_{p} R^{2-\gamma}
\]
\[
\lim _{R \rightarrow \infty} \frac{W\left(j, \mathbf{1}_{K_{t}}\right)}{\left|K_{t}\right|}=W_{K}(j), \quad\left|\nu\left(K_{t}\right)-\left|K_{t}\right|\right| \leq C R^{2-\gamma},
\]
where \(C, C_{p}\) do not depend on \(j \in G\), and where the convergence in (4.38) is uniform with respect to \(j \in G\).

The next steps consist in modifying \(j\) in \(K_{R} \backslash K_{t}\) so that \(j \cdot \tau=0\) on \(\partial K_{R}\), and so that the ensuing modification of \(W\left(j, \mathbf{1}_{K_{R}}\right)\) is negligible compared to \(R^{2}\) as \(R \rightarrow+\infty\). This relies on the following two lemmas.

Lemma 4.15. Let \(\mathcal{R}\) be a rectangle with sidelengths in \(\left[\frac{L}{2}, \frac{3 L}{2}\right]\). Let \(p \in(1,2)\). Let \(g \in L^{p}(\partial \mathcal{R})\) be a function which is 0 except on one side of the rectangle \(\mathcal{R}\). Let \(m\) be a constant such that \((m-1)|\mathcal{R}|=-\int_{\partial \mathcal{R}} g\). Then the mean zero solution to
\[
\begin{cases}-\Delta u=m-1 & \text { in } \mathcal{R} \\ \frac{\partial u}{\partial \nu}=g & \text { on } \partial \mathcal{R}\end{cases}
\]
satisfies for every \(q \in[1,2 p]\)
\[
\int_{\mathcal{R}}|\nabla u|^{q} \leq C_{p, q} L^{2-\frac{q}{p}}\|g\|_{L^{p}(\partial \mathcal{R})}^{q} .
\]
Proof. We write the solution \(u\) of (4.39) as \(u=u_{1}+u_{2}\) where
\[
\begin{cases}-\Delta u_{1}=m-1 & \text { in } \mathcal{R} \\ \frac{\partial u_{1}}{\partial \nu}=\bar{g} & \text { on } \partial \mathcal{R}\end{cases}
\]
where \(\bar{g}\) is equal to the average of \(g\) on the side where \(g\) is supported and is 0 on the other sides; and
\[
\begin{cases}-\Delta u_{2}=0 & \text { in } \mathcal{R} \\ \frac{\partial u_{2}}{\partial \nu}=g-\bar{g} & \text { on } \partial \mathcal{R} .\end{cases}
\]
Assume that \(\mathcal{R}=\left[0, \ell_{1}\right] \times\left[0, \ell_{2}\right]\), with \(\ell_{i} \in\left[\frac{L}{2}, \frac{3 L}{2}\right]\), and that \(\bar{g}\) is supported on the side \(x_{2}=0\). Then, up a constant, the solution of (4.41) is \(u_{1}\left(x_{1}, x_{2}\right)=\frac{m-1}{2}\left(x_{2}-\ell_{2}\right)^{2}\). Therefore
\[
\int_{\mathcal{R}}\left|\nabla u_{1}\right|^{q}=(m-1)^{q} \ell_{1} \int_{0}^{\ell_{2}}\left(x_{2}-\ell_{2}\right)^{q} d x_{2}=(m-1)^{q} \ell_{1} \frac{\ell_{2}^{q+1}}{q+1} \leq C(m-1)^{q} L^{2+q}
\]
Then, \(m-1=-\frac{1}{\ell_{1} \ell_{2}} \int_{\partial \mathcal{R}} g\) and using Hölder's inequality \(|m-1| \leq C L^{-2}\|g\|_{L^{p}(\partial \mathcal{R})} L^{1-\frac{1}{p}}\). Inserting above we are led to
\[
\int_{\mathcal{R}}\left|\nabla u_{1}\right|^{q} \leq C_{p, q} L^{2-\frac{q}{p}}\|g\|_{L^{p}(\partial \mathcal{R})}^{q} .
\]
For \(u_{2}\), note that the conjugate harmonic function \(u_{2}^{*}\) has trace \(\varphi\) which satisfies \(\partial_{\tau} \varphi=\) \(g-\bar{g}\), hence \(\|\nabla \varphi\|_{L^{p}(\partial \mathcal{R})} \leq\|g-\bar{g}\|_{L^{p}(\partial \mathcal{R})}\). Then from the Sobolev imbedding \(W^{1, p}(\partial \mathcal{R}) \hookrightarrow\) \(W^{1-\frac{1}{2 p}, 2 p}(\partial \mathcal{R})\), which is the trace space of \(W^{1,2 p}(\mathcal{R})\), and elliptic regularity it follows that
\[
\left\|\nabla u_{2}\right\|_{L^{2 p}(\mathcal{R})}=\left\|\nabla u_{2}^{*}\right\|_{L^{2 p}(\mathcal{R})} \leq C_{\mathcal{R}}\|g-\bar{g}\|_{L^{p}(\partial \mathcal{R})},
\]
and it is easy to check that the constant \(C_{\mathcal{R}}\) may be chosen to depend only on \(p, L\) and not on \(\ell_{i}\), as long as \(\ell_{i} \in\left[\frac{L}{2}, \frac{3 L}{2}\right]\). Scaling arguments then show that for some \(C_{p, q}\) independent of \(L\) we have
\[
\int_{\mathcal{R}}\left|\nabla u_{2}\right|^{q} \leq C_{p, q} L^{2-\frac{q}{p}}\|g\|_{L^{p}(\partial \mathcal{R})}^{q}
\]
Combining (4.42) and (4.43), we obtain the result (4.40). \(\square\)

Lemma 4.16. Let \(\mathcal{R}\) be a rectangle of barycenter 0, and sidelengths \(\in \sqrt{2 \pi}\left[\frac{1}{2}, \frac{3}{2}\right]\), and let \(m\) be a constant such that \(m|\mathcal{R}|=2 \pi\). Then the solution to
\[
\begin{cases}-\Delta f=2 \pi \delta_{0}-m & \text { in } \mathcal{R} \\ \frac{\partial f}{\partial \nu}=0 & \text { on } \partial \mathcal{R}\end{cases}
\]
satisfies
\[
\left.\lim _{\eta \rightarrow 0}\left|\int_{\mathcal{R} \backslash B(0, \eta)}\right| \nabla f\right|^{2}+2 \pi \log \eta \mid \leq C
\]
where \(C\) is universal, and for every \(1 \leq q<2\)
\[
\int_{\mathcal{R}}|\nabla f|^{q} \leq C_{q},
\]
where \(C_{q}\) depends only on \(q\).
Proof. This is a standard computation, of the type of [BBH], Chap. 1, observing that \(f=\) \(-\log |x|+S(x)\) where \(S\) is a \(C^{1}\) function. \(\square\)

\subsection*{4.3.1 Proof of Proposition 4.2}

Let \(j \in G\). Apply Lemma 4.14 with \(p \in\left(\frac{3}{2}, 2\right)\) and \(\gamma=\frac{3}{4}\). For any \(R\) large enough it provides us with a square \(K_{t}\), where \(t\) depends on \(j \in G\) but satisfies
\[
R^{\frac{3}{4}} \leq R-t \leq 2 R^{\frac{3}{4}} .
\]

We wish to extend \(j\) in \(K_{R} \backslash K_{t}\), keeping \(j\) and \(\Lambda\) unchanged in \(K_{R} \backslash K_{t}\), to obtain a \(j_{R}\) satisfying \(j_{R} \cdot \tau=0\) on \(\partial K_{R}\) and \(\operatorname{curl} j_{R}=2 \pi \sum_{p \in \Lambda_{R}} \delta_{p}-1\) - while the extension's contribution to the renormalized energy remains negligible compared to \(R^{2}\), uniformly with respect to \(j \in G\).

Below, the notations \(o(\cdot), \sim\) and \(O(\cdot)\) are understood with respect to \(R \rightarrow+\infty\), and uniform with respect to \(j \in G\).

We divide each side of \(K_{t}\) into \([\sqrt{R}]\) intervals, so that there are a total of \(4[\sqrt{R}]\) intervals, which we label \(\left\{I_{i}\right\}_{i}\), of length \(\frac{2 t}{[\sqrt{R}]}\), which is equivalent to \(2 \sqrt{R}\) as \(R \rightarrow+\infty\), uniformly with respect to \(t\) satisfying (4.46). For each \(i\) we consider the square \(K_{i} \subset K_{R} \backslash K_{t}\) with one side equal to \(I_{i}\). By perturbing the length of the other side of an amount which is \(O(1 / \sqrt{R})\) as \(R \rightarrow \infty\) we may obtain a rectangle \(\mathcal{R}_{i}\) whose aspect ratio tends to 1 . and such that
\[
\left|\mathcal{R}_{i}\right|-\int_{I_{i}} j \cdot \tau \in 2 \pi \mathbb{N} .
\]

We let \(g_{i}\) denote the restriction of \(j \cdot \tau\) to \(I_{i}\) (and extend it by 0 on the rest of \(\partial \mathcal{R}_{i}\) ), and let \(m_{i}=1-\frac{\int_{\partial \mathcal{R}_{i}} g_{i}}{\left|\mathcal{R}_{i}\right|}\). Using Hölder's inequality, we have
\[
\left|m_{i}-1\right| \leq \frac{C}{\left|\mathcal{R}_{i}\right|}\left(\int_{I_{i}}|j \cdot \tau|^{p}\right)^{\frac{1}{p}} R^{\frac{1}{2}\left(1-\frac{1}{p}\right)} \leq C R^{\frac{1}{2}\left(-1-\frac{1}{p}\right)}\left(\int_{\partial K_{t}}|j|^{p}\right)^{\frac{1}{p}} .
\]
In view of (4.37), we deduce
\[
\left|m_{i}-1\right|=O\left(R^{-\frac{1}{2}-\frac{1}{2 p}+\frac{2}{p}-\frac{\gamma}{p}}\right)=o(1),
\]
since \(\gamma=\frac{3}{4}\) and \(p>\frac{3}{2}\).
By (4.47) and by choice of \(m_{i}\) we also have \(m_{i}\left|\mathcal{R}_{i}\right| \in 2 \pi \mathbb{N}\). We may thus tile \(\mathcal{R}_{i}\) by an integer number of rectangles \(\mathcal{R}_{i k}\), whose sidelengths are in \(\sqrt{2 \pi}\left[\frac{1}{2}, \frac{3}{2}\right]\) and such that for each \(i, k\), we have \(m_{i}\left|\mathcal{R}_{i k}\right|=2 \pi\). Since \(m_{i} \sim 1\), the number of rectangles inside each \(\mathcal{R}_{i}\) is equivalent to \(\left|\mathcal{R}_{i}\right| / 2 \pi \sim R / 2 \pi\) as \(R \rightarrow+\infty\).

On each of these rectangles, we may apply Lemma 4.16, which yields a function \(f_{i k}\) satisfying (4.44)-(4.45). We then define the vector field \(j_{1}\) in \(\cup_{i} \mathcal{R}_{i}\) by \(j_{1}=-\nabla f_{i k}\) in each \(\mathcal{R}_{i k}\). We can check that \(j_{1}\) satisfies
\[
\begin{cases}\operatorname{curl} j_{1}=2 \pi \sum_{p \in \Gamma} \delta_{p}-\sum_{i} m_{i} \mathbf{1}_{\mathcal{R}_{i}} & \text { in } \cup_{i} \mathcal{R}_{i} \\ j_{1} \cdot \tau=0 & \text { on } \partial\left(\cup_{i} \mathcal{R}_{i}\right)\end{cases}
\]
where \(\Gamma\) is the union over \(i, k\), of the centers of the rectangles \(\mathcal{R}_{i k}\). Indeed since \(\frac{\partial f_{i j}}{\partial \nu}=0\) no curl is created at the interfaces between the \(\mathcal{R}_{i k}\) 's, and no curl is created either at the interfaces between the \(\mathcal{R}_{i}\) 's.

Moreover, by (4.44)-(4.45), since the number of \(\mathcal{R}_{i k}\) for each \(i\) is of order \(\left|\mathcal{R}_{i}\right|\), and since the number of \(\mathcal{R}_{i}\) 's is \(O(\sqrt{R}), j_{1}\) satisfies
\[
\left.\lim _{\eta \rightarrow 0}\left|\int_{\cup_{i} \mathcal{R}_{i} \backslash \cup B(p, \eta)}\right| j_{1}\right|^{2}+\pi \# \Gamma \log \eta \left\lvert\, \leq C R^{\frac{3}{2}}\right.
\]
and for \(q<2\)
\[
\int_{\cup_{i} \mathcal{R}_{i}}\left|j_{1}\right|^{q} \leq C_{q} R^{\frac{3}{2}} .
\]

Since \(\left(m_{i}-1\right)\left|\mathcal{R}_{i}\right|=-\int_{\partial \mathcal{R}_{i}} g_{i}\), we may also apply Lemma 4.15 in each \(\mathcal{R}_{i}\) with \(g=g_{i}\) for boundary data. It yields a function \(u_{i}\) satisfying (4.40). We then define the vector field \(j_{2}\) as \(-\nabla^{\perp} u_{i}\) in each \(\mathcal{R}_{i}\). It satisfies
\[
\begin{cases}\operatorname{curl} j_{2}=\sum_{i} m_{i} \mathbf{1}_{\mathcal{R}_{i}}-1 & \text { in } \cup_{i} \mathcal{R}_{i} \\ j_{2} \cdot \tau=g & \text { on } \partial \cup_{i} \mathcal{R}_{i}\end{cases}
\]
where \(g=j \cdot \tau\) on \(\partial K_{t}\) and 0 on the rest of \(\partial\left(\cup_{i} \mathcal{R}_{i}\right)\). Indeed, \(g_{i}\) is only supported on the \(I_{i}\) i.e. on the sides of the \(\mathcal{R}_{i}\) which are in \(\partial K_{t}\), so \(j_{2} \cdot \tau=0\) on all the boundaries of the \(\mathcal{R}_{i}\) which intersect, therefore again no curl is created there. For every \(1 \leq q \leq 2 p\) we have, since \(\left|I_{i}\right| \sim \sqrt{R}\),
\[
\int_{\mathcal{R}_{i}}\left|j_{2}\right|^{q} \leq C_{p, q} R^{1-\frac{q}{2 p}}\left\|g_{i}\right\|_{L^{p}\left(\partial \mathcal{R}_{i}\right)}^{q} .
\]

Adding these relations, we obtain
\[
\int_{\cup_{i} \mathcal{R}_{i}}\left|j_{2}\right|^{q} \leq C_{p, q} R^{1-\frac{q}{2 p}} \sum_{i}\left(\int_{\partial \mathcal{R}_{i}}\left|g_{i}\right|^{p}\right)^{\frac{q}{p}} .
\]
But when \(q / p>1\) we have \(\sum_{i} x_{i}^{q / p} \leq\left(\sum_{i} \max \left(1, x_{i}\right)\right)^{q / p}\) and number of \(\mathcal{R}_{i}\) 's is \(O(\sqrt{R})\) hence,
\[
\int_{\cup_{i} \mathcal{R}_{i}}\left|j_{2}\right|^{q} \leq C_{p, q} R^{1-\frac{q}{2 p}}\left(\int_{\partial K_{t}}|g|^{p}+\sqrt{R}\right)^{\frac{q}{p}} .
\]
Using (4.37), we deduce, for all \(1 \leq q \leq 2 p\)
\[
\int_{\cup_{i} \mathcal{R}_{i}}\left|j_{2}\right|^{q} \leq C_{p, q} R^{1-\frac{q}{2 p}+\frac{q}{p}\left(2-\frac{3}{4}\right)} \leq C_{p, q} R^{1+\frac{3 q}{4 p}} .
\]
From now on we choose \(p \in\left(\frac{3}{2}, 2\right)\) and we have for every \(q<\frac{4 p}{3}\),
\[
\int_{\cup_{i} \mathcal{R}_{i}}\left|j_{2}\right|^{q} \leq C_{q} R^{\sigma}, \quad \text { for some } \sigma<2 .
\]

We can now define \(j_{R}\) more precisely. In \(\cup_{i} \mathcal{R}_{i}\) we let \(j_{R}=j_{1}+j_{2}\) and \(\nu_{R}=2 \pi \sum_{p \in \Gamma} \delta_{p}\). By summing (4.48) and (4.51) we have
\[
\begin{cases}\operatorname{curl} j_{R}=2 \pi \sum_{p \in \Gamma} \delta_{p}-1 & \text { in } \cup_{i} \mathcal{R}_{i} \\ j_{R} \cdot \tau=g & \text { on } \partial\left(\cup_{i} \mathcal{R}_{i}\right),\end{cases}
\]
where \(g=j \cdot \tau\) on \(\partial\left(\cup_{i} \mathcal{R}_{i}\right) \cap \partial K_{t}\) and \(g=0\) elsewhere. Also,
\[
\int_{\cup_{i} \mathcal{R}_{i} \backslash \cup B(p, \eta)}\left|j_{R}\right|^{2}=\int_{\cup_{i} \mathcal{R}_{i} \backslash \cup B(p, \eta)}\left|j_{1}\right|^{2}+\left|j_{2}\right|^{2}+2 j_{1} \cdot j_{2} .
\]
We have
\[
\left|\int_{\cup_{i} \mathcal{R}_{i} \backslash \cup B(p, \eta)} j_{1} \cdot j_{2}\right| \leq\left(\int_{\cup_{i} \mathcal{R}_{i}}\left|j_{1}\right|^{q^{\prime}}\right)^{1 / q^{\prime}}\left(\int_{\cup_{i} \mathcal{R}_{i}}\left|j_{2}\right|^{q}\right)^{1 / q}
\]
where \(q>2\) and \(\frac{1}{q^{\prime}}=1-\frac{1}{q}\). Using (4.50) and (4.53) where we can choose \(q>2\) since \(p>\frac{3}{2}\), we find
\[
\left|\int_{\cup_{i} \mathcal{R}_{i} \backslash \cup B(p, \eta)} j_{1} \cdot j_{2}\right| \leq C R^{\frac{3}{2 q^{\prime}}+\frac{\sigma}{q}}=o\left(R^{2}\right),
\]
since \(\sigma<2\) and \(\frac{1}{q^{\prime}}+\frac{1}{q}=1\). Inserting into (4.54) and combining with (4.49) and (4.52) we obtain
\[
\left.\lim _{\eta \rightarrow 0}\left|\int_{\cup_{i} \mathcal{R}_{i} \backslash \cup B(p, \eta)}\right| j_{R}\right|^{2}+\pi \# \Gamma \log \eta \left\lvert\,=O\left(R^{\frac{3}{2}}\right)+o\left(R^{2}\right)=o\left(R^{2}\right) .\right.
\]
There remains to define \(j_{R}\) in \(A:=K_{R} \backslash\left(K_{t} \cup_{i} \mathcal{R}_{i}\right)\). First we note that \(|A| \in 2 \pi \mathbb{N}\). Indeed, from \(\operatorname{curl} j=\nu-1\) and (4.47), we have
\[
2 \pi \#\left(\Lambda \cap K_{t}\right)-\left|K_{t}\right|=\int_{\partial K_{t}} j \cdot \tau=\sum_{i}\left|\mathcal{R}_{i}\right|(\bmod 2 \pi),
\]
thus \(|A|=\left|K_{R}\right|-\sum_{i}\left|\mathcal{R}_{i}\right|-\left|K_{t}\right|\) is in \(2 \pi \mathbb{N}\) if \(\left|K_{R}\right| \in 2 \pi \mathbb{N}\).
The set \(A\) can be described as follows: It is the union of four squares of sidelength \(R-t\) positioned at the corners of \(K_{R}\), and a union \(\cup_{i} \mathcal{R}_{i}^{\prime}\), where \(\mathcal{R}_{i}^{\prime}\) is a rectangle having a side of length \(\left|I_{i}\right|\) in common with \(\mathcal{R}_{i}\), and such that their union is isometric to \(I_{i} \times[0, R-t]\). Since both dimensions of these rectangles as well as those of the four squares tend to \(+\infty\) as \(R \rightarrow+\infty\), and since \(|A| \in 2 \pi \mathbb{N}\), it is possible to tile \(A\) by rectangles of area \(2 \pi\) and aspect ratio close to 1 . Applying Lemma 4.16 in each of them yields a current \(j_{A}\) which satisfies \(\operatorname{curl} j_{A}=2 \pi \sum_{p \in \Gamma^{\prime}} \delta_{p}-1\) in \(A\) and \(j_{A} \cdot \tau=0\) on \(\partial A\) - where \(\Gamma^{\prime}\) is the set of centers of the rectangles tiling \(A\).

The cardinal of \(\Gamma^{\prime}\) is \(|A| / 2 \pi\), which is \(O\left(R^{1+\frac{3}{4}}\right)\), and therefore from (4.44) we deduce
\[
\left.\lim _{\eta \rightarrow 0}\left|\int_{K_{R} \backslash\left(K_{t} \cup_{i} \mathcal{R}_{i}\right)}\right| j_{A}\right|^{2}+\pi \# \Gamma^{\prime} \log \eta \left\lvert\,=O\left(R^{\frac{7}{4}}\right)\right.,
\]
and from (4.45), for all \(1 \leq q<2\),
\[
\int_{K_{R} \backslash\left(K_{t} \cup_{i} \mathcal{R}_{i}\right)}\left|j_{A}\right|^{q} \leq C_{q} R^{\frac{7}{4}} .
\]

Letting \(j_{R}=j_{A}\) in \(A\) and
\[
\Lambda_{R}=\left(\Lambda \cap K_{t}\right) \cup \Gamma \cup \Gamma^{\prime}, \quad \nu_{R}=2 \pi \sum_{p \in \Lambda_{R}} \delta_{p}
\]
we have \(j=j_{R}\) in \(K_{t}, \nu_{R}=\nu\) in \(K_{t}, \operatorname{curl} j_{R}=\nu_{R}-1\) in \(K_{R}, j_{R} \cdot \tau=0\) on \(\partial K_{R}\), and combining (4.55), (4.54) and (4.38) we get
\[
\frac{W\left(j_{R}, \mathbf{1}_{K_{R}}\right)}{\left|K_{R}\right|}=W_{K}(j)+o(1) \quad \text { as } R \rightarrow+\infty,
\]
where the \(o(1)\) is uniform with respect to \(j \in G\). This completes the proof of Proposition 4.2. We also note that from (4.50), (4.53) and (4.56), for every \(1 \leq q<2\), we have
\[
\int_{K_{R} \backslash K_{t}}\left|j_{R}\right|^{q} \leq R^{\sigma} \quad \text { for some } \sigma<2 .
\]

\subsection*{4.3.2 Proof of Lemma 4.14}

Let \(G\) satisfy the assumptions of Proposition 4.2, and \(R>2\) with \(\left|K_{R}\right| \in 2 \pi \mathbb{N}, 0<\gamma<1\) be given. Assume \(j \in G\). In this proofs the constants and limits as \(R \rightarrow+\infty\) are understood to be uniform with respect to \(j \in G\).

Step 1: Denote by \(g_{R}\) the result of applying Proposition 4.9 in \(K_{R}\) to \((j, \nu)\). We apply (4.12) to functions of the form \(\chi(x)=\rho\left(\|x\|_{\infty}\right)\), i.e. whose level sets are squares, with the additional assumption that \(\rho^{\prime}(t)=0\) outside \([R-2, R-1]\) and \(\rho=0\) on \([R-1,+\infty]\). Since for any Radon measure \(\mu\) on \(K_{R}\) we have
\[
\int \chi d \mu=-\int_{0}^{R-1} \rho^{\prime}(t) \mu\left(K_{t}\right) d t
\]
we deduce that
\[
\int_{R-2}^{R-1}\left(W\left(j, \mathbf{1}_{K_{t}}\right)-g_{R}\left(K_{t}\right)\right) \rho^{\prime}(t) d t=-W(j, \chi)+\int \chi d g_{R} \leq C n(\log n+1)\left\|\rho^{\prime}\right\|_{\infty}
\]
where the last inequality is (4.12), and \(n=\#\{p \in \Lambda, B(p, C) \cap \operatorname{Supp} \nabla \chi \neq \varnothing\}\), so that \(2 \pi n \leq \nu\left(K_{R+C}\right)-\nu\left(K_{R-C}\right)\). Here \(C\) denotes a universal constant, hence independant of \(j \in G\). We deduce by duality that for some universal \(C>0\) we have
\[
\int_{R-2}^{R-1}\left|W\left(j, \mathbf{1}_{K_{t}}\right)-g_{R}\left(K_{t}\right)\right| d t \leq C n(\log n+1)
\]

On the other hand, Lemma 4.7 yields that for any \(p \in[1,2)\) and \(R>0\),
\[
\|j\|_{L^{p}\left(K_{R}\right)} \leq C R^{2 / p} \log ^{1 / 2} R,
\]
where \(C\) depends only on \(p\) and on the constants in (4.3) and (4.4). Arguing as in the proof of Lemma 4.11 this implies that
\[
n \leq \frac{1}{2 \pi}\left|\nu\left(K_{R+C}\right)-\nu\left(K_{R}\right)\right| \leq C R^{\theta\left(1-\frac{1}{p}\right)}\|j\|_{L^{p}\left(K_{R+2 C}\right)} \leq C R^{\theta\left(1-\frac{1}{p}\right)+\frac{2}{p}} \log ^{\frac{1}{2}} R \leq C R^{\beta}
\]
for some \(\beta<2\), where we have chosen \(p<2\) close enough to 2 and used \(\theta<2\) in (1.5). It then follows from (4.60), (4.61) that
\[
\frac{1}{R^{2}} \int_{R-2}^{R-1}\left|W\left(j, \mathbf{1}_{K_{t}}\right)-g_{R}\left(K_{t}\right)\right| d t \leq C R^{\beta-2} \log R
\]

Now denote by \(\left\{\chi_{R}\right\}_{R}\) a family of functions satisfying (1.3) relative to the family \(\left\{K_{R}\right\}_{R}\). We also assume \(\chi_{R} \leq 1\). Since \(g_{R} \geq-C\) and since \(\chi_{R}=1\) on \(K_{R-1}\) we have for any \(t \in[R-2, R-1]\) the inequalities
\[
\int \chi_{R-2} d g_{R}-C\left|K_{R-1} \backslash K_{R-3}\right| \leq g_{R}\left(K_{t}\right) \leq \int \chi_{R} d g_{R}+C\left|K_{R} \backslash K_{R-2}\right| \leq \int \chi_{R} d g_{R}+C R .
\]
and thus
\[
\int \chi_{R-2} d g_{R}-C R \leq g_{R}\left(K_{t}\right) \leq \int \chi_{R} d g_{R}+C R .
\]

Step 2: For any integer \(k \geq 1\) let \(\xi_{k}=\chi_{k+1}-\chi_{k}\), and let \(\xi_{0}=\chi_{1}\). Then \(\xi_{k} \geq 0\), since \(\chi_{k+1}=1\) on \(K_{k}\) and since \(\chi_{k} \leq 1\) and is supported in \(K_{k}\). Moreover \(\xi_{k}\) is supported in \(\mathcal{C}_{k}:=K_{k+1} \backslash K_{k-1}\). Since (4.3) holds, the number of integers \(k\) in \(\left[R-2 R^{\gamma}+1, R-R^{\gamma}\right]\) such that \(\nu\left(K_{k+2} \backslash K_{k-2}\right) \leq C R^{2-\gamma}\) is greater than \(R^{\gamma} / 2\) if \(C\) is chosen large enough. Similarly,
\[
\sum_{k=\left[R-2 R^{\gamma}\right]}^{\left[R-R^{\gamma}\right]} \int \xi_{k} d g_{R}=\int\left(\chi_{\left[R-R^{\gamma}\right]+1}-\chi_{\left[R-2 R^{\gamma}\right]}\right) d g_{R} \leq C R^{2}
\]
where we use Corollary 4.12, Remark 4.13 and (4.4). Since \(g_{R} \geq-C\) we have \(\int \xi_{k} d g_{R} \geq-C R\) and therefore the number of integer \(k\) 's between \(\left[R-2 R^{\gamma}\right]+1\) and \(\left[R-R^{\gamma}\right]\) such that
\(\int \xi_{k} d g_{R} \leq C R^{2-\gamma}\) is larger than \(R^{\gamma} / 2\) if \(C\) and \(R\) are chosen large enough, and thus such a \(k\) satisfying
\[
\nu\left(K_{k+2} \backslash K_{k-2}\right) \leq C R^{2-\gamma}, \quad \int \xi_{k} d g_{R} \leq C R^{2-\gamma}
\]
for some \(C\) uniform with respect to \(j \in G\).
Applying Proposition 4.9 in \(\mathcal{C}_{k}\) to \(\xi_{k}\), we have
\[
\left|W\left(j, \xi_{k}\right)-\int \xi_{k} d g_{R}\right| \leq C R^{2-\gamma} \log R
\]
hence \(W\left(j, \xi_{k}\right) \leq C R^{2-\gamma} \log R\) and applying Lemma 4.7 we find that for \(p<2\),
\[
\int_{C_{k}}\left|\xi_{k}\right|^{\frac{p}{2}}|j|^{p} \leq C R^{1-\frac{p}{2}}\left(R^{2-\gamma} \log R\right)^{\frac{p}{2}} \leq C R^{2-\gamma} .
\]
But \(\xi_{k}(x)=1\) if \(\|x\|_{\infty}=k\) and thus from the gradient bound \(\xi_{k} \geq 1 / 2\) if \(k-1 / C \leq\|x\|_{\infty} \leq\) \(k+1 / C\). Therefore
\[
\int_{K_{k-\frac{1}{C}} \backslash K_{k+\frac{1}{C}}}|j|^{p} \leq C R^{2-\gamma} .
\]
By a mean value argument on this integral as well as on (4.62) (applied with \(R=k+1\) ), we deduce the existence \(t \in[k-1, k]\) - hence \(t \in\left[R-2 R^{\gamma}, R-R^{\gamma}\right]\) - such that, one the one hand
\[
\int_{\partial K_{t}}|j|^{p} \leq C R^{2-\gamma},
\]
proving (4.37) since \(C\) is uniform with respect to \(j \in G\) - and on the other hand
\[
g_{R}\left(K_{t}\right)-W\left(j, \mathbf{1}_{K_{t}}\right) \leq C R^{\beta} \log R .
\]
Now, from (4.63) applied to \(R=k+1\) and using (4.12) in Proposition 4.9 together with (4.61) we obtain
\[
W\left(j, \chi_{R-2}\right)-C R^{\beta} \log R \leq g_{R}\left(K_{t}\right) \leq W\left(j, \chi_{R}\right)+C R^{\beta} \log R,
\]
Which together with (4.64) and in view of (4.4) yields (4.38). Finally,
\[
\left|\nu\left(K_{t}\right)-\left|K_{t}\right|\right|=\left|\int_{\partial K_{t}} j \cdot \tau\right| \leq\|j\|_{L^{p}\left(\partial K_{t}\right)}\left|\partial K_{t}\right|^{1-\frac{1}{p}} \leq C R^{2-\gamma},
\]
using (4.37). Lemma 4.14 is proved.

\subsection*{4.3.3 Proof of Corollary 4.4}

Let \(j \in \mathcal{A}_{1}\) be such that \(W_{K}(j)<+\infty\). Let \(R\) be such that \(R^{2} \in 8 \pi \mathbb{N}\), and \(j_{R}\) be obtained by applying Proposition 4.2 over \(K=[0, R] \times[0, R]\). We let \(\tilde{\jmath}_{R}=j_{R}-\nabla \zeta\), where \(\Delta \zeta=\operatorname{div} j_{R}\) on \(K\) and \(\zeta=0\) on \(\partial K\). Then \(\tilde{\jmath}_{R}=-\nabla^{\perp} H_{R}\) in \(K\) since \(\operatorname{div} \tilde{\jmath}_{R}=0\) there, and we have \(\partial_{\nu} H_{R}=0\) on \(\partial K\) since \(\tilde{\jmath}_{R} \cdot \tau=j_{R} \cdot \tau=0\) there. Thus defining \(H_{R}\) on \(K_{R}=[-R, R] \times[-R, R]\) by letting \(H_{R}( \pm x, \pm y)=H_{R}(x, y)\) we have \(-\Delta H_{R}=\sum_{p \in \Lambda_{R}} \delta_{p}-1\), where \(\Lambda_{R}\) is obtained from the restriction of curl \(j+1\) to \(K\) by reflections across the coordinate axis. Moreover \(H_{R}(-R, y)=H_{R}(R, y)\) and \(H_{R}(x,-R)=H_{R}(x, R)\) so that we may periodize \(H_{R}\) to have it
defined on \(\mathbb{R}^{2}\). Then \(j_{R}:=-\nabla^{\perp} H_{R}\) belongs to \(\mathcal{A}_{1}\) and since everything is periodic \(W\) can be computed through the results of Section 3.1;
\[
W_{K}\left(j_{R}\right)=\frac{W\left(j_{R}, \mathbf{1}_{K_{R}}\right)}{\left|K_{R}\right|} \leq W_{K}(j)+o(1) \quad \text { as } R \rightarrow \infty .
\]
The last assertion of the Corollary follows by taking \(j\) to minimize \(W_{K}\) over \(\mathcal{A}_{1}\) (a minimizer exists by Proposition 4.1), and remembering that the minimum does not depend on the choice of shapes used.

\subsection*{4.3.4 Proof of Corollary 4.5}

The proof of Corollary 4.5 consists in constructing a sequence from a Young measure on micropatterns, to use the terminology of [AM], while retaining an energy control. We thus assume \(P\) is a probability measure on \(L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)\) which is invariant under the action of translations and concentrated in \(\mathcal{A}_{1}\).

First we choose distances which metrize the topologies of \(L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)\) and \(\mathcal{B}\left(L_{\text {loc }}^{p}\right)\), the set of finite Borel measures on \(L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)\). For \(j_{1}, j_{2} \in L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)\) we let
\[
d_{p}\left(j_{1}, j_{2}\right)=\sum_{k=1}^{\infty} 2^{-k} \frac{\left\|j_{1}-j_{2}\right\|_{L^{p}(B(0, k))}}{1+\left\|j_{1}-j_{2}\right\|_{L^{p}(B(0, k))}} .
\]
On \(\mathcal{B}\left(L_{\text {loc }}^{p}\right)\) we define a distance by choosing a sequence of bounded continuous functions \(\left\{\varphi_{k}\right\}_{k}\) which is dense in \(C_{b}\left(L_{\text {loc }}^{p}\right)\) and we let, for any \(\mu_{1}, \mu_{2} \in \mathcal{B}\left(L_{\text {loc }}^{p}\right)\),
\[
d_{\mathcal{B}}\left(\mu_{1}, \mu_{2}\right)=\sum_{k=1}^{\infty} 2^{-k} \frac{\left|\left\langle\varphi_{k}, \mu_{1}-\mu_{2}\right\rangle\right|}{1+\left|\left\langle\varphi_{k}, \mu_{1}-\mu_{2}\right\rangle\right|},
\]
where we have used the notation \(\langle\varphi, \mu\rangle=\int \varphi d \mu\).
We have the following general facts.
Lemma 4.17. For any \(\varepsilon>0\) there exists \(\eta_{0}>0\) such that if \(P, Q \in \mathcal{B}\left(L_{\text {loc }}^{p}\right)\) and \(\|P-Q\|<\eta_{0}\), then \(d(P, Q)<\varepsilon\). Here \(\|P-Q\|\) denotes the total variation of the signed measure \(P-Q\), i.e. the supremum of \(\langle\varphi, P-Q\rangle\) over measurable functions \(\varphi\) such that \(|\varphi| \leq 1\).

In particular, if \(P=\sum_{i=1}^{\infty} \alpha_{i} \delta_{x_{i}}\) and \(Q=\sum_{i=1}^{\infty} \beta_{i} \delta_{x_{i}}\) with \(\sum_{i}\left|\alpha_{i}-\beta_{i}\right|<\eta_{0}\), then \(d_{\mathcal{B}}(P, Q)<\varepsilon\).

Lemma 4.18. Let \(K \subset L_{\mathrm{loc}}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)\) be compact. For any \(\varepsilon>0\) there exists \(\eta_{1}>0\) such that if \(x \in K, y \in L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)\) and \(d_{p}(x, y)<\eta_{1}\) then \(d_{\mathcal{B}}\left(\delta_{x}, \delta_{y}\right)<\varepsilon\).

Lemma 4.19. Let \(0<\varepsilon<1\). If \(\mu\) is a probability measure on a set \(A\) and \(f, g: A \rightarrow\) \(L_{\mathrm{loc}}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)\) are measurable and such that \(d_{\mathcal{B}}\left(\delta_{f(x)}, \delta_{g(x)}\right)<\varepsilon\) for every \(x \in A\), then
\[
d_{\mathcal{B}}\left(f^{\#} \mu, g^{\#} \mu\right)<C \varepsilon(|\log \varepsilon|+1) .
\]
Proof. Take any bounded continuous function \(\varphi_{k}\) defining the distance on \(\mathcal{B}\left(L_{\text {loc }}^{p}\right)\). Then if \(d_{\mathcal{B}}\left(\delta_{f(x)}, \delta_{g(x)}\right)<\varepsilon\) for any \(x \in L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)\) we have in particular
\[
\frac{\left|\varphi_{k}(f(x))-\varphi_{k}(g(x))\right|}{1+\left|\varphi_{k}(f(x))-\varphi_{k}(g(x))\right|} \leq 2^{k} \varepsilon .
\]

It follows that
\[
d_{\mathcal{B}}\left(f^{\#} \mu, g^{\#} \mu\right) \leq \sum_{k} 2^{-k} \min \left(\varepsilon 2^{k}, 1\right) \leq \varepsilon\left(\left[\log _{2} \varepsilon\right]+1\right)+\sum_{k=\left[\log _{2} \varepsilon\right]+1}^{\infty} 2^{-k} \leq C \varepsilon(|\log \varepsilon|+1) .
\] \(\square\)

Selection of a good subset of \(L_{\text {loc }}^{p}\). We must restrict to a compact subset of \(L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)\) in a suitable way. This is not surprising when constructing an approximation: note that the set of micropatterns in [AM] is assumed to be compact, and we need to reduce to this case. This is the aim of the following Lemma.

Lemma 4.20. Given \(P\) as above and \(\varepsilon, R>0\) there exist subsets \(H_{\varepsilon} \subset G_{\varepsilon}\) in \(L_{\mathrm{loc}}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)\) with \(G_{\varepsilon}\) compact and such that:
\begin{itemize}
\item[i)] \(\eta_{0}\) being given by Lemma 4.17 we have
\[
P\left(G_{\varepsilon}{ }^{c}\right)<\min \left(\eta_{0}{ }^{2}, \eta_{0} \varepsilon\right), \quad P\left(H_{\varepsilon}^{c}\right)<\min \left(\eta_{0}, \varepsilon\right) .
\]
\item[ii)] For every \(j \in H_{\varepsilon}\) there is a subset \(\Gamma(j) \subset K_{R}\) such that
\[
|\Gamma(j)|<C R^{2} \eta_{0} \text { and } \lambda \notin \Gamma(j) \Longrightarrow \theta_{\lambda} j \in G_{\varepsilon} .
\]
\item[iii)]
\[
W_{K}(j) \text { and } \frac{\nu\left(K_{t}\right)}{t^{2}} \text { are bounded uniformly with respect to } j \in G_{\varepsilon} \text { and } t>1 \text {, }
\]
where \(\operatorname{curl} j=\nu-1\), and the convergence in the definition of \(W_{K}(j)\) is uniform.
\item[iv)] We have
\[
d_{\mathcal{B}}\left(P, P^{\prime \prime}\right)<C \varepsilon(|\log \varepsilon|+1), \quad \text { where } \quad P^{\prime \prime}=\int_{H_{\varepsilon}} \frac{1}{\left|K_{R}\right|} \int_{K_{R} \backslash \Gamma(j)} \delta_{\theta_{\lambda} j} d \lambda d P(j)
\]
\end{itemize}
Moreover, there exists a partition \(H_{\varepsilon}=\cup_{i=1}^{N_{\varepsilon}} H_{\varepsilon}^{i}\) such that \(\operatorname{diam}\left(H_{\varepsilon}^{i}\right)<\eta_{3}\), where \(\eta_{3}\) is such that
\[
j \in H_{\varepsilon}, d_{p}\left(j, j^{\prime}\right)<\eta_{3}, \lambda \in K_{R} \backslash \Gamma(j) \Longrightarrow d_{\mathcal{B}}\left(\delta_{\theta_{\lambda} j}, \delta_{\theta_{\lambda} j^{\prime}}\right)<\varepsilon ;
\]
and for all \(1 \leq i \leq N_{\varepsilon}\) there exists \(J_{i} \in H_{\varepsilon}^{i}\) such that
\[
W_{K}\left(J_{i}\right)<\inf _{H_{\varepsilon}^{i}} W_{K}+\varepsilon .
\]

Proof. Choice of \(G_{\varepsilon}\). Since \(L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)\) is Polish we can always find a compact set \(G_{\varepsilon}\) satisfying (4.65) and \(P\left(G_{\varepsilon}{ }^{c}\right)<\eta_{0}\). Then from Lemma 4.17, \(P\left\llcorner G_{\varepsilon}\right.\) (the restriction of \(P\) to \(G_{\varepsilon}\) ) satisfies \(d_{\mathcal{B}}\left(P, P\left\llcorner G_{\varepsilon}\right)<\varepsilon\right.\).

From the translation-invariance of \(P\), we have for any \(\lambda\) that \(P\left(\theta_{\lambda} G_{\varepsilon}\right)>1-\eta_{0}\) and therefore that \(d_{\mathcal{B}}\left(P, P\left\llcorner\theta_{\lambda} G_{\varepsilon}\right)<\varepsilon\right.\). It follows that for any \(\lambda \in \mathbb{R}^{2}\) we have \(\left\|P-P_{\lambda}\right\|<\eta_{0}\) and then \(d_{\mathcal{B}}\left(P, P_{\lambda}\right)<\varepsilon\), where
\[
P_{\lambda}=\int_{\theta_{\lambda} G_{\varepsilon}} \delta_{j} d P(j)=\int_{G_{\varepsilon}} \delta_{\theta_{\lambda} j} d P(j)
\]
Then using Lemma 4.19 we deduce that if \(A \subset \mathbb{R}^{2}\) is any measurable set of positive measure, then
\[
d_{\mathcal{B}}\left(P, P^{\prime}\right)<C \varepsilon(|\log \varepsilon|+1), \quad \text { where } \quad P^{\prime}=\int_{G_{\varepsilon}} f_{A} \delta_{\theta_{\lambda} j} d \lambda d P(j)
\]

Moreover, since \(P\) is invariant, choosing \(\chi\) to be a smooth positive function with integral 1 supported in \(B(0,1)\), the ergodic theorem (as in [Be]) ensures that for \(P\)-almost every \(j\) the limit
\[
\lim _{t \rightarrow+\infty} \frac{1}{\left|K_{t}\right|} \int_{K_{t}} W(j(\lambda+\cdot), \chi(\lambda+\cdot)) d \lambda
\]
exists. Then \(\mathbf{1}_{K_{t}} * \chi\) is a family of functions which satisfies (1.3) with respect to the family of squares \(\left\{K_{t}\right\}_{t}\), and from the definition of the renormalized energy relative to \(\left\{K_{t}\right\}_{t}\) we may rewrite the limit above as
\[
W_{K}(j)=\lim _{t \rightarrow+\infty} \frac{1}{\left|K_{t}\right|} W\left(j, \mathbf{1}_{K_{t}} * \chi\right) .
\]
By Egoroff's theorem we may choose the compact set \(G_{\varepsilon}\) above to be such that, in addition to (4.71), the convergence in (4.72) is uniform on \(G_{\varepsilon}\). In fact, since \(W_{K}(j)<+\infty\) and \(\limsup _{t} \nu\left(K_{t}\right) / t^{2}<+\infty\) for \(P\)-a.e. \(j\), where \(\operatorname{curl} j=\nu-1\), we may choose \(G_{\varepsilon}\) such that (4.67) holds.

The difficulty we have to face next is that \(\theta_{\lambda} j\) need not belong to \(G_{\varepsilon}\) if \(j\) does.
Choice of \(H_{\varepsilon}\). For \(j \in G_{\varepsilon}\), let \(\Gamma(j)\) be the set of \(\lambda\) 's in \(K_{R}\) such that \(\theta_{\lambda} j \notin G_{\varepsilon}\). Since, from (4.65) and the translation-invariance of \(P\), for any \(\lambda \in \mathbb{R}^{2}\) we have \(P\left(\theta_{\lambda}\left(G_{\varepsilon}\right)^{c}\right)<\eta_{0}{ }^{2}\), it follows from Fubini's theorem that
\[
\int_{G_{\varepsilon}}|\Gamma(j)| d P(j)=\int_{K_{R}} P\left(\left(\theta_{\lambda} G_{\varepsilon}\right)^{c}\right) d \lambda<4 R^{2} \min \left(\eta_{0}^{2}, \eta_{0} \varepsilon\right) .
\]
Therefore, letting
\[
H_{\varepsilon}=\left\{j \in G_{\varepsilon}:|\Gamma(j)|<4 R^{2} \eta_{0}\right\},
\]
we have that (4.65) holds. Combining (4.65) and (4.73) with Lemma 4.17, we deduce from (4.71) that (4.68) holds.

Then we use the fact that \(G_{\varepsilon}\) is compact and Lemma 4.18 to find that there exists \(\eta_{4}>0\) such that
\[
\forall j \in G_{\varepsilon}, \forall j^{\prime} \in L_{\mathrm{loc}}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right), \quad d_{p}\left(j, j^{\prime}\right)<\eta_{4} \Longrightarrow d_{\mathcal{B}}\left(\delta_{j}, \delta_{j^{\prime}}\right)<\varepsilon .
\]
Moreover, from the continuity of \((\lambda, j) \mapsto \theta_{\lambda} j\), there exists \(\eta_{3}>0\) such that
\[
\forall j \in G_{\varepsilon}, \forall \lambda \in K_{R}, \quad d_{p}\left(j, j^{\prime}\right)<\eta_{3} \Longrightarrow d_{p}\left(\theta_{\lambda} j, \theta_{\lambda} j^{\prime}\right)<\eta_{4} .
\]

Now if \(j \in H_{\varepsilon}\) and \(\lambda \in K_{R}\) this implies that if \(d_{p}\left(j, j^{\prime}\right)<\eta_{3}\) then \(d_{p}\left(\theta_{\lambda} j, \theta_{\lambda} j^{\prime}\right)<\eta_{4}\). But if \(\lambda \notin \backslash \Gamma(j)\) we have \(\theta_{\lambda} j \in G_{\varepsilon}\) hence applying (4.74) to \(\theta_{\lambda} j, \theta_{\lambda} j^{\prime}\), we get (4.69).

Choice of \(J_{1}, \ldots, J_{N_{\varepsilon}}\). Now we cover the relatively compact \(H_{\varepsilon}\) by a finite number of balls \(B_{1}, \ldots, B_{N_{\varepsilon}}\) of radius \(\eta_{3} / 2\) and derive from it a partition of \(H_{\varepsilon}\) by sets with diameter less than \(\eta_{3}\) by letting \(H_{\varepsilon}^{1}=B_{1} \cap H_{\varepsilon}\) and
\[
H_{\varepsilon}^{i+1}=B_{i+1} \cap H_{\varepsilon} \backslash\left(B_{1} \cup \cdots \cup B_{i}\right) .
\]
We then have
\[
H_{\varepsilon}=\bigcup_{i=1}^{N_{\varepsilon}} H_{\varepsilon}^{i}, \quad \operatorname{diam}\left(H_{\varepsilon}^{i}\right)<\eta_{3}(R),
\]
where the union is disjoint. Then we may choose \(J_{i} \in H_{\varepsilon}^{i}\) such that (4.70) holds. \(\square\)

Completion of the construction. First we apply Proposition 4.2 with \(G=G_{\varepsilon}\). The proposition yields \(R_{0}>1\) such that for any \(j \in G_{\varepsilon}\) and any \(R>R_{0}\) such that \(\left|K_{R}\right| \in 2 \pi \mathbb{N}\) there exists \(j_{R}\) defined in \(K_{R}\) such that (4.5) is satisfied and such that, if \(x \in K_{R-2 R^{3 / 4}}\), then \(j_{R}(x)=j(x)\). Moreover,
\[
\frac{W\left(j_{R}, \mathbf{1}_{K_{R}}\right)}{\left|K_{R}\right|} \leq W_{K}(j)+\varepsilon .
\]

We choose \(R_{\varepsilon}>R_{0}\) such that \(\left|K_{R_{\varepsilon}}\right| \in 2 \pi \mathbb{N}\) and large enough so that
\[
K_{R_{\varepsilon}\left(1-\eta_{0}\right)} \subset\left\{x: d\left(x, K_{R_{\varepsilon}}{ }^{c}\right)>R_{\varepsilon}{ }^{\frac{3}{4}}\right\} .
\]
where \(\eta_{0}\) is the constant in Lemma 4.17.
If \(\lambda \in K_{R_{\varepsilon}\left(1-\eta_{0}\right)}\) and since \(j(x)=j_{R_{\varepsilon}}(x)\) if \(d\left(x, K_{R_{\varepsilon}}{ }^{c}\right)>R_{\varepsilon}{ }^{\frac{3}{4}}\), we deduce from (4.77) that \(\theta_{\lambda} j_{R_{\varepsilon}}=\theta_{\lambda} j\) in \(B\left(0, R_{\varepsilon}{ }^{\frac{3}{4}}\right)\) as soon as \(\eta_{0} R_{\varepsilon}>2 R_{\varepsilon}{ }^{\frac{3}{4}}\), so that from the definition of \(d_{p}\), taking \(R_{\varepsilon}\) larger if necessary,
\[
\forall j^{\prime} \in L_{\mathrm{loc}}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right), \forall \lambda \in K_{R_{\varepsilon}\left(1-\eta_{0}\right)}, \quad j^{\prime}=j_{R_{\varepsilon}} \text { on } K_{R_{\varepsilon}} \Longrightarrow d_{p}\left(\theta_{\lambda} j, \theta_{\lambda} j^{\prime}\right)<\eta_{1},
\]
where \(\eta_{1}\) comes from Lemma 4.18 applied on \(G_{\varepsilon}\), i.e. is such that
\[
j \in G_{\varepsilon}, j^{\prime} \in L_{\mathrm{loc}}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right) \text { and } d_{p}\left(j, j^{\prime}\right)<\eta_{1} \Longrightarrow d_{\mathcal{B}}\left(\delta_{j}, \delta_{j^{\prime}}\right)<\varepsilon .
\]
Having chosen \(R_{\varepsilon}\), we get from Lemma 4.20 a set \(H_{\varepsilon}\) and a partition \(H_{\varepsilon}=\cup_{i=1}^{N_{\varepsilon}} H_{\varepsilon}^{i}\) and in each \(H_{\varepsilon}^{i}\) a current \(J_{i}\) satisfying (4.70). We also choose an arbitrary \(J_{0} \in \mathcal{A}_{1}\) such that \(W_{K}\left(J_{0}\right)<+\infty\).

Second we choose an integer \(q_{\varepsilon}\) large enough so that
\[
\frac{N_{\varepsilon}}{q_{\varepsilon}^{2}}<\eta_{0}, \quad \frac{N_{\varepsilon}}{q_{\varepsilon}^{2}} \times \max _{0 \leq i \leq N_{\varepsilon}} W_{K}\left(J_{i}\right)<\varepsilon .
\]

