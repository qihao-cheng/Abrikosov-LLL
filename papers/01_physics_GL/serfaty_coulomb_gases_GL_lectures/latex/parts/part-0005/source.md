As we have seen, the term \(\int \frac{\left(1-|u|^{2}\right)^{2}}{2 \varepsilon^{2}}\) prefers Meissner states \(\rho \simeq 1\), or states with vortices of lengthscale scale \(\varepsilon\), while it disfavors the normal state \(\rho=0\). By explicit computation, the quantity \(\left|\nabla_{A} u\right|^{2}\) is in trigonometric form
\[
\left|\nabla_{A} u\right|^{2}=|\nabla \rho|^{2}+\rho^{2}|\nabla \varphi-A|^{2} .
\]
The term \(\int_{\Omega}\left|\nabla_{A} u\right|^{2}\) thus favors \(\rho\) to be constant and
\[
\nabla \varphi \approx A .
\]
The term \(\int\left|\nabla \times A-h_{\mathrm{ex}}\right|^{2}\) "prefers" the induced field \(h=\nabla \times A\) to "align" with the applied field \(h_{\mathrm{ex}}\) :
\[
\nabla \times A \approx h_{\mathrm{ex}}
\]
Taking the curl of (7.8) and combining with (7.6) and (7.9) leads to the formal relation
\[
2 \pi \sum_{i} d_{i} \delta_{a_{i}} \approx h_{\mathrm{ex}}
\]
which indicates at least heuristically that when \(h_{\mathrm{ex}}\) is not small, there should be vortices (otherwise the left-hand side would vanish). The question of understanding what (7.10) exactly means and in what sense, and what configurations of points \(a_{i}\) satisfy this assertion, is the core of the matter of our study. Based
on what we have seen in previous chapters, we can expect that the configuration of vortex points \(a_{i}\) (with degrees \(d_{i}=1\) ) which best approximates the uniform distribution of density \(h_{\mathrm{ex}}\) in (7.10), is the triangular Abrikosov lattice of density \(h_{\mathrm{ex}}\). We will see that this becomes true only when \(h_{\mathrm{ex}}\) is large enough, because as seen above, it costs a fixed amount \(\pi d^{2}|\log \varepsilon|\) in the term \(\int|\nabla \varphi|^{2}\) to create one vortex. This way, the size of \(A\), which is of order \(h_{\mathrm{ex}}\) by (7.9), has to become significantly larger than \(|\log \varepsilon|\) for this heuristics to be completely correct. Below this threshold, boundary effects are also important, as we shall see, and the true optimal distribution of the vortices is a constant distribution in a subdomain of \(\Omega\), analogous to the equilibrium measure for Coulomb gases. We will next give more precise heuristics related to these facts, and give a complete proof in Chapter 9.

\subsection*{7.3.2 The vorticity measure and the London equation}

The precise meaning to give to relations of the form (7.6) and (7.10) is given via the vorticity measure (or vorticity) of a configuration, defined by
\[
\mu(u, A)=\operatorname{curl}\left\langle i u, \nabla_{A} u\right\rangle+h
\]
which is a gauge-invariant quantity. It was first introduced in this form in [SS2], and is the gauge-invariant analogue of the Jacobian determinant of \(u\) seen as a map from \(\mathbb{R}^{2}\) to \(\mathbb{R}^{2}\) in the outlook popularized by Jerrard and Soner JSo, itself previously viewed in [BBH] as the Hopf differential of the map \(u\). It is also the analogue of the vorticity of a fluid. Note that in trigonometric representation we have
\[
\mu(u, A)=\operatorname{curl}(j+A)=\operatorname{curl}\left(\rho^{2}(\nabla \varphi-A)+A\right) \approx \operatorname{curl} \nabla \varphi
\]
at least when \(\rho\) is close to 1 , as is expected in the limit \(\varepsilon \rightarrow 0\). This is why, in view of (7.6), we may write the heuristic relation
\[
\mu(u, A) \approx 2 \pi \sum_{i} d_{i} \delta_{a_{i}} .
\]
This relation holds in the asymptotics of \(\varepsilon \rightarrow 0\), and its proper meaning will be given in the next chapter. Suffice it for now to say that it is more correct to replace the sum of Dirac masses in the right-hand side of (7.12) by Diracs smeared out at the scale \(\varepsilon\) - characteristic lengthscale of the vortices - that we denoted \(\delta_{a_{i}}^{(\varepsilon)}\), as alluded to in (1.3), and as done for the Coulomb gas.

Turning again to the functional (7.1), one may observe that for a fixed \(u\), the energy \(G_{\varepsilon}\) is a positive quadratic function of \(A\), thus always has a unique critical point in terms of \(A\), and that critical point is a minimum. We may thus always consider that without loss of generality, \(G_{\varepsilon}\) has been minimized with respect to \(A\), this decreases the energy and does not affect the zeroes of \(u\), i.e. the vortices and their degrees, which are the objects we wish to understand. This way, we may assume that the Euler-Lagrange equation associated with this minimization, which
is the second relation in (GL), is satisfied, together with its boundary condition:
\[
\begin{cases}-\nabla^{\perp} h=j=\left\langle i u, \nabla_{A} u\right\rangle & \text { in } \Omega \\ h=h_{\mathrm{ex}} & \text { on } \partial \Omega .\end{cases}
\]
Taking the curl of this equation, one obtains \(-\Delta h=\operatorname{curl} j\), which we can rewrite, by definition of \(\mu\), as
\[
\begin{cases}-\Delta h+h=\mu(u, A) & \text { in } \Omega \\ h=h_{\mathrm{ex}} & \text { on } \partial \Omega .\end{cases}
\]
This is exactly the rigorous version of the London equation (1.3), which directly relates the vorticity \(\mu\) and the induced magnetic field \(h\). Another way of writing it is that
\[
h(x)=h_{\mathrm{ex}}+\int_{\Omega} G_{\Omega}(x, y)\left(\mu(u, A)-h_{\mathrm{ex}}\right)(y) d y
\]
where \(G_{\Omega}\) is a Green-type function (or more correctly a Yukawa potential) of the domain with Dirichlet boundary condition, solution to
\[
\begin{cases}-\Delta G_{\Omega}(\cdot, y)+G_{\Omega}(\cdot, y)=\delta_{y} & \text { in } \Omega \\ G_{\Omega}(\cdot, y)=0 & \text { on } \partial \Omega .\end{cases}
\]

This shows that \(h\) can be mathematically seen as the potential generated by the vorticity distribution \(\mu(u, A)\) via \(G_{\Omega}\). This kernel depends on the domain, but its leading contribution is the Coulomb kernel in dimension \(2,-\frac{1}{2 \pi} \log |x|\), hence the origin of the analogy with the 2D Coulomb gas, as explained in Chapter 1.

Note that when the vorticity vanishes, the London equation reduces to
\[
\begin{cases}-\Delta h+h=0 & \text { in } \Omega \\ h=h_{\mathrm{ex}} & \text { on } \partial \Omega,\end{cases}
\]
hence (up to dividing by \(h_{\mathrm{ex}}\) ) we can expect a particular role to be played by the function \(h_{0}\), solution of
\[
\begin{cases}-\Delta h_{0}+h_{0}=0 & \text { in } \Omega \\ h_{0}=1 & \text { on } \partial \Omega,\end{cases}
\]
which depends only on the domain \(\Omega\) and exhibits exponential decay away from \(\partial \Omega\). The situation expected when there are no vortices is to have \(h \approx h_{\mathrm{ex}} h_{0}\), which physically corresponds to the Meissner effect, for which it is said that the applied magnetic field is expelled by the superconducting sample and only penetrates in it in a layer localized near the boundary (in our normalization, this layer has characteristic lengthscale 1, but physically, it is the so-called penetration depth).

\subsection*{7.3.3 Approximation to the energy and formal derivation of the first critical field}

We may now justify (1.2), which we recall here :
\[
G_{\varepsilon}(u, A) \approx \frac{1}{2} \int_{\Omega}|\nabla h|^{2}+\left|h-h_{\mathrm{ex}}\right|^{2}
\]
with \(h=\nabla \times A\) solving (7.14). Taking the norm of (7.13) we may compute that in trigonometric form \(|\nabla h|^{2}=|j|^{2}=\rho^{4}|\nabla \varphi-A|^{2}\). Comparing with (7.7) we thus have
\[
\int_{\Omega}\left|\nabla_{A} u\right|^{2}=\int_{\Omega}|\nabla \rho|^{2}+\frac{|\nabla h|^{2}}{\rho^{2}} .
\]
But for any solution of (GL), it holds that \(|u| \leq 1\) (this can be checked using the maximum principle on the equation satisfied by \(|u|\) ). We may thus bound from below
\[
\int_{\Omega}\left|\nabla_{A} u\right|^{2} \geq \int_{\Omega}|\nabla h|^{2}
\]
and we expect almost equality in view of the heuristic relation \(\rho \approx 1\). The difference will turn out to be indeed negligible as \(\varepsilon \rightarrow 0\) as a by-product of our analysis, based on comparing ansatz-free lower bounds and upper bounds obtained by explicit constructions.

Once (7.19) is established, deriving the first critical field can be done formally: at the point where the first vortices appear, we can expect that the induced magnetic field is well approximated to leading order by the magnetic field generated in the situation with no vortices, i.e. \(h_{\mathrm{ex}} h_{0}\). One may then expand around that function by setting \(h=h_{\mathrm{ex}} h_{0}+h_{1, \varepsilon}\) where \(h_{1, \varepsilon}\) is seen as a correction term, insert this into (7.19) and expand in terms of this splitting. This yields
\[
\begin{gathered}
G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right) \approx \frac{h_{\mathrm{ex}}^{2}}{2} \int_{\Omega}\left|\nabla h_{0}\right|^{2}+\left|h_{0}-1\right|^{2}+\frac{1}{2} \int_{\Omega}\left|\nabla h_{1, \varepsilon}\right|^{2}+\left|h_{1, \varepsilon}\right|^{2} \\
+h_{\mathrm{ex}} \int_{\Omega}\left(-\Delta h_{1, \varepsilon}+h_{1, \varepsilon}\right)\left(h_{0}-1\right) \\
=\frac{h_{\mathrm{ex}}^{2}}{2} \int_{\Omega}\left|\nabla h_{0}\right|^{2}+\left|h_{0}-1\right|^{2}+\frac{1}{2} \int_{\Omega}\left|\nabla h_{1, \varepsilon}\right|^{2}+\left|h_{1, \varepsilon}\right|^{2} \\
+h_{\mathrm{ex}} \int_{\Omega}\left(h_{0}-1\right) \mu\left(u_{\varepsilon}, A_{\varepsilon}\right),
\end{gathered}
\]
where for the cross-term we have used an integration by parts, and (7.14) with (7.18). With the approximate relation (7.12) and estimating \(\frac{1}{2} \int_{\Omega}\left|\nabla h_{1, \varepsilon}\right|^{2}+h_{1, \varepsilon}^{2}\) as the cost to create a vortex, i.e. \(\pi \sum_{i} d_{i}^{2}|\log \varepsilon|\) by the heuristic of Section 7.2.2, we are led to
\[
G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right) \approx \frac{h_{\mathrm{ex}}^{2}}{2} \int_{\Omega}\left|\nabla h_{0}\right|^{2}+\left|h_{0}-1\right|^{2}+\pi \sum_{i} d_{i}^{2}|\log \varepsilon|+2 \pi h_{\mathrm{ex}} \sum_{i} d_{i}\left(h_{0}-1\right)\left(a_{i}\right) .
\]
The energy of a configuration with vortices thus becomes smaller than that of the vortex-free Meissner solution if we can have
\[
\pi \sum_{i} d_{i}^{2}|\log \varepsilon|+2 \pi h_{\mathrm{ex}} \sum_{i} d_{i}\left(h_{0}-1\right)\left(a_{i}\right) \leq 0 .
\]

