\title{
The hexagonal lattice is universally locally optimal
}

\author{
Thomas Leblé*
}

November 6, 2025

\begin{abstract}
We prove that the hexagonal lattice is a local minimizer, among all point configurations, of the interaction energy per unit volume for pair potentials that are completely monotonic functions of the square distance. This includes Gaussian interactions and power laws.
\end{abstract}

Dedicated to Sylvia Serfaty on the occasion of her \(50^{\text {th }}\) birthday.

\section*{1. Introduction}

When \(f:(0,+\infty) \rightarrow \mathbb{R}\) is a function, and \(\mathrm{X} \subset \mathbb{R}^{2}\) is a locally finite collection of points, define the \(f\)-energy
\[
\mathrm{E}_{f}(\mathrm{X}):=\liminf _{r \rightarrow \infty} \frac{1}{\left|\mathrm{X} \cap \mathrm{~B}_{r}\right|} \sum_{x, y \in \mathrm{X}^{\prime} \cap \mathrm{B}_{r}, x \neq y} f(|x-y|),
\]
where \(\mathrm{B}_{r}\) is the disk of center 0 and radius \(r\), while \(\left|\mathrm{X} \cap \mathrm{B}_{r}\right|\) is the number of points in \(\mathrm{B}_{r}\).
The goal of this paper is to prove that if \(f\) is of the form \(f: r \mapsto e^{-\pi \alpha r^{2}}\), or \(f: r \mapsto r^{-s}\), then the hexagonal lattice \(\mathrm{A}_{2}\) is a local minimizer of \(\mathrm{E}_{f}\) among point configurations. Our result extends to all completely monotonic functions of the square distance, see Section 1.2.

An important conjecture states that \(\mathrm{A}_{2}\) is in fact the global minimizer of those energies at fixed density. However, we are not aware of any local minimality result.

\subsection*{1.1. The hexagonal lattice}

We denote by \(\mathrm{A}_{2}\) the hexagonal lattice \(\mathrm{A}_{2}:=\sigma \mathbb{Z}+\tau \mathbb{Z}\), seen as a collection of points in \(\mathbb{R}^{2}\), where:
\[
\sigma:=r_{\star} \times(1,0), \quad \tau:=r_{\star} \times\left(\frac{1}{2}, \frac{\sqrt{3}}{2}\right), \quad r_{\star}:=\sqrt{\frac{2}{\sqrt{3}}} .
\]
The quantity \(r_{\star}\) is the minimal distance between lattice points. A fundamental domain \(\mathcal{H}\) of \(\mathrm{A}_{2}\) is given by the Voronoi cell of the origin, i.e. the set of points which are closer to the origin than to any other lattice point, see Figure 1. With our choice of \(r_{\star}\), the area of \(\mathcal{H}\) (the "covolume") is equal to 1.

