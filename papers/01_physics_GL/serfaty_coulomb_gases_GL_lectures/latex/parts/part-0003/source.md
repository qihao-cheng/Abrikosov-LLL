Corollary 3.8 (An easy upper bound for the partition function). Assume that \(V\) is continuous, such that \(\mu_{0}\) exists, and satisfies (A4) (see (2.62) in Section 2.3). Assume that \(\mu_{0}\) has an \(L^{\infty}\) density. Then for all \(\beta>0\), and for \(n\) large enough, we have
\[
\log Z_{n, \beta} \leq-\frac{\beta}{2} n^{2} I\left(\mu_{0}\right)+\left(\frac{\beta}{4} n \log n\right) \mathbf{1}_{d=2}+C \beta n^{2-2 / d}+C n
\]
where \(C\) depends only on \(\mu_{0}\) and the dimension.
To prove this, let us state a lemma that we will use repeatedly and that exploits assumption (A4).

Lemma 3.9. Assume that \(V\) is continuous, such that \(\mu_{0}\) exists, and satisfies (A4). For any \(\lambda>0\) we have
\[
\lim _{n \rightarrow+\infty}\left(\int_{\left(\mathbb{R}^{d}\right)^{n}} e^{-\lambda \beta n \sum_{i=1}^{n} \zeta\left(x_{i}\right)} d x_{1} \ldots d x_{n}\right)^{1 / n}=|\omega|
\]
where \(\omega=\{\zeta=0\}\), uniformly in \(\beta \in\left[\beta_{0},+\infty\right), \beta_{0}>0\).
Proof. First, by separation of variables, we have
\[
\left(\int_{\left(\mathbb{R}^{d}\right)^{n}} e^{-\lambda \beta n \sum_{i=1}^{n} \zeta\left(x_{i}\right)} d x_{1} \ldots d x_{n}\right)^{1 / n}=\int_{\mathbb{R}^{d}} e^{-\lambda \beta n \zeta(x)} d x
\]
Second, we recall that know that since \(\mu_{0}\) is a compactly supported probability measure, \(h^{\mu_{0}}\) must asymptotically behave like \(g(x)\) as \(|x| \rightarrow \infty\), thus \(\zeta=h^{\mu_{0}}+\frac{V}{2}-c\) grows like \(g(x)+\frac{1}{2} V-c\). The assumption (A4) thus ensures that there exists some \(\alpha>0\) such that \(\int e^{-\alpha \zeta(x)} d x<+\infty\) and hence for \(\lambda>0, \beta>0\), and \(n\) large enough, \(\int e^{-\lambda \beta n \zeta(x)} d x<+\infty\). Moreover, by definition of \(\omega\) (cf. (2.57)),
\[
e^{-\lambda \beta n \zeta} \rightarrow \mathbf{1}_{\omega} \quad \text { as } n \rightarrow+\infty
\]
pointwise, and \(\omega\) has finite measure in view of the growth of \(h^{\mu_{0}}\) and thus of \(\zeta\). Moreover these functions are dominated by \(e^{-\alpha \zeta}\) for \(n\) large enough, which is integrable, so the dominated convergence theorem applies and allows to conclude. \(\square\)

Proof of the corollary. By definition (2.59) we have
\[
\log Z_{n, \beta}=\log \int e^{-\frac{\beta}{2} H_{n}\left(x_{1}, \ldots, x_{n}\right)} d x_{1} \ldots d x_{n}
\]
and inserting (3.39), we are led to
\[
\begin{aligned}
\log Z_{n, \beta} \leq-\frac{\beta}{2} n^{2} I\left(\mu_{0}\right)+\left(\frac{\beta}{4} n \log n\right) \mathbf{1}_{d=2} & +C \beta n^{2-2 / d} \\
& +\log \left(\int e^{-n \beta \sum_{i=1}^{n} \zeta\left(x_{i}\right)} d x_{1} \ldots d x_{n}\right) .
\end{aligned}
\]
Using Lemma 3.9 to handle the last term, we deduce that
\[
\log Z_{n, \beta} \leq-\frac{\beta}{2} n^{2} I\left(\mu_{0}\right)+\left(\frac{\beta}{4} n \log n\right) \mathbf{1}_{d=2}+C \beta n^{2-2 / d}+n\left(\log |\omega|+o_{n}(1)\right)
\]
which gives the conclusion. \(\square\)

\subsection*{3.7 Control of the potential and charge fluctuations}

In this section, we show that \(\mathcal{H}_{n}\) has good coercivity properties. We note that \(\mathcal{H}_{n}\left(x_{1}^{\prime}, \ldots, x_{n}^{\prime}\right)\) can itself be controlled via Proposition 3.3 if a suitable upper bound for \(H_{n}\) is known. More precisely, we will see that the method of truncation, even at a fixed scale \(\eta\) (which does not need to go to zero), allows to obtain in a simple way some control on \(\nabla h_{n}^{\prime}\) itself and also on the point discrepancies.

Lemma 3.10 (Control of the potential via truncation). Assume \(\mu_{0}\) is a measure with an \(L^{\infty}\) density. For any \(n\), any \(x_{1}, \ldots, x_{n} \in \mathbb{R}^{d}\), any \(1 \leq q<\frac{d}{d-1}\), any \(0<\eta<1\) and any \(R>0\) and \(K_{R}=[-R, R]^{d}\), denoting \(\nu_{n}^{\prime}=\sum_{i=1}^{n} \delta_{x_{i}^{\prime}}\), and letting \(h_{n, \eta}^{\prime}, h_{n}^{\prime}\) be as in (3.5), (3.22), we have
\[
\left\|\nabla h_{n}^{\prime}\right\|_{L^{q}\left(K_{R}\right)} \leq\left|K_{R}\right|^{1 / q-1 / 2}\left\|\nabla h_{n, \eta}^{\prime}\right\|_{L^{2}\left(K_{R}\right)}+C_{q, \eta} \nu_{n}^{\prime}\left(K_{R+\eta}\right)
\]
where \(C_{q, \eta}\) depends only on \(q, \eta\) and \(d\) and satisfies \(C_{q, \eta} \rightarrow 0\) when \(\eta \rightarrow 0\) at fixed \(q\).

Remark 3.11. The reason for the condition \(q<\frac{d}{d-1}\) is that near each \(x_{i}^{\prime}, h_{n}^{\prime}\) has a singularity in \(g\left(x-x_{i}^{\prime}\right)\), hence \(\nabla h_{n}^{\prime}\) blows up like \(\left|x-x_{i}^{\prime}\right|^{1-d}\) and this is in \(L^{q}\) if and only if \(q<\frac{d}{d-1}\). In other words, while \(\nabla h_{n, \eta}^{\prime}\) belongs to \(L^{2}, \nabla h_{n}^{\prime}\) belongs at best to such \(L^{q}\) spaces.

Proof. By (3.22), we have
\[
\nabla h_{n}^{\prime}=\nabla h_{n, \eta}^{\prime}-\sum_{i=1}^{n} \nabla f_{\eta}\left(x-x_{i}\right)
\]
and thus
\[
\left\|\nabla h_{n}^{\prime}\right\|_{L^{q}\left(K_{R}\right)} \leq\left\|\nabla h_{n, \eta}^{\prime}\right\|_{L^{q}\left(K_{R}\right)}+\nu_{n}^{\prime}\left(K_{R+\eta}\right)\left\|\nabla f_{\eta}\right\|_{L^{q}\left(\mathbb{R}^{d}\right)}
\]
where we used that if \(x \in K_{R}\) and \(\eta<1\), then \(f_{\eta}\left(x-x_{i}\right)=0\) if \(x_{i} \in\left(K_{R+\eta}\right)^{c}\). A simple application of Hölder's inequality then yields
\[
\left\|\nabla h_{n, \eta}^{\prime}\right\|_{L^{q}\left(K_{R}\right)} \leq\left|K_{R}\right|^{1 / q-1 / 2}\left\|\nabla h_{n, \eta}^{\prime}\right\|_{L^{2}\left(K_{R}\right)}
\]
and concludes the proof of the inequality, with \(C_{q, \eta}:=\left\|\nabla f_{\eta}\right\|_{L^{q}\left(\mathbb{R}^{d}\right)}\). \(\square\)

Since
\[
-\Delta h_{n, \eta}^{\prime}=c_{d}\left(\sum_{i=1}^{n} \delta_{x_{i}^{\prime}}^{(\eta)}-\mu_{0}^{\prime}\right),
\]
controlling \(\nabla h_{n, \eta}^{\prime}\) in \(L^{2}\) for some \(\eta\) (as we do via Proposition 3.6) gives a control on \(\sum_{i} \delta_{x_{i}^{\prime}}^{(\eta)}\) (more precisely it gives a control on \(\left\|\sum_{i} \delta_{x_{i}^{\prime}}^{(\eta)}-\mu_{0}^{\prime}\right\|\) in the Sobolev space \(H_{\text {loc }}^{-1}\) ), which suffices, say, to control the number of points in a given region, since controlling the Dirac masses or the smeared out Dirac masses is not much different. These controls in weak spaces of the fluctuations \(\sum_{i} \delta_{x_{i}^{\prime}}-\mu_{0}^{\prime}\), also called discrepancies in numbers of points, can in fact be improved, again via the smeared out charges at fixed scale \(\eta\), and we have the following result :