Noting that \(h_{0}-1 \leq 0\) in \(\Omega\) by the maximum principle applied to the equation (7.18), a quick examination shows that this can be first achieved when
\[
h_{\mathrm{ex}} \geq \frac{|\log \varepsilon|}{2 \max _{\Omega}\left|h_{0}-1\right|}
\]
and with vortices that have degrees \(d_{i}=+1\), located at the point(s) where \(h_{0}-1\) achieves its minimum (or equivalently \(\left|h_{0}-1\right|\) achieves its maximum). This gives the leading order value of the first critical field
\[
H_{c_{1}} \sim \frac{1}{2 \max _{\Omega}\left|h_{0}-1\right|}|\log \varepsilon| \quad \text { as } \varepsilon \rightarrow 0 .
\]
This heuristic is in fact correct, it first appeared (in a slightly different but equivalent form) in [BR2], it was then justified rigorously in [Se1]. A proof of the most precise result can be found in [SS4, Chap. 12].

This expansion of \(H_{c_{1}}\) confirmed and made more precise the expansion known to physicists, e.g. in [DeG], by giving the exact prefactor in terms of the domain \(\Omega\), and locating the points of nucleation of the first vortices. As soon as there is more than one vortex accumulating near one of the optimal point(s), the Coulomb repulsion between vortices starts to kick in, and slightly delays the onset of more vortices. Again for details we refer to [SS4].

We will see in Chapter 9 how to derive more information about the number and optimal distribution of vortices above \(H_{c_{1}}\).

\section*{8 Main mathematical tools for Ginzburg-Landau}

Mathematicians started to get interested in the Ginzburg-Landau model mostly in the 90's, with Berger-Chen, Chapman, Rubinstein, Schatzman, Du, Gunzburger, Baumann, Phillips, cf. e.g. to the review papers [Chap1, DGP]. Then, Bethuel-Brezis-Hélein [BBH] were the first to introduce tools to systematically study vortices, their exact profile and their asymptotic energy (with important input from Hervé-Hervé [HH] and Mironescu [Mi]). They did it in the simplified context of the two-dimensional Ginzburg-Landau equation not containing the magnetic gauge (set \(A \equiv 0, h_{\mathrm{ex}} \equiv 0\) in (GL)), and under an a priori bound \(C|\log \varepsilon|\) on the energy, which allows only for a fixed number of vortices as \(\varepsilon \rightarrow 0\). The analysis of that model was completed by many works, including the precise study of solutions by Comte-Mironescu [CM1], CM2], and the monograph of Pacard-Rivière [PaRi].

The analysis of the simplified model was adapted to the model with gauge but with a different boundary condition and still the same a priori bound, by Bethuel and Rivière [BR1,BR2], still in dimension 2. The three-dimensional (more physical) versions were first studied in Rivière [Ri], and later in LR, JSo, BBO, BJOS, among others. For a (slightly outdated) review, we refer to SS4, Chap. 14].

An important challenge after these works was to be able to treat the case where the a priori bound is released and the number of vortices blows up as \(\varepsilon \rightarrow 0\), as really happens in the full model with magnetic field. There are two main related technical tools that have been widely used and applied in such a situation. The first is the "vortex balls construction" method introduced independently by Jerrard Je and Sandier Sa, which allows to get completely general lower bounds for the energy of a configuration in terms of its vortices (regardless of their number and degrees). The second is the so-called "Jacobian estimate" which gives a quantitative estimate and meaning for (7.12), i.e. relates the vorticity of an arbitrary configuration, as defined in (7.11) (or the Jacobian in the gauge-independent version) to its underlying vortices.

\subsection*{8.1 The ball construction method}

As mentioned, the ball construction method was first introduced in two slightly different variants in [Sa] and Je], and it was reworked and improved over the years e.g. SS8, SS4, SS5, JSp, and extended to higher dimensions JSo, Sa2. It would be too long here to prove the best-to-date results, but we will give an idea of the method and a statement of results. The main question in the end, for what we
need here, was to obtain estimates on the energy that allow for only an error of a constant per vortex.

\subsection*{8.1.1 A sketch of the method}

The method consists in starting by understanding lower bounds for unit-valued complex functions in the plane.

A lower bound on an annulus Assume that \(u\) is a (complex-valued) function mapping an annulus (say centered at the origin) to the unit circle, in other words \(|u|=1\) in \(B_{R} \backslash B_{r}\). If \(u\) is sufficiently regular (say, continuous, for more refined assumptions, see BN1, BN2 and references therein), we can define its degree as the integer
\[
d=\operatorname{deg}\left(u, \partial B_{t}\right):=\frac{1}{2 \pi} \int_{\partial B_{t}}\left\langle i u, \frac{\partial u}{\partial \tau}\right\rangle=\frac{1}{2 \pi} \int_{\partial B_{t}} \frac{\partial \varphi}{\partial \tau},
\]
which is constant over \(t \in[r, R]\) and where we have written \(u=e^{i \varphi}\) for \(\varphi\) some real-valued lifting of \(u\) (for questions of existence and regularity of a lifting see BM and references therein). We may then write
\[
\begin{aligned}
\int_{B_{R} \backslash B_{r}}|\nabla u|^{2} & =\int_{B_{R} \backslash B_{r}}|\nabla \varphi|^{2} \geq \int_{r}^{R} \int_{\partial B_{t}}\left|\frac{\partial \varphi}{\partial \tau}\right|^{2} d t \\
& \geq \int_{r}^{R}\left(\int_{\partial B_{t}} \frac{\partial \varphi}{\partial \tau}\right)^{2} \frac{d t}{2 \pi t}
\end{aligned}
\]
where the second relation follows by an application of Cauchy-Schwarz's inequality (note the similarity with the proof of Lemma 3.12). We then recognize the degree \(d\) and may write
\[
\int_{B_{R} \backslash B_{r}}|\nabla u|^{2} \geq \int_{r}^{R} \frac{4 \pi^{2} d^{2}}{2 \pi t} d t=2 \pi d^{2} \log \frac{R}{r},
\]
and there is equality if and only if \(\frac{\partial \varphi}{\partial \tau}\) is constant on each circle \(\partial B_{t}\), which amounts in the end to \(u\) being of the form \(e^{i\left(\theta+\theta_{0}\right)}\) in polar coordinates centered at the center of the annulus. The lower bound (8.3) is general and is the building block for the theory. It does show how a vortex of degree \(d\) induces a logarithmic cost, as in (7.3).

In a Ginzburg-Landau configuration with vortices, we will not have \(|u|=1\) everywhere, but we can expect that \(|u| \approx 1\) except in small regions of scale \(\varepsilon\) around the vortex cores. We can expect to be able to localize the "bad regions" where \(|u|\) is far from 1, which must contain all the vortices, in balls of size \(C \varepsilon\). We may then center around each such ball an annulus of inner radius \(C \varepsilon\) and outer radius \(R\) (the largest possible so that it does not intersect any other vortex), and then the estimate (8.3) yields on such an annulus a lower bound by \(\pi d^{2} \log \frac{R}{C \varepsilon} \sim \pi d^{2} \log \frac{1}{\varepsilon}\)
at leading order as \(\varepsilon \rightarrow 0\). If we can build such annuli that are disjoint, then we may add the lower bounds obtained this way and obtain a global lower bound of the form
\[
\int|\nabla u|^{2} \geq \pi \sum_{i} d_{i}^{2}(|\log \varepsilon|+O(1)) \quad \text { as } \varepsilon \rightarrow 0
\]
where \(d_{i}\) are the degrees of the vortices. Two questions remain: first to find an algorithm to build such disjoint annuli in some optimal way, and second to handle the fact that we do not really have \(|u|=1\) outside of small balls, but rather \(|u| \approx 1\), with a control via the energy term \(\int_{\Omega} \frac{\left(1-|u|^{2}\right)^{2}}{2 \varepsilon^{2}}\). These questions are answered in a slightly different way by both the methods of Je and Sa ; we now give the main elements.

Construction of initial balls To initiate the ball construction, one does need some weak upper bound on the energy, of the form
\[
G_{\varepsilon}(u, A) \leq C \varepsilon^{\alpha-1}, \quad \alpha \in(0,1)
\]
which implies
\[
\int_{\Omega}|\nabla \rho|^{2}+\frac{\left(1-\rho^{2}\right)^{2}}{2 \varepsilon^{2}} \leq C \varepsilon^{\alpha-1}
\]
with \(\rho=|u|\). This control implies, for \(0<\delta<1\), a control of the total perimeter of the bad set \(\{\rho \leq 1-\delta\}\) via the co-area formula (cf. [EvGar]), this is the argument used by Sandier: by Cauchy-Schwarz, we have
\[
\int_{\Omega}|\nabla \rho|\left(1-\rho^{2}\right) \leq C \varepsilon^{\alpha}
\]
and the left-hand side is equal to
\[
\int_{0}^{+\infty}\left(1-t^{2}\right) \mathcal{H}^{1}(\{|\rho(x)|=t\}) d t
\]
where \(\mathcal{H}^{1}\) denotes the one-dimensional Hausdorff measure. The upper bound thus allows to find many level sets \(\{\rho \leq 1-\delta\}\), with \(\delta\) as small as a power of \(\varepsilon\), whose perimeter is small. A compact set of small perimeter can then be covered by disjoint closed balls \(B_{i}\) of radii \(r_{i}\), with \(\sum_{i} r_{i}\) controlled by that perimeter.

In Jerrard's construction, the initial balls are obtained differently. The use of the co-area formula is replaced by the following lemma, based on elementary arguments:

Lemma 8.1 (Lower bound on circles [Je], Lemma 2.3). Letting \(\rho\) be a real-valued function defined over \(B(x, r) \subset \mathbb{R}^{2}\) with \(r \geq \frac{1}{2} \varepsilon\), if \(m=\min _{\partial B(x, r)} \rho(x)\), we have
\[
\int_{\partial B(x, r)}|\nabla \rho|^{2}+\frac{\left(1-\rho^{2}\right)}{2 \varepsilon^{2}} \geq c_{0} \frac{(1-m)^{2}}{\varepsilon}
\]
for some universal constant \(c_{0}>0\).

This is another way of quantifying the cost of \(|u|\) being away from 1.
Then Jerrard only covers, again by disjoint closed balls of radii \(r_{i}\), the connected components of the set \(\left\{\rho \leq \frac{1}{2}\right\}\) on the boundary of which \(u\) has nonzero degree, and is able to do it in such a way that the radius \(r_{i}\) of each ball \(B_{i}\) is bounded above by \(\varepsilon\) times the energy that the ball contains.

