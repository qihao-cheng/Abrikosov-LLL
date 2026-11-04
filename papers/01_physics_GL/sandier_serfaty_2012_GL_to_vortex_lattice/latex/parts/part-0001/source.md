\title{
From the Ginzburg-Landau Model to Vortex Lattice Problems
}

\author{
Etienne Sandier and Sylvia Serfaty
}

Second version, January 2012

\begin{abstract}
We introduce a "Coulombian renormalized energy" \(W\) which is a logarithmic type of interaction between points in the plane, computed by a "renormalization." We prove various of its properties, such as the existence of minimizers, and show in particular, using results from number theory, that among lattice configurations the triangular lattice is the unique minimizer. Its minimization in general remains open.

Our motivation is the study of minimizers of the two-dimensional Ginzburg-Landau energy with applied magnetic field, between the first and second critical fields \(H_{c_{1}}\) and \(H_{c_{2}}\). In that regime, minimizing configurations exhibit densely packed triangular vortex lattices, called Abrikosov lattices. We derive, in some asymptotic regime, \(W\) as a \(\Gamma\)-limit of the Ginzburg-Landau energy. More precisely we show that the vortices of minimizers of Ginzburg-Landau, blown-up at a suitable scale, converge to minimizers of \(W\), thus providing a first rigorous hint at the Abrikosov lattice. This is a next order effect compared to the mean-field type results we previously established.

The derivation of \(W\) uses energy methods: the framework of \(\Gamma\)-convergence, and an abstract scheme for obtaining lower bounds for "2-scale energies" via the ergodic theorem that we introduce.
\end{abstract}
keywords: Ginzburg-Landau, vortices, Abrikosov lattice, triangular lattice, renormalized energy, Gamma-convergence.
MSC classification: 35B25, 82D55, 35Q99, 35J20, 52C17.

\section*{1 Introduction}

In this paper, we are interested in deriving a "Coulombian renormalized energy" from the Ginzburg-Landau model of superconductivity. We will start by defining and presenting the renormalized energy in Section 1.1, then state some results about it in Section 1.2. In Section 1.3, we then present an abstract method for lower bounds for two-scale energies using ergodic theory. In Sections 1.5-1.10 we turn to the Ginzburg-Landau model, and give our main results about it as well as ingredients for the proof.

\subsection*{1.1 The Coulombian renormalized energy \(W\)}

The interaction energy \(W\) that we wish to define just below is a natural energy for the Coulombian interaction of charged particles in the plane screened by a uniform background: it could be called a "screened Coulombian renormalized energy". It can be seen in our context as the analogue for an infinite number of points in \(\mathbb{R}^{2}\) of the renormalized energy \(W\) introduced in Bethuel-Brezis-Hélein [BBH] for a finite number of points in a bounded domain, or of the

Kirchhof-Onsager function. We believe that this energy is quite ubiquitous in all problems that have an underlying Coulomb interaction: it already arises in the study of weighted Fekete sets and of the statistical mechanics of Coulomb gases and random matrices [SS6], as well as a limit in some parameter regime for the Ohta-Kawasaki model [GMS2]. In [SS7] we introduce a one-dimensional analogue (a renormalized logarithmic interaction for points on the line) which we also connect to one-dimensional Fekete sets as well as "log gases" and random matrices.

We will discuss more at the end of this subsection and in the next, but let us first give the precise definition.

In all the paper, \(B_{R}\) denotes the ball centered at 0 and of radius \(R\), and \(|\cdot|\) denotes the area of a set.

Definition 1.1. Let \(m\) be a positive number. Let \(j\) be a vector field in \(\mathbb{R}^{2}\). We say \(j\) belongs to the admissible class \(\mathcal{A}_{m}\) if
\[
\operatorname{curl} j=\nu-m, \quad \operatorname{div} j=0,
\]
where \(\nu\) has the form
\[
\nu=2 \pi \sum_{p \in \Lambda} \delta_{p} \quad \text { for some discrete set } \Lambda \subset \mathbb{R}^{2} \text {, }
\]
and
\[
\frac{\nu\left(B_{R}\right)}{\left|B_{R}\right|} \quad \text { is bounded by a constant independent of } R>1 \text {. }
\]

For any family of sets \(\left\{\mathbf{U}_{R}\right\}_{R>0}\) in \(\mathbb{R}^{2}\) we use the notation \(\chi_{\mathbf{U}_{R}}\) for positive cutoff functions satisfying, for some constant \(C\) independent of \(R\),
\[
\left|\nabla \chi_{\mathbf{U}_{R}}\right| \leq C, \quad \operatorname{Supp}\left(\chi_{\mathbf{U}_{R}}\right) \subset \mathbf{U}_{R}, \quad \chi_{\mathbf{U}_{R}}(x)=1 \text { if } d\left(x, \mathbf{U}_{R}{ }^{c}\right) \geq 1 .
\]
We will always implicitly assume that \(\left\{\mathbf{U}_{R}\right\}_{R>0}\) is an increasing family of bounded open sets, and we will use the following set of additional assumptions:
\begin{itemize}
\item[•]
\[
\left\{\mathbf{U}_{R}\right\} \text { is a Vitali family and } \lim _{R \rightarrow+\infty} \frac{\left|\left(\lambda+\mathbf{U}_{R}\right) \Delta \mathbf{U}_{R}\right|}{\left|\mathbf{U}_{R}\right|}=0 .
\]
for any \(\lambda \in \mathbb{R}^{2}\). Here, a Vitali family (see [Ri]) means that the intersection of the closures is \(\{0\}\), that \(R \mapsto\left|\mathbf{U}_{R}\right|\) is left continuous, and that \(\left|\mathbf{U}_{R}-\mathbf{U}_{R}\right| \leq C\left|\mathbf{U}_{R}\right|\) for some constant \(C>0\) independent of \(R\).
\item[-] There exists \(\theta<2\) such that for any \(R>0\)
\[
\mathbf{U}_{R}+B(0,1) \subset \mathbf{U}_{R+C}, \quad \mathbf{U}_{R+1} \subset \mathbf{U}_{R}+B(0, C), \quad\left|\mathbf{U}_{R+1} \backslash \mathbf{U}_{R}\right|=O\left(R^{\theta}\right) .
\]
\end{itemize}

Definition 1.2. The Coulombian renormalized energy \(W\) is defined, for \(j \in \mathcal{A}_{m}\), by
\[
W(j)=\limsup _{R \rightarrow \infty} \frac{W\left(j, \chi_{B_{R}}\right)}{\left|B_{R}\right|},
\]
where for any function \(\chi\) we denote
\[
W(j, \chi)=\lim _{\eta \rightarrow 0}\left(\frac{1}{2} \int_{\mathbb{R}^{2} \backslash \cup_{p \in \Lambda} B(p, \eta)} \chi|j|^{2}+\pi \log \eta \sum_{p \in \Lambda} \chi(p)\right) .
\]
We similarly define the renormalized energy relative to the family \(\left\{\mathbf{U}_{R}\right\}_{R>0}\) by
\[
W_{U}(j)=\limsup _{R \rightarrow \infty} \frac{W\left(j, \chi_{\mathbf{U}_{R}}\right)}{\left|\mathbf{U}_{R}\right|} .
\]

Let us make several remarks about the definition.
\begin{itemize}
\item[1.] We will see in Theorem 1 that the value of \(W\) does not depend on \(\left\{\chi_{B_{R}}\right\}_{R}\) as long as it satisfies (1.3). The corresponding statement holds for \(W_{U}\) under the assumptions (1.4)-(1.5).
\item[2.] Since in the neighborhood of \(p \in \Lambda\) we have curl \(j=2 \pi \delta_{p}-1\), div \(j=0\), we have near \(p\) the decomposition \(j(x)=\nabla^{\perp} \log |x-p|+f(x)\) where \(f\) is smooth, and it easily follows that the limit (1.7) exists. It also follows that \(j\) belongs to \(L_{\text {loc }}^{p}\) for any \(p<2\).
\item[3.] From (1.1) we have \(j=-\nabla^{\perp} H\) for some \(H\), and then
\[
-\Delta H=2 \pi \sum_{p \in \Lambda} \delta_{p}-m
\]
Then the energy in (1.7) can be seen as the (renormalized) interaction energy between the "charged particles" at \(p \in \Lambda\) and between them and a constant background \(-m\). We prefer to take \(j=-\nabla^{\perp} H\) as the unknown, though, because it is related to the superconducting current \(j_{\varepsilon}\).
\item[4.] We will see in Theorem 1 that the minimizers and the value of the minimum of \(W_{U}\) are independent of \(U\), provided (1.4) and (1.5) hold. However there are examples of admissible \(j\) 's (nonminimizers) for which \(W_{U}(j)\) depends on the family of shapes \(\left\{\mathbf{U}_{R}\right\}_{R>0}\) which is used.
\item[5.] Because the number of points is infinite, the interaction over large balls needs to be normalized by the volume and thus \(W\) does not feel compact perturbations of the configuration of points. Even though the interactions are long-range, this is not difficult to justify rigorously.
\item[6.] The cut-off function \(\chi_{R}\) cannot simply be replaced by the characteristic function of \(B_{R}\) because for every \(p \in \Lambda\)
\[
\lim _{\substack{R \rightarrow|p| \\ R<|p|}} W\left(j, \mathbf{1}_{B_{R}}\right)=+\infty, \quad \lim _{\substack{R \rightarrow|p| \\ R>|p|}} W\left(j, \mathbf{1}_{B_{R}}\right)=-\infty .
\]
\item[7.] It is easy to check that if \(j\) belongs to \(\mathcal{A}_{m}\) then \(j^{\prime}=\frac{1}{\sqrt{m}} j(\cdot / \sqrt{m})\) belongs to \(\mathcal{A}_{1}\) and
\[
W(j)=m\left(W\left(j^{\prime}\right)-\frac{1}{4} \log m\right) .
\]
so we may reduce to the study of \(W\) over \(\mathcal{A}_{1}\).
\end{itemize}

When the set of points \(\Lambda\) is periodic with respect to some lattice \(\mathbb{Z} \vec{u}+\mathbb{Z} \vec{v}\) then it can be viewed as a set of \(n\) points \(a_{1}, \cdots, a_{n}\) over the torus \(\mathbb{T}_{(\vec{u}, \vec{v})}=\mathbb{R}^{2} /(\mathbb{Z} \vec{u}+\mathbb{Z} \vec{v})\). There also exists a unique periodic (with same period) \(j_{\left\{a_{i}\right\}}\) with mean zero and satisfying (1.1) for some \(m\) which from (1.1) and the periodicity of \(j_{\left\{a_{i}\right\}}\) must be equal to \(2 \pi n\) divided by the surface of the periodicity cell. Moreover \(j_{\left\{a_{i}\right\}}\) minimizes \(W\) among \((\vec{u}, \vec{v})\)-periodic solutions of (1.1) (see Proposition 3.1). The computation of \(W\) in this setting where both \(\Lambda\) and \(j\) are periodic is quite simpler (the need for the limit \(R \rightarrow \infty\) and the cutoff function disappear). By the scaling formula (1.9), we may reduce to working in \(\mathcal{A}_{n}\) in a situation where the volume of the torus is \(2 \pi\). Then we will see in Section 3.1 the following