Lemma 3.12 (Controlling charge fluctuations or discrepancies, RouSe).
Assume \(\mu_{0}\) is a measure with an \(L^{\infty}\) density. For any \(n\), for any \(x_{1}, \ldots, x_{n} \in \mathbb{R}^{d}\), let \(\nu_{n}^{\prime}=\sum_{i=1}^{n} \delta_{x_{i}^{\prime}}\) and
\[
D\left(x^{\prime}, R\right):=\nu_{n}^{\prime}\left(B\left(x^{\prime}, R\right)\right)-\int_{B\left(x^{\prime}, R\right)} d \mu_{0}^{\prime}
\]
be the point discrepancy. Then, \(h_{n, \eta}^{\prime}\) being given by (3.22), for any \(0<\eta<1\), \(R>2\) and \(x^{\prime} \in \mathbb{R}^{d}\), we have
\[
\int_{B\left(x^{\prime}, 2 R\right)}\left|\nabla h_{n, \eta}^{\prime}\right|^{2} \geq C \frac{D\left(x^{\prime}, R\right)^{2}}{R^{d-2}} \min \left(1, \frac{D\left(x^{\prime}, R\right)}{R^{d}}\right),
\]
where \(C\) is a constant depending only on \(d\) and \(\left\|\mu_{0}\right\|_{L^{\infty}}\).
Proof. The proof relies on a Cauchy-Schwarz inequality argument which is the basis of the Ginzburg-Landau ball construction that we will see in Chapter 8. We first consider the case that \(D:=D\left(x^{\prime}, R\right)>0\). We first note that if
\[
R+\eta \leq t \leq T:=\min \left(2 R,\left((R+\eta)^{d}+\frac{D}{2 C}\right)^{\frac{1}{d}}\right)
\]
with \(C\) well-chosen, we have
\[
\begin{aligned}
-\int_{\partial B\left(x^{\prime}, t\right)} \frac{\partial h_{n, \eta}^{\prime}}{\partial \nu} & =-\int_{B\left(x^{\prime}, t\right)} \Delta h_{n, \eta}^{\prime}=c_{d} \int_{B\left(x^{\prime}, t\right)}\left(\sum_{i=1}^{n} \delta_{x_{i}^{\prime}}^{(\eta)}-\mu_{0}^{\prime}(x)\right) \\
& \geq c_{d}\left(D-\int_{B\left(x^{\prime}, t\right) \backslash B\left(x^{\prime}, R\right)} \mu_{0}^{\prime}(x) d x\right) \geq c_{d} D-C\left(t^{d}-R^{d}\right) \\
& \geq \frac{c_{d}}{2} D,
\end{aligned}
\]
with \(C\) depends on \(d\) and \(\left\|\mu_{0}\right\|_{L^{\infty}}\), if we choose the same \(C\) in (3.44). By the Cauchy-Schwarz inequality, the previous estimate, and explicit integration, there holds
\[
\begin{aligned}
\int_{B\left(x^{\prime}, 2 R\right)}\left|E_{\eta}\right|^{2} & \geq \int_{R+\eta}^{T} \frac{1}{\left|\partial B\left(x^{\prime}, t\right)\right|}\left(\int_{\partial B\left(x^{\prime}, t\right)} \frac{\partial h_{n, \eta}^{\prime}}{\partial \nu}\right)^{2} d t \\
& =C D^{2} \int_{R+\eta}^{T} t^{-(d-1)} d t=C D^{2}(g(R+\eta)-g(T))
\end{aligned}
\]
Inserting the definition of \(T\) and rearranging terms, one easily checks that we obtain (3.43). There remains to treat the case where \(D \leq 0\). This time, we let
\[
T \leq t \leq R-\eta, \quad T:=\left((R-\eta)^{d}-\frac{D}{2 C}\right)^{\frac{1}{d}}
\]
and if \(C\) is well-chosen we have
\[
\begin{aligned}
-\int_{\partial B\left(x^{\prime}, t\right)} \frac{\partial h_{n, \eta}^{\prime}}{\partial \nu} & =-\int_{B\left(x^{\prime}, t\right)} \Delta h_{n, \eta}^{\prime}=c_{d} \int_{B\left(x^{\prime}, t\right)}\left(\sum_{i=1}^{n} \delta_{x_{i}^{\prime}}^{(\eta)}-\mu_{0}^{\prime}(x)\right) \\
& \leq c_{d}\left(D-\int_{B\left(x^{\prime}, R\right) \backslash B\left(x^{\prime}, t\right)} \mu_{0}^{\prime}(x) d x\right) \leq \frac{c_{d}}{2} D,
\end{aligned}
\]
and the rest of the proof is analogous, integrating from \(T\) to \(R-\eta\). \(\square\)

The discrepancy in the number of points measures how regular a point distribution is, and, together with its variance, is a very important quantity from the point of view of the analysis of point processes, see e.g. TS. Also in approximation theory, the discrepancy is exactly the measure of the accuracy (or error) in the approximation, see [Gra, BrGr].

\section*{4 Definition(s) and properties of the renormalized energy}

In the previous chapter, we have seen a splitting of the Hamiltonian (Proposition 3.3) where a lower order term in the form of a function \(\mathcal{H}_{n}\), the "precursor to the renormalized energy", appears. We have worked so far at fixed \(n\). The ultimate goal is to find the asymptotic limit of this lower order term as \(n \rightarrow+\infty\) : a limiting object will appear which we call the renormalized energy. This energy is the total Coulomb interaction energy of an infinite configuration of points in the whole space in a constant neutralizing background. Such a system in called in physics a jellium. This chapter is devoted to the definition(s) of this limiting object itself and the study of some of its properties, before we proceed in the next chapter with deriving it as the \(n \rightarrow+\infty\) limit. Thus this chapter can be read independently from the rest.

\subsection*{4.1 Motivation and definitions}

The goal of this chapter is to define a total Coulomb interaction for an infinite system of discrete point "charges" in a constant neutralizing background of fixed density \(m>0\), related to a potential \(h\) that solves (in the sense of distributions)
\[
-\Delta h=c_{d}\left(\sum_{p \in \Lambda} N_{p} \delta_{p}-m\right) \quad \text { in } \mathbb{R}^{d}, \quad \text { for } d \geq 2
\]
where \(\Lambda\) is a discrete set of points in \(\mathbb{R}^{d}\), and \(N_{p}\) are positive integers (the multiplicities of the points), respectively
\[
-\Delta h=c_{d}\left(\sum_{p \in \Lambda} N_{p} \delta_{p}-m \delta_{\mathbb{R}}\right) \quad \text { in } \mathbb{R}^{2}, \text { for } d=1
\]
with \(\delta_{\mathbb{R}}\) defined in (3.28).
Again, such a system is often called a (classical) jellium in physics. The jellium model was first introduced by [Wi1] in the quantum case, and can be viewed as a toy model for matter : the points charges are then atoms, which interact (via electrostatic forces) with a cloud of electrons of density \(m\).

The reason why we need to consider such systems is that in the previous chapter we dealt with functions \(h_{n}^{\prime}\) that solved a linear equation of the type :
\[
-\Delta h_{n}^{\prime}=c_{d}\left(\sum_{i=1}^{n} \delta_{x_{i}^{\prime}}-\mu_{0}^{\prime}\right) \quad \text { for } \quad d \geq 2,
\]
in which it is easy, at least formally, to pass to the limit \(n \rightarrow \infty\). Previously, we had chosen to center the blow-up at, say, the origin 0 (respectively (3.31) for \(d=1\) ). We note that, in that case, the density \(\mu_{0}^{\prime}\left(x^{\prime}\right)\) equals by definition \(\mu_{0}\left(x^{\prime} n^{-1 / d}\right)\), so that, at least if \(\mu_{0}\) is sufficiently regular, \(\mu_{0}^{\prime}\left(x^{\prime}\right) \rightarrow \mu_{0}(0)\) pointwise as \(n \rightarrow+\infty\), i.e. \(\mu_{0}^{\prime}\) converges to a constant. It is constant because \(\mu_{0}\) varies much slower than the scale of the configuration of discrete points. If we had chosen to blow up around a different point, say \(x_{0}\), then we would obtain instead the constant \(\mu_{0}\left(x_{0}\right)\) as the limit. This constant is the local density of the neutralizing background charge. As \(n \rightarrow+\infty\), the number of points becomes infinite and they fill up the whole space, so that if we blow-up around an origin which lies in the support of \(\mu_{0}\) (the droplet \(\Sigma\) ), we obtain as a (at least formal) limit as \(n \rightarrow+\infty\) of (4.3) an equation of the form (4.1) (resp. (4.2) for \(d=1\) ). Figure 4.1 illustrates this blow up procedure around a point \(x_{0}\) in \(\Sigma\), the support of \(\mu_{0}\). The final goal is to derive \(\mathcal{W}\) as the governing interaction for the limiting infinite point configurations.

\begin{figure}
\includegraphics[alt={},max width=\textwidth]{https://cdn.mathpix.com/cropped/2dc3ac62-ec3d-49f7-8ef7-ddd579cb3e1e-062.jpg?height=1062&width=1046&top_left_y=1141&top_left_x=618}
\captionsetup{labelformat=empty}
\caption{Figure 4.1. An arbitrary blown-up configuration}
\end{figure}

We may observe that although we do have controls on quantities
\[
\int\left|\nabla h_{n, \eta}^{\prime}\right|^{2}
\]
which in turn give controls on the gradient \(\nabla h_{n, \eta}^{\prime}\) and \(\nabla h_{n}^{\prime}\) (as seen in Lemma 3.10), we do not fully control \(h_{n}^{\prime}\) itself, and thus we will not know its limit \(h\) itself. Also note that (4.1) determines \(h\) from the data of the points only up to a harmonic function.

Since we will work a lot with the gradient of \(h\), it is sometimes convenient to denote it by \(E\), standing for "electric field." Indeed, \(\nabla h\) physically corresponds to the electric field generated by the charge distribution \(\sum_{p} N_{p} \delta_{p}-m\). The equation (4.1) can then be rewritten with left-hand side \(-\operatorname{div} E\), since \(\operatorname{div} \nabla=\Delta\).

We will give two definitions of the renormalized energy. They rely on the two different ways of subtracting off the self-interaction energy of each charge, that we have already encountered. One definition, à la Bethuel-Brezis-Hélein [BBH], was first introduced in [SS6] for the study of vortices in the Ginzburg-Landau model and was only originally written down in dimensions 1 and 2. The other one was later introduced in [RouSe], it relies on the method of smearing out the charges (or truncating the potential) and works in any dimension \(d \geq 2\). It was extended to Riesz interaction kernels \(|x|^{-s}\) with \(d-2 \leq s<d\) and to the \(d=1\) logarithmic case in [PS].

In the sequel, \(K_{R}\) will denote the \(d\)-dimensional cubes \([-R, R]^{d}\).
Definition 4.1 (Admissible electric fields). Let \(m\) be a positive number. If \(d \geq 2\), we let \(\overline{\mathcal{A}}_{m}\) be the set of gradient vector-fields \(E=\nabla h\) that belong to \(L_{\text {loc }}^{q}\left(\mathbb{R}^{d}, \mathbb{R}^{d}\right)\) for all \(q<\frac{d}{d-1},{ }^{1}\) and such that
\[
-\operatorname{div} E=c_{d}\left(\sum_{p \in \Lambda} N_{p} \delta_{p}-m\right) \quad \text { in } \quad \mathbb{R}^{d}
\]
for some discrete set \(\Lambda \in \mathbb{R}^{d}\), and \(N_{p}\) positive integers; resp. if \(d=1\), the set of gradient vector-fields \(E=\nabla h \in L_{\text {loc }}^{q}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)\) for all \(q<2\) such that
\[
-\operatorname{div} E=c_{d}\left(\sum_{p \in \Lambda} N_{p} \delta_{p}-m \delta_{\mathbb{R}}\right) \quad \text { in } \quad \mathbb{R}^{2} .
\]
We also let \(\mathcal{A}_{m}\) be the set of gradient vector-fields satisfying the same conditions but with all coefficients \(N_{p} \equiv 1\) (i.e. there are no multiple points).

Definition 4.2 (Renormalized energy by smearing out the charges [RouSe]). Let \(d \geq 2\). For any \(E \in \overline{\mathcal{A}}_{m}\), and any \(\eta>0\) we define
\[
E_{\eta}=E-\sum_{p \in \Lambda} N_{p} \nabla f_{\eta}(\cdot-p)
\]

\footnotetext{
\({ }^{1}\) this is simply the best integrability of the gradient of the Coulomb kernel, as seen in Remark 3.11
}
where \(\Lambda\) and \(N_{p}\) are associated to \(E\) via (4.4), and \(f_{\eta}\) is as in (3.9) ; and we let
\[
\mathcal{W}_{\eta}(E)=\limsup _{R \rightarrow+\infty} f_{K_{R}}\left|E_{\eta}\right|^{2}-m c_{d} g(\eta) .
\]
We then define the renormalized energy \(\mathcal{W}\) by
\[
\mathcal{W}(E):=\lim _{\eta \rightarrow 0} \mathcal{W}_{\eta}(E) .
\]