Ball construction method Consider a collection of (disjoint closed) initial balls \(\mathcal{B}_{0}=\left\{B_{i}\right\}\) of radii \(r_{i}\), and let us assume to fix ideas that \(|u|=\rho=1\) outside of these balls. If we have disjoint annuli centered around these same balls, of inner radii \(r_{i}\) and outer radii \(R_{i}\), then we may add the lower bounds given by (8.3) to obtain
\[
\frac{1}{2} \int_{\Omega}|\nabla u|^{2} \geq \pi \sum_{i} d_{i}^{2} \log \frac{R_{i}}{r_{i}},
\]
where \(d_{i}\) is the degree of \(u\) on each annulus. We then see that these lower bounds combine nicely if all the ratios \(\frac{R_{i}}{r_{i}}\) are equal, because then
\[
\log \frac{R_{i}}{r_{i}}=\log \frac{\sum_{i} R_{i}}{\sum_{i} r_{i}}=\log s
\]
where \(s\) is the common ratio \(R_{i} / r_{i}\), in other words the common conformal factor of the annuli. Let us underline that this is the point where the construction is purely two-dimensional: in higher dimensions the energy \(\int|\nabla u|^{2}\) is not conformally invariant and the estimates on annuli would not involve logarithms and not combine well.

In order to apply this reasoning, the annuli need to all be disjoint. The idea of the ball construction method is to build such disjoint annuli by continuously growing jointly all the initial balls, keeping their centers fixed, and multiplying their radii by the same factor \(s \geq 1\), until \(s\) is large enough (typically of order \(1 / \varepsilon)\). This way the previous reasoning applies, and at least for \(s\) close enough to 1, the balls (hence the annuli) remain disjoint.

