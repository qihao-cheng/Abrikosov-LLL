Also \(\int V d \mu_{n} \rightarrow \int V d \mu\), since \(V\) is continuous, \(\mu_{n} \rightharpoonup \mu\), and \(\mu_{n}\) and \(\mu\) are supported in the same compact set, so in fact we have established that
\[
\limsup _{n \rightarrow+\infty} \frac{1}{n^{2}} H_{n}\left(\mu_{n}\right) \leq I(\mu)+o_{\eta}(1)
\]
and letting \(\eta \rightarrow 0\) finally gives us the \(\Gamma\)-lim sup inequality, which concludes the proof. \(\square\)

Remark 2.19. Again we have not really used the fact that \(g\) is a Coulombic kernel, rather we only used the fact that \(g\) is monotone radial, positive in \(B(0,1)\) and \(\iint g(x-y) d x d y<\infty\). This shows that the result still holds for all such interaction kernels.

Remark 2.20. To prove the \(\Gamma\)-liminf relation, we have only used that \(V\) is l.s.c. and bounded below. To prove the \(\Gamma\)-limsup relation, we have assumed that \(V\) is continuous for convenience. In fact the construction works for more general \(V\) 's, for example it suffices to assume that \(V\) continuous on the set where it is finite.

We next derive the consequence of the \(\Gamma\)-convergence Proposition 2.8 given by Proposition 2.6. In order to do so, we must prove the compactness of sequences with suitably bounded energy, as in Remark 2.7.

Lemma 2.21. Assume that \(V\) satisfies (A1)-(A2). Let \(\left\{\left(x_{1}, \ldots, x_{n}\right)\right\}_{n}\) be a sequence of configurations in \(\left(\mathbb{R}^{d}\right)^{n}\), and let \(\left\{\mu_{n}\right\}_{n}\) be the associated empirical measures (defined by \(\mu_{n}=\frac{1}{n} \sum_{i=1}^{n} \delta_{x_{i}}\) ). Assume \(\left\{\frac{1}{n^{2}} H_{n}\left(\mu_{n}\right)\right\}_{n}\) is a bounded sequence. Then the sequence \(\left\{\mu_{n}\right\}_{n}\) is tight, and as \(n \rightarrow \infty\), it converges weakly in \(\mathcal{P}\left(\mathbb{R}^{d}\right)\) (up to extraction of a subsequence) to some probability measure \(\mu\).

Proof. The proof is completely analogous to that of Lemma 2.10. First, by assumption, there exists a constant \(C_{1}\) independent of \(n\) such that \(H_{n} \leq C_{1} n^{2}\), and in view of (2.37)-(2.39) we may write, for every \(M>0\),
\[
\begin{aligned}
& C_{1} \geq \iint(g(x-y) \wedge M) d \mu_{n}(x) d \mu_{n}(y)-\frac{M}{n}+\int V d \mu_{n} \\
& \quad=\iint\left[g(x-y) \wedge M+\frac{1}{2} V(x)+\frac{1}{2} V(y)\right] d \mu_{n}(x) d \mu_{n}(y)-\frac{M}{n} .
\end{aligned}
\]
In view of (2.9), given any constant \(C_{2}>0\), we may find \(M\) large enough and a compact set \(K\) such that
\[
\min _{(K \times K)^{c}}\left[g(x-y) \wedge M+\frac{1}{2} V(x)+\frac{1}{2} V(y)\right]>C_{2} .
\]
The rest of the proof is virtually as in Lemma 2.10 \(\square\)

To conclude, we will make the assumptions on \(V\) that ensure both the \(\Gamma\) -convergence result Proposition 2.6 and the existence result Theorem 2.1 Since we assumed for simplicity that \(V\) is continuous and finite, it suffices to assume (A2) to have (A1) and (A3).

With all the precedes, we may conclude with the following result, which goes back to Cho.

Theorem 2.2 (Convergence of minimizers and minima of \(H_{n}\) ). Assume that \(V\) is continuous and satisfies (A2). Assume that for each \(n,\left\{\left(x_{1}, \ldots, x_{n}\right)\right\}_{n}\) is a minimizer of \(H_{n}\). Then,
\[
\frac{1}{n} \sum_{i=1}^{n} \delta_{x_{i}} \rightarrow \mu_{0} \text { in the weak sense of probability measures }
\]
where \(\mu_{0}\) is the unique minimizer of \(I\) as in Theorem 2.1, and
\[
\lim _{n \rightarrow+\infty} \frac{H_{n}\left(x_{1}, \ldots, x_{n}\right)}{n^{2}}=I\left(\mu_{0}\right) .
\]
Proof. Applying the \(\Gamma\)-limsup part of the definition of \(\Gamma\)-convergence, for example to \(\mu_{0}\), ensures that \(\limsup _{n \rightarrow+\infty} \frac{1}{n^{2}} \min H_{n}\) is bounded above (by \(I\left(\mu_{0}\right)\) ), hence in particular sequences of minimizers of \(H_{n}\) satisfy the assumptions of Lemma 2.21. It follows that, up to a subsequence, we have \(\frac{1}{n} \sum_{i=1}^{n} \delta_{x_{i}} \rightarrow \mu\) for some \(\mu \in \mathcal{P}\left(\mathbb{R}^{d}\right)\). By Propositions 2.6 and 2.8, \(\mu\) must minimize \(I\), hence, in view of Theorem 2.1, it must be equal to \(\mu_{0}\). This implies that the convergence must hold along the whole sequence. We also get (2.48) from Proposition 2.6. \(\square\)

In the language of statistical mechanics or mean field theory, this result gives the mean-field behavior or average behavior of ground states, and the functional \(I\) is called the mean-field energy functional. It tells us that points distribute themselves macroscopically according to the probability law \(\mu_{0}\) as their number tends to \(\infty\), and we have the leading order asymptotic expansion of the ground state energy
\[
\min H_{n} \sim n^{2} \min I .
\]
This is not very precise in the sense that it tells us nothing about the precise patterns they follow. Understanding this is the object of the following chapters.

\subsection*{2.5 Linking the equilibrium measure with the obstacle problem}

In Section 2.3 we described the characterization of the equilibrium measure minimizing \(I\) via tools of potential theory. In this section, we return to this question and connect it instead to a well-studied problem in the calculus of variations called
the obstacle problem. This connection is not very much emphasized in the literature. It is however mentioned in passing in SaTo and used intensively in HenMa with the point of view of [Sak]. It allows us to use PDE theory results, such as methods based on the maximum principle methods and regularity theory to obtain additional information on \(\mu_{0}\).

\subsection*{2.5.1 Short presentation of the obstacle problem}

The obstacle problem is generally formulated over a bounded domain \(\Omega \in \mathbb{R}^{d}\) : given an \(H^{1}(\Omega)\) function \(\psi: \Omega \rightarrow \mathbb{R}\) (called the obstacle), which is nonpositive on \(\partial \Omega\), find the function that achieves
\[
\min \left\{\int_{\Omega}|\nabla h|^{2}, h \in H_{0}^{1}(\Omega), h \geq \psi\right\} .
\]

For general background and motivation for this problem, see e.g. [KS], Fri, CaffKin.

Here the space \(H_{0}^{1}(\Omega)\) is the Sobolev space of trace-zero functions which is the completion of \(C_{c}^{1}(\Omega)\) ( \(C^{1}\) functions with compact support in \(\Omega\) ) under the \(H^{1}\) -Sobolev norm \(\|h\|_{H^{1}}=\|h\|_{L^{2}}+\|\nabla h\|_{L^{2}}\). The zero trace condition \(h \in H_{0}^{1}(\Omega)\) may be replaced by different boundary conditions, e.g. a translation \(h \in H_{0}^{1}(\Omega)+f\), where \(f\) is a given function. Note that the minimization problem (2.49) is a convex minimization problem under a convex constraint, hence it has at most one minimizer (it is not too hard to show that the minimum is achieved, hence there actually is a unique minimizer).

An admissible function for (2.49) has two options at each point : to touch the obstacle or not (and typically uses both possibilities). If \(h\) is the optimizer, the set \(\{x \in \Omega \mid h(x)=\psi(x)\) q.e. \(\}\) is closed and called the coincidence set or the contact set. It is unknown (part of the problem), and its boundary is called a "free boundary." The obstacle problem thus belongs to the class of so-called free-boundary problems, cf. [Fri].

Trying to compute the Euler-Lagrange associated to this problem by perturbing \(h\) by a small function, one is led to two possibilities depending on whether \(h=\psi\) or \(h>\psi\). In a region where \(h>\psi\), one can do infinitesimal variations of \(h\) of the form \((1-t) h+t v\) with \(v\), say, smooth (this still gives an admissible function, i.e. lying above the obstacle, as soon as \(t\) is small enough) which shows that \(\Delta h=0\) there (since the "functional" derivative of the Dirichlet energy is the Laplacian). In the set where \(h=\psi\), only variations of the same form \((1-t) h+t v\) but with \(v \geq \psi\) (equivalent to \(v \geq h\) there!) and \(t \geq 0\) provide admissible functions, and this only leads to an inequality \(-\Delta h \geq 0\) there. These two pieces of information can be grouped in the following more compact form:
\[
\text { for all } v \text { in } H_{0}^{1} \text { such that } v \geq \psi \text { q.e., } \int_{\Omega} \nabla h \cdot \nabla(v-h) \geq 0 \text {. }
\]
This relation is called a variational inequality, and it uniquely characterizes the solution to (2.49), in particular the coincidence set is completely determined as part of the solution.

In Fig. 2.2 below, we describe a few instances of solutions to one-dimensional obstacle problems, and in Fig. 2.3 to higher dimensional obstacle problems.