We will see below in Proposition 4.6 that this limit exists. We note that one may equivalently define \(h_{\eta}\) to be the truncated version of the electrostatic potential, that is
\[
\nabla h_{\eta}=\nabla h-\sum_{p \in \Lambda} N_{p} \nabla f_{\eta}(\cdot-p)
\]
which solves
\[
-\Delta h_{\eta}=c_{d}\left(\sum_{p \in \Lambda} N_{p} \delta_{p}^{(\eta)}-m\right),
\]
and then \(E_{\eta}=\nabla h_{\eta}\).
Definition 4.3 (Renormalized energy by cutting out holes [SS6, SS8]). Let \(d \geq 2\). For any element \(E\) of \(\mathcal{A}_{m}\), we define the renormalized energy \(W\) by
\[
W(E)=\limsup _{R \rightarrow+\infty} \frac{W\left(E, \chi_{R}\right)}{\left|K_{R}\right|}
\]
where
\[
W\left(E, \chi_{R}\right):=\lim _{\eta \rightarrow 0} \int_{\mathbb{R}^{d} \backslash \cup_{p \in \Lambda} B(p, \eta)} \chi_{R}|E|^{2}-c_{d} g(\eta) \sum_{p \in \Lambda} \chi_{R}(p)
\]
and \(\left\{\chi_{R}\right\}_{R>0}\) is any family of cutoff functions on \(\mathbb{R}^{2}\) such that
\[
\chi_{R} \equiv 1 \text { on } K_{R-1}, \chi_{R} \equiv 0 \text { in } K_{R}^{c} \text { and }\left\|\nabla \chi_{R}\right\|_{\infty} \text { is uniformly bounded. }
\]
For \(d=1\), we define \(W(E)\) in the same way, except \(K_{R}=[-R, R],\left\{\chi_{R}\right\}\) is a family of functions depending only on the first coordinate in \(\mathbb{R}^{2}\), such that \(\chi_{R} \equiv 1\) in \(K_{R-1} \times \mathbb{R}\) and \(\chi_{R} \equiv 0\) on \(\left(K_{R} \times \mathbb{R}\right)^{c}\), and
\[
W\left(E, \chi_{R}\right)=\lim _{\eta \rightarrow 0} \int_{\mathbb{R}^{2} \backslash \cup_{p \in \Lambda} B(p, \eta)} \chi_{R}|E|^{2}+2 \pi \log \eta \sum_{p \in \Lambda} \chi_{R}(p)
\]

We wrote down here an equivalent for dimension \(d \geq 3\) of the \(W\) defined in SS6 in dimension 2. It sufficed to replace \(2 \pi\) by \(c_{d}\) and \(\log \eta\) by \(-g(\eta)\). However, the good properties we need for this energy, such as the fact that it is bounded below and its minimum is achieved, have not been written down anywhere. It is likely that the methods we present here for showing this for \(\mathcal{W}\) extend to \(W\) at least up to dimension 2. However, it is not completely clear that we would be able to derive \(W\) from the Coulomb gas Hamiltonian \(H_{n}\) in dimension \(d \geq 3\).

\subsection*{4.2 First properties}

Let us now make a few remarks on the definitions and the comparison between them.
\begin{itemize}
\item[-] Both definitions correspond to computing an average energy per unit volume in the limit of a large box size. It is necessary to do so because the system is infinite and otherwise would have an infinite energy.
\item[-] It is not a priori clear how to define a total Coulomb interaction of such a "jellium system", first because of the infinite size of the system as we just saw, second because of the lack of local charge neutrality of the system. The definitions we presented avoid having to go through computing the sum of pairwise interaction between particles (it would not even be clear how to sum them), but instead replace it with (renormalized variants of) the extensive quantity \(\int|\nabla h|^{2}\) (see (3.8) and the comments following it).
\item[-] In the definition of \(W\), the need for the cut-off functions \(\chi_{R}\) is due to the fact that if \(\partial K_{R}\) intersects some ball \(B(p, \eta)\), then the value of \(W\) oscillates wildly between \(+\infty\) and \(-\infty\). Cutting off by a \(C^{1}\) function removes the contribution of the points near the boundary, which is generally negliglible compared to the total volume anyway.
\item[-] The two definitions correspond to two different ways of "renormalizing" i.e. subtracting off the infinite contribution of the Dirac masses to the energy, but more importantly they correspond to reversing the order of the limits \(\eta \rightarrow 0\) and \(R \rightarrow+\infty\). As a result the values of \(\mathcal{W}\) and \(W\) may differ. This is already seen in the fact that \(\mathcal{W}\) accepts multiple points (i.e. \(N_{p}>1\) ), while \(W\) is (formally) infinite for multiple points. Indeed, let us suppose that \(N_{p} \geq 2\) for some point \(p \in \Lambda\) at distance at least \(2 r_{0}\) from its neighbors. Then
\[
\int_{B\left(p, r_{0}\right)}\left|E_{\eta}\right|^{2} \approx \int_{B\left(0, r_{0}\right)}\left|N_{p} \nabla g_{\eta}\right|^{2} \approx N_{p}^{2} c_{d} g(\eta) .
\]
A few such multiple points add in \(\mathcal{W}\) an extra contribution of \(\left(N_{p}^{2}-N_{p}\right) c_{d} g(\eta)\), which disappears as \(R \rightarrow+\infty\) when dividing by \(\left|K_{R}\right|\). On the other hand, in the second definition,
\[
\int_{B\left(p, r_{0}\right) \backslash B(p, \eta)}|E|^{2} \approx N_{p}^{2} c_{d} g(\eta)
\]
which gives an extra contribution to \(\mathcal{W}\) of order \(\left(N_{p}^{2}-N_{p}\right) c_{d} g(\eta)\) and this term diverges to \(+\infty\) as \(\eta\) tends to 0 .
\item[-] However, as we will see below, \(W\) and \(\mathcal{W}\) agree for configurations of points which are "well-separated" i.e. for which all the points are simple and separated by a fixed minimum distance, because in that case the order of the limits can be reversed. We will see below that when dealing with minimizers of these energies, we can reduce to such well-separated configurations.
\end{itemize}
\begin{itemize}
\item[-] The functions \(W\) and \(\mathcal{W}\) are functions of \(\nabla h\) and not only of the points (recall that \(h\) may vary by addition of a harmonic function), however one can make them functions of the points only by setting, if \(\nu=\sum_{p \in \Lambda} N_{p} \delta_{p}\),
\[
\mathbb{W}(\nu)=\inf \left\{\mathcal{W}(E),-\operatorname{div} E=c_{d}(\nu-m)\right\}
\]
and the same for \(W\), that is taking the infimum of \(\mathcal{W}(E)\) on the set of gradient vector-fields \(E\) that are compatible with \(\nu\). Fortunately, these are still measurable as functions of the points, thanks to a measurable selection theorem. For more details, we refer to [SS7, Sec. 6.6].
\end{itemize}

We next gather some properties of \(W\) and \(\mathcal{W}\) whose proofs can be found in SS6, [RouSe] respectively.

