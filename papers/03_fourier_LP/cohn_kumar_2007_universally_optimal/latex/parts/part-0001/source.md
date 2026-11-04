\title{
UNIVERSALLY OPTIMAL DISTRIBUTION OF POINTS ON SPHERES
}

\author{
HENRY COHN AND ABHINAV KUMAR
}

\section*{Contents}
1. Introduction ..... 99
2. Background ..... 109
2.1. Hermite interpolation ..... 109
2.2. Positive-definite kernels ..... 111
3. Orthogonal polynomials ..... 114
4. Linear programming bounds ..... 119
5. Choosing auxiliary functions ..... 121
6. Proof of the main theorem ..... 123
7. The 600-cell, ..... 126
7.1. Proof that \(h\) is positive definite ..... 127
7.2. Proof that \(h(t) \leq a(t)\) ..... 128
7.3. Proof of uniqueness ..... 128
8. Other compact two-point homogeneous spaces ..... 129
9. The Euclidean case ..... 135
Acknowledgements ..... 145
Appendix A. Uniqueness of spherical codes ..... 145
References, ..... 146

\section*{1. Introduction}

There are many beautiful and important configurations of points on the surface of a sphere, ranging from familiar examples such as the vertices of an icosahedron to more subtle cases such as the minimal vectors of the \(E_{8}\) or Leech lattices. Yudin, Kolushov, and Andreev have shown in [Y1, KY1, KY2, An1, An2] that certain configurations, including the ones mentioned above, minimize specific sorts of energy. In this paper, we prove that in fact they minimize a far broader class of energies than was previously known; we call this property universal optimality (the precise definition is given below). Our proofs apply to a number of other configurations,

\footnotetext{
Received by the editors November 1, 2004.
2000 Mathematics Subject Classification. Primary 52A40, 52C17; Secondary 41A05.
Key words and phrases. Potential energy minimization, spherical codes, spherical designs, sphere packing.
The second author was supported by a summer internship in the Theory Group at Microsoft Research and a Putnam Fellowship at Harvard University.
}
enumerated in Table below, as well as to energy minimization in other compact two-point homogeneous spaces or Euclidean space.

The setting of this paper is potential energy minimization. If one constrains some identically charged particles to move on the surface of a sphere, how will they arrange themselves? They will eventually spread out so as to locally minimize their electrical potential energy, assuming their kinetic energy dissipates according to a force such as viscosity. We will ignore questions of dynamics and simply focus on the relative positions of the particles once they reach a minimum for potential energy. Furthermore, we will focus on global minima, although particles can indeed become trapped in a local minimum.

This question leads to a fundamental problem in extremal geometry, in which we abstract the key points by working in an arbitrary dimension and replacing the electrical potential with an arbitrary radial potential function. Let \(f:(0,4] \rightarrow\) \([0, \infty)\) be any decreasing, continuous function. Given a finite subset \(\mathcal{C}\) of the unit sphere \(S^{n-1} \subset \mathbb{R}^{n}\), define the potential energy (more precisely, the \(f\)-potential energy) of \(\mathcal{C}\) to be
\[
\sum_{x, y \in \mathcal{C}, x \neq y} f\left(|x-y|^{2}\right) .
\]
Because each pair \(x, y\) is counted in both orders, our potential energy is twice that from physics. We normalize it this way because it makes the formulas prettier. It is also important to note that we view potential functions as functions of squared distance.

For a fixed number \(N>1\), how can one choose \(\mathcal{C}\) with \(|\mathcal{C}|=N\) so as to minimize the potential energy? (To ensure that a minimum exists, when \(\lim _{r \rightarrow 0+} f(r)\) is finite, we must allow degenerations in which points in the configuration coincide.) In most cases the answer is some complicated configuration, but it is remarkable how many important structures minimize potential energy.

In \(\mathbb{R}^{3}\) the electrical potential corresponds to \(f(r)=1 / r^{1 / 2}\), and a natural generalization to \(\mathbb{R}^{n}\) with \(n \geq 3\) is \(f(r)=1 / r^{n / 2-1}\). That is an especially important power law, because \(x \mapsto 1 /|x|^{n-2}\) is a harmonic function on \(\mathbb{R}^{n} \backslash\{0\}\). However, any power law is of interest, as are more general potentials.

Many researchers have studied potential energy minima. One of the most beautiful rigorous approaches is due to Yudin in [Y]. He studied the harmonic power law and used spherical harmonics to give sharp lower bounds for potential energy for \(n+1\) or \(2 n\) points on \(S^{n-1}\) (the optima are the regular simplex and cross polytope). This work was extended by Kolushov and Yudin in [KY1]. For \((n, N)=(8,240)\), they showed that the minimal vectors in the \(E_{8}\) root lattice are the unique global minimum. Andreev applied their techniques in [An2, An1] to show that the Leech lattice minimal vectors are the unique minimum for \((n, N)=(24,196560)\) and the vertices of the regular icosahedron are the unique minimum for \((n, N)=(3,12)\). In the present paper, we extend this approach to much more general potential functions, as well as numerous other point configurations (listed in Table 1,1).

The paper and \(E_{8}\) root system in a closely related maximization problem (maximizing potential energy given an increasing potential function) and raised the question of how generally the techniques could be applied. We will deal with quite general potential functions. Without loss of generality one can assume that the potential function is nonnegative (only distances between 0 and 2 occur on the sphere, and one can
add a constant to ensure nonnegativity over that range). The potential function must be decreasing, which corresponds to a repulsive force, and it is natural to require convexity as well. Our results require a strengthening of these conditions, namely complete monotonicity. Recall that a \(C^{\infty}\) function \(f: I \rightarrow \mathbb{R}\) on an interval \(I\) is completely monotonic if \((-1)^{k} f^{(k)}(x) \geq 0\) for all \(x \in I\) and all \(k \geq 0\) (see [Wid], p. 145]) and strictly completely monotonic if strict inequality always holds in the interior of \(I\). Of course, derivatives at endpoints of intervals denote one-sided derivatives. In this paper, endpoints are irrelevant, because we use half-open intervals closed on the right, and one can show using the mean value theorem that complete monotonicity on the interior implies that it holds also at the right endpoint.

If a completely monotonic function fails to be strictly completely monotonic, then it must be a polynomial: if \(f^{(k)}(x)=0\), then complete monotonicity implies that \(f^{(k)}(y)=0\) for all \(y>x\), in which case \(f^{(k)}\) is identically zero because it is analytic (Theorem 3a in [Wid], p. 146]).

All inverse power laws \(\bar{f} \bar{r}=1 / r^{s}\) with \(s>0\) are strictly completely monotonic on \((0, \infty)\), and they are the most important cases for our purposes. Other examples include \(f(r)=e^{-c r}\) with \(c>0\).

It might seem preferable to use completely monotonic functions of distance, rather than squared distance, but squared distance is in fact more natural than it first appears. It simplifies formulas appearing in later sections of this paper, it fits into the general framework described in Section and it is more general than using distance: it is not hard to prove that if \(r \mapsto f\left(r^{2}\right)\) is completely monotonic on a subinterval ( \(a, b\) ) of ( \(0, \infty\) ), then \(f\) is completely monotonic on ( \(a^{2}, b^{2}\) ), but not vice versa.

We will examine certain special configurations of points on high-dimensional spheres, which were introduced by Levenshtein in [Lev2] (in which he proved that they are optimal spherical codes). We refer to them as the sharp arrangements, because everything fits into place so perfectly that many bounds turn out to be sharp. Each is a spherical code with certain parameters: an \((n, N, t)\) spherical code is a set of \(N\) points on \(S^{n-1}\) such that no two of them have inner product greater than \(t\) (unless they are equal). In other words, all angles between them are at least \(\cos ^{-1} t\). Each sharp configuration is also a spherical \(M\)-design for some \(M\); recall that a spherical \(M\)-design is a finite subset of the sphere such that every polynomial on \(\mathbb{R}^{n}\) of total degree at most \(M\) has the same average over the design as over the entire sphere.
Definition 1.1. A finite subset of the unit sphere \(S^{n-1}\) is a sharp configuration if there are \(m\) inner products between distinct points in it and it is a spherical \((2 m-1)\)-design.

Replacing \(2 m-1\) with \(2 m+1\) in Definition would be impossible, for the following reason. If \(t_{1}, \ldots, t_{m}\) are the inner products that occur between distinct points in a configuration and \(y\) is a point in the configuration, then the polynomial
\[
x \mapsto(1-\langle x, y\rangle) \prod_{i=1}^{m}\left(\langle x, y\rangle-t_{i}\right)^{2}
\]
of degree \(2 m+1\) vanishes on the entire configuration. However, its integral over the sphere does not vanish, because the polynomial is nonnegative on the sphere and not identically zero. Thus, sharp configurations are spherical designs of nearly the

\begin{table}
\captionsetup{labelformat=empty}
\caption{TABLE 1. The known sharp configurations, together with the 600-cell.}
\begin{tabular}[t]{|l|l|l|l|l|}
\hline \(n\) & \(N\) & \(M\) & Inner products & Name \\
\hline 2 & \(N\) & \(N-1\) & \(\cos (2 \pi j / N)(1 \leq j \leq N / 2)\) & \(N\)-gon \\
\hline \(n\) & \(N \leq n\) & 1 & \(-1 /(N-1)\) & simplex \\
\hline \(n\) & \(n+1\) & 2 & \(-1 / n\) & simplex \\
\hline \(n\) & \(2 n\) & 3 & -1,0 & cross polytope \\
\hline 3 & 12 & 5 & \(-1, \pm 1 / \sqrt{5}\) & icosahedron \\
\hline 4 & 120 & 11 & \(-1, \pm 1 / 2,0,( \pm 1 \pm \sqrt{5}) / 4\) & 600-cell \\
\hline 8 & 240 & 7 & -1, ±1/2, 0 & \(E_{8}\) roots \\
\hline 7 & 56 & 5 & -1, ±1/3 & kissing \\
\hline 6 & 27 & 4 & -1/2, 1/4 & kissing/Schläfli \\
\hline 5 & 16 & 3 & -3/5, 1/5 & kissing \\
\hline 24 & 196560 & 11 & \(-1, \pm 1 / 2, \pm 1 / 4,0\) & Leech lattice \\
\hline 23 & 4600 & 7 & -1, ±1/3, 0 & kissing \\
\hline 22 & 891 & 5 & -1/2, -1/8, 1/4 & kissing \\
\hline 23 & 552 & 5 & -1, ±1/5 & equiangular lines \\
\hline 22 & 275 & 4 & -1/4, 1/6 & kissing \\
\hline 21 & 162 & 3 & -2/7, 1/7 & kissing \\
\hline 22 & 100 & 3 & -4/11, 1/11 & Higman-Sims \\
\hline \(q \frac{q^{3}+1}{q+1}\) & \((q+1)\left(q^{3}+1\right)\) & 3 & \(-1 / q, 1 / q^{2}\) & \multirow{2}{*}{isotropic subspaces ( \(q\) a prime power)} \\
\hline & \multicolumn{3}{|c|}{(4 if \(q=2\) )} & \\
\hline
\end{tabular}
\end{table}
greatest possible strength given the number of distances occurring in them. (Some but not all sharp configurations are actually \(2 m\)-designs.)