Lemma 1.3. With the above notation, we have
\[
W\left(j_{\left\{a_{i}\right\}}\right)=\frac{1}{2} \sum_{i \neq j} G\left(a_{i}-a_{j}\right)+n c_{(\vec{u}, \vec{v})}
\]
where \(c_{(\vec{u}, \vec{v})}\) is a constant depending only on \((\vec{u}, \vec{v})\) and \(G\) is the Green function of the torus with respect to its volume form, i.e. the solution to
\[
-\Delta G(x)=2 \pi \delta_{0}-1 \quad \text { in } \quad \mathbb{T}_{(\vec{u}, \vec{v})} .
\]
Moreover, \(j_{\left\{a_{i}\right\}}\) is the minimizer of \(W(j)\) among all \(\mathbb{T}_{(\vec{u}, \vec{v})}\)-periodic \(j\) 's satisfying (1.1).
Remark 1.4. The Green function of the torus admits an explicit Fourier series expansion, through this we can obtain a more explicit formula for the right-hand side of (1.10):
\[
W\left(j_{\left\{a_{i}\right\}}\right)=\frac{1}{2} \sum_{i \neq j} \sum_{p \in(\mathbb{Z} \vec{u}+\mathbb{Z} \vec{v})^{*} \backslash\{0\}} \frac{e^{2 i \pi p \cdot\left(a_{i}-a_{j}\right)}}{4 \pi^{2}|p|^{2}}+\frac{n}{2} \lim _{x \rightarrow 0}\left(\sum_{p \in(\mathbb{Z} \vec{u}+\mathbb{Z} \vec{v})^{*} \backslash\{0\}} \frac{e^{2 i \pi p \cdot x}}{4 \pi^{2}|p|^{2}}+\log |x|\right)
\]
where * refers to the dual of a lattice.
The function \(\sum_{i \neq j} G\left(a_{i}-a_{j}\right)\) is the sum of pairwise Coulombian interactions between particles on a torus. It arises for example in number theory (Arakelov theory), see La2] p. 150, where a result attributed to Elkies is stated: \(\sum_{i \neq j} G\left(a_{i}-a_{j}\right) \geq-\frac{n}{4} \log n+O(n)\) (on any Riemann surface of genus \(\geq 1\) ). Note that we can retrieve this estimate in the case of the torus by using the fact that \(\min _{\mathcal{A}_{1}} W\) is finite and formula (1.12) with \(m=n\).

So conversely, another way of looking at our energy \(W\) is that it provides a way of computing an analogue of \(\sum_{i \neq j} G\left(a_{i}-a_{j}\right)\) in an infinite-size domain.

\subsection*{1.2 Results and conjecture on the renormalized energy}

The following theorem summarizes the basic results about the minimization of \(W\). Note that by the scaling relation (1.9) we may reduce to the case of \(\mathcal{A}_{1}\), and we have
\[
\min _{\mathcal{A}_{m}} W=m\left(\min _{\mathcal{A}_{1}} W-\frac{1}{4} \log m\right) .
\]

Theorem 1. Let \(W\) be as in Definition 1.2.
\begin{itemize}
\item[1.] Let \(\left\{\mathbf{U}_{R}\right\}_{R>0}\) be a family of sets satisfying (1.4)-(1.5), then for any \(j \in \mathcal{A}_{1}\), the value of \(W_{U}(j)\) is independent of the choice of \(\chi_{\mathbf{U}_{R}}\) in its definition as long as it satisfies (1.3).
\end{itemize}
\begin{itemize}
\item[2.] \(W\) is Borel measurable on \(L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right), p<2\).
\item[3.] \(\min _{\mathcal{A}_{1}} W_{U}\) is achieved and finite, and it is independent of the choice of \(U\), as long as \(\left\{\mathbf{U}_{R}\right\}\) satisfies (1.4) -(1.5).
\item[4.] There exists a minimizing sequence \(\left\{j_{n}\right\}_{n \in \mathbb{N}}\) for \(\min _{\mathcal{A}_{1}} W\) consisting of vector-fields which are periodic (with respect to a square lattice of sidelength \(\sqrt{2 \pi n}\) ).
\end{itemize}

The question of identifying the minimum and minimizers of \(W\) seems very difficult. In fact it is natural to expect that the triangular lattice (of appropriate volume) minimizes \(W\) over any \(\mathcal{A}_{m}\), we will come back to this below. We show here a weaker but nontrivial result: the triangular lattice is the unique minimizer among lattice configurations.

When the set of points \(\Lambda\) itself is a lattice, i.e. of the form \(\mathbb{Z} \vec{u} \oplus \mathbb{Z} \vec{v}\), denoting by \(j_{\Lambda}\) the \(j\) which is as in Lemma 1.3, that lemma shows that \(W\left(j_{\Lambda}\right)\) is equal to \(c_{(\vec{u}, \vec{v})}\) and only depends on the lattice \(\Lambda\). We will denote it in this case by \(W(\Lambda)\). For the sake of generality, we state the result for any volume normalization:

Theorem 2. Let \(\mathcal{L}=\left\{\Lambda \mid \Lambda\right.\) is a lattice and \(\left.j_{\Lambda} \in \mathcal{A}_{m}\right\}\). Then the minimum of \(\Lambda \mapsto W(\Lambda)\) over \(\mathcal{L}\) is achieved uniquely, modulo rotation, by the triangular lattice
\[
\Lambda_{m}=\sqrt{\frac{4 \pi}{m \sqrt{3}}}\left((1,0) \mathbb{Z} \oplus\left(\frac{1}{2}, \frac{\sqrt{3}}{2}\right) \mathbb{Z}\right) .
\]

The normalizing factor ensures that the periodicity cell has area \(2 \pi / m\), or equivalently that \(\Lambda_{m} \in \mathcal{A}_{m}\).

Remark 1.5. The value of \(W\) for the triangular lattice with \(m=1\) estimated numerically from formula (3.6) or (3.10) is \(\simeq-0.2011\). For the square lattice it is \(\simeq-0.1958\).

Theorem 2 is proven by expressing \(j_{\Lambda}\) using Fourier series. Then minimizing \(W\) over \(\mathcal{L}\) is a limit case of minimizing the Epstein \(\zeta\) function
\[
\Lambda \mapsto \sum_{p \in \Lambda \backslash\{0\}} \frac{1}{|p|^{2+x}}
\]
over \(\mathcal{L}\) when \(x \rightarrow 0\). This question was answered by Cassels, Rankin, Ennola, Diananda, [Cas, Ran, En1, En2, Di]. In a later self-contained paper [Mont], Montgomery shows that the \(\zeta\)-function is actually the Mellin transform of another classical function from number theory: the Theta function
\[
\theta_{\Lambda}(\alpha)=\sum_{p \in \Lambda} e^{-\pi \alpha|p|^{2}} .
\]
He then deduces the minimality of the \(\zeta\) function at the triangular lattice from the corresponding result for the \(\theta\) function (we will give more details in Section 3).

The main open question is naturally to show that the triangular lattice is a minimizer among all configurations:

Conjecture 1. The lattice \(\Lambda_{m}\) being defined as in Theorem 2, we have \(W\left(\Lambda_{m}\right)=\min _{\mathcal{A}_{m}} W\).

Note that a minimizer of \(W\) cannot be unique since compact perturbations do not affect the value of \(W\), as seen in the fifth remark in Section 1.1. However, it could be that the triangular lattice is the only minimizer which is also a local minimizer in the following sense: if \(\Lambda^{\prime}\) is any set of points differing from \(\Lambda\) by a finite number of points, and \(j_{\Lambda^{\prime}}\) a corresponding perturbation of \(j_{\Lambda}\), then
\[
\lim _{R \rightarrow \infty} W\left(j_{\Lambda^{\prime}}, \chi_{B_{R}}\right)-W\left(j_{\Lambda}, \chi_{B_{R}}\right) \geq 0 .
\]
(Note that here we do not normalize by \(\left|B_{R}\right|\).)
A first motivation for this conjecture comes from the physics: in the experiments on superconductors, triangular lattices of vortices, called Abrikosov lattices, are observed, as predicted by the physicist Abrikosov from Ginzburg-Landau theory. But we shall prove here, cf. Theorem 4, that vortices of minimizers of the Ginzburg-Landau energy functional (or rather, their associated "currents") converge in some asymptotic limit to minimizers of \(W\), so if one believes experiments show ground states, then it can be expected that the triangular lattice corresponds to a minimizer of \(W\). Another motivation for this conjecture is that, returning to the expression (1.6)-(1.7), \(W\) can be seen as a renormalized way of computing \(\left\|2 \pi \sum_{p} \delta_{p}-1\right\|_{H^{-1}}\), thus minimizing \(W\) over \(\mathcal{A}_{1}\) is heuristically like trying to minimize \(\left\|2 \pi \sum_{p} \delta_{p}-1\right\|_{H^{-1}}\) over points in the plane, or trying to allocate points in the plane in the most uniform manner. By analogy with packing problems and other crystallisation problems, it seems natural, although far out of reach, that this could be accomplished by the triangular lattice. Positive answers are found in [Rad] for packing problems, [Th] for some very short-range pairwise interaction potential, and one also finds the same conjecture and some supporting arguments in [CK] Section 9, for a certain (but different) class of interaction potentials. But we note however again that here the interaction between the points is logarithmic hence long range, in contrast with these known results. Finally, in dimension 1, the situation is much easier, since we can prove in [SS7] that the minimum of the one-dimensional analogue of \(W\) is indeed achieved by the perfect lattice \(\mathbb{Z}\) (suitably rescaled).

We have seen in Theorem 1 that \(W\) has a minimizer which is a limit of periodic configurations with large period. This will be used crucially for the energy upper bound on Ginzburg-Landau in Section 7. It also connects the question of minimizing \(W\) in all generality to the simpler one of minimizing it in the periodic setting. By the formula (1.10) the problem in the periodic setting reduces to minimizing \(\sum_{i \neq j} G\left(a_{i}-a_{j}\right)\) or (1.11) over the torus. The points that achieve such minima (on all types of surfaces) are called Fekete points (or weighted Fekete sets) and are important in potential theory, random matrices, approximation, see [ST]. Their average distribution is well-known (see [ST]), in our setting it is uniform, but their precise location is more delicate to study (in [SS6] we make progress in that direction and connect them to \(W\) ). As already mentioned in the last remark of the previous subsection, estimates on the minimum value of \(W\) in this setting are also used in number theory.