\begin{figure}
\includegraphics[alt={},max width=\textwidth]{https://cdn.mathpix.com/cropped/160d7437-9055-405e-aec6-db8456b73df4-01.jpg?height=244&width=403&top_left_y=2010&top_left_x=832}
\captionsetup{labelformat=empty}
\caption{Figure 1: The hexagonal lattice \(\mathrm{A}_{2}\), its basis \((\sigma, \tau)\), and the fundamental domain \(\mathcal{H}\).}
\end{figure}

\footnotetext{
*Université de Paris-Cité, CNRS, MAP5 UMR 8145, F-75006 Paris, France thomas.leble@math.cnrs.fr
}

In this paper, "local" is understood with respect to small, bounded perturbations of the lattice: take \(\mathbf{p}: \mathrm{A}_{2} \rightarrow \mathbb{R}^{2}\), and consider the perturbed lattice obtained by shifting each lattice point \(x\) by \(\mathbf{p}(x)\) :
\[
\mathrm{A}_{2}+\mathbf{p}:=\left\{x+\mathbf{p}(x), x \in \mathrm{~A}_{2}\right\} .
\]
We define the size of a perturbation \(\mathbf{p}\) as
\[
\|\mathbf{p}\|:=\sup _{x \in \mathrm{~A}_{2}}|\mathbf{p}(x)| .
\]
Whenever \(\|\mathbf{p}\|\) is finite, the resulting point configuration \(\mathrm{A}_{2}+\mathbf{p}\) has density 1, in the sense that
\[
\lim _{r \rightarrow \infty} \frac{1}{\left|\mathrm{~B}_{r}\right|}\left|\left(\mathrm{A}_{2}+\mathbf{p}\right) \cap \mathrm{B}_{r}\right|=1 .
\]
In order to ensure that \(\mathrm{A}_{2}+\mathbf{p}\) remains simple, and to shorten some computations, we assume that:
\[
\|\mathbf{p}\| \leq \frac{1}{20} r_{\star} .
\]
Since we are aiming at local results, this is not restrictive. We often write \(\mathbf{p}_{x}\) instead of \(\mathbf{p}(x)\).

\subsection*{1.2. Main results}

For \(\alpha>0\), denote by \(\Phi_{\alpha}\) the Gaussian interaction potential \(\Phi_{\alpha}: r \mapsto e^{-\pi \alpha r^{2}}\). Our first result is:
Theorem 1. For all \(\alpha>0\), there exists \(\varepsilon\) (depending on \(\alpha\) ) such that:
\[
\text { If }\|\mathbf{p}\| \leq \varepsilon \text {, then } \mathrm{E}_{\Phi_{\alpha}}\left(\mathrm{A}_{2}+\mathbf{p}\right) \geq \mathrm{E}_{\Phi_{\alpha}}\left(\mathrm{A}_{2}\right) \text {. }
\]
The value of \(\varepsilon\) can be chosen uniformly for \(\alpha\) in compact subsets of \((0,+\infty)\).
Following [CK07], there is a strong interest in considering more general interaction potentials \(f\) that are completely monotonic functions of square distance (we call them here "c.m.s.d"). Recall that a smooth function \(g\) is completely monotonic when \((-1)^{k} g^{(k)} \geq 0\) for all \(k \geq 0\). A c.m.s.d function is then defined as being of the form \(f(r)=g\left(r^{2}\right)\), where \(g\) is completely monotonic. It follows from a theorem of Bernstein that every c.m.s.d function \(f\) can be written as a mixture of Gaussians, i.e. there exists a certain positive measure \(\mathrm{W}_{f}\) on \([0,+\infty)\) such that for all \(r>0\), the following integral is finite and:
\[
\int_{0}^{+\infty} \Phi_{\alpha}(r) \mathrm{dW}_{f}(\alpha)=f(r)
\]

Theorem 2. Let \(f\) be a c.m.s.d function. There exists \(\varepsilon>0\) (depending on \(f\) ) such that:
\[
\text { If }\|\mathbf{p}\| \leq \varepsilon \text {, then } \mathrm{E}_{f}\left(\mathrm{~A}_{2}+\mathbf{p}\right) \geq \mathrm{E}_{f}\left(\mathrm{~A}_{2}\right) .
\]
More generally, let \(\mathcal{F}\) be a family of c.m.s.d. functions, and assume that the following condition is satisfied:
\[
\lim _{\alpha_{0} \rightarrow 0, \alpha_{1} \rightarrow \infty} \frac{\int_{\alpha_{1}}^{+\infty} e^{-\frac{\pi \alpha}{2} r_{\star}^{2}} \mathrm{dW}_{f}(\alpha)+\int_{0}^{\alpha_{0}} \alpha^{-1} \mathrm{dW}_{f}(\alpha)}{\int_{1}^{+\infty} e^{-\pi \alpha r_{\star}^{2}} \mathrm{dW}_{f}(\alpha)+\int_{0}^{1} e^{-\frac{\pi}{\alpha} r_{\star}^{2}} \mathrm{dW}_{f}(\alpha)}=0 \text { uniformly for } f \in \mathcal{F} .
\]
Then \(\mathrm{A}_{2}\) is uniformly locally optimal for \(f \in \mathcal{F}\), namely there exists \(\varepsilon>0\) such that:
\[
\text { If }\|\mathbf{p}\| \leq \varepsilon \text {, then } \mathrm{E}_{f}\left(\mathrm{~A}_{2}+\mathbf{p}\right) \geq \mathrm{E}_{f}\left(\mathrm{~A}_{2}\right) \text { for all } f \in \mathcal{F} \text {. }
\]

Remark 1.1. When writing (1.4), we implicitly assume \(\mathrm{E}_{f}\left(\mathrm{~A}_{2}\right)<+\infty\), which, for a c.m.s.d function \(f\), is equivalent to \(r \mapsto r f(r)\) being integrable at infinity, or to \(\alpha \mapsto \alpha^{-1}\) being \(\mathrm{W}_{f}\)-integrable at 0, see (3.39). Otherwise, it is easy to see that both sides of (1.4) are \(+\infty\).

The power-law (or Riesz) potentials \(f_{s}: r \rightarrow r^{-s}\) are c.m.s.d functions whose measure \(\mathrm{W}_{s}\) has density:
\[
\frac{\mathrm{dW}_{s}}{\mathrm{~d} \alpha}=\frac{\pi^{\frac{s}{2}} \alpha^{\frac{s}{2}-1}}{\Gamma\left(\frac{s}{2}\right)} .
\]
As a direct application of Theorem 2, we obtain that \(\mathrm{A}_{2}\) is locally optimal for every \(f_{s}\), and that \(\varepsilon\) can be chosen uniformly for \(s\) in compact subsets of \((2,+\infty)\) (when \(s \leq 2\), the interaction energies are infinite).

\subsection*{1.3. Connection with the literature and the "universal optimality" conjecture}

The lattice \(\mathrm{A}_{2}\) is famously optimal with respect to circle packing. It is moreover known, or expected, to solve many other optimization problems, see [Gru00]. This is an instance of "crystallization", namely the observation that, in various settings, optimal point configurations exhibit a regular structure, see [BL15].

In that regard, a major open problem consists in proving that \(\mathrm{A}_{2}\) is "universally optimal" for energy minimization, i.e. is a global minimizer, among point configurations of density 1 in the sense of (1.2), of every Gaussian interaction energy, see [CK07, Conjecture 9.4] - such interactions are sometimes referred to as the Gaussian core model in the physics literature [Sti76]. By Bernstein's theorem, this would imply global minimality for every c.m.s.d interaction potential. Partial results are few:
\begin{itemize}
\item[-] In [Mon88], Montgomery proved that \(\mathrm{A}_{2}\) minimizes all those energies among lattices. This result has later been generalized in many directions, see e.g. [SS12, Theorem 2] for an extension to the Coulomb energy, or [BF23] and references therein for variations on the topic of minimization among lattices.
\item[-] Some recent results have gone slightly beyond the lattice case, for instance [HT25] shows universal optimality of \(\mathrm{A}_{2}\) among point configurations with a period of 4 or 6 points.
\item[-] A proof of local optimality among all periodic configurations - with an implicit dependency on the period - had been given in [CS12], but a flaw was unfortunately later found by the authors [CS22].
\item[-] As put in [FSZ24] "the status of universal optimality of the hexagonal lattice has been set back to the result of Montgomery from 1988".
\end{itemize}
In this paper, we prove local minimality of \(\mathrm{A}_{2}\) for all c.m.s.d functions, together with a quantitative understanding, in terms of \(f\), of:
\begin{itemize}
\item[1.] The size \(\varepsilon\) of the neighborhood around \(\mathrm{A}_{2}\) on which we guarantee local minimality of \(\mathrm{E}_{f}\left(\mathrm{~A}_{2}\right)\).
\item[2.] A lower bound, in terms of \(\mathbf{p}\), on \(\mathrm{E}_{f}\left(\mathrm{~A}_{2}+\mathbf{p}\right)-\mathrm{E}_{f}\left(\mathrm{~A}_{2}\right)\) when \(\|\mathbf{p}\| \leq \varepsilon\).
\end{itemize}
Moreover, we obtain a form of "local universal optimality", as we show that \(\varepsilon\) can be chosen uniformly for reasonable families of c.m.s.d functions, see Theorem 2. To the best of our knowledge, these are the first results of this kind. However, it is fair to say that:
\begin{itemize}
\item[-] We remain far from the full conjecture, both qualitatively and quantitatively (our \(\varepsilon\) 's are very small).
\item[-] The techniques are local by nature and cannot possibly yield a global result.
\end{itemize}

Remark 1.2. In dimension 8 and 24, both sphere packing and universal optimality were recently solved thanks to major breakthroughs by Viazovska et al. We refer to [CKM \({ }^{+}\)22, Sec. 1] for an introduction to such problems and a survey of what is known, or expected, in other dimensions.

\subsection*{1.4. Plan of the paper}

Since c.m.s.d functions are mixtures of the \(\Phi_{\alpha}\) 's, most of the work is devoted to proving, in a quantitative way, that \(\mathrm{A}_{2}\) is locally optimal with respect to Gaussian interactions.
\begin{itemize}
\item[-] In Section 2, we introduce some important tools and lemmas. In particular:
\begin{itemize}
\item[-] We show that it is enough to consider periodic perturbations (Lemma 2.1).
\item[-] We present a "periodic" version of the 2-design property for regular hexagons (Proposition 2.9).
\item[-] We state a key minimality result for a certain lattice sum (Proposition 2.12).
\end{itemize}
\item[-] In Section 3, we prove a quantitative version of Theorem 1, then use it to deduce Theorem 2.
\item[-] An appendix is devoted to the proof of auxiliary results. In particular, Appendix C, which takes up a significant portion of the paper, consists in proving the minimality result of Proposition 2.12.
\end{itemize}

Acknowledgements. We thank Sylvia Serfaty for introducing us to such topics quite some time ago. We thank Martin Huesmann for initial discussions, and Antoine Tilloy for his help with positivity questions.

\section*{2. Preliminaries}

We denote the inner product of two vectors \(x, y\) of \(\mathbb{R}^{2}\) by \(x \cdot y\).

\subsection*{2.1. Convention for Fourier analysis on \(\mathbb{R}^{2}\)}

Fourier transforms. We define the Fourier transform \(\hat{\varphi}\) of a Schwartz function \(\varphi\) as:
\[
\hat{\varphi}: k \mapsto \hat{\varphi}(k):=\int_{\mathbb{R}^{2}} \varphi(x) e^{-2 i \pi x \cdot k} \mathrm{~d} x .
\]
With this convention, the Gaussian \({ }^{1}\) family \(\mathrm{G}_{\alpha}: x \mapsto e^{-\pi \alpha|x|^{2}}\) on \(\mathbb{R}^{2}\) satisfies
\[
\widehat{\mathbf{G}_{\alpha}}=\alpha^{-1} \mathbf{G}_{\alpha^{-1}} \text { for } \alpha>0 .
\]
Reciprocal lattice and Pontryagin dual. We denote by \(\widehat{\mathrm{A}}_{2}\) the reciprocal lattice of \(\mathrm{A}_{2}\), defined as:
\[
\widehat{\mathrm{A}}_{2}:=\left\{k \in \mathbb{R}^{2}, k \cdot x \in \mathbb{Z} \text { for all } x \in \mathrm{~A}_{2}\right\} .
\]
In practice \(\widehat{\mathrm{A}}_{2}\) corresponds to applying a rotation of angle \(\frac{\pi}{2}\) to \(\mathrm{A}_{2}\). We denote by \(\Omega\) the fundamental domain of \(\widehat{\mathrm{A}}_{2}\) obtained by applying the same rotation to \(\mathcal{H}\).

The Pontryagin dual of \(\mathrm{A}_{2}\) is the torus \(\mathbb{R}^{2} / \widehat{\mathrm{A}}_{2}\), which can be identified with \(\Omega\).
Poisson summation formula. If \(\varphi: \mathbb{R}^{2} \rightarrow \mathbb{R}\) is a Schwartz function and \(u \in \mathbb{R}^{2}\), we have:
\[
\sum_{x \in \mathrm{~A}_{2}} \varphi(x+u)=\sum_{k \in \widehat{\mathrm{~A}}_{2}} \hat{\varphi}(k) e^{2 i \pi k \cdot u} .
\]

\subsection*{2.2 Periodic functions and Fourier transforms.}

We will use sub-lattices of the form \(N \mathrm{~A}_{2}:=N \sigma \mathbb{Z}+N \tau \mathbb{Z}\) for some integer \(N \geq 1\), where \(\sigma, \tau\) are the basis vectors of \(\mathrm{A}_{2}\). The reciprocal lattice of \(N \mathrm{~A}_{2}\) is given by
\[
\widehat{N \mathrm{~A}_{2}}=\frac{1}{N} \widehat{\mathrm{~A}}_{2} .
\]
We say that a function \(g\) defined on \(\mathrm{A}_{2}\) is \(N \mathrm{~A}_{2}\)-periodic if
\[
g(x+y)=g(x) \text { for all } x \in \mathrm{~A}_{2} \text { and all } y \in N \mathrm{~A}_{2} .
\]
Equivalently \({ }^{2}, g\) can be seen as function on the discrete torus \(\mathrm{A}_{2} / N \mathrm{~A}_{2}\). When \(g\) is \(N \mathrm{~A}_{2}\)-periodic, we define its Fourier transform as the following function, defined for "frequencies" \(k\) in \(\frac{1}{N} \widehat{\mathrm{~A}}_{2} / \mathrm{A}_{2}^{\star}\) :
\[
\hat{g}:=k \mapsto \frac{1}{N^{2}} \sum_{x^{\prime} \in \mathrm{A}_{2} / N \mathrm{~A}_{2}} g\left(x^{\prime}\right) e^{-2 i \pi k \cdot x^{\prime}} .
\]
Then the Plancherel identity holds:
\[
\frac{1}{N^{2}} \sum_{x^{\prime} \in \mathrm{A}_{2} / N \mathrm{~A}_{2}}\left|g\left(x^{\prime}\right)\right|^{2}=\sum_{k \in \frac{1}{N} \widehat{\mathrm{~A}}_{2} / \widehat{\mathrm{A}}_{2}}|\hat{g}(k)|^{2} .
\]
We refer e.g. to the lecture notes [Tao07] for a pedagogical presentation of this topic.

\footnotetext{
\({ }^{1} \mathrm{G}_{\alpha}\) is a function \(\mathbb{R}^{2} \rightarrow \mathbb{R}\) whereas in Section 1.2, the function \(\Phi_{\alpha}\) is \([0,+\infty) \rightarrow \mathbb{R}\). We have \(\mathrm{G}_{\alpha}(x)=\Phi_{\alpha}(|x|)\).
\({ }^{2}\) We will abuse notation and not distinguish between \(g\) and the corresponding map on the quotient space.
}

\subsection*{2.3. Reduction to periodic perturbations}

Lemma 2.1. Let \(f\) be a c.m.s.d function. Let \(\mathbf{p}\) be a perturbation such that \(\|\mathbf{p}\|<+\infty\), and let \(\delta>0\). There exists \(N \geq 1\) and a perturbation \(\mathbf{p}_{\text {per }}\) which is \(N \mathrm{~A}_{2}\)-periodic in the sense of (2.2), such that:
\begin{itemize}
\item[1.] The size of perturbations does not increase: \(\left\|\mathbf{p}_{\text {per }}\right\| \leq\|\mathbf{p}\|\).
\item[2.] The corresponding \(f\)-energy increases by at most \(\delta\) :
\[
\mathrm{E}_{f}\left(\mathrm{~A}_{2}+\mathbf{p}_{\mathrm{per}}\right) \leq \mathrm{E}_{f}\left(\mathrm{~A}_{2}+\mathbf{p}\right)+\delta .
\]
\end{itemize}

The proof of Lemma 2.1 is elementary, we postpone it to Section A. In order to prove local minimality results, it is thus enough to study periodic perturbations - provided that our analysis does not depend on the size of the period.

\subsection*{2.4. Properties of periodic perturbations}

Let L be a sub-lattice of \(\mathrm{A}_{2}\), let \(\mathrm{A}_{2} / \mathrm{L}\) be the quotient set, which is finite, and let p be a L-periodic perturbation. For \(x \in \mathrm{~A}_{2}\), we define \(\mathrm{Q}_{x}\) as the following probability measure on \(\mathbb{R}^{2}\) :
\[
\mathrm{Q}_{x}:=\frac{1}{\left|\mathrm{~A}_{2} / \mathrm{L}\right|} \sum_{x^{\prime} \in \mathrm{A}_{2} / \mathrm{L}} \delta_{\mathbf{p}_{x^{\prime}+x}-\mathbf{p}_{x^{\prime}}} .
\]
This object is crucial for us. It encodes the distribution of "relative displacements" in the direction \(x\).
Remark 2.2. Since \(x^{\prime} \mapsto x^{\prime}+x \bmod \mathrm{~L}\) is a permutation of \(\mathrm{A}_{2} / \mathrm{L}\), the measure \(\mathrm{Q}_{x}\) is always centered:
\[
\sum_{x^{\prime} \in \mathrm{A}_{2} / \mathbf{L}} \mathbf{p}_{x^{\prime}+x}-\mathbf{p}_{x^{\prime}}=0 .
\]

Energy of \(\mathrm{A}_{2}\) plus periodic perturbations.
For \(\alpha>0\), denote by \(\mathrm{E}_{\alpha}(\mathrm{X})\) the \(\Phi_{\alpha}\)-energy of a point configuration X in the sense of (1.1).
Lemma 2.3. If \(\mathbf{p}\) is a periodic perturbation, we have:
\[
\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}+\mathbf{p}\right)=\sum_{x \in \mathrm{~A}_{2}, x \neq 0} \int_{\mathbb{R}^{2}} \Phi_{\alpha}(|x+u|) \mathrm{dQ}_{x}(u) .
\]
In particular,
\[
\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}\right)=\sum_{x \in \mathrm{~A}_{2}, x \neq 0} \Phi_{\alpha}(|x|) .
\]
Proof. This is essentially [CK07, Lemma 9.1], which states \({ }^{3}\) :
\[
\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}+\mathbf{p}\right)=\frac{1}{\left|\mathrm{~A}_{2} / \mathrm{L}\right|} \sum_{x^{\prime}, x^{\prime \prime} \in \mathrm{A}_{2} / \mathrm{L}} \sum_{x \in \mathrm{~L}, x+x^{\prime}-x^{\prime \prime} \neq 0} \Phi_{\alpha}\left(\left|x+x^{\prime}+\mathbf{p}_{x^{\prime}}-x^{\prime \prime}-\mathbf{p}_{x^{\prime \prime}}\right|\right) .
\]
Since \(\mathbf{p}\) is L -periodic we may replace \(\mathbf{p}_{x^{\prime}}\) by \(\mathbf{p}_{x^{\prime}+x}\). Moreover, when \(x^{\prime}\) varies in \(\mathrm{A}_{2} / \mathrm{L}\) and \(x\) varies in L , then \(x^{\prime \prime \prime}:=x+x^{\prime}\) varies in \(\mathrm{A}_{2}\). We thus have:
\[
\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}+\mathbf{p}\right)=\frac{1}{\left|\mathrm{~A}_{2} / \mathrm{L}\right|} \sum_{x^{\prime \prime \prime} \in \mathrm{A}_{2}} \sum_{x^{\prime \prime} \in \mathrm{A}_{2} / \mathrm{L}, x^{\prime \prime \prime}-x^{\prime \prime} \neq 0} \Phi_{\alpha}\left(\left|x^{\prime \prime \prime}-x^{\prime \prime}+\mathbf{p}_{x^{\prime \prime \prime}}-\mathbf{p}_{x^{\prime \prime}}\right|\right) .
\]
For \(x^{\prime \prime}\) in \(\mathrm{A}_{2} / \mathrm{L}\), when \(x^{\prime \prime \prime}\) varies in \(\mathrm{A}_{2} \backslash\left\{x^{\prime \prime}\right\}\), then \(y:=x^{\prime \prime \prime}-x^{\prime \prime}\) varies in \(\mathrm{A}_{2} \backslash\{0\}\). We may thus write:
\[
\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}+\mathbf{p}\right)=\sum_{y \in \mathrm{~A}_{2}, y \neq 0}\left(\frac{1}{\left|\mathrm{~A}_{2} / \mathrm{L}\right|} \sum_{x^{\prime \prime} \in \mathrm{A}_{2} / \mathrm{L}} \Phi_{\alpha}\left(\left|y+\mathbf{p}_{y+x^{\prime \prime}}-\mathbf{p}_{x^{\prime \prime}}\right|\right)\right),
\]
and by definition of \(\mathrm{Q}_{x}\), the right-hand side coincides with the right-hand side of (2.6). \(\square\)

\footnotetext{
\({ }^{3}\) Their \(\Lambda\) is our L, their \(N\) is our \(\left|\mathrm{A}_{2} / \mathrm{L}\right|\), and their points \(v\) corresponds to our perturbed lattice points \(x+\mathbf{p}_{x}\). Their sum runs over \(x \in \mathrm{~L}\) such that \(x+x^{\prime}-x^{\prime \prime}+\mathbf{p}_{x^{\prime}}-\mathbf{p}_{x^{\prime \prime}} \neq 0\). Since we work under the assumption (1.3), and \(\mathbf{p}\) is L -periodic, we have \(x+x^{\prime}-x^{\prime \prime}+\mathbf{p}_{x^{\prime}}-\mathbf{p}_{x^{\prime \prime}}=0\) iff \(x+x^{\prime}-x^{\prime \prime}=0\)
}