All sharp arrangements that we know of are listed in Table T, together with the 600-cell (which is not sharp, but to which our techniques nevertheless apply). The columns list the dimension \(n\) of the ambient Euclidean space, the number \(N\) of points, the largest \(M\) such that the code is a spherical \(M\)-design, the inner products other than 1 that occur between points in the code, and the name of the code, if any. If \(t\) denotes the largest inner product, then each of these codes is the unique \((n, N, t)\) spherical code, except for some of those listed on the last line of the table (the isotropic subspace codes). See Appendix for details about uniqueness.

The first six configurations listed in Table I' are the vertices of certain full-dimensional regular polytopes (specifically, those regular polytopes whose faces are simplices), together with lower-dimensional simplices. The next seven cases are derived from the \(E_{8}\) root lattice in \(\mathbb{R}^{8}\) and the Leech lattice in \(\mathbb{R}^{24}\). The 240-point and 196560-point configurations are the minimal (nonzero) vectors in those lattices. In sphere packing terms, they are the kissing configurations, the points of tangency in the corresponding sphere packings. Each arrangement with the label "kissing" is the kissing configuration of the arrangement above it: each configuration yields a sphere packing in spherical geometry by centering congruent spherical caps at the points, with radius as large as possible without making their interiors overlap. The points of tangency on a given cap form a spherical code in a space of one fewer dimension. In general different spheres in a packing can have different kissing configurations, but that does not occur here because each
configuration's automorphism group acts transitively on it. (See Chapter 14 of CS for the details of these configurations.) Some of the kissing configurations are of independent interest. For example, the 27 points on \(S^{5}\) form the Schläfli arrangement, which is connected as follows with the classical configuration of 27 lines on a cubic surface. Let \(X\) be a smooth cubic surface in \(\mathbb{C P}^{3}\). Its divisor class group \(\operatorname{Pic}(X)\) is a free abelian group of rank 7, equipped with a bilinear form of signature \((1,6)\) given by taking intersection numbers (see Proposition 4.8 in p. 401]). The class \(h\) of a hyperplane section has self-intersection number \(h^{2}=3\), so its orthogonal complement \(h^{\perp}\) is negative definite. Thus, after changing the sign of the metric, \(h^{\perp} \otimes_{\mathbb{Z}} \mathbb{R}\) is naturally a Euclidean space. Orthogonally projecting the divisor classes of the 27 lines on \(X\) from \(\operatorname{Pic}(X) \otimes_{\mathbb{Z}} \mathbb{R}\) to \(h^{\perp} \otimes_{\mathbb{Z}} \mathbb{R}\) yields 27 points on a sphere, which form the Schläfli configuration (up to scaling). The sharp configurations with 240, 56, or 16 points have similar interpretations via exceptional curves on del Pezzo surfaces; see Corollary 25.1.1 and Theorem 26.2 in [Man] for details.

The sharp configuration of 552 points in \(\mathbb{R}^{23}\) comes from an equiangular arrangement of 276 lines in \(\mathbb{R}^{23}\) described by the unique regular two-graph on 276 vertices; see Chapter 11 of [GR]. It can be derived from the Leech lattice \(\Lambda_{24}\) as follows. Choose any \(w \in \Lambda_{24}\) with \(|w|^{2}=6\). Then the 552 points are the vectors \(v \in \Lambda_{24}\) satisfying \(|v|^{2}=|w-v|^{2}=4\). These points all lie on a hyperplane, but it does not pass through the origin, so subtract \(w / 2\) from each vector to obtain points on a sphere centered at the origin.

The Higman-Sims configuration of 100 points in \(\mathbb{R}^{22}\) can be constructed similarly, following [Wil]. Choose \(w_{1}\) and \(w_{2}\) in \(\Lambda_{24}\) satisfying \(\left|w_{1}\right|^{2}=\left|w_{2}\right|^{2}=6\) and \(\left|w_{1}-w_{2}\right|^{2}=4\). Then there are 100 points \(v \in \Lambda_{24}\) satisfying \(|v|^{2}=\left|w_{1}-v\right|^{2}=\) \(\left|w_{2}-v\right|^{2}=4\), and they form the Higman-Sims configuration (on an affine subspace as above).

One might imitate the last two constructions by using the \(E_{8}\) lattice instead of the Leech lattice and replacing the norms 6 and 4 with the smallest two norms in \(E_{8}\), namely 4 and 2 . That works, but it merely yields the cross polytope in \(\mathbb{R}^{7}\) and the simplex in \(\mathbb{R}^{6}\).

The last line of the table describes a remarkable family of sharp configurations from \(\left[\overline{\mathrm{C}} \overline{\mathrm{G}} \mathrm{S}_{\mathrm{I}}\right]\). They are the only known sharp configurations not derived from regular polytopes, the \(E_{8}\) lattice, or the Leech lattice. The parameter \(q\) must be a prime power. When \(q=2\), this arrangement is the Schläfli configuration (and it is a spherical 4-design), but for \(q>2\) it is different from all the other entries in the table. Points in the configuration correspond to totally isotropic 2-dimensional subspaces of a 4-dimensional Hermitian space over \(\mathbb{F}_{q^{2}}\), with the distances between points determined by the dimensions of the intersections of the corresponding subspaces (inner product \(-1 / q\) corresponds to intersection dimension 1). This construction generalizes to higher-dimensional Hermitian spaces, but the 891-point configuration in \(\mathbb{R}^{22}\) appears to be the only other sharp configuration that can be obtained in this way, from totally isotropic 3-dimensional subspaces of a 6-dimensional Hermitian space over \(\mathbb{F}_{4}\).

Antipodal sharp configurations are the same as antipodal tight spherical designs, by Theorem 6.8 in [DGS]. Much progress has been made towards classifying such designs; see antipodal sharp configurations in at most 103 dimensions.

Table coincides with the list of known cases in which the linear programming bounds for spherical codes are sharp; the list comes from [Lev3, p. 621], except for the 600-cell, which was dealt with in [An3] and [El]. We conjecture that our techniques apply to a configuration if and only if the linear programming bounds for spherical codes prove a sharp bound for it.

In our main theorem, we prove that sharp arrangements and also the 600-cell are global potential energy minima for every completely monotonic potential function:

Theorem 1.2. Let \(f:(0,4] \rightarrow \mathbb{R}\) be completely monotonic, and let \(\mathcal{C} \subset S^{n-1}\) be a sharp arrangement or the vertices of a regular 600 -cell. If \(\mathcal{C}^{\prime} \subset S^{n-1}\) is any subset satisfying \(\left|\mathcal{C}^{\prime}\right|=|\mathcal{C}|\), then
\[
\sum_{x, y \in \mathcal{C}^{\prime}, x \neq y} f\left(|x-y|^{2}\right) \geq \sum_{x, y \in \mathcal{C}, x \neq y} f\left(|x-y|^{2}\right) .
\]
If \(f\) is strictly completely monotonic, then equality in (1.1) implies that \(\mathcal{C}^{\prime}\) is also a sharp configuration or the vertices of a 600-cell (whichever \(\mathcal{C}\) is) and the same distances occur in \(\mathcal{C}\) and \(\mathcal{C}^{\prime}\). In that case, if \(\mathcal{C}\) is listed in Table but not on the last line, then \(\mathcal{C}^{\prime}=A \mathcal{C}\) for some \(A \in O(n)\) (i.e., \(\mathcal{C}^{\prime}\) and \(\mathcal{C}\) are isometric).

Uniqueness does not necessarily hold if the hypothesis that \(f\) must be strictly completely monotonic is removed (consider a constant potential function). Furthermore, the configurations from the last line in Table are not always unique. The construction in [CGS] builds such a configuration given any generalized quadrangle with parameters \(\left(q, q^{2}\right)\). For \(q \leq 3\) such quadrangles are unique (see Section 9 in [CGS]), as are the spherical codes derived from them, but for larger \(q\) that is not always true. Whenever distinct generalized quadrangles exist, the construction yields distinct spherical codes. In particular, as explained in [CGS], one can construct such quadrangles from ovoids in \(\mathbb{F}_{q} \mathbb{P}^{3}\). When \(q=2^{k}\) with \(k\) odd and \(k>1\), there are at least two distinct ovoids, namely the elliptic quadric ovoid and the Suzuki-Tits ovoid (see [T]). They yield distinct generalized quadrangles and thus distinct universally optimal spherical codes.

To illustrate the techniques used to prove Theorem 1.2, in this section we will prove the simplest possible case, namely when \(|\mathcal{C}| \leq n+1\) (in which case \(\mathcal{C}\) is a simplex). The full proof is in Section \({ }^{\mathbf{6}}\).

Proof of special case. Let \(N=|\mathcal{C}|\), and suppose \(N \leq n+1\). Then \(\mathcal{C}\) is a regular simplex with inner product \(-1 /(N-1)\) between distinct points, so the squared Euclidean distance between distinct points is \(2+2 /(N-1)\) (because \(|x-y|^{2}=\) \(2-2\langle x, y\rangle\) when \(|x|^{2}=|y|^{2}=1\) ). For this special case, we only require \(f\) to be decreasing and convex, rather than completely monotonic.

Let
\[
h(x)=f(2+2 /(N-1))+f^{\prime}(2+2 /(N-1))(x-(2+2 /(N-1))),
\]
so \(h\) is the tangent line to \(f\) at \(2+2 /(N-1)\). Because \(f\) is convex, \(f(x) \geq h(x)\) for all \(x \in(0,4]\), and if \(f\) is strictly convex, then equality holds if and only if \(x=2+2 /(N-1)\).