The energy \(W\) also bears some ressemblance with a nonlocal interaction energy related to diblock copolymers, sometimes called "Ohta-Kawasaki model" and studied in particular in a recent paper of Alberti, Choksi and Otto [ACO], see also [Mu, GMS1] (and previous references therein): there, one also has a logarithmic interaction, but the Dirac masses are replaced by nonsingular charges, and so no renormalization is needed. More precisely the interaction energy is \(\|u-m\|_{H^{-1}}\) where \(m\) is a fixed constant in [-1, 1] and \(u\) takes values in \(\{-1,1\}\), whose \(B V\) norm is also penalized. There, triangular lattice configurations are also observed, it can even be shown [GMS2] that the energy \(W\) can be derived as a limit in the
regime where \(m \rightarrow 1\) (in this regime, the problem becomes singular again). Also, the analogue result to our Theorem 2 is proven for that model in [CO] using also modular functions. In [ACO] it is proven that for all \(m \in[-1,1]\) the energy for minimizers is uniformly distributed. Our study of \(W\) in Section 4 is similar in spirit. Note that results of equidistribution of energy analogous to [ACO] could also most likely be proven with our method.

\subsection*{1.3 Lower bounds for two-scale energies via the ergodic theorem}

In this subsection we present an abstract framework for proving lower bounds on energies which contain two scales (one much smaller than the other). This framework will then be crucially used in this paper, both for proving the results of \(W\) in Theorem 1 and for obtaining the lower bounds for Ginzburg-Landau in Theorem 4 and 5. We believe it is of independent interest as well.

The question is to deduce from a \(\Gamma\)-convergence (in the sense of De Giorgi) result at a certain scale a statement at a larger scale. The framework can thus be seen as a type of \(\Gamma\) -convergence result for 2-scale energies. The lower bound is expressed in terms of a probability measure, which can be seen as a Young measure on profiles (i.e. limits of the configuration functions viewed in the small scale). Following the suggestion of Varadhan, this is achieved by using Wiener's multiparameter ergodic theorem, as stated in Becker [Be]. Alberti and Müller introduced in [AM] a different framework for a somewhat similar goal, with a similar notion of Young measure, that they called "Young measures on micropatterns". In contrast with Young measures, these measures (just like ours) are not a probability measure on values taken by the functions, but rather probability measures on the whole limiting profile. The spirit of both frameworks is the same, however Alberti and Müller's method did not use the ergodic theorem. It was also a bit more general since it dealt with problems that are not homogeneous at the larger scale but admit slowly varying parameters (however we generalize to such dependence in forthcoming work), and it adressed the \(\Gamma\)-limsup aspect as well. Our method is more rudimentary, but maybe also more flexible. In forthcoming work, we refine it and include a version with dependence on the "slow (larger scale) variable" in [SS6], as well as an application to random homogenization in [BSS].

Let \(X\) denote a Polish metric space (for reference see [Du]). When we speak of measurable functions on \(X\) we will always mean Borel-measurable. We assume that there exists an \(n\) -parameter group of transformations \(\theta_{\lambda}\) acting continuously on \(X\). More precisely we require that
\begin{itemize}
\item[-] For all \(u \in X\) and \(\lambda, \mu \in \mathbb{R}^{n}, \theta_{\lambda}\left(\theta_{\mu} u\right)=\theta_{\lambda+\mu} u, \theta_{0} u=u\).
\item[-] The map \((\lambda, u) \mapsto \theta_{\lambda} u\) is measurable on \(\mathbb{R}^{n} \times X\).
\item[-] The map \((\lambda, u) \mapsto \theta_{\lambda} u\) is continuous with respect to each variable (hence measurable with respect to both).
\end{itemize}
Typically we think of \(X\) as a space of functions defined on \(\mathbb{R}^{n}\) and \(\theta\) as the action of translations, i.e. \(\theta_{\lambda} u(x)=u(x+\lambda)\).

We also consider a family \(\left\{\omega_{\varepsilon}\right\}_{\varepsilon}\) of domains of \(\mathbb{R}^{n}\) such that for any \(R>0\) and letting \(\omega_{\varepsilon, R}=\left\{x \in \omega_{\varepsilon} \mid \operatorname{dist}\left(x, \partial \omega_{\varepsilon}\right)>R\right\}\), we have
\[
\left|\omega_{\varepsilon}\right| \sim\left|\omega_{\varepsilon, R}\right| \text { as } \varepsilon \rightarrow 0 .
\]

In particular the diameter of \(\omega_{\varepsilon}\) tends to \(+\infty\) as \(\varepsilon \rightarrow 0\).
Finally we let \(\left\{f_{\varepsilon}\right\}_{\varepsilon}\) and \(f\) be measurable nonnegative functions on \(X\), and assume that for any family \(\left\{u_{\varepsilon}\right\}_{\varepsilon}\) such that
\[
\forall R>0, \quad \limsup _{\varepsilon \rightarrow 0} \int_{B_{R}} f_{\varepsilon}\left(\theta_{\lambda} u_{\varepsilon}\right) d \lambda<+\infty
\]
the following holds:
\begin{itemize}
\item[1.] (Coercivity) \(\left\{u_{\varepsilon}\right\}_{\varepsilon}\) admits a convergent subsequence.
\item[2.] ( \(\Gamma\)-liminf) If \(\left\{u_{\varepsilon}\right\}_{\varepsilon}\) is a convergent subsequence (not relabeled) and \(u\) is its limit, then
\[
\liminf _{\varepsilon \rightarrow 0} f_{\varepsilon}\left(u_{\varepsilon}\right) \geq f(u) .
\]
\end{itemize}

The abstract result is
Theorem 3. Let \(\left\{\theta_{\lambda}\right\}_{\lambda},\left\{\omega_{\varepsilon}\right\}_{\varepsilon}\) and \(\left\{f_{\varepsilon}\right\}_{\varepsilon}, f\) be as above. Let \(\left\{\mathbf{U}_{R}\right\}_{R>0}\) be a family satisfying (1.4). Let
\[
F_{\varepsilon}(u)=\int_{\omega_{\varepsilon}} f_{\varepsilon}\left(\theta_{\lambda} u\right) d \lambda .
\]
Assume that \(\left\{F_{\varepsilon}\left(u_{\varepsilon}\right)\right\}_{\varepsilon}\) is bounded. Let \(P_{\varepsilon}\) be the image of the normalized Lebesgue measure on \(\omega_{\varepsilon}\) under the map \(\lambda \mapsto \theta_{\lambda} u_{\varepsilon}\). Then \(P_{\varepsilon}\) converges along a subsequence to a Borel probability measure \(P\) on \(X\) invariant under the action \(\theta\) and such that
\[
\liminf _{\varepsilon \rightarrow 0} F_{\varepsilon}\left(u_{\varepsilon}\right) \geq \int f(u) d P(u)
\]
Moreover, for any family \(\left\{\mathbf{U}_{R}\right\}_{R>0}\) satisfying (1.4), we have
\[
\int f(u) d P(u)=\int f^{*}(u) d P(u)
\]
with \(f^{*}\) given by
\[
f^{*}(u):=\lim _{R \rightarrow+\infty} \int_{\mathbf{U}_{R}} f\left(\theta_{\lambda} u\right) d \lambda .
\]
In particular, the right-hand side of (1.19) is independent of the choice of \(\left\{\mathbf{U}_{R}\right\}_{R>0}\).
Remark 1.6. The result (1.19) is simply the ergodic theorem in multiparameter form. Part of the result is that the limit in (1.19) exists for \(P\)-almost every \(u\).

The probability measure \(P\) is the "Young measure" on limiting profiles we were referring to before, indeed it encodes the limit of all translates of \(u_{\varepsilon}\). Note that \(P_{\varepsilon} \rightarrow P\) implies that \(P\) almost every \(u\) is of the form \(\lim _{\varepsilon \rightarrow 0} \theta_{\lambda_{\varepsilon}} u_{\varepsilon}\). The limit defining \(f^{*}\) can be viewed as a "cell problem", using the terminology of homogenization, providing the limiting small scale functional.

To illustrate this result, we shall give two examples, in order of increasing generality, both models for what we will use here.

Example 1. Consider \(X=\mathcal{M}\left(\mathbb{R}^{n}\right)\) the set of positive bounded measures on \(\mathbb{R}^{n}\), and \(\theta_{\lambda}\) the action of translations of \(\mathbb{R}^{n}\). Let \(\chi\) be a given nonnegative smooth function with support in the unit ball of \(\mathbb{R}^{n}\), and define \(f_{\varepsilon}(\mu)=f(\mu)=\int_{\mathbb{R}^{n}} \chi d \mu\). Then one can check that \(F_{\varepsilon}\), as defined in (1.17), is
\[
F_{\varepsilon}(\mu)=\frac{1}{\left|\omega_{\varepsilon}\right|} \int_{\mathbb{R}^{n}} \chi * \mathbf{1}_{\omega_{\varepsilon}} d \mu
\]
The result of the theorem (choosing balls for example) is the the assertion that
\[
\liminf _{\varepsilon \rightarrow 0} F_{\varepsilon}\left(\mu_{\varepsilon}\right) \geq \int f(\mu) d P(\mu)=\mathbb{E}^{P}\left(\lim _{R \rightarrow+\infty} \int \chi * \mathbf{1}_{B_{R}} d \mu\right) .
\]
The probability \(P\) gives a measure over all limiting profiles of \(\mu_{\varepsilon}\) (depending on the centering point), and the result says that the quantity we are computing, here the average of \(\mu_{\varepsilon}\) over the large sets \(\omega_{\varepsilon}\), can be bounded below by an average, this time over \(P\), of a similar quantity for the limiting profiles. This implies in particular that there is a \(\mu_{0}\) in the support of \(P\), hence of the form \(\lim _{\varepsilon \rightarrow 0} \mu_{\varepsilon}\left(\lambda_{\varepsilon}+\cdot\right)\) such that
\[
\liminf _{\varepsilon \rightarrow 0} \frac{1}{\left|\omega_{\varepsilon}\right|} \int_{\mathbb{R}^{n}} \chi * \mathbf{1}_{\omega_{\varepsilon}} d \mu_{\varepsilon} \geq \lim _{R \rightarrow+\infty} \int \chi * \mathbf{1}_{B_{R}} d \mu_{0} .
\]
In other words we can find a good centering sequence \(\lambda_{\varepsilon}\) such that the average of \(\mu_{\varepsilon}\) over the large sets \(\omega_{\varepsilon}\) can be bounded from below by the average over large balls of the limit after centering, \(\mu_{0}\). The averages over \(\omega_{\varepsilon}\) or \(B_{R}\), and the average with respect to \(P\) are not of the same nature (in standard ergodic settings, the first ones are usually time averages, while the latter is a space average).