\section*{Probabilistic formulation.}

If \(\mathbf{p}\) is L -periodic for some sub-lattice L , let \(\mathbf{p}^{\bullet}\) be the random family of vectors defined by:
\[
\mathbf{p}^{\bullet}:=\left(\mathbf{p}_{x+x^{\bullet}}\right)_{x \in \mathrm{~A}_{2}},
\]
where \(x^{\bullet}\) is chosen uniformly at random in the period \(\mathrm{A}_{2} / \mathrm{L}\). It is \(\mathrm{A}_{2}\)-stationary in the sense that:
For all \(z \in \mathrm{~A}_{2},\left(\mathbf{p}_{x}^{\bullet}\right)_{x \in \mathrm{~A}_{2}}\) and \(\left(\mathbf{p}_{x+z}^{\bullet}\right)_{x \in \mathrm{~A}_{2}}\) have the same finite-dimensional distributions.

With this point of view, the measure \(\mathrm{Q}_{x}\) defined in (2.5) represents the law of \(\mathbf{p}_{x}^{\bullet}-\mathbf{p}_{0}^{\bullet}\). In particular:
\[
\int_{\mathbb{R}^{2}}|u|^{2} \mathrm{dQ}_{x}(u)=\mathbb{E}\left[\left|\mathbf{p}_{x}^{\cdot}-\mathbf{p}_{0}^{\cdot}\right|^{2}\right] .
\]

\subsection*{2.5. The autocorrelation function}

Let \(\mathbf{p}^{\bullet}\) be a random, \(\mathrm{A}_{2}\)-stationary perturbation in the sense of (2.8). For \(x \in \mathrm{~A}_{2}\), let \(\mathbf{p}_{x}^{\bullet(1)}, \mathbf{p}_{x}^{\bullet(2)}\) be the coordinates of \(\mathbf{p}_{x}^{\cdot}\) in the canonical basis. Assume that \(\mathbb{E}\left[\left|\mathbf{p}_{0}^{\cdot}\right|^{2}\right]\) is finite.
\begin{itemize}
\item[-] We define \(\mathrm{C}: \mathrm{A}_{2} \rightarrow \mathcal{M}_{2}(\mathbb{R})\) as:
\[
\mathrm{C}: x \mapsto\left(\begin{array}{cc}
\mathbb{E}\left[\left(\mathbf{p}_{x}^{\bullet(1)}-\mathbf{p}_{0}^{\bullet(1)}\right)^{2}\right] & \mathbb{E}\left[\left(\mathbf{p}_{x}^{\bullet(1)}-\mathbf{p}_{0}^{\bullet(1)}\right)\left(\mathbf{p}_{x}^{\bullet(2)}-\mathbf{p}_{0}^{\bullet(2)}\right)\right] \\
\mathbb{E}\left[\left(\mathbf{p}_{x}^{\bullet(1)}-\mathbf{p}_{0}^{\bullet(1)}\right)\left(\mathbf{p}_{x}^{\bullet(2)}-\mathbf{p}_{0}^{\bullet(2)}\right)\right] & \mathbb{E}\left[\left(\mathbf{p}_{x}^{\bullet(2)}-\mathbf{p}_{0}^{\bullet(2)}\right)^{2}\right]
\end{array}\right) .
\]
\end{itemize}

We write \(\mathrm{C}_{x}\) for the value of the matrix at \(x \in \mathrm{~A}_{2}\) and denote by \(\mathrm{C}_{x}^{a b}(a, b \in\{1,2\})\) its coefficients.
\begin{itemize}
\item[-] We define the autocorrelation \(\mathrm{R}: \mathrm{A}_{2} \rightarrow \mathcal{M}_{2}(\mathbb{R})\)
\[
\mathrm{R}: x \mapsto\left(\begin{array}{cc}
\mathbb{E}\left[\mathbf{p}_{x}^{\bullet(1)} \mathbf{p}_{0}^{\bullet(1)}\right] & \mathbb{E}\left[\frac{1}{2}\left(\mathbf{p}_{x}^{\bullet(1)} \mathbf{p}_{0}^{\bullet(2)}+\mathbf{p}_{x}^{\bullet(2)} \mathbf{p}_{0}^{\bullet(1)}\right)\right] \\
\mathbb{E}\left[\frac{1}{2}\left(\mathbf{p}_{x}^{\bullet(1)} \mathbf{p}_{0}^{\bullet(2)}+\mathbf{p}_{x}^{\bullet(2)} \mathbf{p}_{0}^{\bullet(1)}\right)\right] & \mathbb{E}\left[\mathbf{p}_{x}^{\bullet(2)} \mathbf{p}_{0}^{\bullet(2)}\right]
\end{array}\right),
\]
\end{itemize}

We write similarly \(\mathrm{R}_{x}\) and \(\mathrm{R}_{x}^{a b}\) for \(a, b \in\{1,2\}\).
Denote by \({ }^{T}\) the transpose of a matrix. We have, for all \(x \in \mathrm{~A}_{2}\) :
\[
\mathrm{C}_{x}=\mathbb{E}\left[\left(\mathbf{p}_{x}^{\cdot}-\mathbf{p}_{0}^{\cdot}\right)\left(\mathbf{p}_{x}^{\cdot}-\mathbf{p}_{0}^{\cdot}\right)^{T}\right], \quad \mathrm{R}_{x}=\frac{1}{2} \mathbb{E}\left[\mathbf{p}_{x}^{\cdot}\left(\mathbf{p}_{0}^{\cdot}\right)^{T}+\mathbf{p}_{0}^{\cdot}\left(\mathbf{p}_{x}^{\cdot}\right)^{T}\right] .
\]
Using stationarity, a direct computation gives:
\[
\mathrm{C}_{x}=2\left(\mathrm{R}_{0}-\mathrm{R}_{x}\right), \quad \mathbb{E}\left[\left(\mathbf{p}_{x}^{\cdot}-\mathbf{p}_{0}^{\cdot}\right)^{2}\right]=\operatorname{tr} \mathrm{C}_{x}=2 \operatorname{tr}\left(\mathrm{R}_{0}-\mathrm{R}_{x}\right) .
\]
Observe that R is a positive semidefinite matrix-valued function in the following sense: for all maps \(h: \mathrm{A}_{2} \rightarrow \mathbb{C}\) with finite support, the matrix
\[
\sum_{x, y \in \mathrm{~A}_{2}} h(x) \overline{h(y)} \mathrm{R}_{x-y}=\frac{1}{2} \sum_{x, y \in \mathrm{~A}_{2}} h(x) \overline{h(y)} \mathbb{E}\left[\mathbf{p}_{x}^{\cdot}\left(\mathbf{p}_{y}^{\cdot}\right)^{T}+\mathbf{p}_{y}^{\cdot}\left(\mathbf{p}_{x}^{\cdot}\right)^{T}\right]
\]
is positive semi-definite. This has important "spectral" consequences, as we present next.

\subsection*{2.6. Spectral measure(s)}

Denote by \(\mathrm{S}_{2}^{+}\)the cone of symmetric positive \(2 \times 2\) matrices with real coefficients. A \(\mathrm{S}_{2}^{+}\)-valued measure is a map defined on the Borel \(\sigma\)-algebra of \(\mathbb{R}^{2}\), with values in \(\mathrm{S}_{2}^{+}\), satisfying the natural requirements ( \(\sigma\)-additivity etc.) for being a measure, see [Kim11, Sec. 1.2 \& 1.3].

\section*{Existence of the spectral measure.}

The following result generalizes Bochner's theorem on Fourier transforms of positive-definite functions.
Lemma 2.4 ([Fal69]). There exists a \(\mathrm{S}_{2}^{+}\)-valued measure \(\widehat{\mathrm{R}}\), defined on the Pontryagin dual \(\Omega\), such that:
\[
\mathrm{R}_{x}=\int_{\Omega} \cos (2 \pi x \cdot \omega) \mathrm{d} \widehat{\mathrm{R}}(\omega) \text { for all } x \in \mathrm{~A}_{2} .
\]

The measure \(\widehat{\mathrm{R}}\) is called the spectral measure of the perturbations. For a pedagogical presentation, building on the classical theorem of Bochner, we refer to [Kim11, Thm. 2.2.3]. We sketch the argument:

Proof. Both \(x \mapsto \mathrm{R}_{x}^{11}\) and \(x \mapsto \mathrm{R}_{x}^{22}\) are positive-definite (real-valued) functions in the usual sense, so by Bochner's theorem their Fourier transform is a finite positive measure on the Pontryagin dual \(\Omega\). As for \(x \mapsto \mathrm{R}_{x}^{12}=\mathrm{R}_{x}^{21}\), it is not positive-definite in general, but can easily be written as the difference of two positive-definite functions, thus its Fourier transform is a (signed) measure on \(\Omega\), with finite total mass. It remains to check that those four measures put together define a \(\mathrm{S}_{2}^{+}\)-valued measure \(\widehat{\mathrm{R}}\). \(\square\)

Remark 2.5. The general result is stated in the Hermitian case, however here R is real-symmetric, and \(\mathrm{R}_{x}=\mathrm{R}_{-x}\) by stationarity, thus \(\mathrm{R}_{x}^{a b}=\int_{\Omega} \cos (2 \pi x \cdot \omega) \mathrm{d} \widehat{\mathrm{R}}^{a b}(\omega)\) and \(\mathrm{R}_{x}=\int_{\Omega} \cos (2 \pi x \cdot \omega) \mathrm{d} \widehat{\mathrm{R}}(\omega)\).

\section*{The trace measure and trace derivative.}

Let \(\widehat{\mathrm{R}}^{a b}(a, b \in\{1,2\})\) be the components of \(\widehat{\mathrm{R}}\), which are (real-valued) finite measures on \(\Omega\), corresponding to the Fourier transform of the components of R. Define the (real-valued) "trace" measure \(\tau \widehat{\mathrm{R}}\) as:
\[
\tau \widehat{\mathrm{R}}:=\widehat{\mathrm{R}}^{11}+\widehat{\mathrm{R}}^{22},
\]
which is positive and finite, because so are \(\widehat{\mathrm{R}}^{11}\) and \(\widehat{\mathrm{R}}^{22}\). Since \(\widehat{\mathrm{R}}\) takes values in \(\mathrm{S}_{2}^{+}\), we know that for all \(a, b \in\{1,2\}\), the measure \(\widehat{\mathrm{R}}^{a b}\) is absolutely continuous with respect to \(\tau \widehat{\mathrm{R}}\). Define the "trace derivative" \(\widehat{\mathrm{R}}^{\prime}\) as the matrix-valued measurable map \(\omega \mapsto \widehat{\mathrm{R}}^{\prime}(\omega)\), defined on \(\Omega\), such that:
\[
\widehat{\mathrm{R}}^{\prime}:=\frac{\mathrm{d} \widehat{\mathrm{R}}}{\mathrm{~d} \tau \widehat{\mathrm{R}}} \text { in the sense that }\left(\widehat{\mathrm{R}}^{\prime}\right)^{a b}=\frac{\mathrm{d} \widehat{\mathrm{R}}^{a b}}{\mathrm{~d} \tau \widehat{\mathrm{R}}} \text { for } a, b \in\{1,2\} \text {. }
\]
It follows from [Ros64] that for \(\tau \widehat{\mathrm{R}}\)-a.e. \(\omega\) in \(\Omega\), the matrix \(\widehat{\mathrm{R}}^{\prime}(\omega)\) is in \(\mathrm{S}_{2}^{+}\)and can be diagonalized \({ }^{4}\) in some orthonormal basis \(\left(v_{1}(\omega), v_{2}(\omega)\right)\), with eigenvalues \(\lambda_{1}(\omega), \lambda_{2}(\omega)\) such that
\[
\lambda_{1}(\omega)+\lambda_{2}(\omega)=1 .
\]
If \(f=\left(f_{1}, f_{2}\right): \Omega \rightarrow \mathbb{R}^{2}\) is bounded, we can write:
\[
\sum_{a, b \in\{1,2\}} \int_{\Omega} f_{a} f_{b} \mathrm{~d} \widehat{\mathrm{R}}^{a b}=\int_{\Omega}\left(f \cdot \widehat{\mathrm{R}}^{\prime} f\right) \mathrm{d} \tau \widehat{\mathrm{R}}=\int_{\Omega}\left(\lambda_{1}\left(f \cdot v_{1}\right)^{2}+\lambda_{2}\left(f \cdot v_{2}\right)^{2}\right) \mathrm{d} \tau \widehat{\mathrm{R}} .
\]