Suppose \(\mathcal{C}^{\prime}\) is any subset of \(S^{n-1}\) with \(\left|\mathcal{C}^{\prime}\right|=N\). Then
\[
\sum_{x, y \in \mathcal{C}^{\prime}, x \neq y} f\left(|x-y|^{2}\right) \geq \sum_{x, y \in \mathcal{C}^{\prime}, x \neq y} h\left(|x-y|^{2}\right),
\]
and the right side equals
\[
\begin{array}{r}
N(N-1) f(2+2 /(N-1)) \\
-(2+2 /(N-1)) N(N-1) f^{\prime}(2+2 /(N-1)) \\
+f^{\prime}(2+2 /(N-1)) \sum_{x, y \in \mathcal{C}^{\prime}}|x-y|^{2} .
\end{array}
\]
We have
\[
\begin{aligned}
\sum_{x, y \in \mathcal{C}^{\prime}}|x-y|^{2} & =\sum_{x, y \in \mathcal{C}^{\prime}}(2-2\langle x, y\rangle) \\
& =2 N^{2}-2\left|\sum_{x \in \mathcal{C}^{\prime}} x\right|^{2} \\
& \leq 2 N^{2} .
\end{aligned}
\]
Because \(f^{\prime}(2+2 /(N-1)) \leq 0\), we find that the potential energy of \(\mathcal{C}^{\prime}\) is at least
\[
\begin{array}{r}
N(N-1) f(2+2 /(N-1)) \\
-(2+2 /(N-1)) N(N-1) f^{\prime}(2+2 /(N-1)) \\
+2 N^{2} f^{\prime}(2+2 /(N-1)),
\end{array}
\]
which equals
\[
N(N-1) f(2+2 /(N-1)) .
\]

That is the potential energy of \(\mathcal{C}\), so we have proved that
\[
\sum_{x, y \in \mathcal{C}^{\prime}, x \neq y} f\left(|x-y|^{2}\right) \geq \sum_{x, y \in \mathcal{C}, x \neq y} f\left(|x-y|^{2}\right) .
\]
When \(f\) is strictly convex, equality holds only if \(|x-y|^{2}=2+2 /(N-1)\) for all \(x, y \in \mathcal{C}^{\prime}\) with \(x \neq y\), in which case \(\mathcal{C}^{\prime}\) is a regular simplex. \(\square\)

We use the term universal optimality to describe the conclusion of Theorem 1.2
Definition 1.3. A finite subset \(\mathcal{C} \subset S^{n-1}\) is universally optimal if it (weakly) minimizes potential energy among all configurations of \(|\mathcal{C}|\) points on \(S^{n-1}\) for each completely monotonic potential function.

As the name suggests, every universally optimal spherical code is indeed an optimal spherical code, in the sense of maximizing the minimal distance between points. For the potential function \(f(r)=1 / r^{s}\), the leading term in the large- \(s\) asymptotics of the potential energy comes from the minimal distance. If there were a spherical code with the same number of points but a larger minimal distance, then it would have lower potential energy when \(s\) is sufficiently large.

As we mentioned above, the optimality of sharp configurations as spherical codes is not new. Levenshtein proved in [Lev2] that every sharp configuration is a maximal spherical code, by using linear programming bounds. For the \(E_{8}\) and Leech minimal vectors, this amounts to the solution of the kissing problem by Levenshtein and independently by Odlyzko and Sloane in [Lev1, OS]; see [Lev3] for an overview of the other cases, except for the 600-cell, for which optimality follows from the bound in [Bo] (see also [An3] and [El] for a solution using linear programming bounds). Our theorem can thus be viewed as a continuum of optimality results connecting the kissing problem and Levenshtein's theorem to the results of [KY1] and [An2].

Certain other known optimality results can also be derived. For example, [KY1] and [An2] prove that the \(E_{8}\) and Leech minimal vectors maximize the sum of the distances between pairs of points. That is the case \(f(r)=2-r^{1 / 2}\) in Theorem Similarly, taking \(f(r)=\log (4 / r)\) shows that sharp configurations maximize the product of the distances between pairs of distinct points.

When testing whether a configuration is universally optimal, it is helpful to be able to restrict to a smaller class of potential functions. Theorem 9b in [Wid], p. 154] implies that on each compact subinterval of (0, 4], every completely monotonic function on (0, 4] can be approximated uniformly by nonnegative linear combinations of the functions \(r \mapsto(4-r)^{k}\) with \(k \in\{0,1,2, \ldots\}\). For example,
\[
\frac{1}{r^{s}}=\sum_{k \geq 0}\binom{s+k-1}{k} \frac{(4-r)^{k}}{4^{k+s}} .
\]
Thus, a configuration is universally optimal if and only if it is optimal for each of the potential functions \(f(r)=(4-r)^{k}\).

The conclusion of optimality under all completely monotonic potential functions is quite strong, and computer experiments suggest that it is rarely true in other cases. For example, it provably fails in the case of five points on \(S^{2}\). Schütte and van der Waerden proved in \({ } \mathrm{Sch}\) that the minimal angle in such a code cannot be greater than \(\pi / 2\). Their analysis shows that all optimal codes consist of a pair of antipodal points with three points on the orthogonal plane. Among such codes, the only one that could be universally optimal is the one in which the three points form an equilateral triangle. However, when \(f(r)=(4-r)^{7}\), there is a configuration with lower energy: take a single point together with four points equidistant from it and forming a square in the opposite hemisphere (the size of the square is chosen so as to minimize energy). Thus, the only candidate for a five-point universal optimum is not universally optimal. Furthermore, it is not even a local minimum for energy when \(f(r)=(4-r)^{k}\) with \(k\) sufficiently large or \(f(r)=1 / r^{s}\) with \(s\) sufficiently large.

Leech proved a far stronger theorem in [Lee]. He classified the configurations on \(S^{2}\) that are in equilibrium under all force laws, which is a necessary but not sufficient condition for universal optimality. His theorem implies that there are no universal optima in \(\mathbb{R}^{3}\) beyond those in Table by ruling out all cases except for five points (see [Lee, p. 89]). We conjecture that for each \(n \geq 3\) there are only finitely many universal optima in \(\mathbb{R}^{n}\), but we cannot prove it even for \(n=4\).

We do not know of any other spherical codes that could be added to Table , but some may well exist. One surprising case in which universal optimality fails is the vertices of the regular 24 -cell on \(S^{3}\) (equivalently, the \(D_{4}\) root system). It is not a sharp configuration, because it has four inner products besides 1 while it is only a spherical 5-design, but one might still hope that it would be universally optimal. It appears to be optimal for many inverse power law potentials, but even this weaker conclusion is surprisingly subtle: for example, when one simulates 24 randomly chosen points on \(S^{3}\) under the potential function \(f(r)=1 / r\), more than 90\% of the time one reaches a local optimum with potential energy \(334.096 \ldots\) (an algebraic number of degree 20), which is only slightly worse than the potential energy 334 of the 24-cell. In other words, there is a suboptimal arrangement with a much larger basin of attraction. This arrangement belongs to an explicit one-parameter family of configurations analyzed in \({ }^{\mathrm{CCCEK}}\). In that paper, some of them were shown
to improve on the 24-cell for certain completely monotonic potential functions, including \(f(r)=(4-r)^{k}\) with \(8 \leq k \leq 13\) and \(f(r)=e^{-3 r}\). The 24-cell is therefore not universally optimal.

The remaining regular polytopes (the cubes in \(\mathbb{R}^{n}\) for \(n \geq 3\), the dodecahedron in \(\mathbb{R}^{3}\), and the 120 -cell in \(\mathbb{R}^{4}\) ) are also not universally optimal, for a less interesting reason: they are not even optimal spherical codes. Antiprisms improve on cubes, and is universally optimal if and only if all its faces are simplices.

One might also wonder about the (4, 10, 1/6) code that is the kissing configuration of the universally optimal (5, 16, 1/5) code. It consists of the midpoints of the edges of a regular simplex. This code is not universally optimal, because for the potential functions \(f(r)=(4-r)^{k}\) with \(3 \leq k \leq 6\), arranging two regular pentagons on orthogonal planes yields lower potential energy. For \(k \leq 2\) their potential energies agree; for \(k \geq 7\), the (4, 10, 1/6) code is superior to the two pentagons, but we do not know whether it is optimal in these cases. Note that the kissing configuration of this (4, 10, 1/6) code is a (3, 6, 1/7) code that is not even optimal, let alone universally optimal.

The \((4,10,1 / 6)\) code described above is a spherical 2-design in which only two inner products occur between distinct points. It follows that replacing the bound \(2 m-1\) with \(2 m-2\) in Definition

Probably the (21, 336, 1/5) kissing configuration of the (22, 891, 1/4) code is not universally optimal, but in this case we do not know a better configuration. We also do not know whether universal optimality holds for the (20, 105, 1/8) kissing configuration of the (21, 162, 1/7) code or the (21, 77, 1/12) kissing configuration of the (22, 100, 1/11) code. These configurations are not sharp, so Theorem 1.2 does not apply.

We do not know whether there exist universally optimal spherical codes whose universal optimality cannot be proved by our methods. It seems likely that such codes exist, but we have no candidates to propose.

Another important question not addressed by our methods is whether there are other local minima for potential energy in the cases listed in Table. In certain special cases the existence of other minima is trivial; for example, for \(f(r)=4-r\), a configuration minimizes potential energy if and only if its centroid is the origin, so there is a positive-dimensional space of global minima (when \(N>3\) ). In general, that is true for \(f(r)=(4-r)^{k}\) if \(k\) is small relative to the number of points in the configuration. (It was proved in [ST] that spherical \(k\)-designs exist on \(S^{n-1}\) for all sufficiently large numbers of points. Spherical \(k\)-designs automatically minimize energy for \(f(r)=(4-r)^{k}\), and because the set of such designs is closed under rotation and taking unions they exist in positive-dimensional families once the number of points is large enough.) For sufficiently large \(k\) or for inverse power laws, the set of local minima appears to be finite, but sometimes there are several. When the number of points is large, there can be vast numbers of local minima. For example, experiments suggest that for 120 points on \(S^{3}\) under the harmonic power law potential, there are more than five thousand distinct local minima, and perhaps far more than that.

It is natural to ask whether the requirement of complete monotonicity could be weakened. For example, regular simplices are optimal for all decreasing, convex potential functions, although not for all decreasing potential functions. That does
not always hold. Specifically, the icosahedron is not even a local minimum for the decreasing, convex potential function \(f(r)=r^{3}-48 r+128\), but rather a saddle point. One can show using Proposition 4.1 that the global minimum for twelve points in \(\mathbb{R}^{3}\) is obtained degenerately by letting them coincide in triples at the vertices of a tetrahedron. More generally, repeating the vertices of a regular simplex in \(\mathbb{R}^{n}\) is optimal whenever the number of points is a multiple of \(n+1\). This potential function therefore behaves quite differently from completely monotonic potential functions.

The potential function \(f(r)=r^{3}-48 r+128\) from the previous paragraph is convex, but \(r \mapsto f\left(r^{2}\right)\) is not (so the potential energy is not convex as a function of distance, as opposed to distance squared). At the cost of slightly greater complexity one can obtain that stronger property: if \(f(r)=r^{7}-7 \cdot 2^{14} \cdot \sqrt{r}+13 \cdot 2^{14}\), then \(r \mapsto f\left(r^{2}\right)\) is decreasing and convex, as is \(f\), but the icosahedron is not a local minimum for potential energy.