Example 2. Let us assume we want to bound from below an energy which is the average over large (as \(\varepsilon \rightarrow 0\) ) domains \(\omega_{\varepsilon}\) of some nonnegative energy density \(e_{\varepsilon}(u)\), defined on a space of functions \(X\) (functions over \(\mathbb{R}^{n}\) ), \(f_{\omega_{\varepsilon}} e_{\varepsilon}(u(x)) d x\), and we know the \(\Gamma\)-liminf behavior of \(e_{\varepsilon}(u)\) on small (i.e. here, bounded) scales, say we know how to prove that \(\liminf _{\varepsilon \rightarrow 0} \int_{B_{R}} e_{\varepsilon}(u) d x \geq\) \(\int_{B_{R}} e(u) d x\). We cannot always directly apply such a knowledge to obtain a lower bound on the average over large domains, this may be due to a loss of boundary information, or due to the difficulty to reverse limits \(R \rightarrow \infty\) and \(\varepsilon \rightarrow 0\). (These are two obstructions that we encounter specifically both for Ginzburg-Landau and \(W\), as illustrated by the 6th remark in Section 1.1) What we can do is let \(\chi\) be a smooth cutoff function as above, and define the functions \(f_{\varepsilon}\) by
\[
f_{\varepsilon}(u)=\int e_{\varepsilon}(u(x)) \chi(x) d x
\]
that is \(f_{\varepsilon}\) can be seen as the small scale local functional. Since we know the \(\Gamma\)-liminf behavior of the energy density \(e_{\varepsilon}\) on small scales, let us assume we can prove that (1.16) holds for some function(al) \(f\), a function on \(u\) (we may expect that \(f\) will also be of the form \(\int e(u(x)) \chi(x) d x\).)