Lemma 2.6. We have for all \(x \in \mathrm{~A}_{2}\) :
\[
\int_{\mathbb{R}^{2}}|u|^{2} \mathrm{dQ}_{x}(u) \leq 8 \pi^{2}|x|^{2} \operatorname{tr}\left(\int_{\Omega}|\omega|^{2} \mathrm{~d} \widehat{\mathrm{R}}(\omega)\right) .
\]
Proof. Using the definition of \(\widehat{\mathrm{R}}\) and the elementary inequality \(1-\cos (\theta) \leq \theta^{2}\), we have:
\[
\mathrm{R}_{0}-\mathrm{R}_{x}=\int_{\Omega}(1-\cos (2 \pi x \cdot \omega)) \mathrm{d} \widehat{\mathrm{R}}(\omega) \leq 4 \pi^{2} \int_{\Omega}|x \cdot \omega|^{2} \mathrm{~d} \widehat{\mathrm{R}}(\omega) \leq 4 \pi^{2}|x|^{2} \int_{\Omega}|\omega|^{2} \mathrm{~d} \widehat{\mathrm{R}}(\omega) .
\]
In particular, since taking \(2 \operatorname{tr}\left(\mathrm{R}_{0}-\mathrm{R}_{x}\right)\) yields the second moment of \(\mathrm{Q}_{x}\) (see (2.11) and (2.9)), we get:
\[
\int_{\mathbb{R}^{2}}|u|^{2} \mathrm{dQ}_{x}(u)=2 \operatorname{tr}\left(\mathrm{R}_{0}-\mathrm{R}_{x}\right) \leq 8 \pi^{2}|x|^{2} \operatorname{tr}\left(\int_{\Omega}|\omega|^{2} \mathrm{~d} \widehat{\mathrm{R}}(\omega)\right) .
\] \(\square\)

\footnotetext{
\({ }^{4}\) The choice of \(v_{1}, v_{2}, \lambda_{1}, \lambda_{2}\) can be made in a measurable fashion [Wil72].
}

\subsection*{2.7. A "periodic 2-design" inequality}

Regular hexagons are 2-designs. Each non-zero lattice point is part of a "shell" of six distinct lattice points, obtained by applying a rotation of angle \(\frac{k \pi}{3}(k=0, \ldots, 5)\), which form the vertices of a regular hexagon. Regular hexagons enjoy a certain geometric property known as being a 2-design.

Definition 2.7. [CS12, Lemma 4.3] Let \(S\) be a finite set of points on the circle of radius \(r>0\), assume that \(S\) is symmetric around the origin. It is said to be a spherical 2-design when for all \(u \in \mathbb{R}^{2}\), we have:
\[
\frac{1}{|S|} \sum_{s \in S}(s \cdot u)^{2}=\frac{1}{2} r^{2}|u|^{2} .
\]

The right-hand side of (2.16) is what one would obtain by averaging \(s \mapsto(s \cdot u)^{2}\) over the circle \(r \mathbb{S}^{1}\) of radius \(r\), in other words we have the equality:
\[
\frac{1}{|S|} \sum_{s \in S}(s \cdot u)^{2}=\frac{1}{2 \pi r} \int_{s \in r \mathbb{S}^{1}}(s \cdot u)^{2} \mathrm{~d} s .
\]

Remark 2.8 (Regular hexagons are 5-designs). For a regular hexagon of sidelength \(r\), one can in fact replace the power 2 in (2.17) by any power up to 5. Equivalently (see [CS12, Definition 4.2 \& Lemma \(4.3]\) ), for any polynomial \(\mathrm{P}: \mathbb{R}^{2} \rightarrow \mathbb{R}\) of total degree up to 5 , we have:
\[
\frac{1}{|S|} \sum_{s \in S} \mathrm{P}(s)=\frac{1}{2 \pi r} \int_{s \in r \mathbb{S}^{1}} \mathrm{P}(s) \mathrm{d} s
\]

A periodic 2-design inequality. If \(S\) is a "shell" of \(\mathrm{A}_{2}\) as described above, and \(\left(\mathrm{Q}_{x}\right)_{x \in \mathrm{~A}_{2}}\) are the measures associated to a periodic perturbation as in (2.5), can we ensure that, for some \(\mathrm{c}>0\) :
\[
\sum_{s \in S} \int_{\mathbb{R}^{2}}(s \cdot u)^{2} \mathrm{dQ}_{s}(u) \geq \mathrm{c} \sum_{s \in S} \int_{\mathbb{R}^{2}}|u|^{2} \mathrm{dQ}_{s}(u) ?
\]
If we had \(\mathrm{Q}_{s}=\mathrm{Q}\) for some Q independent on \(s\), we could exchange the sum and the integral and write:
\[
\sum_{s \in S} \int_{\mathbb{R}^{2}}(s \cdot u)^{2} \mathrm{dQ}_{s}(u)=\int_{\mathbb{R}^{2}}\left(\sum_{s \in S}(s \cdot u)^{2}\right) \mathrm{dQ}(u)=\frac{1}{2} r^{2} \times|S| \times \int_{\mathbb{R}^{2}}|u|^{2} \mathrm{dQ}(u),
\]
using the 2-design property (2.16), which would yield (2.18). The problem \({ }^{5}\) is that \(\mathrm{Q}_{s}\) does depend on \(s\).
The next proposition shows that, by averaging over a period, one recovers a certain inequality reminiscent of the 2-design property. For a regular hexagon, we sometimes say "radius" instead of sidelength.

Proposition 2.9 (Periodic 2-design inequality). Let \(S\) be a shell of \(\mathrm{A}_{2}\) of radius \(r>0\). Let \(\mathbf{p}\) be a perturbation which is \(N \mathrm{~A}_{2}\)-periodic for some \(N \geq 1\), in the sense of (2.2). We have:
\[
\sum_{s \in S} \sum_{x^{\prime} \in \mathrm{A}_{2} / N \mathrm{~A}_{2}}\left|s \cdot\left(\mathbf{p}_{s+x^{\prime}}-\mathbf{p}_{x^{\prime}}\right)\right|^{2} \geq \frac{1}{4} r^{2} \sum_{s \in S} \sum_{x^{\prime} \in \mathrm{A}_{2} / N \mathrm{~A}_{2}}\left|\mathbf{p}_{s+x^{\prime}}-\mathbf{p}_{x^{\prime}}\right|^{2} .
\]

Using our definition (2.5) of the measures \(\left(\mathrm{Q}_{x}\right)_{x \in \mathrm{~A}_{2}}\), the inequality (2.19) (divided by \(N^{2}\) ) yields (2.18) with \(\mathrm{c}=\frac{1}{4} r^{2}\). The proof of Proposition 2.9 relies on the following geometric lemma:

Lemma 2.10. Let \(S\) be the vertices of a regular hexagon of radius \(r\), let \(k\) be in \(\mathbb{R}^{2}\). For \(s \in S\), define:
\[
w_{s}(k):=2(1-\cos (2 \pi k \cdot s)) .
\]
The following inequality holds for all \(v\) in \(\mathbb{R}^{2}\) :
\[
\sum_{s \in S} w_{s}(k)(s \cdot v)^{2} \geq \frac{1}{4}\left(\sum_{s \in S} w_{s}(k)\right) r^{2}|v|^{2} .
\]

\footnotetext{
\({ }^{5}\) This is, in essence, one of the breaking points in [CS12], see their erratum [CS22].
}

We postpone the proof of Lemma 2.10 to Appendix B, and we explain how to deduce Proposition 2.9.
Proof of Proposition 2.9. Let \(\mathbf{p}\) be a \(N \mathrm{~A}_{2}\)-periodic perturbation and let \(\widehat{\mathbf{p}}\) be the Fourier transform of \(\mathbf{p}\) as in (2.3). We first fix \(s \in S\) and observe that for all frequencies \(k \in \frac{1}{N} \widehat{\mathrm{~A}}_{2} / \mathrm{A}_{2}^{\star}\), we have
\[
\widehat{\mathbf{p} \cdot+s}(k)=e^{-2 i \pi s \cdot k} \widehat{\mathbf{p}}(k) .
\]
Dividing both sides of (2.19) by \(N^{2}\) and applying Plancherel's identity (2.4) yields:
\[
\frac{1}{N^{2}} \sum_{x^{\prime} \in \mathrm{A}_{2} / N \mathrm{~A}_{2}}\left|\mathbf{p}_{x^{\prime}+s}-\mathbf{p}_{x^{\prime}}\right|^{2}=\sum_{k \in \frac{1}{N} \widehat{\mathrm{~A}}_{2} / \mathrm{A}_{2}^{\star}}\left|e^{-2 i \pi s \cdot k}-1\right|^{2}|\widehat{\mathbf{p}}(k)|^{2},
\]
as well as (using the fact that \(\widehat{s \cdot \mathbf{p}}(k)=s \cdot \widehat{\mathbf{p}}(k)\) because the vector \(s\) is fixed):
\[
\frac{1}{N^{2}} \sum_{x^{\prime} \in \mathrm{A}_{2} / N \mathrm{~A}_{2}}\left|s \cdot\left(\mathbf{p}_{x^{\prime}+s}-\mathbf{p}_{x^{\prime}}\right)\right|^{2}=\sum_{k \in \frac{1}{N} \widehat{\mathrm{~A}}_{2} / \mathrm{A}_{2}^{\star}}\left|e^{-2 i \pi s \cdot k}-1\right|^{2}|s \cdot \widehat{\mathbf{p}}(k)|^{2} .
\]
Define, as in (2.20), \(w_{s}(k):=\left|e^{-2 i \pi s \cdot k}-1\right|^{2}=2(1-\cos (2 \pi k \cdot s))\). Inserting (2.21) and (2.22) into (2.19), the desired inequality becomes:
\[
\sum_{k \in \frac{1}{N} \widehat{\mathrm{~A}}_{2} / \mathrm{A}_{2}^{\star}} \sum_{s \in S} w_{s}(k)|s \cdot \widehat{\mathbf{p}}(k)|^{2} \geq \frac{1}{4} r^{2} \sum_{k \in \frac{1}{N} \widehat{\mathrm{~A}}_{2} / \mathrm{A}_{2}^{\star}}\left(\sum_{s \in S} w_{s}(k)\right)|\widehat{\mathbf{p}}(k)|^{2} .
\]
Then (2.23), and thus (2.19), follows from applying Lemma 2.10 for each frequency \(k\). \(\square\)

The constant \(\frac{1}{4}\) appears to be asymptotically sharp as \(N \rightarrow \infty\).
Remark 2.11. A square is also a spherical 2-design. However, the square lattice \(\mathbb{Z}^{2}\) - whoses shells are squares - does not satisfy (2.18) for any \(\mathrm{c}>0\).

\subsection*{2.8. An auxiliary minimality lemma}

Let \(v\) be a fixed unit vector in \(\mathbb{R}^{2}\). For all \(\alpha>0\), we consider the function \(\Psi_{\alpha}: \mathbb{R}^{2} \rightarrow[0,+\infty)\) defined as:
\[
\Psi_{\alpha, v}: u \mapsto \sum_{x \in \mathrm{~A}_{2}}|(x+u) \cdot v|^{2} e^{-\frac{\pi}{\alpha}|x+u|^{2}}
\]
This function is clearly \(\mathrm{A}_{2}\)-periodic, so it is enough to study its restriction to the fundamental hexagon \(\mathcal{H}\).
Proposition 2.12. Let \(\alpha_{\dagger}>0\) be fixed. There exists \(\mathrm{c}>0\) such that for all \(\alpha \in\left(0, \alpha_{\dagger}\right)\) and for all \(u \in \mathcal{H}\) :
\[
\Psi_{\alpha, v}(u)-\Psi_{\alpha, v}(0) \geq \mathrm{c}|u|^{2} e^{-\frac{\pi}{\alpha} r_{\star}^{2}} .
\]

The proof of Proposition 2.12 relies on a cumbersome analysis given in Section C, including a handful of purely numerical inequalities. We emphasize that \(\Psi_{\alpha, v}\) is not convex. The value of \(\alpha_{\dagger}\) is irrelevant at this stage and will be chosen later, our argument works for all fixed \(\alpha_{\dagger}\) and becomes more difficult for small \(\alpha\) 's.

Remark 2.13. In the sequel, we will encounter the function:
\[
\omega \mapsto \sum_{k \in \widehat{\mathrm{~A}}_{2}}|(k+\omega) \cdot v|^{2} e^{-\frac{\pi}{\alpha}|k+\omega|^{2}}
\]
where \(\omega\) lives in \(\Omega\), the Pontryagin dual of \(\mathrm{A}_{2}\). Since the reciprocal lattice \(\widehat{\mathrm{A}}_{2}\) is obtained from \(\mathrm{A}_{2}\) by a rotation and \(\Omega\) is obtained from \(\mathcal{H}\) by the same rotation, the conclusions of Proposition 2.12 apply readily.