Although it is not enough to assume that the potential function is decreasing and convex, in each case only finitely many derivative conditions are needed. For each sharp configuration, our methods produce an explicit bound \(K\) such that optimality holds for a potential function \(f \in C^{K}((0,4])\) whenever \((-1)^{k} f^{(k)}(r) \geq 0\) for all \(r \in(0,4]\) and \(k \leq K\). We will not discuss this issue further, but it is worth recording the result: for a sharp configuration with \(m\) inner products between distinct points, we can take \(K=2 m\); furthermore, if \((-1)^{k} f^{(k)}(r)>0\) for all \(r \in(0,4)\) and \(k \leq 2 m\), then every configuration of the same size and dimension with this potential energy is sharp (and the same distances occur between points in it as in the original configuration). For antipodal configurations a more refined construction can be used to reduce both of these bounds by 1 , but it is implausible that they could be substantially reduced using our methods.

We conclude the introduction with one negative result in arbitrary dimensions, namely that there are no universal optima in between the simplex and cross polytope:

Proposition 1.4. If \(n+1<N<2 n\), then there is no \(N\)-point universally optimal configuration on \(S^{n-1}\).

Proof. An optimal code of this size has the following structure (see, for example, Theorem 6.2.1 in [BöJr] and the remark following it). There are \(N-n\) pairwise orthogonal subspaces of \(\mathbb{R}^{n}\) whose span is \(\mathbb{R}^{n}\), each containing \(d+1\) points of the code if its dimension is \(d\). If the code is universally optimal, then each of these subspaces must contain a regular simplex: because of orthogonality, distances between points in different subspaces are constant, so within each subspace we must have a universally optimal code. For the same reason, every union of some of the component simplices must be universally optimal as well. Thus, without loss of generality we can assume that \(N=n+2\). We can also assume that \(n \geq 4\) because the case of \(n=3\) and \(N=5\) was dealt with earlier in this section.

Suppose the two regular simplices have \(i+1\) and \(n-i+1\) points. For the potential function \(f(r)=(4-r)^{k}\), the energy of the configuration equals
\[
i(i+1)\left(2-\frac{2}{i}\right)^{k}+(n-i)(n-i+1)\left(2-\frac{2}{n-i}\right)^{k}+(i+1)(n-i+1) 2^{k+1} .
\]
For \(k=2\) that equals \(4 n(n+1)-4 n /(i(n-i))\), from which it follows that the potential energy is minimized exactly when \(i=\lfloor n / 2\rfloor\) or \(i=\lceil n / 2\rceil\). As \(k \rightarrow \infty\),
the energy is asymptotic to \((i+1)(n-i+1) 2^{k+1}\), which is minimized exactly when \(i=1\) or \(i=n-1\) (and hence not at \(i=\lfloor n / 2\rfloor\) or \(i=\lceil n / 2\rceil\), because \(n \geq 4\) ). Thus, universal optimality fails, as asserted. \(\square\)

\section*{2. Background}

In this section we briefly review the tools required for the proof of Theorem
2.1. Hermite interpolation. Recall that Hermite interpolation is a generalization of Lagrange interpolation in which one computes a polynomial that matches not only the values but also some derivatives of a function at some specified points. More precisely, suppose we are given \(f \in C^{\infty}([a, b])\), distinct points \(t_{1}, \ldots, t_{m} \in\) \([a, b]\), and positive integers \(k_{1}, \ldots, k_{m}\). We wish to find a polynomial of degree less than \(D=k_{1}+k_{2}+\cdots+k_{m}\) such that for \(1 \leq i \leq m\) and \(0 \leq k<k_{i}\),
\[
p^{(k)}\left(t_{i}\right)=f^{(k)}\left(t_{i}\right) .
\]
In other words, \(p\) and \(f\) agree to order \(k_{i}\) at \(t_{i}\). A unique such polynomial always exists, because the linear map that takes a polynomial \(p\) of degree less than \(D\) to
\[
\left(p\left(t_{1}\right), p^{\prime}\left(t_{1}\right), \ldots, p^{\left(k_{1}-1\right)}\left(t_{1}\right), p\left(t_{2}\right), p^{\prime}\left(t_{2}\right), \ldots, p^{\left(k_{m}-1\right)}\left(t_{m}\right)\right)
\]
is injective (and hence surjective as well).
One fundamental fact about Hermite interpolation is the following remainder formula (see Theorem 3.5.1 in [D, p. 68]):

Lemma 2.1. Under the hypotheses above, for each \(t \in[a, b]\) there exists \(\xi \in(a, b)\) such that \(\min \left(t, t_{1}, \ldots, t_{m}\right)<\xi<\max \left(t, t_{1}, \ldots, t_{m}\right)\) and
\[
f(t)-p(t)=\frac{f^{(D)}(\xi)}{D!}\left(t-t_{1}\right)^{k_{1}} \ldots\left(t-t_{m}\right)^{k_{m}} .
\]

Because the standard proof is short, we reproduce it here for the convenience of the reader:

Proof. Let
\[
g(t)=\frac{f(t)-p(t)}{\left(t-t_{1}\right)^{k_{1}} \ldots\left(t-t_{m}\right)^{k_{m}}} .
\]
For fixed \(t \in[a, b] \backslash\left\{t_{1}, \ldots, t_{m}\right\}\) (the lemma is trivial for \(t \in\left\{t_{1}, \ldots, t_{m}\right\}\) ), consider the function
\[
s \mapsto f(s)-p(s)-g(t)\left(s-t_{1}\right)^{k_{1}} \ldots\left(s-t_{m}\right)^{k_{m}} .
\]
By construction, for each \(i\) it vanishes at \(t_{i}\) to order \(k_{i}\), and it also vanishes at \(t\), so it has \(D+1\) roots in the interval
\[
\left[\min \left(t, t_{1}, \ldots, t_{m}\right), \max \left(t, t_{1}, \ldots, t_{m}\right)\right] .
\]
By iterated use of Rolle's theorem, there exists \(\xi\) in the interior of this interval at which the \(D\)-th derivative vanishes. At that point,
\[
f^{(D)}(\xi)-g(t) D!=0,
\]
which gives the desired formula for \(g(t)\). \(\square\)

This formula will play a fundamental role later in the paper, but we will also need a stronger result. Recall that a function is absolutely monotonic on an interval if it is \(C^{\infty}\) and it and all its derivatives are nonnegative on that interval (see [Wid], p. 144]). Unfortunately, the terms "completely monotonic" and "absolutely monotonic" are easy to confuse, but they are standard terms. As a mnemonic, associate "absolutely monotonic" with "absolute value" to remember which one has no signs. We call a function strictly absolutely monotonic on an interval if it and all its derivatives are nonnegative on the interval and strictly positive on its interior.

Proposition 2.2. Under the hypotheses above, suppose further that \(f\) is absolutely monotonic on \((a, b)\). Then
\[
\frac{f(t)-p(t)}{\left(t-t_{1}\right)^{k_{1}} \ldots\left(t-t_{m}\right)^{k_{m}}}
\]
is also absolutely monotonic on \((a, b)\). If \(f\) is strictly absolutely monotonic, then
\[
\frac{f(t)-p(t)}{\left(t-t_{1}\right)^{k_{1}} \ldots\left(t-t_{m}\right)^{k_{m}}}
\]
is as well.
Of course, when we write quotients such as this one, we define them by continuity when \(t=t_{i}\) for some \(i\) so that they become \(C^{\infty}\) functions. It seems plausible that Proposition is known, but we do not know where to find it in the literature. The hypothesis that \(t_{1}, \ldots, t_{m}\) lie in the interval \([a, b]\) is crucial (it is part of the setup above, but it is worth reiterating it here).

Before proving Proposition it is convenient to introduce systematic notation for Hermite interpolations. Given a polynomial \(g\) with \(\operatorname{deg}(g) \geq 1\), let \(H(f, g)\) denote the polynomial of degree less than \(\operatorname{deg}(g)\) that agrees with \(f\) at each root of \(g\) to the order of that root. (If \(f\) is a polynomial, then \(H(f, g)\) is its remainder modulo \(g\) in polynomial division.) In other words, if \(g(t)\) vanishes to order \(k\) at \(t=s\), then
\[
f(t)-H(f, g)(t)=O\left((t-s)^{k}\right)
\]
as \(t \rightarrow s\). It follows that the function \(Q(f, g)\) defined by
\[
Q(f, g)(t)=\frac{f(t)-H(f, g)(t)}{g(t)}
\]
extends to a \(C^{\infty}\) function at the roots of \(g\). Proposition is the assertion that if \(g(t)=\left(t-t_{1}\right)^{k_{1}} \ldots\left(t-t_{m}\right)^{k_{m}}\), then \(Q(f, g)\) is absolutely monotonic.

Proof. The proof rests on two key properties. The first is that
\[
Q\left(f, g_{1} g_{2}\right)=Q\left(Q\left(f, g_{1}\right), g_{2}\right),
\]
which follows from the uniqueness of the Hermite interpolation:
\[
Q\left(Q\left(f, g_{1}\right), g_{2}\right)=\frac{f-H\left(f, g_{1}\right)-g_{1} H\left(Q\left(f, g_{1}\right), g_{2}\right)}{g_{1} g_{2}},
\]
but \(H\left(f, g_{1} g_{2}\right)\) is the unique polynomial of degree less than \(\operatorname{deg}\left(g_{1}\right)+\operatorname{deg}\left(g_{2}\right)\) such that \(\left(f-H\left(f, g_{1} g_{2}\right)\right) /\left(g_{1} g_{2}\right)\) extends to a \(C^{\infty}\) function everywhere. Thus, \(H\left(f, g_{1} g_{2}\right)=H\left(f, g_{1}\right)+g_{1} H\left(Q\left(f, g_{1}\right), g_{2}\right)\) and \(Q\left(f, g_{1} g_{2}\right)=Q\left(Q\left(f, g_{1}\right), g_{2}\right)\).

The second property is that if \(g_{0}(t)=\left(t-s_{0}\right)^{n}\), then
\[
Q\left(f, g_{0}\right)\left(s_{0}\right)=\frac{f^{(n)}\left(s_{0}\right)}{n!} .
\]

This follows immediately from the Taylor expansion.
We must show that for \(n \geq 0\) and \(t \in(a, b)\),
\[
Q(f, g)^{(n)}(t) \geq 0 .
\]
When \(n=0\), that follows from Lemma (depending on \(t\) ) such that
\[
Q(f, g)(t)=\frac{f^{(\operatorname{deg}(g))}(\xi)}{\operatorname{deg}(g)!} \geq 0 .
\]
For larger \(n\), given \(s_{0} \in(a, b)\), define \(g_{0}(t)=\left(t-s_{0}\right)^{n}\). Then
\[
\frac{Q(f, g)^{(n)}\left(s_{0}\right)}{n!}=Q\left(Q(f, g), g_{0}\right)\left(s_{0}\right)=Q\left(f, g g_{0}\right)\left(s_{0}\right) \geq 0 .
\]
This completes the proof when \(f\) is absolutely monotonic. The case of strictly absolutely monotonic functions works exactly the same way. \(\square\)

