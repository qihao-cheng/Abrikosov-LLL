Let \(f:(0,4] \rightarrow \mathbb{R}\) be completely monotonic, define \(a(t)=f(2-2 t)\) as in Section \(\overline{\mathbf{F}_{\mathbf{p}}}\) and let \(\mathcal{C} \subset S^{n-1}\) be a sharp arrangement with \(|\mathcal{C}|=N\). To prove Theorem \(\overline{1} .2\), we will construct an auxiliary polynomial \(h\) that satisfies the hypotheses of Proposition 4.1 and proves a sharp bound. The case when \(\mathcal{C}\) is the set of vertices of the 600-cell is qualitatively more difficult than the other cases, so for the time being we assume that we are in the sharp case. (We deal with the 600-cell in Section \(\overline{\mathbf{7}}_{\mathbf{r}}\).)

Suppose that the possible inner products that occur between distinct points in \(\mathcal{C}\) are \(t_{1}, \ldots, t_{m}\), ordered so that
\[
-1 \leq t_{1}<\cdots<t_{m}<1 .
\]
Let \(h(t)\) be the Hermite interpolating polynomial that agrees with \(a(t)\) to order 2 at each \(t_{i}\).

When \(t_{1}=-1\), it might seem more natural to interpolate only to first order at that point. The purpose of second-order interpolation is to avoid sign changes in \(h(t)-a(t)\) when \(t=t_{i}\), and that is not a concern when \(t=-1\). In fact, first-order interpolation works there, but we will omit the details here, because the only
advantage we see in it is that it leads to a slightly improved bound on the number of derivative sign conditions one must impose on the potential function (it decreases by 1 the bound \(K\) mentioned in Section the See Section for the details of that approach in a context in which it is more useful.

Lemma 6.1. For all \(t \in[-1,1)\),
\[
h(t) \leq a(t) .
\]

The proof is identical to that of Lemma 5.1 Thus, the first hypothesis of Proposition 4.1 is satisfied. What remains to be shown is that \(h\) is a positive-definite function and that the bound is sharp. (The bound derived from this function \(h\) is not sharp for the 600-cell, which is why that case is more subtle and we have postponed it until later.)

The sharpness of the lower bound is simple, because it follows from the definition of a sharp arrangement that \(\mathcal{C}\) is a spherical \(\operatorname{deg}(h)\)-design. Thus,
\[
\sum_{x, y \in \mathcal{C}} C_{i}^{n / 2-1}(\langle x, y\rangle)=0
\]
whenever \(0<i \leq \operatorname{deg}(h)\); in fact, for each fixed \(y\), the polynomial \(C_{i}^{n / 2-1}(\langle x, y\rangle)\) has the same average over \(\mathcal{C}\) as over the entire sphere \(S^{n-1}\), and it integrates to 0 over the sphere because it is a positive-degree spherical harmonic and thus orthogonal to the constant functions. Because \(h\) agrees with \(a\) at the inner products \(t_{1}, \ldots, t_{m}\) from \(\mathcal{C}\), the conditions for a sharp bound that were listed after the proof of Proposition 4.1 are satisfied.

The proof that \(h\) is positive definite is analogous to the proof in Section but it will involve more elaborate lemmas. Define
\[
F(t)=\prod_{i=1}^{m}\left(t-t_{i}\right) .
\]
Then \(h=H\left(a, F^{2}\right)\), and we will prove that \(F^{2}\) is conductive. In fact, we will show that \(F^{2}\) is strictly conductive, which will be important in the proof of uniqueness.

Lemma 6.2. The function \(F\) is strictly positive definite.
This lemma is a standard fact in the theory of linear programming bounds. We prove it as in [El].

Proof. The leading coefficient of \(F\) in terms of powers of \(t\) is positive, which implies that its leading ultraspherical coefficient is also positive. For the others, we apply orthogonality to see that the \(i\)-th ultraspherical coefficient of \(F\) equals a positive constant (depending on \(i\) ) times
\[
\int_{S^{n-1}} F(\langle x, y\rangle) C_{i}^{n / 2-1}(\langle x, y\rangle) d x,
\]
where \(y\) is an arbitrary point on \(S^{n-1}\) and of course \(d x\) denotes surface measure on \(S^{n-1}\). Choose \(y \in \mathcal{C}\).

Because we know that the leading ultraspherical coefficient in \(F\) is positive, we can take \(i<\operatorname{deg}(F)\). Thus, \(\operatorname{deg}(F)+i \leq 2 \operatorname{deg}(F)-1\). Because \(\mathcal{C}\) is a sharp
configuration, it is a spherical \((2 \operatorname{deg}(F)-1)\)-design. It follows that the integral above equals a positive constant times
\[
\sum_{x \in \mathcal{C}} F(\langle x, y\rangle) C_{i}^{n / 2-1}(\langle x, y\rangle) .
\]
By the construction of \(F\), each term in the sum vanishes except for \(x=y\), so the sum equals \(F(1) C_{i}^{n / 2-1}(1)\). Both factors are positive, as desired. \(\square\)

In order to deal with the partial products
\[
\prod_{i=1}^{j}\left(t-t_{i}\right),
\]
we must express \(F\) in terms of orthogonal polynomials. Recall that the ultraspherical polynomials \(C_{i}^{n / 2-1}\) are orthogonal with respect to the measure
\[
\left(1-t^{2}\right)^{(n-3) / 2} d t
\]
on \([-1,1]\). Call that measure \(d \mu(t)\). Let \(p_{0}, p_{1}, \ldots\) denote the monic orthogonal polynomials with respect to \((1-t) d \mu(t)\). These polynomials are a special case of Jacobi polynomials, but we will require only one fact about them: they are nonnegative linear combinations of the ultraspherical polynomials \(C_{i}^{n / 2-1}\). That follows from Lemma 3.3 and Proposition 3.2 .
Lemma 6.3. There exists a constant \(\alpha\) such that \(F=p_{m}+\alpha p_{m-1}\).
Proof. We simply need to show that \(F\) is orthogonal to all polynomials of degree at most \(m-2\) with respect to the measure \((1-t) d \mu(t)\). That is equivalent to showing that \((1-t) F(t)\) is orthogonal to all such polynomials with respect to \(d \mu(t)\).

Let \(p\) be any polynomial of degree at most \(m-2\). Because \(\mathcal{C}\) is a sharp configuration, it must be a spherical \((2 m-1)\)-design. It follows as in the previous proof that
\[
\int(1-t) F(t) p(t) d \mu(t)
\]
equals a positive linear combination of
\[
\left(1-t_{1}\right) F\left(t_{1}\right) p\left(t_{1}\right), \ldots,\left(1-t_{m}\right) F\left(t_{m}\right) p\left(t_{m}\right),(1-1) F(1) p(1) .
\]
Each of these vanishes because \(F\) vanishes at \(t_{1}, \ldots, t_{m}\). Thus,
\[
\int F(t) p(t)(1-t) d \mu(t)=0
\]
as desired. \(\square\)

Combining Lemma with Theorem shows that for \(j<m\), the polynomial
\[
\prod_{i=1}^{j}\left(t-t_{i}\right)
\]
is strictly positive definite, and the case \(j=m\) is Lemma 6.2. Now the proof that \(F\) and \(F^{2}\) are conductive concludes as in Section by using Lemma 5.3, repeatedly.

We must still prove the additional uniqueness results when \(f\) is strictly completely monotonic. For that, we use the following lemma:

Lemma 6.4. If a satisfies \(a^{(k)}(t)>0\) for all \(k \geq 0\) and \(t \in(-1,1)\), then \(a(t)-h(t)\) has at most \(\operatorname{deg}(h)+1\) roots in [-1, 1), counted with multiplicity.

Proof. By Rolle's theorem, \(a(t)-h(t)\) has at most one more root than \(a^{\prime}(t)-\) \(h^{\prime}(t)\). Repeated differentiation reduces to the case in which \(\operatorname{deg}(h)=0\), which is trivial. \(\square\)

Thus, the only roots of \(a(t)-h(t)\) in [-1, 1) are at \(t=t_{i}\) for some \(i\). It follows from the proof of Proposition that if \(\mathcal{C}^{\prime}\) is any other potential energy minimum with \(\left|\mathcal{C}^{\prime}\right|=|\mathcal{C}|\), then all inner products between distinct points of \(\mathcal{C}^{\prime}\) occur among \(t_{1}, \ldots, t_{m}\). Thus \(\mathcal{C}^{\prime}\) is a spherical code with the same parameters as \(\mathcal{C}\), and each sharp configuration listed in Table except on the last line is known to be the unique spherical code with its parameters, up to orthogonal transformations, of course. See Appendix for details and references.

Even when the spherical code is not unique, one can still conclude from the strict absolute monotonicity of \(a\) that \(\mathcal{C}^{\prime}\) must be sharp. The key observation is that \(F^{2}\) is strictly conductive (except in the trivial case when \(\mathcal{C}\) consists of two antipodal points), which follows easily from Lemma 5.3. It implies that \(h\) is a strictly positive-definite polynomial of degree \(2 m-1\). Then the sharpness in Proposition 4.1 implies that \(\mathcal{C}^{\prime}\) must be a spherical \(\operatorname{deg}(h)\)-design (by Theorem 5.5 in [DGS]) and hence a sharp configuration. Furthermore, each of \(t_{1}, \ldots, t_{m}\) must occur as an inner product in \(\mathcal{C}^{\prime}\), from switching the roles of \(\mathcal{C}\) and \(\mathcal{C}^{\prime}\).

\section*{7. The 600-cell}

The final configuration is the vertices of the regular 600-cell. The construction in Section does not work in this case, and overall the 600-cell appears to be intrinsically more complicated than the sharp configurations. The fundamental problem is that it is only a spherical 11-design, but the polynomial \(h\) constructed as in the previous section would have degree 15 (or 14 if one uses the alternate construction for antipodal configurations). Recall that being a spherical \(\operatorname{deg}(h)\) -design was crucial to having a sharp bound. In fact, \(h\) does turn out to be a positive-definite function in this case, but it proves a suboptimal bound.

Andreev and Elkies have shown in [An3, E] that a degree 17 polynomial with coefficients in \(\mathbb{Q}(\sqrt{5})\) proves a sharp bound for the number of points in a spherical code with minimal angle \(\pi / 5=\cos ^{-1}(1+\sqrt{5}) / 4\) on \(S^{3}\), although polynomials of lower degree do not work. A similar phenomenon occurs in our problem. What saves the proof is that although the 600-cell is not a spherical 12-design, all spherical harmonics of degrees from 13 to 19 do indeed sum to 0 over the 600-cell. Degree 12 is the only problem, and that can be addressed by ensuring that the 12-th ultra-spherical coefficient of \(h\) vanishes. The fact that spherical harmonics of degrees 13 through 19 sum to 0 over the 600-cell is easily checked using the distance distribution from Table , which tells for each vertex how many others have a given inner product with it. One can also prove it using invariant theory as follows. The symmetry group of the 600-cell is the \(H_{4}\) reflection group, for which the ring of invariant polynomials has generators of degrees 2 (the trivial invariant \(x \mapsto|x|^{2}\) ), 12, 20, and 30. Summing a polynomial over the vertices of the 600-cell amounts to averaging it with respect to \(H_{4}\). For any degree that is not a nonnegative integer combination of 12, 20, and 30, averaging must yield a polynomial that is constant on \(S^{3}\), and that constant vanishes for spherical harmonics because they are orthogonal to the constant polynomials.

For the 600-cell, we have \(m=8\) and \(\left\{t_{1}, \ldots, t_{m}\right\}=\{-1,0, \pm 1 / 2,( \pm 1 \pm \sqrt{5}) / 4\}\); we order the inner products so that \(t_{1}<\cdots<t_{8}\). Let \(h(t)\) be the unique polynomial

\begin{table}
\captionsetup{labelformat=empty}
\caption{TABLE 2. The distance distribution of the 600-cell.}
\begin{tabular}[t]{|l|l|}
\hline Inner Product & Count \\
\hline \(\pm 1\) & 1 \\
\hline \(( \pm 1 \pm \sqrt{5}) / 4\) & 12 \\
\hline ±1/2 & 20 \\
\hline 0 & 30 \\
\hline
\end{tabular}
\end{table}
of degree at most 17 such that \(h\left(t_{i}\right)=a\left(t_{i}\right)\) for \(1 \leq i \leq 8, h^{\prime}\left(t_{i}\right)=a^{\prime}\left(t_{i}\right)\) for \(2 \leq i \leq 8\), and \(\alpha_{11}=\alpha_{12}=\alpha_{13}=0\), where \(\alpha_{i}\) denotes the \(i\)-th ultraspherical coefficient of \(h\). Note that we do not require that \(h^{\prime}(-1)=a^{\prime}(-1)\).

It might seem more natural to use a polynomial of degree 15 and simply set \(\alpha_{12}=0\), but that does not work. We have no conceptual explanation for why it fails or why our slightly more complicated approach succeeds.

If \(h(t) \leq a(t)\) for all \(t\) and \(h\) is positive definite, then it proves a sharp bound (as pointed out above, because \(\alpha_{12}=0\) ). Unfortunately, we know of no simple reason why these inequalities hold. We have proved them using a computer algebra system. The proof is completely rigorous, in the sense that it uses no floating point arithmetic or other unrigorous approximations; all computations are performed using exact arithmetic in \(\mathbb{Q}(\sqrt{5})\).
7.1. Proof that \(h\) is positive definite. We wish to prove that \(h(t)\) is a nonnegative linear combination of the ultraspherical polynomials \(C_{i}^{1}(t)\). Each ultraspherical coefficient of \(h(t)\) is a linear function of \(a\left(t_{i}\right)\) and \(a^{\prime}\left(t_{i}\right)\) for \(1 \leq i \leq m\). Let \(u_{i}\) denote the coefficient of \(a\left(t_{i}\right)\) in this linear function, and let \(v_{i}\) denote the coefficient of \(a^{\prime}\left(t_{i}\right)\).

As explained in Section it suffices to consider the potential functions \(f(r)=\) \((4-r)^{k}\) with \(k \in\{0,1,2, \ldots\}\); up to scaling, that amounts to taking \(a(t)=(1+t)^{k}\). The linear combination
\[
\sum_{i=1}^{m}\left(u_{i} a\left(t_{i}\right)+v_{i} a^{\prime}\left(t_{i}\right)\right)
\]
then becomes
\[
\sum_{i=1}^{m}\left(u_{i}\left(1+t_{i}\right)^{k}+v_{i} k\left(1+t_{i}\right)^{k-1}\right) .
\]
If \(v_{8}>0\), then this expression is positive for all sufficiently large \(k\). To prove that it is nonnegative for all \(k\), we simply compute a bound \(\ell\) such that it is guaranteed to be positive for all \(k \geq \ell\) and then check nonnegativity for \(0 \leq k<\ell\).

Let
\[
\chi(x)= \begin{cases}x & \text { if } x \leq 0, \text { and } \\ 0 & \text { if } x>0 .\end{cases}
\]
If \(\ell\) is chosen so that
\[
\sum_{i=1}^{m}\left(\chi\left(u_{i}\right)\left(1+t_{i}\right)^{\ell}+\chi\left(v_{i}\right) \ell\left(1+t_{i}\right)^{\ell-1}\right)+v_{8} \ell\left(1+t_{8}\right)^{\ell-1} \geq 0
\]
then
\[
\sum_{i=1}^{m}\left(u_{i}\left(1+t_{i}\right)^{k}+v_{i} k\left(1+t_{i}\right)^{k-1}\right) \geq 0
\]
for all \(k \geq \ell\). In other words, once the asymptotically dominant term outweighs all the negative terms, it continues to do so forever (because whenever \(k\) increases, the dominant term increases by a larger factor than any other term does).

To prove that \(h\) is positive definite, we deal with eighteen cases, one for each ultraspherical coefficient of \(h\). In each case, we compute the coefficients
\[
u_{1}, \ldots, u_{8}, v_{1}, \ldots, v_{8}
\]
explicitly as elements of \(\mathbb{Q}(\sqrt{5})\). We then check that \(v_{8}>0\) and that \((7.1)\) holds with \(\ell=32\). Finally, we check that the ultraspherical coefficient is nonnegative for \(k \in\{0,1, \ldots, 31\}\). These calculations are too cumbersome to carry out by hand, but they are easily done using a computer algebra system.
7.2. Proof that \(h(t) \leq a(t)\). Unfortunately, the inequality \(h(t) \leq a(t)\) no longer has as simple a proof as in the case of the sharp configurations. To prove it, we will use Proposition 2.2. Let
\[
F(t)=(t+1) \prod_{i=2}^{m}\left(t+t_{i}\right)^{2},
\]
and let \(\tilde{h}\) be the usual Hermite interpolation \(H(a, F)\) of \(a\) (without requiring any ultraspherical coefficients to vanish). By Proposition 2.2
\[
\frac{a(t)-\tilde{h}(t)}{F(t)}
\]
is absolutely monotonic on \([-1,1)\). Let \(q(t)\) be the quadratic Taylor polynomial for this quotient about \(t=-1\). Then it follows from absolute monotonicity that
\[
\frac{a(t)-\tilde{h}(t)}{F(t)} \geq q(t)
\]
for all \(t \in[-1,1)\). Thus,
\[
\frac{a(t)-h(t)}{F(t)} \geq q(t)+\frac{\tilde{h}(t)-h(t)}{F(t)} .
\]
The right side of this inequality is a quadratic polynomial. If we verify that it is nonnegative over [-1, 1), then \(a(t) \geq h(t)\) over that range (because \(F(t) \geq\) 0 ). To check this, we simply check that it is nonnegative at \(t= \pm 1\) and has nonpositive leading coefficient. Each of these calculations amounts to checking that a certain explicit linear combination of \(a\left(t_{1}\right), \ldots, a\left(t_{8}\right), a^{\prime}\left(t_{1}\right), \ldots, a^{\prime}\left(t_{8}\right), a^{(2)}(-1)\), and \(a^{(3)}(-1)\) is nonnegative. We prove it using the method from the previous subsection, with \(\ell=36\).
7.3. Proof of uniqueness. Finally, we must deal with the issue of uniqueness when the potential function \(f\) is strictly completely monotonic (so \(a\) is strictly absolutely monotonic). In that case, by Proposition 2.2,
\[
\frac{a(t)-\tilde{h}(t)}{F(t)}
\]
is strictly absolutely monotonic on (-1, 1), which implies that
\[
\frac{a(t)-\tilde{h}(t)}{F(t)}>q(t)
\]
for \(t \in(-1,1)\). Thus, \(a(t)-h(t)\) has roots only at \(t=t_{i}\) for some \(i\). Uniqueness follows, because the vertices of the regular 600-cell are the only \((4,120,(1+\sqrt{5}) / 4)\) spherical code (see [Bö', p. 260] or [BD]).

\section*{8. Other compact two-point homogeneous spaces}

The key property underlying our proofs is the two-point homogeneity of the sphere. Recall that a metric space is two-point homogeneous if for each \(r>0\), its isometry group acts transitively on ordered pairs of points at distance \(r\). In this section we generalize Theorem 1.2 to all compact, connected two-point homogeneous spaces. This generalization is parallel to the general setting for linear programming bounds in [CS, Lev2, Lev3]. It seems plausible that our results also generalize to the case of discrete two-point homogeneous spaces (see Chapter 9 of fS for examples), but we have not investigated that possibility.

Let \(X\) be a compact, connected two-point homogeneous space with more than one point. Wang proved in that, up to changing to an equivalent metric (i.e., applying an invertible function to the metric), \(X\) is one of the following possibilities: a sphere, a real projective space, a complex projective space, a quaternionic projective space, or the octonionic projective plane, each with its standard metric. In other words, we use the round metric on the sphere, the Fubini-Study metric on real, complex, or quaternionic projective space, and the \(F_{4}\)-invariant metric on \(\mathbb{O P}^{2}\) (up to scaling, they are the unique two-point homogeneous Riemannian metrics on these spaces).

The octonionic projective plane \(\mathbb{O P}^{2}\) may be the least familiar of these possibilities; it cannot be defined as \(\mathbb{O}^{3} \backslash\{0\}\) modulo the action of \(\mathbb{O}^{*}\) because of the nonassociativity of the octonions \(\left(\mathbb{O}^{*}\right.\) is not a group and does not act on \(\mathbb{O}^{3}\) ). However, it can be defined using the exceptional Jordan algebra or as \(F_{4} / \operatorname{Spin}(9)\). There is no such space as \(\mathbb{O P}^{3}\), because \(\mathbb{O P}^{2}\) does not satisfy the Desargues theorem. See Bal for more details on octonionic projective geometry.

Normalize the metric \(d\) on \(X\) (the geodesic distance with respect to the Riemannian metric) so that the greatest distance between points is \(\pi\). Just as we use inner products to measure distances between points on spheres, it is natural to use \(\cos d(x, y)\) instead of \(d(x, y)\). In \(\mathbb{R} \mathbb{P}^{n}, \mathbb{C P}^{n}\), or \(\mathbb{H} \mathbb{P}^{n}\) this function is easy to calculate: if we represent \(x\) and \(y\) by unit vectors in \(\mathbb{R}^{n+1}, \mathbb{C}^{n+1}\), or \(\mathbb{H}^{n+1}\), respectively, then \(\cos d(x, y)=2|\langle x, y\rangle|^{2}-1\), where the brackets denote the standard Hermitian form over \(\mathbb{R}, \mathbb{C}\), or \(\mathbb{H}\).

Spheres are \(n\)-point homogeneous for every \(n\), but the other two-point homogeneous spaces are not even three-point homogeneous. One consequence is that configurations in projective space can frequently be deformed without changing the distances between points. For example, for \(\tau \in \mathbb{C}\) with \(|\tau|=(1+\sqrt{5}) / 2\), consider the configuration \(\mathcal{C}_{\tau}\) consisting of the six points in \(\mathbb{C P}^{2}\) with homogeneous coordinates \([\tau, 1,0],[\tau,-1,0],[1,0, \tau],[-1,0, \tau],[0, \tau, 1]\), and \([0, \tau,-1]\). When \(\tau=(1+\sqrt{5}) / 2\), they are the images in \(\mathbb{R P}^{2} \subset \mathbb{C P}^{2}\) of the vertices of a regular icosahedron in \(\mathbb{R}^{3}\). The cosine of the distance between any two distinct points is -3/5, so the points form a regular simplex embedded in \(\mathbb{C P}^{2}\). It will follow from Theorem 8.2 that
each \(\mathcal{C}_{\tau}\) is a universally optimal six-point code in \(\mathbb{C P}^{2}\). Lemma shows that these configurations form a one-dimensional family. By contrast, positive-dimensional families of sharp configurations do not exist in spheres.

Lemma 8.1. For \(|\tau|=\left|\tau^{\prime}\right|=(1+\sqrt{5}) / 2\), there is an isometry of \(\mathbb{C P}^{2}\) mapping \(C_{\tau}\) to \(C_{\tau^{\prime}}\) if and only if \(\tau / \tau^{\prime}\) or \(\tau / \bar{\tau}^{\prime}\) is a sixth root of unity.

Proof. The isometry group of \(\mathbb{C P}^{2}\) is generated by the action of \(U(3)\) on lines in \(\mathbb{C}^{3}\) together with complex conjugation. Complex conjugation sends \(C_{\tau}\) to \(C_{\bar{\tau}}\), the diagonal unitary transformation that multiplies the \(j\)-th coordinate by \(e^{2 \pi i j / 3}\) sends \(C_{\tau}\) to \(C_{\tau e^{-2 \pi i / 3}}\), and the identity map sends \(C_{\tau}\) to \(C_{-\tau}\). In the other direction, if \(x, y\), and \(z\) are unit vectors in the six lines in \(\mathbb{C}^{3}\) corresponding to the points of \(\mathcal{C}_{\tau}\), then
\[
\langle x, y\rangle\langle y, z\rangle\langle z, x\rangle \in\left\{1,1 / 5, \pm 1 /(5 \sqrt{5}), \pm \tau^{3} /\left(|\tau|^{2}+1\right)^{3}, \pm \bar{\tau}^{3} /\left(|\tau|^{2}+1\right)^{3}\right\},
\]
and each of these values occurs (note that the triple product \(\langle x, y\rangle\langle y, z\rangle\langle z, x\rangle\) is independent of which unit vector is chosen in each line). Because \(|\tau|^{3} /\left(|\tau|^{2}+1\right)^{3}=\) \(1 /(5 \sqrt{5})\), the isometry class of \(\mathcal{C}_{\tau}\) determines the set \(\left\{ \pm 1, \pm \tau^{3}, \pm \bar{\tau}^{3}\right\}\), and that proves the necessity of the condition in the lemma statement. \(\square\)

The potential functions we will consider are the absolutely monotonic functions of \(\cos d(x, y)\). As in the case of the sphere, these functions can also be understood in terms of another metric, namely the chordal distance \(d_{c}(x, y)=\sin (d(x, y) / 2)\) introduced for Grassmannians in \([\overline{\mathrm{C}} \overline{\mathrm{H}}]\) (i.e., \(\sqrt{1-|\langle x, y\rangle|^{2}}\) when \(x\) and \(y\) are represented by unit vectors as above). For motivation, recall that the Euclidean distance between two points separated by an angle of \(\theta\) on the unit sphere is \(2 \sin (\theta / 2)\). For projective spaces, the chordal distance is most naturally expressed in terms of the orthogonal projection operators \(\Pi_{x}\) and \(\Pi_{y}\) onto the lines \(x\) and \(y\). Then
\[
d_{c}(x, y)=\frac{\left|\Pi_{x}-\Pi_{y}\right|_{F}}{\sqrt{2}},
\]
where \(|\cdot|_{F}\) is the Frobenius norm, defined by
\[
|A|_{F}^{2}=\sum_{i, j}\left|A_{i, j}\right|^{2}=\operatorname{tr} \bar{A}^{t} A .
\]
Absolutely monotonic functions of \(\cos d(x, y)\) are the same as completely monotonic functions of squared chordal distance, just as in the case of the unit sphere.

Let \(G\) be the isometry group of \(X\). Then one can decompose \(L^{2}(X)\) as
\[
L^{2}(X)=\widehat{\bigoplus}_{\ell \geq 0} V_{\ell},
\]
where \(V_{0}, V_{1}, \ldots\) are certain finite-dimensional irreducible representations of \(G\). This decomposition is unique because the summands are pairwise nonisomorphic. For each \(\ell\), one can define a positive-definite kernel \(K_{\ell}\) on \(X\) as in the case of the sphere, and one can define a function \(C_{\ell}:[-1,1] \rightarrow \mathbb{R}\) such that
\[
K_{\ell}(x, y)=C_{\ell}(\cos d(x, y)) .
\]
We index the representations \(V_{\ell}\) so that \(C_{\ell}\) is a polynomial of degree \(\ell\). One can compute these polynomials explicitly (see for example [Gani, p. 178]). For projective spaces, the result is that \(C_{\ell}\) is a positive constant times the Jacobi polynomial
\(P_{\ell}^{(\alpha, \beta)}\), where \(\alpha=n / 2-1, n\) is the dimension of \(X\) as a real manifold, and \(\beta\) is \(-1 / 2,0,1\), or 3 according to whether one is working over \(\mathbb{R}, \mathbb{C}, \mathbb{H}\), or \(\mathbb{O}\), respectively (i.e., \(\beta=\left(\operatorname{dim}_{\mathbb{R}} A\right) / 2-1\) for the algebra \(A\) ). We define a positive-definite polynomial to be a nonnegative linear combination of \(C_{0}, C_{1}, \ldots\).

An \(M\)-design in \(X\) is a finite subset \(\mathcal{C} \subset X\) such that for \(f \in V_{i}\) with \(1 \leq i \leq M\),
\[
\sum_{x \in \mathcal{C}} f(x)=0 .
\]
As in the case of spheres, being an \(M\)-design is also characterized by the requirement that
\[
\sum_{x, y \in \mathcal{C}} C_{i}(\cos d(x, y))=0
\]
for \(1 \leq i \leq M\). For example, to verify that the configurations \(\mathcal{C}_{\tau}\) constructed above are 1-designs in \(\mathbb{C P}^{2}\), one need only check that \(6 C_{1}(1)+30 C_{1}(-3 / 5)=0\).

We say that a finite subset \(\mathcal{C} \subset X\) is a sharp configuration if it is an \(M\)-design, \(m\) distances occur between distinct points in \(\mathcal{C}\), and \(M \geq 2 m-1-\delta\), where \(\delta=1\) if there are two antipodal points in \(\mathcal{C}\) and \(\delta=0\) otherwise. By a pair of "antipodal points" we mean points separated by the greatest possible distance in \(X\); this condition is more subtle in projective spaces than in spheres, because it is no longer true that each point has a unique antipode.

This definition of a sharp configuration agrees with the previous one in the case of spheres. Here we merely require an antipodal sharp configuration to be a \((2 m-2)\) -design, but in the case of spheres every antipodal \((2 m-2)\)-design is automatically a \((2 m-1)\)-design: by Theorem 7.4 of [DGS], every point in such a design has an antipode if one does, and that suffices to make every odd-degree homogeneous polynomial sum to zero. On the other hand, some antipodal sharp configurations in projective space are only \((2 m-2)\)-designs. For example, the \(D_{4}, E_{6}\), and \(E_{7}\) root systems give antipodal sharp configurations of 12, 36, and 63 points in \(\mathbb{R P}^{3}\), \(\mathbb{R P}^{5}\), and \(\mathbb{R} \mathbb{P}^{6}\), respectively. For these codes \(m=2\) (the cosines of the distances are -1 and -1/2), and they are 2-designs but not 3-designs. By contrast, \(E_{8}\) yields a 3-design in \(\mathbb{R P}^{7}\).

The following theorem generalizes Theorem 1.2 and the results of Levenshtein from [Lev2] (namely, that all sharp configurations are optimal codes):

Theorem 8.2. Let \(f:[-1,1) \rightarrow \mathbb{R}\) be absolutely monotonic, and let \(\mathcal{C} \subset X\) be a sharp configuration. If \(\mathcal{C}^{\prime} \subset X\) is any subset satisfying \(\left|\mathcal{C}^{\prime}\right|=|\mathcal{C}|\), then
\[
\sum_{x, y \in \mathcal{C}^{\prime}, x \neq y} f(\cos d(x, y)) \geq \sum_{x, y \in \mathcal{C}, x \neq y} f(\cos d(x, y)) .
\]
If \(f\) is strictly absolutely monotonic, then equality implies that \(\mathcal{C}^{\prime}\) is a sharp configuration and that the same distances occur between points in \(\mathcal{C}\) and \(\mathcal{C}^{\prime}\).

Naturally, we call
\[
\sum_{x, y \in \mathcal{C}, x \neq y} f(\cos d(x, y))
\]
the \(f\)-potential energy of \(\mathcal{C}\). Strictly speaking, this definition conflicts with our earlier definition for the special case \(X=S^{n-1}\), because previously we used functions of squared Euclidean distance as our potential functions. However, that should not cause any confusion: the Euclidean distance is twice the chordal distance, so this
change simply amounts to the difference between using the squared chordal distance and the cosine of the geodesic distance. In the terminology of Section \({ }^{1}\), here we are dealing with the absolutely monotonic function \(a\) instead of the completely monotonic potential function, and thus our previous framework is equivalent to the current one in the case of \(S^{n-1}\).

The proof of Theorem 8.2 is parallel to the proof for spheres, so we merely sketch it here, with particular attention to arguments that require modification in projective space.

The linear programming bounds generalize in a straightforward manner, with essentially the same proof:

Proposition 8.3. Let \(f:[-1,1) \rightarrow \mathbb{R}\) be any function. Suppose \(h:[-1,1] \rightarrow \mathbb{R}\) is a polynomial such that \(h(t) \leq f(t)\) for all \(t \in[-1,1)\), and suppose there are nonnegative coefficients \(\alpha_{0}, \ldots, \alpha_{d}\) such that \(h\) has the expansion
\[
h(t)=\sum_{i=0}^{d} \alpha_{i} C_{i}(t) .
\]
Then every set of \(N\) points in \(X\) has \(f\)-potential energy at least
\[
N^{2} \alpha_{0}-N h(1) .
\]

We apply this proposition in the same way as before. Suppose first that \(\mathcal{C}\) is a \((2 m-1)\)-design, with \(m\) distances between distinct points in \(\mathcal{C}\). Let \(t_{1}<\cdots<t_{m}\) be the cosines of those distances. As before, we construct the Hermite interpolating polynomial \(h\) of degree \(2 m-1\) that agrees with \(f\) to order 2 at each of \(t_{1}, \ldots, t_{m}\). The proof that \(h(t) \leq f(t)\) for all \(t \in[-1,1)\) is the same as in Lemma

Define
\[
F(t)=\prod_{i=1}^{m}\left(t-t_{i}\right) .
\]
The same proof as in Lemma 6.2 shows that \(F\) is positive definite, and we apply an analogue of Lemma 6.3 to express \(g\) in terms of a related family of orthogonal polynomials as \(p_{m}+\alpha p_{m-1}\). To complete the proof that \(h\) is positive definite, we use the fact that the polynomials in that family are themselves positive definite, together with Theorem 3.1 , to establish conductivity. Everything is completely parallel to the spherical case. Finally, because \(\mathcal{C}\) is a \((2 m-1)\)-design and \(\operatorname{deg}(h)=\) \(2 m-1\), the lower bound for potential energy must be sharp. When \(f\) is strictly absolutely monotonic, the uniqueness argument is the same as before.

When \(t_{1}=-1\) and \(\mathcal{C}\) is a \((2 m-2)\)-design but not a \((2 m-1)\)-design, one must instead use first-order Hermite interpolation at \(t=-1\), which complicates the proof. We can assume that \(m>1\), since if \(m=1\), then every pair of points in \(\mathcal{C}\) is antipodal and Theorem 8.2 visibly holds.

If we define
\[
F(t)=\prod_{i=2}^{m}\left(t-t_{i}\right),
\]
then the heart of the proof is the verification that \((t+1) F(t)^{2}\) is strictly conductive, and everything else works exactly the same as before. Let \(q_{0}, q_{1}, \ldots\) be the monic orthogonal polynomials with respect to \(\left(1-t^{2}\right) d \mu(t)\), where \(\mu\) is the measure on [-1, 1] with respect to which the polynomials \(C_{\ell}\) are orthogonal. (Recall that they
are certain Jacobi polynomials \(P_{\ell_{-}}^{(\alpha, \beta)}\). Then \(d \mu(t)=(1-t)^{\alpha}(1+t)^{\beta} d t\).) The argument used to prove Lemma 6.3 shows that \(F^{=} q_{m-1}+\alpha q_{m-2}\) for some \(\alpha\).

The most subtle part of the proof of Theorem \({ }^{2}\) is the proof that \(\alpha>0\). (If \(\mathcal{C}\) were a \((2 m-1)\)-design, then \(\alpha\) would vanish.) We start with a crucial observation about the polynomials \(q_{i}\) :

Lemma 8.4. For each \(i\), the polynomial \((t+1) q_{i}(t)\) is strictly positive definite.
Proof. This polynomial is orthogonal to all polynomials of degree less than \(i\) with respect to \((1-t) d \mu(t)\), so for some constant \(c\) it equals \(p_{i+1}(t)+c p_{i}(t)\) in terms of the monic orthogonal polynomials for this measure. Setting \(t=-1\) shows that \(c \geq 0\), because each \(p_{j}\) has all its roots in (-1, 1) and hence \(p_{j}(-1)\) has sign \((-1)^{j}\). As before, it follows from Lemma and Proposition 3.2 that each \(p_{j}\) is strictly positive definite. \(\square\)

Lemma 8.5. Let \(f(t)\) be a monic polynomial, with 0-th coefficient \(f_{0}\) in terms of \(C_{0}(t), C_{1}(t), \ldots\).
\begin{itemize}
\item[(1)] If \(\operatorname{deg}(f) \leq 2 m-2\) and \(f\left(t_{i}\right)=0\) for \(1 \leq i \leq m\), then \(f_{0}|\mathcal{C}|=f(1)\).
\item[(2)] If \(\operatorname{deg}(f)=2 m-1\) and \(f\left(t_{i}\right)=0\) for \(1 \leq i \leq m\), then \(f_{0}|\mathcal{C}|<f(1)\).
\item[(3)] If \(\operatorname{deg}(f) \leq 2 m-2\) and \(f(t) \geq 0\) for \(-1 \leq t \leq 1\), then \(f_{0}|\mathcal{C}| \geq f(1)\).
\end{itemize}

Proof. Write
\[
f(t)=\sum_{i=0}^{\operatorname{deg}(f)} f_{i} C_{i}(t) .
\]
In cases (1) and (2),
\[
\sum_{x, y \in \mathcal{C}} f(\cos d(x, y))=|\mathcal{C}| f(1),
\]
while in case (3),
\[
\sum_{x, y \in \mathcal{C}} f(\cos d(x, y)) \geq|\mathcal{C}| f(1) .
\]
On the other hand,
\[
\sum_{x, y \in \mathcal{C}} f(\cos d(x, y))=\sum_{i=0}^{\operatorname{deg}(f)} f_{i} \sum_{x, y \in \mathcal{C}} C_{i}(\cos d(x, y)) .
\]
The \(i=0\) term yields \(f_{0}|\mathcal{C}|^{2}\), while all terms with \(1 \leq i \leq 2 m-2\) vanish because \(\mathcal{C}\) is a \((2 m-2)\)-design. In case (1) that yields \(f_{0}|\mathcal{C}|=f(1)\) and in case (3) it yields \(f_{0}|\mathcal{C}| \geq f(1)\). Finally, in case (2) we have \(f_{2 m-1}>0\) because \(f\) is monic, so the \(i=2 m-1\) term is positive (because \(\mathcal{C}\) is not a \((2 m-1)\)-design) and hence \(f_{0}|\mathcal{C}|<f(1)\). \(\square\)

Lemma 8.6. If \(f\) is a polynomial with \(\operatorname{deg}(f) \leq i\), then \((t+1) f(t) q_{i}(t)\) has 0 -th coefficient equal to \(f(1)\) times that of \((t+1) q_{i}(t)\) (in terms of \(C_{0}(t), C_{1}(t), \ldots\) ).

Proof. The 0-th coefficient of a polynomial \(p(t)\) equals
\[
\frac{\int p(t) d \mu(t)}{\int d \mu(t)} .
\]

Divide \(f(t)\) by \(t-1\) to yield \(f(t)=g(t)(t-1)+f(1)\), with \(\operatorname{deg}(g)<i\). Then
\[
\int(t+1) f(t) q_{i}(t) d \mu(t)=\int g(t) q_{i}(t)\left(1-t^{2}\right) d \mu(t)+f(1) \int(1+t) q_{i}(t) d \mu(t) .
\]
Because \(q_{i}\) is orthogonal to all polynomials of degree less than \(i\) with respect to \(\left(1-t^{2}\right) d \mu(t)\),
\[
\int(t+1) f(t) q_{i}(t) d \mu(t)=f(1) \int(1+t) q_{i}(t) d \mu(t)
\]
which completes the proof. \(\square\)

Let \(\beta_{i}\) denote the 0-th coefficient of \((t+1) q_{i}(t)\) in terms of \(C_{0}(t), C_{1}(t), \ldots\). Taking \(f(t)=(t+1) F(t)\) in case (1) of Lemma 8.5, we find that
\[
\left(\beta_{m-1}+\beta_{m-2} \alpha\right)|\mathcal{C}|=2 q_{m-1}(1)+2 q_{m-2}(1) \alpha .
\]
For an upper bound on \(|\mathcal{C}|\), take \(f(t)=(t+1) F(t) q_{m-1}(t)\) in case (2). By Lemma 18.6,
\[
|\mathcal{C}|<\frac{f(1)}{F(1) \beta_{m-1}}=\frac{2 q_{m-1}(1)}{\beta_{m-1}}
\]
(because \(F(1) \beta_{m-1}>0\) ). For a lower bound, take \(f(t)=(t+1) q_{m-2}(t)^{2}\) in case (3). By Lemma \({ }_{\text {8.6, }}\)
\[
|\mathcal{C}| \geq \frac{f(1)}{q_{m-2}(1) \beta_{m-2}}=\frac{2 q_{m-2}(1)}{\beta_{m-2}}
\]
(because \(q_{m-2}(1) \beta_{m-2}>0\) ). We have shown that
\[
2 q_{m-1}(1)-\beta_{m-1}|\mathcal{C}|>0
\]
and
\[
2 q_{m-2}(1)-\beta_{m-2}|\mathcal{C}| \leq 0,
\]
while
\[
2 q_{m-1}(1)-\beta_{m-1}|\mathcal{C}|+\alpha\left(2 q_{m-2}(1)-\beta_{m-2}|\mathcal{C}|\right)=0 .
\]
It follows that \(\alpha>0\).
To prove that \((t+1) F(t)^{2}\) is strictly conductive using Lemma , we need only show that all its partial products
\[
(t+1) \prod_{i=2}^{j}\left(t-t_{i}\right)^{2}
\]
and
\[
(t+1)\left(t-t_{j+1}\right) \prod_{i=2}^{j}\left(t-t_{i}\right)^{2}
\]
are strictly positive definite. That follows from Theorem the fact that the set of nonnegative linear combinations of \(q_{0}, q_{1}, q_{2}, \ldots\) is closed under taking products (see [ Ga ] for the most general case or Theorem 5.2 in p. 44] for a simpler proof that applies to these orthogonal polynomials). Once the conductivity of \((t+1) F(t)^{2}\) has been established, the rest of the proof of Theorem is essentially identical to that of Theorem

\section*{9. The Euclidean case}

One can generalize Proposition to apply to configurations in Euclidean space. Here we outline this approach, which leads to an optimization problem reminiscent of the Beurling-Selberg extremal functions (see). We deal only with the case of periodic, discrete point configurations (unions of finitely many translates of a lattice), to avoid worries about how potential energy is defined in pathological cases.

Define the density of a periodic arrangement to be the number of points per unit volume in space. If the arrangement consists of the \(N\) translates \(\Lambda+v_{1}, \ldots, \Lambda+v_{N}\) of a lattice \(\Lambda \in \mathbb{R}^{n}\), with \(v_{j}-v_{k} \notin \Lambda\) for \(j \neq k\), then the density is \(N / \operatorname{vol}\left(\mathbb{R}^{n} / \Lambda\right)\). Given a potential function \(f:(0, \infty) \rightarrow[0, \infty)\), define the potential energy of the packing to be
\[
\frac{1}{N} \sum_{1 \leq j, k \leq N} \sum_{x \in \Lambda, x+v_{j}-v_{k} \neq 0} f\left(\left|x+v_{j}-v_{k}\right|^{2}\right) .
\]
Of course summing over all pairs of points in the packing would give a divergent sum (even this sum may diverge, in which case we say the potential energy is infinite). The potential energy is the average over all points in the configuration of the sum over all distances to other points. In particular, the same periodic arrangement can be written in terms of different \(\Lambda\) and \(v_{1}, \ldots, v_{N}\), but the potential energy is independent of this choice.

For a different point of view, imagine placing finitely many points \(v_{1}, \ldots, v_{N}\) on the flat torus \(\mathbb{R}^{n} / \Lambda\). The energy of a point is given by a sum over all geodesics connecting it to the other points or to itself, and the energy of the configuration is the average of this quantity over all the points.

Let \(B_{R}(0)\) denote the ball of radius \(R\) about 0 . Given a configuration \(\mathcal{C} \subset \mathbb{R}^{n}\), let
\[
\mathcal{C}_{R}=\mathcal{C} \cap B_{R}(0) .
\]

Lemma 9.1. Let \(\mathcal{C}\) be a periodic point configuration in \(\mathbb{R}^{n}\). If the potential energy of \(\mathcal{C}\) is finite, then it equals
\[
\lim _{R \rightarrow \infty} \frac{1}{\left|\mathcal{C}_{R}\right|} \sum_{x, y \in \mathcal{C}_{R}, x \neq y} f\left(|x-y|^{2}\right) .
\]
The same holds even without the assumption that \(f\) is nonnegative, as long as \(f(x)=O\left((1+|x|)^{-n / 2-\delta}\right)\) for some \(\delta>0\).

Proof. Suppose \(\mathcal{C}\) is the disjoint union of \(\Lambda+v_{1}, \ldots, \Lambda+v_{N}\) as above. Say a point in \(\mathcal{C}\) has type \(j\) if it is in \(\Lambda+v_{j}\). With each point \(x \in \mathcal{C}\) we associate the sum
\[
\sum_{y \in \mathcal{C}, y \neq x} f\left(|x-y|^{2}\right) .
\]
This sum depends only on the type of \(x\), and the definition of the \(f\)-potential energy of \(\mathcal{C}\) equals the average over all types of this quantity.

All these sums must converge, because of the bounds on \(f\) if \(f\) is not assumed nonnegative or else because of the hypothesis that the potential energy is finite. Let \(\varepsilon>0\) be small, and choose \(K\) such that for \(x\) of each type,
\[
\sum_{y \in \mathcal{C},|y-x|>K}\left|f\left(|x-y|^{2}\right)\right| \leq \varepsilon .
\]

In particular, summing in (9.1) only over \(y\) such that \(|x-y| \leq K\) yields a partial sum within \(\varepsilon\) of the total sum.

In the sum
\[
\sum_{x, y \in \mathcal{C}_{R}, x \neq y} f\left(|x-y|^{2}\right),
\]
we can focus our attention on the points \(x \in B_{R-K}(0)\), since the number in \(B_{R}(0) \backslash\) \(B_{R-K}(0)\) is negligible compared to the number in \(B_{R-K}(0)\) (on the order of \(R^{n-1}\) rather than \(R^{n}\) as \(R \rightarrow \infty\) ). Each point contributes a bounded amount to the sum, so omitting the points in \(B_{R}(0) \backslash B_{R-K}(0)\) changes the sum by \(O\left(R^{n-1}\right)\).

For each \(x \in \mathcal{C}_{R-K}\),
\[
\sum_{y \in \mathcal{C}_{R}, y \neq x} f\left(|x-y|^{2}\right)
\]
is within \(\varepsilon\) of
\[
\sum_{y \in \mathcal{C}, y \neq x} f\left(|x-y|^{2}\right) .
\]
The numbers of points of each type in \(\mathcal{C}_{R-K}\) are equal, up to a factor of \(1+O(1 / R)\). Thus, for \(R\) large,
\[
\frac{1}{\left|\mathcal{C}_{R}\right|} \sum_{x, y \in \mathcal{C}_{R}, x \neq y} f\left(|x-y|^{2}\right)
\]
is \(O(1 / R)\) plus a quantity within \(\varepsilon\) of the \(f\)-potential energy of \(\mathcal{C}\). Choosing \(\varepsilon\) arbitrarily small and \(R\) accordingly large completes the proof. \(\square\)

The Euclidean analogue of Proposition is stated in terms of the Fourier transform on \(\mathbb{R}^{n}\). We normalize the Fourier transform of an \(L^{1}\) function \(h: \mathbb{R}^{n} \rightarrow \mathbb{R}\) by
\[
\widehat{h}(t)=\int_{\mathbb{R}^{n}} h(x) e^{2 \pi i\langle x, t\rangle} d x
\]

Lemma 9.2. Let \(\mathcal{C}\) be a periodic point configuration in \(\mathbb{R}^{n}\), with density \(\delta\). If \(\varepsilon>0\) is sufficiently small (depending on \(\mathcal{C}\) ), then
\[
\lim _{R \rightarrow \infty} \int_{B_{\varepsilon}(0)} \frac{\left|\sum_{x \in \mathcal{C}_{R}} e^{2 \pi i\langle x, t\rangle}\right|^{2}}{\left|\mathcal{C}_{R}\right|} d t=\delta
\]
Proof. We will prove that for \(\varepsilon>0\) sufficiently small, if \(g\) is any radial, smooth function supported in \(B_{\varepsilon}(0)\), then
\[
\lim _{R \rightarrow \infty} \int_{\mathbb{R}^{n}} \frac{\left|\sum_{x \in \mathcal{C}_{R}} e^{2 \pi i\langle x, t\rangle}\right|^{2}}{\left|\mathcal{C}_{R}\right|} g(t) d t=\delta g(0)
\]
Because the characteristic function of a small ball can be bounded above and below by such functions, that will suffice to prove the lemma.

We expand the numerator of the integrand via
\[
\left|\sum_{x \in \mathcal{C}_{R}} e^{2 \pi i\langle x, t\rangle}\right|^{2}=\sum_{x, y \in \mathcal{C}_{R}} e^{2 \pi i\langle x-y, t\rangle} .
\]
It follows that
\[
\int_{\mathbb{R}^{n}} \frac{\left|\sum_{x \in \mathcal{C}_{R}} e^{2 \pi i\langle x, t\rangle}\right|^{2}}{\left|\mathcal{C}_{R}\right|} g(t) d t=\frac{1}{\left|\mathcal{C}_{R}\right|} \sum_{x, y \in \mathcal{C}_{R}} \widehat{g}(x-y) .
\]

Let \(\mathcal{C}\) be the disjoint union of translates \(\Lambda+v_{1}, \ldots, \Lambda+v_{N}\) of a lattice \(\Lambda\). It follows from Lemma 9.1 that
\[
\lim _{R \rightarrow \infty} \frac{1}{\left|\mathcal{C}_{R}\right|} \sum_{x, y \in \mathcal{C}_{R}} \widehat{g}(x-y)=\frac{1}{N} \sum_{1 \leq j, k \leq N} \sum_{z \in \Lambda} \widehat{g}\left(z+v_{j}-v_{k}\right) .
\]
(This quantity is not quite the same as that considered in Lemma 9.1 , because we allow \(x=y\) or \(z+v_{j}-v_{k}=0\) in the sum, but the extra terms amount to \(\widehat{g}(0)\) on each side.)

Recall the Poisson summation formula, which states that for every Schwartz function \(h: \mathbb{R}^{n} \rightarrow \mathbb{R}\) and every \(v \in \mathbb{R}^{n}\),
\[
\sum_{z \in \Lambda} h(z+v)=\frac{1}{\operatorname{vol}\left(\mathbb{R}^{n} / \Lambda\right)} \sum_{t \in \Lambda^{*}} \widehat{h}(t) e^{-2 \pi i\langle v, t\rangle}
\]
where
\[
\Lambda^{*}=\left\{t \in \mathbb{R}^{n}:\langle t, z\rangle \in \mathbb{Z} \text { for all } z \in \Lambda\right\}
\]
is the dual lattice. (See Appendix A of [CK2] for the standard proof.) Taking \(h=\widehat{g}\) yields
\[
\frac{1}{N} \sum_{1 \leq j, k \leq N} \sum_{z \in \Lambda} \widehat{g}\left(z+v_{j}-v_{k}\right)=\frac{1}{N \operatorname{vol}\left(\mathbb{R}^{n} / \Lambda\right)} \sum_{t \in \Lambda^{*}} g(t)\left|\sum_{1 \leq j \leq N} e^{2 \pi i\left\langle v_{j}, t\right\rangle}\right|^{2} .
\]
If the support of \(g\) is sufficiently small, then only the \(t=0\) term contributes to the right side, and it equals \(\delta g(0)\) because \(N / \operatorname{vol}\left(\mathbb{R}^{n} / \Lambda\right)=\delta\). \(\square\)

Proposition 9.3. Let \(f:(0, \infty) \rightarrow[0, \infty)\) be any function. Suppose \(h: \mathbb{R}^{n} \rightarrow \mathbb{R}\) satisfies \(h(x) \leq f\left(|x|^{2}\right)\) for all \(x \in \mathbb{R}^{n} \backslash\{0\}\) and is the Fourier transform of a function \(g \in L^{1}\left(\mathbb{R}^{n}\right)\) such that \(g(t) \geq 0\) for all \(t \in \mathbb{R}^{n}\). Then every periodic configuration in \(\mathbb{R}^{n}\) with density \(\delta\) has \(f\)-potential energy at least
\[
\delta\left(\liminf _{t \rightarrow 0} g(t)\right)-h(0) .
\]

Without loss of generality, one can assume that \(g\) and \(h\) are radial functions (replace \(g\) with the average of its rotations about the origin). For simplicity of notation, we typically write \(g=\widehat{h}\). That is justified because \(g\) is in fact the Fourier transform of \(h\) as a tempered distribution (when these functions are radial; of course in general \(g(t)=\widehat{h}(-t)\) ), but note that we have not assumed that \(h\) is integrable and thus it is not clear that
\[
\int_{\mathbb{R}^{n}} h(x) e^{2 \pi i\langle x, t\rangle} d x
\]
converges. By contrast, \(h(x)\) does equal
\[
\int_{\mathbb{R}^{n}} \widehat{h}(t) e^{2 \pi i\langle x, t\rangle} d t .
\]

Proof. Define
\[
\ell=\liminf _{t \rightarrow 0} g(t) .
\]
Let \(\varepsilon>0\), and choose \(\eta>0\) such that \(g(t) \geq \ell-\varepsilon\) whenever \(|t| \leq \eta\).

Let \(\mathcal{C}\) be a periodic configuration with density \(\delta\). By Lemma 9.1 , the \(f\)-potential energy is
\[
\lim _{R \rightarrow \infty} \frac{1}{\left|\mathcal{C}_{R}\right|} \sum_{x, y \in \mathcal{C}_{R}, x \neq y} f\left(|x-y|^{2}\right) .
\]
Because \(h(x) \leq f\left(|x|^{2}\right)\) for all \(x \neq 0\),
\[
\frac{1}{\left|\mathcal{C}_{R}\right|} \sum_{x, y \in \mathcal{C}_{R}, x \neq y} f\left(|x-y|^{2}\right) \geq-h(0)+\frac{1}{\left|\mathcal{C}_{R}\right|} \sum_{x, y \in \mathcal{C}_{R}} h(x-y) .
\]
On the other hand,
\[
\begin{aligned}
\frac{1}{\left|\mathcal{C}_{R}\right|} \sum_{x, y \in \mathcal{C}_{R}} h(x-y) & =\frac{1}{\left|\mathcal{C}_{R}\right|} \sum_{x, y \in \mathcal{C}_{R}} \int_{\mathbb{R}^{n}} g(t) e^{2 \pi i\langle x-y, t\rangle} d t \\
& =\int_{\mathbb{R}^{n}} g(t) \frac{\left|\sum_{x \in \mathcal{C}_{R}} e^{2 \pi i\langle x, t\rangle}\right|^{2}}{\left|\mathcal{C}_{R}\right|} d t \\
& \geq \int_{B_{\eta}(0)}(\ell-\varepsilon) \frac{\left|\sum_{x \in \mathcal{C}_{R}} e^{2 \pi i\langle x, t\rangle}\right|^{2}}{\left|\mathcal{C}_{R}\right|} d t .
\end{aligned}
\]
In the limit as \(R \rightarrow \infty\), Lemma 9.2 implies that the potential energy is at least
\[
-h(0)+\delta(\ell-\varepsilon),
\]
if \(\eta\) is sufficiently small. Because \(\varepsilon\) can be taken to be arbitrarily small, the desired lower bound follows. \(\square\)

This proposition is closely analogous to the linear programming bounds for sphere packing introduced in [CE] (see also [Co, CK1, CK2]). The proof given here is somewhat different, because we have arranged it to minimize the hypotheses on \(h\). If one is willing to assume stronger hypotheses, namely bounds on the decay rates of \(h\) and \(\widehat{h}\), then one can give a proof closer to that in [CE] by moving the Poisson summation from the proof of Lemma 9.2 into that of Proposition 9.3.

Analogously to the case of Proposition 4.1, one can derive the bounds from [CE] (with weaker hypotheses than in that paper) by setting
\[
f(r)= \begin{cases}\infty & \text { for } r<1, \text { and } \\ 0 & \text { otherwise }\end{cases}
\]
Then one concludes that the sphere centers in a packing with balls of radius 1/2 must have density at most \(h(0) / \widehat{h}(0)\) (assuming \(\widehat{h}\) is continuous at 0).

Let \(\Lambda_{2}, \Lambda_{8}\), and \(\Lambda_{24}\) denote the hexagonal lattice in \(\mathbb{R}^{2}\), the \(E_{8}\) root lattice in \(\mathbb{R}^{8}\), and the Leech lattice in \(\mathbb{R}^{24}\), respectively.

Conjecture 9.4. Let \(n \in\{2,8,24\}\), and let \(f:(0, \infty) \rightarrow \mathbb{R}\) be completely monotonic and satisfy \(f(x)=O\left(|x|^{-n / 2-\varepsilon}\right)\) as \(|x| \rightarrow \infty\) for some \(\varepsilon>0\). Then there exists a function \(h\) that satisfies the hypotheses of Proposition 9.3 and proves that \(\Lambda_{n}\) has the least \(f\)-potential energy of any periodic configuration in \(\mathbb{R}^{n}\) with its density.

One consequence of this conjecture is that these lattices are universally optimal configurations in Euclidean space. That appears to be a rare property, which provably fails for lattices in dimensions 3, 5, 6, and 7. The unique optimal lattices in those dimensions are the \(A_{3}, D_{5}, E_{6}\), and \(E_{7}\) root lattices (see [Mar]). Each
of these lattices has higher energy than its dual lattice for the potential function \(f(x)=e^{-x}\), when both lattices are rescaled to have unit density.

Montgomery proved in [Mo] that the hexagonal lattice is universally optimal among all lattices in \(\mathbb{R}^{2}\), but that is a weaker assertion than universal optimality among all periodic point configurations. Sarnak and Strömbergsson conjectured in that \(D_{4}, E_{8}\), and the Leech lattice are universally optimal among lattices and proved that they are local optima. Perhaps one could combine their theorem with the techniques in this paper and \([\mathrm{C} 1]\) to prove that \(E_{8}\) and \(\Lambda_{24}\) are the global minima among lattices in their dimensions.

If true, Conjecture 9.4 implies that \(E_{8}\) and the Leech lattice are the densest sphere packings in their dimensions, by using the potential function \(f(r)=1 / r^{s}\) with \(s\) large. (The density of a sphere packing is the fraction of space covered by the spheres; unfortunately this terminology conflicts with the density of a point configuration. We will refer to these numbers as the "packing density" and "point density" to avoid confusion.) The potential energy of any periodic packing is asymptotic to
\[
\frac{K}{r_{\min }^{2 s}}
\]
as \(s \rightarrow \infty\), where \(r_{\text {min }}\) is the smallest distance between distinct points and \(K\) is the average number of points at distance \(r_{\text {min }}\) from a point in the packing (i.e., the average kissing number if one centers balls of radius \(r_{\text {min }} / 2\) at the points of the arrangement to form a sphere packing). Universal optimality implies that \(r_{\text {min }}\) must be as large as possible for a periodic configuration of point density 1, which means the packing density is maximized. Thus, Conjecture 9.4 implies that no periodic packing can exceed the packing density of \(E_{8}\) or the Leech lattice, and therefore no packing can (see Appendix A of [CE]).

Furthermore, Conjecture 9.4 implies that \(E_{8}\) and the Leech lattice are the unique densest periodic packings in \(\overline{\mathbb{R}}^{8}\) and \(\mathbb{R}^{24}\). In the notation used above, any equally dense periodic packing must have at least as large an average kissing number \(K\), or the potential energy would be lower. Because \(E_{8}\) and \(\Lambda_{24}\) have the greatest possible kissing numbers in their dimensions and those kissing configurations are unique (see Chapters 13 and 14 of [CS]), the kissing configurations in the hypothetical packing are determined up to orthogonal transformations. However, those orthogonal transformations may be nontrivial, so it is not obvious that the packing is uniquely determined.

Lemma 9.5. For \(n=8\) or \(n=24\), there is a unique sphere packing in \(\mathbb{R}^{n}\) such that each kissing configuration is the \(\Lambda_{n}\) kissing configuration.

Proof. Without loss of generality, suppose one sphere is centered at a point in \(\Lambda_{n}\) and the spheres tangent to it are centered at the nearest points in \(\Lambda_{n}\). We must prove that each sphere is centered at a point of \(\Lambda_{n}\). Call a sphere center good if it is in \(\Lambda_{n}\) and the same is true for all spheres tangent to it, and call one point a neighbor of another if they are the centers of tangent spheres. By assumption, at least one point is good; call it the origin. We will prove that all neighbors of good points are also good. It follows that all points in the packing are good. To see why, suppose \(x\) is not good with \(|x|\) minimal. Then \(x\) must have a neighbor \(y\) with \(|y|<|x|\), since otherwise a suitable scalar multiple of \(x\) (chosen between \(x\) and the origin to match the minimal distance of the packing) could be included with the neighbors of \(x\) to increase the kissing number in \(\mathbb{R}^{n}\); the reason is that every
neighbor of \(x\) would be on or outside the sphere of radius \(|x|\) and hence at least as far from the new point as \(x\) is. The smaller neighbor \(y\) is good by assumption, which implies that \(x\) is good.

It remains to prove that all neighbors of good points are good. Suppose \(x\) is good and \(y\) is a neighbor of \(x\). We must show that there is a unique way to arrange the neighbors of \(y\) (namely, as points of \(\Lambda_{n}\) ). The positions of the common neighbors of \(x\) and \(y\) are already determined, because \(x\) is good. It would suffice to show that every isometry of \(\mathbb{R}^{n}\) that fixes \(x\) and \(y\) and preserves the set of common neighbors must preserve \(\Lambda_{n}\), because any two possible kissing arrangements about \(y\) are related by such an isometry. (They are related by some isometry fixing \(y\) by the uniqueness of the kissing configuration. Because the symmetry group acts transitively on the neighbors (see Lemma 1.10 in [Leb, p. 25] and Theorem 27 in [CST, p. 288]), we may assume that \(x\) is fixed as well, and it follows that the set of common neighbors is also preserved.) For \(n=8\) we will show that this is true; for \(n=24\) it is false, but we will prove a slightly weaker statement that will still suffice.

Without loss of generality, we can translate the origin so that \(y=0\). When \(n=8\), \(x\) and its 56 common neighbors with 0 span \(E_{8}\), so every orthogonal transformation that preserves \(x\) and the common neighbors clearly preserves \(E_{8}\). That completes the proof by showing that the kissing arrangements about two neighbors can only be in one orientation relative to each other.

When \(n=24, x\) and its 4600 common neighbors with 0 do not span \(\Lambda_{24}\) (their span cannot contain any vector that has an odd inner product with \(x\) ). Instead, they span a sublattice \(L\) of index 2, as is not hard to check using Figure 4.12 in [CS, p. 133] (with \(x=(4,-4,0, \ldots, 0) / \sqrt{8}\) ). This lattice contains all the minimal vectors from \(\Lambda_{24}\) that have even inner product with \(x\), and it contains twice the minimal vectors from \(\Lambda_{24}\) that have inner product ±1 with \(x\).

The dual lattice
\[
L^{*}=\left\{w \in \mathbb{R}^{n}:\langle w, z\rangle \in \mathbb{Z} \text { for all } z \in L\right\}
\]
contains \(L\) (because \(L\) is integral), and considering covolumes shows that \(\left[L^{*}: L\right]=\) 4. The Leech lattice is contained in \(L^{*}\), as is the vector \(x / 2\), and they must generate \(L^{*}\) because they generate a lattice in which \(L\) has index 4 .

Every orthogonal transformation that preserves \(x\) and the set of 4600 common neighbors preserves \(L\) and hence \(L^{*}\). That means the kissing configuration of our packing at 0 must be contained among the vectors of norm 4 in \(L^{*}\), because there exists such an orthogonal transformation that yields the Leech kissing configuration, which is contained in \(L^{*}\). Besides the minimal vectors of \(\Lambda_{24}\), the only other possibilities are the vectors of the form \(\pm(x / 2-z)\) where \(z\) is a minimal vector of \(\Lambda_{24}\) satisfying \(\langle x, z\rangle=1\). (Any vector in \(L^{*}\) but not \(\Lambda_{24}\) must be of the form \(x / 2-w\) with \(w \in \Lambda_{24}\). A short calculation shows that if \(|x / 2-w|^{2}=4\), then either \(w=z\) with \(|z|^{2}=4\) and \(\langle x, z\rangle=1\) or \(w=x-z\) for such a \(z\).)

The kissing configuration must contain all the minimal vectors of \(L\), namely the minimal vectors of \(\Lambda_{24}\) that have even inner product with \(x\), because \(L\) is preserved under the transformation to the Leech kissing configuration. It must then either contain \(\pm z\) for all \(z \in \Lambda_{24}\) with \(|z|^{2}=4\) and \(\langle x, z\rangle=1\), in which case it is simply all the minimal vectors in \(\Lambda_{24}\), or it must contain all the vectors \(\pm(x / 2-z)\) for such \(z\). (If it contains one of the points \(\pm z\), then it contains all of them because any one of them together with \(L\) spans \(\Lambda_{24}\) and hence the orthogonal transformation would be
a symmetry of \(\Lambda_{24}\).) One can check as follows that the second possibility is indeed a valid kissing configuration about 0. If \(r\) denotes reflection in the hyperplane through the origin orthogonal to \(x\), then the map \(z \mapsto-r(z)\) preserves \(L\), maps \(x\) to \(x\), and interchanges the two kissing configurations.

We have shown that there are only two distinct kissing configurations about 0 that both contain \(x\) and the 4600 common neighbors. Fortunately, only the first can occur in the sphere packing. Suppose the kissing configuration about 0 contained \(x / 2-z\) with \(z \in \Lambda_{24},|z|^{2}=4\), and \(\langle x, z\rangle=1\). Because \(x\) is good, its kissing configuration contains the point \(x-z\), which is so close to \(x / 2-z\) that the spheres centered at those points would overlap. That contradiction rules out the second case, so 0 must be good as well, which completes the proof. \(\square\)

Under Conjecture 9.4, let \(h_{s}\) prove a sharp bound for \(f(r)=1 / r^{s}\). It seems likely that, when suitably rescaled, \(h_{s}\) converges as \(s \rightarrow \infty\) to a function that proves a sharp bound in the setting of [CE]. (One can check that this holds for the functions constructed below when \(n=1\).) That would put the mysterious functions from that paper into a broader context and exhibit them as limits of families of functions.

We have not been able to prove Conjecture , but we can prove the one-dimensional analogue. Of course, minimizing potential energy in \(\mathbb{R}^{1}\) is completely trivial, so this result has no interesting geometric consequences. However, it is not obvious that Proposition proves a sharp bound even in this trivial case, so we view its sharpness as an argument in favor of Conjecture 9.4 .

Proposition 9.6. Let \(f:(0, \infty) \rightarrow \mathbb{R}\) be completely monotonic and satisfy \(f(x)=\) \(O\left(|x|^{-1 / 2-\varepsilon}\right)\) for some \(\varepsilon>0\) as \(|x| \rightarrow \infty\). Then there exists a function \(h: \mathbb{R} \rightarrow \mathbb{R}\) such that \(h(x) \leq f\left(x^{2}\right)\) for all \(x \in \mathbb{R} \backslash\{0\}, h\) is the Fourier transform of a continuous function \(\widehat{h}: \mathbb{R} \rightarrow \mathbb{R}\) with support in [-1, 1], \(\widehat{h}(t) \geq 0\) for all \(t \in \mathbb{R}\), and
\[
\widehat{h}(0)-h(0)=\sum_{k \in \mathbb{Z} \backslash\{0\}} f\left(k^{2}\right) .
\]

For notational convenience, define \(\widetilde{f}(x)=f\left(x^{2}\right)\) for \(x \in \mathbb{R} \backslash\{0\}\) (and let \(\widetilde{f}^{\prime}(x)=\) \(2 x f^{\prime}\left(x^{2}\right)\) denote its derivative). Then we can take
\[
\begin{aligned}
h(x)= & \sum_{k \in \mathbb{Z} \backslash\{0\}} \widetilde{f}(k)\left(\frac{\sin \pi(x-k)}{\pi(x-k)}\right)^{2}+\sum_{k \in \mathbb{Z} \backslash\{0\}} \widetilde{f}^{\prime}(k) \frac{(\sin \pi(x-k))^{2}}{\pi^{2}(x-k)} \\
& -2\left(\frac{\sin \pi x}{\pi x}\right)^{2} \sum_{k=1}^{\infty}\left(\widetilde{f}(k)+k \widetilde{f}^{\prime}(k)\right) .
\end{aligned}
\]
(Of course we define \(h(x)\) by continuity when \(x \in \mathbb{Z}\).) By the mean value theorem and the fact that \(f^{\prime}\) is increasing and nonpositive,
\[
\left|\frac{f(x)-f(x / 2)}{x / 2}\right| \geq\left|f^{\prime}(x)\right|,
\]
which implies that \(\left|x f^{\prime}(x)\right|=O\left(|x|^{-1 / 2-\varepsilon}\right)\); thus, the sum of \(k \widetilde{f}^{\prime}(k)\) in the definition of \(h\) converges, because \(\widetilde{f}^{\prime}(k)=2 k f^{\prime}\left(k^{2}\right)\).

We have no reason to think that these functions are the only ones that prove a sharp bound in Proposition for \(n=1\), but they are the only ones we know how to construct. We prove below that they satisfy the properties listed in Proposition 9.6 .

The construction of \(h\) is based on a variant of the Shannon sampling theorem for band-limited functions (see Theorem 9 in for the particular interpolation formula we use). It is natural to search for a function \(h\) such that \(\widehat{h}\) vanishes outside [-1, 1], by analogy with the one-dimensional construction in Section 5 of One can reconstruct such a function from its values and derivatives at the integers, assuming \(h\) is integrable, via
\[
h(x)=\sum_{k \in \mathbb{Z}} h(k)\left(\frac{\sin \pi(x-k)}{\pi(x-k)}\right)^{2}+\sum_{k \in \mathbb{Z}} h^{\prime}(k) \frac{(\sin \pi(x-k))^{2}}{\pi^{2}(x-k)} .
\]
We will not require this general fact, but it is important motivation for the definition of \(h\).

It is easy to check from the definition of \(h\) that \(h(k)=\widetilde{f}(k)\) and \(h^{\prime}(k)=\widetilde{f^{\prime}}(k)\) for \(k \in \mathbb{Z} \backslash\{0\}\). These conditions are necessary if \(h\) is to prove a sharp bound in Proposition 9.3. We also have \(h^{\prime}(0)=0\) (in fact, \(h\) is even). However, the value of \(h(0)\), which is given by
\[
h(0)=-2 \sum_{k=1}^{\infty}\left(\widetilde{f}(k)+k \widetilde{f}^{\prime}(k)\right),
\]
is more mysterious. Setting \(h(0)=\widetilde{f}(0)\) would make no sense, because \(\widetilde{f}(0)=f(0)\), which is frequently undefined. The value we have chosen for \(h(0)\) makes \(h\) have the right properties, but we know no motivation for it that does not rely on some calculation.

Because
\[
\left(\frac{\sin \pi x}{\pi x}\right)^{2}=\int_{-1}^{1}(1-|t|) e^{2 \pi i t x} d t
\]
and
\[
\frac{(\sin \pi x)^{2}}{\pi^{2} x}=\int_{-1}^{1} \frac{\operatorname{sgn} t}{2 \pi i} e^{2 \pi i t x} d t
\]
\(h\) is the Fourier transform of a function \(\widehat{h}\) supported on \([-1,1]\). Because \(h\) is even, \(\widehat{h}\) is also even, so it suffices to compute \(\widehat{h}(t)\) for \(t \in[0,1]\). (Of course the simplification is inessential, but it avoids absolute value signs.) For such \(t\), one finds that
\[
\begin{aligned}
\widehat{h}(t)= & 2(1-t) \sum_{k=1}^{\infty} \widetilde{f}(k) \cos 2 \pi k t-\frac{1}{\pi} \sum_{k=1}^{\infty} \widetilde{f}^{\prime}(k) \sin 2 \pi k t \\
& -2(1-t) \sum_{k=1}^{\infty}\left(\widetilde{f}(k)+k \widetilde{f}^{\prime}(k)\right) .
\end{aligned}
\]
One motivation for the value of \(h(0)\) is that if one formally computes \(\widehat{h}^{\prime}(1)\), one gets the answer 0. However, we do not require this fact and make no attempt to justify it.

To complete the proof of Proposition 9.6, we must prove that \(h(x) \leq f\left(x^{2}\right)\) for all \(x \neq 0\) and \(\widehat{h}(t) \geq 0\) for all \(t\). One potential approach is to reduce to the case of \(f(x)=e^{-c x}\) with \(c>0\) : by Bernstein's theorem (Theorem 12b in [Wid], p. 161]), there exists a weakly increasing function \(\alpha:[0, \infty) \rightarrow \mathbb{R}\) such that for all \(x>0\),
\[
f(x)=\int_{0}^{\infty} e^{-c x} d \alpha(c)
\]

We can thus assume without loss of generality that \(f(x)=e^{-c x}\) with \(c>0\). (There is no contribution from \(c=0\) because if there were, then \(f\) would not decay at infinity.) To see that the inequalities we need are preserved under this reduction, we must check that integration over \(c\) commutes with the sums over \(k\) in the formulas for \(h\) and \(\widehat{h}\). That follows from Fubini's theorem.

We have not fully carried out this approach, but it is likely possible. For the less general case of \(f(x)=e^{-c \sqrt{x}}\), which corresponds to the special case when not only \(f\) but also \(x \mapsto f\left(x^{2}\right)\) is completely monotonic, the inequality \(h(x) \leq f\left(x^{2}\right)\) is very nearly proved in Theorem 8 of [GV], which constructs similar functions to solve a related optimization problem. That paper does not contain precisely the inequality we need, but a simple modification of the techniques used there suffices, and one can furthermore prove that \(\widehat{h}(t) \geq 0\) by computing \(\widehat{h}\) explicitly and manipulating it. This proof suffices for potential functions \(f\) such that \(x \mapsto f\left(x^{2}\right)\) is completely monotonic, but it is somewhat complicated and unilluminating.

Here we check these inequalities (and hence prove Proposition \(\underline{9} .6\) ) via a more conceptual approach, by proving that they follow from the corresponding assertions about codes on \(S^{1}\) by taking limits. Consider \(N\) points on \(S^{1}\), under the completely monotonic potential function \(g\); we will define \(g\) in terms of \(f\) shortly. In the proof of Theorem . we constructed an auxiliary function \(h_{N, g}\) that proved a sharp bound for the \(g\)-potential energy in Proposition 4.1. When \(N\) is odd, one can write it down explicitly as follows. Define \(F(t)=\left(T_{N}(t)-1\right) /(t-1)\), where \(T_{N}\) is the \(N\)-th Chebyshev polynomial, given by \(T_{N}(\cos \theta)=\cos N \theta\). (The roots of \(F\) are the inner products other than 1 in the regular \(N\)-gon.)

Lemma 9.7. When \(N\) is odd,
\[
h_{N, g}(t)=\frac{F(t)}{N^{2}} \sum_{r: F(r)=0} \frac{a_{r}+b_{r}(t-r)}{(t-r)^{2}},
\]
where
\[
a_{r}=2(1-r)^{2}(1+r) g(2-2 r)
\]
and
\[
b_{r}=-4(1-r)^{2}(1+r) g^{\prime}(2-2 r)-2(1-r)(1+2 r) g(2-2 r) .
\]

The sum is over all roots \(r\) of \(F\), each included only once despite the fact that they are double roots. The proof of this formula amounts to verifying that the right side is the Hermite interpolation of \(t \mapsto g(2-2 t)\) to second order at the roots of \(F\), which is a straightforward calculation. (The case of even \(N\) differs slightly because one must treat the single root \(r=-1\) of \(F\) differently. We will assume without loss of generality that \(N\) is odd, but the even case can easily be handled by the same techniques.)

We define \(g\) by
\[
g(x)=f\left(N^{2} x /\left(4 \pi^{2}\right)\right) .
\]
The motivation is that as \(N \rightarrow \infty\),
\[
g(2-2 \cos (2 \pi x / N))=\widetilde{f}((N / \pi) \sin (\pi x / N)) \rightarrow \widetilde{f}(x),
\]
which suggests the following lemma.

Lemma 9.8. For \(g(x)=f\left(N^{2} x /\left(4 \pi^{2}\right)\right)\), we have
\[
\lim _{N \rightarrow \infty} h_{N, g}(\cos (2 \pi x / N))=h(x)
\]
as \(N \rightarrow \infty\) with \(N\) odd.
The same is also true for \(N\) even, but we will not need it. Note that Lemma 9.8 makes no assertion as to the uniformity of the convergence (pointwise convergence will suffice for our purposes).

Proof. At a formal level, it follows from taking limits term by term and using
\[
\lim _{N \rightarrow \infty} \frac{g^{\prime}(2-2 \cos (2 \pi x / N))}{(N /(2 \pi))^{2}}=\frac{\widetilde{f}^{\prime}(x)}{2 x}
\]
and
\[
\lim _{N \rightarrow \infty} \frac{F(\cos (2 \pi x / N))}{N^{2}}=\left(\frac{\sin \pi x}{\pi x}\right)^{2}
\]
that \(h_{N, g}(\cos (2 \pi x / N))\) converges to
\[
\left(\frac{\sin \pi x}{\pi x}\right)^{2} \sum_{k=1}^{\infty}\left(\widetilde{f}(k)\left(\frac{2 k x-k^{2}}{(x-k)^{2}}-\frac{2 k x+k^{2}}{(x+k)^{2}}\right)+\widetilde{f}^{\prime}(k)\left(\frac{k^{2}}{x-k}-\frac{k^{2}}{x+k}\right)\right),
\]
which is equal to \(h(x)\). (The roots of \(F\) are of the form \(\cos (2 \pi k / N)\), which is how the sum over \(r\) becomes a sum over \(k\).) To prove rigorously that
\[
\lim _{N \rightarrow \infty} h_{N, g}(\cos (2 \pi x / N))=h(x),
\]
one must justify taking the limit term by term.
To do so, we will apply the dominated convergence theorem. Set
\[
r=\cos (2 \pi k / N)=1-2 \sin ^{2}(\pi k / N)
\]
for \(0<k<N / 2\), and turn the sum over \(r\) in the formula for \(h_{N, g}(t)\) into a sum over all \(k>0\) by including zero terms for all larger \(k\). Let \(t=1-2 \sin ^{2}(\pi x / N)\). We will prove that the \(k\)-th term in the sum is \(O\left(k^{-1-2 \varepsilon}\right)\) in absolute value, where the implicit constant is independent of \(N\). (Of course this calculation uses \(f(x)=\) \(O\left(|x|^{-1 / 2-\varepsilon}\right)\) and \(f^{\prime}(x)=O\left(|x|^{-3 / 2-\varepsilon}\right)\).) Because
\[
\sum_{k=1}^{\infty} k^{-1-2 \varepsilon}
\]
converges, taking limits term by term is justified by the dominated convergence theorem.

One can calculate that the \(k\)-th term is given by
\[
\frac{a_{r}+b_{r}(t-r)}{(t-r)^{2}}=\frac{2\left(2 s_{k}^{2}-1+3\left(s_{x} / s_{k}\right)^{2}-4 s_{x}^{2}\right)}{\left(1-\left(s_{x} / s_{k}\right)^{2}\right)^{2}} f_{k}-\frac{4 N^{2} s_{k}^{2}\left(1-s_{k}^{2}\right)}{\pi^{2}\left(1-\left(s_{x} / s_{k}\right)^{2}\right)} f_{k}^{\prime},
\]
where to save space we write
\[
\begin{gathered}
s_{x}=\sin (\pi x / N) \\
s_{k}=\sin (\pi k / N) \\
f_{k}=f\left((N / \pi)^{2} \sin ^{2}(\pi k / N)\right),
\end{gathered}
\]
and
\[
f_{k}^{\prime}=f^{\prime}\left((N / \pi)^{2} \sin ^{2}(\pi k / N)\right) .
\]

We always have \(0<k<N / 2\), and for fixed \(x\) we have \(0<x<N / 2\) whenever \(N\) is sufficiently large relative to \(x\). It follows that \(s_{k}\) and \(s_{x}\) are always within fixed constant factors of \(\pi k / N\) and \(\pi x / N\), respectively. If \(k\) is also sufficiently large relative to \(x\), then examining (9.2) and applying \(N^{2} s_{k}^{2}=O\left(k^{2}\right)\) shows that the right side is \(O\left(k^{-1-2 \varepsilon}\right)\) in absolute value, where the implicit constant is independent of \(N\). \(\square\)

The desired inequalities for \(h\) and \(\widehat{h}\) now follow easily. For each \(N\),
\[
h_{N, g}(\cos (2 \pi x / N)) \leq g(2-2 \cos (2 \pi x / N)),
\]
so it follows in the limit as \(N \rightarrow \infty\) that
\[
h(x) \leq \widetilde{f}(x),
\]
as desired. For the other inequality, we apply Bochner's theorem, which says that a continuous function \(h\) on \(\mathbb{R}\) is the Fourier transform of a nonnegative, \(L^{1}\) function (which is of course uniquely determined by \(h\), up to a set of measure 0) if and only if \(h\) is positive definite, in the sense that for all \(x_{1}, \ldots, x_{\ell} \in \mathbb{R}\), the \(\ell \times \ell\) matrix whose \(i, j\) entry is \(h\left(x_{i}-x_{j}\right)\) is positive semidefinite. (See [St, p. 124] or R', p. 303].) That property follows immediately from the corresponding property of \(h_{N, g}\), because the set of positive-semidefinite matrices is closed. This completes the proof of Proposition