\section*{3. Proof of Theorem 1}

In this section, we denote by \(S^{\star}\) the first shell of \(\mathrm{A}_{2}\), of sidelength \(r_{\star}\) (see Figure 1), and by \(\mathrm{FS}(\mathbf{p})\) the "First-Shell" size of a perturbation \(\mathbf{p}\), defined as (with \(\mathrm{Q}_{x}\) as in (2.5), see also (2.9)):
\[
\mathrm{FS}(\mathbf{p}):=\sum_{x \in S^{\star}} \int_{\mathbb{R}^{2}}|u|^{2} \mathrm{dQ}_{x}(u)
\]
We also define, with \(\widehat{\mathrm{R}}\) the matrix-valued spectral measure of p as introduced in Section 2.6:
\[
\operatorname{SM}(\mathbf{p}):=\operatorname{tr}\left(\int_{\Omega}|w|^{2} \mathrm{~d} \widehat{\mathrm{R}}(\omega)\right) .
\]
By (2.15), if \(\mathrm{SM}(\mathbf{p})=0\) then \(\mathrm{FS}(\mathbf{p})=0\). Moreover if \(\mathrm{FS}(\mathbf{p})=0\), then clearly \(\mathbf{p}\) is constant. We prove the following quantitative version of Theorem 1:
Proposition 3.1. There exists a threshold \(\alpha_{\dagger}>0\) and a constant \(\mathrm{c}>0\) such that the following holds. Let p be a periodic perturbation.
\begin{itemize}
\item[-] For \(\alpha \geq \alpha_{\dagger}\), if \(\|\mathbf{p}\| \leq \alpha^{-1}\), then:
\[
\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}+\mathbf{p}\right)-\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}\right) \geq c e^{-\pi \alpha r_{\star}^{2}} \times \mathrm{FS}(\mathbf{p}) .
\]
\item[-] For \(0<\alpha \leq \alpha_{\dagger}\), if \(\|\mathbf{p}\| \leq \mathrm{c} e^{-\frac{2 \pi}{\alpha} r_{\star}^{2}}\), then:
\[
\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}+\mathbf{p}\right)-\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}\right) \geq c e^{-\frac{\pi}{\alpha} r_{\star}^{2}} \times \mathrm{SM}(\mathbf{p}) .
\]
\end{itemize}

We divide the proof of Proposition 3.1 in two parts: " \(\alpha\) large" and " \(\alpha\) small". The first case is easier, we simply use the periodic 2-design inequality of Section 2.7 to get a lower bound on the Hessian of the interaction energy. The second case is more subtle: it requires a distinction between "low" and "high" layers within \(\mathrm{A}_{2}\), and the introduction of the spectral measure \(\widehat{\mathrm{R}}\) after having moved to Fourier side thanks to Poisson's summation formula. The rest of this section is devoted to proving the following two lemmas.

Lemma 3.2 (Large \(\alpha\) ). There exists a threshold \(\alpha_{\dagger} \geq 1\), a small constant c and a large constant C such that the following holds for all \(\alpha \geq \alpha_{\dagger}\) and all periodic perturbations \(\mathbf{p}\) :
\begin{itemize}
\item[-] If \(\|\mathbf{p}\| \leq \frac{1}{\alpha}\), we have:
\[
\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}+\mathbf{p}\right)-\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}\right) \geq c e^{-\pi \alpha r_{\star}^{2}} \times \mathrm{FS}(\mathbf{p}) .
\]
\item[-] Under our general assumption \(\|\mathbf{p}\| \leq \frac{r_{\star}}{20}\), see (1.3), we have:
\[
\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}+\mathbf{p}\right)-\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}\right) \geq-\mathrm{C} e^{-\frac{\pi \alpha}{2} r_{\star}^{2}} \times \mathrm{FS}(\mathbf{p}) .
\]
\end{itemize}

Lemma 3.3 (Small \(\alpha\) ). With \(\alpha_{\dagger}\) as above, there exists a small constant c and a large constant C such that the following holds for all \(0<\alpha \leq \alpha_{\dagger}\) and all periodic perturbations \(\mathbf{p}\) :
\begin{itemize}
\item[-] If \(\|\mathbf{p}\| \leq \mathrm{c} e^{-\frac{2 \pi}{\alpha} r_{\star}^{2}}\), we have:
\[
\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}+\mathbf{p}\right)-\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}\right) \geq c e^{-\frac{\pi}{\alpha} r_{\star}^{2}} \times \mathrm{SM}(\mathbf{p}) .
\]
\item[-] Under our general assumption \(\|\mathbf{p}\| \leq \frac{r_{\star}}{20}\), see (1.3), we have:
\[
\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}+\mathbf{p}\right)-\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}\right) \geq-\mathrm{C} \alpha^{-1} \times \mathrm{SM}(\mathbf{p}) .
\]
\end{itemize}

The lower bounds (3.4) and (3.6) are not needed for Proposition 3.1 but they follow from the same analysis and will be useful later when considering mixtures of the \(\Phi_{\alpha}\) 's in the proof of Theorem 2.

The starting point for both lemmas is (2.6), namely the fact that, with \(\mathrm{Q}_{x}\) as in (2.5):
\[
\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}+\mathbf{p}\right)-\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}\right)=\sum_{x \in \mathrm{~A}_{2} \backslash\{0\}} \int_{\mathbb{R}^{2}}\left(\mathrm{G}_{\alpha}(x+u)-\mathrm{G}_{\alpha}(x)\right) \mathrm{dQ}_{x}(u),
\]
where \(\mathrm{G}_{\alpha}: \mathbb{R}^{2} \rightarrow \mathbb{R}\) is the Gaussian interaction potential \(\mathrm{G}_{\alpha}(x)=\Phi_{\alpha}(|x|)=e^{-\pi \alpha|x|^{2}}\).

\subsection*{3.1. First case: \(\alpha\) large}

Without loss of generality, we can take here \(\alpha \geq 1\). We start with the proof of (3.3) and assume that \(\mathbf{p}\) is bounded by \(\frac{1}{\alpha}\).

Step 1. Taylor expansion. In view of (3.7), for fixed \(x \in \mathrm{~A}_{2}\) and \(u\) in \(\mathbb{R}^{2}\), we use a second-order Taylor expansion:
\[
\mathrm{G}_{\alpha}(x+u)-\mathrm{G}_{\alpha}(x)=\nabla \mathrm{G}_{\alpha}(x) \cdot u+\int_{0}^{1}(1-t) \nabla^{2} \mathrm{G}_{\alpha}(x+t u)(u, u) \mathrm{d} t,
\]
and we integrate this identity against \(\mathrm{Q}_{x}\). The first-order term vanishes thanks to Remark 2.2, and thus:
\[
\int_{\mathbb{R}^{2}}\left(\mathrm{G}_{\alpha}(x+u)-\mathrm{G}_{\alpha}(x)\right) \mathrm{dQ}_{x}(u)=\int_{0}^{1}(1-t)\left(\int_{\mathbb{R}^{2}} \nabla^{2} \mathrm{G}_{\alpha}(x+t u)(u, u) \mathrm{dQ}_{x}(u)\right) \mathrm{d} t .
\]
For any \(z, u\) in \(\mathbb{R}^{2}\), a direct computation gives:
\[
\nabla^{2} \mathrm{G}_{\alpha}(z)(u, u)=2 \pi \alpha\left(2 \pi \alpha|z \cdot u|^{2}-|u|^{2}\right) e^{-\pi \alpha|z|^{2}} .
\]
and then for \(t \in[0,1]\), applying (3.9) to \(z=x+t u\) yields:
\[
\nabla^{2} \mathrm{G}_{\alpha}(x+t u)(u, u)=2 \pi \alpha\left(2 \pi \alpha|(x+t u) \cdot u|^{2}-|u|^{2}\right) e^{-\pi \alpha|x+t u|^{2}},
\]
Expanding the squares, using \(t x \cdot u \geq-|x \cdot u|\), and discarding the non-negative \(2 \pi \alpha t^{2}|u|^{4}\) term, we get:
\[
\begin{aligned}
& \left(2 \pi \alpha|(x+t u) \cdot u|^{2}-|u|^{2}\right) e^{-\pi \alpha|x+t u|^{2}} \\
& \quad \geq\left(2 \pi \alpha|x \cdot u|^{2}-4 \pi \alpha|x \cdot u||u|^{2}-|u|^{2}\right) e^{-\pi \alpha|x|^{2}-\pi \alpha t^{2}|u|^{2}-2 \pi t \alpha x \cdot u} .
\end{aligned}
\]
Since we assume that \(\|\mathbf{p}\| \leq \frac{1}{\alpha}\), the measure \(\mathrm{Q}_{x}\) is supported on the disk \(\left\{u,|u| \leq \frac{2}{\alpha}\right\}\). For \(|u| \leq \frac{2}{\alpha}\), we have, for some C independent of \(\alpha \geq 1\) and of \(x, t, u\) :
\[
4 \pi \alpha|x \cdot u||u|^{2} \leq \pi \alpha|x \cdot u|^{2}+\mathrm{C}|u|^{2}
\]
using Young's inequality first, then our assumption on \(|u|\). For the same reasons:
\[
0 \leq \pi \alpha t^{2}|u|^{2} \leq \mathrm{C}, \quad-\mathrm{C}|x| \leq 2 \pi t \alpha x \cdot u \leq \mathrm{C}|x| .
\]
Using (3.12), we get:
\[
2 \pi \alpha|x \cdot u|^{2}-4 \pi \alpha|x \cdot u||u|^{2}-|u|^{2} \geq \pi \alpha|x \cdot u|^{2}-(\mathrm{C}+1)|u|^{2},
\]
and thus, returning to (3.11) and controlling the exponent by its worst/best value using (3.13):
\[
\left(2 \pi \alpha|(x+t u) \cdot u|^{2}-|u|^{2}\right) e^{-\pi \alpha|x+t u|^{2}} \geq \pi \alpha|x \cdot u|^{2} e^{-\pi \alpha|x|^{2}-\mathrm{C}|x|-\mathrm{C}}-(\mathrm{C}+1)|u|^{2} e^{-\pi \alpha|x|^{2}+\mathrm{C}|x|} .
\]

Step 2. A lower bound for the first shell. We focus on the first shell of the lattice \(S^{\star}\), of radius \(r_{\star}\).
Claim 3.4. There exists \(\mathrm{c}>0\) such that, if \(\alpha\) is large enough:
\[
\sum_{x \in S^{\star}} \int_{\mathbb{R}^{2}}\left(\pi \alpha|x \cdot u|^{2} e^{-\pi \alpha|x|^{2}-\mathrm{C}|x|-\mathrm{C}}-(\mathrm{C}+1)|u|^{2} e^{-\pi \alpha|x|^{2}+\mathrm{C}|x|}\right) \mathrm{dQ}_{x}(u) \geq \mathrm{c} \alpha e^{-\pi \alpha r_{\star}^{2}} \mathrm{FS}(\mathbf{p}) .
\]
Proof. Using first Proposition 2.9, then the definition (3.1) of FS, we have:
\[
\begin{aligned}
\sum_{x \in S^{\star}} \int_{\mathbb{R}^{2}} \pi \alpha|x \cdot u|^{2} e^{-\pi \alpha|x|^{2}-\mathrm{C}|x|-\mathrm{C}} \mathrm{dQ}_{x}(u) & =\pi \alpha e^{-\pi \alpha r_{\star}^{2}-\mathrm{C} r_{\star}-\mathrm{C}} \times\left(\sum_{x \in S^{\star}} \int_{\mathbb{R}^{2}}|x \cdot u|^{2} \mathrm{dQ}_{x}(u)\right) \\
& \geq \pi \alpha e^{-\pi \alpha r_{\star}^{2}-\mathrm{C} r_{\star}-\mathrm{C}} \times \frac{1}{4}\left(\sum_{x \in S^{\star}} \int_{\mathbb{R}^{2}}|u|^{2} \mathrm{dQ}_{x}(u)\right)=\left(\frac{\pi}{4} e^{-\mathrm{C} r_{\star}-\mathrm{C}}\right) \alpha e^{-\pi \alpha r_{\star}^{2}} \mathrm{FS}(\mathbf{p}) .
\end{aligned}
\]

Write \(\left(\frac{\pi}{4} e^{-\mathrm{Cr} r_{\star}-\mathrm{C}}\right)\) as some positive constant c. The left-hand side of (3.15) is thus bounded below by:
\[
\left(\mathrm{c} \alpha-(\mathrm{C}+1) e^{\mathrm{C} r_{\star}}\right) e^{-\pi \alpha r_{\star}^{2}} \mathrm{FS}(\mathbf{p}) .
\]
For \(\alpha\) large enough, we have \(\mathrm{c} \alpha-(\mathrm{C}+1) e^{\mathrm{C} r_{\star}} \geq \frac{1}{2} \mathrm{c} \alpha\), which concludes the proof of Claim 3.4. \(\square\)