It follows immediately from continuity that the statement of Proposition 2.2 also holds when the open interval \((a, b)\) is replaced with a half-open or closed interval.
2.2. Positive-definite kernels. A continuous function \(K: S^{n-1} \times S^{n-1} \rightarrow \mathbb{R}\) is a positive-definite kernel if for all \(k\) and all \(x_{1}, \ldots, x_{k} \in S^{n-1}\), the \(k \times k\) matrix whose \(i, j\) entry is \(K\left(x_{i}, x_{j}\right)\) is positive semidefinite. In other words, for all \(t_{1}, \ldots, t_{k} \in \mathbb{R}\),
\[
\sum_{1 \leq i, j \leq k} t_{i} t_{j} K\left(x_{i}, x_{j}\right) \geq 0 .
\]
The most important special case is when \(t_{1}=\cdots=t_{k}=1\) : for every finite subset \(\mathcal{C} \subset S^{n-1}\),
\[
\sum_{x, y \in \mathcal{C}} K(x, y) \geq 0 .
\]

Positive-definite kernels \(K\) such that \(K(x, y)\) depends only on the distance \(|x-y|\) between \(x\) and \(y\) will be particularly important. There is a simple representation-theoretic construction of such kernels, which Schoenberg proved gives all of them (see \([\mathrm{Sch}]\) ). As a unitary representation of \(O(n)\), the Hilbert space \(L^{2}\left(S^{n-1}\right)\) breaks up as a completed orthogonal direct sum of infinitely many finite-dimensional representations:
\[
L^{2}\left(S^{n-1}\right)=\widehat{\bigoplus_{\ell \geq 0}} V_{\ell},
\]
where \(V_{\ell}\) is the space of spherical harmonics of degree \(\ell\) (i.e., restrictions to \(S^{n-1}\) of homogeneous polynomials on \(\mathbb{R}^{n}\) of degree \(\ell\) that are in the kernel of the Euclidean Laplacian). Note that spherical harmonics of different degrees are orthogonal, which will play a useful role later. It is also important to know that every polynomial on \(\mathbb{R}^{n}\) has the same restriction to \(S^{n-1}\) as some unique linear combination of spherical harmonics. For more details on spherical harmonics, see §2 of Chapter IV in [StW].

For each \(\ell \geq 0\) and each \(x \in S^{n-1}\), there is a unique reproducing kernel \(\mathrm{ev}_{\ell, x} \in V_{\ell}\), defined by requiring that for all \(f \in V_{\ell}\),
\[
\left\langle f, \operatorname{ev}_{\ell, x}\right\rangle=f(x) .
\]
(We use Hermitian forms that are conjugate-linear in the second variable.) To construct \(\mathrm{ev}_{\ell, x}\) explicitly, choose an orthonormal basis \(e_{\ell, 1}, \ldots, e_{\ell, \operatorname{dim} V_{\ell}}\) of \(V_{\ell}\) and define
\[
\operatorname{ev}_{\ell, x}(y)=\overline{e_{\ell, 1}(x)} e_{\ell, 1}(y)+\cdots+\overline{e_{\ell, \operatorname{dim} V_{\ell}}(x)} e_{\ell, \operatorname{dim} V_{\ell}}(y) .
\]

Define the function \(K_{\ell}: S^{n-1} \times S^{n-1} \rightarrow \mathbb{C}\) by
\[
K_{\ell}(x, y)=\left\langle\operatorname{ev}_{\ell, x}, \operatorname{ev}_{\ell, y}\right\rangle=\operatorname{ev}_{\ell, x}(y) .
\]
It is straightforward to check that \(\operatorname{ev}_{\ell, A x}=\operatorname{ev}_{\ell, x} \circ A^{-1}\) for \(A \in O(n)\). Because \(O(n)\) acts distance-transitively on \(S^{n-1}\) (i.e., if \(|u-v|=|x-y|\), then there exists \(A \in O(n)\) such that \(A u=x\) and \(A v=y\) ), \(K_{\ell}(x, y)\) depends only on the distance between \(x\) and \(y\). That implies that it is real-valued, since
\[
K_{\ell}(x, y)=\overline{K_{\ell}(y, x)}
\]
follows immediately from the definition while \(K_{\ell}(x, y)=K_{\ell}(y, x)\) since \(|x-y|=\) \(|y-x|\).

The key property of \(K_{\ell}\) is that it is a positive-definite kernel:
\[
\sum_{1 \leq i, j \leq k} t_{i} t_{j} K_{\ell}\left(x_{i}, x_{j}\right)=\left|\sum_{1 \leq i \leq k} t_{i} \mathrm{ev}_{\ell, x_{i}}\right|^{2} \geq 0 .
\]
All convergent nonnegative infinite linear combinations of these functions are still positive-definite kernels, and Schoenberg proved that those are the only continuous positive-definite kernels that depend only on the distance between points.

One can compute \(K_{\ell}\) explicitly. Because \(K_{\ell}(x, y)\) depends only on the distance between \(x\) and \(y\), we can write \(K_{\ell}(x, y)=C_{\ell}(\langle x, y\rangle)\) for some function \(C_{\ell}\). To compute \(C_{\ell}\), we use the orthogonality between spherical harmonics of different degrees. If we fix a point on the sphere and project orthogonally onto the line through the origin and that point, then the surface measure on the sphere projects to a constant times the measure
\[
\left(1-t^{2}\right)^{(n-3) / 2} d t
\]
on the interval \([-1,1]\), and the orthogonality property amounts to saying that \(C_{0}, C_{1}, \ldots\) are orthogonal polynomials with respect to that measure, with \(C_{i}\) having degree \(i\). That determines these functions up to multiplication by a positive scalar (positive because \(C_{i}(1)>0\) ), and pinning down that factor is irrelevant for our purposes.

These orthogonal polynomials are known as the ultraspherical (or Gegenbauer) polynomials. The standard notation is \(C_{i}^{\lambda}(t)\) for the degree \(i\) polynomial orthogonal with respect to \(\left(1-t^{2}\right)^{\lambda-1 / 2} d t\) on [-1, 1] (for \(S^{n-1}, \lambda=n / 2-1\) ). These polynomials are normalized so that \(C_{0}^{\lambda}(t)=1\) and \(C_{1}^{\lambda}(t)=2 \lambda t\), and they satisfy the recurrence
\[
i C_{i}^{\lambda}(t)=2(i+\lambda-1) t C_{i-1}^{\lambda}(t)-(i+2 \lambda-2) C_{i-2}^{\lambda}(t)
\]
for \(i \geq 2\). See [AA, p. 303] for more details on ultraspherical polynomials, as well as Chapter 9 of AAR for spherical harmonics. We always assume \(\lambda \geq 0\) (equivalently, \(n \geq 2\) ), because the one-dimensional case is trivial and its ultraspherical polynomials are poorly normalized: above degree 0 they have negative leading coefficients, and \(C_{1}^{-1 / 2}\) is not a positive-definite kernel.

Whenever we refer to the ultraspherical coefficients of a function, we mean its coefficients in terms of ultraspherical polynomials (where the parameter \(\lambda\) is implicit
in the context). A positive-definite function will be a function whose ultraspherical coefficients are nonnegative.

One fundamental fact about positive-definite functions is that they are closed under taking products. Equivalently, the product of two ultraspherical polynomials is a nonnegative linear combination of ultraspherical polynomials (for \(\lambda \geq 0\) ). By orthogonality, proving that amounts to showing that
\[
\int_{-1}^{1} C_{i}(t) C_{j}(t) C_{k}(t)\left(1-t^{2}\right)^{(n-3) / 2} d t \geq 0
\]
for all \(i, j, k \geq 0\). Let \(\mu\) denote the surface measure on \(S^{n-1}\). Then using the expansion
\[
K_{\ell}(x, y)=\sum_{m=1}^{\operatorname{dim} V_{\ell}} \overline{e_{\ell, m}(x)} e_{\ell, m}(y)
\]
in terms of a choice of orthonormal basis \(e_{\ell, 1}, \ldots, e_{\ell, \operatorname{dim} V_{\ell}}\) for each \(V_{\ell}\) shows that (2.1) holds if and only if
\[
\sum_{a=1}^{\operatorname{dim} V_{i}} \sum_{b=1}^{\operatorname{dim} V_{j}} \sum_{c=1}^{\operatorname{dim} V_{k}} \int e_{i, a}(x) e_{j, b}(x) e_{k, c}(x) d \mu(x) \overline{e_{i, a}(y)} \overline{e_{j, b}(y)} \overline{e_{k, c}(y)} \geq 0
\]
for some (equivalently, all) \(y \in S^{n-1}\). Integrating over \(y\) yields
\[
\sum_{a=1}^{\operatorname{dim} V_{i}} \sum_{b=1}^{\operatorname{dim}} \sum_{c=1}^{V_{j}}\left|\int e_{i, a}(x) e_{j, b}(x) e_{k, c}(x) d \mu(x)\right|^{2},
\]
which is visibly nonnegative.
This result also follows from the Schur product theorem: the set of positive semidefinite matrices of a given size is closed under taking Hadamard products (i.e., taking the product entry by entry). See Theorem 7.5.3 in [L], p. 458]. That approach leads to the proof of Schoenberg's characterization of positive-definite kernels. Suppose \((x, y) \mapsto f(\langle x, y\rangle)\) is a positive-definite kernel. By the Schur product theorem, the same is true for \((x, y) \mapsto f(\langle x, y\rangle) C_{i}(\langle x, y\rangle)\) for each \(i\). It follows that the integral of this function over \((x, y) \in S^{n-1} \times S^{n-1}\) is nonnegative, and hence for fixed \(y\) the integral over \(x \in S^{n-1}\) is nonnegative (because it is independent of \(y\) ). In other words, the \(i\)-th ultraspherical coefficient of \(f\) must be nonnegative.

We call a polynomial strictly positive definite if all its ultraspherical coefficients are strictly positive (up to its degree, of course). The product of strictly positive-definite polynomials is strictly positive definite; the proof rests on the fact that in the expansion of \(C_{i}^{\lambda} C_{j}^{\lambda}\), the coefficient of \(C_{i+j}^{\lambda}\) is positive (because all these polynomials have positive leading coefficients).