Defining \(F_{\varepsilon}\) as in (1.17) and using Fubini's theorem, we see that
\[
F_{\varepsilon}(u)=\int_{\omega_{\varepsilon}} \int_{\mathbb{R}^{n}} e_{\varepsilon}(u(x+y)) \chi(x) d x d y=\frac{1}{\left|\omega_{\varepsilon}\right|} \int_{z \in \omega_{\varepsilon}-x} \int_{x} e_{\varepsilon}(u(z)) \chi(x) d x d z .
\]
Since \(\chi\) is supported in \(B_{1}, \int \chi=1\), and \(\omega_{\varepsilon}\) satisfies (1.14), we check that
\[
F_{\varepsilon}(u) \sim_{\varepsilon \rightarrow 0} \int_{\omega_{\varepsilon}} e_{\varepsilon}(u(y) d y
\]
hence \(F_{\varepsilon}\) is asymptotically equal to the average we wanted to bound from below. We may thus apply the theorem and it yields a lower bound for the desired quantity:
\[
\liminf _{\varepsilon \rightarrow 0} F_{\varepsilon}\left(u_{\varepsilon}\right) \geq \int f^{*}(u) d P(u)
\]
with
\[
f^{*}(u)=\lim _{R \rightarrow \infty} f_{B_{R}} f(u(x+\cdot)) d x
\]
The "cell-function" \(f^{*}\) is simply an average over large balls of the local \(\Gamma\)-liminf \(f\). If typically \(f\) is of the form \(\int e(u(x)) \chi(x) d x\) then we can compute by Fubini that
\[
f^{*}(u)=\lim _{R \rightarrow \infty} \frac{1}{\left|B_{R}\right|} \int e(u(x))\left(\chi * \mathbf{1}_{B_{R}}\right)(x) d x
\]

\subsection*{1.4 The Ginzburg-Landau model}

Our original motivation in this article is to analyze the behaviour of minimizers of the Ginzburg-Landau energy, given by
\[
G_{\varepsilon}(u, A)=\frac{1}{2} \int_{\Omega}\left|\nabla_{A} u\right|^{2}+\left|\operatorname{curl} A-h_{\mathrm{ex}}\right|^{2}+\frac{\left(1-|u|^{2}\right)^{2}}{2 \varepsilon^{2}} .
\]
This is a celebrated model in physics, introduced by Ginzburg and Landau in the 1950's as a model for superconductivity. Here \(\Omega\) is a two dimensional bounded and simply connected domain, \(u\) is a complex-valued function, "order parameter" in physics, describing the local state of the superconductor, \(A: \Omega \mapsto \mathbb{R}^{2}\) is the vector potential of the magnetic field \(h=\) \(\operatorname{curl} A=\nabla \times A\), and \(\nabla_{A}\) denotes the operator \(\nabla-i A\). Finally the parameter \(h_{\mathrm{ex}}\) denotes the intensity of the applied magnetic field and \(\varepsilon\) is a constant corresponding to a characteristic lengthscale (of the material). It is the inverse of \(\kappa\), the Ginzburg-Landau parameter in physics. We are interested in the \(\varepsilon \rightarrow 0\) asymptotics. The quantity \(|u|^{2}\) measures the local density of superconducting electron pairs \((|u| \leq 1)\). The material is in the superconducting phase wherever \(|u| \simeq 1\) and in the normal phase where \(|u| \simeq 0\). We focus our attention on the zeroes of \(u\) with nonzero topological degree (recall that \(u\) is complex-valued), also known as the vortices of \(u\). Here the typical lengthscale of the set where \(|u|\) is small, hence of the vortex "cores", is \(\varepsilon\).

The Euler-Lagrange equations associated to this energy with natural boundary conditions are the Ginzburg-Landau equations
\[
\begin{cases}-\left(\nabla_{A}\right)^{2} u=\frac{u}{\varepsilon^{2}}\left(1-|u|^{2}\right) & \text { in } \Omega \\ -\nabla^{\perp} h=\left(i u, \nabla_{A} u\right) & \text { in } \Omega \\ h=h_{\mathrm{ex}} & \text { on } \partial \Omega \\ \nu \cdot \nabla_{A} u=0 & \text { on } \partial \Omega .\end{cases}
\]
where \(\nabla^{\perp}\) denotes the operator \(\left(-\partial_{2}, \partial_{1}\right), \nu\) the outer unit normal to \(\partial \Omega\) and \((\cdot, \cdot)\) the canonical scalar product in \(\mathbb{C}\) obtained by identifying \(\mathbb{C}\) with \(\mathbb{R}^{2}\).

This model is also famous as the simplest "Abelian gauge theory". Indeed it admits the \(\mathbb{U}(1)\) gauge-invariance : the energy (1.22), the equation (1.23), and all the physical quantities are invariant under the transformation
\[
\left\{\begin{array}{l}
u \rightarrow u e^{i \Phi} \\
A \rightarrow A+\nabla \Phi .
\end{array}\right.
\]

For a more detailed mathematical presentation of the functional, one may refer to [SS4] and the references therein.

\subsection*{1.5 Physical behaviour: critical fields and vortex lattices}

Here and in all the paper \(a \ll b\) means \(\lim a / b=0\).
For \(\varepsilon\) small, the minimizers of (1.22) depend on the intensity \(h_{\mathrm{ex}}\) of the applied field as follows.
\begin{itemize}
\item[-] If \(h_{\mathrm{ex}}\) is below a critical value called the first critical field and denoted by \(H_{c_{1}}\), the superconductor is in the so-called Meissner state characterized by the expulsion of the magnetic field and the fact that \(|u| \simeq 1\) everywhere. Vortices are absent in this phase.
\item[-] If \(h_{\mathrm{ex}}\) is above \(H_{c_{1}}\), which is equivalent to \(\lambda_{\Omega}|\log \varepsilon|\) as \(\varepsilon \rightarrow 0\), then energy minimizers have one vortex, then two,... The number of vortices increases with \(h_{\mathrm{ex}}\), so as to become equal to leading order to \(h_{\mathrm{ex}} / 2 \pi\) for fields much larger than \(|\log \varepsilon|\) (see [SS4]). In this case, according to the picture we owe to A. Abrikosov and dating back to the late 1950's, vortices repell each other and organize themselves in triangular lattices named Abrikosov lattices. The theoretical predictions of Abrikosov have received ample experimental confirmation and there are numerous and striking observations of the lattices.
\item[-] If \(h_{\mathrm{ex}}\) increases beyond a second critical value \(H_{c_{2}}=1 / \varepsilon^{2}\), another phase transition occurs where superconductivity disappears from the material, except for a boundary layer. Even this boundary layer completely disappears when \(h_{\mathrm{ex}}\) is above a third critical field \(H_{c_{3}}\).
\end{itemize}

Since the works of Ginzburg, Landau and Abrikosov, this model has been largely studied in the physics literature. We refer to the classic monographs and textbooks by De Gennes [DeG], Saint-James Sarma - Thomas [SST], Tinkham [Ti].

The above picture describes the phenomenology of the model for small values of \(\varepsilon\) (or high values of \(\kappa\) ) in a casual way, but by now many rigorous mathematical results support this picture. Except for the third critical field however, whose existence was proven in a strong sense by Fournais and Helffer [FH1, FH2], mathematical results really prove the existence of intervals where the transition between the different types of behaviour occur, rather than critical values, with estimates on these intervals as \(\varepsilon \rightarrow 0\).

Our goal is the study and description of the vortices in the whole range \(H_{c_{1}}<h_{\mathrm{ex}} \ll H_{c_{2}}\), where minimizers of the Ginzburg-Landau energy have a large number of vortices, expected to form Abrikosov lattices.

\subsection*{1.6 Connection to earlier mathematical works}

There is an abundant mathematical literature related to the study of (1.22) and to the justification of the physics picture above. A relatively extensive bibliography is given in [SS4], Chap. 14.

The techniques most relevant to us for the description of vortices originate in the pioneering book of Bethuel-Brezis-Hélein [BBH] and have been further expanded by several authors including in particular Jerrard, Soner [Je, JS], ourselves, etc... For a more detailed description of these techniques we refer to [SS4]. In that book we describe how these techniques allow to derive the asymptotic values of the critical field \(H_{c_{1}}\) as \(\varepsilon \rightarrow 0\) as well as the mean-field description of minimizers and their vortices in the regimes \(h_{\mathrm{ex}} \ll H_{c_{2}}\).

In order to describe the vortices of minimizers, one introduces the vorticity associated to a configuration \((u, A)\), defined by
\[
\mu(u, A)=\operatorname{curl} j(u, A)+\operatorname{curl} A, \quad \text { where } j(u, A):=\left(i u, \nabla_{A} u\right)
\]
is the superconducting current. Here \((a, b)\) denotes the Euclidean scalar product in \(\mathbb{C}\) identified with \(\mathbb{R}^{2}\), so \(j(u, A)\) may also be written as \(\frac{i}{2}\left(u \overline{\nabla_{A} u}-\bar{u} \nabla_{A} u\right)\), or as \(\rho^{2}(\nabla \varphi-A)\) if \(u=\rho e^{i \varphi}\), at least where \(\rho \neq 0\).

This vorticity is the appropriate quantity to consider in this context, rather than the quantity curl \(\left(i u, \nabla_{A} u\right)\) which could come to mind first. It may be seen as a gauge-invariant version of \(\operatorname{curl}(i u, \nabla u)\) which is also (twice) the Jacobian determinant of \(u\). Indeed if \(A=0\), then \(\mu(u, A)=2 \partial_{x} u \times \partial_{y} u\). One can prove (this is the so-called Jacobian estimate, see [JS, SS4]) that assuming a suitable bound on \(G_{\varepsilon}(u, A)\), the vorticity \(\mu(u, A)\) is well approximated, in some weak sense, as \(\varepsilon \rightarrow 0\) by a measure of the form \(2 \pi \sum_{i} d_{i} \delta_{a_{i}}\). As points of concentration of the vorticity, the points \(\left\{a_{i}\right\}_{i}\) are naturally called vortices of \(u\) and \(d_{i}\), which is an integer, is called the degree of \(a_{i}\). The vorticity \(\mu(u, A)\) may either describe individual vortices or, after normalization by the number of vortices, their density.

In previous work (summarized in [SS4], Chap. 7) we showed that
\[
H_{c_{1}} \sim \lambda_{\Omega}|\log \varepsilon|,
\]
for a constant \(\lambda_{\Omega}>\frac{1}{2}\) depending only on \(\Omega\) (and such that \(\lambda_{\Omega} \rightarrow \frac{1}{2}\) as \(\Omega \rightarrow \mathbb{R}^{2}\) ). More precisely, letting \(h_{\mathrm{ex}}=\lambda|\log \varepsilon|\), we established by a \(\Gamma\)-convergence approach that minimizers \(\left(u_{\varepsilon}, A_{\varepsilon}\right)\) of \(G_{\varepsilon}\) satisfy
\[
\frac{\operatorname{curl} A_{\varepsilon}}{h_{\mathrm{ex}}} \text { converges to } h_{\lambda}, \quad \frac{\mu\left(u_{\varepsilon}, A_{\varepsilon}\right)}{h_{\mathrm{ex}}} \text { converges to } \mu_{\lambda}, \text { as } \varepsilon \rightarrow 0,
\]
where \(\mu_{\lambda}=-\Delta h_{\lambda}+h_{\lambda}\), and \(h_{\lambda}\) is the solution of the following minimization problem
\[
\min _{h-1 \in H_{0}^{1}(\Omega)} \frac{1}{2 \lambda} \int_{\Omega}|-\Delta h+h|+\frac{1}{2} \int_{\Omega}|\nabla h|^{2}+|h-1|^{2} .
\]
This problem is in turn equivalent to an obstacle problem, and as a consequence there exists a subdomain \(\omega_{\lambda}\) such that
\[
\mu_{\lambda}=m_{\lambda} \mathbf{1}_{\omega_{\lambda}}, \quad \text { where } m_{\lambda}=1-\frac{1}{2 \lambda},
\]
and where \(\mathbf{1}_{A}\) denotes the characteristic function of \(A\). In other words the optimal limiting vortex density \(\mu_{\lambda}\) is uniform and equal to \(m_{\lambda}\) over a subregion of \(\Omega\), completely determined
by \(\lambda\) i.e. by the applied field \(h_{\mathrm{ex}}\). The constant \(\lambda_{\Omega}\) introduced in (1.25) is characterized by the fact that \(\omega_{\lambda}=\varnothing\) if and only if \(\lambda<\lambda_{\Omega}\). Since \(\lambda_{\Omega}>\frac{1}{2}\), if \(\omega_{\lambda} \neq \varnothing\) we have
\[
1 \geq m_{\lambda} \geq 1-\frac{1}{2 \lambda_{\Omega}}>0 .
\]
Since the number of vortices is proportional to \(h_{\mathrm{ex}}=\lambda|\log \varepsilon|\), it tends to \(+\infty\) as \(\varepsilon \rightarrow 0\). It is also established in [SS4] that as \(\varepsilon \rightarrow 0\), the minimal energy has the following expansion,
\[
\min G_{\varepsilon}=\frac{1}{2} h_{\mathrm{ex}} \log \frac{1}{\varepsilon \sqrt{h_{\mathrm{ex}}}} \int_{\Omega} \mu_{\lambda}+\frac{h_{\mathrm{ex}}^{2}}{2} \int_{\Omega}\left|\nabla h_{\lambda}\right|^{2}+\left|h_{\lambda}-1\right|^{2}+o\left(h_{\mathrm{ex}} \log \frac{1}{\varepsilon \sqrt{h_{\mathrm{ex}}}}\right) .
\]
When the applied field is much larger than \(|\log \varepsilon|\), but much less than \(1 / \varepsilon^{2}\), (1.26) and (1.30) still hold, replacing \(\lambda\) by \(+\infty\). In this case \(h_{\lambda}=1\) and \(\omega_{\lambda}=\Omega\).

There are other cases where the distribution of vortices for minimizers of the Ginzburg-Landau functional is understood. First in a periodic setting: Minimizing the Ginzburg-Landau energy among configurations \((u, A)\) which are periodic (modulo gauge equivalence) with respect to a certain lattice independent of \(\varepsilon\), one obtains (see [Ay, AyS]) as above a limiting vortex density \(\mu_{\lambda}=-\Delta h_{\lambda}+h_{\lambda}\) where \(h_{\lambda}\) minimizes the energy in (1.27) among periodic functions. The minimizer in this case is clearly a constant, which is easily found to be \(\max \left(1-\frac{1}{2 \lambda}, 0\right)\).

Second, in the regime of applied fields \(h_{\mathrm{ex}}\) where the number of vortices tends to \(+\infty\), but is negligible compared to \(|\log \varepsilon|\), (this corresponds to applied fields such that \(\log |\log \varepsilon| \ll\) \(h_{\mathrm{ex}}-\lambda_{\Omega}|\log \varepsilon| \ll|\log \varepsilon|\) as \(\varepsilon \rightarrow 0\) ), it is shown in [SS4] that for simply connected domains satisfying a certain generic property (see (1.31) below) - including convex domains - vortices concentrate around a single point (a finite number of points for general simply connected domains). Then, blowing up at the suitable scale and normalizing the vorticity, one obtains in the limit a probability measure \(\mu\) which describes the distribution of vortices around the point, and \(\mu\) is the unique minimizer among probability measures in \(\mathbb{R}^{2}\) of
\[
I(\mu)=-\pi \iint \log |x-y| d \mu(x) d \mu(y)+\pi \int Q(x) d \mu(x)
\]
Note that here \(Q\) is a positive definite quadratic form which depends on the domain \(\Omega\). It is the Hessian of a certain function at the point of concentration of the vortices. Note that the precise regime of applied field modifies the number of vortices, i.e. the normalizing factor of the vorticity, and the scaling, but does not influence the limit distribution \(\mu\), which is a characteristic of \(Q\).

In our previous work, the treatment for the "intermediate" regime \(\log |\log \varepsilon| \ll h_{\mathrm{ex}}-\) \(\lambda_{\Omega}|\log \varepsilon| \ll|\log \varepsilon|\) and for the regime \(h_{\mathrm{ex}}=\lambda|\log \varepsilon|, \lambda>\lambda_{\Omega}\) were different, the former one being more delicate. Here we provide (and this is part of the technical difficulties) a unified approach for both, and treat all regimes \(h_{\mathrm{ex}} \ll H_{c_{2}}\) where the number of vortices is blowing up.

\subsection*{1.7 Main result on Ginzburg-Landau}

The mean field description above tells us that the vortices tend to be distributed uniformly in \(\omega_{\lambda}\) but is insensitive to the pattern formed by vortices. This pattern is in fact, as we shall see, selected by the minimization of the next term in the asymptotic expansion of the
energy as \(\varepsilon \rightarrow 0\). The proof of this is achieved in this paper by a splitting of the energy that separates the leading order term found in (1.30) from a remainder term, and then by studying the remainder term after blow up at the scale of the expected intervortex distance, which from the above considerations is of the order of \(1 / \sqrt{h_{\mathrm{ex}}}\); this remainder term is then shown to \(\Gamma\)-converge to \(W\) (as introduced in Section 1.1), hence allows to distinguish among vortex configurations.

As before, we use the current \(j(u, A)=\left(i u, \nabla_{A} u\right)\) (cf. (1.24)) to describe the vortex locations, we study through the abstract framework of Section 1.3 the probability measure carried by all possible limiting profiles of blow ups of \(j\) at the scale \(1 / \sqrt{h_{\mathrm{ex}}}\) centered at all possible blow-up points in \(\omega_{\lambda}\), and show that this probability is concentrated on minimizers of \(W\).

Before stating the simplest form of our main result, let us explain the main assumptions we need to make. First, we make the simplifying assumption that the domain \(\Omega\) is convex. This is only used at one point in the proof (the upper bound construction) and avoids the possibility that \(\omega_{\lambda}\) may have cusps. We believe our results still hold without this restriction. Then letting \(h_{0}\) be the solution to \(-\Delta h_{0}+h_{0}=0\) with \(h_{0}=1\) on \(\partial \Omega\) - which is consistent with the definition of \(h_{\lambda}\) in (1.27) - it is known (see Caffarelli-Friedman [CF], the result in dimensions greater than two can be found in [KL]) that in the case where \(\Omega\) is convex, \(h_{0}\) is strictly convex hence achieves its minimum at a unique point \(x_{0} \in \Omega\). Moreover this minimum is nondegenerate:
\[
\min _{\Omega} h_{0} \text { is achieved at a unique point } x_{0} \text { and } Q:=D^{2} h_{0}\left(x_{0}\right) \text { is positive definite. }
\]
For a family \(\left(u_{\varepsilon}, A_{\varepsilon}\right)\), we denote
\[
\tilde{\jmath}_{\varepsilon, x}(\cdot):=\frac{1}{\sqrt{h_{\mathrm{ex}}}} j\left(u_{\varepsilon}, A_{\varepsilon}\right)\left(x+\frac{\cdot}{\sqrt{h_{\mathrm{ex}}}}\right)
\]
their blown-up current, where in the right-hand side \(j\left(u_{\varepsilon}, A_{\varepsilon}\right)\) is implicitly extended by 0 outside the domain \(\Omega\).

We have
Theorem 4. Assume that \(\Omega\) is convex, so that (1.31) is satisfied, and that
\[
h_{\mathrm{ex}}=\lambda|\log \varepsilon| \text { with } \lambda>\lambda_{\Omega} .
\]
Let \(\left(u_{\varepsilon}, A_{\varepsilon}\right)\) be a minimizer of \(G_{\varepsilon}\), and let \(\tilde{\jmath}_{\varepsilon, x}\) be as in (1.32) for \(x \in \omega_{\lambda}\). Then, given \(1<p<2\), there exists a probability measure \(P\) on \(L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)\) such that the following hold:
\begin{itemize}
\item[1.] Up to extraction, for any bounded continuous function \(\Phi\) on \(L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)\), we have
\[
\lim _{\varepsilon \rightarrow 0} \frac{1}{\left|\omega_{\lambda}\right|} \int_{\omega_{\lambda}} \Phi\left(\tilde{\jmath}_{\varepsilon, x}\right) d x=\int \Phi(j) d P(j)
\]
\item[2.] \(P\)-almost every \(j\) minimizes \(W\) over \(\mathcal{A}_{m_{\lambda}}\) and
\[
G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right)=G_{\varepsilon}^{N_{0}}+h_{\mathrm{ex}}\left|\omega_{\lambda}\right|(\min W+c s t)+o\left(h_{\mathrm{ex}}\right) \quad \text { as } \varepsilon \rightarrow 0,
\]
where \(G_{\varepsilon}^{N_{0}} \in \mathbb{R}\) is explicited in (1.39) below.
\end{itemize}