This last step only works for a fixed radius of the shell. For "higher" shells, we use a rough lower bound.

\section*{Step 3. A lower bound for higher shells.}

Claim 3.5. If \(x \in \mathrm{~A}_{2} \backslash\{0\}, t \in[0,1]\), and \(\mathrm{Q}_{x}\) is supported on \(\{u,|u| \leq \varepsilon\}\) for some \(\varepsilon>0\), we have:
\[
\int_{\mathbb{R}^{2}}\left(2 \pi \alpha|(x+t u) \cdot u|^{2}-|u|^{2}\right) e^{-\pi \alpha|x+t u|^{2}} \mathrm{dQ}_{x}(u) \geq-e^{-\pi \alpha|x|^{2}+2 \pi \alpha|x| \varepsilon}\left(\int_{\mathbb{R}^{2}}|u|^{2} \mathrm{dQ}_{x}(u)\right) .
\]
Proof. We simply discard the positive contribution, and write: \(e^{-\pi \alpha|x+t u|^{2}} \leq e^{-\pi \alpha|x|^{2}+2 \pi \alpha|x| \varepsilon}\). \(\square\)

Since we assume here that \(\|\mathbf{p}\|\) is smaller than \(\frac{1}{\alpha}\), we can take \(\varepsilon=\frac{2}{\alpha}\) in (3.16) and get:
\[
\int_{\mathbb{R}^{2}}\left(2 \pi \alpha|(x+t u) \cdot u|^{2}-|u|^{2}\right) e^{-\pi \alpha|x+t u|^{2}} \mathrm{dQ}_{x}(u) \geq-e^{-\pi \alpha|x|^{2}+4 \pi|x|}\left(\int_{\mathbb{R}^{2}}|u|^{2} \mathrm{dQ}_{x}(u)\right) .
\]
Combining (3.7), (3.8), (3.10), (3.14), (3.15) and (3.17), and integrating over \(t\), we find that, for some small constant \(\mathrm{c}>0\), provided \(\alpha\) is large enough, the quantity \(\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}+\mathbf{p}\right)-\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}\right)\) is bounded below by:
\[
2 \pi \alpha\left(\mathbf{c} \alpha e^{-\pi \alpha r_{\star}^{2}} \mathrm{FS}(\mathbf{p})-\sum_{x \in \mathrm{~A}_{2},|x|>r_{\star}} e^{-\pi \alpha|x|^{2}+4 \pi|x|}\left(\int_{\mathbb{R}^{2}}|u|^{2} \mathrm{dQ}_{x}(u)\right)\right) .
\]
We want to argue that, for \(\alpha\) large enough, the second sum in (3.18) is dominated by the first one because of the quickly decreasing Gaussian weight. However, we also need to compare the values of \(\int_{\mathbb{R}^{2}}|u|^{2} \mathrm{dQ}_{x}(u)\) for \(x\) in the first shell, which contribute to \(\mathrm{FS}(\mathbf{p})\) (see (3.1)), and its values in "higher" shells.

\section*{Step 4. Comparing relative displacements far and close to the origin.}

Claim 3.6. For \(x \in \mathrm{~A}_{2}\), with \(|x|>r_{\star}\), we have:
\[
\int_{\mathbb{R}^{2}}|u|^{2} \mathrm{dQ}_{x}(u) \leq\left(\frac{|x|}{r_{\star}}\right)^{2} \mathrm{FS}(\mathbf{p}) .
\]
Proof. This is easy to see with the probabilistic formulation, for which (see (2.9)):
\[
\int_{\mathbb{R}^{2}}|u|^{2} \mathrm{dQ}_{x}(u)=\mathbb{E}\left[\left|\mathbf{p}_{x}^{\cdot}-\mathbf{p}_{0}^{\cdot}\right|^{2}\right],
\]
where \(\mathbf{p}^{\bullet}\) is the \(\mathrm{A}_{2}\)-stationary random perturbation defined in (2.7). Pick a lattice point \(x \in \mathrm{~A}_{2}\), there exists \(n \leq \frac{|x|}{r_{\star}}\) and a path \(0=x_{1}, \ldots, x_{n}=x\) within \(\mathrm{A}_{2}\) such that \(x_{i+1}-x_{i}\) belongs to the first shell \(S^{\star}\) for all \(i=0, \ldots, n-1\). We have, using Cauchy-Schwarz, the stationarity of \(\mathbf{p}^{\bullet}\), and a rough upper bound:
\[
\begin{aligned}
& \mathbb{E}\left[\left|\mathbf{p}_{x}^{\cdot}-\mathbf{p}_{0}^{\cdot}\right|^{2}\right]=\mathbb{E}\left[\left|\sum_{i=0}^{n-1} \mathbf{p}_{x_{i+1}}^{\cdot}-\mathbf{p}_{x_{i}}^{\cdot}\right|^{2}\right] \leq n \sum_{i=0}^{n-1} \mathbb{E}\left[\left|\mathbf{p}_{x_{i+1}}^{\cdot}-\mathbf{p}_{x_{i}}^{\cdot}\right|^{2}\right] \\
&=n \sum_{i=0}^{n-1} \mathbb{E}\left[\left|\mathbf{p}_{x_{i+1}-x_{i}}^{\cdot}-\mathbf{p}_{0}^{\cdot}\right|^{2}\right] \leq n^{2} \sum_{x \in S^{\star}} \mathbb{E}\left[\left|\mathbf{p}_{x}^{\cdot}-\mathbf{p}_{0}^{\cdot}\right|^{2}\right] .
\end{aligned}
\] \(\square\)

Step 5. Proof of (3.3). Inserting (3.19) into (3.18), we find:
\[
\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}+\mathbf{p}\right)-\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}\right) \geq 2 \pi \alpha\left(\mathrm{c} \alpha e^{-\pi \alpha r_{\star}^{2}}-\frac{1}{r_{\star}^{2}} \sum_{x \in \mathrm{~A}_{2},|x|>r_{\star}}|x|^{2} e^{-\pi \alpha|x|^{2}+4 \pi|x|}\right) \mathrm{FS}(\mathbf{p}) .
\]
As \(\alpha \rightarrow \infty\), we have \(\sum_{x \in \mathrm{~A}_{2},|x|>r_{\star}}|x|^{2} e^{-\pi \alpha|x|^{2}+4 \pi|x|}=o\left(e^{-\pi \alpha r_{\star}^{2}}\right)\) which concludes the proof of (3.3) with an extra factor \(\alpha^{2}\), which we discard for clarity (here \(\alpha\) is bounded below by 1).

This yields local optimality of \(\mathrm{A}_{2}\) with respect to Gaussian potentials that are "very peaked", and are thus essentially nearest-neighbor interactions. The main ingredient is our "periodic 2-design inequality", which basically leverages the lattice symmetry to ensure that some Hessian is positive.

We conclude the proof of Lemma 3.2 by proving (3.4). We now only assume that \(\|\mathbf{p}\|\) satisfies (1.3).
Step 6. A general lower bound. We proceed as above: for each \(x \in \mathrm{~A}_{2} \backslash\{0\}\), use the Taylor expansion (3.8) and insert the expression (3.10) for the second derivative. Then, discard the positive contribution and simply use the rough lower bound (3.16) with \(\varepsilon=2\|\mathbf{p}\| \leq \frac{r_{\star}}{10}\). We get:
\[
\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}+\mathbf{p}\right)-\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}\right) \geq-\mathrm{C} \alpha \sum_{x \in \mathrm{~A}_{2}, x \neq 0} e^{-\pi \alpha|x|^{2}+\frac{1}{5} \pi \alpha|x| r_{\star}}\left(\int_{\mathbb{R}^{2}}|u|^{2} \mathrm{dQ}_{x}(u)\right) .
\]
Inserting (3.19), we can actually write this lower bound in terms of \(\mathrm{FS}(\mathbf{p})\) :
\[
\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}+\mathbf{p}\right)-\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}\right) \geq-\mathrm{C} \alpha\left(\sum_{x \in \mathrm{~A}_{2}, x \neq 0}|x|^{2} e^{-\pi \alpha|x|^{2}+\frac{1}{5} \pi \alpha|x| r_{\star}}\right) \mathrm{FS}(\mathbf{p}) .
\]
For \(\alpha\) large enough, the sum is dominated by the contribution of the first shell, which yields
\[
\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}+\mathbf{p}\right)-\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}\right) \geq-\mathrm{C} \alpha e^{-\pi \alpha r_{\star}^{2}+\frac{1}{5} \pi \alpha r_{\star}^{2}} \times \mathrm{FS}(\mathbf{p}),
\]
and since \(\alpha e^{-\pi \alpha r_{\star}^{2}+\frac{1}{5} \pi \alpha r_{\star}^{2}}=o\left(e^{-\frac{\pi \alpha}{2} r_{\star}^{2}}\right)\) as \(\alpha \rightarrow \infty\), we get (3.4).
In conclusion, we can choose \(\alpha_{\dagger} \geq 1\) large enough such that (3.3) and (3.4) hold for \(\alpha \geq \alpha_{\dagger}\).

\subsection*{3.2. Second case: \(\alpha\) small.}

We now assume that \(\alpha \in\left(0, \alpha_{\dagger}\right)\), where \(\alpha_{\dagger}\) is the threshold fixed above. We start with the proof of (3.5).
Step 0. Decomposition into low and high layers. Let \(R \geq 0\) to be chosen later. We return to (3.7) and split the lattice sum into "low" and "high" layers, namely we write \(\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}+\mathbf{p}\right)-\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}\right)=\) Low + High:
\[
\text { Low }:=\sum_{x \in \mathrm{~A}_{2},|x| \leq R} \int_{\mathbb{R}^{2}}\left(\mathrm{G}_{\alpha}(x+u)-\mathrm{G}_{\alpha}(x)\right) \mathrm{dQ}_{x}(u), \quad \text { High }:=\sum_{x \in \mathrm{~A}_{2},|x|>R} \int_{\mathbb{R}^{2}}\left(\mathrm{G}_{\alpha}(x+u)-\mathrm{G}_{\alpha}(x)\right) \mathrm{dQ}_{x}(u) .
\]
We start with the Low term (we can include \(x=0\) in the sum, as its contribution is zero since \(\mathrm{Q}_{0}=\delta_{0}\) ).
Step 1: Taylor expansion to third order. For all \(x, u\) we can write:
\[
\mathrm{G}_{\alpha}(x+u)=\mathrm{G}_{\alpha}(x)+\nabla \mathrm{G}_{\alpha}(x) \cdot u+\frac{1}{2} \nabla^{2} \mathrm{G}_{\alpha}(x)(u, u)+\mathcal{O}\left(|u|^{3}\right)\left\|\nabla^{3} \mathrm{G}_{\alpha}\right\|_{\infty} .
\]
By scaling, we have \(\left\|\nabla^{3} \mathrm{G}_{\alpha}\right\|_{\infty}=\mathrm{C} \alpha^{\frac{3}{2}}\). Integrating this expansion against \(\mathrm{Q}_{x}\) yields, for some \(\mathrm{C}>0\) :
\[
\int_{\mathbb{R}^{2}} \mathrm{G}_{\alpha}(x+u) \mathrm{dQ}_{x}(u) \geq \mathrm{G}_{\alpha}(x)+\frac{1}{2} \int_{\mathbb{R}^{2}} \nabla^{2} \mathrm{G}_{\alpha}(x)(u, u) \mathrm{dQ}_{x}(u)-\mathrm{C}\|\mathbf{p}\| \alpha^{\frac{3}{2}} \int_{\mathbb{R}^{2}}|u|^{2} \mathrm{dQ}_{x}(u)
\]
where we used the fact that \(\mathrm{Q}_{x}\) is centered, and supported on a disk of radius \(2\|\mathbf{p}\|\). We may thus write:
\[
\text { Low }=\frac{1}{2} \sum_{x \in \mathrm{~A}_{2},|x| \leq R} \int_{\mathbb{R}^{2}} \nabla^{2} \mathrm{G}_{\alpha}(x)(u, u) \mathrm{dQ}_{x}(u)+\text { ErrorLow }_{1},
\]
with an error term satisfying:
\[
\text { ErrorLow }_{1} \geq-\mathrm{C}\|\mathbf{p}\| \alpha^{\frac{3}{2}} \sum_{x \in \mathrm{~A}_{2},|x| \leq R} \int_{\mathbb{R}^{2}}|u|^{2} \mathrm{dQ}_{x}(u) .
\]