\section*{Acknowledgements}

We thank Eiichi Bannai, Charles Doran, Noam Elkies, Gabriele Nebe, Andreas Strömbergsson, Frank Vallentin, and Günter Ziegler for their valuable comments and suggestions on our manuscript.

\section*{Appendix A. Uniqueness of spherical codes}

Uniqueness of the \(N\)-gon is trivial. For the simplex, cross polytope, icosahedron, and 600-cell, uniqueness follows from analyzing the case of equality in the Bőrőczky bound (see [ io], p. 260], or see [ i ] for another proof for the 600-cell). For the \((24,196560,1 / 2),(23,4600,1 / 3),(8,240,1 / 2)\), and \((7,56,1 / 3)\) spherical codes, uniqueness was proved by Bannai and Sloane in [see also Chapter 14 of [CS]). For the \((6,27,1 / 4),(5,16,1 / 5),(22,275,1 / 6),(21,162,1 / 7)\), and \((22,100,1 / 11)\) codes, uniqueness follows from results in the theory of strongly regular graphs. In each case there are only two distinct inner products other than 1, so one can form a graph out of the vertices by making edges correspond to one particular inner product (one obtains one of two complementary graphs, which encode the same information). Using Theorem 7.4 and Lemma 7.3 from [DGS] one proves that these graphs are strongly regular and determines their parameters. In each case there are unique strongly regular graphs with these parameters. For the (6, 27, 1/4) and (5, 16, 1/5) codes, see Theorem 10.6.4 and Lemma 10.9.4 in [GR]; the remaining cases are dealt with in [CGS]. It follows that the Gram matrices of the corresponding point configurations are uniquely determined, so the configurations are determined up to orthogonal transformations.

For the (23, 552, 1/5) code, uniqueness follows from the uniqueness of the regular two-graph on 276 vertices. In any (23, 552, 1/5) code, the linear programming bounds show that only the inner products -1 and ±1/5 occur. Such a code thus gives rise to an arrangement of 276 equiangular lines in \(\mathbb{R}^{23}\), which corresponds
to a regular two-graph on 276 vertices. (See Chapter 11 of \(\left[\mathrm{G} \mathrm{R}^{\mathrm{i}}\right]\) for background on two-graphs and equiangular line arrangements.) Goethals and Seidel proved in GSi that it is unique, which implies the uniqueness of the (23, 552, 1/5) code.

The last remaining case is the (22, 891, 1/4) spherical code. A proof of its uniqueness is implicit in [Cu]] (based on results from [SY]). For an alternative proof using the techniques of Bannai and Sloane, see [CK3].

