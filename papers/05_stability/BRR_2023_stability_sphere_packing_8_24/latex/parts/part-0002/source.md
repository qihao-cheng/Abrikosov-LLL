In particular, in dimension 8 we can promptly conclude that \(\Lambda_{(a)}=\Phi_{(a)} E_{8}\) for an orthogonal transformation \(\Phi_{(a)} \in O(8)\). For any \(x \in a^{\prime}+K\), if \(x=\sum_{i=1}^{8} \lambda_{i} w_{i}\), then Lemma 2.3 and (C) yield that
\[
\left|\lambda_{i}\right|=O(R) \text { for } i=1, \ldots, 8 .
\]
It follows that there exists \(Z \subset E_{8}\) such that
\[
d_{H}\left(\bar{S}, \Phi_{(a)} Z\right)=O\left(R^{4} \alpha_{8}\left(2^{20} R\right) \varepsilon^{\frac{1}{4}}\right)
\]
and hence (4.14) yields that
\[
d_{H}\left(S^{\prime}, \Phi_{(a)} Z\right)=O\left(R^{4} \alpha_{8}\left(2^{20} R\right) \varepsilon^{\frac{1}{4}}\right) .
\]
Finally, notice that, from this construction, points in \(S^{\prime}\) are in bijection to those of \(\Phi_{(a)} Z\). Moreover, we know that \(\left(1+\frac{10}{R}\right) V(K) \geq \# S^{\prime} \geq\left(1-\frac{4}{\sqrt{R}}\right) V(K)\), and thus we conclude that
\[
\left|\frac{\#\left(\Phi_{(a)} Z\right)}{\#\left(\left(\Phi_{(a)} E_{8}\right) \cap\left(a+K+\sqrt{2} B^{8}\right)\right)}-1\right| \leq \frac{300}{\sqrt{R}} .
\]
By using the explicit bound on \(\alpha_{8}(\cdot)\) given in Lemma 2.2 and choosing \(R=\frac{\log \left(\frac{1}{\varepsilon}\right)}{\log \log \left(\frac{1}{\varepsilon}\right)}\), we obtain all the claims of Theorem 1.5. \(\square\)

Proof of Theorem 1.6. As the proof of Theorem 1.6 is, in technical terms, almost identical to that of Theorem 1.5, we only highlight the outcome of each step. Suppose, thus, that \(\Lambda+S+B^{24}\) is a packing. Then:

Step 1: discarding a small set. In this first step, we also obtain an exceptional set \(S_{0} \subset S\) such that \(\# S_{0} \leq 2 \operatorname{det} \Lambda \sqrt{\varepsilon}\) and \(g_{24}(\|v-w+z\|)>-\sqrt{\varepsilon}\) for \(v, w \in S \backslash S_{0}\) and \(z \in \Lambda\).

Moreover, we also obtain that the set \(A \subset \mathbb{R}^{24}\) where \(\#((S+\Lambda) \cap(x+K)) \geq\left(1-\frac{4}{\sqrt{R}}\right) V(K)\) and \(\left(S_{0}+\Lambda\right) \cap(x+K)=\emptyset\) for each \(x \in A\) has probability at least \(1-\frac{8}{\sqrt{R}}\).

Step 2: constructing a sublattice close by \(S^{\prime}\). Subsequently, we may exploit the fact that \(g_{24}(\| v-\) \(w+z \|)>-\sqrt{\varepsilon}\) for \(v, w \in S \backslash S_{0}\) and \(z \in \Lambda\) together with Lemma 2.2 in order to conclude that the origin-translated version \(S^{\prime}\) of \((S+\Lambda) \cap(a+K)\) satisfies analogues of (4.7) and (4.8). The crucial difference here is that the integers \(k_{i}, i=1,2,3\) in (4.7) are taken to be at least 2.

Step 3: proving the lattice is close to an even, unimodular lattice in dimension 24. Analogously as in Step 3 in the proof of Theorem 1.5 above, one also obtains the existence of a lattice \(L\) depending on \(a\) and \(S+\Lambda\) so that
\begin{itemize}
\item[(A)] For any \(v \in(S+\Lambda) \cap(a+K)\), there exists \(u \in L\) such that \(\left\|v-\left(s_{a}+u\right)\right\| \leq 2^{10^{10}} \alpha_{24}\left(2^{10^{10}} R\right) \varepsilon^{\frac{1}{4}}\);
\item[(B)] \(2^{-2000} \leq \operatorname{det} L \leq 1+\frac{8}{\sqrt{R}}\);
\item[(C)] \(L\) has a basis \(w_{1}, \ldots, w_{24}\) such that \(\prod_{i=1}^{24}\left\|w_{i}\right\| \leq 2^{3000}\left|\operatorname{det}\left[w_{1}, \ldots, w_{24}\right]\right|\), and if \(i, j=\) \(1, \ldots, 24\), then \(\frac{1}{2^{1000}} \leq\left\|w_{i}\right\| \leq 2^{1000}\) and there exists \(m_{i j} \in \mathbb{Z}\) with \(m_{i i} \in 2 \mathbb{Z}\) satisfying
\[
\left|\left\langle w_{i}, w_{j}\right\rangle-m_{i j}\right| \leq 2^{2^{2^{10}}} R^{15} \alpha_{24}\left(2^{10^{10}} R\right) \varepsilon^{\frac{1}{4}} .
\]
\end{itemize}
Step 4: conclusion. Finally, one concludes that there is an even, unimodular lattice \(\Lambda_{(a)}\) close to the lattice \(L\) constructed above, where closeness is to be understood in the sense of two reduced
bases of each being close to one another in norm. As in Step 4, we obtain that there exists \(X_{(a)} \subset \Lambda_{(a)}\) such that \(d_{H}\left(S^{\prime}, X_{(a)} \cap(a+K)\right)=O\left(R^{20} \alpha_{24}\left(2^{10^{10}} R\right) \varepsilon^{\frac{1}{4}}\right)\). Moreover, we have that
\[
\left|\frac{\#\left(X_{(a)}\right)}{\#\left(\Lambda_{(a)} \cap\left(a+K+2 B^{24}\right)\right)}-1\right| \leq \frac{300}{\sqrt{R}} .
\]

Thus, we must only conclude that \(\Lambda_{(a)}\) is congruent to the Leech lattice. In order to do so, we shall prove that \(\lambda\left(\Lambda_{(a)}\right) \geq 2\), which characterizes the Leech lattice uniquely among the 24 (classes of equivalence of) distinct even, unimodular lattices in dimension 24. In fact, suppose not, that is \(\lambda\left(\Lambda_{(a)}\right)=\sqrt{2}\). We then claim that there are two vectors \(z_{1}, z_{2} \in X_{(a)} \cap(a+K)\) with \(\left\|z_{1}-z_{2}\right\|=\sqrt{2}\).

Indeed, if that were not the case, associate to each \(z \in X_{(a)} \cap(a+K)\) the set \(\mathcal{V}(z)=\left\{z^{\prime} \in\right.\) \(\left.\Lambda_{(a)}:\left\|z-z^{\prime}\right\|=\sqrt{2}\right\}\). By assumption, \(\mathcal{V}(z) \neq \emptyset, \forall z \in X_{(a)}\).

But recall that we have supposed additionally that \(\left\|z_{i}-z_{j}\right\| \geq 2\) whenever \(z_{i}, z_{j} \in X_{(a)} \cap(a+K)\). Let then \(\tilde{z} \in \mathcal{V}\left(z_{1}\right) \cap \mathcal{V}\left(z_{2}\right), z_{1}, z_{2} \in X_{(a)} \cap(a+K)\). Then \(\left|z_{1}-z_{2}\right| \leq 2 \sqrt{2}\). Consider then a sublattice \(\Lambda_{(a)}^{\prime} \subset \Lambda_{(a)}\) such that \(\lambda\left(\Lambda_{(a)}^{\prime}\right)=4\), and \(\#\left(\Lambda_{(a)} / \Lambda_{(a)}^{\prime}\right) \leq 2^{100}\). Define then \(X_{(a)}^{\prime}\) to be the points in \(X_{(a)} \cap \Lambda_{(a)}^{\prime} \cap(a+K)\) at distance at least 2 from \(\partial(a+K)\). If \(\varepsilon\) is small enough, and hence \(V(K)\) is sufficiently large, we have
\[
\#\left(X_{(a)}^{\prime}\right) \geq \frac{1}{2^{200}} V(K) .
\]
Notice that now, if \(z_{1}, z_{2} \in X_{(a)}^{\prime}\), the sets \(\mathcal{V}\left(z_{1}\right)\) and \(\mathcal{V}\left(z_{2}\right)\) are disjoint. Moreover, by construction, \(\mathcal{V}(z) \subset a+K\) if \(z \in X_{(a)}^{\prime}\). Hence, by this and the assumption that there are no two points in \(X_{(a)}\) at distance \(\sqrt{2}\) from one another,
\[
\#\left((a+K) \cap\left(\Lambda_{(a)} \backslash X_{(a)}\right)\right) \geq \#\left(\bigcup_{z \in X_{(a)}^{\prime}} \mathcal{V}(z)\right) \geq 2 \#\left(X_{(a)}^{\prime}\right) \geq 2^{-199} V(K) .
\]
For \(\varepsilon\) small enough, this contradicts the fact that \(X_{(a)}\) occupies almost all of the space of \(\Lambda_{(a)}\) in \(a+K\), reflected in (4.22). Thus, there are two points \(z_{1}, z_{2} \in X_{(a)} \cap(a+K)\) with \(\left\|z_{1}-z_{2}\right\|=\sqrt{2}\), as claimed.

This, however, leads to another contradiction: for each \(z \in X_{(a)} \cap(a+K)\) there is a unique element \(v \in S^{\prime}\) so that \(\|v-z\|=O\left(R^{20} \alpha_{24}\left(2^{10^{10}} R\right) \varepsilon^{\frac{1}{4}}\right)<\frac{1}{20}\). Let \(v_{1}, v_{2} \in S^{\prime}\) be the corresponding such elements to \(z_{1}, z_{2} \in X_{(a)} \cap(a+K)\) found above. We would have \(\left\|v_{1}-v_{2}\right\| \leq \sqrt{2}+\frac{1}{10}\), while (4.7) in the 24-dimensional case, as remarked above, gives that \(\left\|v_{1}-v_{2}\right\|>2-\frac{1}{10}\) for \(\varepsilon\) sufficiently small. This contradiction stems from supposing that \(\lambda\left(\Lambda_{(a)}\right)=\sqrt{2}\), hence \(\lambda\left(\Lambda_{(a)}\right) \geq 2\), and therefore \(\Lambda_{(a)}\) is congruent to the Leech lattice, as desired. \(\square\)

\section*{5. Corollaries about bin packings and general packings}

This section is devoted to a series of generalizations of our main results, in particular, to the contexts of bin packings and general packings. We start by discussing a version of our results for bin packings. In more precise words, these are pakings of congruent spheres in a large convex container \(C\). Our main result regarding such types of packings is as follows.

Theorem 5.1. There exist explicitly computable values \(\tilde{\varepsilon}_{8}, \tilde{c}_{8}>0\) such for \(\varepsilon \in\left(0, \tilde{\varepsilon}_{8}\right), R_{\varepsilon}=\) \(\frac{|\log \varepsilon|}{\log |\log \varepsilon|}\) and a convex body \(C\) in \(\mathbb{R}^{8}\) with \(r(C) \geq \varepsilon^{-2}\), the following property holds:

If a packing \(\Xi+\frac{\sqrt{2}}{2} B^{8} \subset C\) of balls satisfies \(\# \Xi \geq(1-\varepsilon) V(C)\), and \(K\) is a convex body containing a ball of radius \(R_{\varepsilon}\) and having diameter \(\operatorname{diam} K \leq 2^{20} R_{\varepsilon}\), then with probability at
least \(1-\tilde{c}_{8} R_{\varepsilon}^{-\frac{1}{2}}\) with respect to the uniform density in \(C, x \in C\) satisfies that \(\#(\Xi \cap(x+K)) \geq\) \(\left(1-\tilde{c}_{8} R_{\varepsilon}^{-\frac{1}{2}}\right) V(K)\) and
\[
d_{H}(\Phi Z, \Xi \cap(x+K)) \leq \varepsilon^{\frac{1}{9}} \text { where } Z \subset E_{8} \text { and } \Phi \text { is an isometry of } \mathbb{R}^{8} \text {. }
\]
Moreover, the set \(Z\) has small gaps when compared to a localized version of \(E_{8}\), in the sense that
\[
\left|\frac{\#(\Phi Z)}{\#\left(\left(\Phi E_{8}\right) \cap(x+K)\right)}-1\right| \leq \frac{C}{\sqrt{R_{\varepsilon}}},
\]
for some absolute computable constant \(C>0\).

Theorem 5.2. There exist explicitly computable values \(\tilde{\varepsilon}_{24}, \tilde{c}_{24}>0\) such for \(\varepsilon \in\left(0, \tilde{\varepsilon}_{24}\right), R_{\varepsilon}=\) \(\frac{|\log \varepsilon|}{\log |\log \varepsilon|}\) and a convex body \(C\) in \(\mathbb{R}^{24}\) with \(r(C) \geq \varepsilon^{-2}\), the following property holds:

If a packing \(\Xi+B^{24} \subset C\) of balls satisfies \(\# \Xi \geq(1-\varepsilon) V(C)\), and \(K\) is a convex body containing a ball of radius \(R_{\varepsilon}\) and having diameter \(\operatorname{diam} K \leq 2^{140} R_{\varepsilon}\), then with probability at least \(1-\tilde{c}_{24} R_{\varepsilon}^{-\frac{1}{2}}\) with respect to the uniform density in \(C, x \in C\) satisfies that \(\#(\Xi \cap(x+K)) \geq\left(1-\tilde{c}_{24} R_{\varepsilon}^{-\frac{1}{2}}\right) V(K)\) and
\[
d_{H}(\Phi Z, \Xi \cap(x+K)) \leq \varepsilon^{\frac{1}{9}} \text { where } Z \subset \Lambda_{24} \text { and } \Phi \text { is an isometry of } \mathbb{R}^{24} \text {. }
\]
Moreover, the set \(Z\) has small gaps when compared to a localized version of \(\Lambda_{24}\), in the sense that
\[
\left|\frac{\#(\Phi Z)}{\|\left(\left(\Phi \Lambda_{24}\right) \cap(x+K)\right)}-1\right| \leq \frac{C^{\prime}}{\sqrt{R_{\varepsilon}}},
\]
where \(C^{\prime}>0\) is an absolute computable constant.
Remark 5.3. More precisely, \(d_{H}(\Phi Z, \Xi \cap(x+K)) \leq \tilde{c}_{8} e^{\frac{1}{\tilde{c}_{8}} R_{\varepsilon}} \varepsilon^{\frac{1}{8}}=\varepsilon^{\frac{1}{8}-o(1)}\) holds in Theorem 5.1 as \(\varepsilon\) goes to zero. Analogously, \(d_{H}(\Phi Z, \Xi \cap(x+K)) \leq \tilde{c}_{24} e^{\frac{1}{\tilde{c}_{24}} R_{\varepsilon}} \varepsilon^{\frac{1}{8}}=\varepsilon^{\frac{1}{8}-o(1)}\) also holds in Theorem 5.2 as \(\varepsilon \rightarrow 0\).

It follows from (5.1) (resp (5.2)) that Theorem 5.1 (resp. Theorem 5.2) applies to the densest (finite) packing of balls of radius \(\frac{\sqrt{2}}{2}\) into \(C\).

Before moving on to the proofs of Theorems 5.1 and 5.2, we first prove that their statement are, in fact, nontrivial. This is the content of the following proposition

Proposition 5.4. The following assertions hold.
\begin{itemize}
\item[(1)] Given \(C \subset \mathbb{R}^{8}\) with inradius \(r(C) \geq 16\), there exists a finite packing \(\Xi+\frac{\sqrt{2}}{2} B^{8} \subset C\) with
\[
\# \Xi \geq\left(1-\frac{8}{r(C)}\right) V(C) ;
\]
\item[(2)] Given \(C \subset \mathbb{R}^{24}\) with inradius \(r(C) \geq 48\), there exists a finite packing \(\Xi+B^{24} \subset C\) with
\[
\# \Xi \geq\left(1-\frac{24}{r(C)}\right) V(C) .
\]
\end{itemize}
Proof. We note that for any finite packing \(\Xi+\frac{\sqrt{2}}{2} B^{8} \subset C\), we have \(\# \Xi \leq\left(1+\frac{8}{r(C)}\right) V(C)\) by Lemma 4.1. Similarly, for any finite packing \(\Xi+B^{24} \subset C\), we have \(\# \Xi \leq\left(1+\frac{24}{r(C)}\right) V(C)\) by Lemma 4.1.

In the 8-dimensional case, we may assume that \(r(C) \cdot B^{8} \subset C\), and hence \(C_{0}=\left(1-\frac{1}{r(C)}\right) C\) satisfies
\[
C_{0}+B^{8} \subset C .
\]

Now, there exists some \(x \in \mathbb{R}^{8}\) such that
\[
\#\left(C_{0} \cap\left(E_{8}-x\right)\right) \geq V\left(C_{0}\right)=\left(1-\frac{1}{r(C)}\right)^{8} V(C) \geq\left(1-\frac{8}{r(C)}\right) V(C) ;
\]
thus \(\Xi=C_{0} \cap\left(E_{8}-x\right)\) is a suitable set for the packing construction in dimension 8. The 24-dimensional argument is entirely analogous. \(\square\)

We now present a proof of Theorems 5.1 and 5.2. As the proof in the 24-dimensional context is almost identical to the 8-dimensional one, we decided to omit the former and only include the latter.

Proof of Theorems 5.1 and 5.2. We first consider auxiliary cubes of edge length \(\varepsilon^{-1}\) in \(C\); namely, let
\[
\Theta=\left\{z \in \varepsilon^{-1} \mathbb{Z}^{8}: z+\left[0, \varepsilon^{-1}\right]^{8} \subset C\right\},
\]
and hence, as \(r(C) \geq \varepsilon^{-2}\),
\[
\sum_{z \in \Theta} \#\left(\left(x+\left[0, \varepsilon^{-1}\right)^{8}\right) \cap \Xi\right) \geq(1-O(\varepsilon)) V(C) .
\]
For the following set of regular translates in \(\Theta\),
\[
\Theta_{0}=\left\{z \in \Theta: \#\left(\left(z+\left[0, \varepsilon^{-1}\right)^{8}\right) \cap \Xi\right) \geq(1-\sqrt{\varepsilon}) V\left(\left[0, \varepsilon^{-1}\right)^{8}\right)\right\},
\]
an analogous argument as that in Theorem 1.5 shows that
\[
\# \Theta_{0} \geq(1-O(\sqrt{\varepsilon})) \cdot \# \Theta .
\]

For a fixed \(z \in \Theta_{0}\), we consider the periodic sphere packing
\[
\left(\sqrt{2}+\varepsilon^{-1}\right) \cdot \mathbb{Z}^{8}+\left(\left(\left(z+\left[0, \varepsilon^{-1}\right)^{8}\right) \cap \Xi\right)+\frac{\sqrt{2}}{2} B^{8}=\Xi_{z}+\frac{\sqrt{2}}{2} B^{8},\right.
\]
that has center density at least \((1-\sqrt{\varepsilon})\left(\frac{\varepsilon^{-1}}{\sqrt{2}+\varepsilon^{-1}}\right)^{8}>1-2 \sqrt{\varepsilon}\), as long as \(\varepsilon\) is sufficiently small.
Now, we wish to apply Theorem 1.5 to the periodic sphere packing \(\Xi_{z}+\frac{\sqrt{2}}{2} B^{8}\). We observe that \(\lim _{\varepsilon \rightarrow 0^{+}} \frac{R_{2 \sqrt{\varepsilon}}}{R_{\varepsilon}}=\frac{1}{2}\); therefore, we may safely use \(R_{\varepsilon}\) in place of \(R_{2 \sqrt{\varepsilon}}\). It follows thus from Theorem 1.5 that with probability at least \(1-O\left(R_{\varepsilon}^{-\frac{1}{2}}\right), x \in \mathbb{R}^{8}\) satisfies that \(\#\left(\Xi_{z} \cap(x+K)\right) \geq\) \(\left(1-O\left(R_{\varepsilon}^{-\frac{1}{2}}\right)\right) V(K)\) and there exist a \(Z \subset E_{8}\) and an isometry \(\Phi\) of \(\mathbb{R}^{8}\) such that
\[
d_{H}\left(\Phi Z, \Xi_{z} \cap(x+K)\right)=O\left(e^{\frac{1}{\tilde{c}_{8}} R_{\varepsilon}} \sqrt{\varepsilon^{\frac{1}{4}}}\right)=O\left(e^{\frac{1}{\tilde{c}_{8}} R_{\varepsilon}} \varepsilon^{\frac{1}{8}}\right) .
\]
As \(\varepsilon R_{\varepsilon}<R_{\varepsilon}^{-\frac{1}{2}}\), we deduce that with probability at least \(1-O\left(R_{\varepsilon}^{-\frac{1}{2}}\right)\) with respect to the uniform probability measure on \(z+\left[0, \varepsilon^{-1}\right)^{8}, x \in z+\left[0, \varepsilon^{-1}\right)^{8}\) satisfies that
\[
x+K \subset \operatorname{int}\left(z+\left[0, \varepsilon^{-1}\right)^{8}\right),
\]
\(\#(\Xi \cap(x+K)) \geq\left(1-O\left(R_{\varepsilon}^{-\frac{1}{2}}\right)\right) V(K)\) and there exist a \(Z \subset E_{8}\) and an isometry \(\Phi\) of \(\mathbb{R}^{8}\) such that
\[
d_{H}(\Phi Z, \Xi \cap(x+K))=O\left(e^{\frac{1}{\tilde{c}_{8}} R_{\varepsilon}} \varepsilon^{\frac{1}{8}}\right) .
\]
The small gap assertion on \(Z\) follows directly from the application of Theorem 1.5. We observe that for any absolute constant \(c>0\), there exists \(\varepsilon_{0}\) such that \(c \cdot e^{\frac{1}{\tilde{c}_{8}} R_{\varepsilon}} \varepsilon^{\frac{1}{8}}<\varepsilon^{\frac{1}{9}}\) if \(\varepsilon \in\left(0, \varepsilon_{0}\right)\). Therefore, combining (5.3), (5.4) and (5.5) yields Theorems 5.1 and 5.2. \(\square\)

Finally, we comment on general packings. In that case, the statements are even less precise because arbitrarily large holes can be left out even from the densest possible packing. According to Groemer [16], however, the upper density of any general packing can be approximated by densities of periodic packings. In particular, if \(\Xi+\frac{\sqrt{2}}{2} B^{8}\) is a general packing, then Theorem 1.1 yields that \(\Delta_{\text {upp }}\left(\Xi, \frac{\sqrt{2}}{2} B^{8}\right) \leq 1\). Similarly, if \(\Xi+B^{24}\) is a general packing, then Theorem 1.2 implies that \(\Delta_{\text {upp }}\left(\Xi, B^{24}\right) \leq 1\).

Suppose now \(\Xi+\frac{\sqrt{2}}{2} B^{8}\) is a general sphere packing in dimension 8, such that \(\Delta_{\text {upp }}\left(\Xi, \frac{\sqrt{2}}{2} B^{8}\right) \geq\) \(1-\varepsilon\). By the aforementioned result in [16], rhere exists a sequence of radii \(\varrho_{i}>1, i=1,2, \ldots\) with \(\varrho_{i} \rightarrow \infty\) such that for each \(\varrho_{i}\) sufficiently large, we have
\[
\#\left(\Xi \cap \varrho_{i} B^{8}\right)>(1-2 \varepsilon) V\left(\varrho_{i} B^{8}\right) .
\]
This shows that the bin packing \(\Xi \cap \varrho_{i} B^{8}\) satisfies the hypotheses of Theorem 5.1 with \(2 \varepsilon\), as long as \(\varrho_{i}>R_{2 \varepsilon}^{2}\). Applying that result, we obtain directly the following theorem:

Theorem 5.5. There exist explicitly computable values \(\tilde{\varepsilon}_{8}, \tilde{c}_{8}>0\) such for any \(\varepsilon \in\left(0, \tilde{\varepsilon}_{8}\right)\), if \(R_{\varepsilon}=\frac{|\log \varepsilon|}{\log |\log \varepsilon|}\), then the following property holds:

If a packing \(\Xi+\frac{\sqrt{2}}{2} B^{8} \subset \mathbb{R}^{8}\) of balls satisfies \(\Delta_{\text {upp }}\left(\Xi, B^{8}\right) \geq 1-\varepsilon\), and \(K\) is a centered convex body containing a ball of radius \(R_{\varepsilon}\) and having diameter \(\operatorname{diam} K \leq 2^{20} R_{\varepsilon}\), then there exists a sequence of radii \(\varrho_{i}>1, i=1,2, \ldots\) with \(\varrho_{i} \rightarrow \infty\) such that for each \(\varrho_{i}\), with probability at least \(1-\tilde{c}_{8} R_{\varepsilon}^{-\frac{1}{2}}\) with respect to the uniform density in \(\varrho_{i} B^{8}, x \in \varrho_{i} B^{8}\) satisfies that \(\#(\Xi \cap(x+K)) \geq\) \(\left(1-\tilde{c}_{8} R_{\varepsilon}^{-\frac{1}{2}}\right) V(K)\) and
\[
d_{H}\left(\Phi Z_{i}, \Xi \cap(x+K)\right) \leq \varepsilon^{\frac{1}{9}} \text { where } Z_{i} \subset E_{8} \text { and } \Phi \text { is an isometry of } \mathbb{R}^{8} \text {. }
\]
Moreover, the sets \(Z_{i}\) have small gaps when compared to a localized version of \(E_{8}\), in the sense that
\[
\left|\frac{\#\left(\Phi Z_{i}\right)}{\|\left(\left(\Phi E_{8}\right) \cap(x+K)\right)}-1\right| \leq \frac{C}{\sqrt{R_{\varepsilon}}},
\]
for some absolute computable constant \(C>0\).

The proof above may be completely adapted to the 24 dimensional case, which yields the following result on stability of general packings in dimension 24:

Theorem 5.6. There exist explicitly computable values \(\tilde{\varepsilon}_{24}, \tilde{c}_{24}>0\) such for any \(\varepsilon \in\left(0, \tilde{\varepsilon}_{24}\right)\), if \(R_{\varepsilon}=\frac{|\log \varepsilon|}{\log |\log \varepsilon|}\), then the following property holds:

If a packing \(\Xi+B^{24} \subset \mathbb{R}^{24}\) of balls satisfies \(\Delta_{\text {upp }}\left(\Xi, B^{24}\right) \geq 1-\varepsilon\), and \(K\) is a centered convex body containing a ball of radius \(R_{\varepsilon}\) and having diameter \(\operatorname{diam} K \leq 2^{140} R_{\varepsilon}\), then there exists a sequence of radii \(\varrho_{i}>1, i=1,2, \ldots\) with \(\varrho_{i} \rightarrow \infty\) such that for each \(\varrho_{i}\) sufficiently large, with probability at least \(1-\tilde{c}_{24} R_{\varepsilon}^{-\frac{1}{2}}\) with respect to the uniform density in \(\varrho_{i} B, x \in \varrho_{i} B\) satisfies that \(\#(\Xi \cap(x+K)) \geq\left(1-\tilde{c}_{24} R_{\varepsilon}^{-\frac{1}{2}}\right) V(K)\) and
\[
d_{H}\left(\Phi Z_{i}, \Xi \cap(x+K)\right) \leq \varepsilon^{\frac{1}{9}} \text { where } Z_{i} \subset \Lambda_{24} \text { and } \Phi \text { is an isometry of } \mathbb{R}^{24} \text {. }
\]
Moreover, the sets \(Z_{i}\) have small gaps when compared to a localized version of \(\Lambda_{24}\), in the sense that
\[
\left|\frac{\#\left(\Phi Z_{i}\right)}{\|\left(\left(\Phi \Lambda_{24}\right) \cap(x+K)\right)}-1\right| \leq \frac{C^{\prime}}{\sqrt{R_{\varepsilon}}},
\]
where \(C^{\prime}>0\) is an absolute computable constant.

\section*{Acknowledgements}
J.P.G.R. acknowledges support by the ERC grant RSPDE 721675, and K.J.B. ackowledges the hospitality of FIM at ETH Zürich where part of the research was done, and the support by NKFIH grant 132002. All authors would like to express their deepest gratitude towards the anonymous referee for indicating how to prove the current of version of Theorems 1.3 and 1.4 through adapting the techniques from [6].

\section*{References}
[1] K. Böröczky, Jr., Finite Packing and Covering (Cambridge Tracts in Mathematics). Cambridge University Press, 2004.
[2] R. Bhatia, K. Mukherjea, Variation of the unitary part of a matrix. SIAM Journal on Matrix Analysis and Applications (2) 15 (1994), 1007-1014.
[3] H.F. Blichfeldt, The minimum values of positive quadratic forms in six, seven and eight variables. Mathematische Zeitschrift 39 (1934), 1-15.
[4] E. Caglioti, F. Golse, M. Iacobelli: Quantization of probability distributions and gradient flows in space dimension 2. Ann. Inst. H. Poincaré C Anal. Non Linéaire 35 (2018), 1531-1555.
[5] H. Cohn, N. Elkies, New upper bounds on sphere packings. I. Annals of Mathematics (2) 157 (2003), 689-714.
[6] H. Cohn, A. Kumar, Optimality and uniqueness of the Leech lattice among lattices. Annals of Mathematics (2) 170 (2009), 1003-1050.
[7] H. Cohn, A. Kumar, S.D. Miller, D. Radchenko, M. Viazovska, The sphere packing problem in dimension 24. Annals of Mathematics (2) 185 (2017), 1017-1033.
[8] H. Cohn, A. Kumar, S.D. Miller, D. Radchenko, M. Viazovska: Universal optimality of the \(E_{8}\) and Leech lattices and interpolation formulas. Annals of Mathematics (2) 196 (2022), 983-1082.
[9] H. Cohn, N. Triantafillou, Dual linear programming bounds for sphere packing via modular forms. Mathematics of Computation 91 (2021), 491-508.
[10] J.H. Conway, R.A. Parker, N.J.A. Sloane, The covering radius of the Leech lattice. Proceedings of the Royal Society of London, Series A 380 (1982), 261-290.
[11] J.H. Conway, N.J.A. Sloane, Sphere packings, lattices and groups. Grundlehren der mathematischen Wissenschaften, 290. Springer-Verlag, New York, 1999.
[12] N. Elkies, Yet another proof of the uniqueness of the E8 lattice. Note available at https://people.math.harvard.edu/ elkies/Misc/E8.pdf
[13] G. Fejes Toth, A stability criterion to the moment theorem. Studia Scientiarum Mathematicarum Hungarica 38 (2001), 209-224.
[14] L. Fejes Toth: Über einen geometrischen Satz. Mathematische Zeitschrift 46 (1940), 83-85.
[15] C.F. Gauss, Untersuchungen über die Eigenschaften der positiven ternaren quadratischen Formen von Ludwig August Seeber. Gottingische gelehrte Anzeigen, July 9, 1831. Reprinted in: Werke, Vol. 2, Konigliche Gesellschaft der Wissenschaften, Gottingen, 1863, 188-196; Journal für die Reine und Angewandte Mathematik 20 (1840), 312-320.
[16] H. Groemer, Existenzsatze für Lagerungen im Euklidischen Raum. Mathematische Zeitschrift 81 (1963), 260-278.
[17] R.L. Griess, Jr, Positive definite lattices of rank at most 8. Journal of Number Theory 103 (2003), 77-84.
[18] T. Hales, A proof of the Kepler conjecture. Annals of Mathematics (2) 162 (2005), 1065-1185.
[19] T. Hales; M. Adams, G. Bauer, T.D. Dang, J. Harrison, H. Le Truong, C. Kaliszyk, V. Magron, S. McLaughlin, T.T. Nguyen, Q.T. Nguyen, T. Nipkow, S. Obua, J. Pleso, J. Rute, A. Solovyev, T.H.A. Ta, N.T. Tran, T.D. Trieu, J. Urban, K. Vu, R. Zumkeller, A formal proof of the Kepler conjecture. Forum of Mathematics Pi 5 (2017), e2, 29 pp.
[20] G.A. Kabatyanskii, V.I. Levenshtein, Bounds for packings on a sphere and in space. Problemy Peredachi Informatsii 14 (1978) 3-25/Problems of Information Transmission 14 (1978) 1-17.
[21] J. Kepler, Strena seu de nive sexangula. Tampach, Frankfurt 1611, Ges.Werke 4, Beck, Munchen 1941 (On the six-cornered snowflake, Clarendon Press, Oxford, 1966).
[22] A.N. Korkin, E.I. Zolotarev, Sur les formes quadratiques positives quaternaires. Mathematische Annalen 5 (1872), 581-583.
[23] A.N. Korkin, E.I. Zolotarev, Sur les formes quadratiques positives. Mathematische Annalen 11 (1877), 242-292.
[24] J.L. Lagrange, Solutions analytiques de quelques problemes sur les pyramides triangulaires. Académie royale des sciences et belles lettres, 1773. Oeuvres completes de Lagrange, Tome 3, Publié par J.-A. Serret, Gauthier-Villars, Paris, 1869, 659-692.
[25] L.J. Mordell, The definite quadratic forms in eight variables with determinant unity. Journal des Mathématiques Pures et Appliqués 17 (1938), 41-46.
[26] H.-V. Niemeier, Definite quadratische Formen der Dimension 24 und Diskriminante 1. Journal of Number Theory 5 (1973), 142-178.
[27] B. Segre, K. Mahler, On the densest packing of circles. American Mathematical Monthly 51 (1944), 261-270.
[28] A. Thue, On some geometric number-theoretic theorems (in Danish). Forhandlingerne ved de Skandinaviske Naturforskeres 14 (1892), 352 - 353. Also in: Selected Mathematical Papers, T. Nagell et al., eds., Universitetsforlaget Oslo, 1977.
[29] A. Thue, Über die dichteste Zusammenstellung von kongruenten Kreisen in einer Ebene. Norske Videnskabs-Selskabets Skrifter 1 (1910), 1-9. JFM 41.0594.19.
[30] A. Venkatesh, A note on sphere packings in high dimension. International Mathematics Research Notices (IMRN) 7 (2013), 1628-1642.
[31] M.S. Viazovska, The sphere packing problem in dimension 8. Annals of Mathematics (2) 185 (2017), 991-1015.