\begin{figure}
\includegraphics[alt={},max width=\textwidth]{https://cdn.mathpix.com/cropped/2dc3ac62-ec3d-49f7-8ef7-ddd579cb3e1e-033.jpg?height=687&width=838&top_left_y=565&top_left_x=487}
\captionsetup{labelformat=empty}
\caption{Figure 2.2. The coincidence set for a one-dimensional obstacle problem}
\end{figure}

\begin{figure}
\includegraphics[alt={},max width=\textwidth]{https://cdn.mathpix.com/cropped/2dc3ac62-ec3d-49f7-8ef7-ddd579cb3e1e-033.jpg?height=635&width=778&top_left_y=1441&top_left_x=631}
\captionsetup{labelformat=empty}
\caption{Figure 2.3. A higher-dimensional obstacle problem}
\end{figure}

The regularity theory of the solutions to obstacle problems and of their coincidence sets has been developed for many years, culminating with the work of

Caffarelli (for a review see Caff). This sophisticated PDE theory shows, for example, that the solution \(h\) is as regular as \(\psi\) up to \(C^{1,1}\) [Fre]. The boundary \(\partial \Sigma\) of the coincidence set is \(C^{1, \alpha}\) except for cusps [Caff]. These are points of \(\partial \Sigma\) at which, locally, the coincidence set can fit in the region between two parallel planes separated by an arbitrarily small distance (the smallness of the neighborhood depends of course on this desired distance). Fig. 2.4 gives examples of coincidence sets, one regular one, and one with cusps.

\begin{figure}
\includegraphics[alt={},max width=\textwidth]{https://cdn.mathpix.com/cropped/2dc3ac62-ec3d-49f7-8ef7-ddd579cb3e1e-034.jpg?height=320&width=1109&top_left_y=790&top_left_x=592}
\captionsetup{labelformat=empty}
\caption{Figure 2.4. Examples of coincidence sets}
\end{figure}

Moreover, if \(\psi\) is \(C^{1,1}\), since \(\nabla h\) is continuous, the graph of \(h\) must leave the coincidence set tangentially. This formally leads to the following system of equations, where \(\omega\) denotes the coincidence set :
\[
\begin{cases}-\Delta h=0 & \text { in } \Omega \backslash \omega \\ h=\psi & \text { in } \omega \\ \frac{\partial h}{\partial \nu}=\frac{\partial \psi}{\partial \nu} & \text { on } \partial \omega \\ h=0 & \text { on } \Omega .\end{cases}
\]
This relation cannot be made rigorous in all cases, because \(\omega\) is not an open domain, however it gives the right intuition and is correct when \(\omega\) is nice enough. Note that on the boundary of \(\Omega \backslash \omega\) we must have a Dirichlet condition \(h=\psi\), together with a Neumann condition \(\frac{\partial h}{\partial \nu}=\frac{\partial \psi}{\partial \nu}\). These two boundary conditions make what is called an overdetermined problem and this overdetermination explains why there is only one possible coincidence set.

\subsection*{2.5.2 Connection between the two problems}

The problem we examined, that of the minimization of \(I\), is phrased in the whole space, and not in a bounded domain. While the minimization problem (2.49) may not have a meaning over all \(\mathbb{R}^{d}\) (because the integral might not converge), the corresponding variational inequality (2.50) can still be given a meaning over \(\mathbb{R}^{d}\) as follows : given \(\psi \in H_{\text {loc }}^{1}\left(\mathbb{R}^{d}\right)\) solve for \(h\) such that
\[
h \geq \psi \text { q.e. and } \forall v \in \mathcal{K}, \quad \int_{\mathbb{R}^{d}} \nabla h \cdot \nabla(v-h) \geq 0
\]
where
\[
\mathcal{K}=\left\{H_{\text {loc }}^{1}\left(\mathbb{R}^{d}\right) \text { such that } v-h \text { has bounded support and } v \geq \psi \text { q.e. }\right\} .
\]
Solving this is in fact equivalent to the statement that for every \(R>0, h\) is the unique solution to
\[
\min \left\{\int_{B_{R}}|\nabla v|^{2}, v \in H^{1}\left(B_{R}\right), v-h \in H_{0}^{1}\left(B_{R}\right), v \geq \psi \text { in } B_{R}\right\},
\]
which replaces (2.49). The problem (2.51) is easily seen to have a unique solution : if there are two solutions \(h_{1}\) and \(h_{2}\) it suffices to apply (2.51) for \(h_{1}\), with \(h_{2}\) as a test-function, and then reverse the roles of the two and add the two relations to obtain \(h_{1}=h_{2}\).

Let us now compare the two problems side by side :
Equilibrium measure. \(\mu_{0}\) is characterized by the relations
\[
\left\{\begin{array}{l}
h^{\mu_{0}}+\frac{V}{2} \geq c \quad \text { quasi everywhere } \\
h^{\mu_{0}}+\frac{V}{2}=c \quad \text { q.e. in the support of } \mu_{0} .
\end{array}\right.
\]

\section*{Obstacle problem.}
\[
\begin{cases}h \geq \psi & \text { q.e. } \\ h=\psi & \text { q.e. in the coincidence set }\end{cases}
\]

It is then not surprising to expect a correspondence between the two settings, once one chooses the obstacle to be \(\psi=c-\frac{V}{2}\).

Proposition 2.22 (Equivalence between the minimization of \(I\) and the obstacle problem). Assume \(d \geq 2, V\) is continuous and satisfies (A2). If \(\mu_{0}\) is the equilibrium measure associated to the potential \(V\) as in Theorem 2.1, then its potential \(h^{\mu_{0}}\), as defined in (2.16), is the unique solution to the obstacle problem with obstacle \(\psi=c-\frac{V}{2}\) in the sense of (2.51). If in addition \(V \in C^{1,1}\) then \(\mu_{0}=\left(\frac{1}{2} \Delta V\right) \mathbf{1}_{\omega}\).

Note that the converse might not be true, because a solution of the obstacle problem can fail to provide a probability measure, however it does in general when shifting \(c\) appropriately.

When one works on a bounded domain, this result can be obtained by observing that the problem of minimizing \(I\) and that of minimizing (2.49) are essentially convex duals of each other (see Bre BrSer ). When working in an infinite domain, the correspondence is probably folklore and could also be worked out by convex duality, but we were not able to find it completely written in the literature, except for [HenMa] who follow a slightly different formulation. Here, for the proof, we follow the approach of [ASZ] where the result is established in dimension 2 for the particular case of \(V\) quadratic (but with more general constraints), the adaptation to any dimension and to general \(V\) 's is not difficult.

Proof. Step 1. We show that \(\nabla h^{\mu_{0}}\) is in \(L_{\text {loc }}^{2}\left(\mathbb{R}^{d}, \mathbb{R}^{d}\right)\). It is a consequence of the fact that \(I\left(\mu_{0}\right)<\infty\) hence, in view of the assumptions on \(V, \iint g(x-\) \(y) d \mu_{0}(x) d \mu_{0}(y)\). In the case \(d \geq 3\), it can be proven that this implies \(\nabla h^{\mu_{0}} \in\) \(L^{2}\left(\mathbb{R}^{d}\right)\) for example by using the Fourier transform, first approximating \(\mu_{0}\) by smooth measures, and combining Corollary 5.10 and Theorem 7.9 in LiLo].

In the case \(d=2\), we need to consider a reference probability measure \(\bar{\mu}\) for which \(h^{\bar{\mu}}\) is \(C_{\text {loc }}^{1}\left(\mathbb{R}^{2}\right)\). It suffices to consider for example \(\bar{\mu}=\frac{1}{\pi} \mathbf{1}_{B_{1}}\), the circle law, for which \(h^{\bar{\mu}}\) is radial and can be computed explicitly. Then, let us consider \(\rho=\mu_{0}-\bar{\mu}\). Using the fact that \(\int d \rho=0, \rho\) is compactly supported, and \(\iint g(x-\) \(y) d \mu(x) d \mu(y)<\infty\) holds for both \(\mu=\mu_{0}\) and \(\mu=\bar{\mu}\), we have the following statement
\[
\iint_{\mathbb{R}^{2} \times \mathbb{R}^{2}}-\log |x-y| d \rho(x) d \rho(y)=\frac{1}{2 \pi} \int_{\mathbb{R}^{2}}\left|\nabla h^{\rho}(x)\right|^{2} d x,
\]
where \(h^{\rho}(x)=\int g(x-y) d \rho(y)\). Indeed, in the proof of [SaTo, Lemma 1.8] it is shown that
\[
\int_{\mathbb{R}^{2}} \int_{\mathbb{R}^{2}}-\log |x-y| d \rho(x) d \rho(y)=\frac{1}{2 \pi} \int_{\mathbb{R}^{2}}\left(\int_{\mathbb{R}^{2}} \frac{1}{|x-y|} d \rho(y)\right)^{2} d x
\]
and (2.54) follows, since \(\int_{\mathbb{R}^{2}} \frac{(x-y) d \rho(y)}{|x-y|^{2}}=-\nabla h^{\rho}(x)\) in the distributional sense. This shows that \(\nabla h^{\rho} \in L^{2}\left(\mathbb{R}^{2}\right)\) and thus, since \(h^{\bar{\mu}}\) is \(C_{\text {loc }}^{1}\left(\mathbb{R}^{2}\right)\), we deduce that \(\nabla h^{\mu_{0}}=\nabla h^{\rho}+\nabla h^{\bar{\mu}}\) is also in \(L_{\text {loc }}^{2}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)\), as desired.

Step 2. Let \(v\) be admissible in (2.51), i.e belong to \(\mathcal{K}\), and set \(\varphi=v-h^{\mu_{0}}\). If \(\varphi\) is smooth and compactly supported, then
\[
\int_{\mathbb{R}^{d}} \nabla h^{\mu_{0}} \cdot \nabla\left(v-h^{\mu_{0}}\right)=c_{d} \int_{\mathbb{R}^{d}} \varphi d \mu_{0} \geq 0 .
\]
Indeed, by (2.15), we know that \(h^{\mu_{0}}=\psi\) q.e. in the support of \(\mu_{0}\) and by assumption \(v \geq \psi\) q.e. in \(\mathbb{R}^{d}\). Hence \(\varphi\) is q.e. nonnegative on the support of \(\mu_{0}\) and the inequality (2.55) follows, since \(\mu_{0}\) does not charge sets of zero capacity. To obtain (2.55) for any \(v \in \mathcal{K}\), it suffices to show that the subset of \(\mathcal{K}\) consisting of \(v\) 's for which \(v-h^{\mu_{0}}\) is smooth and compactly supported is dense in \(\mathcal{K}\) for the topology of \(H^{1}\). Fix some \(v\) in the admissible set and \(R>1\) such that \(v-h^{\mu_{0}}\) is supported in \(B_{R / 2}\). Let \(\eta_{\varepsilon}\) be a standard mollifier and \(\chi_{R}\) a smooth function supported in \(B_{2 R}\) with \(0 \leq \chi_{R} \leq 1\) and \(\chi_{R} \equiv 1\) in \(B_{R}\). One may check that
\[
v_{\varepsilon, \delta}=h^{\mu_{0}}+\left(v-h^{\mu_{0}}\right) * \eta_{\varepsilon} \delta \chi_{R}
\]
satisfies that \(v_{\varepsilon, \delta}-h^{\mu_{0}}\) is smooth and approximates \(v\) arbitrarily well in \(H^{1}\) when \(\delta\) is small enough, and is \(\geq \psi\) when \(\varepsilon\) is chosen small enough relative to \(\delta\). This concludes the proof of (2.55).

Step 3. We prove the statements about \(\mu_{0}\). First, since the coincidence set \(\omega\) is closed, its complement is open, and the function \(h^{\mu_{0}}\) is harmonic on that set. One
can note also that in view of (2.15) and the definition of the coincidence set \(\omega\), the support of \(\mu_{0}\) is included in \(\omega\) up to a set of capacity 0.

If we assume that \(V \in C_{\text {loc }}^{1,1}\), then by Frehse's regularity theorem mentioned above, it follows that \(h^{\mu_{0}}\) is also \(C_{\text {loc }}^{1,1}\). In particular \(h^{\mu_{0}}\) is continuous, and so is \(V\), so the relations (2.15) hold pointwise and not only q.e. This means that we have
\[
h^{\mu_{0}}+\frac{1}{2} V=c \quad \text { on } \omega
\]
and \(\operatorname{Supp}\left(\mu_{0}\right) \subset \omega\). Also \(C_{\text {loc }}^{1,1}=W_{\text {loc }}^{2, \infty}\) hence \(\Delta h^{\mu_{0}}\) and \(\Delta V\) both make sense as \(L_{\text {loc }}^{\infty}\) functions, and it suffices to determine \(\mu_{0}\) up to sets of measure 0. We already know that \(\mu_{0}=0\) in the complement of \(\omega\) since \(h^{\mu_{0}}\) is harmonic there, and it suffices to determine it in \(\stackrel{\circ}{\omega}\). But taking the Laplacian on both sides of (2.56), since \(\mu_{0}=-\frac{1}{c_{d}} \Delta h^{\mu_{0}}\), one finds
\[
\mu_{0}=\frac{1}{2 c_{d}} \Delta V \text { in } \stackrel{\circ}{\omega},
\]
and the results follows. \(\square\)

By definition of \(\zeta\) (2.36), we have that
\[
\left\{x \in \mathbb{R}^{d} \mid \zeta(x)=0\right\}=\omega .
\]
Since \(\mu_{0}\) is a compactly supported probability measure, we have that \(h^{\mu_{0}}=\int g(x-\) \(y) d \mu_{0}(y)\) asymptotically behaves like \(g(x)\) as \(|x| \rightarrow \infty\). Since \(h^{\mu_{0}}+\frac{1}{2} V=c\) q.e. in \(\omega\) and since (A2) holds, it follows that \(\omega\) must be a bounded, hence compact, set.

We have seen that \(\omega\) contains, but is not always equal to, the support of \(\mu_{0}\). The latter is called the droplet in [HenMa], where similar results to this proposition are established. There, it is also discussed how \(\operatorname{Supp}\left(\mu_{0}\right)\) differs from \(\omega\) (they are equal except at "shallow points", cf. definition there).

Remark 2.23 (Note on dimension one). For \(d=1\) and \(g=-\log |\cdot|\), as seen before \(h^{\mu_{0}}\) solves
\[
-\Delta^{1 / 2} h^{\mu_{0}}=c_{1} \mu_{0},
\]
and the equivalent of the obstacle problem is instead a fractional obstacle problem for which a good theory also exists [CSS]. One could also write the analogue of Proposition 2.22

We have seen how the correspondence between the minimization of \(I\) and the obstacle problem thus allows, via the regularity theory of the obstacle problem, to identify the equilibrium measure in terms of \(V\) when the former is regular enough. The known techniques on the obstacle problem Caff also allow for example to analyze the rate at which the solution leaves the obstacle (they say it is subquadratic), which gives us information on the size of the function \(\zeta\), defined in (2.36).

\subsection*{2.6 Large deviations for the Coulomb gas with temperature}

At this point, we know the \(\Gamma\)-convergence of \(\frac{1}{n^{2}} H_{n}\) and its consequence, Theorem 2.2 for ground states of the Coulomb gas. In this section, we turn for the first time to states with temperature and derive rather easy consequences of the previous sections on the Gibbs measure, which we recall is defined by
\[
d \mathbb{P}_{n, \beta}\left(x_{1}, \ldots, x_{n}\right):=\frac{1}{Z_{n, \beta}} e^{-\frac{\beta}{2} H_{n}\left(x_{1}, \ldots, x_{n}\right)} d x_{1} \ldots d x_{n}
\]
with
\[
Z_{n, \beta}=\int e^{-\frac{\beta}{2} H_{n}\left(x_{1}, \ldots, x_{n}\right)} d x_{1} \ldots d x_{n}
\]
Pushing \(\mathbb{P}_{n, \beta}\) forward by the map \(\left(x_{1}, \ldots, x_{n}\right) \mapsto \frac{1}{n} \sum_{i=1}^{n} \delta_{x_{i}}\), we may view it as a probability measure on \(\mathcal{P}\left(\mathbb{R}^{d}\right)\), called the Gibbs measure at (inverse) temperature \(\beta\). Note that considering \(\beta\) that depends on \(n\) can correspond to other temperature regimes (very high or very low temperatures) and is also interesting.

Formally, taking \(\beta=+\infty\) above reduces to the study to the minimizers of \(H_{n}\), whose behavior when \(n \rightarrow+\infty\) we already established (weak convergence of the empirical measure to the equilibrium measure \(\mu_{0}\) ). For \(\beta<+\infty\) we will see that the behavior of a "typical" configuration" \(\left(x_{1}, \ldots, x_{n}\right)\) under the measure \(\mathbb{P}_{n, \beta}\) is not very different, and we can even characterize the probability of observing a "non-typical" configuration. The sense given to "typical" and "non-typical" will be that of the theory of large deviations, which we first briefly introduce. For more reference, one can see the textbooks [DenH, DS , DZ.

Definition 2.24 (Rate function). Let \(X\) be a metric space (or a topological space). A rate function is a l.s.c. function \(I: X \rightarrow[0,+\infty]\), it is called a "good rate function" if its sub-level sets \(\{x, I(x) \leq \alpha\}\) are compact (see Remark 2.2).

Definition 2.25 (Large deviations). Let \(\left\{P_{n}\right\}_{n}\) be a sequence of Borel probability measures on \(X\) and \(\left\{a_{n}\right\}_{n}\) a sequence of positive real numbers diverging to \(+\infty\). Let also \(I\) be a (good) rate function on \(X\). The sequence \(\left\{P_{n}\right\}_{n}\) is said to satisfy a large deviation principle (LDP) at speed \(a_{n}\) with (good) rate function \(I\) if for every Borel set \(E \subset X\) the following inequalities hold :
\[
-\inf _{\stackrel{\circ}{E}} I \leq \liminf _{n \rightarrow+\infty} \frac{1}{a_{n}} \log P_{n}(E) \leq \limsup _{n \rightarrow+\infty} \frac{1}{a_{n}} \log P_{n}(E) \leq-\inf _{\bar{E}} I
\]
where \(\stackrel{\circ}{E}\) (resp. \(\bar{E}\) ) denotes the interior (resp. the closure) of \(E\) for the topology of \(X\).

Formally, it means that \(P_{n}(E)\) should behave roughly like \(e^{-a_{n} \inf _{E} I}\). The rate function \(I\) is the rate of exponential decay of the probability of rare events, and the events with larger probability are the ones on which \(I\) is smaller.

Remark 2.26. At first sight, Definition 2.25 looks very close to the \(\Gamma\)-convergence
\[
\frac{\log p_{n}}{a_{n}} \stackrel{\Gamma}{\rightarrow}-I
\]
where \(p_{n}\) is the density of the measure \(P_{n}\). However, in general there is no equivalence between the two concepts. For example, in order to estimate the quantity
\[
\log P_{n}(E)=\log \int_{E} p_{n}(x) d x
\]
it is not sufficient to know the asymptotics of \(p_{n}\), one really also needs to know the size of the volume element \(\int_{E} d x\), which plays a large role in large deviations and usually comes up as an entropy term. There are however some rigorous connections between \(\Gamma\)-convergence and LDP (see [Mar]).

We will need an additional assumption on \(V\) :
(A4) There exists \(\alpha>0\) such that
\[
\int_{\mathbb{R}^{d}} e^{-\alpha V(x)} d x<+\infty .
\]

We will also keep the other assumptions that \(V\) is continuous and (A2) holds, which ensure the existence of the equilibrium measure \(\mu_{0}\), and the \(\Gamma\)-convergence of \(\frac{H_{n}}{n^{2}}\) to \(I\). In dimension \(d=2\), the growth assumption (A2) \(\frac{V}{2}-\log \rightarrow+\infty\) ensures that the condition (A4) is also satisfied, however in dimension \(d \geq 3\) we need to assume (2.62), which is a slight strengthening of (A2), in order to avoid very slow divergence of \(V\) such as \(V(x) \sim \log \log x\) at infinity. Note in particular that (A4) ensures that the integral in (2.59) is convergent, hence \(Z_{n, \beta}\) well-defined, as soon as \(n\) is large enough.

We may now state the LDP for the Gibbs measure associated to the Coulomb gas Hamiltonian. This result is due to PeHi (in dimension 2), BG (in dimension 1) and BZ (in dimension 2) for the particular case of a quadratic potential (and \(\beta=2\) ), see also [Ber] for results in a more general (still determinantal) setting of multidimensional complex manifolds. CGZ recently treated more general singular \(g\) 's and \(V\) 's. We present here the proof for the Coulomb gas in any dimension and general potential, which is not more difficult.

Theorem 2.3 (Large deviations principle for the Coulomb gas at speed \(n^{2}\) ). Assume \(V\) is continuous and satisfies (A2) and (A4). For any \(\beta>0\), the sequence \(\left\{\mathbb{P}_{n, \beta}\right\}_{n}\) of probability measures on \(\mathcal{P}\left(\mathbb{R}^{d}\right)\) satisfies a large deviations principle at speed \(n^{2}\) with good rate function \(\frac{\beta}{2} \hat{I}\) where \(\hat{I}=I-\min _{\mathcal{P}\left(\mathbb{R}^{d}\right)} I=I-I\left(\mu_{0}\right)\). Moreover
\[
\lim _{n \rightarrow+\infty} \frac{1}{n^{2}} \log Z_{n, \beta}=-\frac{\beta}{2} I\left(\mu_{0}\right)=-\frac{\beta}{2} \min _{\mathcal{P}\left(\mathbb{R}^{d}\right)} I .
\]

Here of course, the underlying topology is still that of weak convergence on \(\mathcal{P}\left(\mathbb{R}^{d}\right)\).

The heuristic reading of the LDP is that
\[
\mathbb{P}_{n, \beta}(E) \approx e^{-\frac{\beta}{2} n^{2}\left(\min _{E} I-\min I\right)} .
\]
As a consequence, the only likely configurations of points (under \(\mathbb{P}_{n, \beta}\) ) are those for which the empirical measures \(\mu_{n}=\frac{1}{n} \sum_{i=1}^{n} \delta_{x_{i}}\) converge to \(\mu=\mu_{0}\), for otherwise \(I(\mu)>I\left(\mu_{0}\right)\) by uniqueness of the minimizer of \(I\), and the probability decreases exponentially fast according to (2.64). Thus, \(\mu_{0}\) is not only the limiting distribution of minimizers of \(H_{n}\), but also the limiting distribution for all "typical" (or likely) configurations, at finite temperature. Moreover, we can estimate the probability under \(\mathbb{P}_{n, \beta}\) of the "non-typical" configurations and see that it has exponential decay at speed \(n^{2}\). Recall that the cases of the classic random matrix ensembles GOE, GUE and Ginibre correspond respectively to \(d=1, \beta=1,2\) and \(V(x)=x^{2}\), and \(d=2, \beta=2\), and \(V(x)=|x|^{2}\). The corresponding equilibrium measures were given in Example 2 above. As a consequence of Theorem 2.3, we have a proof - modulo the fact that their laws are given by (1.15), (1.13) - that the distribution of eigenvalues (more precisely the spectral or empirical measure) has to follow Wigner's semi-circle law \(\mu_{0}=\frac{1}{2 \pi} \sqrt{4-x^{2}} \mathbf{1}_{|x|<2}\) for the GUE and GOE, and the circle law \(\mu_{0}=\frac{1}{\pi} \mathbf{1}_{B_{1}}\) for the Ginibre ensemble, in the sense of the LDP (which is in fact stronger than just establishing these laws). These are the cases originally treated in PeHi, BZ, BG.

In addition, knowing the partition function \(Z_{n, \beta}\) is important because it gives access to many physical quantities associated to the system (for e.g. by differentiating \(Z_{n, \beta}\) with respect to \(\beta\) yields the average energy, etc), see statistical mechanics textbooks such as [Huan]. In particular \(-\frac{2}{\beta} \log Z_{n, \beta}\) in our context is physically the free energy of the system, and the existence of a limit for \(\frac{1}{n} \log Z_{n, \beta}\) (or for the free energy per particle) is called the existence of thermodynamic limit. For the one-dimensional log gas, the value of \(Z_{n, \beta}\) is known explicitly for all \(\beta>0\) when \(V(x)=x^{2}\) via the exact computation of the integral in (2.59), which uses so-called Selberg integrals (see e.g. [Me]). For more general \(V\) 's an expansion in \(n\) to any order is also known BoGui. In dimension 2 however, no equivalent of the Selberg integral exists and the exact value of \(Z_{n, \beta}\) is only known for the Ginibre case \(\beta=2\) and \(V(x)=|x|^{2}\) (there are a few other exceptions). In dimension \(d \geq 3\), we know of no such explicit computation or expansion.

Proof of the theorem. The intuition behind the LDP might be that since the sequence \(\frac{1}{n^{2}} H_{n} \Gamma\)-converges to \(I\), we should have
\[
\mathbb{P}_{n, \beta} \approx \frac{1}{Z_{n}} e^{-\frac{\beta}{2} n^{2} I}
\]
however such an approach is too naive to work directly, for the reasons explained in Remark 2.26. We will use the \(\Gamma\)-convergence result in a more precise way, also estimating the size of the appropriate sets in configuration space.

Step 1. We first prove the large deviations upper bound, that is :
\[
\limsup _{n \rightarrow+\infty} \frac{\log \mathbb{P}_{n, \beta}(E)}{n^{2}} \leq-\inf _{\bar{E}} \hat{I}
\]
up to an estimate on \(\log Z_{n, \beta}\), then we will turn to the proof of the lower bound and get in passing the missing estimate on \(\log Z_{n, \beta}\).

Let us define \(\widehat{H}_{n}\left(x_{1}, \ldots, x_{n}\right)=H_{n}\left(x_{1}, \ldots, x_{n}\right)-\sqrt{n} \sum_{i=1}^{n} V\left(x_{i}\right)\). This amounts to changing \(V\) to \(\left(1-\frac{1}{\sqrt{n}}\right) V\) in the definition of \(H_{n}\). Of course, \(\frac{\widehat{H}_{n}}{n^{2}}\) still \(\Gamma\)-converges to \(I\), by the same proof as Proposition 2.8. We want to show that
\[
\liminf _{n \rightarrow+\infty} \inf _{E} \frac{\widehat{H}_{n}}{n^{2}} \geq \inf _{\bar{E}} I .
\]
We may assume that the left-hand side is finite, otherwise there is nothing to prove. Upon passing to a subsequence, suppose that \(\mu_{n}=\frac{1}{n} \sum_{i=1}^{n} \delta_{x_{i}}\) is a minimizer (or almost minimizer) of \(\widehat{H_{n}}\) on \(E\), more precisely satisfies
\[
\lim _{n \rightarrow+\infty} \frac{\widehat{H}_{n}\left(\mu_{n}\right)}{n^{2}}=\liminf _{n \rightarrow+\infty} \inf _{E} \frac{\widehat{H}_{n}}{n^{2}} .
\]
By applying Lemma 2.21 (applied to \(\widehat{H_{n}}\) instead of \(H_{n}\) but this induces no change), the sequence \(\left\{\mu_{n}\right\}_{n}\) is tight and has a subsequence which converges to some \(\mu\) in the sense of weak convergence in \(\mathcal{P}\left(\mathbb{R}^{d}\right)\). Then by the \(\Gamma\)-convergence of \(\frac{\widehat{H}_{n}}{n^{2}}\) to \(I\), it follows that
\[
\liminf _{n \rightarrow+\infty} \frac{\widehat{H}_{n}\left(\mu_{n}\right)}{n^{2}} \geq I(\mu) \geq \inf _{\bar{E}} I
\]
and (2.66) is proven. In particular, (2.66) implies that \(\frac{1}{n^{2}} \widehat{H}_{n} \geq \inf _{\bar{E}} I+o(1)\) on \(E\), the \(o(1)\) being uniform on \(E\). Inserting this inequality into the definition of \(\mathbb{P}_{n, \beta}\), one gets
\[
\begin{aligned}
\mathbb{P}_{n, \beta}(E) \leq \frac{1}{Z_{n, \beta}} \int e^{-\frac{\beta}{2} n^{2} \inf _{\bar{E}} I+o\left(n^{2}\right)} & e^{-\frac{\beta}{2} \sqrt{n} \sum_{i=1}^{n} V\left(x_{i}\right)} d x_{1} \ldots d x_{n} \\
& =\frac{1}{Z_{n, \beta}} e^{-\frac{\beta}{2} n^{2}\left(\inf _{\bar{E}} I+o(1)\right)}\left(\int_{\mathbb{R}^{d}} e^{-\frac{\beta}{2} \sqrt{n} V(x)} d x\right)^{n} .
\end{aligned}
\]
The last integral in the right-hand side is bounded by a constant for \(n\) large enough by the assumption (A4). Hence, taking the logarithm of both sides, we find
\[
\log \mathbb{P}_{n, \beta}(E) \leq-\log Z_{n, \beta}-\frac{\beta}{2} n^{2} \inf _{\bar{E}} I+o\left(n^{2}\right)+O(n) \quad \text { as } n \rightarrow+\infty,
\]
and the lim sup of (2.68) when \(n \rightarrow+\infty\) gives, for each \(E \subset \mathcal{P}\left(\mathbb{R}^{d}\right)\)
\[
\limsup _{n \rightarrow+\infty} \frac{1}{n^{2}} \log \mathbb{P}_{n, \beta}(E) \leq \limsup _{n \rightarrow+\infty}\left(-\frac{1}{n^{2}} \log Z_{n, \beta}\right)-\frac{\beta}{2} \inf _{\bar{E}} I .
\]

This is not exactly the large deviations upper bound relation, because we cannot yet bound the term \(-\frac{1}{n^{2}} \log Z_{n, \beta}\). However, by taking \(E\) to be the whole space \(\mathcal{P}\left(\mathbb{R}^{d}\right)\) in (2.68), we already get that
\[
\frac{1}{n^{2}} \log Z_{n, \beta} \leq-\frac{\beta}{2} I\left(\mu_{0}\right)+o(1) \quad \text { as } \quad n \rightarrow+\infty .
\]

Step 2. We prove the large deviations lower bound. Let \(\mu\) be in the interior \(\stackrel{\circ}{E}\). By the \(\Gamma\)-lim sup result of Proposition 2.8, there exists a sequence of \(n\)-tuples \(\left(x_{1}, \ldots, x_{n}\right)\) such that the empirical measures \(\frac{1}{n} \sum_{i=1}^{n} \delta_{x_{i}}\) converges weakly to \(\mu\) and
\[
\limsup _{n \rightarrow+\infty} \frac{H_{n}}{n^{2}}\left(x_{1}, \ldots, x_{n}\right) \leq I(\mu) .
\]
Moreover, in the construction for the \(\Gamma\)-limsup made in Step 2 of the proof of Proposition 2.8, the balls \(B\left(x_{i}, \frac{4 \lambda}{n^{1 / d}}\right)\) were disjoint. Consequently, if \(\left(y_{1}, \ldots, y_{n}\right)\) is such that for each \(i=1 \ldots n\), the point \(y_{i}\) is in the (Euclidean) ball \(B\left(x_{i}, \frac{\lambda}{n^{1 / d}}\right)\), then the same will hold with \(2 \lambda\) instead of \(4 \lambda\), and one can check that the proof carries through in the same way, yielding that the empirical measure \(\frac{1}{n} \sum_{i=1}^{n} \delta_{y_{i}}\) converges weakly to \(\mu\) and we have
\[
\limsup _{n+\infty} \frac{H_{n}}{n^{2}}\left(y_{1}, \ldots, y_{n}\right) \leq I(\mu) .
\]
This is helpful because it shows that there are configurations whose Hamiltonian is not too large (the upper bound (2.72) holds) and, as shown below, that these configurations occupy enough volume in phase space to contribute significantly to the partition function \(Z_{n, \beta}\). Denote by \(\mathcal{V}\) the set
\[
\mathcal{V}:=\bigcup_{\sigma \in \mathbb{S}_{n}} \prod_{i=1}^{n} B\left(x_{\sigma(i)}, \frac{\lambda}{n^{1 / d}}\right)
\]
where \(\mathbb{S}_{n}\) is the set of all permutations of \(\{1, \cdots, n\}\). Since the Hamiltonian \(H_{n}\) is symmetric, it is invariant under the action of permutation of points in phase space. Thus, in view of (2.72), we have
\[
\limsup _{n+\infty} \max _{\mathcal{V}} \frac{H_{n}}{n^{2}} \leq I(\mu) .
\]
Moreover, for \(n\) large enough the measures \(\frac{1}{n} \sum_{i=1}^{n} \delta_{y_{i}}\) (with \(\left(y_{1}, \ldots, y_{n}\right) \in \mathcal{V}\) ) are in \(E\), because \(\frac{1}{n} \sum_{i=1}^{n} \delta_{y_{i}}\) converges weakly to \(\mu \in \stackrel{\circ}{E}\). Therefore, we may write
\[
\begin{aligned}
\mathbb{P}_{n, \beta}(E) \geq \frac{1}{Z_{n, \beta}} \int_{\mathcal{V}} e^{-\frac{\beta}{2} H_{n}\left(x_{1}, \ldots, x_{n}\right)} d x_{1} \ldots d x_{n} & \\
& \geq \frac{|\mathcal{V}|}{Z_{n, \beta}} e^{-\frac{\beta}{2}\left(n^{2} I(\mu)+o\left(n^{2}\right)\right)} \text { as } n \rightarrow+\infty .
\end{aligned}
\]

We need to estimate the volume \(|\mathcal{V}|\) of \(\mathcal{V}\), and it is easy to see that (for a certain constant \(C\) depending only on the dimension)
\[
|\mathcal{V}|=n!\left(\frac{C \lambda^{d}}{n}\right)^{n}
\]
hence
\[
\log |\mathcal{V}|=\log n!-n \log n+O(n)=O(n),
\]
where we used that, by Stirling's formula, \(\log n!=n \log n+O(n)\). Taking the logarithm of (2.75) and inserting (2.76), one gets
\[
\frac{1}{n^{2}} \log \mathbb{P}_{n, \beta}(E) \geq-\frac{1}{n^{2}} \log Z_{n, \beta}-\frac{\beta}{2} I(\mu)+o(1) .
\]
Since this is true for any \(\mu \in \stackrel{\circ}{E}\), taking the supremum with respect to \(\mu \in \stackrel{\circ}{E}\) and the \(\liminf _{n \rightarrow+\infty}\) of (2.77) gives, for each \(E \subset \mathcal{P}\left(\mathbb{R}^{d}\right)\) :
\[
\liminf _{n \rightarrow+\infty} \frac{1}{n^{2}} \log \mathbb{P}_{n, \beta}(E) \geq \liminf _{n \rightarrow+\infty}\left(-\frac{1}{n^{2}} \log Z_{n, \beta}\right)-\frac{\beta}{2} \inf _{\underset{E}{\circ}} I .
\]
Moreover, choosing \(E=\mathcal{P}\left(\mathbb{R}^{d}\right)\) and \(\mu=\mu_{0}\) in (2.77), we obtain
\[
\frac{\log Z_{n, \beta}}{n^{2}} \geq-\frac{\beta}{2} I\left(\mu_{0}\right)+o(1) .
\]
Combining the two inequalities (2.70) and (2.79) we get the second part of the theorem, that is the thermodynamic limit at speed \(n^{2}\) :
\[
\lim _{n \rightarrow+\infty} \frac{\log Z_{n, \beta}}{n^{2}}=-\frac{\beta}{2} I\left(\mu_{0}\right)=-\frac{\beta}{2} \min _{\mathcal{P}\left(\mathbb{R}^{d}\right)} I .
\]
Finally, inserting (2.80) into (2.69) and (2.78) completes the proof of Theorem 2.3. \(\square\)

\section*{3 The next order behavior : splitting the Hamiltonian, first lower bound}

In Chapter 2, we examined the leading order behavior of the Hamiltonian \(H_{n}\) of the Coulomb gas, which can be summarized by :
\begin{itemize}
\item[-] The minimal energy \(\min H_{n}\) behaves like \(n^{2} \min I\), where \(I\) is the mean-field limit energy, defined on the set of probability measures of \(\mathbb{R}^{d}\).
\item[-] If each \(\left(x_{1}, \ldots, x_{n}\right)\) minimizes \(H_{n}\), the empirical measures \(\frac{1}{n} \sum_{i=1}^{n} \delta_{x_{i}}\) converge weakly to the unique minimizer \(\mu_{0}\) of \(I\), also known as Frostman's equilibrium measure, which can be characterized via an obstacle problem.
\item[-] This behavior also holds when \(\beta<+\infty\), except with a very small probability determined by a large deviation principle.
\end{itemize}
The following questions thus arise naturally :
\begin{itemize}
\item[1.] What lies beyond the term \(n^{2} I\left(\mu_{0}\right)\) in the asymptotic expansion of \(\min H_{n}\) as \(n \rightarrow+\infty\) and in the expansion of the partition function \(\log Z_{n, \beta}=\) \(\frac{\beta}{2} n^{2} I\left(\mu_{0}\right)+o\left(n^{2}\right)\) ? Is the next term of order \(n\) ?
\item[2.] What is the optimal microscopic distribution of the points ?
\end{itemize}
To study these questions, we wish to zoom or blow-up the configurations by the factor \(n^{1 / d}\) (the inverse of the typical distance between two points), so that the points are well-separated (typically with distance \(O(1)\) ), and find a way of expanding the Hamiltonian to next order.

Henceforth, we will keep the same notation as in Chapter 2 and in this chapter we will make the following assumptions: \(V\) is such that the unique Frostman equilibrium measure \(\mu_{0}\) exists (for example, as we saw it suffices to require that \(V\) is continuous and satisfies (A3)), and \(\mu_{0}\) is absolutely continuous with respect to the Lebesgue measure, with a density \(m_{0}(x)\) which is bounded above, or in \(L^{\infty}\left(\mathbb{R}^{d}\right)\). By abuse of notation, we will often write \(\mu_{0}(x)\) instead of \(m_{0}(x)\).

The results we present originate in SS7, RouSe, but we follow in large part the simplified approach of [PS], which is also valid for more general interactions than Coulomb.

\subsection*{3.1 Expanding the Hamiltonian}

The "splitting" of the Hamiltonian consists in an exact formula that separates the leading \(\left(n^{2}\right)\) order term in \(H_{n}\) from next order terms, by using the quadratic nature of the Hamiltonian.

The starting point is the following : given a configuration of points \(\left(x_{1}, \ldots, x_{n}\right) \in\) \(\left(\mathbb{R}^{d}\right)^{n}\), let us set \(\nu_{n}=\sum_{i=1}^{n} \delta_{x_{i}}\) (which is not a probability measure anymore, but merely a purely atomic Radon measure). Since we expect \(\frac{1}{n} \nu_{n}\) to converge to \(\mu_{0}\), let us expand \(\nu_{n}\) as
\[
\nu_{n}=n \mu_{0}+\left(\nu_{n}-n \mu_{0}\right) .
\]
The first term in the right-hand side gives the leading order, and the second one describes the fluctuation of \(\nu_{n}\) around it. Note that in contrast to the equilibrium measure \(\mu_{0}\) assumed to be a nice measure with a bounded density, the fluctuation \(\nu_{n}-n \mu_{0}\) is still singular, with an atom at each point of the configuration.

Inserting the splitting (3.1) into the definition of \(H_{n}\), one finds
\[
\begin{aligned}
H_{n}\left(x_{1}, \ldots, x_{n}\right) & =\sum_{i \neq j} g\left(x_{i}-x_{j}\right)+n \sum_{i=1}^{n} V\left(x_{i}\right) \\
& =\iint_{\Delta^{c}} g(x-y) d \nu_{n}(x) d \nu_{n}(y)+n \int V d \nu_{n} \\
& =n^{2} \iint_{\Delta^{c}} g(x-y) d \mu_{0}(x) d \mu_{0}(y)+n^{2} \int V d \mu_{0} \\
& +2 n \iint_{\Delta^{c}} g(x-y) d \mu_{0}(x) d\left(\nu_{n}-n \mu_{0}\right)(y)+n \int V d\left(\nu_{n}-n \mu_{0}\right) \\
& +\iint_{\Delta^{c}} g(x-y) d\left(\nu_{n}-n \mu_{0}\right)(x) d\left(\nu_{n}-n \mu_{0}\right)(y)
\end{aligned}
\]
We now recall that \(\zeta\) was defined in (2.36) by
\[
\zeta=h^{\mu_{0}}+\frac{V}{2}-c=\int g(x-y) d \mu_{0}(y)+\frac{V}{2}-c
\]
and that \(\zeta=0\) in \(\Sigma\), the support of \(\mu_{0}\) (with the assumptions we made, one can check that \(\zeta\) is continuous, so the q.e. relation can be upgraded to everywhere).

With the help of this we may rewrite the medium line in the right-hand side of (3.2) as
\[
\begin{aligned}
& 2 n \iint_{\triangle^{c}} g(x-y) d \mu_{0}(x) d\left(\nu_{n}-n \mu_{0}\right)(y)+n \int V d\left(\nu_{n}-n \mu_{0}\right) \\
& \quad=2 n \int\left(h^{\mu_{0}}+\frac{V}{2}\right) d\left(\nu_{n}-n \mu_{0}\right)=2 n \int(\zeta+c) d\left(\nu_{n}-n \mu_{0}\right) \\
& \quad \quad=2 n \int \zeta d \nu_{n}-2 n^{2} \int \zeta d \mu_{0}+2 n c \int d\left(\nu_{n}-n \mu_{0}\right)=2 n \int \zeta d \nu_{n}
\end{aligned}
\]
The last equality is due to the facts that \(\zeta \equiv 0\) on the support of \(\mu_{0}\) and that \(\nu_{n}\) and \(n \mu_{0}\) have the same mass \(n\). We also have to notice that since \(\mu_{0}\) has a \(L^{\infty}\) density with respect to the Lebesgue measure, it does not charge the diagonal △ (whose Lebesgue measure is zero) and we can include it back in the domain
of integration. By that same argument, one may recognize in the first line of the right-hand side of (3.2), the quantity \(n^{2} I\left(\mu_{0}\right)\), cf. (2.7).

We may thus rewrite (3.2) as
\[
\begin{aligned}
H_{n}\left(x_{1}, \ldots, x_{n}\right)=n^{2} I\left(\mu_{0}\right) & +2 n \sum_{i=1}^{n} \zeta\left(x_{i}\right) \\
& +\iint_{\triangle^{c}} g(x-y) d\left(\nu_{n}-n \mu_{0}\right)(x) d\left(\nu_{n}-n \mu_{0}\right)(y) .
\end{aligned}
\]
Note that this is an exact relation, valid for any configuration of points. The first term in the right-hand side gives the leading order, i.e. the energy of the equilibrium measure. In the second term, \(\zeta\) plays the role of an effective confining potential, which is active only outside of \(\Sigma\) (recall \(\zeta \geq 0\), and \(\zeta=0\) in \(\Sigma\) ). The last term in the right-hand side is the most interesting, it measures the discrepancy between the diffuse equilibrium measure \(\mu_{0}\) and the discrete empirical measure \(\frac{1}{n} \nu_{n}\). It is an electrostatic (Coulomb) interaction between a "negatively charged background" \(-n \mu_{0}\) and the \(n\) positive discrete charges at the points \(x_{1}, \ldots, x_{n}\). In the sequel, we will express this energy term in another fashion, and show that it is indeed a lower-order term.

To go further, we introduce \(h_{n}\), the potential generated by the distribution of charges \(\nu_{n}-n \mu_{0}\), defined by
\[
h_{n}:=g *\left(\nu_{n}-n \mu_{0}\right)=\int g(x-y) d\left(\nu_{n}-n \mu_{0}\right)(y) .
\]
In dimension \(d \geq 2\) this is equivalent to
\[
h_{n}=-c_{d} \Delta^{-1}\left(\nu_{n}-n \mu_{0}\right),
\]
and in dimension 1 to
\[
h_{n}=-c_{1} \Delta^{-1 / 2}\left(\nu_{n}-n \mu_{0}\right) .
\]

Note that \(h_{n}\) decays at infinity, because the charge distribution \(\nu_{n}-n \mu_{0}\) is compactly supported and has zero total charge, hence, when seen from infinity behaves like a dipole. More precisely, \(h_{n}\) decays like \(\nabla g\) at infinity, that is \(O\left(\frac{1}{r^{d-1}}\right)\) and its gradient \(\nabla h_{n}\) decays like the second derivative \(D^{2} g\), that is \(O\left(\frac{1}{r^{d}}\right)\) (in dimension 1, like \(1 / r\) and \(1 / r^{2}\) ). Formally, using Green's formula (or Stokes' theorem) and the definitions, one would like to say that, at least in dimension \(d \geq 2\),
\[
\begin{aligned}
\iint_{\triangle^{c}} g(x-y) d\left(\nu_{n}-n \mu_{0}\right)(x) d\left(\nu_{n}-n \mu_{0}\right) & (y)=\int h_{n} d\left(\nu_{n}-n \mu_{0}\right) \\
= & \int h_{n}\left(-\frac{1}{c_{d}} \Delta h_{n}\right) \approx \frac{1}{c_{d}} \int\left|\nabla h_{n}\right|^{2}
\end{aligned}
\]
This is the place where we really use for the first time in a crucial manner the Coulombic nature of the interaction kernel \(g\). Such a computation allows to replace
the sum of pairwise interactions of all the charges and "background" by an integral (extensive) quantity, which is easier to handle in some sense. However, (3.8) does not make sense because \(\nabla h_{n}\) fails to be in \(L^{2}\) due to the presence of Dirac masses. Indeed, near each atom \(x_{i}\) of \(\nu_{n}\), the vector-field \(\nabla h_{n}\) behaves like \(\nabla g\) and the integrals \(\int_{B(0, \eta)}|\nabla g|^{2}\) are divergent in all dimensions. Another way to see this is that the Dirac masses charge the diagonal △ and so \(\triangle^{c}\) cannot be reduced to the full space.

\subsection*{3.2 The truncation procedure and splitting formula}

In this section we give a rigorous meaning to the formal computation (3.8) and thus to (3.4). We restrict for now to the case of \(d \geq 2\). The case \(d=1\) will be dealt with in the next section.

Given \(\eta>0\), we truncate the potential \(g\) by setting
\[
f_{\eta}(x)=\max (g(x)-g(\eta), 0) .
\]
We note that \(\min (g, g(\eta))=g-f_{\eta}\), and observe that \(f_{\eta}\) solves
\[
-\Delta f_{\eta}=c_{d}\left(\delta_{0}-\delta_{0}^{(\eta)}\right)
\]
where \(\delta_{0}^{(\eta)}\) denotes the uniform measure of mass 1 on \(\partial B(0, \eta)\). Indeed, it is clear that \(-\Delta f_{\eta}-c_{d} \delta_{0}\) can only be supported on \(\partial B(0, \eta)\) and has to be uniform since \(f_{\eta}\) is radial. It then suffices to verify that it is a positive measure of mass 1, which is easily done by integrating against a test-function.

By analogy with (3.5)-(3.6), we may then define the truncated potential
\[
h_{n, \eta}(x)=h_{n}(x)-\sum_{i=1}^{n} f_{\eta}\left(x-x_{i}\right)
\]
and note that it solves
\[
-\Delta h_{n, \eta}=c_{d}\left(\sum_{i=1}^{n} \delta_{x_{i}}^{(\eta)}-n \mu_{0}\right) .
\]
This way, the truncation of the potential is simply equivalent to "smearing out" each Dirac charge uniformly onto the sphere of radius \(\eta\) centered at the charge.

We then have the right quantity to make sense of (3.8), as shown by the following exact formula :

Lemma 3.1. Let \(d \geq 2\), and \(\mu_{0}\) be a measure with a bounded density. For any configuration of distinct points \(\left(x_{1}, \ldots, x_{n}\right) \in\left(\mathbb{R}^{d}\right)^{n}, h_{n, \eta}\) being defined in (3.11), the following identity holds :
\[
\iint_{\triangle^{c}} g(x-y) d\left(\nu_{n}-n \mu_{0}\right)(x) d\left(\nu_{n}-n \mu_{0}\right)(y)=\lim _{\eta \rightarrow 0}\left(\frac{1}{c_{d}} \int_{\mathbb{R}^{d}}\left|\nabla h_{n, \eta}\right|^{2}-n g(\eta)\right) .
\]

Proof. Let us compute the right-hand side of this relation. Let us choose \(R\) so that all the points are in \(B(0, R-1)\) in \(\mathbb{R}^{d}\), and \(\eta\) small enough that \(2 \eta<\min _{i \neq j}\left|x_{i}-x_{j}\right|\). We note that \(f_{\eta}\) vanishes outside of \(B(0, \eta)\) thus \(h_{n, \eta}=h_{n}\) at distance \(\geq \eta\) from the points. By Green's formula and (3.11), we thus have
\[
\begin{aligned}
\int_{B_{R}}\left|\nabla h_{n, \eta}\right|^{2}=\int_{\partial B_{R}} h_{n} & \frac{\partial h_{n}}{\partial \nu}-\int_{B_{R}} h_{n, \eta} \Delta h_{n, \eta} \\
& =\int_{\partial B_{R}} h_{n} \frac{\partial h_{n}}{\partial \nu}+c_{d} \int_{B_{R}} h_{n, \eta}\left(\sum_{i=1}^{n} \delta_{x_{i}}^{(\eta)}-n \mu_{0}\right) .
\end{aligned}
\]
In view of the decay of \(h_{n}\) and \(\nabla h_{n}\) at infinity mentioned above, the boundary integral tends to 0 as \(R \rightarrow \infty\). We thus find
\[
\begin{aligned}
\int_{\mathbb{R}^{d}}\left|\nabla h_{n, \eta}\right|^{2}=c_{d} & \int_{\mathbb{R}^{d}} h_{n, \eta}\left(\sum_{i=1}^{n} \delta_{x_{i}}^{(\eta)}-n \mu_{0}\right) \\
& =c_{d} \int_{\mathbb{R}^{d}}\left(h_{n}-\sum_{i=1}^{n} f_{\eta}\left(x-x_{i}\right)\right)\left(\sum_{i=1}^{n} \delta_{x_{i}}^{(\eta)}-n \mu_{0}\right) .
\end{aligned}
\]
Since \(f_{\eta}\left(x-x_{i}\right)=0\) on \(\partial B\left(x_{i}, \eta\right)=\operatorname{Supp}\left(\delta_{x_{i}}^{(\eta)}\right)\) and outside of \(B\left(x_{i}, \eta\right)\), and since the balls \(B\left(x_{i}, \eta\right)\) are disjoint by choice of \(\eta\), we may write
\[
\int_{\mathbb{R}^{d}}\left|\nabla h_{n, \eta}\right|^{2}=c_{d} \int_{\mathbb{R}^{d}} h_{n}\left(\sum_{i=1}^{n} \delta_{x_{i}}^{(\eta)}-n \mu_{0}\right)-n c_{d} \int_{\mathbb{R}^{d}} \sum_{i=1}^{n} f_{\eta}\left(x-x_{i}\right) \mu_{0} .
\]
Let us now use (temporarily) the notation \(h_{n}^{i}(x)=h_{n}(x)-g\left(x-x_{i}\right)\) (for the potential generated by the distribution bereft of the point \(x_{i}\) ). The function \(h_{n}^{i}\) is regular near \(x_{i}\), hence \(\int h_{n}^{i} \delta_{x_{i}}^{(\eta)} \rightarrow h_{n}^{i}\left(x_{i}\right)\) as \(\eta \rightarrow 0\). It follows that
\[
\begin{aligned}
& c_{d} \int_{\mathbb{R}^{d}} h_{n}\left(\sum_{i=1}^{n} \delta_{x_{i}}^{(\eta)}-n \mu_{0}\right)-n c_{d} \int_{\mathbb{R}^{d}} \sum_{i=1}^{n} f_{\eta}\left(x-x_{i}\right) \mu_{0} \\
& =n c_{d} g(\eta)+c_{d} \sum_{i=1}^{n} h_{n}^{i}\left(x_{i}\right)-n c_{d} \int_{\mathbb{R}^{d}} h_{n} \mu_{0}+O\left(n^{2}\left\|\mu_{0}\right\|_{L^{\infty}}\right) \int_{B(0, \eta)}\left|f_{\eta}\right|+o_{\eta}(1) .
\end{aligned}
\]
We can check that
\[
\int_{B(0, \eta)}\left|f_{\eta}\right| \leq C \max \left(\eta^{2}, \eta^{2} \log \eta\right)
\]
according to whether \(d \geq 3\) or \(d=2\), because \(f_{\eta}\) is bounded by \(2|g|\). Thus
\[
\lim _{\eta \rightarrow 0} \frac{1}{c_{d}} \int_{\mathbb{R}^{d}}\left|\nabla h_{n, \eta}\right|^{2}-n g(\eta)=\sum_{i=1}^{n} h_{n}^{i}\left(x_{i}\right)-n \int_{\mathbb{R}^{d}} h_{n} \mu_{0} .
\]

Now, from the definitions it is easily seen that
\[
h_{n}^{i}\left(x_{i}\right)=\int_{\mathbb{R}^{d} \backslash\left\{x_{i}\right\}} g\left(x_{i}-y\right) d\left(\nu_{n}-n \mu_{0}\right)(y),
\]
from which it follows that
\[
\begin{aligned}
& \iint_{\triangle^{c}} g(x-y) d\left(\nu_{n}-n \mu_{0}\right)(x) d\left(\nu_{n}-n \mu_{0}\right)(y) \\
= & \sum_{i=1}^{n} \int_{\mathbb{R}^{d} \backslash\left\{x_{i}\right\}} g\left(x_{i}-y\right) d\left(\nu_{n}-n \mu_{0}\right)(y)-n \int_{\mathbb{R}^{d}} h_{n} \mu_{0}=\sum_{i=1}^{n} h_{n}^{i}\left(x_{i}\right)-n \int_{\mathbb{R}^{d}} h_{n} \mu_{0} .
\end{aligned}
\]
In view of (3.18), we conclude that the formula holds. \(\square\)

The quantity appearing in the right-hand side of (3.13) thus provides a way of computing \(\int|\nabla h|^{2}\) in a "renormalized" fashion, by truncating the divergent parts of \(\nabla h\) and subtracting off from \(\int|\nabla h|^{2}\) the expected divergence \(c_{d} g(\eta)\) corresponding to each point. We may write that near each point \(x_{i}\), we have
\[
h(x)=c_{d} g\left(x-x_{i}\right)+\varphi(x) \text { with } \varphi \text { of class } C^{1} .
\]
Thus \(\int_{B(p, \eta)^{c}}|\nabla h|^{2} \approx c_{d}^{2} \int_{B(p, \eta)^{c}}|\nabla g|^{2} \approx c_{d} g(\eta)\) as \(\eta \rightarrow 0\), which is the contribution that appears in the second term of the right-hand side in (3.13). We will sometimes call this quantity a "precursor to the renormalized energy" which will itself be defined in Chapter 4. The name renormalized energy originates in BBH where a related way of computing such integrals was first introduced in the context of two-dimensional Ginzburg-Landau vortices, based on cutting out holes instead of truncating. More precisely, if one uses the way of "renormalizing" of [BBH] as was originally done in [SS7], then one writes instead of (3.13)
\[
\begin{aligned}
\iint_{\triangle^{c}} g(x-y) d\left(\nu_{n}-n \mu_{0}\right) & (x) d\left(\nu_{n}-n \mu_{0}\right)(y) \\
& =\lim _{\eta \rightarrow 0}\left(\frac{1}{c_{d}} \int_{\mathbb{R}^{d} \backslash \cup_{i=1}^{n} B\left(x_{i}, \eta\right)}\left|\nabla h_{n}\right|^{2}-n g(\eta)\right) .
\end{aligned}
\]
The right-hand side is thus equal to that of (3.13).

Remark 3.2. When examining the proof, we see that one does not really need \(\mu_{0}\) to have bounded density, but only that \(\int_{B(x, \eta)} g(x-y) d \mu_{0}(y) \rightarrow 0\) as \(\eta \rightarrow 0\). A sufficient condition is for example that for any \(x, \mu_{0}(B(x, \eta))\) grows no faster than \(\eta^{\alpha}\) with \(\alpha>d-2\) so that \(g(\eta) \eta^{\alpha} \rightarrow 0\) as \(\eta \rightarrow 0\). This encompasses a whole class of singular measures, such as measures supported on a rectifiable \((d-1)\)-dimensional set.

Before stating the final formula, we want to blow-up at a scale where the points are well-separated. The convergence of the empirical measure of the \(n\) points to a fixed compactly supported measure suggests that there are typically \(n\) points in a bounded domain, so that the distance between two points should be of order \(n^{-1 / d}\). To get a \(O(1)\) distance, one thus has to change the scale by a factor \(n^{1 / d}\). We will use a ' (prime) symbol to denote the blown-up quantities :
\[
x^{\prime}:=n^{1 / d} x \text { for all } x \in \mathbb{R}^{d} \text {, in particular } x_{i}^{\prime}=n^{1 / d} x_{i} .
\]
Let us also define :
\[
h_{n}^{\prime}:=g *\left(\sum_{i=1}^{n} \delta_{x_{i}^{\prime}}-\mu_{0}^{\prime}\right), \text { so that } h_{n}^{\prime}\left(x^{\prime}\right)=n^{2 / d-1} h_{n}(x)
\]
where \(\mu_{0}^{\prime}\) is the blown-up measure associated to \(\mu_{0}\) :
\[
d \mu_{0}^{\prime}\left(x^{\prime}\right)=m_{0}(x) d x^{\prime}=m_{0}\left(x^{\prime} n^{-1 / d}\right) d x^{\prime} .
\]
Note that \(\mu_{0}^{\prime}\) has total mass \(n\). The function \(h_{n}^{\prime}\) is the potential generated by the blown-up distribution \(\sum_{i=1}^{n} \delta_{x_{i}^{\prime}}-\mu_{0}^{\prime}\) of support \(\Sigma^{\prime}=n^{1 / d} \Sigma\). As above, we define the truncated version of this potential
\[
h_{n, \eta}^{\prime}=h_{n}^{\prime}-\sum_{i=1}^{n} f_{\eta}\left(x-x_{i}^{\prime}\right),
\]
and of course we have
\[
-\Delta h_{n}^{\prime}=c_{d}\left(\sum_{i=1}^{n} \delta_{x_{i}^{\prime}}-\mu_{0}^{\prime}\right) \quad-\Delta h_{n, \eta}^{\prime}=c_{d}\left(\sum_{i=1}^{n} \delta_{x_{i}^{\prime}}^{(\eta)}-\mu_{0}^{\prime}\right) .
\]

The effect of the rescaling can be seen by a change of variables, indeed
\[
\int_{\mathbb{R}^{d}}\left|\nabla h_{n, n^{-1 / d} \eta}\right|^{2}=n^{1-2 / d} \int_{\mathbb{R}^{d}}\left|\nabla h_{n, \eta}^{\prime}\right|^{2},
\]
so that we have
\[
\begin{array}{r}
\lim _{\eta \rightarrow 0}\left(\int_{\mathbb{R}^{d}}\left|\nabla h_{n, \eta}\right|^{2}-n c_{d} g(\eta)\right)=\lim _{\eta \rightarrow 0}\left(\int_{\mathbb{R}^{d}}\left|\nabla h_{n, n^{-1 / d} \eta}\right|^{2}-n c_{d} g\left(n^{-1 / d} \eta\right)\right) \\
=\lim _{\eta \rightarrow 0}\left(n^{1-2 / d} \int_{\mathbb{R}^{d}}\left|\nabla h_{n, \eta}^{\prime}\right|^{2}-n c_{d} g\left(n^{-1 / d} \eta\right)\right)
\end{array}
\]
For \(d=2\), one has \(g\left(\eta n^{-1 / d}\right)=\frac{1}{2} \log n+g(\eta)\) whereas for \(d \geq 3, g\left(\eta n^{-1 / d}\right)=\) \(n^{1-2 / d} g(\eta)\). Consequently we get the following formulae for the change of scale on the expression of the precursor to the renormalized energy in (3.13) :
\[
\begin{aligned}
\lim _{\eta \rightarrow 0}\left(\int_{\mathbb{R}^{d}}\left|\nabla h_{n, \eta}\right|^{2}\right. & \left.-n c_{d} g(\eta)\right) \\
& =\lim _{\eta \rightarrow 0}\left(\int_{\mathbb{R}^{d}}\left|\nabla h_{n, \eta}^{\prime}\right|^{2}-n c_{d} g(\eta)\right)-\left(\frac{c_{2}}{2} n \log n\right) \mathbf{1}_{d=2} .
\end{aligned}
\]

Equation (3.4) and Lemma 3.1, together with (3.25) yield the first important conclusion :

Proposition 3.3 (Splitting formula). Let \(V\) be such that a unique equilibrium measure \(\mu_{0}\) exists, and \(\mu_{0}\) has an \(L^{\infty}\) density (or is as in Remark 3.2). For any \(n \geq 1\), for any configuration of distinct points \(x_{1}, \ldots, x_{n}\) in \(\mathbb{R}^{d}, d \geq 2\), the following identity holds :
\[
H_{n}\left(x_{1}, \ldots, x_{n}\right)=n^{2} I\left(\mu_{0}\right)+2 n \sum_{i=1}^{n} \zeta\left(x_{i}\right)+\left(-\frac{n}{2} \log n\right) \mathbf{1}_{d=2}+\frac{n^{1-2 / d}}{c_{d}} \mathcal{H}_{n}\left(x_{1}^{\prime}, \ldots, x_{n}^{\prime}\right),
\]
where \(\zeta\) is as in (2.36), \(x_{i}^{\prime}=n^{1 / d} x_{i}\), and \(\mathcal{H}_{n}\) is defined with the help of (3.21)-(3.22) by
\[
\mathcal{H}_{n}\left(x_{1}^{\prime}, \ldots, x_{n}^{\prime}\right)=\lim _{\eta \rightarrow 0}\left(\int_{\mathbb{R}^{d}}\left|\nabla h_{n, \eta}^{\prime}\right|^{2}-n c_{d} g(\eta)\right) .
\]

We emphasize that here again there is no error term, it is an equality for every \(n\) and every configuration. This formula was first established in [SS7] in dimension \(d=2\), and generalized (with the same proof) to higher dimension in RouSe.

Since \(\zeta\) plays no other role than confining the points to \(\Sigma\) (the support of \(\mu_{0}\) ), this formula shows that it suffices to analyze the behavior of \(\mathcal{H}_{n}\left(x_{1}^{\prime}, \ldots, x_{n}^{\prime}\right)\). We will show later that for good configurations (those that do not have too much energy) \(\mathcal{H}_{n}\left(x_{1}^{\prime}, \ldots, x_{n}^{\prime}\right)\) is proportional to \(n\), the number of points. We have thus separated orders in the expansion of \(H_{n}\) : after the leading order term \(n^{2} I\left(\mu_{0}\right)\) and an exceptional term \(-\frac{1}{2} n \log n\) in dimension 2, a next term of order \(n^{2-2 / d}\) appears.

The analysis of \(\mathcal{H}_{n}\left(x_{1}^{\prime}, \ldots, x_{n}^{\prime}\right)\) as \(n\) goes to infinity will be the object of Chapter 5, but prior to that we will introduce its limit \(\mathcal{W}\) in Chapter 4.

\subsection*{3.3 The case \(d=1\)}

With our choice of \(g(x)=-\log |x|\) in dimension 1, \(g\) is no longer the Coulomb kernel, so the formal computation (3.8) does not work. However \(g\) is the kernel of the half-Laplacian, and it is known that the half-Laplacian can be made to correspond to the Laplacian by adding one extra space dimension. In other words, we should imbed the one-dimensional space \(\mathbb{R}\) into the two-dimensional space \(\mathbb{R}^{2}\) and consider the harmonic extension of \(h_{n}\), defined in (3.5), to the whole plane. That extension will solve an appropriate Laplace equation, and we will reduce dimension 1 to a special case of dimension 2. This is the approach proposed in [SS8].

Let us now get more specific. Let us consider \(\mu_{0}\) the one-dimensional equilibrium measure associated to \(I\) (with \(g=-\log\) ) as in Theorem 2.1, and assume it
has an \(L^{\infty}\) density \(m_{0}(x)\) with respect to the (one-dimensional) Lebesgue measure (this happens for example when \(V(x)=x^{2}\), the corresponding equilibrium measure being the semi-circle law, cf. Example 2 in Chapter 2). We may now view \(\mu_{0}\) as a singular measure on \(\mathbb{R}^{2}\) by setting
\[
d \mu_{0}(x, y)=m_{0}(x) \delta_{\mathbb{R}}
\]
where \(\delta_{\mathbb{R}}\) is the measure of length on the real axis. More precisely, we define \(\delta_{\mathbb{R}}\) by its action against smooth test functions \(\varphi \in C_{c}^{0}\left(\mathbb{R}^{2}\right)\) by
\[
\left\langle\delta_{\mathbb{R}}, \varphi\right\rangle:=\int_{R} \varphi(x, 0) d x
\]
which makes \(\delta_{\mathbb{R}}\) a Radon measure on \(\mathbb{R}^{2}\), supported on the real axis. Given \(x_{1}, \ldots, x_{n} \in \mathbb{R}\), let us also identify them with the points \(\left(x_{1}, 0\right), \ldots,\left(x_{n}, 0\right)\) on the real axis of \(\mathbb{R}^{2}\). We may then define the potential \(h_{n}\) and the truncated potential \(h_{n, \eta}\) on \(\mathbb{R}^{2}\) by
\[
h_{n}=g *\left(\sum_{i=1}^{n} \delta_{\left(x_{i}, 0\right)}-n m_{0} \delta_{\mathbb{R}}\right) \quad h_{n, \eta}=g *\left(\sum_{i=1}^{n} \delta_{\left(x_{i}, 0\right)}^{(\eta)}-n m_{0} \delta_{\mathbb{R}}\right) .
\]
with \(g(x)=-\log |x|\) in \(\mathbb{R}^{2}\), which is nothing else than the harmonic extension to \(\mathbb{R}^{2}\), away from the real axis, of the potential \(h_{n}\) defined in dimension 1 in (3.5). This closely related to the Stieltjes transform, a commonly used object in Random Matrix Theory.

Viewed as a function in \(\mathbb{R}^{2}, h_{n}\) solves
\[
-\Delta h_{n}=c_{2}\left(\sum_{i=1}^{n} \delta_{\left(x_{i}, 0\right)}-n m_{0} \delta_{\mathbb{R}}\right) \quad \text { in } \mathbb{R}^{2}
\]
which is now a local equation, in contrast with (3.7). We then observe that, letting \(\nu_{n}=\sum_{i=1}^{n} \delta_{\left(x_{i}, 0\right)}\), we may also write
\[
H_{n}\left(x_{1}, \ldots, x_{n}\right)=\iint_{\triangle^{c} \subset \mathbb{R}^{2} \times \mathbb{R}^{2}} g(x-y) d \nu_{n}(x) d \nu_{n}(y)+\int_{\mathbb{R}^{2}} V d \nu_{n}
\]
where \(g\) is always \(-\log |x|\), and \(V\) is arbitrarily extended to \(\mathbb{R}^{2}\). This is thus formally the same as in dimension 2, so returning to the setting of Section 3.1 an viewing \(\nu_{n}\) and \(\mu_{0}\) as measures in \(\mathbb{R}^{2}\) thanks to (3.27), we may carry on with the proof of the splitting formula as in the case \(d=2\). We need to use the result of Remark 3.2, which applies because precisely \(\mu_{0}\) is a singular measure but absolutely continuous and with bounded density with respect to the Hausdorff measure on the real axis. The proof then goes through with no other change and yields the same first splitting formula
\[
H_{n}\left(x_{1}, \ldots, x_{n}\right)=n^{2} I\left(\mu_{0}\right)+2 n \sum_{i=1}^{n} \zeta\left(x_{i}\right)+\frac{1}{c_{2}}\left(\lim _{\eta \rightarrow 0} \int_{\mathbb{R}^{2}}\left|\nabla h_{n, \eta}^{\prime}\right|^{2}-n c_{2} g(\eta)\right) .
\]

Continuing on with the blow-up procedure, the natural change of scale is then
\[
x^{\prime}=n x \quad \mu_{0}^{\prime}\left(x^{\prime}\right)=m_{0}\left(x^{\prime} n^{-1}\right) \delta_{\mathbb{R}} \quad h_{n, \eta}^{\prime}\left(x^{\prime}\right)=g *\left(\sum_{i=1}^{n} \delta_{\left(x_{i}^{\prime}, 0\right)}^{(\eta)}-\mu_{0}^{\prime}\right),
\]
and thus in the computation analogous to (3.24) we obtain the term \(g\left(\eta^{\prime} n^{-1}\right)=\) \(\log n+g\left(\eta^{\prime}\right)\) which yields the formula for the change of scales
\[
\lim _{\eta \rightarrow 0}\left(\int_{\mathbb{R}^{2}}\left|\nabla h_{n, \eta}\right|^{2}-n c_{2} g(\eta)\right)=\lim _{\eta \rightarrow 0}\left(\int_{\mathbb{R}^{2}}\left|\nabla h_{n, \eta}^{\prime}\right|^{2}-n c_{2} g(\eta)\right)-c_{2} n \log n .
\]
We conclude with the following splitting formula for \(d=1\) :
Proposition 3.4. Let \(d=1\) and \(V\) be such that a unique equilibrium measure \(\mu_{0}\) minimizing \(I\) exists, and \(\mu_{0}\) has an \(L^{\infty}\) density. Then, for any \(n \geq 1\) and any configuration of distinct points \(x_{1}, \ldots, x_{n} \in \mathbb{R}\), the following identity holds :
\[
H_{n}\left(x_{1}, \ldots, x_{n}\right)=n^{2} I\left(\mu_{0}\right)+2 n \sum_{i=1}^{n} \zeta\left(x_{i}\right)-n \log n+\frac{1}{c_{2}} \mathcal{H}_{n}\left(x_{1}^{\prime}, \ldots, x_{n}^{\prime}\right),
\]
with \(\zeta\) as in (2.36), \(x_{i}^{\prime}=n x_{i}\), and
\[
\mathcal{H}_{n}\left(x_{1}^{\prime}, \ldots, x_{n}^{\prime}\right)=\lim _{\eta \rightarrow 0}\left(\int_{\mathbb{R}^{2}}\left|\nabla h_{n, \eta}^{\prime}\right|^{2}-n c_{2} g(\eta)\right)
\]
defined via (3.30).
There remains again to understand the term \(\mathcal{H}_{n}\), as before, except for the particularity that \(h_{n}^{\prime}\) solves :
\[
-\Delta h_{n}^{\prime}=c_{2}\left(\sum_{i=1}^{n} \delta_{\left(x_{i}^{\prime}, 0\right)}-\mu_{0}^{\prime} \delta_{\mathbb{R}}\right)
\]
with the extra \(\delta_{\mathbb{R}}\) term. In the rest of these notes, we will not expand much on the one-dimensional case. The main point is that with the above transformations, it can almost be treated like the two-dimensional case. The interested reader can refer to [SS8], and [PS] where we showed that this dimension extension approach can also be used to generalize all our study to the case of Riesz interaction potentials \(g(x)=|x|^{-s}\) with \(d-2 \leq s<d\), via the Caffarelli-Silvestre extension formula for fractional Laplacians.

\subsection*{3.4 Almost monotonicity of the truncation procedure}

In this section, we return to the Coulomb case with \(d \geq 2\) and we prove that applying the \(\eta\) truncation to the energy is essentially decreasing in \(\eta\). This is
natural since one may expect that smearing out the charges further and further should decrease their total interaction energy. All the results can easily be adapted to the one-dimensional logarithmic case, cf. PS.

Lemma 3.5 ( [PS]). Assume that \(\mu_{0}\) is a measure with a bounded density. For any \(n\), any \(x_{1}, \ldots, x_{n} \in \mathbb{R}^{d}\), and any \(1>\eta>\alpha>0\) we have
\[
-C n\left\|\mu_{0}\right\|_{L^{\infty} \eta} \leq\left(\int_{\mathbb{R}^{d}}\left|\nabla h_{n, \alpha}^{\prime}\right|^{2}-n c_{d} g(\alpha)\right)-\left(\int_{\mathbb{R}^{d}}\left|\nabla h_{n, \eta}^{\prime}\right|^{2}-n c_{d} g(\eta)\right)
\]
where \(C\) depends only on \(d\). Moreover, equality holds if \(\min _{i \neq j}\left|x_{i}^{\prime}-x_{j}^{\prime}\right| \geq 2 \eta\).
Proof. We first let \(f_{\alpha, \eta}:=f_{\alpha}-f_{\eta}\) and note that \(f_{\alpha, \eta}\) vanishes outside \(B(0, \eta)\), \(f_{\alpha, \eta} \leq 0\) and it solves (cf. (3.10))
\[
-\Delta f_{\alpha, \eta}=c_{d}\left(\delta_{0}^{(\eta)}-\delta_{0}^{(\alpha)}\right) .
\]
In view of (3.11), we have \(\nabla h_{n, \eta}^{\prime}=\nabla h_{n, \alpha}^{\prime}+\sum_{i=1}^{n} \nabla f_{\alpha, \eta}\left(x-x_{i}\right)\) and hence
\[
\begin{array}{r}
\int_{\mathbb{R}^{d}}\left|\nabla h_{n, \eta}^{\prime}\right|^{2}=\int_{\mathbb{R}^{d}}\left|\nabla h_{n, \alpha}^{\prime}\right|^{2}+\sum_{i, j} \int_{\mathbb{R}^{d}} \nabla f_{\alpha, \eta}\left(x-x_{i}\right) \cdot \nabla f_{\alpha, \eta}\left(x-x_{j}\right) \\
+2 \sum_{i=1}^{n} \int_{\mathbb{R}^{d}} \nabla f_{\alpha, \eta}\left(x-x_{i}\right) \cdot \nabla h_{n, \alpha}^{\prime} .
\end{array}
\]
We first examine
\[
\begin{aligned}
& \sum_{i, j} \int_{\mathbb{R}^{d}} \nabla f_{\alpha, \eta}\left(x-x_{i}\right) \cdot \nabla f_{\alpha, \eta}\left(x-x_{j}\right) \\
& =-\sum_{i, j} \int_{\mathbb{R}^{d}} f_{\alpha, \eta}\left(x-x_{i}\right) \Delta f_{\alpha, \eta}\left(x-x_{j}\right)=c_{d} \sum_{i, j} \int_{\mathbb{R}^{d}} f_{\alpha, \eta}\left(x-x_{i}\right)\left(\delta_{x_{j}}^{(\eta)}-\delta_{x_{j}}^{(\alpha)}\right) .
\end{aligned}
\]
Next,
\[
\begin{aligned}
2 \sum_{i=1}^{n} \int_{\mathbb{R}^{d}} \nabla f_{\alpha, \eta}\left(x-x_{i}\right) \cdot \nabla h_{n, \alpha}^{\prime} & =-2 \sum_{i=1}^{n} \int_{\mathbb{R}^{d}} f_{\alpha, \eta}\left(x-x_{i}\right) \Delta h_{n, \alpha}^{\prime} \\
= & 2 c_{d} \sum_{i=1}^{n} \int_{\mathbb{R}^{d}} f_{\alpha, \eta}\left(x-x_{i}\right)\left(\sum_{j=1}^{n} \delta_{x_{j}}^{(\alpha)}-\mu_{0}^{\prime}\right) .
\end{aligned}
\]
These last two equations add up to give a right-hand side equal to
\[
c_{d} \sum_{i \neq j} \int_{\mathbb{R}^{d}} f_{\alpha, \eta}\left(x-x_{i}\right)\left(\delta_{x_{j}}^{(\alpha)}+\delta_{x_{j}}^{(\eta)}\right)-2 c_{d} \sum_{i=1}^{n} \int f_{\alpha, \eta}\left(x-x_{i}\right) \mu_{0}^{\prime}+n c_{d} \int_{\mathbb{R}^{d}} f_{\alpha, \eta}\left(\delta_{0}^{(\alpha)}+\delta_{0}^{(\eta)}\right) .
\]

We then note that \(\int f_{\alpha, \eta}\left(\delta_{0}^{(\alpha)}+\delta_{0}^{(\eta)}\right)=-\int f_{\eta} \delta_{0}^{(\alpha)}=-(g(\alpha)-g(\eta))\) by definition of \(f_{\eta}\) and the fact that \(\delta_{0}^{(\alpha)}\) is a measure supported on \(\partial B(0, \alpha)\) and of mass 1. Secondly, we bound \(\int_{\mathbb{R}^{d}} f_{\alpha, \eta}\left(x-x_{i}\right) \mu_{0}^{\prime}\) by
\[
\left\|\mu_{0}\right\|_{L^{\infty}} \int_{\mathbb{R}^{d}}\left|f_{\eta}\right| \leq C\left\|\mu_{0}\right\|_{L^{\infty}} \max \left(\eta^{2}, \eta^{2}|\log \eta|\right)
\]
according to the cases, as seen in (3.17). Thirdly, we observe that the first term in (3.36) is nonpositive and vanishes if \(\min _{i \neq j}\left|x_{i}^{\prime}-x_{j}^{\prime}\right| \geq 2 \eta\), and we conclude that
\[
\begin{aligned}
-C n\left\|\mu_{0}\right\|_{L^{\infty}} \max & \left(\eta^{2}, \eta^{2}|\log \eta|\right) \\
& \leq\left(\int_{\mathbb{R}^{d}}\left|\nabla h_{n, \alpha}^{\prime}\right|^{2}-n c_{d} g(\alpha)\right)-\left(\int_{\mathbb{R}^{d}}\left|\nabla h_{n, \eta}^{\prime}\right|^{2}-n c_{d} g(\eta)\right)
\end{aligned}
\]
with equality if \(\min _{i \neq j}\left|x_{i}^{\prime}-x_{j}^{\prime}\right| \geq 2 \eta\). Combining all the elements finishes the proof, noting that in all cases we have \(\max \left(\eta^{2}, \eta^{2}|\log \eta|\right) \leq \eta\). \(\square\)

This lemma proves in another way that the limit defining (3.26) exists and provides an immediate lower bound for \(\mathcal{H}_{n}\) : taking the limit \(\alpha \rightarrow 0\) in the result, we obtain that for any \(0<\eta<1\), and any \(x_{1}, \ldots, x_{n}\), it holds that
\[
\mathcal{H}_{n}\left(x_{1}^{\prime}, \ldots, x_{n}^{\prime}\right) \geq \int_{\mathbb{R}^{d}}\left|\nabla h_{n, \eta}^{\prime}\right|^{2}-n c_{d} g(\eta)-C n \eta\left\|\mu_{0}\right\|_{L^{\infty}}
\]
where \(C\) depends only on the dimension.

\subsection*{3.5 The splitting lower bound}

Combining (3.37) with the splitting formula in Proposition 3.3, we obtain the following

Proposition 3.6 (Splitting lower bound RouSe, PS ). Assume the equilibrium measure \(\mu_{0}\) exists and has a bounded density. For every \(n \geq 1\), and for all configurations of points \(x_{1}, \ldots, x_{n}\) in \(\mathbb{R}^{d}\), the following inequality holds for all \(1>\eta>0\) :
\[
\begin{aligned}
H_{n}\left(x_{1}, \ldots, x_{n}\right) \geq & n^{2} I\left(\mu_{0}\right)+2 n \sum_{i=1}^{n} \zeta\left(x_{i}\right)-\left(\frac{n}{2} \log n\right) \mathbf{1}_{d=2} \\
& \quad+\frac{n^{2-2 / d}}{c_{d}}\left(\frac{1}{n} \int_{\mathbb{R}^{d}}\left|\nabla h_{n, \eta}^{\prime}\right|^{2}-c_{d} g(\eta)-C \eta\left\|\mu_{0}\right\|_{L^{\infty}}\right),
\end{aligned}
\]
where \(h_{n, \eta}^{\prime}\) is as in (3.22) and \(C>0\) depends only on the dimension. Moreover, there is equality if \(\min _{i \neq j}\left|x_{i}^{\prime}-x_{j}^{\prime}\right| \geq 2 \eta\).

In [RouSe] we gave a different proof of this result which was based on Newton's theorem and similar to that of Onsager's lemma [Ons], a tool which has been much used in the proof of stability of matter in quantum mechanics (see LieOx, LieSei1 and references therein). The proof we have presented here, from [PS], is somewhat easier and also works in the more general case of Riesz interactions.

\subsection*{3.6 Consequences}

The result of Proposition 3.6, for fixed \(n\) and \(\eta\), already yields some easy consequences, such as a lower bound for \(H_{n}\). Indeed, taking say \(\eta=1 / 2\), and using the fact that \(\int\left|\nabla h_{n, \eta}^{\prime}\right|^{2} \geq 0\), we get as a corollary

Corollary 3.7 (An easy lower bound for \(H_{n}\) ). Under the same assumptions, we have
\[
H_{n}\left(x_{1}, \ldots, x_{n}\right) \geq n^{2} I\left(\mu_{0}\right)+2 n \sum_{i=1}^{n} \zeta\left(x_{i}\right)-\left(\frac{n}{2} \log n\right) \mathbf{1}_{d=2}-C\left\|\mu_{0}\right\|_{L^{\infty}} n^{2-2 / d}
\]
where the constant \(C\) depends only on the dimension.
Another way of stating this is that \(\mathcal{H}_{n}\left(x_{1}^{\prime}, \ldots, x_{n}^{\prime}\right) \geq-C n\) and we see that the next order term in the expansion of \(H_{n}\) can indeed be expected to be of order \(n^{2-2 / d}\) - at least it is bounded below by it.

For illustration, let us show how this lower bound easily translates into an upper bound for the partition function \(Z_{n, \beta}\) (defined in (2.59)) in the case with temperature.