At some point during the growth process, two (or more) balls can become tangent to each other. The method then is to merge them into a ball that contains them both and has a radius equal to the sum of the radii of the merged ball. In other words, if \(B_{1}=B\left(a_{1}, r_{1}\right)\) and \(B_{2}=B\left(a_{2}, r_{2}\right)\) are tangent, we merge them into \(B^{\prime}=B\left(\frac{a_{1} r_{1}+a_{2} r_{2}}{r_{1}+r_{2}}, r_{1}+r_{2}\right)\). (The resulting ball can then intersect other balls, in which case one proceeds to another merging, etc, until all the balls are disjoint). The merging process preserves the total sum of the radii, and as for the degrees we have
\[
\operatorname{deg}\left(u, \partial B^{\prime}\right)=\operatorname{deg}\left(u, \partial B_{1}\right)+\operatorname{deg}\left(u, \partial B_{2}\right) .
\]
Thus the only problem is that the \(d_{i}^{2}\) do not add up nicely during merging. The price to pay is to give up on obtaining a lower bound with a \(\sum_{i} d_{i}^{2}\) factor, but rather to keep a lower bound by the smaller factor \(\sum_{i}\left|d_{i}\right|\) (here we use that the \(d_{i}\) 's are all integers). Such factors do add up nicely through merging since we have (8.5) during a merging, thus \(|d|=\left|d_{1}+d_{2}\right| \leq\left|d_{1}\right|+\left|d_{2}\right|\).

The fact that we need to abandon the hope of lower bounds by \(\sum_{i} d_{i}^{2}\) is completely natural, due to possible cancellations of singularities (or vortices) of \(u\). If \(u\) has a vortex of degree +1, and a nearby vortex of degree -1 at distance \(r\), once the associated balls have been merged, the total degree is 0, and one does not expect any substantial energy to lie in the annuli surrounding the merged balls.

After mergings, the old collection is replaced by the new collection (with merged balls) which is still made of disjoint balls, and the growth process is resumed, until some next intersection and merging happens, etc. The construction can then be stopped at any value of the parameter \(s\), depending on the desired final total radius of the balls, and the desired final lower bound.

Using this method and combining it with (8.3), one arrives at the following result, where for any ball \(B, r(B)\) will denote its radius. Also if \(\mathcal{B}\) is a collection of balls, \(\lambda \mathcal{B}\) is the collection of balls with same centers, and radii multiplied by \(\lambda\).

Proposition 8.2 (Ball construction). Let \(\mathcal{B}_{0}\) be a collection of disjoint closed balls in the plane. Assume \(u: \Omega \backslash \cup_{B \in \mathcal{B}_{0}} \rightarrow \mathbb{S}^{1}\). For any \(s \geq 1\) there exists a family of balls \(\mathcal{B}(s)\) such that the following holds.
\begin{itemize}
\item[-] \(\mathcal{B}(1)=\mathcal{B}_{0}\).
\item[-] For any \(s_{1} \leq s_{2}\) we have
\[
\cup_{B \in \mathcal{B}\left(s_{1}\right)} B \subset \cup_{B \in \mathcal{B}\left(s_{2}\right)} B .
\]
\item[-] There exists a finite set \(T\) (the set of merging "times") such that if \(\left[s_{1}, s_{2}\right] \subset\) \([1,+\infty) \backslash T\), we have \(\mathcal{B}\left(s_{2}\right)=\frac{s_{2}}{s_{1}} \mathcal{B}\left(s_{1}\right)\).
\item[-]
\[
\sum_{B \in \mathcal{B}(s)} r(B)=s \sum_{B \in \mathcal{B}_{0}} r(B) .
\]
\item[-] For any \(B \in \mathcal{B}(s)\) such that \(B \subset \Omega\), denoting \(d_{B}=\operatorname{deg}(u, \partial B)\) we have
\[
\frac{1}{2} \int_{B}|\nabla u|^{2} \geq \pi\left|d_{B}\right| \log s=\pi\left|d_{B}\right| \log \frac{\sum_{B \in \mathcal{B}(s)} r(B)}{\sum_{B \in \mathcal{B}_{0}} r(B)} .
\]
\end{itemize}

This is the building block estimate. As mentioned, one needs to control the initial total radius by some small factor; typically, one can expect it to be \(n \varepsilon\) where \(n\) is the number of initial balls. Then one may choose the parameter \(s\) according to the needs, so that the final sum of the radii be not too large, but still large enough for the factor in the right-hand side to be at leading order \(\pi|d| \log \frac{1}{n \varepsilon}\). For example, a good choice may be \(\sum_{B \in \mathcal{B}(s)} r(B)=1 /|\log \varepsilon|\), which is a \(o(1)\) quantity (guaranteeing small balls) but such that \(\log \left(\sum_{B} r(B)\right)^{-1}=\log |\log \varepsilon|\) is negligible compared to \(|\log \varepsilon|\).

Dealing with non unit-valued functions The main technical difficulty that remains is to handle the fact that \(|u|\) is not really equal to 1 outside of small "initial balls." One then needs to use the fact that outside of the initial balls \(u\) does not vanish and one may write
\[
\int|\nabla u|^{2}=\int \rho^{2}\left|\nabla\left(\frac{u}{\rho}\right)\right|^{2}+|\nabla \rho|^{2}+\frac{\left(1-\rho^{2}\right)^{2}}{2 \varepsilon^{2}},
\]
use a bound from below for \(\rho\), and then bounds from below for unit vector fields to bound from below \(\int\left|\nabla\left(\frac{u}{\rho}\right)\right|^{2}\).

In Sandier's construction, this is handled by combining the result of Proposition 8.2 with a co-area argument as outlined above, but in a rather sophisticated manner since the argument has to be applied to all sub-level sets at once. For details, we refer to [SS4, Chap. 4].

In Jerrard's construction, this is handled by combining (8.6) with the result of Lemma 8.1 and (8.3) to obtain
\[
\int_{\partial B_{r}}|\nabla u|^{2}+\frac{\left(1-|u|^{2}\right)^{2}}{2 \varepsilon^{2}} \geq m^{2} \frac{2 \pi d^{2}}{r}+c_{0} \frac{(1-m)^{2}}{\varepsilon},
\]
with \(m=\min _{\partial B_{r}}|u|\). Optimizing over \(m\) yields
\[
\frac{1}{2} \int_{\partial B_{r}}|\nabla u|^{2}+\frac{\left(1-|u|^{2}\right)^{2}}{2 \varepsilon^{2}} \geq \lambda_{\varepsilon}\left(\frac{r}{|d|}\right)
\]
with \(\lambda_{\varepsilon}(s)\) that behaves like \(\min \left(\frac{c}{\varepsilon}, \frac{\pi}{s}\right)\), and whose antiderivative \(\Lambda_{\varepsilon}\) satisfies \(\Lambda_{\varepsilon}(s) \geq\) \(\pi \log \frac{s}{\varepsilon}-C\). The balls are grown and merged (in the same way as explained before) in such a way that it's not the factor of sum of radii which is constant, but rather the parameter \(s=r(B) /\left|d_{B}\right|\), to preserve \(r \geq s|d|\). One checks that the estimate
\[
\frac{1}{2} \int_{B}|\nabla u|^{2}+\frac{\left(1-|u|^{2}\right)^{2}}{2 \varepsilon^{2}} \geq r(B) \frac{\Lambda_{\varepsilon}(s)}{s} \geq \pi|d|\left(\log \frac{s}{\varepsilon}-C\right)
\]
is true initially and is preserved through the growth and merging process, yielding the desired estimate at the end of the growth process. For more details, we refer to [Je].

In all cases, the presence of the gauge \(A\) does not change substantially the situation, the method consists in controlling the error that it creates via the term \(\int\left|\operatorname{curl} A-h_{\mathrm{ex}}\right|^{2}\).

\subsection*{8.1.2 A final statement}

To give a more precise idea, let us now finish with the statements of a result on the complete Ginzburg-Landau functional. If one is interested in the Ginzburg-Landau functional without magnetic gauge, then it suffices to set \(A \equiv 0\) in the following result.

It is borrowed from [SS4, Theorem 4.1]. A similar result (slightly stronger in some sense, slightly weaker in some other) and following Jerrard's construction Je, can be found in [SS5, Proposition 5.2]. We let \(F_{\varepsilon}\) denote the Ginzburg-Landau energy with \(h_{\mathrm{ex}}\) set to 0.

Theorem 8.1 (Ball construction lower bound). For any \(\alpha \in(0,1)\), there exists \(\varepsilon_{0}(\alpha)\) such that for any \(\varepsilon<\varepsilon_{0}\), if ( \(u, A\) ) is such that \(\int_{\Omega}|\nabla| u| |^{2}+\frac{\left(1-|u|^{2}\right)^{2}}{2 \varepsilon^{2}} \leq \varepsilon^{\alpha-1}\), the following holds.

For any \(1>r>\varepsilon^{\alpha / 2}\), there exists a finite collection of disjoint closed balls \(\mathcal{B}=\left\{B_{i}\right\}\) such that
\begin{itemize}
\item[-] \(\sum_{B \in \mathcal{B}} r(B)=r\)
\item[-]
\[
\left\{x \in \Omega|\operatorname{dist}(x, \partial \Omega)>\varepsilon, \| u(x)|-1 \mid \geq \varepsilon^{\alpha / 4}\right\} \subset \cup_{i} B_{i} .
\]
\item[-] Writing \(d_{i}=\operatorname{deg}\left(u, \partial B_{i}\right)\) if \(B_{i} \subset\{x \in \Omega \mid \operatorname{dist}(x, \partial \Omega)>\varepsilon\}, d_{i}=0\) otherwise, and \(D=\sum_{i}\left|d_{i}\right|\), we have
\[
\frac{1}{2} \int_{\cup_{i} B_{i}}\left|\nabla_{A} u\right|^{2}+|\operatorname{curl} A|^{2}+\frac{\left(1-|u|^{2}\right)^{2}}{2 \varepsilon^{2}} \geq \pi D\left(\log \frac{r}{D \varepsilon}-C\right)
\]
where \(C\) is a universal constant.
\item[-] If in addition \(F_{\varepsilon}(u, A) \leq \varepsilon^{\alpha-1}\) then
\[
D \leq C \frac{F_{\varepsilon}(u, A)}{\alpha|\log \varepsilon|} .
\]
\end{itemize}

In practice the last item already gives a rough lower bound on the energy \(F_{\varepsilon}\) (without optimal constants) which can serve to provide a first control on \(D\), which can then be inserted into the main result (8.7). Compared to the heuristic lower bound of \(\pi \sum_{i} d_{i}^{2}|\log \varepsilon|\), this lower bound
\begin{itemize}
\item[-] loses \(d_{i}^{2}\) and replaces it by \(\left|d_{i}\right|\) : as explained this is normal due to possible cancellations between vortices happening at small scales.
\item[-] introduces an error \(-D \log D\) : this is also normal due to the possibility of many vortices accumulating near a point, or near the boundary (think of the case of \(n\) vortices of degree 1 regularly placed at small distance from the the boundary of the domain).
\item[-] introduces an error \(-C D\) where \(C\) is an unknown constant. When one knows that the number of vortices is bounded, the analysis derived from [BBH] allows to identify the constant order term in the energy of a vortex. It is (at least in the case of degree \(\pm 1\) vortices), a constant that they denote \(\gamma\), and which depends on the explicit optimal profile of the modulus of \(u\) for a radial vortex (identified in [HH, Mi]). One thus usually proceeds in two steps: first control the number of vortices via ball construction lower bounds which give the correct leading order energy, then if one can show that the number of vortices is locally bounded, recover this constant order term \(\gamma\).
\end{itemize}
\begin{itemize}
\item[-] In order to accomplish this program, one may need (we needed) to localize the above lower bound over finite size balls in a (possible large) domain, and eliminate the \(-D \log D\) error. We have seen that the energy carried by vortices is not only located at the vortex centers, it is spread over relatively large annuli surrounding them. In case of vortices accumulating near a point, the ball construction (because it stops at finite total radius) is missing some energy \(\pi D^{2} \log \frac{R}{r}\) (as given by (8.3)) which is lying in even larger annular regions. Although \(\log \frac{R}{r}\) is then of order 1, such an energy suffices to compensate \(-D \log D\) thanks to the power 2 in \(D^{2}\) which beats \(-D \log D\) when \(D\) gets large. The method to do this and combine it with the ball construction, itself properly localized, is quite technical in its details, and is the object of [SS5], to which we refer the interested reader.
\end{itemize}

\subsection*{8.2 The "Jacobian estimate"}

Let us now turn to the "Jacobian estimate," which allows to give a rigorous meaning to (7.12), in terms of the result of a ball construction. Estimates of the same nature already appeared in [BR1, Se1, SS2], the estimate was optimized and its name popularized by the work of Jerrard and Soner JSo. Let us state it in the version presented in [SS4, Chap. 6]

The case without gauge \(A\) is again contained in what follows by taking \(A \equiv 0\).
Theorem 8.2 (Jacobian estimate). Let \(u: \Omega \rightarrow \mathbb{C}\) and \(A: \Omega \rightarrow \mathbb{R}^{2}\) be \(C^{1}\). Let \(\mathcal{B}\) be a collection of disjoint closed balls with centers \(a_{i}\) and radii \(r_{i}\) such that
\[
\left\{x \in \Omega, \operatorname{dist}(x, \partial \Omega)>\varepsilon,||u|-1| \geq \frac{1}{2}\right\} \subset \cup_{B \in \mathcal{B}} B .
\]
Then, letting \(d_{i}=\operatorname{deg}\left(u, \partial B\left(a_{i}, r_{i}\right)\right)\) if \(B\left(a_{i}, r_{i}\right) \subset\{x \in \Omega \operatorname{dist}(x, \partial \Omega)>\varepsilon\}\) and 0 otherwise, defining \(\mu(u, A)\) by (7.11), if \(\varepsilon\) and \(r\) are less than 1, we have for \(C>0\) some universal constant
\[
\left\|\mu(u, A)-2 \pi \sum_{i} d_{i} \delta_{a_{i}}\right\|_{\left(C_{0}^{0,1}(\Omega)\right)^{*}} \leq C \max \left(\varepsilon, \sum_{i} r_{i}\right)\left(1+F_{\varepsilon}(u, A)\right) .
\]
Moreover \(\|\mu(u, A)\|_{\left(C^{0}(\Omega)\right)^{*}} \leq C F_{\varepsilon}(u, A)\).
The spaces \(\left(C^{0}\right)^{*}\) and \(\left(C^{0,1}\right)^{*}\) here are the space of bounded Radon measures and the dual of Lipschitz functions, respectively. For estimates in the dual of Hölder spaces, see the statement in [SS4]. Note that this result is naturally meant to work with a collection of disjoint balls obtained by a ball-construction. The total radius chosen to end the construction has to be taken small enough if one wants the estimate to be precise - this is of course in competition with the lower
bound estimate which improves as the total radius gets larger. So we see why \(\sum_{i} r_{i}\) has to be optimized according to the needs. Note that it's the centers of the final balls in the construction (that may depend on the final total radius chosen \(r\) ) which play the role of approximate vortex centers. More precise estimates can be obtained, but with points \(a_{i}\) that do not correspond to centers of balls obtained in a ball construction, this was done in JSp.

The proof is easy enough that we can give its main argument.
Proof. We set \(\mu=\mu(u, A)\). First, let us consider the function \(\chi\) on \([0,+\infty]\) defined by \(\chi(t)=2 t\) if \(t \leq 1 / 2, \chi(t)=1\) if \(t \in\left[\frac{1}{2}, \frac{3}{2}\right], \chi(t)=t\) if \(t \geq 2\), and \(\chi\) is continuous and piecewise affine. It satisfies
\[
\left|\chi(t)^{2}-t^{2}\right| \leq 3 t|1-t| .
\]

We may then set \(\tilde{u}=\chi(|u|) \frac{u}{|u|}\). By assumption on the balls, we have \(|\tilde{u}|=1\) outside of \(\cup_{B \in \mathcal{B}} B\). We then define \(\tilde{\mu}=\operatorname{curl}\left\langle i \tilde{u}, \nabla_{A} \tilde{u}\right\rangle+\operatorname{curl} A\) and check two facts :
\[
\begin{gathered}
\|\mu-\tilde{\mu}\|_{C^{0,1}(\Omega)^{*}} \leq C \varepsilon F_{\varepsilon}(u, A), \\
\tilde{\mu}=0 \quad \text { outside } \cup_{B \in \mathcal{B}} B .
\end{gathered}
\]
For the first fact, it suffices to use an integration by parts: let \(\zeta\) be a smooth test-function vanishing on \(\partial \Omega\). By definition of \(\tilde{u}\) we have
\[
\begin{aligned}
& \left|\int_{\Omega} \zeta(\mu-\tilde{\mu})\right|=\left|\int_{\Omega} \nabla^{\perp} \zeta \cdot\left(\left\langle i u, \nabla_{A} u\right\rangle-\left\langle i \tilde{u}, \nabla_{A} \tilde{u}\right\rangle\right)\right| \\
& \quad \leq\|\nabla \zeta\|_{L^{\infty}(\Omega)} \int_{\Omega} \frac{\|\left. u\right|^{2}-|\tilde{u}|^{2} \mid}{|u|}\left|\nabla_{A} u\right| \leq 3\|\nabla \zeta\|_{L^{\infty}(\Omega)} \int_{\Omega}\left|1-\left|u \|\left|\nabla_{A} u\right|\right.\right.
\end{aligned}
\]
where we used the formal relation \(\left\langle i u, \nabla_{A} u\right\rangle=\rho^{2}(\nabla \varphi-A)\) and \(\left|\nabla_{A} u\right| \geq \rho|\nabla \varphi-A|\) together with (8.9). It then suffices to apply Cauchy-Schwarz to control the righthand side of (8.12) by \(\varepsilon F_{\varepsilon}(u, A)\) and conclude (8.10). (8.11) is a consequence of the simple observation that wherever \(|u|=1\), we have \(\operatorname{curl}\left\langle i u, \nabla_{A} u\right\rangle+\operatorname{curl} A=\) \(\operatorname{curl} \nabla \varphi=0\). We thus know that \(\tilde{\mu}\) is supported in the (disjoint) balls only, and thus we may write, for any smooth test-function \(\zeta\) vanishing on \(\partial \Omega\),
\[
\begin{aligned}
\int_{\Omega} \zeta \tilde{\mu}= & \sum_{i} \int_{B\left(a_{i}, r_{i}\right)} \zeta \tilde{\mu} \\
& =\sum_{i} \zeta\left(a_{i}\right) \int_{B\left(a_{i}, r_{i}\right)} \operatorname{curl}\left(\left\langle i \tilde{u}, \nabla_{A} \tilde{u}\right\rangle+A\right)+\sum_{i} \int_{B\left(a_{i}, r_{i}\right)}\left(\zeta-\zeta\left(a_{i}\right)\right) \tilde{\mu} .
\end{aligned}
\]
The first term of the right-hand side of this relation can be handled by Stokes' theorem, and recalling that \(|\tilde{u}|=1\) on the boundary of each ball and the definition of the degree, we find
\[
\sum_{i} \zeta\left(a_{i}\right) \int_{B\left(a_{i}, r_{i}\right)} \operatorname{curl}\left(\left\langle i \tilde{u}, \nabla_{A} \tilde{u}\right\rangle+A\right)=2 \pi \sum_{i} d_{i} \zeta\left(a_{i}\right)
\]
(for the balls that are \(\varepsilon\)-close to \(\partial \Omega\) we need to replace \(a_{i}\) by the nearest point on the boundary). The second term can be bounded above thanks to the Lipschitz continuity of \(\zeta\) by
\[
\|\zeta\|_{C^{0,1}(\Omega)} \sum_{i} r_{i} \int_{B\left(a_{i}, r_{i}\right)}|\tilde{\mu}| .
\]
Noting that \(\tilde{\mu}=2\left(\partial_{x} \tilde{u}-i A_{x} \tilde{u}\right) \times\left(\partial_{x} \tilde{u}-i A_{y} \tilde{u}\right)+\operatorname{curl} A\) (this is the same as using the formal relation \(\left.\operatorname{curl}\langle i \tilde{u}, \nabla \tilde{u}\rangle=\operatorname{curl}\left(\tilde{\rho}^{2}(\nabla \varphi-A)\right)=\nabla^{\perp} \tilde{\rho}^{2} \cdot \nabla \varphi\right)\), we can bound \(|\tilde{\mu}|\) by \(\left|\nabla_{A} \tilde{u}\right|^{2}+|h|\), and in view of the definition of \(\chi\) we are led to the control of the second term by \(\|\zeta\|_{C^{0,1}(\Omega)}\left(\sum_{i} r_{i}+\varepsilon\right)\left(1+F_{\varepsilon}(u, A)\right)\) (a little discussion is again needed for the balls that are very close to the boundary). Combining this with (8.10) and (8.13), we obtain the result. \(\square\)

\section*{9 The leading order behavior for Ginzburg-Landau}

In this chapter, thanks to the tools presented in the previous chapter, we carry out the same program as in Chapter 2 i.e. the program of obtaining a mean-field limit or leading order behavior of minimizers (or ground states) of the Ginzburg-Landau functional (without temperature). The content of this chapter is essentially that of [SS2] or [SS4, Chap. 7], but we will try here to highlight the analogy with the Coulomb gas.

\subsection*{9.1 The \(\Gamma\)-convergence result}

In what follows, the space \(H^{-1}(\Omega)\) denotes the dual of the Sobolev space \(H_{0}^{1}(\Omega)\), and \(\mathcal{M}(\Omega)\) denotes the space of bounded Radon measures over \(\Omega\), i.e. \(C^{0}(\Omega)^{*}\). For a measure \(\mu\) in \(\mathcal{M}(\Omega),|\mu|(\Omega)\) denotes its total variation.

We admit the fact (see e.g. SS4, Sec 7.3.1] or [GMS1, Lemma 3.2]) that if \(\mu \in H^{-1}(\Omega)\) then \(U^{\mu}(x)=\int G_{\Omega}(x, y) d \mu(y)\), with \(G_{\Omega}\) given by (7.16) makes sense and we have
\[
\int_{\Omega}\left|\nabla U_{\mu}\right|^{2}+\left|U_{\mu}\right|^{2}=\iint_{\Omega \times \Omega} G_{\Omega}(x, y) d \mu(x) d \mu(y) .
\]