Proposition 4.4 (Properties of \(W\) and \(\mathcal{W}\) ).
\begin{itemize}
\item[1.] For \(d=1,2\), the value of \(W\) does not depend on the choice of the family \(\left\{\chi_{R}\right\}_{R>0}\) as long as it satisfies (4.12).
\item[2.] Both \(W\) and \(\mathcal{W}\) are Borel-measurable on \(\mathcal{A}_{m}\) (resp. \(\overline{\mathcal{A}}_{m}\) ) (and over \(L_{\text {loc }}^{q}\) when extending the functions by \(+\infty\) outside their domains of definition).
\item[3.] Scaling property : if \(E\) belongs to \(\mathcal{A}_{m}\) (resp. \(\overline{\mathcal{A}}_{m}\) ), then
\[
\widehat{E}:=m^{1 / d-1} E\left(\frac{\cdot}{m^{1 / d}}\right) \in \mathcal{A}_{1} \text {, resp. } \overline{\mathcal{A}}_{1} .
\]
Moreover, we have, if \(d \geq 3\),
\[
\left\{\begin{array}{l}
\mathcal{W}(E)=m^{2-2 / d} \mathcal{W}(\hat{E}) \\
\mathcal{W}_{\eta}(E)=m^{2-2 / d} \mathcal{W}_{\eta m^{1 / d}}(\hat{E})
\end{array}\right.
\]
and if \(d=1,2\),
\[
\left\{\begin{array}{l}
W(E)=m W(\hat{E})-\frac{2 \pi}{d} m \log m \\
\mathcal{W}(E)=m \mathcal{W}(\hat{E})-\frac{2 \pi}{d} m \log m \\
\mathcal{W}_{\eta}(E)=m \mathcal{W}_{\eta m^{1 / d}}(\hat{E})-\frac{2 \pi}{d} m \log m
\end{array}\right.
\]
One may thus reduce to studying \(W\) and \(\mathcal{W}\) on \(\mathcal{A}_{1}\), resp. \(\overline{\mathcal{A}}_{1}\).
\item[4.] \(\min _{\overline{\mathcal{A}}_{1}} \mathcal{W}\) is finite and achieved for any \(d \geq 2\), and \(\min _{\mathcal{A}_{1}} W\) is finite and achieved for \(d=1,2\). Moreover, for \(d=2\) the values of these two minima coincide.
\item[5.] The minimum of \(\mathcal{W}\) on \(\overline{\mathcal{A}}_{1}\), resp. of \(W\) on \(\mathcal{A}_{1}\) for \(d=1,2\), coincides with the limit as \(N \rightarrow+\infty\) of the minima of \(\mathcal{W}\) on vector-fields that are \((N \mathbb{Z})^{d}\) -periodic (i.e. that live on the torus \(\mathbb{T}_{N}=\mathbb{R}^{d} /(N \mathbb{Z})^{d}\) ).
\end{itemize}

It can be expected that in order to balance charges, the constant \(m\), which is the density of the neutralizing background, is also the density of points associated to an \(E \in \overline{\mathcal{A}}_{m}\). This is in fact true on average for configurations with finite energy. Let us show it in the case of \(\mathcal{W}\) which is easier.

Lemma 4.5. Let \(E \in \overline{\mathcal{A}}_{m}\) be such that \(\mathcal{W}(E)<+\infty\). Then, letting
\[
\nu=-\operatorname{div} E+m=\sum_{p \in \Lambda} N_{p} \delta_{p},
\]
we have
\[
\lim _{R \rightarrow+\infty} \frac{\nu\left(K_{R}\right)}{\left|K_{R}\right|}=m .
\]
Proof. First we show that
\[
\left\{\begin{array}{l}
\nu\left(K_{R-2}\right) \leq m\left|K_{R}\right|+C R^{\frac{d-1}{2}}\left\|E_{\eta}\right\|_{L^{2}\left(K_{R}\right)} \\
\nu\left(K_{R+1}\right) \geq m\left|K_{R-1}\right|-C R^{\frac{d-1}{2}}\left\|E_{\eta}\right\|_{L^{2}\left(K_{R}\right)} .
\end{array}\right.
\]
Indeed, by a mean value argument, we may find \(t \in[R-1, R]\) such that
\[
\int_{\partial K_{t}}\left|E_{\eta}\right|^{2} \leq \int_{K_{R}}\left|E_{\eta}\right|^{2} .
\]
Let us next integrate (4.9) over \(K_{t}\) and use Green's formula to find
\[
\int_{K_{t}} \sum_{p \in \Lambda} N_{p} \delta_{p}^{(\eta)}-m\left|K_{t}\right|=-\int_{\partial K_{t}} E_{\eta} \cdot \nu,
\]
where \(\nu\) denotes the outer unit normal. Using the Cauchy-Schwarz inequality and (4.17), we deduce that
\[
\left|\int_{K_{t}} \sum_{p \in \Lambda} N_{p} \delta_{p}^{(\eta)}-m\right| K_{t}| | \leq C R^{\frac{d-1}{2}}\left\|E_{\eta}\right\|_{L^{2}\left(K_{R}\right)}
\]
Since \(\eta \leq 1\), by definition of \(\nu\) and since the \(\delta_{p}^{(\eta)}\) 's are supported on the \(\partial B(p, \eta)\) 's, we have \(\nu\left(K_{R-2}\right) \leq \int_{K_{t}} \sum_{p \in \Lambda} N_{p} \delta_{p}^{(\eta)} \leq \nu\left(K_{R+1}\right)\). The claim (4.16) follows.

Since \(\mathcal{W}(E)<+\infty\) then, by definition of \(\mathcal{W}\), we have \(\mathcal{W}_{\eta}(E)<+\infty\) for some \(\eta<1\) (this is all we really use) and it follows that \(\int_{K_{R}}\left|E_{\eta}\right|^{2} \leq C_{\eta} R^{d}\) for any \(R>1\). Inserting this into (4.16), dividing by \(\left|K_{R}\right|\) and letting \(R \rightarrow \infty\), we easily get the result. \(\square\)

\subsection*{4.3 Almost monotonicity of \(\mathcal{W}_{\eta}\) and lower bound for \(\mathcal{W}\)}

In this section, we prove the analogue of Lemma 3.5 but at the level of the limiting object. By the scaling formula (4.14)-(4.15), it suffices to prove it over the class \(\overline{\mathcal{A}}_{1}\).

Proposition 4.6. Let \(E \in \overline{\mathcal{A}}_{1}\). For any \(1>\eta>\alpha>0\) such that \(\mathcal{W}_{\alpha}(E)<+\infty\) we have
\[
\mathcal{W}_{\eta}(E) \leq \mathcal{W}_{\alpha}(E)+C \eta
\]
where \(C\) depends only on \(d\); and thus \(\lim _{\eta \rightarrow 0} \mathcal{W}_{\eta}(E)=\mathcal{W}(E)\) always exists. Moreover, \(\mathcal{W}_{\eta}\) is bounded below on \(\overline{\mathcal{A}}_{1}\) by a constant depending only on \(d\).

Proof. Let \(E \in \overline{\mathcal{A}}_{1}\) and let \(E_{\eta}\) be associated via (4.5). Assume \(1>\eta>\alpha>0\). Let \(K_{R}=[-R / 2, R / 2]^{d}\). Let \(\chi_{R}\) denote a smooth cutoff function equal to 1 in \(K_{R-3}\) and vanishing outside \(K_{R-2}\), with \(\left|\nabla \chi_{R}\right| \leq 1\). As in the proof of Lemma 3.5 we note that
\[
E_{\eta}=E_{\alpha}+\sum_{p \in \Lambda} N_{p} \nabla f_{\alpha, \eta}(x-p)
\]
and insert to expand
\[
\begin{aligned}
& \int_{\mathbb{R}^{d}} \chi_{R}\left|E_{\eta}\right|^{2}-\int \chi_{R}\left|E_{\alpha}\right|^{2} \\
= & \sum_{p, q \in \Lambda} N_{p} N_{q} \int_{\mathbb{R}^{d}} \chi_{R} \nabla f_{\alpha, \eta}(x-p) \cdot \nabla f_{\alpha, \eta}(x-q)+2 \sum_{p \in \Lambda} N_{p} \int_{\mathbb{R}^{d}} \chi_{R} \nabla f_{\alpha, \eta}(x-p) \cdot E_{\alpha} .
\end{aligned}
\]
Using an integration by parts, we may write
\[
\int_{\mathbb{R}^{d}} \chi_{R}\left|E_{\eta}\right|^{2}-\int_{\mathbb{R}^{d}} \chi_{R}\left|E_{\alpha}\right|^{2} \leq \text { Error }+ \text { Main },
\]
where
\[
\begin{aligned}
\operatorname{Main}:=-\sum_{p, q \in \Lambda} N_{p} N_{q} \int_{\mathbb{R}^{d}} \chi_{R} f_{\alpha, \eta}(x-p) & \Delta f_{\alpha, \eta}(x-q) \\
& -2 \sum_{p \in \Lambda} N_{p} \int_{\mathbb{R}^{d}} \chi_{R} f_{\alpha, \eta}(x-p) \operatorname{div} E_{\alpha} .
\end{aligned}
\]
and
\[
\begin{aligned}
\text { Error }:=C \sum_{p, q \in K_{R-1} \backslash K_{R-4}} N_{p} N_{q} \int_{\mathbb{R}^{d}} & \left|f_{\alpha, \eta}(x-p)\right|\left|\nabla f_{\alpha, \eta}(x-q)\right| \\
& +\sum_{p \in K_{R-1} \backslash K_{R-4}} N_{p} \int_{\mathbb{R}^{d}}\left|f_{\alpha, \eta}(x-p)\right|\left|E_{\alpha}\right| .
\end{aligned}
\]

We will work on controlling Error just below, and for now, using the fact that \(f_{\alpha, \eta}\) is supported in \(B(0, \eta)\), we may write similarly as in the proof of Lemma 3.5:
\[
\begin{aligned}
\text { Main } & =c_{d} \sum_{p, q \Lambda} N_{p} N_{q} \int \chi_{R} f_{\alpha, \eta}(x-p)\left(\delta_{q}^{(\eta)}-\delta_{q}^{(\alpha)}\right) \\
& +2 c_{d} \sum_{p, q \in \Lambda} N_{p} N_{q} \int \chi_{R} f_{\alpha, \eta}(x-p) \delta_{q}^{(\alpha)}-2 c_{d} \sum_{p \in \Lambda} \int \chi_{R} f_{\alpha, \eta}(x-p) \\
& \quad \leq c_{d} \sum_{p, q \in \Lambda} N_{p} N_{q} \int \chi_{R} f_{\alpha, \eta}(x-p)\left(\delta_{q}^{(\eta)}+\delta_{q}^{(\alpha)}\right)+C \eta \sum_{p \in K_{R-2} \cap \Lambda} N_{p}
\end{aligned}
\]
where we have used that \(\int\left|f_{\alpha, \eta}\right| \leq C \eta\) in view of (3.17). Since \(f_{\alpha, \eta} \leq 0\) it follows that
\[
\text { Main } \leq C \eta \sum_{p \in K_{R-2} \cap \Lambda} N_{p} .
\]

Next, to control Error, we partition \(K_{R-1} \backslash K_{R-4}\) into disjoint cubes \(\mathcal{C}_{j}\) of sidelength centered at points \(y_{j}\) and we denote by \(\mathcal{N}_{j}=\sum_{p \in \Lambda \cap \mathcal{C}_{j}} N_{p}\). By Lemma 3.12, we have that \(\mathcal{N}_{j}^{2} \leq C+C e_{j}\) where
\[
e_{j}:=\int_{B_{2}\left(y_{j}\right)}\left|E_{\alpha}\right|^{2} .
\]
Using that the overlap of the \(B_{2}\left(y_{j}\right)\) is bounded, we may write
\[
\sum_{j} \mathcal{N}_{j}^{2} \leq C R^{d-1}+\sum_{j} e_{j} \leq C R^{d-1}+\int_{K_{R} \backslash K_{R-5}}\left|E_{\alpha}\right|^{2} .
\]
We then may deduce, by separating the contributions in each \(\mathcal{C}_{j}\) and using the Cauchy-Schwarz inequality and \(\int\left|f_{\alpha, \eta}\right|^{2} \leq C \eta^{d} g^{2}(\alpha)\), that
\[
\begin{aligned}
& \text { Error } \leq C \eta^{d} g^{2}(\alpha) \sum_{j} \mathcal{N}_{j}^{2}+C \sum_{j} \eta^{d / 2} g(\alpha) \mathcal{N}_{j} e_{j}^{1 / 2} \leq C \eta^{d} g^{2}(\alpha)\left(\sum_{j} \mathcal{N}_{j}^{2}+\sum_{j} e_{j}\right) \\
& \leq C \eta^{d} g^{2}(\alpha)\left(R^{d-1}+\int_{K_{R} \backslash K_{R-5}}\left|E_{\alpha}\right|^{2}\right) .
\end{aligned}
\]
Returning to (4.21) and (4.22) we have found that
\[
\begin{gathered}
\left(\int \chi_{R}\left|E_{\alpha}\right|^{2}-c_{d} \sum_{p \in \Lambda \cap K_{R-4}} N_{p} g(\alpha)\right)-\left(\int \chi_{R}\left|E_{\eta}\right|^{2}-c_{d} \sum_{p \in \Lambda \cap K_{R-4}} N_{p} g(\eta)\right) \geq \\
-C \eta \sum_{p \in \Lambda \cap K_{R-4}} N_{p}-C \eta^{d} g^{2}(\alpha)\left(R^{d-1}+\int_{K_{R} \backslash K_{R-5}}\left|E_{\alpha}\right|^{2}\right)
\end{gathered}
\]
where \(C\) depends only on \(d\). In view of Lemma 4.5 we have that
\[
\lim _{R \rightarrow \infty} \frac{1}{R^{d}} \sum_{p \in \Lambda \cap K_{R}} N_{p}=m \quad \lim _{R \rightarrow \infty} \frac{1}{R^{d}} \sum_{p \in \Lambda \cap\left(K_{R} \backslash K_{R-5}\right)} N_{p}=0 .
\]
In addition, since \(\mathcal{W}_{\alpha}(E)<\infty\) and by definition of \(\mathcal{W}_{\alpha}\), we must have
\[
\lim _{R \rightarrow \infty} \frac{1}{R^{d}} \int_{K_{R} \backslash K_{R-5}}\left|E_{\alpha}\right|^{2}=0
\]
Dividing (4.24) by \(R^{d}\) and letting \(R \rightarrow+\infty\), we deduce the desired result
\[
\mathcal{W}_{\alpha}(E)-\mathcal{W}_{\eta}(E) \geq-C \eta .
\]
It then immediately follows that \(\mathcal{W}_{\eta}\) has a limit (finite or infinite) as \(\eta \rightarrow 0\), and that \(\mathcal{W}_{\eta}(E)\) is bounded below by, say, \(\mathcal{W}_{1 / 2}(E)-C m\), which in view of its definition is obviously bounded below by \(-c_{d}-C\). \(\square\)

We deduce the following :
Corollary 4.7. \(\mathcal{W}\) is bounded below on \(\overline{\mathcal{A}}_{m}\) by a constant depending only on \(m\) and \(d\).

This property, in addition to its intrinsic interest, will turn out to be crucial for us in the next chapter when deriving rigorously \(\mathcal{W}\) from the Coulomb gas Hamiltonian, in the limit \(n \rightarrow \infty\).

The almost monotonicity property of \(\mathcal{W}_{\eta}\) has allowed for a rather simple proof of the boundedness from below of \(\mathcal{W}\). This is a place where the analysis differs a lot from that developed for \(W\) in SS6: there, it is also proved that \(W\) is bounded below, in dimension \(d=2\) (it also works for \(d=1\) ) but by a different method relying on a "ball construction", à la Jerrard [Je] and Sandier Sa], which only worked in dimensions 1 and 2. The reason why the methods cannot be interchanged is that the order of the limits in the definitions of \(W\) and \(\mathcal{W}\) are reversed.

\subsection*{4.4 Well separated and periodic configurations}

In this section, we are going to see how to compute explicitly the renormalized energies for periodic configurations of points. We first remark the equivalence of the two ways of computing the renormalized energy for configurations of points which are well-separated.

Lemma 4.8 (The energy of well-separated configurations).
Let \(d \geq 2\). Assume that \(h\) solves a relation of the form
\[
-\Delta h=c_{d}\left(\sum_{p \in \Lambda} \delta_{p}-\mu(x)\right) \text { in an open set } \Omega \subset \mathbb{R}^{d}
\]
in the sense of distributions, for some discrete set \(\Lambda\), and \(\mu \in L^{\infty}(\Omega)\). Assume that the points are well-separated in the sense that for some \(r_{0}>0\),
\[
\min \left(\min _{p \neq p^{\prime} \in \Lambda \cap \Omega}\left|p-p^{\prime}\right|, \min _{p \in \Lambda \cap \Omega} \operatorname{dist}(p, \partial \Omega)\right) \geq 2 r_{0}>0 .
\]
Then, letting \(h_{\eta}=h+\sum_{p \in \Lambda} f_{\eta}(\cdot-p)\), we have
\[
\begin{aligned}
& \int_{\Omega}\left|\nabla h_{\eta}\right|^{2}-\#(\Lambda \cap \Omega) c_{d} g(\eta) \\
& \quad=\int_{\Omega \backslash \cup_{p \in \Lambda} B(p, \eta)}|\nabla h|^{2}-\#(\Lambda \cap \Omega) c_{d} g(\eta)+\#(\Lambda \cap \Omega) o_{\eta}(1)\|\mu\|_{L^{\infty}(\Omega)},
\end{aligned}
\]
where \(o_{\eta}(1) \rightarrow 0\) as \(\eta \rightarrow 0\) is a function that depends only on the dimension.
Remark 4.9. The result is in fact true with appropriate modification for \(\mu\) as in Remark 3.2.

Proof. This is quite similar to the proof of Lemma 3.1 or Lemma 3.5.
Since \(h_{\eta}\) is defined by (4.8), the \(B\left(p, r_{0}\right)\) are disjoint and included in \(\Omega\), and \(f_{\eta}\) is identically 0 outside of \(B(0, \eta)\) we may write for any \(\eta<r_{0}\), and any \(0<\alpha<\eta\),
\[
\begin{aligned}
& \int_{\Omega \backslash \cup_{p \in \Lambda} B(p, \alpha)}\left|\nabla h_{\eta}\right|^{2}=\int_{\Omega \backslash \cup_{p \in \Lambda} B(p, \alpha)}|\nabla h|^{2}+\#(\Lambda \cap \Omega) \int_{B(0, \eta) \backslash B(0, \alpha)}\left|\nabla f_{\eta}\right|^{2} \\
&- 2 \sum_{p \in \Lambda} \int_{B(p, \eta) \backslash B(p, \alpha)} \nabla f_{\eta}(x-p) \cdot \nabla h .
\end{aligned}
\]
First we note that since \(f_{\eta}=g(\alpha)-g(\eta)\) on \(\partial B(0, \alpha)\) and \(f_{\eta}=0\) on \(\partial B(0, \eta)\), using Green's formula and (3.10), \(\nu\) denoting the outwards pointing unit normal to \(\partial B(0, \alpha)\), we have
\[
\int_{B(0, \eta) \backslash B(0, \alpha)}\left|\nabla f_{\eta}\right|^{2}=-\int_{\partial B(0, \alpha)}(g(\alpha)-g(\eta)) \frac{\partial f_{\eta}}{\partial \nu}=c_{d}(g(\alpha)-g(\eta)) .
\]
Next, using Green's formula and (4.25) we have
\[
\begin{aligned}
\int_{B(p, \eta) \backslash B(p, \alpha)} & \nabla f_{\eta}(x-p) \cdot \nabla h \\
& =-c_{d} \int_{B(p, \eta) \backslash B(p, \alpha)} f_{\eta}(x-p) \mu(x) d x-(g(\alpha)-g(\eta)) \int_{\partial B(p, \alpha)} \frac{\partial h}{\partial \nu} .
\end{aligned}
\]

For the first term in the right-hand side we write as in (3.17)
\[
\left|\int_{B(p, \eta) \backslash B(p, \alpha)} f_{\eta}(x-p) \mu(x) d x\right| \leq\|\mu\|_{L^{\infty} o_{\eta}}(1),
\]
where \(o_{\eta}(1)\) depends only on \(d\). For the second term, by (4.25) and Green's theorem again, we have
\[
-\int_{\partial B(p, \alpha)} \frac{\partial h}{\partial \nu}=c_{d}+O\left(\|\mu\|_{L^{\infty}} \alpha^{d}\right) .
\]
Inserting these two facts we deduce
\[
\int_{B(p, \eta) \backslash B(p, \alpha)} \nabla f_{\eta}(x-p) \cdot \nabla h=c_{d}(g(\alpha)-g(\eta))+O\left(\|\mu\|_{L^{\infty}} \alpha^{d} g(\alpha)\right)+\|\mu\|_{L^{\infty} o_{\eta}}(1) .
\]
Combining this with (4.28) and (4.29), we find
\[
\begin{aligned}
& \int_{\Omega \backslash \cup_{p \in \Lambda} B(p, \alpha)}\left|\nabla h_{\eta}\right|^{2}=\int_{\Omega \backslash \cup_{p \in \Lambda} B(p, \alpha)}|\nabla h|^{2} \\
& \quad+\#(\Lambda \cap \Omega)\left(c_{d} g(\eta)-c_{d} g(\alpha)+o_{\alpha}(1)+\|\mu\|_{L^{\infty} o_{\eta}}(1)+\|\mu\|_{L^{\infty}} O\left(\alpha^{d} g(\alpha)\right)\right) .
\end{aligned}
\]
Letting \(\alpha \rightarrow 0\), in view of the definition of \(W\) in (4.11), we obtain the result. \(\square\)

Corollary 4.10 ( \(W\) and \(\mathcal{W}\) coincide in 2D for well-separated points).
Assume \(d=2\), and let \(E \in \mathcal{A}_{1}\) be such that \(\mathcal{W}(E)<+\infty\) and the associated set of points satisfies \(\min _{p \neq p^{\prime} \in \Lambda}\left|p-p^{\prime}\right| \geq 2 r_{0}>0\) for some \(r_{0}>0\). Then \(\mathcal{W}(E)=W(E)\).

For the proof, see RouSe, Prop. 3.3]. It is very likely that this can be extended at least to dimension \(d=3\).

We now turn to periodic configurations, and show that, for them, \(W\) or \(\mathcal{W}\) can be computed and expressed as a sum of pairwise Coulomb-like interactions between the points. By periodic configuration, we mean a configuration on the fundamental cell of a torus, repeated periodically, which can be viewed as a configuration of \(N\) points on a torus (cf. Fig. 4.2).

Proposition 4.11. Let \(a_{1}, \ldots, a_{N}\) be \(N\) points in a torus \(\mathbb{T}\) of volume \(N\) in \(\mathbb{R}^{d}\), \(d \geq 2\).
\begin{itemize}
\item[1.] If there is a multiple point, then for any \(E\) compatible with the points (i.e. such that \(-\operatorname{div} E=c_{d}\left(\sum_{i=1} \delta_{a_{i}}-1\right)\), we have \(\mathcal{W}(E)=+\infty\).
\item[2.] If all points are distinct, letting \(H\) be the periodic solution to
\[
-\Delta H=c_{d}\left(\sum_{i=1}^{N} \delta_{a_{i}}-1\right), \quad \int_{\mathbb{T}} H=0
\]
\end{itemize}

\begin{figure}
\includegraphics[alt={},max width=\textwidth]{https://cdn.mathpix.com/cropped/2dc3ac62-ec3d-49f7-8ef7-ddd579cb3e1e-073.jpg?height=506&width=869&top_left_y=424&top_left_x=527}
\captionsetup{labelformat=empty}
\caption{Figure 4.2. Periodic configurations}
\end{figure}
then any other periodic \(E\) compatible with the points satisfies
\[
\mathcal{W}(E) \geq \mathcal{W}(\nabla H) .
\]
Moreover,
\[
\mathcal{W}(\nabla H)=\frac{c_{d}^{2}}{N} \sum_{i \neq j} G\left(a_{i}-a_{j}\right)+c_{d}^{2} \lim _{x \rightarrow 0}\left(G-\frac{g}{c_{d}}\right)
\]
where \(G\), the Green function of the torus, solves
\[
-\Delta G=\delta_{0}-\frac{1}{|\mathbb{T}|} \text { over } \mathbb{T}, \quad \int_{\mathbb{T}} G=0 .
\]
\begin{itemize}
\item[3.] If \(d=2\), the same results hold true with \(W\) instead of \(\mathcal{W}\).
\item[4.] If \(d=1\) and \(g(x)=-\log |x|\), the same results hold true with \(W, c_{d}=2 \pi\) and \(H\) the solution on \(\mathbb{R} /(N \mathbb{Z}) \times \mathbb{R}\) with zero-mean on the real axis of
\[
\begin{gathered}
-\Delta H=2 \pi\left(\sum_{i=1}^{N} \delta_{a_{i}}-\delta_{\mathbb{R}}\right), \\
G(x)=-\frac{1}{2 \pi} \sum_{i \neq j} \log \left|2 \sin \frac{\pi x}{N}\right|,
\end{gathered}
\]
\begin{itemize}
\item[] i.e. we have
\[
W(\nabla H)=-\frac{2 \pi}{N} \sum_{i \neq j} \log \left|2 \sin \frac{\pi\left(a_{i}-a_{j}\right)}{N}\right|-2 \pi \log \frac{2 \pi}{N} .
\]
\end{itemize}
\end{itemize}

Proof. We start with the first assertion : let \(N_{i}\) be the multiplicity of \(a_{i}\). We have \(\sum_{i} N_{i}=N\). On the torus, for any \(E\) compatible with the points, we have the basic lower bound
\[
\int_{\mathbb{T}}\left|E_{\eta}\right|^{2} \geq c_{d} \sum_{i} N_{i}^{2} g(\eta)-C N .
\]
This can be proven with calculations similar to the proof of Lemma 4.8, but we give instead one relying on a similar argument to the proof of Lemma 3.12. Letting \(r>0\) be the minimal distance from \(a_{i}\) to the other points, we may write, using the Cauchy-Schwarz inequality and Stokes's theorem
\[
\begin{aligned}
\int_{B\left(a_{i}, r\right)}\left|E_{\eta}\right|^{2} & \geq \int_{\eta}^{r}\left(\frac{1}{|\partial B(0, t)|}\left(\int_{\partial B\left(a_{i}, t\right)} E_{\eta} \cdot \nu\right)^{2}\right) d t \\
& =\frac{1}{|\partial B(0,1)|} \int_{\eta}^{r} \frac{1}{t^{d-1}}\left(c_{d}\left(N_{i}-|B(0,1)| t^{d}\right)\right)^{2} d t
\end{aligned}
\]
where we used the relation \(-\operatorname{div} E_{\eta}=c_{d}\left(\sum_{i=1}^{n} \delta_{a_{i}}^{(\eta)}-1\right)\). Using then (2.4) and integrating explicitly, we obtain
\[
\int_{B\left(a_{i}, r\right)}\left|E_{\eta}\right|^{2} \geq \frac{d-2}{c_{d}} c_{d}^{2} \frac{g(\eta)-g(r)}{d-2}\left(N_{i}^{2}-C N_{i}\right)
\]
where \(C\) depends on \(d\) and \(r\), and this implies (4.36).
Meanwhile, by periodicity, we have that
\[
\mathcal{W}(E)=\liminf _{\eta \rightarrow 0}\left(\frac{1}{|\mathbb{T}|} \int_{\mathbb{T}}\left|E_{\eta}\right|^{2}-c_{d} g(\eta)\right) .
\]
Since the volume \(|\mathbb{T}|=N\), it follows that
\[
\mathcal{W}(E) \geq \frac{1}{N}\left(\sum_{i} N_{i}^{2}-N\right) c_{d} g(\eta)-C
\]
and the limit as \(\eta \rightarrow 0\) of this quantity is \(+\infty\) unless \(\sum_{i} N_{i}^{2}=N\), which imposes that all the multiplicities \(N_{i}\) be equal to 1. The same goes for \(W\) (for which we already know that multiple points give infinite value).

Let us now prove the second assertion.
Assume now that \(E_{1}\) and \(E_{2}\) are two admissible periodic gradient vector-fields, with \(E_{1}=\nabla h_{1}\) and \(E_{2}=\nabla h_{2}\). Since \(\Delta\left(h_{1}-h_{2}\right)=0, E_{1}\) and \(E_{2}\) differ by the gradient of a harmonic function, but they are also periodic so this difference must in fact be a constant vector \(\vec{c}\), and the same for \(\left(E_{1}\right)_{\eta}\) and \(\left(E_{2}\right)_{\eta}\). We can then compute
\[
\int_{\mathbb{T}}\left|\left(E_{1}\right)_{\eta}\right|^{2}-\int_{\mathbb{T}}\left|\left(E_{2}\right)_{\eta}\right|^{2}=\int_{\mathbb{T}}|\vec{c}|^{2}+2 \vec{c} \cdot \int_{\mathbb{T}}\left(E_{2}\right)_{\eta} .
\]
If \(E_{2}=\nabla H\) for some \(H\) periodic, then \(\int_{\mathbb{T}}\left(E_{2}\right)_{\eta}=\int_{\mathbb{T}} \nabla H_{\eta}=0\), hence we deduce (4.31).

Let us now turn to the proof of (4.32). Let \(H\) be the periodic solution with mean zero. It is easy to see that \(H(x)=c_{d} \sum_{i=1}^{N} G\left(x-a_{i}\right)\) with \(G\) the Green function defined in the proposition, and thus \(H_{\eta}(x)=c_{d} \sum_{i=1}^{N} G\left(x-a_{i}\right)-\sum_{i=1}^{n} f_{\eta}\left(x-a_{i}\right)\). Also \(G=\frac{1}{c_{d}} g+\phi\) with \(\phi\) a continuous function. Inserting all this and using Green's formula, we find
\[
\begin{aligned}
\int_{\mathbb{T}}\left|\nabla H_{\eta}\right|^{2} & =-\int_{\mathbb{T}} H_{\eta} \Delta H_{\eta} \\
& =c_{d} \int_{\mathbb{T}}\left(c_{d} \sum_{i=1}^{N} G\left(x-a_{i}\right)-\sum_{i=1}^{N} f_{\eta}\left(x-a_{i}\right)\right)\left(\sum_{j=1}^{N} \delta_{a_{j}}^{(\eta)}-\frac{1}{N}\right) \\
& =N c_{d}\left(g(\eta)+c_{d} \phi(0)\right)+c_{d}^{2} \sum_{i \neq j} G\left(a_{i}-a_{j}\right)+c_{d} \int_{B(0, \eta)} f_{\eta}+o(1)
\end{aligned}
\]
as \(\eta \rightarrow 0\), where we have used that \(f_{\eta}\) vanishes on \(\partial B(0, \eta)\) where \(\delta_{0}^{(\eta)}\) is supported, and that \(\int_{\mathbb{T}} G=0\). Using (3.17), letting \(\eta \rightarrow 0\) and dividing by \(N\) gives (4.32).

For the third assertion, if all the points are simple and the configuration is periodic, it follows that the points are well-separated, i.e. satisfy the assumptions of Lemma 4.8. Thus we know that
\[
\int_{\mathbb{T}}\left|E_{\eta}\right|^{2}-N c_{d} g(\eta)=\lim _{\eta \rightarrow 0} \int_{\mathbb{T} \backslash \cup_{i=1}^{N} B\left(a_{i}, \eta\right)}|E|^{2}-N c_{d} g(\eta)+o_{\eta}(1)
\]
and this immediately proves the identity
\[
\mathcal{W}(E)=\frac{1}{|\mathbb{T}|}\left(\lim _{\eta \rightarrow 0} \int_{\mathbb{T} \backslash \cup_{i=1}^{N} B\left(a_{i}, \eta\right)}|E|^{2}-N c_{d} g(\eta)\right)=W\left(E, \mathbf{1}_{\mathbb{T}}\right),
\]
with the notation of (4.11). At this point, one can also check that in dimension \(d=2\), the right hand side is also equal to \(W(E)\) in this setting (this requires a little more care to show that the effect of the cut-off function is negligible, see [SS6] for details). This implies the results of the third item.

The proof of item 4 is very similar, we refer to SS6, SS8 for details. In the case of dimension 1, the suitable Green function \(G\) can be explicitly solved by Fourier series, and one finds the formula (4.34). \(\square\)

In dimension \(d \geq 2\), equation (4.33) can also be solved somewhat explicitly. For a torus \(\mathbb{T}=\mathbb{R}^{d} /\left(\mathbb{Z} \vec{u}_{1}+\cdots+\mathbb{Z} \vec{u}_{d}\right)\) of volume \(N\), corresponding to the lattice \(\Lambda=\mathbb{Z} \vec{u}_{1}+\ldots \mathbb{Z} \vec{u}_{d}\) in \(\mathbb{R}^{d}\), one may first express \(G\) solving
\[
-\Delta G=\delta_{0}-\frac{1}{|\mathbb{T}|}=\delta_{0}-\frac{1}{N}, \quad \int_{\mathbb{T}} G=0
\]
as a Fourier series :
\[
G=\sum_{\vec{k} \in \Lambda^{*}} c_{\vec{k}} e^{2 i \pi \vec{k} \cdot \vec{x}},
\]
where \(\Lambda^{*}\) is the dual lattice of \(\Lambda\), that is
\[
\Lambda^{*}=\left\{\vec{q} \in \mathbb{R}^{d}, \vec{q} \cdot \vec{p} \in \mathbb{Z} \text { for all } \vec{p} \in \Lambda\right\} \text {. }
\]
Plugging this into (4.41), one sees that the coefficients \(c_{\vec{k}}\) must satisfy the relations
\[
-(2 i \pi)^{2}|\vec{k}|^{2} c_{\vec{k}}=1-\delta_{\vec{k}, 0}
\]
where \(\delta_{\vec{k}, 0}\) is 0 unless \(\vec{k}=0\), and \(c_{0}=\int_{\mathbb{T}} G=0\) by assumption. This is easily solved by \(c_{\vec{k}}=\frac{1}{4 \pi^{2}|\vec{k}|^{2}}\) for \(\vec{k} \neq 0\), hence the formula
\[
G(\vec{x})=\sum_{\vec{k} \in \Lambda^{*} \backslash\{0\}} \frac{e^{2 i \pi \vec{k} \cdot \vec{x}}}{4 \pi^{2}|\vec{k}|^{2}} .
\]
Such a series is called an Eisenstein series, cf. Lan for reference and formulas on Eisenstein series.

\subsection*{4.5 Partial results on the minimization of \(W\) and \(\mathcal{W}\), and the crystallization conjecture}

We have seen in item 5 of Proposition 4.4 that the minima of \(\mathcal{W}\) and \(W\) can be achieved as limits of the minima over periodic configurations (with respect to larger and larger tori). On the other hand, Proposition 4.11 provides a more explicit expression for periodic configurations. In dimension \(d=1\) (and in that case only) we know how to use this expression (4.35) to identify the minimum over periodic configurations : a convexity argument (for which we refer to SS8, Prop. 2.3]) shows that the minimum is achieved when the points are equally spaced, in other words for the lattice or crystalline distribution \(\mathbb{Z}\) (called "clock distribution" in the context of orthogonal polynomials, cf. [Sim]). Combining with the result of item 5 of Proposition 4.4 allows to identify \(\min _{\mathcal{A}_{1}} W\) :

Theorem 4.1 (The regular lattice is the minimizer in 1D [SS8]). If \(d=1\), we have
\[
\min _{\mathcal{A}_{1}} W=-2 \pi \log (2 \pi)
\]
and this minimum is achieved by gradients of periodic potentials \(h\) associated to the lattice (or clock) distribution \(\Lambda=\mathbb{Z}\).

Of course, the minimum over any \(\mathcal{A}_{m}\) is deduced from this by scaling (cf. (4.15)). There is no uniqueness of minimizers, however a uniqueness result can be proven when viewing \(W\) as a function of stationary point processes, cf. Leb.

In higher dimension, determining the value of \(\min W\) or \(\min \mathcal{W}\) is an open question, even though it would suffice to be able to minimize in the class of periodic configurations with larger and larger period, using the formula (4.32). The only question that we can answer so far is that of the minimization over the restricted class of pure lattice configurations, in dimension \(d=2\) only, i.e. vector fields which are gradient of functions that are periodic with respect to a lattice \(\mathbb{Z} \vec{u}+\mathbb{Z} \vec{v}\) with \(\operatorname{det}(\vec{u}, \vec{v})=1\), corresponding to configurations of points that can be identified with \(\mathbb{Z} \vec{u}+\mathbb{Z} \vec{v}\). In this case, we have :

Theorem 4.2 (The triangular lattice is the minimizer over lattices in 2D). The minimum of \(W\), or equivalently \(\mathcal{W}\), over this class of vector fields is achieved uniquely by the one corresponding to the triangular "Abrikosov" lattice.

Here the triangular lattice means \(\mathbb{Z}+\mathbb{Z} e^{i \pi / 3}\), properly scaled, i.e. what is called the Abrikosov lattice in the context of superconductivity, cf. Chap. 1.

When restricted to lattices, \(W\) corresponds to a "height" of the associated flat torus (in Arakelov geometry). With that point of view, the result was already known since [OSP], a fact we had not been aware of. The same result was also obtained in [CO] for a similar energy. We next give a sketch of the proof from [SS6], which is not very difficult thanks to the fact that it reduces (as OSP does) to the same question for a certain modular function, which was solved by number theorists in the 50's and 60's.

Proof of Theorem 4.2. Proposition 4.11, more specifically (4.32), provides an explicit formula for the renormalized energy of such periodic configurations. Using (4.43) to express \(G\), and denoting by \(H_{\Lambda}\) the periodic solution associated with (4.30), we find that
\[
\mathcal{W}\left(\nabla H_{\Lambda}\right)=\lim _{x \rightarrow 0}\left(\sum_{\vec{k} \in \Lambda^{*} \backslash\{0\}} \frac{e^{2 i \pi \vec{k} \cdot \vec{x}}}{4 \pi^{2}|\vec{k}|^{2}}+2 \pi \log x\right) .
\]
By using either the "first Kronecker limit formula" (cf. [Lan]) or a direct computation, one shows that in fact
\[
\mathcal{W}\left(\nabla H_{\Lambda}\right)=C_{1}+C_{2} \lim _{x \rightarrow 0, x>0}\left(\sum_{\vec{k} \in \Lambda^{*} \backslash\{0\}} \frac{1}{|\vec{k}|^{2+x}}-\int_{\mathbb{R}^{2}} \frac{d y}{1+|y|^{2+x}}\right),
\]
where \(C_{1}\) and \(C_{2}>0\) are constants. The series \(\sum_{\vec{k} \in \Lambda^{*} \backslash\{0\}} \frac{1}{|\vec{k}|^{2+x}}\) that appears is now the "Epstein Zeta function" of the dual lattice \(\Lambda^{*}\). The first Kronecker limit formula allows to pass from one modular function, the Eisenstein series, to another, the Epstein Zeta function. Note that both formulas (4.44) and (4.45), when \(x \rightarrow 0\), correspond to two different ways of regularizing the divergent series \(\sum_{p \in \Lambda^{*} \backslash\{0\}} \frac{1}{|p|^{2}}\), and they are in fact explicitly related.

The question of minimizing \(\mathcal{W}\) among lattices is then reduced to minimizing the Epstein Zeta function
\[
\Lambda \mapsto \zeta_{\Lambda}(x):=\sum_{\vec{k} \in \Lambda\{0\} 0} \frac{1}{|k|^{2+x}}
\]
as \(x \rightarrow 0\). But results from Cas, Ran, Enno1, Enno2, Dia, Mont assert that
\[
\zeta_{\Lambda}(x) \geq \zeta_{\Lambda_{\text {triang }}}(x), \forall x>0
\]
and the equality holds if and only if \(\Lambda=\Lambda_{\text {triang }}\) (the triangular lattice). Because that lattice is self-dual, it follows that it is the unique minimizer. \(\square\)

One may ask whether this triangular lattice does achieve the global minimum of \(W\) and \(\mathcal{W}\). The fact that the Abrikosov lattice is observed in superconductors, combined with the fact - which we will see later - that \(W\) can be derived as the limiting minimization problem of Ginzburg-Landau, justify to conjecture this :

Conjecture 4.1. In dimension \(d=2\), the value of \(\min _{\mathcal{A}_{1}} W=\min _{\overline{\mathcal{A}}_{1}} \mathcal{W}\) is equal to the value at the vector field associated to the triangular lattice of volume 1.

It was recently proven in Bet that this conjecture is equivalent to a conjecture of Brauchart-Hardin-Saff [BHS] on the next order term in the asymptotic expansion of the minimal logarithmic energy on the sphere (an important problem in approximation theory, also related to Smale's "7th problem for the 21st century"), which is obtained by formal analytic continuation, hence by very different arguments. This thus reinforces the plausibility of this conjecture.

In dimension \(d \geq 3\) the computation of the renormalized energy restricted to the class of lattices holds but the meaning of (4.45) is not clear. The minimization of the Epstein Zeta function over lattices is then an open question (except in dimensions 8 and 24). In dimension 3, both the FCC (face centered cubic) and BCC (boundary centered cubic) lattices (cf. Fig. 4.3) could play the role of the triangular lattice, but it is only conjectured that FCC is a local minimizer (cf. SaSt]), and so by duality BCC can be expected to minimize \(\mathcal{W}\).

Similarly, one may conjecture that, at least (and probably only) in low dimensions, the minimum of \(\mathcal{W}\) is achieved by some particular lattice.

Proving the conjecture belongs to the wider class of crystallization problems. A typical question of this sort is, given a potential \(V\) in any dimension, to determine the point positions that minimize
\[
\sum_{i \neq j} V\left(x_{i}-x_{j}\right)
\]
(with some kind of boundary condition), or rather
\[
\lim _{R \rightarrow \infty} \frac{1}{\left|B_{R}\right|} \sum_{i \neq j, x_{i}, x_{j} \in B_{R}} V\left(x_{i}-x_{j}\right),
\]

\begin{figure}
\includegraphics[alt={},max width=\textwidth]{https://cdn.mathpix.com/cropped/2dc3ac62-ec3d-49f7-8ef7-ddd579cb3e1e-079.jpg?height=375&width=845&top_left_y=423&top_left_x=538}
\captionsetup{labelformat=empty}
\caption{Figure 4.3. BCC and FCC lattices}
\end{figure}
and to determine whether the minimizing configurations are perfect lattices. Such questions are fundamental in order to understand the crystalline structure of matter. They also arise in the arrangement of Fekete points [SK] and the "Cohn-Kumar conjecture" [CoKu]. One should immediately stress that there are very few positive results in that direction in the literature (in fact it is very rare to have a proof that the solution to any minimization problem is periodic). Some exceptions include the two-dimensional sphere packing problem, for which Radin [Ra] showed that the minimizer is the triangular lattice, and an extension of this by Theil Th for a class of very short range Lennard-Jones potentials. The techniques used there do not apply to Coulomb interactions, which are much longer range. Let us mention another recent positive result. The question of minimization of \(\mathcal{W}\) can also be very informally rephrased as that of finding
\[
\min "\left\|\sum_{p} \delta_{p}-1\right\|_{\left(H^{1}\right)^{*}} "
\]
where the quantity is put between brackets to recall that \(\delta_{p}\) does not really belong to the dual of the Sobolev space \(H^{1}\) but rather has to be computed in the renormalized way that defines \(\mathcal{W}\). A closely related problem is to find
\[
\min \left\|\sum_{p} \delta_{p}-1\right\|_{\mathrm{Lip}^{*}},
\]
and it turns out to be much easier. It is shown by Bourne-Peletier-Theil in BPT with a relatively short proof that again the triangular lattice achieves the minimum.

We finish by referring to some extra results.
With Rota Nodari, in [RNSe], we showed the equivalence between several ways of phrasing the minimization of \(W\) in dimension 2 over a finite size box : minimization with prescribed boundary trace and minimization among periodic configurations. In all cases, we were able to prove, in the spirit of [ACO], that the energy density and the points were uniformly distributed at any scale >> 1, in good agreement with (but of course much weaker than!) the conjecture of periodicity of the minimizers.

Even though the minimization of \(\mathcal{W}\) is only conjectural, it is natural to view it as (or expect it to be) a quantitative "measure of disorder" of a configuration of points in the plane. In this spirit, with Borodin [BSe], we used \(W\) (or rather a variant of it) in dimensions 1 and 2 to quantify and compute explicitly the disorder of some classic random point processes in the plane and on the real line.

\section*{5 Deriving \(\mathcal{W}\) as the large \(n\) limit : lower bound via a general abstract method}

Our goal in this chapter is to pass to the limit \(n \rightarrow \infty\) in the results obtained in Chapter 3, starting from Proposition 3.6, in order to extract \(\mathcal{W}\) as a limiting energy. The main task is to obtain a lower bound in the limit \(n \rightarrow \infty\), which is expressed in terms of an average of \(\mathcal{W}\) with respect to a suitable measure that encodes all the possible blow-up profiles. This is accomplished via a general method which can be formulated abstractly, and which we start by presenting.

\subsection*{5.1 Lower bound for 2-scales energies}

In this section we present the abstract framework which serves to prove lower bounds on energies containing two scales (one much smaller than the other). The question is to deduce from a \(\Gamma\)-convergence (as defined in section 2.1) result at a certain scale a statement at a larger scale. The framework can thus be seen as a type of \(\Gamma\)-convergence result for 2-scale energies. The lower bound is expressed in terms of a probability measure, which can be seen as a Young measure on profiles (i.e. limits of the configuration functions viewed in the small scale). The method is similar in spirit to that of Alberti-Müller AlMu, where they introduce what they call "Young measures on micropatterns," but differs a bit, in particular in the fact that it is based on the use of Wiener's multiparameter ergodic theorem, following a suggestion of S. R. S. Varadhan.

Let us first give a rough idea of the type of situation we wish to consider. Let us assume we want to bound from below an energy which is the average over large (as \(\varepsilon \rightarrow 0\) ) domains \(\Omega_{\varepsilon}\) of some nonnegative energy density \(e_{\varepsilon}(u)\), defined on a space of functions \(X\) (functions over \(\mathbb{R}^{n}\) ), \(f_{\Omega_{\varepsilon}} e_{\varepsilon}(u(x)) d x\), and we know the \(\Gamma\)-liminf behavior of \(e_{\varepsilon}(u)\) on small (i.e. here, bounded) scales - here the two scales are the finite scale 1 and the large scale corresponding to the diameter of the large domain \(\Omega_{\varepsilon}\). By this we mean that we know how to obtain bounds from below independent of \(\varepsilon\), say for example we can prove that
\[
\liminf _{\varepsilon \rightarrow 0} \int_{B_{R}} e_{\varepsilon}(u) d x \geq \int_{B_{R}} e(u) d x .
\]

However we cannot always directly apply such a knowledge to obtain a lower bound on the average over large domains : A natural idea is to cut the domain \(\Omega_{\varepsilon}\) into boxes of fixed size \(R\), to obtain lower bounds on each box (say of the type (5.1)) and add them together. By doing so, we may lose some information on the behavior of the function on the boundary of the boxes, which would be necessary
to obtain a nontrivial lower bound. Moreover, we only get a lower bound by a number (related to the minimal value that the lower bound can take, say e.g. \(\left.\min _{u} \int_{B_{R}} e(u) d x\right)\), while we would prefer instead a lower bound which is still a function depending on the \(u\) 's, i.e. on limits of the configuration \(u_{\varepsilon}\). This is achieved by using the multiparameter ergodic theorem, as we shall now describe.

Let us turn to more precise statements. Let \(\Omega\) be a compact set of positive measure in \(\mathbb{R}^{d}\), satisfying
\[
\lim _{\varepsilon \rightarrow 0} \frac{|(\Omega+\varepsilon x) \Delta \Omega|}{|\Omega|}=0
\]
(where △ denotes the symmetric difference between sets). For each \(\varepsilon\), let \(f_{\varepsilon}(x, u)\) be a functional depending on \(x\), defined on a space of functions on \(\mathbb{R}^{d}\), assumed to be a Polish space, and denoted \(X\). We require \(f_{\varepsilon}\) to be measurable functions on \(\Omega \times X\). Let us emphasize that \(u\) lives on the blown-up sets \(\frac{1}{\varepsilon} \Omega\), i.e. on the large scale, whereas \(x \in \Omega\) lives on the small scale.

Example 5.1. The function given by
\[
f_{\varepsilon}(x, u)=\int p(x) e_{\varepsilon}(u) \chi(y) d y
\]
where \(\chi\) is a cut-off function supported in \(B(0,1), e_{\varepsilon}\) is the energy density, and \(p\) is a function on \(\Omega\). The function \(p\) can be interpreted as a weight depending on \(x\), if \(p\) is constant then the functionals \(f_{\varepsilon}(x, \cdot)\) do not depend on \(x\).

We denote by \(\theta_{\lambda}\) the action of \(\mathbb{R}^{d}\) on the space \(X\) by translations, i.e. \(\theta_{\lambda} u=\) \(u(\lambda+\cdot)\) (it could be a more general action, but for the applications we have in mind, the action of translations is really what we need), and we require that \((\lambda, u) \mapsto \theta_{\lambda} u\) is continuous with respect to each variable. We also define the following groups of transformations on \(\mathbb{R}^{d} \times X\) :
\[
T_{\lambda}^{\varepsilon}(x, u)=\left(x+\varepsilon \lambda, \theta_{\lambda} u\right), \quad T_{\lambda}(x, u)=\left(x, \theta_{\lambda} u\right) .
\]
We assume we are looking at a global energy of the form
\[
F_{\varepsilon}(u)=\int_{\Omega} f_{\varepsilon}\left(x, \theta_{\frac{x}{\varepsilon}} u\right) d x
\]

Example 5.2. If the local functional \(f_{\varepsilon}(x, u)\) is given by
\[
f_{\varepsilon}(x, u)=\int_{y \in \mathbb{R}^{d}} e_{\varepsilon}(u) \chi(y) d y
\]
where \(\chi(y)\) is a cut-off function of integral 1 supported in say \(B(0,1)\), and \(e_{\varepsilon}\) is the local energy density (this is the simpler case of Example 5.1 where \(f_{\varepsilon}(x, u)\) does
not depend on \(x\) ), then, with the previous definition, \(F_{\varepsilon}\) is equal to
\[
\begin{aligned}
F_{\varepsilon}(u) & =f_{x \in \Omega}\left[\int_{y \in \mathbb{R}^{d}} \chi(y) e_{\varepsilon}\left(u\left(\frac{x}{\varepsilon}+y\right)\right) d y\right] d x \\
& =\frac{\varepsilon^{d}}{|\Omega|} \int_{y \in \mathbb{R}^{d}} \int_{\frac{1}{\varepsilon} \Omega+y} \chi(y) e_{\varepsilon}(u(z)) d y d z \\
& \approx \frac{\varepsilon^{d}}{|\Omega|} \int_{\frac{1}{\varepsilon} \Omega}\left[\int_{y} \chi(y) d y\right] e_{\varepsilon}(u(z)) d z=\int_{\frac{1}{\varepsilon} \Omega} e_{\varepsilon}(u(z)) d z .
\end{aligned}
\]
The first equality is simply a change of variables \(z=\frac{x}{\varepsilon}+y\). Between the second and the third line, we note that the sets \(\frac{1}{\varepsilon} \Omega+y\) over which we integrate are almost constant : \(\frac{1}{\varepsilon} \Omega\) is of size \(\frac{1}{\varepsilon} \gg 1\) and we translate it by a small \(y \in B(0,1)\). Therefore, an application of Fubini's theorem and the use of (5.2) allow us to exchange the integration over \(y \in \mathbb{R}^{d}\) and the one over \(z \in \frac{1}{\varepsilon} \Omega+y \approx \frac{1}{\varepsilon} \Omega\). Writing \(f_{\frac{1}{\varepsilon} \Omega} e_{\varepsilon}(u(z)) d z\) in this fashion can be seen as a way to use a smooth partition of unity.

We will make the following assumptions :
\begin{itemize}
\item[(i)] (bound from below) The functionals \(f_{\varepsilon}\) are bounded below by a constant independent of \(\varepsilon\) (for convenience we suppose, up to adding a constant, that \(f_{\varepsilon} \geq 0\) ).
\item[(ii)] (coercivity and \(\Gamma\)-liminf) There exists a nonnegative measurable function \(f\) on \(\Omega \times X\), such that the following holds : if the quantities
\[
\int_{K_{R}} f_{\varepsilon}\left(T_{\lambda}^{\varepsilon}\left(x_{\varepsilon}, u_{\varepsilon}\right)\right) d \lambda
\]
are bounded (when \(\varepsilon \rightarrow 0\) ) for any \(R\), then \(\left(x_{\varepsilon}, u_{\varepsilon}\right)\) has a convergent subsequence, converging to some \((x, u)\) and
\[
\liminf _{\varepsilon \rightarrow 0} f_{\varepsilon}\left(x_{\varepsilon}, u_{\varepsilon}\right) \geq f(x, u) .
\]
\end{itemize}

The next step is to define what we announced as "Young measures on profiles." For \(u\) in \(X\), we let \(P_{\varepsilon}\) be the probability measure on \(\Omega \times X\) obtained by pushing forward the normalized Lebesgue measure on \(\Omega\) by the map
\[
\left\{\begin{aligned}
\Omega & \rightarrow \Omega \times X \\
x & \mapsto\left(x, \theta_{\frac{x}{\varepsilon}} u\right) .
\end{aligned}\right.
\]
It is equivalent to define \(P_{\varepsilon}\) as the probability measure such that for any \(\Phi \in\) \(C^{0}(\Omega \times X)\) :
\[
\int \Phi(x, v) d P_{\varepsilon}(x, v)=\int_{\Omega} \Phi\left(x, \theta_{\frac{x}{\varepsilon}} u\right) d x .
\]
We are thus considering the probability measures on the translates of the blow-ups of a given function \(u\) with the average obtained by centering the blow-up uniformly over the points of \(\Omega\). Formally one can write :
\[
P_{\varepsilon}=\int_{\Omega} \delta_{\left(x, \theta_{\frac{x}{\varepsilon}} u\right)} d x
\]

One can also be more precise by viewing \(u \mapsto P_{\varepsilon}\) as an embedding
\[
\left\{\begin{aligned}
\phi_{\varepsilon}: & X \rightarrow \mathcal{P}(\Omega \times X) \\
& u \mapsto f_{\Omega} \delta\left(x, \theta_{\frac{x}{\varepsilon}} u\right) d x
\end{aligned}\right.
\]
where \(\mathcal{P}(S)\) denotes the space of Borel probability measures on \(S\). Note that the first variable \(x\) is just there to keep the memory of the blow-up center. The first marginal of \(P_{\varepsilon}\) is always equal to the normalized Lebesgue measure on \(\Omega\), regardless of the function \(u\). Also, the probability here is that of an analyst : the embedding \(\phi_{\varepsilon}\) is completely deterministic.

If \(P_{\varepsilon}=\phi_{\varepsilon}\left(u_{\varepsilon}\right)\) for a sequence of functions \(u_{\varepsilon}\) has a limit as \(\varepsilon \rightarrow 0\), that limit can be seen as a Young measure, but encoding the whole blown-up profiles \(u=\lim _{\varepsilon \rightarrow 0} \theta_{\frac{x}{\varepsilon}} u_{\varepsilon}\) rather than only the limiting values of \(u_{\varepsilon}\) at \(x\), as is the case with the usual definition of Young measures (for which we refer to [Eva]). For example, if the functions \(u\) represent distributions of points, and if these form a lattice packed at scale \(\varepsilon\), the result is the average over a fundamental domain of the lattice "seen" from every possible origin. In a more general situation, \(P\) encodes the respective weights of the possible point patterns that emerge locally. One could imagine for example in dimension 2 a probability with weigth \(p\) on triangular lattice configurations and weight \(1-p\) on square lattice configurations.

By definition of \(P_{\varepsilon}\), we can rewrite the global energy \(F_{\varepsilon}\) as the integral of the local energy \(f_{\varepsilon}\) with respect to \(P_{\varepsilon}\) :
\[
F_{\varepsilon}\left(u_{\varepsilon}\right)=f_{\Omega} f_{\varepsilon}\left(x, \theta_{\frac{x}{\varepsilon}} u_{\varepsilon}\right) d x=\int_{\Omega \times X} f_{\varepsilon}(x, v) d P_{\varepsilon}(x, v)
\]
Now, if we are able to find a limit \(P\) to the probability measures \(P_{\varepsilon}\) as \(\varepsilon \rightarrow 0\), we may hope to write
\[
\liminf _{\varepsilon \rightarrow 0} \int f_{\varepsilon} d P_{\varepsilon} \geq \int f d P
\]
where \(f\) is given by assumption (ii). This will indeed hold and is reminiscent of Fatou's lemma (indeed the sequence \(\left\{f_{\varepsilon}\right\}\) is, by assumption, bounded below). The last step is to combine this with the multiparameter ergodic theorem of Wiener (see [Bec]), whose statement we recall :

Theorem 5.1 (Multiparameter ergodic theorem). Let \(X\) be a Polish (complete separable metric) space with a continuous d-parameter group \(\Theta_{\lambda}\) acting on it. Assume \(P\) is a \(\Theta\)-invariant probability measure on \(X\). Then for all \(f \in L^{1}(P)\), we have
\[
\int f(u) d P(u)=\int f^{*}(u) d P(u)
\]
where
\[
f^{*}(u):=\lim _{R \rightarrow+\infty} \int_{K_{R}} f\left(\theta_{\lambda} u\right) d \lambda \quad \text { P-a.e. }
\]
We may replace the cubic domains \(K_{R}\) by any family of reasonable shapes, such as balls, etc (more precisely a Vitali family, see [Bec] for the conditions).

Let us now give the statement of the abstract result. It originally appeared in SS6 in the case where the energy density does not depend on the blow-up center \(x\), and was then generalized in SS7.

Theorem 5.2 (Lower bound for two-scale energies SS7]). Assume \(\Omega, X,\left\{\theta_{\lambda}\right\},\left\{f_{\varepsilon}\right\}_{\varepsilon}\), \(f,\left\{F_{\varepsilon}\right\}_{\varepsilon}\) are as above and satisfy assumptions (i)-(ii). Assume \(\left\{u_{\varepsilon}\right\}_{\varepsilon}\), a family of elements of \(X\), is such that \(\left\{F_{\varepsilon}\left(u_{\varepsilon}\right)\right\}_{\varepsilon}\) is bounded, and let \(P_{\varepsilon}=\phi_{\varepsilon}\left(u_{\varepsilon}\right)\). Then one may extract a subsequence \(\left\{P_{\varepsilon}\right\}_{\varepsilon}\) such that
\begin{itemize}
\item[1.] \(\left\{P_{\varepsilon}\right\}_{\varepsilon}\) converges weakly in the sense of probabilities, to some probability measure \(P \in \mathcal{P}(\Omega \times X)\), whose first marginal is the normalized Lebesgue measure on \(\Omega\).
\item[2.] The limit \(P\) is \(T_{\lambda}\)-invariant.
\item[3.] For \(P\)-almost every point \((x, u)\), there is some \(x_{\varepsilon}\) such that \(\left(x_{\varepsilon}, \theta_{\frac{x_{\varepsilon}}{\varepsilon}} u_{\varepsilon}\right) \rightarrow\) \((x, u)\). (Thus \(P\) is indeed an average over possible local limits.)
\item[4.] The following lim inf holds :
\[
\liminf _{\varepsilon \rightarrow 0} F_{\varepsilon}\left(u_{\varepsilon}\right) \geq \int f(x, u) d P(x, u)=\int f^{*}(x, u) d P(x, u)
\]
with
\[
f^{*}(x, u):=\lim _{R \rightarrow+\infty} f_{K_{R}} f\left(T_{\lambda}(x, u)\right) d \lambda=\lim _{R \rightarrow+\infty} f_{K_{R}} f\left(x, \theta_{\lambda} u\right) d \lambda .
\]
\end{itemize}