Step 2: Re-introducing the missing layers. Using (3.9), we know that for all \(x, u\) we have:
\[
\nabla^{2} \mathrm{G}_{\alpha}(x)(u, u)=2 \pi \alpha\left(2 \pi \alpha|x \cdot u|^{2}-|u|^{2}\right) e^{-\pi \alpha|x|^{2}} \leq 4 \pi^{2} \alpha^{2}|x|^{2}|u|^{2} e^{-\pi \alpha|x|^{2}} .
\]
We now simply re-introduce the missing layers in the sum over \(x\) in (3.21) and write:
\[
\begin{gathered}
\sum_{x \in \mathrm{~A}_{2},|x| \leq R} \int_{\mathbb{R}^{2}} \nabla^{2} \mathrm{G}_{\alpha}(x)(u, u) \mathrm{dQ}_{x}(u)=\sum_{x \in \mathrm{~A}_{2}} \int_{\mathbb{R}^{2}} \nabla^{2} \mathrm{G}_{\alpha}(x)(u, u) \mathrm{dQ}_{x}(u)-\sum_{x \in \mathrm{~A}_{2},|x|>R} \int_{\mathbb{R}^{2}} \nabla^{2} \mathrm{G}_{\alpha}(x)(u, u) \mathrm{dQ}_{x}(u) \\
\geq \sum_{x \in \mathrm{~A}_{2}} \int_{\mathbb{R}^{2}} \nabla^{2} \mathrm{G}_{\alpha}(x)(u, u) \mathrm{dQ}_{x}(u)-4 \pi^{2} \alpha^{2} \sum_{x \in \mathrm{~A}_{2},|x|>R}|x|^{2} e^{-\pi \alpha|x|^{2}}\left(\int_{\mathbb{R}^{2}}|u|^{2} \mathrm{dQ}_{x}(u)\right) .
\end{gathered}
\]
Combining this with (3.21), (3.22), we write:
\[
\text { Low }=\text { MainLow }+ \text { ErrorLow }_{2},
\]
where MainLow is the full lattice sum
\[
\text { MainLow }:=\frac{1}{2} \sum_{x \in \mathrm{~A}_{2}} \int_{\mathbb{R}^{2}} \nabla^{2} \mathrm{G}_{\alpha}(x)(u, u) \mathrm{dQ}_{x}(u),
\]
and the error term is now such that:
\[
\operatorname{ErrorLow}_{2} \geq-\mathrm{C}\|\mathbf{p}\| \sum_{x \in \mathrm{~A}_{2},|x| \leq R} \int_{\mathbb{R}^{2}}|u|^{2} \mathrm{dQ}_{x}(u)-\mathrm{C} \sum_{x \in \mathrm{~A}_{2},|x|>R}|x|^{2} e^{-\pi \alpha|x|^{2}}\left(\int_{\mathbb{R}^{2}}|u|^{2} \mathrm{dQ}_{x}(u)\right) .
\]

Remark 3.7. In (3.24) we discarded some powers of \(\alpha\) ( \(\alpha^{\frac{3}{2}}\) in front of the first sum and \(\alpha^{2}\) in front of the second one), and blended them into the multiplicative constant, which is valid because \(\alpha \leq \alpha_{\dagger}\). Those prefactors would only have a minor effect, as ultimately the main barrier to overcome is exponential in \(\frac{1}{\alpha}\), so we prefer to not keep track of them.

In the next step, we focus on MainLow and move to Fourier side using Poisson summation's formula.
Step 3: Introducing the autocorrelation and the spectral measure(s). For all \(x, u\), write \(u=\left(u_{1}, u_{2}\right)\) and \(\nabla^{2} \mathrm{G}_{\alpha}(x)(u, u)\) as:
\[
\nabla^{2} \mathrm{G}_{\alpha}(x)(u, u)=\sum_{a, b \in\{1,2\}} \partial_{a b}^{2} \mathrm{G}_{\alpha}(x) u_{a} u_{b},
\]
and observe that, with the notation introduced in (2.10), (2.11), we have:
\[
\int_{\mathbb{R}^{2}} u_{a} u_{b} \mathrm{dQ}_{x}(u)=\mathrm{C}^{a b}=2\left[\mathrm{R}_{0}^{a b}-\mathrm{R}_{x}^{a b}\right],
\]
where R is the "autocorrelation" of p. Combining (3.25), (3.26) and (3.23), we may thus write:
\[
\text { MainLow }=\sum_{a, b \in\{1,2\}} \sum_{x \in \mathrm{~A}_{2}} \partial_{a b}^{2} \mathrm{G}_{\alpha}(x)\left[\mathrm{R}_{0}^{a b}-\mathrm{R}_{x}^{a b}\right] .
\]

Since \(\mathrm{G}_{\alpha}\) is a Schwartz function, so are its derivatives. Moreover the autocorrelation is bounded, so we may apply Poisson's summation formula, which gives, for each \(a, b \in\{1,2\}\) :
\[
\sum_{x \in \mathrm{~A}_{2}} \partial_{a b}^{2} \mathrm{G}_{\alpha}(x)\left[\mathrm{R}_{0}^{a b}-\mathrm{R}_{x}^{a b}\right]=\sum_{k \in \widehat{\mathrm{~A}}_{2}} \widehat{\partial_{a b}^{2} \mathrm{G}_{\alpha}}(k) \times \mathrm{R}_{0}^{a b}-\widehat{\partial_{a b}^{2} \mathrm{G}_{\alpha}} \star \widehat{\mathrm{R}}^{a b}(k)
\]
using the spectral measures \(\widehat{\mathrm{R}}^{a b}\) introduced in Section 2.6. An elementary computation shows that:
\[
\widehat{\partial_{a b}^{2} \mathrm{G}_{\alpha}}(k)=-4 \pi^{2} \widehat{\mathrm{G}_{\alpha}}(k) k_{a} k_{b}
\]
for all \(k\) and \(a, b \in\{1,2\}\). Since \(\widehat{\mathrm{R}}^{a b}\) is a measure on \(\Omega\), we can write the convolution \(\widehat{\partial_{a b}^{2} \mathrm{G}_{\alpha}} \star \widehat{\mathrm{R}}^{a b}\) as:
\[
\widehat{\partial_{a b}^{2} \mathrm{G}_{\alpha}} \star \widehat{\mathrm{R}}^{a b}(k)=-4 \pi^{2} \int_{\Omega} \widehat{\mathrm{G}_{\alpha}}(k+\omega)(k+\omega)_{a}(k+\omega)_{b} \mathrm{~d} \widehat{\mathrm{R}}^{a b}(\omega),
\]
and we obtain, after summing over \(a, b \in\{1,2\}\) and over \(k \in \widehat{\mathrm{~A}}_{2}\) :
\[
\text { MainLow }=4 \pi^{2} \sum_{k \in \widehat{A}_{2}} \sum_{a, b \in\{1,2\}}\left(\int_{\Omega} \widehat{\mathrm{G}_{\alpha}}(k+\omega)(k+\omega)_{a}(k+\omega)_{b} \mathrm{~d} \widehat{\mathrm{R}}^{a b}(\omega)-\mathrm{R}_{0}^{a b} \widehat{\mathrm{G}_{\alpha}}(k) k_{a} k_{b}\right) .
\]
We now combine the four coefficients \(\widehat{\mathrm{R}}^{a b}\) of the matrix-valued spectral measure \(\widehat{\mathrm{R}}\), introduce the trace measure \(\tau \widehat{\mathrm{R}}\) as in (2.13), and use the identity (2.14) to write
\[
\begin{aligned}
\sum_{k \in \widehat{A}_{2}} \sum_{a, b \in\{1,2\}} \int_{\Omega} \widehat{G_{\alpha}} & (k+\omega)(k+\omega)_{a}(k+\omega)_{b} \mathrm{~d} \widehat{\mathrm{R}}^{a b}(\omega) \\
& =\sum_{k \in \widehat{\mathrm{~A}_{2}}} \int_{\Omega} \widehat{\mathrm{G}_{\alpha}}(k+\omega)\left(\lambda_{1}(\omega)\left((k+\omega) \cdot v_{1}(\omega)\right)^{2}+\lambda_{2}(\omega)\left((k+\omega) \cdot v_{2}(\omega)\right)^{2}\right) \mathrm{d} \tau \widehat{\mathrm{R}}(\omega),
\end{aligned}
\]
where \(\lambda_{1}, \lambda_{2}\) are the \(\omega\)-dependent eigenvalues of the "trace derivative" \(\widehat{\mathrm{R}}^{\prime}(\omega)\), and \(v_{1}, v_{2}\) its eigenvectors, forming an orthonormal basis. On the other hand, using the fact that \(\mathrm{R}_{0}=\int_{\Omega} \mathrm{d} \widehat{\mathrm{R}}\) by (2.12), and applying (2.14) again, we can write:
\[
\begin{aligned}
\sum_{k \in \widehat{A}_{2}} \sum_{a, b \in\{1,2\}} \mathrm{R}_{0}^{a b} \widehat{\mathrm{G}_{\alpha}}(k) k_{a} k_{b}=\sum_{k \in \widehat{\mathrm{~A}}_{2}} & \sum_{a, b \in\{1,2\}} \int_{\Omega} \widehat{\mathrm{G}_{\alpha}}(k) k_{a} k_{b} \mathrm{~d} \widehat{\mathrm{R}}^{a b}(\omega) \\
& =\int_{\Omega} \sum_{k \in \widehat{\mathrm{~A}_{2}}} \widehat{\mathrm{G}_{\alpha}}(k)\left(\lambda_{1}(\omega)\left(k \cdot v_{1}(\omega)\right)^{2}+\lambda_{2}(\omega)\left(k \cdot v_{2}(\omega)\right)^{2}\right) \mathrm{d} \tau \widehat{\mathrm{R}}(\omega)
\end{aligned}
\]
Finally, recall that \(\widehat{\mathrm{G}_{\alpha}}(k)=\alpha^{-1} e^{-\frac{\pi}{\alpha}|k|^{2}}\) (see (2.1)) and introduce, as in (2.24), the function:
\[
\Psi_{\alpha, v}: \omega \mapsto \sum_{k \in \widehat{\mathrm{~A}}_{2}}|(k+\omega) \cdot v|^{2} e^{-\frac{\pi}{\alpha}|k+\omega|^{2}} .
\]
We obtain the following expression, where \(\lambda_{1}, \lambda_{2}, v_{1}, v_{2}\) are functions of \(\omega\) :
\[
\text { MainLow }=4 \pi^{2} \alpha^{-1}\left(\int_{\Omega}\left(\lambda_{1}\left(\Psi_{\alpha, v_{1}}(\omega)-\Psi_{\alpha, v_{1}}(0)\right)+\lambda_{2}\left(\Psi_{\alpha, v_{2}}(\omega)-\Psi_{\alpha, v_{2}}(0)\right)\right) \mathrm{d} \tau \widehat{\mathrm{R}}(\omega)\right) .
\]

Step 4: Coercivity of MainLow. By Proposition 2.12, we know that there exists \(\mathrm{c}>0\) such that, for all \(\alpha \in\left(0, \alpha_{\dagger}\right)\), for all choices of \(v\) such that \(|v|=1\), and all \(\omega \in \Omega\) :
\[
\Psi_{\alpha, v}(\omega)-\Psi_{\alpha, v}(0) \geq \mathrm{c}|\omega|^{2} e^{-\frac{\pi}{\alpha} r_{\star}^{2}} .
\]

We may thus write (recall that \(\lambda_{1}+\lambda_{2}=1\) almost everywhere, see Section 2.6):
\[
\int_{\Omega}\left(\lambda_{1}\left(\Psi_{\alpha, v_{1}}(\omega)-\Psi_{\alpha, v_{1}}(0)\right)+\lambda_{2}\left(\Psi_{\alpha, v_{2}}(\omega)-\Psi_{\alpha, v_{2}}(0)\right)\right) \mathrm{d} \tau \widehat{\mathrm{R}}(\omega) \geq \mathrm{c} e^{-\frac{\pi}{\alpha} r_{\star}^{2}} \operatorname{tr}\left(\int_{\Omega}|w|^{2} \mathrm{~d} \widehat{\mathrm{R}}(\omega)\right) .
\]
Inserting this into (3.27), and using our notation \(\mathrm{SM}(\mathbf{p})\) (see (3.2)), we obtain the following lower bound:
\[
\text { MainLow } \geq \mathrm{c} e^{-\frac{\pi}{\alpha} r_{*}^{2} \mathrm{SM}(\mathbf{p}),}
\]
where we discarded the \(\alpha^{-1}\) factor for simplicity (here \(\alpha \leq \alpha_{\dagger}\) ). For all \(x \in \mathrm{~A}_{2}\), using Lemma 2.6 we get:
\[
\int_{\mathbb{R}^{2}}|u|^{2} \mathrm{dQ}_{x}(u) \leq \mathrm{C}|x|^{2} \times \mathrm{SM}(\mathbf{p}) .
\]
Inserting (3.29) into the expression (3.24) of ErrorLow \(_{2}\), this yields:
\[
\operatorname{ErrorLow}_{2} \geq-\mathrm{C}\left(\|\mathbf{p}\| \sum_{x \in \mathrm{~A}_{2},|x| \leq R}|x|^{2}+\sum_{x \in \mathrm{~A}_{2},|x|>R}|x|^{4} e^{-\pi \alpha|x|^{2}}\right) \operatorname{SM}(\mathbf{p}) .
\]
In conclusion, we have obtained Low = MainLow + ErrorLow \(_{2}\), with MainLow as in (3.27), bounded below in terms of \(\mathrm{SM}(\mathbf{p})\), while ErrorLow \(_{2}\) is also bounded in terms of SM(p), see (3.28) and (3.30).