Theorem 9.1 ( \(\Gamma\)-convergence of the Ginzburg-Landau functional [SS2], [SS4], Chap. 7). Assume
\[
\lim _{\varepsilon \rightarrow 0} \frac{h_{\mathrm{ex}}}{|\log \varepsilon|}=\lambda>0 .
\]
Then, as \(\varepsilon \rightarrow 0\), the functional \(\frac{G_{\varepsilon}}{h_{\mathrm{ex}}} \Gamma\)-converges as \(\varepsilon \rightarrow 0\), for the sense of the convergence of \(\frac{\mu\left(u_{\varepsilon}, A_{\varepsilon}\right)}{h_{\mathrm{ex}}}\) to \(\mu\) in \(\mathcal{M}(\Omega)\), to the functional
\[
E_{\lambda}(\mu)=\frac{1}{2 \lambda}|\mu|(\Omega)+\frac{1}{2} \int_{\Omega}\left|\nabla h_{\mu}\right|^{2}+\left|h_{\mu}-1\right|^{2}
\]
defined over \(\mathcal{M}(\Omega) \cap H^{-1}(\Omega)\), where \(h_{\mu}\) is the potential generated by \(\mu\) as follows :
\[
\begin{cases}-\Delta h_{\mu}+h_{\mu}=\mu & \text { in } \Omega \\ h_{\mu}=1 & \text { on } \partial \Omega .\end{cases}
\]

Remark 9.1. 1. Note that here we use a sense of convergence of \((u, A)\) that is the convergence of a nonlinear function of \((u, A)\), as in Remark 2.5 in Chapter 2. This is otherwise the counterpart of Proposition 2.8 for Ginzburg-Landau.
\begin{itemize}
\item[2.] We could obtain convergence in a stronger sense for \(\mu\left(u_{\varepsilon}, A_{\varepsilon}\right) / h_{\mathrm{ex}}\), we refer to [SS4, Chap. 7].
\item[3.] We can in fact obtain the same result when \(\lambda=\infty\), provided \(h_{\mathrm{ex}} \ll \frac{1}{\varepsilon^{2}}\) as \(\varepsilon \rightarrow 0\). This is done in SS4, Chap. 8].
\end{itemize}

\subsection*{9.2 The proof of \(\Gamma\)-convergence}

As in every proof of \(\Gamma\)-convergence, we need to prove a lower bound and an upper bound through the construction of a recovery sequence.

\subsection*{9.2.1 Lower bound}

We in fact prove the stronger result of \(\Gamma\)-liminf + compactness (cf. Remark 2.2 in Chapter 2) i.e. that if \(\frac{1}{h_{\mathrm{ex}}{ }^{2}} G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right)\) is bounded, then \(\mu\left(u_{\varepsilon}, A_{\varepsilon}\right) / h_{\mathrm{ex}}\) has a convergent subsequence and the \(\Gamma\)-liminf relation holds. The lower bound relies on the estimates given by the ball construction method, and some lower semicontinuity arguments. Compared to the situation of the Coulomb gas, we do not have to worry about removing the diagonal terms, these are naturally smoothed out (at the scale \(\varepsilon\) ) in the Ginzburg-Landau functional, but in turn we have to estimate these terms, corresponding to the self-interaction - or cost - of each vortex, and we do so via the ball construction method. Also we do not have an energy in the form of a sum of pairwise interactions but rather in integral form, as an integral of the potential generated by the charges, equivalent to (3.8). Note also that the fact that the vortex degrees do not have fixed sign would create difficulties in using the same method as in the proof of Proposition 2.8.

Let us start from an arbitrary family of configurations \(\left(u_{\varepsilon}, A_{\varepsilon}\right)\), assuming \(\frac{G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right)}{h_{\mathrm{ex}}{ }^{2}} \leq C\) for some \(C\) independent of \(\varepsilon\). Since we assume \(h_{\mathrm{ex}} \sim \lambda|\log \varepsilon|\) with \(\lambda>0\), this also implies that \(h_{\mathrm{ex}} \leq C|\log \varepsilon|\) and thus \(G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right) \leq C|\log \varepsilon|^{2}\). We may then apply Theorem 8.1 with \(\alpha=\frac{1}{2}\) and final radius \(r=|\log \varepsilon|^{-10}\). It yields a collection of balls \(\left\{B_{i}\right\}\) covering \(\Omega_{\varepsilon}:=\{x \in \Omega, \operatorname{dist}(x, \partial \Omega)>\varepsilon\}\), outside of which we have \(\left|\left|u_{\varepsilon}\right|-1\right| \leq \varepsilon^{1 / 4}\), with \({ }^{1} C F_{\varepsilon}(u, A) \geq D|\log \varepsilon|\), and
\[
\int_{\cup_{i} B_{i}}\left|\nabla_{A_{\varepsilon}} u_{\varepsilon}\right|^{2}+\left|h_{\varepsilon}\right|^{2}+\frac{\left(1-\left|u_{\varepsilon}\right|^{2}\right)^{2}}{2 \varepsilon^{2}} \geq \pi \sum_{i}\left|d_{i}\right|\left(\log \frac{1}{\sum_{i}\left|d_{i}\right| \varepsilon}-C \log |\log \varepsilon|\right) .
\]
One immediately checks that the bound \(D|\log \varepsilon| \leq C F_{\varepsilon}(u, A)\), the bounds on \(G_{\varepsilon}\) and on \(h_{\mathrm{ex}}\) yield \(D \leq C|\log \varepsilon|\) for some constant \(C\) (depending only on \(\lambda\) ). Plugging this into (9.5), we get
\[
\int_{\cup_{i} B_{i}}\left|\nabla_{A_{\varepsilon}} u_{\varepsilon}\right|^{2}+\left|h_{\varepsilon}-h_{\mathrm{ex}}\right|^{2}+\frac{\left(1-\left|u_{\varepsilon}\right|^{2}\right)^{2}}{2 \varepsilon^{2}} \geq \pi \sum_{i}\left|d_{i}\right|(|\log \varepsilon|-C \log |\log \varepsilon|) .
\]

\footnotetext{
\({ }^{1}\) recall that \(F_{\varepsilon}\) is the Ginzburg-Landau functional \(G_{\varepsilon}\) with \(h_{\mathrm{ex}}\) set to 0
}

It also implies that, defining \(\nu_{\varepsilon}=2 \pi \sum_{i} d_{i} \delta_{a_{i}}\) (the discrete approximate Jacobian), we have that \(\frac{\nu_{\varepsilon}}{h_{\mathrm{ex}}}\) is bounded in the sense of measures (since (9.2) holds). Thus, up to extraction, we can assume that \(\frac{\nu_{\varepsilon}}{h_{\mathrm{ex}}} \rightarrow \mu\) for some bounded Radon measure \(\mu \in \mathcal{M}(\Omega)\), and we have
\[
\liminf _{\varepsilon \rightarrow 0} \frac{2 \pi \sum_{i}\left|d_{i}\right|}{h_{\mathrm{ex}}} \geq|\mu|(\Omega) .
\]
In addition, with the Jacobian estimate Theorem 8.2, by choice of the final radius \(r=|\log \varepsilon|^{-10}\), we find that \(\frac{1}{h_{\mathrm{ex}}}\left(\mu\left(u_{\varepsilon}, A_{\varepsilon}\right)-\nu_{\varepsilon}\right) \rightarrow 0\) in \(\left(C^{0,1}(\Omega)\right)^{*}\) and thus we also have
\[
\frac{\mu\left(u_{\varepsilon}, A_{\varepsilon}\right)}{h_{\mathrm{ex}}} \rightarrow \mu \text { in }\left(C^{0,1}(\Omega)\right)^{*} \text {. }
\]

Next, since we are looking for a lower bound for \(G_{\varepsilon}(u, A)\) we can assume without loss of generality that \(G_{\varepsilon}(u, \cdot)\) has been minimized with respect to \(A\), which ensures, as explained in Chapter 7, that the second Ginzburg-Landau equation (7.13) is satisfied, hence also the London equation (7.14). Dividing (7.14) by \(h_{\mathrm{ex}}\) and using (9.8), we find that \(\frac{h_{\varepsilon}}{h_{\mathrm{ex}}}\) (where \(h_{\varepsilon}=\operatorname{curl} A_{\varepsilon}\) ) converges (say in the sense of distributions) to some \(h_{\mu}\) which is related to \(\mu\) via (9.4).