We may informally describe \(G_{\varepsilon}^{N_{0}}\) : It is the minimum value for an obstacle problem similar to (1.27). But whereas (1.27) is derived assuming the vortex energy is \(\pi|\log \varepsilon|\), to obtain \(G_{\varepsilon}^{N_{0}}\) we must use instead the more precise value \(\pi\left|\log \varepsilon^{\prime}\right|\), where
\[
\varepsilon^{\prime}=\varepsilon \sqrt{h_{\mathrm{ex}}} .
\]
As \(\varepsilon \rightarrow 0\) we have \(|\log \varepsilon| \approx\left|\log \varepsilon^{\prime}\right|\), but using \(\left|\log \varepsilon^{\prime}\right|\) induces a correction which is not \(o\left(h_{\mathrm{ex}}\right)\), hence is important to us.

As we have seen in Section 1.2, \(W\) allows to distinguish between configurations of points since it distinguishes between lattices, and it is expected to favor the triangular lattice. The result of Theorem 4 can be informally understood as follows: if one chooses a point at random in \(\omega_{\lambda}\) and blows up at the scale \(1 / \sqrt{h_{\mathrm{ex}}}\), then in the limit \(\varepsilon \rightarrow 0\), almost surely (with respect to the blow up center), one sees a minimizer of \(W\). This derivation of this limiting energy \(W\) is, to our knowledge, the first rigorous justification of the Abrikosov triangular lattice in this regime: at least the triangular lattice is the best among lattice configurations, and it is conjectured to be a global minimizer (see Section 1.2).

In Theorem 5 below, we will give a more precise and a full \(\Gamma\)-convergence version of Theorem 4, valid for the other regimes of applied field where vortex lattices are expected to arise. The latter result encompasses the regimes of Theorems 1.3, 1.4 and 1.5 in [SS4] and allows to reprove these results.