Next, we turn to the "high" layers, for which we use a simple, rough lower bound.
Step 5. A lower bound on the high layers. Intuitively, if \(R\) is large enough compared to \(\alpha\), the high layers \((|x|>R)\) should not play an important role due to the decaying Gaussian weight. We use a rough lower bound on their contributions:

Claim 3.8. We have
\[
\operatorname{High} \geq-\mathrm{C} \alpha\left(\sum_{x \in \mathrm{~A}_{2},|x|>R}|x|^{2} e^{-\frac{\pi \alpha}{2}|x|^{2}}\right) \times \operatorname{SM}(\mathbf{p}) .
\]
Proof. We return to the Taylor expansion used in (3.8), and to the expression (3.10) for \(\nabla^{2} \mathrm{G}_{\alpha}\), we discard the positive contribution in \(\nabla^{2} \mathrm{G}_{\alpha}(x+t u)(u, u)\) and write, for all \(t \in[0,1]\) (cf. the proof of (3.20)):
\[
\nabla^{2} \mathrm{G}_{\alpha}(x+t u)(u, u) \geq-2 \pi \alpha|u|^{2} e^{-\pi \alpha|x|^{2}+4 \pi \alpha|x|\|\mathbf{p}\|} .
\]
We thus have, using (3.29) in the second inequality:
\[
\begin{aligned}
\int_{\mathbb{R}^{2}}\left(\mathrm{G}_{\alpha}(x+u)-\mathrm{G}_{\alpha}(x)\right) \mathrm{dQ}_{x}(u) & \geq-\mathrm{C} \alpha\left(\int_{\mathbb{R}^{2}}|u|^{2} \mathrm{dQ}_{x}(u)\right) e^{-\pi \alpha|x|^{2}+4 \pi \alpha|x|\|\mathbf{p}\|} \\
& \geq-\mathrm{C} \alpha|x|^{2} e^{-\pi \alpha|x|^{2}+4 \pi \alpha|x|\|\mathbf{p}\|} \times \mathrm{SM}(\mathbf{p})
\end{aligned}
\]
We now use again the fact that \(e^{-\pi \alpha|x|^{2}+4 \pi \alpha|x|\|\mathbf{p}\|} \leq e^{-\frac{\pi \alpha}{2}|x|^{2}}\). Summing over \(|x|>R\) yields (3.31). \(\square\)

Step 6. Combining low and high layers In summary, we have obtained:
\[
\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}+\mathbf{p}\right)-\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}\right)=\text { Low }+ \text { High }, \quad \text { Low } \geq \text { MainLow }+ \text { ErrorLow }_{2},
\]
where MainLow, ErrorLow \({ }_{2}\) and High are all bounded in terms of SM(p), see (3.28), (3.30) and (3.31). In those last two bounds, there is a lattice sum over the "high layers" \(|x|>R\) :
\[
\sum_{x \in \mathrm{~A}_{2},|x|>R}|x|^{4} e^{-\pi \alpha|x|^{2}} \text { in (3.30) , } \quad \sum_{x \in \mathrm{~A}_{2},|x|>R} \alpha|x|^{2} e^{-\frac{\pi \alpha}{2}|x|^{2}} \text { in (3.31) . }
\]
For simplicity, we bound combine them into a common bound:
\[
\sum_{x \in \mathrm{~A}_{2},|x|>R}|x|^{4} e^{-\pi \alpha|x|^{2}}+\sum_{x \in \mathrm{~A}_{2},|x|>R} \alpha|x|^{2} e^{-\frac{\pi \alpha}{2}|x|^{2}} \leq \mathrm{C} \sum_{x \in \mathrm{~A}_{2},|x|>R}|x|^{4} e^{-\frac{\pi \alpha}{2}|x|^{2}} .
\]
(recall that \(\alpha \leq \alpha_{\dagger}\), and that \(|x|^{2} \leq \mathrm{C}|x|^{4}\) because even if \(R=0\), we have \(|x| \geq r_{\star}\) ). We then get:
\[
\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}+\mathbf{p}\right)-\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}\right) \geq \mathrm{c}\left(e^{-\frac{\pi}{\alpha} r_{\star}^{2}}-\mathrm{C}_{1}\|\mathbf{p}\| \sum_{x \in \mathrm{~A}_{2},|x| \leq R}|x|^{2}-\mathrm{C}_{1} \sum_{x \in \mathrm{~A}_{2},|x|>R}|x|^{4} e^{-\frac{\pi \alpha}{2}|x|^{2}}\right) \times \mathrm{SM}(\mathbf{p}),
\]
for some constant \(\mathrm{C}_{1}\) independent on \(\alpha \in\left(0, \alpha_{\dagger}\right)\). The positive term in the parenthesis comes from MainLow, see (3.28), and the two negative ones from the lower bounds on ErrorLow \({ }_{2}\) and High.

Step 7. Choosing \(R\). We now take \(R\) of the form \(\frac{M}{\alpha}\), with \(M\) "large". By comparing the lattice sum to a Gaussian integral, we see that there exists \(\mathrm{C}_{0}>0\) such that, for all \(\alpha \leq \alpha_{\dagger}\) and all \(R \geq \frac{\mathrm{C}_{0}}{\alpha}\) :
\[
\sum_{x \in \mathrm{~A}_{2},|x|>R}|x|^{4} e^{-\frac{\pi \alpha}{2}|x|^{2}} \leq \mathrm{C} R^{4} e^{-\frac{\pi \alpha}{2} R^{2}} .
\]
We thus see that, uniformly for \(M \geq \mathrm{C}_{0}\) and for \(\alpha \in\left(0, \alpha_{\dagger}\right)\) :
\[
\sum_{x \in \mathrm{~A}_{2},|x|>\frac{M}{\alpha}}|x|^{4} e^{-\frac{\pi \alpha}{2}|x|^{2}} \leq \mathrm{C} \alpha^{-4} M^{4} e^{-\frac{\pi M^{2}}{2 \alpha}} \leq \mathrm{C}^{\prime} M^{4} e^{-\frac{\pi M^{2}}{4 \alpha}} .
\]
Choosing \(M\) large enough, we can then ensure, for all \(\alpha \leq \alpha_{\dagger}\) :
\[
\mathrm{C}_{1} \sum_{x \in \mathrm{~A}_{2},|x|>\frac{M}{\alpha}}|x|^{4} e^{-\frac{\pi \alpha}{2}|x|^{2}} \leq \mathrm{C}_{1} \mathrm{C}^{\prime} M^{4} e^{-\frac{\pi M^{2}}{4 \alpha}} \leq \frac{1}{4} e^{-\frac{\pi}{\alpha} r_{\star}^{2}} .
\]
Moreover, we our choice \(R=\frac{M}{\alpha}\), we have the upper bound:
\[
\|\mathbf{p}\| \sum_{x \in \mathrm{~A}_{2},|x| \leq \frac{M}{\alpha}}|x|^{2} \leq \mathrm{C}^{\prime \prime}\|\mathbf{p}\| M^{4} \alpha^{-4} .
\]
Our condition \(\|\mathbf{p}\| \leq \mathrm{c} e^{-\frac{2 \pi}{\alpha} r_{\star}^{2}}\) with c small enough ensures that, for \(\alpha \in\left(0, \alpha_{\dagger}\right)\) :
\[
\mathbf{C}_{1}\|\mathbf{p}\| \sum_{x \in \mathbf{A}_{2},|x| \leq R}|x|^{2} \leq \mathrm{cC}_{1} \mathrm{C}^{\prime \prime} M^{4} \alpha^{-4} e^{-\frac{2 \pi}{\alpha} r_{\star}^{2}} \leq \frac{1}{4} e^{-\frac{\pi}{\alpha} r_{\star}^{2}} .
\]
Inserting the controls (3.33) and (3.34) into (3.32), we obtain (3.5)
We conclude the proof of Lemma 3.3 by proving (3.6). We now only assume that \(\|\mathbf{p}\|\) satisfies (1.3).
Step 8. Proof of (3.6) We choose \(R=0\), so there are only "high" layers, and we use (3.31), which gives:
\[
\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}+\mathbf{p}\right)-\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}\right) \geq-\mathrm{C} \alpha\left(\sum_{x \in \mathrm{~A}_{2}}|x|^{2} e^{-\frac{\pi \alpha}{2}|x|^{2}}\right) \times \mathrm{SM}(\mathbf{p}) .
\]
For \(\alpha \in\left(0, \alpha_{\dagger}\right)\), the sum is bounded by \(\mathrm{C} \alpha^{-2}\) (this can be seen e.g. by applying Poisson's summation formula, or by comparing to a Gaussian integral), which yields (3.6).

\subsection*{3.3. Local optimality for c.m.s.d. functions: proof of Theorem 2}

Let \(f\) be a c.m.s.d function and let \(\mathrm{W}_{f}\) be the associated measure on \([0,+\infty)\), such that
\[
f=\int_{0}^{+\infty} \Phi_{\alpha} \mathrm{dW}_{f}(\alpha)
\]
In this section, we find conditions on \(\mathrm{W}_{f}\) ensuring the existence of \(\varepsilon>0\) such that for all periodic perturbations p:
\[
\text { If }\|\mathbf{p}\| \leq \varepsilon \text { then } \mathrm{E}_{f}\left(\mathrm{~A}_{2}+\mathbf{p}\right) \geq \mathrm{E}_{f}\left(\mathrm{~A}_{2}\right) .
\]

Moreover, we observe that the choice of \(\varepsilon\) can be done uniformly on certain families of functions \(f\), as stated in Theorem 2. The starting point is to write:
\[
\mathrm{E}_{f}\left(\mathrm{~A}_{2}+\mathbf{p}\right)-\mathrm{E}_{f}\left(\mathrm{~A}_{2}\right)=\int_{0}^{+\infty}\left(\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}+\mathbf{p}\right)-\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}\right)\right) \mathrm{dW}_{f}(\alpha),
\]
which should be quickly justified: if \(f\) is a c.m.s.d function such that \(x \mapsto f(|x|)\) is integrable at infinity (otherwise \(\mathrm{E}_{f}\left(\mathrm{~A}_{2}\right)\) and \(\mathrm{E}_{f}\left(\mathrm{~A}_{2}+\mathbf{p}\right)\) are infinite, see Remark 1.1) then the lim inf's defining \(\mathrm{E}_{f}\left(\mathrm{~A}_{2}\right), \mathrm{E}_{f}\left(\mathrm{~A}_{2}+\mathbf{p}\right)\) in (1.1) are limits, and we simply write:
\[
\begin{aligned}
\mathrm{E}_{f}\left(\mathrm{~A}_{2}+\mathbf{p}\right)=\lim _{r \rightarrow \infty} \frac{1}{\left|\left(\mathrm{~A}_{2}+\mathbf{p}\right) \cap \mathrm{B}_{r}\right|} & \sum_{x, y \in\left(\mathrm{~A}_{2}+\mathbf{p}\right) \cap \mathrm{B}_{r}, x \neq y} \int_{0}^{+\infty} \Phi_{\alpha}(|x-y|) \mathrm{dW}_{f}(\alpha) \\
& =\int_{0}^{+\infty}\left(\lim _{r \rightarrow \infty} \frac{1}{\left|\left(\mathrm{~A}_{2}+\mathbf{p}\right) \cap \mathrm{B}_{r}\right|} \sum_{x, y \in\left(\mathrm{~A}_{2}+\mathbf{p}\right) \cap \mathrm{B}_{r}, x \neq y} \Phi_{\alpha}(|x-y|)\right) \mathrm{dW}_{f}(\alpha) .
\end{aligned}
\]

\section*{Step 1. Selecting \(\varepsilon\) for the large \(\alpha\) 's}