We recall that (7.13) implies that \(\left|u_{\varepsilon}\right|^{2}\left|\nabla_{A_{\varepsilon}} u_{\varepsilon}\right|^{2} \geq\left|\nabla h_{\varepsilon}\right|^{2}\). Since \(\left|u_{\varepsilon}\right|=1\) outside of the balls modulo an error \(\varepsilon^{1 / 4}\), we may bound from below \(\int_{\Omega \backslash \cup_{i} B_{i}}\left|\nabla_{A_{\varepsilon}} u_{\varepsilon}\right|^{2}\) by \(\int_{\Omega \backslash \cup_{i} B_{i}}\left|\nabla h_{\varepsilon}\right|^{2}+o(1)\), and thus with (9.6) we are led to
\[
G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right) \geq \pi \sum_{i}\left|d_{i}\right|(|\log \varepsilon|-C \log |\log \varepsilon|)+\int_{\Omega \backslash \cup_{i} B_{i}}\left|\nabla h_{\varepsilon}\right|^{2}+\left|h_{\varepsilon}-h_{\mathrm{ex}}\right|^{2} .
\]
The last step is to divide by \(h_{\mathrm{ex}}{ }^{2}\) and pass to the liminf. For the second term, we observe that since \(\sum_{i} r_{i} \rightarrow 0\) as \(\varepsilon\), we may extract a sequence \(\left\{\varepsilon_{n}\right\}_{n}\) such that \(\mathcal{A}_{N}:=\cup_{n \geq N}\left(\cup_{i} B_{i}\right)\) satisfies \(\left|\mathcal{A}_{N}\right| \rightarrow 0\) as \(N \rightarrow \infty\). In other words, there exists an arbitrarily small set which contains all the balls for all \(\varepsilon\) 's along the subsequence. We may then write
\[
\begin{aligned}
C \geq \liminf _{n \rightarrow \infty} \frac{G_{\varepsilon_{n}}\left(u_{\varepsilon_{n}}, A_{\varepsilon_{n}}\right)}{h_{\mathrm{ex}} 2} \geq \liminf _{\varepsilon \rightarrow 0} & \frac{|\log \varepsilon|}{h_{\mathrm{ex}}} \liminf _{\varepsilon \rightarrow 0} \frac{\pi \sum_{i}\left|d_{i}\right|}{h_{\mathrm{ex}}} \\
& +\frac{1}{2} \liminf _{n \rightarrow \infty} \int_{\Omega \backslash \mathcal{A}_{N}}\left|\nabla \frac{h_{\varepsilon}}{h_{\mathrm{ex}}}\right|^{2}+\left|\frac{h_{\varepsilon}}{h_{\mathrm{ex}}}-1\right|^{2} .
\end{aligned}
\]
Using (9.2), (9.7), the weak convergence of \(h_{\varepsilon} / h_{\mathrm{ex}}\) to \(h_{\mu}\), and weak lower semicontinuity (up to a further extraction), we deduce that for every \(N\),
\[
\liminf _{n \rightarrow \infty} \frac{G_{\varepsilon_{n}}\left(u_{\varepsilon_{n}}, A_{\varepsilon_{n}}\right)}{h_{\mathrm{ex}}{ }^{2}} \geq \frac{1}{2 \lambda}|\mu|(\Omega)+\frac{1}{2} \int_{\Omega \backslash \mathcal{A}_{N}}\left|\nabla h_{\mu}\right|^{2}+\left|h_{\mu}-1\right|^{2} .
\]

Letting then \(N \rightarrow \infty\), since \(\left|\mathcal{A}_{N}\right| \rightarrow 0\) we deduce that \(h_{\mu} \in L^{2}(\Omega)\) and the lower bound \(\liminf _{\varepsilon \rightarrow 0} \frac{G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right)}{h_{\mathrm{e} \mathrm{x}^{2}}} \geq E_{\lambda}(\mu)\) holds along that subsequence. This proves the \(\Gamma\)-liminf relation (together with the compactness).

\subsection*{9.2.2 Upper bound}

We prove the \(\Gamma\)-limsup inequality via the construction of a recovery sequence when \(\mu\) is a nonnegative measure (the general case is not much different, see [SS4, Chap. 7] for details). We first split \(G_{\Omega}(x, y)\) (defined by (7.16)) as \(G_{\Omega}(x, y)=\) \(\frac{1}{2 \pi}\left(-\log |x-y|+S_{\Omega}(x, y)\right)\) with \(S_{\Omega} \in C^{1}(\Omega \times \Omega)\).
Step 1. Determining the vortex locations
Since \(\mu\) is a positive measure of finite mass in \(\Omega\), we may apply the \(\Gamma\)-limsup part of Proposition 2.8 to the probability measure \(\frac{\mu}{|\mu|(\Omega)}\), with potential \(V=0\) and with
\[
n=\left[\frac{1}{2 \pi} h_{\mathrm{ex}}|\mu|(\Omega)\right],
\]
with [•] the integer part. This yields the existence of points \(a_{i}\) (depending on \(n\) hence on \(\varepsilon\) ), such that
\[
\nu_{\varepsilon}:=\frac{\sum_{i} \delta_{a_{i}}}{\left[\frac{1}{2 \pi} h_{\mathrm{ex}}|\mu|(\Omega)\right]} \rightarrow \frac{\mu}{|\mu|(\Omega)}
\]
and
\[
\limsup _{n \rightarrow \infty} \iint_{\mathbb{R}^{2} \backslash \triangle}-\log |x-y| d \nu_{\varepsilon}(x) d \nu_{\varepsilon}(y) \leq \frac{1}{|\mu|(\Omega)^{2}} \iint-\log |x-y| d \mu(x) d \mu(y)
\]
Moreover, examining the proof in Proposition 2.8, we see that the points \(a_{i}\) are separated by a distance \(C n^{-1 / 2} \geq c h_{\mathrm{ex}}{ }^{-1 / 2} \gg \varepsilon\), we may also check that the points can be assumed to all lie in \(\Omega\), and that the same results hold when replacing \(\nu_{\varepsilon}\) by \(\frac{\frac{1}{2 \pi} \sum_{i} \mu_{i}}{\left.\frac{1}{2 \pi} h_{\mathrm{ex}}|\mu|(\Omega)\right]}\) where \(\mu_{i}\) is the uniform measure of mass \(2 \pi\) supported in \(\partial B\left(a_{i}, \varepsilon\right)\) (note the \(\mu_{i}\) 's have disjoint support by the previous observation). In other words, we have
\[
\frac{\mu_{\varepsilon}}{h_{\mathrm{ex}}}:=\frac{\sum_{i} \mu_{i}}{h_{\mathrm{ex}}} \rightarrow \mu
\]
in the weak sense of measures, and
\[
\limsup _{\varepsilon \rightarrow 0} \sum_{i \neq j} \frac{1}{h_{\mathrm{ex}}{ }^{2}} \iint-\log |x-y| d \mu_{i}(x) d \mu_{j}(y) \leq \iint-\log |x-y| d \mu(x) d \mu(y)
\]
Since (9.12) holds, by weak convergence and regularity of \(S_{\Omega}\) we also have
\[
\limsup _{\varepsilon \rightarrow 0} \frac{1}{h_{\mathrm{ex}}{ }^{2}} \iint S_{\Omega}(x, y) d \mu_{\varepsilon}(x) d \mu_{\varepsilon}(y) \leq \iint S_{\Omega}(x, y) d \mu(x) d \mu(y) .
\]

We can also easily estimate the contributions of diagonal terms, by definition of \(\mu_{i}\) :
\[
\begin{aligned}
\sum_{i=1}^{n} \iint-\log |x-y| d \mu_{i}(x) d \mu_{i}(y)=-n \int_{[0,2 \pi]^{2}} \log \mid \varepsilon e^{i \theta} & -\varepsilon e^{i \phi} \mid d \theta d \phi \\
& =4 \pi^{2} n|\log \varepsilon|+C
\end{aligned}
\]

Combining (9.2), (9.9), (9.13)-(9.15) and the splitting of \(G_{\Omega}\) we obtain
\[
\begin{aligned}
\frac{1}{h_{\mathrm{ex}}{ }^{2}} \iint_{\Omega \times \Omega} G_{\Omega}(x, y) d \mu_{\varepsilon} & (x) d \mu_{\varepsilon}(y) \\
& \leq \iint_{\Omega \times \Omega} G_{\Omega}(x, y) d \mu(x) d \mu(y)+\frac{|\mu|(\Omega)}{\lambda}+o(1) .
\end{aligned}
\]

Step 2. Constructing the configuration.
In this step we sort of reverse-engineer the configuration \(\left(u_{\varepsilon}, A_{\varepsilon}\right)\) from the vortices we have constructed. First we let \(h_{\varepsilon}\) be the solution of
\[
\begin{cases}-\Delta h_{\varepsilon}+h_{\varepsilon}=\mu_{\varepsilon} & \text { in } \Omega \\ h_{\varepsilon}=h_{\mathrm{ex}} & \text { on } \partial \Omega .\end{cases}
\]
Then, we let \(A_{\varepsilon}\) be any vector field such that \(\operatorname{curl} A_{\varepsilon}=h_{\varepsilon}\) in \(\Omega\) and define \(u_{\varepsilon}=\) \(\rho_{\varepsilon} e^{i \varphi_{\varepsilon}}\) as follows. We let
\[
\rho_{\varepsilon}(x)= \begin{cases}0 & \text { in } \cup_{i=1}^{n} B\left(a_{i}, \varepsilon\right) \\ \frac{\left|x-a_{i}\right|}{\varepsilon}-1 & \text { in } B\left(a_{i}, 2 \varepsilon\right) \backslash B\left(a_{i}, \varepsilon\right) \\ 1 & \text { otherwise. }\end{cases}
\]
For any \(x \in \Omega \backslash \cup_{i=1}^{n} B\left(a_{i}, \varepsilon\right)\), we let
\[
\varphi_{\varepsilon}(x)=\oint_{\left(x_{0}, x\right)}\left(A_{\varepsilon}-\nabla^{\perp} h_{\varepsilon}\right) \cdot \tau d \ell
\]
where \(x_{0}\) is any reference point in \(\Omega \backslash \cup_{i} B\left(a_{i}, \varepsilon\right)\), and \(\left(x_{0}, x\right)\) is any curve joining \(x_{0}\) to \(x\) in \(\Omega \backslash \cup_{i} B\left(a_{i}, \varepsilon\right)\). From (9.17) we see that this definition does not depend modulo \(2 \pi\) on the curve chosen to join \(x_{0}\) to \(x\), thus \(e^{i \varphi}\) is well-defined in \(\left(\cup_{i} B\left(a_{i}, \varepsilon\right)\right)^{c}\). Indeed, if \(\gamma=\partial U\) is a closed curve in \(\left(\cup_{i} B\left(a_{i}, \varepsilon\right)\right)^{c}\), using Stokes' theorem and curl \(A_{\varepsilon}=h_{\varepsilon}\), we find
\[
\oint_{\gamma}\left(A_{\varepsilon}-\nabla^{\perp} h_{\varepsilon}\right) \cdot \tau d \ell=\int_{U}\left(-\Delta h_{\varepsilon}+h_{\varepsilon}\right)=\int_{U} \sum_{i} \mu_{i} \in 2 \pi \mathbb{N} .
\]
The (multi-valued) function \(\varphi_{\varepsilon}\) satisfies
\[
-\nabla^{\perp} h_{\varepsilon}=\nabla \varphi_{\varepsilon}-A_{\varepsilon} \quad \text { in } \Omega \backslash \cup_{i} B\left(a_{i}, \varepsilon\right) .
\]
Finally, we may define \(u_{\varepsilon}=\rho_{\varepsilon} e^{i \varphi_{\varepsilon}}\) and we notice that the fact that \(\varphi_{\varepsilon}\) is not defined on \(\cup_{i} B\left(a_{i}, \varepsilon\right)\) is not important since \(\rho_{\varepsilon}\) is zero there.

Step 3. Computing the energy of the test-configuration.
To finish it suffices to evaluate \(G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right)\). First we notice that by construction
\[
\int_{\Omega}|\nabla| u_{\varepsilon}| |^{2}+\frac{\left(1-\left|u_{\varepsilon}\right|^{2}\right)^{2}}{2 \varepsilon^{2}} \leq C n \leq o\left(h_{\mathrm{ex}}^{2}\right)
\]
by (9.9). Using that \(\left|\nabla_{A_{\varepsilon}} u_{\varepsilon}\right|^{2}=|\nabla| u_{\varepsilon}| |^{2}+\left|u_{\varepsilon}\right|^{2}\left|\nabla \varphi_{\varepsilon}-A_{\varepsilon}\right|^{2}\) and that \(\left|u_{\varepsilon}\right|=0\) in \(\cup_{i} B\left(a_{i}, \varepsilon\right)\) and \(\left|u_{\varepsilon}\right| \leq 1\) everywhere and (9.19), we deduce that
\[
\int_{\Omega}\left|\nabla_{A_{\varepsilon}} u_{\varepsilon}\right|^{2}+\frac{\left(1-\left|u_{\varepsilon}\right|^{2}\right)^{2}}{2 \varepsilon^{2}} \leq \int_{\left(\cup_{i} B\left(a_{i}, \varepsilon\right)\right)^{c}}\left|\nabla \varphi_{\varepsilon}-A_{\varepsilon}\right|^{2}+O(n) \leq \int_{\Omega}\left|\nabla h_{\varepsilon}\right|^{2}+o\left(h_{\mathrm{ex}}^{2}\right) .
\]
It follows that for this configuration we have the inequality corresponding to (1.2) i.e.
\[
G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right) \leq \frac{1}{2} \int_{\Omega}\left|\nabla h_{\varepsilon}\right|^{2}+\left|h_{\varepsilon}-h_{\mathrm{ex}}\right|^{2}+o\left(h_{\mathrm{ex}}^{2}\right) .
\]
In view of (9.17), we have \(h_{\varepsilon}(x)=h_{\mathrm{ex}}+\int_{\Omega} G_{\Omega}(x, y)\left(\mu_{\varepsilon}(y)-h_{\mathrm{ex}}\right) d y\) and using (9.1), we have that
\[
\int_{\Omega}\left|\nabla h_{\varepsilon}\right|^{2}+\left|h_{\varepsilon}-h_{\mathrm{ex}}\right|^{2}=\iint_{\Omega \times \Omega} G_{\Omega}(x, y) d\left(\mu_{\varepsilon}(x)-h_{\mathrm{ex}}\right)(x) d\left(\mu_{\varepsilon}(y)-h_{\mathrm{ex}}\right)(y),
\]
as in (1.4). Evaluating this integral is now a direct consequence of (9.16) and (9.12) and leads us to
\[
\begin{array}{r}
\limsup _{\varepsilon \rightarrow 0} \frac{G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right)}{h_{\mathrm{ex}}{ }^{2}} \leq \frac{1}{2} \iint_{\Omega \times \Omega} G_{\Omega}(x, y) d(\mu-1)(x) d(\mu(y)-1)(y)+\frac{1}{2 \lambda}|\mu|(\Omega) \\
=\frac{1}{2} \int_{\Omega}\left|\nabla h_{\mu}\right|^{2}+\left|h_{\mu}-1\right|^{2}+\frac{1}{2 \lambda}|\mu|(\Omega)=E_{\lambda}(\mu) .
\end{array}
\]
Indeed, there is no problem in passing to the limit in terms of the form
\[
\iint_{\Omega \times \Omega} G_{\Omega}(x, y) d x d \frac{\mu_{\varepsilon}}{h_{\mathrm{ex}}}(y)
\]
since one may check that the function \(\int_{\Omega} G_{\Omega}(x, y) d x\) is a continuous function of \(y\). This concludes the proof of the \(\Gamma\)-limsup, provided we check that we do have \(\frac{\mu\left(u_{\varepsilon}, A_{\varepsilon}\right)}{h_{\mathrm{ex}}} \rightharpoonup \mu\). But this can be checked from \(\mu\left(u_{\varepsilon}, A_{\varepsilon}\right)=\operatorname{curl}\left(\left|u_{\varepsilon}\right|^{2}\left(\nabla \varphi_{\varepsilon}-A_{\varepsilon}\right)\right)+\) \(h_{\varepsilon}=\operatorname{curl}\left(\left|u_{\varepsilon}\right|^{2} \nabla^{\perp} h_{\varepsilon}\right)+h_{\varepsilon}\), (9.17), (9.18) and (9.12).