Returning to the reference to the Theta function (1.13) in Section 1.2, it is striking to observe that the problem of minimizing the Theta function also arises in the context of Ginzburg-Landau, but in a very different regime: when \(h_{\mathrm{ex}} \sim H_{c_{2}}\) or more precisely when \(h_{\mathrm{ex}}=\frac{b}{\varepsilon^{2}}\) with \(b \nearrow 1\). As seen in SS2, AS this is a regime which is essentially linear (contrarily to the one we study here) and the energy minimization can be reduced to the minimization of a function on a finite dimensional space (the "lowest Landau level"- this is essentially the result of Abrikosov's original calculation). This function can be viewed as the linear analogue of \(W\) and reduces, in the case where the points are on a lattice, to the \(\theta\) function \(\theta_{\Lambda}\) (and so again the optimal lattice is the triangular one). In that sense the limiting lattice energies for Ginzburg-Landau in the regime \(H_{c_{1}} \ll h_{\mathrm{ex}} \ll H_{c_{2}}\) and in the regime \(h_{\mathrm{ex}} \sim H_{c_{2}}\) can be viewed as Mellin transforms of each other.

We now go into more detail on the method of the proof of Theorem 4. It follows from a result of \(\Gamma\)-convergence, i.e. by showing a general lower bound for the energy and a matching upper bound via an explicit construction. Thus the minimality of \(\left(u_{\varepsilon}, A_{\varepsilon}\right)\) and the Euler-Lagrange equation it solves is not used per se. The proof of the lower bound involves three ingredients: an energy splitting, a blow-up, and the abstract method of Theorem 3.

\subsection*{1.8 The energy splitting}

The first ingredient of the proof, detailed in Section 5, is a new algebraic splitting of the energy, which allows to isolate the constant leading order part from the next-order.

First we define a mean field \(h_{0, \varepsilon}\) similar to \(h_{\mathrm{ex}} h_{\lambda}\), except that when computing it we take more precisely into account the cost of a vortex which is \(\pi\left|\log \varepsilon^{\prime}\right|\), where we recall \(\varepsilon^{\prime}=\varepsilon \sqrt{h_{\mathrm{ex}}}\). Accordingly, assuming \(h_{\mathrm{ex}}<1 / \varepsilon^{2}\), we let \(h_{0, \varepsilon}\) be the minimizer of
\[
\min _{h-h_{\mathrm{ex}} \in H_{0}^{1}(\Omega)} \frac{1}{2}\left|\log \varepsilon^{\prime}\right| \int_{\Omega}|-\Delta h+h|+\frac{1}{2} \int_{\Omega}|\nabla h|^{2}+\left|h-h_{\mathrm{ex}}\right|^{2} .
\]

Thus \(h_{0, \varepsilon} / h_{\mathrm{ex}}\) solves (1.27), with \(\lambda\) replaced by \(\lambda_{\varepsilon}=\frac{h_{\mathrm{ex}}}{\left|\log \varepsilon^{\prime}\right|}\).
This is equivalent (see [Br, BS]) to saying that \(h_{0, \varepsilon} / h_{\mathrm{ex}}\) minimizes the \(H^{1}\) norm subject to the constraints \(h_{0, \varepsilon} / h_{\mathrm{ex}}=1\) on \(\partial \Omega\) and
\[
\frac{h_{0, \varepsilon}}{h_{\mathrm{ex}}} \geq m_{0, \varepsilon}:=1-\frac{\left|\log \varepsilon^{\prime}\right|}{2 h_{\mathrm{ex}}} \quad \text { in } \Omega .
\]
In other words \(h_{0, \varepsilon}\) is the solution to an obstacle problem with constant obstacle. Letting then \(\mu_{0, \varepsilon}=-\Delta h_{0, \varepsilon}+h_{0, \varepsilon}\), we have
\[
\mu_{0, \varepsilon}=m_{0, \varepsilon} h_{\mathrm{ex}} \mathbf{1}_{\omega_{0, \varepsilon}}, \quad \text { where } \quad \omega_{0, \varepsilon}=\left\{x \mid h_{0, \varepsilon}(x)=h_{\mathrm{ex}} m_{0, \varepsilon}\right\} .
\]
We define
\[
N_{0}=\frac{1}{2 \pi} \int_{\Omega} \mu_{0, \varepsilon} .
\]
The splitting function could be taken to be \(h_{0, \varepsilon}\) in most regimes of applied field. Then one should define \(G_{\varepsilon}^{N_{0}}\) in Theorem 4 as
\[
G_{\varepsilon}^{N_{0}}:=\pi N_{0}\left|\log \varepsilon^{\prime}\right|+\frac{1}{2}\left\|h_{0, \varepsilon}-h_{\mathrm{ex}}\right\|_{H^{1}(\Omega)}^{2},
\]
where \(\|\cdot\|_{H^{1}}\) denotes the Sobolev space norm \(\left(\|\cdot\|_{L^{2}}^{2}+\|\nabla \cdot\|_{L^{2}}^{2}\right)^{\frac{1}{2}}\).
However, when \(h_{\mathrm{ex}}-\lambda_{\Omega}|\log \varepsilon| \ll|\log \varepsilon|\) - i.e. when the number of vortices is small compared to \(h_{\mathrm{ex}}\) though divergent as \(\varepsilon \rightarrow 0\) - then (1.35), which is a refinement of (1.27), must itself be refined to take into account the constraint that the vorticity is quantized. For the other regimes, the error made by ignoring this constraint is negligible in our analysis.

More precisely, given \(N\) such that \(0 \leq N \leq \frac{1}{2 \pi} h_{\mathrm{ex}}|\Omega|\), we consider \(h_{\varepsilon, N}\) the minimizer of
\[
\min _{\substack{h-h_{\mathrm{ex}} \in H_{0}^{1}(\Omega) \\ \int_{\Omega}|\Delta h+h|=2 \pi N}} \frac{1}{2} \int_{\Omega}|\nabla h|^{2}+\left|h-h_{\mathrm{ex}}\right|^{2},
\]
and we define
\[
G_{\varepsilon}^{N}:=\pi N\left|\log \varepsilon^{\prime}\right|+\frac{1}{2}\left\|h_{\varepsilon, N}-h_{\mathrm{ex}}\right\|_{H^{1}(\Omega)}^{2} .
\]
Since \(h_{\mathrm{ex}}\) will be a given function of \(\varepsilon\), we denote the dependence of \(h_{\varepsilon, N}\) as of \(\varepsilon\) instead of \(h_{\mathrm{ex}}\). \(G_{\varepsilon}^{N}\) is minimal at \(N=N_{0}\) and we will see that \(h_{\varepsilon, N_{0}}=h_{0, \varepsilon}\).

The refinement with respect to (1.35) consists in taking \(N\) to be an integer, when \(N_{0}\) is not necessarily one. More precisely, \(N\) will be taken to be either \(N_{0}^{-}\), the largest integer \(\leq N_{0}\), or \(N_{0}^{+}\), the smallest integer \(\geq N_{0}\). With that choice, we will sometimes call \(h_{\varepsilon, N}\) the "splitting function".

The leading order term in the energy is not exactly \(G_{\varepsilon}^{N_{0}}\) but rather \(\min _{N \in\left\{N_{0}^{-}, N_{0}^{+}\right\}} G_{\varepsilon}^{N}\). We may immediately check however that for \(N \in\left\{N_{0}^{-}, N_{0}^{+}\right\}\), as \(\varepsilon \rightarrow 0\),
\[
G_{\varepsilon}^{N} \sim G_{\varepsilon}^{N_{0}} \sim \frac{1}{2} h_{\mathrm{ex}}\left|\log \varepsilon^{\prime}\right| \int_{\Omega} \mu_{\lambda}+\frac{h_{\mathrm{ex}}{ }^{2}}{2} \int_{\Omega}\left|\nabla h_{\lambda}\right|^{2}+\left|h_{\lambda}-1\right|^{2}
\]
when \(h_{\mathrm{ex}} \sim \lambda|\log \varepsilon|\) in the notation of Section 1.6, hence it recovers the leading order term of the minimal energy (1.30). The difference between \(\min _{N \in\left\{N_{0}^{-}, N_{0}^{+}\right\}} G_{\varepsilon}^{N}\) and \(G_{\varepsilon}^{N_{0}}\) is \(o\left(h_{\mathrm{ex}}\right)\) hence it is negliglible for the precision of \(o(N)\) we want to achieve as soon as \(\lambda>\lambda_{\Omega}\), but not always when \(\lambda=\lambda_{\Omega}\).
\(h_{\varepsilon, N}\) is the solution to an obstacle problem and we have \(h_{\varepsilon, N} \geq m_{\varepsilon, N} h_{\mathrm{ex}}\) and \(-\Delta h_{\varepsilon, N}+\) \(h_{\varepsilon, N}=h_{\mathrm{ex}} m_{\varepsilon, N} \mathbf{1}_{\omega_{\varepsilon, N}}\) where \(\omega_{\varepsilon, N}=\left\{h_{\varepsilon, N}=m_{\varepsilon, N} h_{\mathrm{ex}}\right\}\) is called the coincidence set, for some constant \(m_{\varepsilon, N}\) such that \(m_{\varepsilon, N} \rightarrow m_{\lambda}\) as \(\varepsilon \rightarrow 0\). Note that \(\omega_{\varepsilon, N}\) will depend on the choice of \(N=N_{0}^{-}\)or \(N_{0}^{+}\)but sometimes we will forget it and simply write \(\omega_{\varepsilon}\). We let \(\mu_{\varepsilon, N}=-\Delta h_{\varepsilon, N}+h_{\varepsilon, N}=h_{\mathrm{ex}} m_{\varepsilon, N} \mathbf{1}_{\omega_{\varepsilon, N}}\). It is a perturbation of \(\mu_{\lambda}\) and \(\omega_{\varepsilon, N}\) a perturbation of \(\omega_{\lambda}\), defined in Section 1.6. We have the relation
\[
\left|\omega_{\varepsilon, N}\right| m_{\varepsilon, N} h_{\mathrm{ex}}=\int_{\Omega} \mu_{\varepsilon, N}=2 \pi N .
\]

Then we (temporarily) introduce \(A_{0, \varepsilon}=\nabla^{\perp} h_{\varepsilon, N}\). Letting \((u, A)\) be a configuration of finite energy, we will write
\[
A_{1, \varepsilon}=A-A_{0, \varepsilon}=A-\nabla^{\perp} h_{\varepsilon, N},
\]
where \(A_{0, \varepsilon}=\nabla^{\perp} h_{\varepsilon, N}\) is understood as the leading order term, and \(A_{1, \varepsilon}\) as a remainder term. The energy-splitting is the observation of the following identity (valid even if \(N\) is not an integer):
\[
\begin{aligned}
G_{\varepsilon}(u, A)=G_{\varepsilon}^{N}+\int_{\Omega}\left(h_{\varepsilon, N}-h_{\mathrm{ex}}\right) \mu\left(u, A_{1, \varepsilon}\right)+\frac{1}{2} \int_{\Omega} & \left|\nabla_{A_{1, \varepsilon}} u\right|^{2}+\left|\operatorname{curl} A_{1, \varepsilon}-\mu_{\varepsilon, N}\right|^{2}+\frac{\left(1-|u|^{2}\right)^{2}}{2 \varepsilon^{2}} \\
& -c_{\varepsilon, N} \int_{\Omega} \mu_{\varepsilon, N}-\frac{1}{2} \int_{\Omega}\left(1-|u|^{2}\right)\left|\nabla h_{\varepsilon, N}\right|^{2},
\end{aligned}
\]
where we recall (1.24), and \(c_{\varepsilon, N}\) is a constant explicited in (5.3). The last term in (1.43) can be shown to be negligible if \(G_{\varepsilon}(u, A)\) is not too large. Thus the study of the energy near its minimum reduces to that of the remainder
\[
\begin{aligned}
F_{\varepsilon}\left(u, A_{1, \varepsilon}\right):=\frac{1}{2} \int_{\Omega}\left|\nabla_{A_{1, \varepsilon}} u\right|^{2}+\mid \operatorname{curl} A_{1, \varepsilon} & -\left.\mu_{\varepsilon, N}\right|^{2}+\frac{\left(1-|u|^{2}\right)^{2}}{2 \varepsilon^{2}} \\
& +\int_{\Omega}\left(h_{\varepsilon, N}-h_{\mathrm{ex}}\right) \mu\left(u, A_{1, \varepsilon}\right)-c_{\varepsilon, N} \int_{\Omega} \mu_{\varepsilon, N} .
\end{aligned}
\]
It turns out that when we make the right specific choice \(N=N_{0}^{-}\)or \(N=N_{0}^{+}\)(depending on \(\left.\left(u_{\varepsilon}, A_{\varepsilon}\right)\right)\), this expression simplifies and one has
\[
F_{\varepsilon}\left(u, A_{1, \varepsilon}\right) \geq \frac{1}{2} \int_{\Omega}\left|\nabla_{A_{1, \varepsilon}} u\right|^{2}+\left|\operatorname{curl} A_{1, \varepsilon}-\mu_{\varepsilon, N}\right|^{2}+\frac{\left(1-|u|^{2}\right)^{2}}{2 \varepsilon^{2}}-\int_{\Omega} \zeta_{\varepsilon} \mu\left(u, A_{1, \varepsilon}\right)+o(1)
\]
where \(\zeta_{\varepsilon}\) is a positive function, equal to its maximum \(\frac{1}{2}\left|\log \varepsilon^{\prime}\right|\) on \(\omega_{\varepsilon, N}=\operatorname{Supp}\left(\mu_{\varepsilon, N}\right)\). It is this remainder \(F_{\varepsilon}\) (with this choice of \(N\) ) whose \(\Gamma\)-convergence we study. We will see through the upper bound construction that
\[
\min F_{\varepsilon} \leq C h_{\mathrm{ex}}\left|\omega_{\varepsilon, N}\right|
\]
(this is equivalent to \(\min F_{\varepsilon} \leq C N\) or \(\leq C N_{0}\) from (1.42)), and we will work in that class \(F_{\varepsilon}\left(u, A_{1, \varepsilon}\right) \leq C N_{0}\), thus reducing to a relatively narrow class of "almost minimizers" i.e. configurations whose leading order energy is the minimal one \(G_{\varepsilon}^{N_{0}}\). Note that once we know that this remainder \(F_{\varepsilon}\) is of lower order, this shows that the leading order component in \(A=\nabla^{\perp} h_{\varepsilon, N}+A_{1, \varepsilon}\) is \(\nabla^{\perp} h_{\varepsilon, N}\) (in other words \(A_{1, \varepsilon} \ll A_{0, \varepsilon}\) ) so also at leading order \(\mu\left(u_{\varepsilon}, A_{\varepsilon}\right) \sim\) \(\mu_{\varepsilon, N} \sim \mu_{\lambda}\) and this allows to recover in essence the results of [SS4] Theorems 1.3, 1.4, 1.5 for all configurations in this almost minimizing class.

The next step is to make the change of scales \(x^{\prime}=\sqrt{h_{\mathrm{ex}}} x\) in order to study (1.44). Under this rescaling, the inter-vortex distance becomes of order 1 (recall that the average vortex density is precisely \(m_{\varepsilon, N} h_{\mathrm{ex}} \mathbf{1}_{\omega_{\varepsilon}}\) with \(m_{\varepsilon, N} \rightarrow m_{\lambda}\) and (1.28)). After this change of scales the right-hand side of (1.45) becomes, in terms of \(u^{\prime}\left(x^{\prime}\right)=u(x)\) and \(A^{\prime}\left(x^{\prime}\right)=A(x) / \sqrt{h_{\mathrm{ex}}}\), and \(\zeta_{\varepsilon}^{\prime}\left(x^{\prime}\right)=\zeta(x)\),
\[
F_{\varepsilon}^{\prime}\left(u^{\prime}, A^{\prime}\right)=\frac{1}{2} \int_{\Omega_{\varepsilon}^{\prime}}\left|\nabla_{A^{\prime}} u^{\prime}\right|^{2}+h_{\mathrm{ex}}\left|\operatorname{curl} A^{\prime}-m_{\varepsilon} \mathbf{1}_{\omega_{\varepsilon}^{\prime}}\right|^{2}+\frac{\left(1-\left|u^{\prime}\right|^{2}\right)^{2}}{2 \varepsilon^{\prime 2}}-\int_{\Omega_{\varepsilon}^{\prime}} \zeta_{\varepsilon}^{\prime}\left(x^{\prime}\right) \mu\left(u^{\prime}, A^{\prime}\right)+o(1)
\]
where \(\omega_{\varepsilon}^{\prime}\) is the rescaled domain \(\sqrt{h_{\mathrm{ex}}} \omega_{\varepsilon, N}\) and we recall \(\varepsilon^{\prime}=\varepsilon \sqrt{h_{\mathrm{ex}}}\).
Combining all these elements, the conclusion of the splitting procedure, found in Section 5 is

Proposition 1.7. For any \((u, A)\), there exists \(N \in\left\{N_{0}^{+}, N_{0}^{-}\right\}\)such that
\[
G_{\varepsilon}(u, A) \geq G_{\varepsilon}^{N}+F_{\varepsilon}^{\prime}\left(u^{\prime}, A^{\prime}\right)+o(1)
\]
where \(F_{\varepsilon}^{\prime}\) is as in (1.46), \(u^{\prime}\left(x^{\prime}\right)=u\left(x^{\prime} / \sqrt{h_{\mathrm{ex}}}\right), A^{\prime}\left(x^{\prime}\right)=A\left(x^{\prime} / \sqrt{h_{\mathrm{ex}}}\right)\) and \(\zeta^{\prime}\) is a positive function, equal to its maximum \(\frac{1}{2}\left|\log \varepsilon^{\prime}\right|\) on \(\omega_{\varepsilon}^{\prime}\).

\subsection*{1.9 Full version of the main result}

We may now give the more complete version of Theorem 4 and the stronger statement of \(\Gamma\)-convergence of \(\frac{1}{N}\left(G_{\varepsilon}(u, A)-G_{\varepsilon}^{N}\right)\). In all the paper, the weak convergence of probabilities will mean convergence against bounded continuous test-functions, see [Bi]. We will say that a probability measure is concentrated on a set if that set has probability 1.

We consider configurations \(\left(u_{\varepsilon}, A_{\varepsilon}\right)\) and assume that \(\left|u_{\varepsilon}\right| \leq 1\) everywhere together with the second Ginzburg-Landau equation, i.e. we assume
\[
|u| \leq 1 \text { in } \Omega, \quad-\nabla^{\perp} \operatorname{curl} A=\left(i u, \nabla_{A} u\right) \text { in } \Omega
\]
is satisfied. This is obviously true for minimizers and critical points of (1.22). Moreover given \((u, A)\), replacing \(u\) by \(u /|u|\) wherever \(|u| \geq 1\) and replacing \(A\) by the minimizer of \(A \mapsto G_{\varepsilon}(u, A)\), with \(u\) remaining fixed, decreases the energy without displacing the vortices, and the modified \((u, A)\) verify (1.47). Since the change can only decrease the energy, our results allow to bound from below \(G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right)\) for the original arbitrary \((u, A)\). Thus, assuming (1.47) is no loss of generality. Note that the only consequence of (1.47) that we will really use is that \(\operatorname{div} j(u, A)=0\).