One useful application of ultraspherical polynomials is the following simple test for spherical design strength (Theorem 5.5 in [DGS]): a configuration \(\mathcal{C} \subset S^{n-1}\) is a spherical \(M\)-design if and only if
\[
\sum_{x, y \in \mathcal{C}} C_{i}^{n / 2-1}(\langle x, y\rangle)=0
\]
for \(1 \leq i \leq M\). That property depends only on the distance distribution of \(\mathcal{C}\) (i.e, which distances occur between points in \(\mathcal{C}\) and the multiplicities of those distances).

To prove this characterization of designs, observe that the identity
\[
\sum_{x, y \in \mathcal{C}} C_{i}^{n / 2-1}(\langle x, y\rangle)=\sum_{x, y \in \mathcal{C}}\left\langle\operatorname{ev}_{i, x}, \operatorname{ev}_{i, y}\right\rangle=\left|\sum_{x \in \mathcal{C}} \operatorname{ev}_{i, x}\right|^{2}
\]
shows that 2.21 holds if and only if all of the degree \(i\) spherical harmonics sum to zero over \(\mathcal{C}\).

\section*{3. Orthogonal polynomials}

The proof of Theorem 21 involves expansions as nonnegative linear combinations of orthogonal polynomials. In this section we prove a theorem about such expansions that will play a fundamental role later in the paper. We prove it in greater generality than is required for Theorem , because it is no more difficult and the proof is of independent interest.