\subsection*{9.3 Minimization of the mean-field limit and connection to the obstacle problem}

Once the \(\Gamma\)-convergence result is obtained, it immediately implies the leading-order behavior from Proposition 2.6 and Remark 2.7: we have

Corollary 9.2 (Limit of Ginzburg-Landau minimizers). Assume (9.2). Let \(\left(u_{\varepsilon}, A_{\varepsilon}\right)\) minimize \(G_{\varepsilon}\), then as \(\varepsilon \rightarrow 0\) we have
\[
\frac{\mu\left(u_{\varepsilon}, A_{\varepsilon}\right)}{h_{\mathrm{ex}}} \rightharpoonup \mu_{\lambda}
\]
where \(\mu_{\lambda}\) is the unique minimizer of \(E_{\lambda}\).

The fact that \(E_{\lambda}\) has a unique minimizer is a consequence of its obvious convexity in \(\mu\). This result is indeed a mean-field limit, since it describes the limit of the (suitably normalized) vorticity for which (7.12) holds. Since \(h_{\mathrm{ex}} \rightarrow+\infty\) as \(\varepsilon \rightarrow 0\), the number of vortices is expected to blow-up like \(h_{\mathrm{ex}}\) too, and they arrange themselves according to the distribution \(\mu_{\lambda}\), which plays the role of the equilibrium measure \(\mu_{0}\) for the Coulomb gas in the Ginzburg-Landau context, cf. Figure 9.1

The limiting energy \(E_{\lambda}(\mu)\) is of similar nature as the mean-field limit Hamiltonian \(I\) in Chapter 2. This is more readily visible if one rewrites \(E_{\lambda}\) as
\[
E_{\lambda}(\mu)=\frac{1}{2 \lambda}|\mu|(\Omega)+\iint_{\Omega \times \Omega} G_{\Omega}(x, y) d(\mu-1)(x) d(\mu-1)(y) .
\]
Compared to \(I\) in (2.7), the confining potential is replaced by the fact of working in a bounded domain with a Green-Dirichlet function, and the constraint that \(\mu\) be a probability is replaced by the penalization term in \(|\mu|(\Omega)\), which behaves like a Lagrange multiplier term.

We may now identify the minimizer of \(E_{\lambda}\) with the solution of an obstacle problem, just like for the minimization of \(I\). The correspondence here is in some sense even easier due to the fact that we are in a bounded domain.

Proposition 9.3 (Identification of the optimal density). The minimizer \(\mu_{\lambda}\) of \(E_{\lambda}\) is uniquely characterized by the fact that the associated potential \(h_{\mu_{\lambda}}\) given by (9.4) is the solution of the following obstacle problem :
\[
\min _{\substack{h \geq 1-\frac{1}{2 \lambda} \\ h-1 \in H_{0}^{1}(\Omega)}} \int_{\Omega}|\nabla h|^{2}+h^{2} .
\]
The function \(h_{\mu_{\lambda}}\) is in turn characterized by the variational inequality \(\forall v \geq 1-\frac{1}{2 \lambda}, v-1 \in H_{0}^{1}(\Omega)\), we have \(\int_{\Omega} \nabla h_{\mu_{\lambda}} \cdot \nabla\left(v-h_{\mu_{\lambda}}\right)+h_{\mu_{\lambda}}\left(v-h_{\mu_{\lambda}}\right) \geq 0\) or by the relations
\[
\begin{cases}h_{\mu_{\lambda}} \geq 1-\frac{1}{2 \lambda} & \text { in } \Omega \\ h_{\mu_{\lambda}}=1-\frac{1}{2 \lambda} & \text { q.e. in the support of } \mu_{\lambda} \\ h_{\mu_{\lambda}}=1 & \text { on } \partial \Omega .\end{cases}
\]

The constant function \(1-\frac{1}{2 \lambda}\) thus plays the role of the obstacle. We will write
\[
\omega_{\lambda}:=\left\{h_{\mu_{\lambda}}=1-\frac{1}{2 \lambda}\right\}
\]
for the coincidence set. From the above characterizations we deduce that \(\mu_{\lambda}\) is a nonnegative measure, and that
\[
\mu_{\lambda}=-\Delta h_{\mu_{\lambda}}+h_{\mu_{\lambda}}=\left(1-\frac{1}{2 \lambda}\right) \mathbf{1}_{\omega_{\lambda}} .
\]

Thus, in this Ginzburg-Landau context, the optimal measure always has a density, and that density is always constant on its support, cf. Fig. 9.1.

\begin{figure}
\includegraphics[alt={},max width=\textwidth]{https://cdn.mathpix.com/cropped/2dc3ac62-ec3d-49f7-8ef7-ddd579cb3e1e-133.jpg?height=323&width=635&top_left_y=649&top_left_x=634}
\captionsetup{labelformat=empty}
\caption{Figure 9.1. The optimal measure for Ginzburg-Landau}
\end{figure}

Proof of the proposition. To give an alternate proof to that of Chapter 2, we may obtain this by convex duality. It suffices to observe that the minimization of \(E_{\lambda}\) viewed as the following function of \(h_{\mu}-1\) :
\[
\frac{1}{2 \lambda} \int_{\Omega}|-\Delta h+h+1|+\frac{1}{2} \int_{\Omega}|\nabla h|^{2}+h^{2}
\]
is dual in the sense of convex duality to the minimization problem
\[
\min _{\substack{|h| \leq \frac{1}{2 \lambda} \\ h \in H_{0}^{1}(\Omega)}} \frac{1}{2} \int_{\Omega}|\nabla h|^{2}+h^{2}+2 h
\]
in the sense that they have the same minimizer (and minimum). For a proof of this fact, cf. SS4, Chap. 7]. One can then check that by the maximum principle the solution \(h\) satisfies \(h \leq 0\), so the upper constraint \(h \leq \frac{1}{2 \lambda}\) is not active, and thus \(h+1\) solves (9.21). The alternate way is to start from (9.20) and make variations on \(\mu\) as in the proof of Theorem 2.1. This leads to the equations (9.22), and one can then check that they uniquely characterize the solution to (9.21).

The regularity theory is exactly as in Proposition 2.22: since the obstacle is constant hence smooth, \(h_{\mu_{\lambda}}\) is \(C^{1,1}\) by Frehse's regularity theorem, and we can deduce that (9.24) holds. \(\square\)

The solution of (9.21) when the constraint of being above the obstacle is omitted, is obviously the function \(h_{0}\) solution to (7.18). It then follows that \(h_{0}\) is also the solution of the problem (9.21), if and only if \(h_{0}\) lies above the obstacle i.e. \(h_{0} \geq 1-\frac{1}{2 \lambda}\), equivalent to \(\lambda \geq 1 /\left(2 \min \left(h_{0}-1\right)\right)\). Whether this condition is
satisfied depends on the value of \(\lambda\), which we recall is \(\lim _{\varepsilon \rightarrow 0} \frac{h_{\mathrm{ex}}}{|\log \varepsilon|}\), i.e. encodes the intensity of the applied magnetic field.