Note that when \(h_{\mathrm{ex}}-\lambda_{\Omega}|\log \varepsilon|=O(\log |\log \varepsilon|)\) we already know from [SS4], Chap. 12, that the number of vortices remains bounded as \(\varepsilon \rightarrow 0\) and we already characterized their limiting location. For \(h_{\mathrm{ex}} \geq \frac{\beta}{\varepsilon^{2}}\) the study of vortices involves an analysis quite different from
that used in the present paper, see [SS2, AS, FH2]. So we focus on the remaining regimes, namely
\[
\log |\log \varepsilon| \ll h_{\mathrm{ex}}-\lambda_{\Omega}|\log \varepsilon| \quad \text { and } \quad h_{\mathrm{ex}} \ll 1 / \varepsilon^{2},
\]
and we have
Theorem 5. Assume \(\Omega\) is convex, hence satisfies (1.31). Assume (1.48) and \(\frac{h_{\mathrm{ex}}}{|\log \varepsilon|} \rightarrow \lambda \in\) \(\left[\lambda_{\Omega},+\infty\right]\) as \(\varepsilon \rightarrow 0\). Let any \(1<p<2\) be chosen.
\begin{itemize}
\item[1.] Let \(\left(u_{\varepsilon}, A_{\varepsilon}\right)\) satisfy (1.47), and
\[
G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right) \leq \min _{N \in\left\{N_{0}^{-}, N_{0}^{+}\right\}} G_{\varepsilon}^{N}+C N_{0}
\]
for some \(C\) independent of \(\varepsilon\). Then there is a choice of \(N \in\left\{N_{0}^{-}, N_{0}^{+}\right\}\)such that, letting \(P_{\varepsilon}\) be the probability measure on \(L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)\) defined as the push-forward of the normalized uniform measure on \(\omega_{\varepsilon, N}\) by the map \(x \mapsto \tilde{\jmath}_{\varepsilon, x}\) (cf. (1.32)), as \(\varepsilon \rightarrow 0\) the measures \(\left\{P_{\varepsilon}\right\}_{\varepsilon}\) converge up to extraction to a probability measure \(P\) on \(L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)\) which is invariant under the action of translations, concentrated on \(\mathcal{A}_{m_{\lambda}}\) ( \(m_{\lambda}\) as in (1.28) ) and
\[
G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right) \geq \min _{N \in\left\{N_{0}^{-}, N_{0}^{+}\right\}} G_{\varepsilon}^{N}+N\left(\frac{2 \pi}{m_{\lambda}} \int W_{U}(j) d P(j)+\gamma+o(1)\right),
\]
where \(\gamma\) is defined in (1.52), and \(W_{U}\) is computed according to (1.8) relatively to any family of sets satisfying (1.4)-(1.5).
In the case \(h_{\mathrm{ex}} \leq \frac{1}{\varepsilon^{\beta}}\) for some \(\beta>0\) small enough, then
\[
\left\|\mu\left(u_{\varepsilon}, A_{\varepsilon}\right)-\mu_{\varepsilon, N}\right\|_{W^{-1, p}(\Omega)} \leq C_{p} \sqrt{N} .
\]
\item[2.] For any probability \(P\) on \(L_{\text {loc }}^{p}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)\) which is invariant under the action of translations and concentrated on \(\mathcal{A}_{m_{\lambda}}\) and for every \(N \in\left\{N_{0}^{-}, N_{0}^{+}\right\}\), there exists \(\left(u_{\varepsilon}, A_{\varepsilon}\right)\) such that, letting \(P_{\varepsilon}\) be the push-forward of the normalized Lebesgue measure on \(\omega_{\varepsilon, N}\) by the map \(x \mapsto \frac{1}{\sqrt{h_{\mathrm{ex}}}} j\left(u_{\varepsilon}, A_{\varepsilon}\right)\left(x+\frac{\cdot}{\sqrt{h_{\mathrm{ex}}}}\right)\), we have as \(\varepsilon \rightarrow 0, P_{\varepsilon} \rightarrow P\) and
\[
G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right) \leq G_{\varepsilon}^{N}+N\left(\frac{2 \pi}{m_{\lambda}} \int W_{K}(j) d P(j)+\gamma+o(1)\right),
\]
where \(W_{K}\) is the renormalized energy relative to the family of squares \(\left\{K_{R}\right\}_{R}\), where \(K_{R}=[-R / 2, R / 2]^{2}\), as defined in (1.8).
\item[3.] If we assume that \(\left(u_{\varepsilon}, A_{\varepsilon}\right)\) minimizes \(G_{\varepsilon}\) then it satisfies all the assumptions of item 1), \(P\)-almost every \(j\) minimizes \(W\) over \(\mathcal{A}_{m_{\lambda}}\), and there is equality in (1.49).
\end{itemize}

Remark 1.8. - The constant \(\gamma\) in (1.49) and (1.51) was introduced in [BBH] and may be defined by
\[
\gamma=\lim _{R \rightarrow \infty}\left(\frac{1}{2} \int_{B_{R}}\left|\nabla u_{0}\right|^{2}+\frac{\left(1-\left|u_{0}\right|^{2}\right)^{2}}{2}-\pi \log R\right),
\]
where \(u_{0}(r, \theta)=f(r) e^{i \theta}\) is the unique (up to translation and rotation) radially symmetric degree-one vortex (see [BBH, Mil]).
\begin{itemize}
\item[-] There exists \(\left\{\left(u_{\varepsilon}, A_{\varepsilon}\right)\right\}_{\varepsilon}\) satisfying (1.51) for any \(N\) such that \(1 \ll N \leq \frac{h_{\mathrm{ex}}|\Omega|}{2 \pi}\), see Theorem 7 in Section 7.
\item[-] As we already mentioned in Section 1.8, this theorem allows to retrieve the results of [SS4], but it gives a stronger result: in [SS4] we establish the leading order behaviour of the vorticity for minimizers: \(\mu\left(u_{\varepsilon}, A_{\varepsilon}\right) \sim h_{\mathrm{ex}} \mu_{\lambda} \sim \mu_{\varepsilon, N}\), while here (1.50) gives (at least for small enough applied fields) for the whole class of "almost minimizers" the order of the fluctuations of the vorticity around the constant density \(\mu_{\varepsilon, N}\) : it is of order \(\sqrt{N}\), hence in particular the number of vortices is \(N\) with an error of order \(\sqrt{N}\).
\item[-] For energy minimizers it is possible to deduce from this result that \(\bar{N}\), now being defined as the total degree of the vortices, satisfies \(G_{\varepsilon}^{\bar{N}}=\min _{N \in \mathbb{N}} G_{\varepsilon}^{N}+o(\bar{N})\). On the other hand \(\min _{N \in \mathbb{N}} G_{\varepsilon}^{N}\) is achieved at \(N_{0}^{-}\)or \(N_{0}^{+}\). From examining carefully the variations of \(N \mapsto G_{\varepsilon}^{N}\) one should be able to deduce that \(\bar{N}=N_{0}^{-}\)or \(N_{0}^{+}\)with a smaller error than previously (at least for \(h_{\mathrm{ex}} \leq H_{c_{1}}+O(\sqrt{|\log \varepsilon|})\) we expect this error to be 0), see Remark 6.7 for more details. So we expect, for small enough fields, to be able to estimate exactly the total degree of the vortices of a minimizer, and for larger fields, to estimate it with an error which is at least better than \(\sqrt{N}\).
\end{itemize}

\subsection*{1.10 Use of the ergodic theorem for Ginzburg-Landau}

As announced, the method consists in applying the framework of Section 1.3 to the Ginzburg-Landau energy.

We sketch the method in the case \(h_{\mathrm{ex}}=\lambda|\log \varepsilon|, \lambda_{\Omega}<\lambda<+\infty\). The case of higher fields \(h_{\mathrm{ex}} \gg|\log \varepsilon|\) will reduce to this one by scaling.

Let \(\left(u_{\varepsilon}, A_{\varepsilon}\right)\) - or \(\left(u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}\right)\) in rescaled coordinates - denote a minimizer of \(G_{\varepsilon}\) and let \(\mu_{\varepsilon}^{\prime}=\mu\left(u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}\right)\). The splitting result of Section 1.8 combined with the blow up procedure reduces us (cf. Proposition 1.7) to bounding from below \(F_{\varepsilon}^{\prime}\left(u_{\varepsilon}^{\prime}, A_{\varepsilon}^{\prime}\right)\).

Thus we are in the setting of Example 2 in Section 1.3, i.e. the case where we want to bound from below the average over large domains \(\omega_{\varepsilon}^{\prime}\) of some energy density \(e_{\varepsilon}\). Here the energy density is of the form
\[
e_{\varepsilon}(u, A)=\frac{1}{2}\left|\nabla_{A} u\right|^{2}+h_{\mathrm{ex}}\left|\operatorname{curl} A-m \mathbf{1}_{\omega_{\varepsilon}^{\prime}}\right|^{+} \frac{\left(1-|u|^{2}\right)^{2}}{2 \varepsilon^{2}}-\int \zeta^{\prime} d \mu(u, A) .
\]

From the Jacobian estimate \(\mu_{\varepsilon}^{\prime}\) is well approximated by \(\nu_{\varepsilon}=2 \pi \sum_{i} d_{i} \delta_{a_{i}}\) (where \(a_{i}\) denotes the vortex center and \(d_{i}\) its degree) and we should have \(a_{i} \in \omega_{\varepsilon}^{\prime}\). Using in addition that \(\zeta^{\prime}=\frac{1}{2}\left|\log \varepsilon^{\prime}\right|\) there, we may thus formally replace the energy-density above by
\[
e_{\varepsilon}(u, A)=\frac{1}{2}\left|\nabla_{A} u\right|^{2}+h_{\mathrm{ex}}\left|\operatorname{curl} A-m \mathbf{1}_{\omega_{\varepsilon}^{\prime}}\right|^{2}+\frac{\left(1-|u|^{2}\right)^{2}}{2 \varepsilon^{2}}-\pi \sum|\log \varepsilon| \sum_{i} d_{i} \delta_{a_{i}} .
\]