Let \(\mu\) be any Borel measure on \(\mathbb{R}\) such that all polynomials are integrable with respect to \(\mu\) and for all polynomials \(p\),
\[
\int p(t)^{2} d \mu(t)>0
\]
if \(p\) is not identically zero. Equivalently, for all polynomials \(p\) such that \(p(t) \geq 0\) for all \(t\) but \(p\) is not identically zero,
\[
\int p(t) d \mu(t)>0 .
\]
(Every such polynomial is a sum of two squares of polynomials; see for example Problem 44 in Part VI of

Let \(p_{0}, p_{1}, \ldots\) be the monic orthogonal polynomials for \(\mu\), with \(\operatorname{deg}\left(p_{i}\right)=i\). In other words, for \(i \neq j\)
\[
\int p_{i}(t) p_{j}(t) d \mu(t)=0
\]
It is known that for each \(\alpha \in \mathbb{R}\), the polynomial \(p_{n}+\alpha p_{n-1}\) has \(n\) distinct real roots, which are interlaced with the roots of \(p_{n-1}\) (see Theorem 3.3.4 in [Sz]).

Theorem 3.1. Let \(\alpha\) be any real number, and let
\[
r_{1}<r_{2}<\cdots<r_{n}
\]
be the roots of \(p_{n}+\alpha p_{n-1}\). Then for \(k<n\),
\[
\prod_{i=1}^{k}\left(t-r_{i}\right)
\]
has positive coefficients in terms of \(p_{0}(t), p_{1}(t), \ldots, p_{k}(t)\).
The proof is conceptually simple, but it involves some technicalities. We begin with the simplest case, namely \(k=n-1\) :

Proposition 3.2. Let \(\alpha\) be any real number, and let \(r\) be the largest root of \(p_{n}+\) \(\alpha p_{n-1}\). Then
\[
\frac{p_{n}(t)+\alpha p_{n-1}(t)}{t-r}
\]
has positive coefficients in terms of \(p_{0}(t), p_{1}(t), \ldots, p_{n-1}(t)\).

Proposition follows from the Christoffel-Darboux formula (Theorem 5.2.4 in AAR ), but we prove it directly to illustrate the technique we will apply to the general case.

Proof. Define \(c_{0}, \ldots, c_{n-1}\) so that
\[
\frac{p_{n}(t)+\alpha p_{n-1}(t)}{t-r}=\sum_{\ell=0}^{n-1} c_{\ell} p_{\ell}(t) .
\]

For \(\ell \leq n-1\), it follows from orthogonality that
\[
\int\left(p_{n}(t)+\alpha p_{n-1}(t)\right) \frac{p_{\ell}(t)-p_{\ell}(r)}{t-r} d \mu(t)=0
\]
because
\[
\frac{p_{\ell}(t)-p_{\ell}(r)}{t-r}
\]
is a polynomial of degree \(\ell-1\) and hence orthogonal to both \(p_{n}(t)\) and \(p_{n-1}(t)\). Thus,
\[
\int \frac{p_{n}(t)+\alpha p_{n-1}(t)}{t-r} p_{\ell}(t) d \mu(t)=p_{\ell}(r) \int \frac{p_{n}(t)+\alpha p_{n-1}(t)}{t-r} d \mu(t) .
\]
In terms of the coefficients \(c_{0}, \ldots, c_{n-1}\),
\[
c_{\ell} \int p_{\ell}(t)^{2} d \mu(t)=c_{0} p_{\ell}(r) \int d \mu(t)
\]

Because the roots of \(p_{n}+\alpha p_{n-1}\) and \(p_{n-1}\) are interlaced, \(r\) is greater than the largest root of \(p_{n-1}\) and hence greater than the largest root of \(p_{\ell}\). It follows that \(p_{\ell}(r)>0\), and thus \(c_{0}, \ldots, c_{n-1}\) all have the same sign. Comparing leading coefficients shows that \(c_{n-1}=1\), so every coefficient must be positive. \(\square\)

There is a natural generalization of this proof to the case of arbitrary \(k\) in Theorem 3.1. The key idea is to use orthogonality with respect to a signed measure, because for \(k<n\),
\[
\prod_{i=1}^{k}\left(t-r_{i}\right)
\]
is the monic orthogonal polynomial of degree \(k\) for the signed measure
\[
\left(t-r_{k+1}\right) \ldots\left(t-r_{n}\right) d \mu(t),
\]
assuming there is a unique such polynomial, as we prove below in Lemma 3.5 and Lemma 3.7 To verify that, we simply need to show that it is orthogonal to all polynomials of degree less than \(k\), which is equivalent with the orthogonality of \(p_{n}(t)+\alpha p_{n-1}(t)\) to all such polynomials with respect to \(d \mu(t)\). (For \(k=n\) the conclusion is false unless \(\alpha=0\).) More generally, we have the following lemma:

Lemma 3.3. Suppose \(\nu\) is a signed measure that has monic orthogonal polynomials \(q_{0}, q_{1}, \ldots, q_{N+1}\), where \(\operatorname{deg}\left(q_{i}\right)=i\). For \(i \leq N\), if \(q_{i}(r) \neq 0\) and \((t-r) d \nu(t)\) has a unique degree i monic orthogonal polynomial, then it equals
\[
\frac{q_{i+1}(t)+\alpha_{i} q_{i}(t)}{t-r},
\]
where \(\alpha_{i}\) is chosen so that \(q_{i+1}(r)+\alpha_{i} q_{i}(r)=0\).

Proof. The orthogonality of this polynomial with respect to \((t-r) d \nu(t)\) amounts to the orthogonality with respect to \(d \nu(t)\) of \(q_{i+1}(t)+\alpha_{i} q_{i}(t)\) to all polynomials of degree at most \(i-1\). \(\square\)

One might hope to imitate the proof of Proposition 3.2 as one removes successive roots of \(p_{n}+\alpha p_{n-1}\). In fact, this approach works, but it is not obvious that it works, because of a fundamental technical difficulty. As soon as one introduces linear factors such as \(t-r\) into the measure, it is no longer a positive measure but rather a signed measure. Many of the basic properties of orthogonal polynomials fail in the case of a signed measure. Monic orthogonal polynomials may not exist or be unique, and the roots of \(p_{i}\) and \(p_{i+1}\) may not be interlaced. In addition, there is an even more dramatic problem: the proof of Proposition 3.2 depends on the positivity of
\[
\int p_{\ell}(t)^{2} d \mu(t)
\]
and
\[
\int d \mu(t),
\]
neither of which is generally positive for a signed measure.
Fortunately, the measures that actually arise in the proof will be considerably better behaved than a typical signed measure. In particular, they will all have the following property for some \(N\) :

Definition 3.4. Let \(\nu\) be a signed Borel measure on \(\mathbb{R}\) with respect to which all polynomials are integrable. We say \(\nu\) is positive definite up to degree \(N\) if for all polynomials \(f\) such that \(\operatorname{deg}(f) \leq N\),
\[
\int f(t)^{2} d \nu(t) \geq 0
\]
with equality only if \(f\) is identically zero.
If \(\nu\) is positive definite up to degree \(N\), then many of the usual properties hold for orthogonal polynomials of degrees up to \(N+1\). Lemma 3.5 covers the properties we will require.

Lemma 3.5. Let \(\nu\) be positive definite up to degree \(N\). Then there are unique monic polynomials \(q_{0}, q_{1}, \ldots, q_{N+1}\) such that \(\operatorname{deg}\left(q_{i}\right)=i\) for each \(i\) and
\[
\int q_{i}(t) q_{j}(t) d \nu(t)=0
\]
for \(i \neq j\). For each \(i, q_{i}\) has \(i\) distinct real roots, and the roots of \(q_{i}\) and \(q_{i-1}\) are interlaced.

The standard proofs for orthogonal polynomials from Chapter 5 of AAR can be adapted, if one uses the trick of writing a nonnegative polynomial as a sum of two squares. Here we use instead a particularly elegant proof from [Şi, p. 14]:

Proof. The orthogonal polynomials for \(\nu\) are obtained by applying Gram-Schmidt orthogonalization to \(1, t, \ldots, t^{N+1}\) :
\[
q_{i}(t)=t^{i}-\sum_{j=0}^{i-1} q_{j}(t) \frac{\int s^{i} q_{j}(s) d \nu(s)}{\int q_{j}(s)^{2} d \nu(s)},
\]
which makes sense for \(i \leq N+1\) because the norm of \(q_{j}\) in the denominator is always nonzero. They are unique because the quotients of integrals are the only coefficients in such an expansion that yield orthogonality.

The next step is to prove the three-term recurrence relation. The polynomial \(q_{i}(t)-t q_{i-1}(t)\) is orthogonal to all polynomials of degree less than \(i-2\), and hence there exist constants \(a_{i}\) and \(b_{i}\) such that
\[
q_{i}(t)=\left(t+a_{i}\right) q_{i-1}(t)+b_{i} q_{i-2}(t) .
\]
Multiplying by \(q_{i-2}(t)\) and integrating yields
\[
b_{i} \int q_{i-2}(t)^{2} d \nu(t)=-\int q_{i-1}(t) t q_{i-2}(t) d \nu(t)
\]
by orthogonality. The polynomials \(t q_{i-2}(t)\) and \(q_{i-1}(t)\) differ by a polynomial of degree at most \(i-2\), and hence
\[
\int q_{i-1}(t) t q_{i-2}(t) d \nu(t)=\int q_{i-1}(t)^{2} d \nu(t) .
\]
Combining the last two equations shows that \(b_{i}<0\).
We now prove by induction that the roots of \(q_{i}\) and \(q_{i-1}\) are real and interlaced. The base case of \(i=1\) is trivial. For the induction step, suppose the roots of \(q_{i-1}\) and \(q_{i-2}\) are real and interlaced. For each root \(r\) of \(q_{i-1}\),
\[
q_{i}(r)=b_{i} q_{i-2}(r),
\]
by the three-term recurrence relation. By hypothesis, \(q_{i-2}\) alternates in sign at the roots of \(q_{i-1}\). Because \(b_{i}\) is negative, \(q_{i}\) and \(q_{i-2}\) have opposite signs at the roots of \(q_{i-1}\). That implies that \(q_{i}\) must have a root between each pair of consecutive roots of \(q_{i-1}\). Because \(q_{i}(t)\) and \(q_{i-2}(t)\) have the same sign when \(|t|\) is sufficiently large, \(q_{i}\) must also have a root greater than every root of \(q_{i-1}\) and a root less than every root of \(q_{i-1}\). All \(i\) roots of \(q_{i}\) are now accounted for, so all the roots of \(q_{i}\) are real and interlaced with those of \(q_{i-1}\). That completes the proof. \(\square\)

The following minor variant of Gauss-Jacobi quadrature (see Theorem 5.3.2 in AAR brove crucial for understanding the signed measures that arise in our proof.

Lemma 3.6. Let \(\alpha\) be any real number, and let
\[
r_{1}<r_{2}<\cdots<r_{n}
\]
be the roots of \(p_{n}+\alpha p_{n-1}\). Then there are positive numbers \(\lambda_{1}, \ldots, \lambda_{n}\) such that for every polynomial \(f\) of degree at most \(2 n-2\),
\[
\int f(t) d \mu(t)=\sum_{i=1}^{n} \lambda_{i} f\left(r_{i}\right)
\]
Proof. There exist coefficients \(\lambda_{1}, \ldots, \lambda_{n}\) such that
\[
\int f(t) d \mu(t)=\sum_{i=1}^{n} \lambda_{i} f\left(r_{i}\right)
\]
whenever \(\operatorname{deg}(f)<n\), because a polynomial of degree less than \(n\) is completely determined by its values at \(r_{1}, \ldots, r_{n}\) and the map taking these values to the integral is linear.

For \(\operatorname{deg}(f) \leq 2 n-2\), there exist polynomials \(g\) and \(h\) satisfying
\[
f=\left(p_{n}+\alpha p_{n-1}\right) g+h
\]
with \(\operatorname{deg}(g) \leq n-2\) and \(\operatorname{deg}(h)<n\). By orthogonality,
\[
\int f(t) d \mu(t)=\int h(t) d \mu(t)
\]
and \(f\left(r_{i}\right)=h\left(r_{i}\right)\) for each \(i\) because \(p_{n}\left(r_{i}\right)+\alpha p_{n-1}\left(r_{i}\right)=0\) by definition. It follows that
\[
\int f(t) d \mu(t)=\sum_{i=1}^{n} \lambda_{i} f\left(r_{i}\right)
\]
holds whenever \(\operatorname{deg}(f) \leq 2 n-2\).
All that remains is to prove positivity for the coefficients. For fixed \(i\), let
\[
f(t)=\prod_{j \neq i}\left(t-r_{j}\right)^{2} .
\]
Then
\[
\int f(t) d \mu(t)=\lambda_{i} f\left(r_{i}\right)^{2}
\]
from which it follows that \(\lambda_{i}>0\). \(\square\)

Let \(r_{1}<\cdots<r_{n}\) be the roots of \(p_{n}+\alpha p_{n-1}\), and for \(0 \leq j \leq n\) define the measure \(\mu_{j}\) by
\[
d \mu_{j}(t)=\prod_{i=0}^{j-1}\left(r_{n-i}-t\right) d \mu(t)
\]
(of course \(\mu_{0}=\mu\) ).
Lemma 3.7. For \(0 \leq j \leq n-1\), the measure \(\mu_{j}\) is positive definite up to degree \(n-j-1\).

Proof. If \(\operatorname{deg}(f) \leq n-1-j / 2\), then by Lemma 3.6 ,
\[
\int f(t)^{2} \prod_{i=0}^{j-1}\left(r_{n-i}-t\right) d \mu(t)=\sum_{i=1}^{n} \lambda_{i} f\left(r_{i}\right)^{2} \prod_{\ell=0}^{j-1}\left(r_{n-\ell}-r_{i}\right) \geq 0
\]
equality holds if and only if \(f\) vanishes at \(r_{1}, \ldots, r_{n-j}\), which is impossible for a polynomial of degree at most \(n-j-1\) unless it vanishes identically. \(\square\)

Let \(q_{j, i}\) be the monic orthogonal polynomial of degree \(i\) for \(\mu_{j}\). (Note that \(q_{0, i}=p_{i}\).) The polynomial \(q_{j, i}\) is simplest when \(i=n-j\), in which case we have
\[
q_{j, n-j}(t)=\left(t-r_{1}\right) \ldots\left(t-r_{n-j}\right),
\]
as pointed out earlier. That implies that for \(i<n-j\), the largest root of \(q_{j, i}\) is less than \(r_{n-j}\), because the roots are interlaced.

Equivalently, for \(i \leq n-j\), the largest root of \(q_{j-1, i}\) is less than \(r_{n-j+1}\), so \(q_{j-1, i}\left(r_{n-j+1}\right) \neq 0\). Hence Lemma 3.3 implies that for \(i \leq n-j\), there are constants \(\alpha_{j, i}\) such that
\[
q_{j, i}(t)=\frac{q_{j-1, i+1}(t)+\alpha_{j, i} q_{j-1, i}(t)}{t-r_{n-j+1}} .
\]

Lemma 3.8. For \(1 \leq j \leq n\) and \(i \leq n-j\), the polynomial \(q_{j, i}\) is a positive linear combination of \(q_{j-1,0}, \ldots, q_{j-1, i}\).

Proof. Define \(c_{0}, \ldots, c_{i}\) so that
\[
q_{j, i}(t)=\sum_{\ell=0}^{i} c_{\ell} q_{j-1, \ell}(t) .
\]
We argue as in the proof of Proposition For \(\ell \leq i\),
\[
\int\left(q_{j-1, i+1}(t)+\alpha_{j, i} q_{j-1, i}(t)\right) \frac{q_{j-1, \ell}(t)-q_{j-1, \ell}\left(r_{n-j+1}\right)}{t-r_{n-j+1}} d \mu_{j-1}(t)=0
\]
by orthogonality, because
\[
\frac{q_{j-1, \ell}(t)-q_{j-1, \ell}\left(r_{n-j+1}\right)}{t-r_{n-j+1}}
\]
is a polynomial of degree \(\ell-1\), which is less than \(i\). It now follows from
\[
q_{j, i}(t)=\frac{q_{j-1, i+1}(t)+\alpha_{j, i} q_{j-1, i}(t)}{t-r_{n-j+1}}
\]
and that
\[
\int q_{j, i}(t) q_{j-1, \ell}(t) d \mu_{j-1}(t)=q_{j-1, \ell}\left(r_{n-j+1}\right) \int q_{j, i}(t) d \mu_{j-1}(t) .
\]
Thus,
\[
c_{\ell} \int q_{j-1, \ell}(t)^{2} d \mu_{j-1}(t)=c_{0} q_{j-1, \ell}\left(r_{n-j+1}\right) \int d \mu_{j-1}(t) .
\]
Because \(\ell \leq i \leq n-j\), both integrals are positive by Lemma \(3_{-i}^{7}\) The largest root of \(q_{j-1, \ell}\) is less than \(r_{n-j+1}\), so
\[
q_{j-1, \ell}\left(r_{n-j+1}\right)>0 .
\]
Thus, \(c_{0}, \ldots, c_{i}\) all have the same sign, which is positive because \(c_{i}=1\). \(\square\)

Theorem 6.11 follows from applying Lemma 48 repeatedly, starting with \(q_{k, n-k}\).

\section*{4. Linear programming bounds}

Theorem is deduced from the following proposition, which originates in and is the key technique in [Y1, KY1, KY2, An1, An2] (here we give a somewhat different proof from the one in [ ], along the lines of [An2]):

Proposition 4.1. Let \(f:(0,4] \rightarrow \mathbb{R}\) be any function. Suppose \(h:[-1,1] \rightarrow \mathbb{R}\) is a polynomial such that
\[
h(t) \leq f(2-2 t)
\]
for all \(t \in[-1,1)\), and suppose there are nonnegative coefficients \(\alpha_{0}, \ldots, \alpha_{d}\) such that \(h\) has the expansion
\[
h(t)=\sum_{i=0}^{d} \alpha_{i} C_{i}^{n / 2-1}(t)
\]
in terms of ultraspherical polynomials. Then every set of \(N\) points on \(S^{n-1}\) has potential energy at least
\[
N^{2} \alpha_{0}-N h(1)
\]
with respect to the potential function \(f\).

Fundamentally, this proposition is a generalization of the linear programming bounds for spherical codes due independently to Kabatiansky and Levenshtein in and Delsarte, Goethals, and Seidel in DGS (see also Chapter 9 in CS ). As is pointed out in [Y], one can derive those bounds for spherical codes with minimal angle \(\theta\) from Proposition 4.1 by setting
\[
f(2-2 t)= \begin{cases}\infty & \text { if } t>\cos \theta, \text { and } \\ 0 & \text { otherwise }\end{cases}
\]
(Of course, \(f\) takes values in \(\mathbb{R} \cup\{\infty\}\), but that is not a problem.) The potential energy is then 0 for a spherical code with minimal angle at least \(\theta\) and \(\infty\) otherwise; Proposition 4.1 implies that no such code can exist if \(N>h(1) / \alpha_{0}\).

Choosing the optimal function \(h\) amounts to solving an infinite-dimensional linear programming problem: the potential energy bound is a linear functional of \(h\), and the only restrictions on \(h\) are the linear constraints on its values and ultraspherical coefficients. As in the case of the traditional linear programming bounds, it is not hard to approximate the optimum numerically (by solving a finite-dimensional linear programming problem in which one imposes the constraint \(h(t) \leq f(2-2 t)\) for only finitely many values of \(t\) ). Even though the bound is usually not sharp, it is often quite close. For example, for twenty points on \(S^{2}\) and the Coulomb potential function \(f(r)=1 / r^{1 / 2}\), the minimal-energy configuration, which incidentally is not the vertices of a regular dodecahedron, appears to have potential energy 301.763 .... The polynomial
\[
\begin{aligned}
h(t)= & 0.8729 C_{0}^{1 / 2}(t)+0.634 C_{1}^{1 / 2}(t)+0.425 C_{2}^{1 / 2}(t)+0.258 C_{3}^{1 / 2}(t) \\
& +0.135 C_{4}^{1 / 2}(t)+0.0569 C_{5}^{1 / 2}(t)+0.016 C_{6}^{1 / 2}(t)
\end{aligned}
\]
proves a lower bound of 301.204. It is not the best possible choice of \(h\), but we have found no polynomial that beats 301.5.

What is remarkable is that in the case of the sharp arrangements, for every completely monotonic potential function there is an auxiliary function that proves a sharp bound, as we show in the proof of Theorem 1.2 .

Proof of Proposition Suppose \(\mathcal{C} \subset S^{n-1}\) has cardinality \(N\). By assumption,
\[
\sum_{x, y \in \mathcal{C}, x \neq y} f\left(|x-y|^{2}\right) \geq \sum_{x, y \in \mathcal{C}, x \neq y} h(\langle x, y\rangle),
\]
because \(|x-y|^{2}=2-2\langle x, y\rangle\). On the other hand,
\[
\begin{aligned}
\sum_{x, y \in \mathcal{C}, x \neq y} h(\langle x, y\rangle) & =-N h(1)+\sum_{x, y \in \mathcal{C}} h(\langle x, y\rangle) \\
& =-N h(1)+\sum_{i=0}^{d} \alpha_{i} \sum_{x, y \in \mathcal{C}} C_{i}^{n / 2-1}(\langle x, y\rangle) .
\end{aligned}
\]
Because \(C_{i}^{n / 2-1}\) is a positive-definite kernel (see Subsection 2.2 ),
\[
\sum_{x, y \in \mathcal{C}} C_{i}^{n / 2-1}(\langle x, y\rangle) \geq 0 .
\]

It follows that
\[
\sum_{x, y \in \mathcal{C}, x \neq y} h(\langle x, y\rangle) \geq-N h(1)+\alpha_{0} \sum_{x, y \in \mathcal{C}} C_{0}^{n / 2-1}(\langle x, y\rangle)=N^{2} \alpha_{0}-N h(1),
\]
as desired. \(\square\)

The bound proved by an auxiliary polynomial \(h\) is sharp for a configuration \(\mathcal{C}\) and potential function \(f\) if and only if two conditions hold: \(h(t)\) must equal \(f(2-2 t)\) at every inner product \(t\) that occurs between distinct points in \(\mathcal{C}\), and whenever the ultraspherical coefficient \(\alpha_{i}\) is positive with \(i>0\), we must have
\[
\sum_{x, y \in \mathcal{C}} C_{i}^{n / 2-1}(\langle x, y\rangle)=0 .
\]
In particular, if \(h\) is strictly positive definite, then \(\mathcal{C}\) must be a spherical \(\operatorname{deg}(h)\) -design, by Theorem 5.5 in [DGS].

One can easily generalize Proposition 4.1 to deal with the case of unequally charged particles (this was pointed out in Theorem 1 of ). Suppose we have \(N\) real numbers \(c_{1}, \ldots, c_{N}\), which we refer to as charges; they must all have the same sign. Given a potential function \(f\) and an ordered \(N\)-tuple \(\left(x_{1}, \ldots, x_{N}\right) \in\left(S^{n-1}\right)^{N}\), define the potential energy to be
\[
\sum_{1 \leq i, j \leq N, i \neq j} c_{i} c_{j} f\left(\left|x_{i}-x_{j}\right|^{2}\right) .
\]
Under the conditions in Proposition 4.1, no such configuration can have potential energy less than
\[
\left(\sum_{i=1}^{N} c_{i}\right)^{2} \alpha_{0}-\left(\sum_{i=1}^{N} c_{i}^{2}\right) h(1) .
\]
We know of few beautiful configurations with unequal charges and none for which linear programming bounds are sharp, but they may well exist.

\section*{5. Choosing auxiliary functions}

In this section, we describe an explicit choice for the auxiliary function \(h\) in Proposition 4.1; it is analogous to the constructions using the Christoffel-Darboux formula in [KL, MRRW]. We will not require this function later in the paper, but it provides a simple way to apply Proposition 4 , and the techniques used in analyzing it will be important in the proof of Theorem 1.2.

Let \(f:(0,4] \rightarrow \mathbb{R}\) be completely monotonic. From the proof of Proposition 4.1 we know that it is more natural to look at \(a(t)=f(2-2 t)\), because \(|x-y|^{2}=2-2\langle x, y\rangle\). The function \(a\) is absolutely monotonic on [-1, 1) because \(f\) is completely monotonic on (0, 4], and \(a\) is strictly absolutely monotonic if and only if \(f\) is strictly completely monotonic.

Our construction of \(h\) requires three inputs: the dimension \(n-1\) of the sphere \(S^{n-1}\), a natural number \(m \geq 1\), and a real number \(\alpha \geq 0\). Let
\[
t_{1}<\cdots<t_{m}
\]
be the roots of the polynomial \(C_{m}^{n / 2-1}+\alpha C_{m-1}^{n / 2-1}\). We require that \(t_{1} \geq-1\) and thus \(\left\{t_{1}, \ldots, t_{m}\right\} \subset[-1,1)\); by Theorem 3.3.4 in [SZ], that amounts to \(\alpha \leq\) \(-C_{m}^{n / 2-1}(-1) / C_{m-1}^{n / 2-1}(-1)\) (which is positive because \(C_{i}^{n / 2-1}(-1)\) has sign \((-1)^{i}\) ).

Let \(h(t)\) be the Hermite interpolating polynomial that agrees with \(a(t)\) to order 2 at each \(t_{i}\) (i.e., \(h\left(t_{i}\right)=a\left(t_{i}\right)\) and \(h^{\prime}\left(t_{i}\right)=a^{\prime}\left(t_{i}\right)\) ). The idea of constructing auxiliary functions via Hermite interpolation originates in [Y].

Lemma 5.1. For all \(t \in[-1,1)\),
\[
h(t) \leq a(t) .
\]
Proof. By Lemma 2.1 , there exists a point \(\xi\) such that
\[
\min \left(t, t_{1}, \ldots, t_{m}\right)<\xi<\max \left(t, t_{1}, \ldots, t_{m}\right)
\]
and
\[
a(t)-h(t)=\frac{a^{(2 m)}(\xi)}{(2 m)!}\left(t-t_{1}\right)^{2} \ldots\left(t-t_{m}\right)^{2} .
\]
The right side is nonnegative, and hence \(a(t) \geq h(t)\). \(\square\)

The last requirement before we can apply Proposition namely that \(h\) must be a positive-definite function, is more subtle. Let
\[
F(t)=C_{m}^{n / 2-1}(t)+\alpha C_{m-1}^{n / 2-1}(t)=\prod_{i=1}^{m}\left(t-t_{i}\right) .
\]
In the notation introduced before Proposition \(2.2, h=H\left(a, F^{2}\right)\). We will show that \(F^{2}\) has a strong property that we refer to as conductivity:

Definition 5.2. A nonconstant polynomial \(g\) with all its roots in \([-1,1)\) is conductive if for all absolutely monotonic functions \(a\) on [-1, 1), \(H(a, g)\) is positive definite. It is strictly conductive if it is conductive and for all strictly absolutely monotonic \(a, H(a, g)\) is strictly positive definite of degree \(\operatorname{deg}(g)-1\).

Lemma 5.3. If \(g_{1}\) and \(g_{2}\) are conductive and \(g_{1}\) is positive definite, then \(g_{1} g_{2}\) is conductive. If \(g_{1}\) is conductive and strictly positive definite and \(g_{2}\) is strictly conductive, then \(g_{1} g_{2}\) is strictly conductive.

Proof. As noted in the proof of Proposition 2.2 , for every absolutely monotonic function \(a\) on \([-1,1)\),
\[
H\left(a, g_{1} g_{2}\right)=H\left(a, g_{1}\right)+g_{1} H\left(Q\left(a, g_{1}\right), g_{2}\right) .
\]
The lemma now follows from Proposition and the fact that the set of positive-definite (or strictly positive-definite) functions is closed under taking products. \(\square\)

For \(r \in[-1,1)\), let \(\ell_{r}\) denote the linear polynomial \(\ell_{r}(t)=t-r\). Clearly \(\ell_{r}\) is conductive, and even strictly conductive if \(r \neq-1\), because \(H\left(a, \ell_{r}\right)\) is the constant polynomial \(a(r)\), which is nonnegative. Lemma 5.3 implies that if \(g\) is conductive and positive definite, then \(g \ell_{r}\) is conductive.

Consider the partial products
\[
\prod_{i=1}^{j}\left(t-t_{i}\right)
\]
for \(j \leq m\). By Theorem , this product is positive definite for \(j<m\) (even strictly positive definite), and for \(j=m\) it is positive definite because \(\alpha \geq 0\). It follows
from Lemma and the remarks in the previous paragraph that each product is conductive. Thus,
\[
\prod_{i=1}^{m}\left(t-t_{i}\right)
\]
is conductive, so Lemma implies that its square is as well. Because \(h=\) \(H\left(a, F^{2}\right)\), we conclude that \(h\) is positive definite, as desired.

These auxiliary polynomials are rarely optimal. For example, consider the case \(n=3, N=20\), and \(f(r)=1 / r^{1 / 2}\) that was discussed in Section 4.1 Numerical calculations suggest that the best bound is obtained by taking \(m=3\) and \(\alpha=\) 0.752718117 ... (an algebraic number of degree 22). That yields a lower bound of \(299.708 \ldots\), which is worse than the bound of 301.204 derived in Section However, it is reasonably close, especially given how simple and systematic the construction of \(h\) was.

The connection between our construction and those used in [MRRW] and [KL] may not be immediately apparent. Those constructions are equivalent to using the polynomial
\[
\left(t-t_{m}\right) \prod_{i=1}^{m-1}\left(t-t_{i}\right)^{2}
\]
in the linear programming bounds for spherical codes with minimal angle \(\theta\) satisfying \(\cos \theta=t_{m}\). The fact that
\[
\prod_{i=1}^{m-1}\left(t-t_{i}\right)
\]
is positive definite is proved in those papers using the Christoffel-Darboux formula. Unlike in our construction, \(\alpha\) can be arbitrarily large.

One can generalize the construction from this section as follows. Let \(p_{0}, p_{1}, \ldots\) be any family of orthogonal polynomials such that each is positive definite. Given \(m\) and \(\alpha\), choose \(t_{1}, \ldots, t_{m}\) to be the roots of \(p_{m}+\alpha p_{m-1}\). The construction and proof are essentially the same as before. The proof of Theorem 1.2 will be based on this approach.

\section*{6. Proof of the main theorem}