We deduce the following result on the description of \(\mu_{\lambda}\) as the external magnetic field is increased.

Proposition 9.4. • \(\omega_{\lambda}\) is increasing with respect to \(\lambda\) and \(\cup_{\lambda>0} \omega_{\lambda}=\Omega\).
\begin{itemize}
\item[-] For \(\lambda \leq \lambda_{\Omega}:=\frac{1}{2 \max \left|h_{0}-1\right|}\) we have \(\omega_{\lambda}=\varnothing, \mu_{\lambda}=0\) and \(h_{\mu_{\lambda}}=h_{0}\).
\item[-] For \(\lambda>\lambda_{\Omega}:=\frac{1}{2 \max \left|h_{0}-1\right|}\) we have \(\mu_{\lambda} \neq 0\), and (9.24) holds.
\end{itemize}

This way we recover in a weaker sense the value of the first critical field for which vorticity first appears:
\[
H_{c_{1}} \sim \lambda_{\Omega}|\log \varepsilon|
\]
i.e. we give a first rigorous justification of (7.20).
We can also deduce from the proposition that the onset of \(\omega_{\lambda}\) is located near the point(s) of minimum of \(h_{0}\), i.e. that the vorticity first appears there, as formally derived in Chapter 7.

\subsection*{9.4 The intermediate regime near \(H_{c_{1}}\)}

Understanding what happens more precisely near \(H_{c_{1}}\) (exact number and locations of the vortices as \(h_{\mathrm{ex}} \sim H_{c_{1}}\) ) requires a finer analysis than this leading order one: one needs to make more precise expansions around \(h_{\mathrm{ex}} h_{0}\) as in Section 7.4.2. This is done in [SS4, Chap. 9, Chap. 12]. It is found that the vortices appear one by one near the point(s) of minimum of \(h_{0}\) in \(\Omega\), with new vortices appearing each time \(h_{\mathrm{ex}}\) is incremented by an order \(\log |\log \varepsilon|\), as long as \(h_{\mathrm{ex}} \sim \frac{|\log \varepsilon|}{2 \max \left|h_{0}-1\right|}\) i.e. \(\lambda=1 /\left(2 \max \left|h_{0}-1\right|\right)\). The locations of the vortices tend to minimize exactly a Coulomb gas type of interaction: if their number \(n\) remains bounded as \(\varepsilon \rightarrow 0\), their location (suitably blown-up near the point(s) of minimum of \(h_{0}\) ) minimize
\[
-\sum_{i \neq j \in[1, n]} \log \left|x_{i}-x_{j}\right|+n \sum_{i=1}^{n} Q\left(x_{i}\right)
\]
while if their number becomes unbounded, their density (again after suitable scaling) tends to minimize among probability measures
\[
I(\mu)=\iint-\log |x-y| d \mu(x) d \mu(y)+\int_{\mathbb{R}^{2}} Q(x) d \mu(x)
\]
with \(Q\) a nonnegative quadratic function equal to the Hessian of \(h_{0}\) at the point of minimum of \(h_{0}\). Once \(\lambda>1 /\left(2 \max \left|h_{0}-1\right|\right)\) the optimal description is the one just given in Propositions 9.3, 9.4.

In other words, in the critical regime near \(H_{c_{1}}\), the interaction of vortices is precisely that of a 2D Coulomb gas with quadratic confining potential \(Q\). One remembers from Chapter 2 that the equilibrium measures associated to quadratic potentials \(V\) are always of constant density, just like what happens for \(\mu_{\lambda}\).

\section*{10 The splitting and the next order behavior for Ginzburg-Landau}

In this chapter we sketch the method that allows us to derive the renormalized energy \(W\) from the minimization of Ginzburg-Landau, at the next order, beyond the mean-field limit that we just saw in Chapter 9. This is, in a simplified form, the content of the paper [SS6].

\subsection*{10.1 Splitting}

In order to extract the next order energy, it is very important to have an exact splitting of the Ginzburg-Landau functional which "algebraically" decouples the orders. We saw in the previous chapter that the magnetic field \(h_{\varepsilon}\) satisfies \(\frac{h_{\varepsilon}}{h_{\mathrm{ex}}} \rightarrow\) \(h_{\mu_{\lambda}}\) in some weak sense, with \(\mu_{\lambda}\) the "mean-field" limit, i.e. the minimizer of \(E_{\lambda}\). Since \(h_{\varepsilon}\) plays the role of the potential \(h_{n}\) for the Coulomb gas, the splitting for the Coulomb gas Hamiltonian in Chapter 3 can then give us a hint : to split \(h_{\varepsilon}\) as \(h_{\mathrm{ex}} h_{\mu_{\lambda}}+h_{1}\) where \(h_{1}\) is a remainder. This rough idea is correct, however there are two difficulties: first (1.2) is only an approximate relation, and not an identity, so we really need to work starting from the configurations \((u, A)\) themselves. Secondly the approximation \(h \sim h_{\mathrm{ex}} h_{\mu_{\lambda}}\) is correct at leading order, but a correction needs to be introduced in order to extract the right next order.

The fact is that we need to know the number of vortices (or their total degree) more precisely than through \(h_{\mathrm{ex}} \mu_{\lambda} . \mu_{\lambda}\) was found by minimizing the limiting energy \(E_{\lambda}\), which was itself derived by bounding below the cost of the self-interaction of each vortex via the ball construction lower bound, which gives a cost \(\sim \pi|d||\log \varepsilon|\) per vortex, resulting after taking the limit \(\varepsilon \rightarrow 0\) in the term \(\lambda|\mu|(\Omega)\) in \(E_{\lambda}\). But one needs to be more precise: we will restrict ourselves to the situation where \(\lambda>\lambda_{\Omega}\) (cf. (9.25)), i.e. the limiting measure \(\mu_{\lambda}\) and the coincidence set \(\omega_{\lambda}\) are nontrivial. The number of expected vortices in that regime is thus proportional to \(h_{\mathrm{ex}}\). Since vortices are uniformly distributed in \(\omega_{\lambda}\), their mutual distances are of order \(1 / \sqrt{h_{\mathrm{ex}}}\). We can thus think of each vortex as being alone in a box of size \(C / \sqrt{h_{\mathrm{ex}}}\), and remembering that its core size is always \(\varepsilon\), a lower bound of the type (8.3) leads us to expecting a cost \(\pi|d| \log \frac{C}{\varepsilon \sqrt{h_{\mathrm{ex}}}}\) per vortex. In other words, there should be a correction of order \(\log h_{\mathrm{ex}} \sim \log |\log \varepsilon|\) per vortex, which has not been accounted for in \(E_{\lambda}\) (and did not matter at the leading order level). This heuristically justifies introducing this correction in the self-interaction cost, by minimizing instead of \(E_{\lambda}\) the following problem:
\[
\frac{1}{2} \log \frac{1}{\varepsilon \sqrt{h_{\mathrm{ex}}}} \int_{\Omega}|\mu|+\frac{1}{2} \int_{\Omega}|\nabla h|^{2}+\left|h-h_{\mathrm{ex}}\right|^{2}
\]
where \(\mu\) and \(h\) are related via
\[
\begin{cases}-\Delta h+h=\mu & \text { in } \Omega \\ h=h_{\mathrm{ex}} & \text { on } \partial \Omega .\end{cases}
\]
This is a problem of the same form as the minimization of \(E_{\lambda}\) (to see it, just divide everything by \(h_{\mathrm{ex}}{ }^{2}\) ), except that the parameter \(\lambda\) is replaced by the correction \(\frac{h_{\mathrm{ex}}}{\log \frac{1}{\varepsilon \sqrt{h_{\mathrm{ex}}}}}\), which is equivalent to \(\lambda\) as \(\varepsilon \rightarrow 0\) (but here we define this energy for each fixed \(\varepsilon\) ). As a result, the same proof as Proposition 9.3 applies, and asserts that the minimization problem (10.1) is equivalent to the obstacle problem
\[
\min _{\substack{h \geq h_{\mathrm{ex}-1}-\frac{1}{2} \log \frac{1}{\varepsilon \sqrt{h_{\mathrm{ex}}}} \\ h-h_{\mathrm{ex}} \in H_{0}^{1}(\Omega)}} \int_{\Omega}|\nabla h|^{2}+h^{2} .
\]
We will denote the solution by \(h_{0, \varepsilon}\) and the associated measure
\[
\mu_{0, \varepsilon}=-\Delta h_{0, \varepsilon}+h_{0, \varepsilon} .
\]
It is clear that \(\frac{\mu_{0, \varepsilon}}{h_{\mathrm{ex}}} \rightarrow \mu_{\lambda}\) and \(\frac{h_{0, \varepsilon}}{h_{\mathrm{ex}}} \rightarrow h_{\mu_{\lambda}}\) as \(\varepsilon \rightarrow 0\), however these objects are a little more precise, and as explained above, they are the ones with respect to which we should do the splitting.

We will also denote by \(\omega_{0, \varepsilon}=\left\{x, h_{0, \varepsilon}(x)=h_{\mathrm{ex}}-\frac{1}{2} \log \frac{1}{\varepsilon \sqrt{h_{\mathrm{ex}}}}\right\}\) the corresponding coincidence set, and note that
\[
\mu_{0, \varepsilon}=\left(h_{\mathrm{ex}}-\frac{1}{2} \log \frac{1}{\varepsilon \sqrt{h_{\mathrm{ex}}}}\right) \mathbf{1}_{\omega_{0, \varepsilon}},
\]
and recall that \(\mu_{0, \varepsilon} \geq 0\).
Proposition 10.1 (Splitting formula for Ginzburg-Landau SS6). Let \((u, A)\) be an arbitrary configuration and for any \(\varepsilon\) and \(h_{\mathrm{ex}}\), set
\[
A_{1, \varepsilon}=A-\nabla^{\perp} h_{0, \varepsilon},
\]
where \(h_{0, \varepsilon}\) is the solution of (10.3). Then we have
\[
G_{\varepsilon}(u, A)=G_{\varepsilon}^{0}+G_{\varepsilon}^{1}\left(u, A_{1, \varepsilon}\right)-\frac{1}{2} \int_{\Omega}\left(1-|u|^{2}\right)\left|\nabla h_{0, \varepsilon}\right|^{2}
\]
where
\[
G_{\varepsilon}^{0}=\frac{1}{2} \log \frac{1}{\varepsilon \sqrt{h_{\mathrm{ex}}}} \int_{\Omega} \mu_{0, \varepsilon}+\frac{1}{2} \int_{\Omega}\left|\nabla h_{0, \varepsilon}\right|^{2}+\left|h_{0, \varepsilon}-h_{\mathrm{ex}}\right|^{2}
\]
and
\[
G_{\varepsilon}^{1}(u, A)=\frac{1}{2} \int_{\Omega}\left|\nabla_{A} u\right|^{2}+\left|\operatorname{curl} A-\mu_{0, \varepsilon}\right|^{2}+\frac{\left(1-|u|^{2}\right)^{2}}{2 \varepsilon^{2}}+\int_{\Omega}\left(h_{0, \varepsilon}-h_{\mathrm{ex}}\right) \mu(u, A) .
\]

