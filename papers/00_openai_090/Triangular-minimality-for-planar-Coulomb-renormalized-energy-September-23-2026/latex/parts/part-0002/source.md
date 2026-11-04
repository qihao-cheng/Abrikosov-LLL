We choose \(\lambda, \mu\) so that the adjusted primitive is stationary at the regular sector \((d, x)=\) \(\left(p, x_{0}\right)\), and set \(K\) to twice its value there. The exact choices are
\[
\begin{aligned}
\lambda=\frac{1}{p x_{0}} & {\left[\frac{p}{x_{0}}\left(f_{0}\left(R_{0}\right)-f_{0}(p)\right)-\frac{x_{0}}{p} e\left(R_{0}\right)\right.} \\
& \left.+p \int_{0}^{x_{0}} \frac{f_{0}\left(\sqrt{p^{2}+s^{2}}\right)-f_{0}(p)}{s^{2}} d s+\frac{1}{p} \int_{0}^{x_{0}} e\left(\sqrt{p^{2}+s^{2}}\right) d s\right] \\
\mu= & f_{0}\left(R_{0}\right)-\frac{1}{3} e\left(R_{0}\right)-\lambda R_{0}^{2} / 2, \quad K=2 g_{p}\left(x_{0}\right)
\end{aligned}
\]
The first integrand extends continuously to \(s=0\) with value \(f_{0}^{\prime}(p) /(2 p)\).
Lemma 5.2. For the constants (5.16), \(\nabla_{d, x} g_{d}(x)=0\) at \(\left(p, x_{0}\right)\).
Proof. Let \(g_{d}^{0}\) denote the primitive before subtracting area and angle. For fixed \(u=\pi / 6\), differentiation in the angle representation gives
\[
\left.\frac{d}{d d} g_{d}^{0}(d \tan u)\right|_{d=p}=\int_{0}^{x_{0}} \frac{f_{0}^{\prime}(t)-s^{2} e^{\prime}(t) / p^{2}}{t} d s, \quad t=\sqrt{p^{2}+s^{2}}
\]
Set \(V(s)=f_{0}(t)-f_{0}(p)\). Since \(V(s)=O\left(s^{2}\right)\), integration by parts has no boundary term at zero and yields
\[
\int_{0}^{x_{0}} \frac{f_{0}^{\prime}(t)}{t} d s=\frac{f_{0}\left(R_{0}\right)-f_{0}(p)}{x_{0}}+\int_{0}^{x_{0}} \frac{V(s)}{s^{2}} d s
\]
whereas
\[
\int_{0}^{x_{0}} \frac{s^{2} e^{\prime}(t)}{p^{2} t} d s=\frac{x_{0} e\left(R_{0}\right)}{p^{2}}-\frac{1}{p^{2}} \int_{0}^{x_{0}} e(t) d s .
\]
The difference is the bracket in (5.16) divided by \(p\), hence equals \(\lambda x_{0}\). The subtracted area along \(x=d \tan u\) is \(\lambda d^{2} \tan u / 2\); its derivative at \(p\) is also \(\lambda x_{0}\), and the subtracted angle is constant. Thus the derivative of \(g_{d}(d \tan u)\) vanishes there. Finally \(\partial_{x} g_{p}\left(x_{0}\right)=G\left(p, x_{0}\right)=0\) by the definition of \(\mu\), because \(x_{0}^{2} / p^{2}=1 / 3\). The fixed-angle derivative is \(\partial_{d}+\left(x_{0} / p\right) \partial_{x}\), so \(\partial_{d}\) vanishes as well. \(\square\)

Lemma 5.3. The calibrated constants satisfy
\[
W\left(E_{\triangle}\right)=6 K+\lambda+2 \pi \mu .
\]
Proof. Take \(\mathbb{T}=\mathbb{R}^{2} / \Lambda_{\triangle}\) and \(N=1\). Its regular Voronoi hexagon supplies six compatible sectors with \(d=p\) and \(\alpha=\beta=\pi / 6\). The radial normalization and summability proved above supply the hypotheses of Proposition 4.3 with \(d_{0}=p\), and the torus has area one. This application uses no square-torus minimizer or incidence theorem.

On each sector \(p \leq t \leq R_{0}, u_{0}(r)=\gamma(r)\) and \(u_{m}(r)=(-1)^{m} c_{m} r^{k_{m}}\) for \(r \leq t\). The edge trace and mode cancellation established above therefore give
\[
H(r, \varphi)=\gamma(r)+\sum_{m \geq 1} c_{m} r^{k_{m}} \cos \left(k_{m} \varphi\right)=h_{\triangle}-C_{\triangle} .
\]
All six normals differ by multiples of \(\pi / 3\), which leaves these cosines unchanged. Hence \(\nabla H=\nabla h_{\triangle}\) and the nonnegative square in (4.11) is zero. Each sector has area 1/6 and angle \(\pi / 3\); its right side in (5.15) is \(2 g_{p}\left(x_{0}\right)=K\). Summing the six contributions gives the cell energy \(6 K+\lambda+2 \pi \mu\). Lemma 2.3 identifies this cell energy with \(W\left(E_{\triangle}\right)\), proving (5.17). \(\square\)

\subsection*{5.6 The two scalar estimates needed by the geometry}

The remaining analytic task is to establish
\[
\begin{gathered}
K<0, \quad 2 g_{d}(x) \geq K \quad(d \geq b, x \geq 0), \quad b=\frac{28209}{100000}, \\
\int_{0}^{\infty} \max \{0,-G(d, s)\} d s \leq-K \quad(d \geq b)
\end{gathered}
\]
The rational endpoint \(b=28209 / 100000\) is below the geometric threshold \(d_{*}=1 /(2 \sqrt{\pi})\). Thus the domain \(d \geq b\) covers all edge distances supplied by the separated-minimizer geometry; the elementary comparison is justified in Section 8.

The second estimate is essential when the perpendicular from a point to a Voronoi edge falls outside that edge. Its role is made precise in the following implication, which completes the geometric part of the argument once (5.18) has been certified.

Proposition 5.4. Assume (5.18) for the functions and constants just constructed. Let \(\mathbb{T}=\mathbb{R}^{2} / \Gamma\) be a flat torus of area \(N\), where \(N \geq 1\) is an integer, and let \(v_{1}, \ldots, v_{N}\) be distinct sites. Suppose their full periodic lift gives compatible periodic Voronoi data with lower edge distance \(d_{0}=b\) and at most \(6 N\) face-edge sectors. Let \(h\) be the mean-zero potential (4.7), with energy \(\mathcal{W}_{\mathbb{T}}(h)\) defined by (4.8). Then
\[
\mathcal{W}_{\mathbb{T}}(h) \geq N W\left(E_{\triangle}\right) .
\]
Proof. The radial normalization and compact summability established above supply the radial hypotheses of Proposition 4.5 with \(d_{0}=b\). Evenness of \(G\) and (5.18) supply the hypotheses of Lemma 4.4 at this same lower distance. Combining its conclusion with (5.15) gives
\[
J(S) \geq K+\lambda A(S)+\mu \theta(S)
\]
for every sector with \(d \geq b\), including the signed endpoint cases. The compatible-torus conclusion (4.15) now gives
\[
\mathcal{W}_{\mathbb{T}}(h) \geq N(6 K+\lambda+2 \pi \mu)=N W\left(E_{\triangle}\right) .
\]
The equality is the exact triangular calibration (5.17), not a numerical estimate of the triangular energy. \(\square\)

\section*{6 Infinite-mode truncation and error propagation}

This section supplies analytic estimates for the modes omitted after \(m=38\). We use the radial functions \(b_{m}, U_{m}, u_{m}, B, D_{m}\) of the preceding construction, with
\[
\begin{gathered}
a=\sqrt{2 / \sqrt{3}}, \quad p=a / 2, \quad R_{0}=a / \sqrt{3}, \\
b=\frac{28209}{100000}, \quad h_{s}=\frac{3}{40}, \quad c=\frac{3}{50}, \quad l=R_{0}+\frac{19}{250} .
\end{gathered}
\]
Thus \(k_{0}=6, k_{m}=6 m\) for \(m \geq 1\), and
\[
c_{m}=\frac{1}{k_{m}} \sum_{z \in \Lambda_{\triangle} \backslash\{0\}} z^{-k_{m}} .
\]
Tildes will always mean that the modes \(m \geq 39\) have been omitted; the index-zero term is retained. Differences between a full quantity and its truncation are denoted by \(\Delta\). Our goal is an absolute error below \(10^{-11}\) for \(f_{0}, e\) and their first two derivatives on \([b, l]\), conditional on the retained-mode bounds verified in Section 7.

\subsection*{6.1 Coefficient estimates}

Write a lattice point as \(z=a(n+q / 2+i \sqrt{3} q / 2)\), with \((n, q) \in \mathbb{Z}^{2}\). Then
\[
|z / a|^{2}=n^{2}+n q+q^{2} \geq \frac{3}{4} \max (|n|,|q|)^{2} .
\]
There are \(8 v\) integer pairs with \(\max (|n|,|q|)=v\). For every \(d=6 m \geq 6\) and every positive integer \(D\), the sum outside the square \(|n|,|q| \leq D\), before multiplication by \(a^{-d}\), is therefore at most
\[
8(4 / 3)^{d / 2} \sum_{v>D} v^{1-d} \leq 8(4 / 3)^{d / 2} \frac{D^{2-d}}{d-2} .
\]
The last inequality follows by comparison with the integral from \(D\) to infinity. The first shell has six points with squared norm 1 and two with squared norm 3. Moreover,
\[
\sum_{v \geq 2} v^{1-d} \leq 2^{1-d}+\int_{2}^{\infty} x^{1-d} \mathrm{~d} x=2^{1-d}\left(1+\frac{2}{d-2}\right) \leq 32^{1-d}
\]
It follows that, for \(d=k_{m} \geq 12\),
\[
\left|c_{m}\right| \leq \frac{1}{d a^{d}}\left(6+23^{-d / 2}+24(4 / 3)^{d / 2} 2^{1-d}\right) \leq \frac{7}{d a^{d}} .
\]
Indeed, the bracket equals \(6+50 / 729<7\) at \(d=12\), and its two nonconstant terms decrease with \(d\). The finite coefficient enclosures may use (6.1) with \(D=256\) for \(m=1\) and \(D=48\) for \(2 \leq m \leq 38\), including the factor \(1 /\left(k_{m} a^{k_{m}}\right)\). Reflection symmetry makes each coefficient real.

\subsection*{6.2 Uniform derivative bounds for omitted modes}

For \(k=6 m \geq 234\), define the rational number
\[
w_{k}=10^{6}\left(30 k^{2}(13 / 20)^{k}+3 \cdot 10^{6} k^{3} 2^{-k}+5600 k^{5}(3 / 5)^{k}+7 \cdot 10^{11} k^{2}(289 / 500)^{k}\right) .
\]
For \(0 \leq j \leq 3\) and \(0<r \leq l\), the construction satisfies
\[
\left|u_{m}^{(j)}(r)\right| \leq w_{k}, \quad\left|D_{m}^{(j)}(r)\right| \leq w_{k} .
\]
At spline knots these inequalities mean both one-sided derivatives. Here are explicit checks of the constants.

The polynomial cutoff \(S(y)=10 y^{3}-15 y^{4}+6 y^{5}\) on \([0,1]\), extended constantly outside that interval, obeys
\[
|S| \leq 1, \quad\left|S^{\prime}\right| \leq 2, \quad\left|S^{\prime \prime}\right| \leq 6, \quad\left|S^{\prime \prime \prime}\right| \leq 60 .
\]
The identities \(p^{4}=1 / 12\) and \(R_{0}^{4}=4 / 27\) give the convenient rational bounds
\[
.537<p<.538, \quad .620<R_{0}<.621, \quad .696<l<.697, \quad l / a<13 / 20, \quad R_{0} / a<289 / 500 .
\]
All terminating decimals in this section denote rational numbers.
For \(U_{m}(r)=(-1)^{m} c_{m} r^{k}\left(1-S\left(\left(r-R_{0}\right) / .1\right)\right)\), Leibniz' rule and (6.2) bound the third derivative by
\[
7 k^{2}(l / a)^{k}\left(l^{-3}+\frac{60}{k l^{2}}+\frac{1800}{k^{2} l}+\frac{60000}{k^{3}}\right) .
\]

Using \(l>.69\) and \(k \geq 234\), the coefficient of \(k^{2}(13 / 20)^{k}\) is less than \(25.445<30\). The same calculation for orders 0, 1, 2 gives coefficients below 0.000001, 0.000197, and 0.070572, respectively. This proves the first term inside the parentheses in (6.3).

For \(p-c \leq r \leq p\), write \(q_{m}(r)=T_{0 m}+T_{1 m}(r-p)+T_{2 m}(r-p)^{2}\), so that \(b_{m}(r)=\) \(S((r-p+c) / c) q_{m}(r)\). Since \(p / a=1 / 2\) and \(p>1 / 2\),
\[
\left|T_{0 m}\right| \leq \frac{7}{k} 2^{-k}, \quad\left|T_{1 m}\right| \leq 14 k 2^{-k}, \quad\left|T_{2 m}\right| \leq \frac{14}{3} k^{3} 2^{-k} .
\]
The last inequality uses \(((k-2)(k-3) / 6)-1 / 2 \leq k^{2} / 6\). Consequently
\[
\begin{aligned}
& \left|q_{m}\right| \leq\left(7 / k+.84 k+.0168 k^{3}\right) 2^{-k}, \\
& \left|q_{m}^{\prime}\right| \leq\left(14 k+.56 k^{3}\right) 2^{-k}, \\
& \left|q_{m}^{\prime \prime}\right| \leq(28 / 3) k^{3} 2^{-k} .
\end{aligned}
\]
In particular,
\[
\left|b_{m}^{\prime \prime \prime}\right| \leq \frac{60}{c^{3}}\left|q_{m}\right|+\frac{18}{c^{2}}\left|q_{m}^{\prime}\right|+\frac{6}{c}\left|q_{m}^{\prime \prime}\right|<8500 k^{3} 2^{-k}<3 \cdot 10^{6} k^{3} 2^{-k} .
\]
The lower derivative orders satisfy the same final bound, and below \(p-c\) the function is zero.
On \([p, p+.01]\), put \(w=r^{2}-p^{2}\) and \(X=p+\sqrt{w}\). The polynomial formula for \(V_{m}\) gives, for \(0 \leq \ell \leq 3\),
\[
\left|\frac{\mathrm{d}^{\ell} V_{m}}{\mathrm{~d} w^{\ell}}\right| \leq\left|c_{m}\right| k^{2 \ell} X^{k-2 \ell} .
\]
For \(j \geq \ell\), the coefficient comparison that proves this is
\[
j(j-1) \cdots(j-\ell+1)\binom{k}{2 j} \leq k^{2 \ell}\binom{k-2 \ell}{2 j-2 \ell} .
\]
The bound \(p>.537\) implies \(.02 p+.0001<.04 p^{2}\), hence \(X \leq 1.2 p=(3 / 5) a\) on this interval. Also \(r<.55\) and \(X>1 / 2\). The chain rule gives
\[
V_{m}^{\prime \prime \prime}(r)=8 r^{3} \frac{\mathrm{~d}^{3} V_{m}}{\mathrm{~d} w^{3}}+12 r \frac{\mathrm{~d}^{2} V_{m}}{\mathrm{~d} w^{2}} .
\]
Thus its absolute value is at most
\[
7\left(8(.55)^{3} 2^{6}+\frac{12(.55) 2^{4}}{234^{2}}\right) k^{5}(3 / 5)^{k}<597 k^{5}(3 / 5)^{k}
\]
The lower derivatives satisfy smaller bounds. The common bound \(5600 k^{5}(3 / 5)^{k}\) therefore applies through order three.

On \(\left[p+.01, R_{0}\right]\), use \(z=p+i \sqrt{r^{2}-p^{2}}\), so that \(V_{m}=\Re\left(c_{m} z^{k}\right)\) and \(|z|=r\). Direct differentiation gives
\[
\left|z^{\prime}\right| \leq 7, \quad\left|z^{\prime \prime}\right| \leq 300, \quad\left|z^{\prime \prime \prime}\right| \leq 60000 .
\]
For example, \(\sqrt{r^{2}-p^{2}}>.103, p<.54\), and \(r<.63\) suffice in the formulas \(\left|z^{\prime}\right|=r / \sqrt{r^{2}-p^{2}}\), \(\left|z^{\prime \prime}\right|=p^{2} /\left(r^{2}-p^{2}\right)^{3 / 2}\), and \(\left|z^{\prime \prime \prime}\right|=3 p^{2} r /\left(r^{2}-p^{2}\right)^{5 / 2}\). Since \(1 / r<2\), the third derivative of \(c_{m} z^{k}\) is bounded by
\[
7\left(8 \cdot 343+\frac{12 \cdot 7 \cdot 300}{234}+\frac{2 \cdot 60000}{234^{2}}\right) k^{2}(289 / 500)^{k}<20000 k^{2}(289 / 500)^{k} .
\]

All derivative orders through three are therefore bounded by \(3 \cdot 10^{6} k^{2}(289 / 500)^{k}\) on this interval.

For the extension \(\mathcal{H} V_{m}=V_{m}\left(R_{0}\right)+P\left(r-R_{0}\right) V_{m}^{\prime}\left(R_{0}\right)+Q\left(r-R_{0}\right) V_{m}^{\prime \prime}\left(R_{0}\right)\), direct bounds on the coefficients of \(P, Q\) show, for \(0 \leq j \leq 3\),
\[
\left|P^{(j)}\right| \leq 2 \cdot 10^{5}, \quad\left|Q^{(j)}\right| \leq 4000 .
\]
Thus the common bound for the extension is at most
\[
(1+200000+4000) 3 \cdot 10^{6} k^{2}(289 / 500)^{k}<7 \cdot 10^{11} k^{2}(289 / 500)^{k} .
\]
It remains valid on the constant part beyond \(R_{0}+h_{s}\).
Finally the cutoff \(\tau(r)=S\left(\left(r-R_{0}-.001\right) / .075\right)\) satisfies
\[
\left|\tau^{(j)}\right| \leq 1,27,1067,142223 \quad(j=0,1,2,3) .
\]
The maximal Leibniz factor through order three is \(1+3 \cdot 27+3 \cdot 1067+142223=145506<10^{6}\). Applying this to \(u_{m}=(1-\tau) U_{m}+\tau b_{m}\) and \(D_{m}=(1-\tau)\left(b_{m}-U_{m}\right)\) proves (6.4). The series and their indicated derivatives consequently converge absolutely and locally uniformly. For \(r<b\), the omitted \(u_{m}\) derivatives additionally have their original \(O\left(r^{k-3}\right)\) behavior.

\subsection*{6.3 Norms and bounds for retained modes}

For a function \(F\) with one-sided derivatives as needed, define
\[
|F|_{j, t}=\sum_{q=0}^{j} \frac{\left|F^{(q)}(t)\right|}{q!}, \quad\|F\|_{j, I}=\sup _{t \in I}|F|_{j, t} .
\]
These norms are submultiplicative. For nonnegative weights \(\omega_{i}\), a weighted mode norm means \(\sup _{t \in I} \sum_{i} \omega_{i}\left|F_{i}\right|_{j, t}\) : the sum is taken before the supremum.

The finite interval verification in Section 7 establishes the following bounds for the retained modes:
\[
\left|\widetilde{B}_{1}\right|_{2, t}<6000, \quad \sum_{i=0}^{38}\left(k_{i}+1\right)^{3}\left|\widetilde{D}_{i}\right|_{3, t}<2 \cdot 10^{6}, \quad b \leq t \leq l .
\]
The finite coefficient enclosure also supplies \(\left|c_{1}\right|<1\). These assertions are not conclusions of the analytic estimates in this section. Conditional on them, the remaining estimates below are independent of the finite calculation.

On \([0, b]\),
\[
\widetilde{B}_{1}(t)=\pi t+\sum_{m=1}^{38}(-1)^{m} k_{m} c_{m} t^{k_{m}-1}
\]
has norm \(\left|\widetilde{B}_{1}\right|_{2, t}<10\). For an explicit check, use \(t<b<2 / 7, a>1, \pi<22 / 7\), and \(\left|c_{1}\right|<1\) for the first mode. The modes \(k \geq 12\) contribute at most \(\sum_{k=12,18, \ldots} 7 k^{2}(2 / 7)^{k-3}<.014\); the first term and its geometrically decreasing ratios prove this last rational inequality. Together with the linear term and the \(k=6\) term this is less than 10.

\subsection*{6.4 Summing the omitted modes}

Set
\[
\mathfrak{a}=\sum_{k=234,240, \ldots}(k+1)^{4} w_{k}<2 \cdot 10^{-21}, \quad W_{*}=4 \sum_{k=234,240, \ldots} w_{k} \leq 4 \mathfrak{a} .
\]

Here is a rational verification of the numerical inequality. For each term \((k+1)^{4} k^{s} r^{k}\), with
\[
(s, r)=(2,13 / 20),(3,1 / 2),(5,3 / 5),(2,289 / 500),
\]
the ratio at the next allowed index is
\[
\left(\frac{k+7}{k+1}\right)^{4}\left(\frac{k+6}{k}\right)^{s} r^{6} .
\]
It decreases with \(k\), and at \(k=234\) it is strictly below 1/10 for all four pairs. The first weighted summand obeys the exact rational comparison
\[
\begin{aligned}
& 235^{4} 10^{6}\left(30 \cdot 234^{2}(13 / 20)^{234}+3 \cdot 10^{6} \cdot 234^{3} 2^{-234}\right. \\
& \left.\quad+5600 \cdot 234^{5}(3 / 5)^{234}+7 \cdot 10^{11} \cdot 234^{2}(289 / 500)^{234}\right)<1.56 \cdot 10^{-21} .
\end{aligned}
\]
Multiplying by \(10 / 9\) gives a bound less than \(2 \cdot 10^{-21}\), as asserted in (6.6).
Since \(\Delta B_{1}=\sum_{m \geq 39} u_{m}^{\prime}\), the derivative estimates give
\[
\left|\Delta B_{1}\right|_{2, t} \leq W_{*}, \quad 0 \leq t \leq l,
\]
and, on \([b, l]\),
\[
\sum_{i \geq 39}\left(k_{i}+1\right)^{j}\left|D_{i}\right|_{3, t} \leq 4 \mathfrak{a}, \quad 0 \leq j \leq 4 .
\]
Indeed the divided-factorial sums use factors \(5 / 2\) and \(8 / 3\), respectively, both less than 4 .

\subsection*{6.5 Propagation to the sector functions}

Recall the quantities entering the sector formula:
\[
\begin{array}{ll}
B_{1}(t)=B^{\prime}(t)+1 / t, & S_{1}(t)=\int_{0}^{t} B(r) r \mathrm{~d} r \\
S_{2}(t)=\int_{0}^{t}\left(-2 B_{1}(r)+r B_{1}(r)^{2}\right) \mathrm{d} r, & H_{k}(t)=t^{-k} \int_{0}^{t} B_{1}(r) r^{k} \mathrm{~d} r, \\
Q_{i}(t)=t D_{i}^{\prime}(t)-k_{i} D_{i}(t) . &
\end{array}
\]
Write \(N=2 \cdot 10^{6}\) temporarily. Direct differentiation of \(\Delta S_{1}\) gives
\[
\left|\Delta S_{1}\right|_{2, t} \leq 3 W_{*} .
\]
For example \(\left|\Delta B^{(j)}\right| \leq W_{*} / 4\) through order three, so the norm is at most \(\left[t^{2} / 2+t+(1+\right.\) \(t) / 2] W_{*} / 4\) for \(t \leq l<1\). For the other integral, use
\[
\Delta\left(-2 B_{1}+t B_{1}^{2}\right)=\left(-2+t\left(2 \widetilde{B}_{1}+\Delta B_{1}\right)\right) \Delta B_{1} .
\]
The second-order norm of its integral is at most twice the supremum of the first-order norm of the integrand, because \(l<1\). Submultiplicativity and \(|t|_{1, t}<2\) yield
\[
\left|\Delta S_{2}\right|_{2, t} \leq\left(4+8 \cdot 6000+4 W_{*}\right) W_{*}<60000 W_{*} .
\]

The identities and elementary bounds
\[
H_{k}^{\prime}=B_{1}-k H_{k} / t, \quad\left|H_{k}\right| \leq \frac{t\left\|B_{1}\right\|_{0,[0, t]}}{k+1}, \quad\left|H_{k}^{\prime}\right| \leq 2\left\|B_{1}\right\|_{0,[0, t]}, \quad\left|H_{k}^{\prime \prime}\right| \leq\left|B_{1}^{\prime}\right|+\frac{2 k}{t}\left\|B_{1}\right\|_{0,[0, t]}
\]
imply, for \(b \leq t \leq l\),
\[
\left|H_{k}\right|_{2, t} \leq 6(k+1)\left(6000+W_{*}\right), \quad\left|\Delta H_{k}\right|_{2, t} \leq 6(k+1) W_{*} .
\]
Indeed \(l /(k+1)+5 / 2+k / b<6(k+1)\). The bound for \(\Delta H_{k}\) follows by the same linear argument applied to \(\Delta B_{1}\).

The radial source and energy functions are
\[
\begin{aligned}
f_{0}(t)= & -2 \pi\left(S_{1}(t)+t^{2} \sum_{i} \frac{D_{i}(t)}{k_{i}+2}\right) \\
& -\frac{1}{2}\left(\log t+S_{2}(t)+\sum_{i}\left(-2 D_{i}+2 k_{i} D_{i} H_{k_{i}}\right)(t)+\sum_{i, j} \frac{k_{i} k_{j}}{k_{i}+k_{j}} D_{i}(t) D_{j}(t)\right), \\
e(t)= & \frac{1}{2} \sum_{i, j} \frac{Q_{i}(t) Q_{j}(t)}{k_{i}+k_{j}} .
\end{aligned}
\]
The preceding bounds give
\[
\begin{aligned}
\left|f_{0}-\widetilde{f}_{0}\right|_{2, t} \leq & 2 \pi\left(3 W_{*}+16 \mathfrak{a}\right) \\
& +\frac{1}{2}\left(60000 W_{*}+8 \mathfrak{a}+12\left(2 \cdot 10^{6}\right) W_{*}+48\left(6000+W_{*}\right) \mathfrak{a}\right. \\
& \left.+8\left(2 \cdot 10^{6}\right) \mathfrak{a}+16 \mathfrak{a}^{2}\right)<6 \cdot 10^{7} \mathfrak{a} .
\end{aligned}
\]
For completeness, \(\left|t^{2}\right|_{2, t}=(t+1)^{2}<4\) gives the \(16 \mathfrak{a}\) source term. The sum of \(-2 D_{i}\) contributes \(8 \mathfrak{a}\). Split the mixed term as
\[
\sum_{i} k_{i}\left(D_{i} H_{k_{i}}-\widetilde{D}_{i} \widetilde{H}_{k_{i}}\right)=\sum_{i \leq 38} k_{i} \widetilde{D}_{i} \Delta H_{k_{i}}+\sum_{i \geq 39} k_{i} D_{i} H_{k_{i}} .
\]
The finite and omitted weighted norms give \(12 N W_{*}\) and \(48\left(6000+W_{*}\right) \mathfrak{a}\) after including its factor 2. Bounding \(k_{i} k_{j} /\left(k_{i}+k_{j}\right)\) by \(k_{i} k_{j}\), the quadratic difference is at most \(8 N \mathfrak{a}+16 \mathfrak{a}^{2}\). These are precisely the terms in (6.8). Finally \(W_{*} \leq 4 \mathfrak{a}, \pi<22 / 7\), and \(\mathfrak{a}<2 \cdot 10^{-21}\) make its total coefficient less than \(56,264,181<6 \cdot 10^{7}\).

Since \(k_{i} \geq 6\) and \(t<1\), direct differentiation of \(Q_{i}\) shows
\[
\left|Q_{i}\right|_{2, t} \leq 2\left(k_{i}+1\right)\left|D_{i}\right|_{3, t} .
\]
For example, its coefficients on \(\left|D_{i}\right|,\left|D_{i}^{\prime}\right|,\left|D_{i}^{\prime \prime}\right|,\left|D_{i}^{\prime \prime \prime}\right|\) are bounded respectively by \(k_{i}, t+k_{i}-1\), \(t+\left(k_{i}-2\right) / 2\), and \(t / 2\). The finite and omitted sums of these norms are bounded by \(2 N\) and \(8 \mathfrak{a}\). Dropping the denominator \(k_{i}+k_{j} \geq 1\) in the energy difference therefore gives
\[
|e-\widetilde{e}|_{2, t} \leq 16\left(2 \cdot 10^{6}\right) \mathfrak{a}+32 \mathfrak{a}^{2} .
\]
The norm contains half the absolute second derivative. Accounting for this factor, (6.8) and (6.9) imply absolute truncation errors less than \(10^{-11}\) for every member of
\[
f_{0}, \quad e, \quad f_{0}^{\prime}, \quad e^{\prime}, \quad f_{0}^{\prime \prime}, \quad e^{\prime \prime} \quad(b \leq t \leq l) .
\]
In fact the respective second derivative bounds are below \(2.4 \cdot 10^{-13}\) and \(1.3 \cdot 10^{-13}\).

\subsection*{6.6 The constant region}

For \(r \geq l\), all \(D_{i}\) vanish and \(B\) is constant. The omitted constant satisfies
\[
|\Delta B(l)| \leq \sum_{k=234,240, \ldots} \frac{7}{k}\left(R_{0} / a\right)^{k} \leq \frac{(7 / 234)(289 / 500)^{234}}{1-(289 / 500)^{6}}<6.075 \cdot 10^{-58}<10^{-11} .
\]
Since \(B_{1}(t)=1 / t\) there, the derivatives of \(\log t\) and \(S_{2}(t)\) cancel. The full infinite-mode functions consequently obey the exact formula
\[
e(t)=0, \quad f_{0}(t)=f_{0}(l)-\pi B(l)\left(t^{2}-l^{2}\right), \quad t \geq l .
\]
Thus outside \([b, l]\) one propagates the enclosures of \(f_{0}(l)\) and \(B(l)\) through this exact formula; no uniform absolute error for arbitrarily large \(t\) is asserted.

\section*{7 The finite scalar verification}

The geometric argument requires the two inequalities (5.18) for the exact functions \(G\) and \(g_{d}\). We now specify a finite calculation that implies them. Its inputs are the radial data (5.7), the formulas (5.11), and the constants defined by the integrals (5.16). Its outputs are interval bounds for these constants, two strict bounds on a compact rectangle, and a positive Hessian bound near the exact stationary point. The estimates of Section 6 connect the finite radial calculation to the infinite series.

Every terminating decimal in this section denotes an exact rational number. An interval enclosure always contains the exact mathematical quantity in question. In particular, the constants \(\lambda, \mu, K\) are not replaced by rounded numerical choices. Their enclosures are used in all subsequent operations, while Lemma 5.2 supplies stationarity for their exact values.

\subsection*{7.1 Outward arithmetic and derivative intervals}

The calculation follows the interval inclusion principle: every operation encloses its exact result, and analytic remainders are added explicitly. Revol and Rouillier [15] discuss this principle and the dependence of enclosure width on expressions and subdivision. We specify the integer operations here, so the proof's arithmetic assumptions and rounding rules are explicit.

Put \(q=2^{144}\). A scalar interval is represented by integers \(u \leq v\), meaning \([u / q, v / q]\). Rational inputs are rounded down at the lower endpoint and up at the upper endpoint. Addition and negation are exact at this denominator. Multiplication takes the least and greatest of the four endpoint products, then divides by \(q\) with outward rounding. If \(0<u \leq v\), inversion gives
\[
\left[\frac{\left\lfloor q^{2} / v\right\rfloor}{q}, \frac{\left\lceil q^{2} / u\right\rceil}{q}\right] ;
\]
negative intervals are treated by negation, and division by an interval containing zero is forbidden. Integer powers use repeated multiplication. For a positive interval, integer square roots give the enclosure
\[
\left[\frac{\lfloor\sqrt{u q}\rfloor}{q}, \frac{\lfloor\sqrt{v q}\rfloor+1}{q}\right] .
\]
The extra unit in the upper endpoint is harmless when the upper square root is an integer.

For logarithms, first extract an integer power of two and reduce the argument to [1/4, 1]. The arguments used below are positive table intervals or enclosures of fixed positive constants; their widths allow this reduction. With \(z=(v-1) /(v+1)\), evaluate
\[
\log v=2 \sum_{j=0}^{199} \frac{z^{2 j+1}}{2 j+1}+\mathcal{R}, \quad|\mathcal{R}| \leq \frac{2(3 / 5)^{401}}{401\left(1-(3 / 5)^{2}\right)}<q^{-1} .
\]
The same series at \(z=1 / 3\) encloses \(\log 2\), used to restore the extracted power. All summation errors are already enclosed by outward arithmetic; the displayed remainder is added separately. Similarly, use
\[
\pi=16 \arctan (1 / 5)-4 \arctan (1 / 239), \quad \arctan (1 / v)=\sum_{j=0}^{149} \frac{(-1)^{j} v^{-2 j-1}}{2 j+1}+\mathcal{R}_{v} .
\]
The alternating-series bound gives \(\left|\mathcal{R}_{v}\right| \leq v^{-301} / 301<q^{-1}\) for both values of \(v\). Adding \(\left[-2 q^{-1}, 2 q^{-1}\right]\) to each arctangent enclosure before the linear combination is sufficient. These procedures also enclose \(p, R_{0}, x_{0}, l\) using their exact defining formulas.

To bound derivatives we use interval jets
\[
\left(F_{0}, F_{1}, F_{2}, F_{3}\right), \quad F_{j} \supseteq F^{(j)}(t) / j!.
\]
Addition, multiplication, inversion, logarithms, and square roots are performed as formal power series through degree three. For example, the product coefficient is \(\sum_{r=0}^{j} F_{r} G_{j-r}\), and the inverse coefficients follow recursively from the product being one. A variable on a radial interval \(T\) is represented by ( \(T, 1,0,0\) ); the resulting coefficients enclose its derivatives at every point of \(T\) on the chosen spline piece. At a single point, the leading interval encloses that point and the same derivative entries are used. After differentiation only the coefficients supported by the available derivative orders are used. The calculation below never requires a fourth derivative of a spline: third derivatives of \(B, D_{i}\) suffice for the second derivatives of \(f_{0}, e\) and for the radial quadrature errors.

For a differential equation \(Y^{\prime}=F(t, Y)\) with an enclosed value at the evaluation point, its jet coefficients are reconstructed in increasing order by
\[
Y_{j+1}=\frac{[F(t, Y)]_{j}}{j+1}, \quad 0 \leq j \leq 2 .
\]
Thus the enclosed value and the known differential equation supply the derivatives without numerical differentiation.

Spline polynomials are evaluated by interval Horner arithmetic. One may first translate a polynomial \(P(t)=\sum_{\ell=0}^{N} a_{\ell} t^{\ell}\) to the midpoint \(m\) of its leading interval:
\[
P(m+h)=\sum_{j=0}^{N}\left(\sum_{\ell=j}^{N}\binom{\ell}{j} a_{\ell} m^{\ell-j}\right) h^{j} .
\]
This is an exact polynomial identity, also for jets. It reduces interval widths without changing the spline or introducing an approximation; direct Horner evaluation remains a valid enclosure.

\subsection*{7.2 Coefficients and the radial table}

Retain the auxiliary mode 0 and modes \(1 \leq m \leq 38\). The two modes with exponent six remain separate in sums involving \(D_{i}\). Enclose each \(c_{m}\) by summing over \(|n|,|r| \leq D\), where \(D=256\) for \(m=1\) and \(D=48\) otherwise, and then adding the symmetric error in (6.1),
multiplied by \(a^{-k_{m}} / k_{m}\). The summands can be evaluated using only integers before that last factor: if \(k=k_{m}, A=2 n+r\), and \(N=n^{2}+n r+r^{2}\), then
\[
\operatorname{Re}(n+r / 2+i \sqrt{3} r / 2)^{-k}=\frac{\sum_{j=0}^{k / 2}(-1)^{j}\binom{k}{2 j} A^{k-2 j}\left(3 r^{2}\right)^{j}}{2^{k} N^{k}} .
\]
The pair \((0,0)\) is omitted. The resulting enclosure also tests \(\left|c_{1}\right|<1\).
The radial breakpoints are
\[
b, \quad p-.06, \quad p, \quad R_{0}, \quad R_{0}+.001, \quad R_{0}+.075, \quad l=R_{0}+.076 .
\]
Each intervening interval is subdivided by affine interpolation between its exact endpoints. For the first interval use \(n=\lfloor 8000(u-v)\rfloor+1\) subintervals, and for all later intervals use \(n=\lfloor 24000(u-v)\rfloor+1\), where \(v, u\) are its endpoints. In execution an outward upper bound on the product is used to choose \(n\), which can only add subdivisions. All true node positions are enclosed by the corresponding interval arithmetic. The length of every actual subinterval is bounded above in the calculation; these upper bounds are used in all error estimates.

For the fixed table, write \(\left[u_{i} / q, v_{i} / q\right]\) for the valid outward enclosure of its \(i\) th node, \(0 \leq i \leq m\). The interval constructor enforces \(u_{i} \leq v_{i}\), and the node arithmetic preserves this invariant. After appending the last node and before propagating any integral state, the program requires
\[
v_{i}<u_{i+1} \quad(0 \leq i<m) ;
\]
it throws an exception if a comparison fails. Thus, on a completed table construction, \(u_{i} \leq v_{i}<u_{i+1} \leq v_{i+1}\). Both endpoint arrays are strictly increasing, and the stored step interval is
\[
H_{i}=\left[\left(u_{i+1}-v_{i}\right) / q,\left(v_{i+1}-u_{i}\right) / q\right]
\]
with positive lower endpoint. This also justifies every division by \(H_{i}\) below. These facts concern the initialized table and its unchanged aligned node, point, and cell arrays in the fixed calculation.

On \(0<t \leq p-.06\), the truncated functions have the monomial form
\[
\widetilde{B}(t)=-\log t+\pi t^{2} / 2+\sum_{m=1}^{38} a_{m} t^{k_{m}}, \quad \widetilde{B}_{1}(t)=\pi t+\sum_{m=1}^{38} k_{m} a_{m} t^{k_{m}-1}, \quad a_{m}=(-1)^{m} c_{m} .
\]
For compact formulas introduce the finite list
\[
\left(e_{0}, v_{0}\right)=(2, \pi), \quad\left(e_{m}, v_{m}\right)=\left(k_{m}, k_{m} a_{m}\right) \quad(1 \leq m \leq 38) .
\]
This list indexes monomials of \(\widetilde{B}_{1}\), rather than the sector modes; its exponent \(e_{0}=2\) is unrelated to \(k_{0}=6\). The starting integrals, including their derivatives, are obtained from the exact identities
\[
\begin{aligned}
\widetilde{S}_{1}(t) & =\frac{t^{2}}{2}\left(\frac{1}{2}-\log t\right)+\frac{\pi}{8} t^{4}+\sum_{m=1}^{38} \frac{a_{m} t^{k_{m}+2}}{k_{m}+2}, \\
\widetilde{S}_{2}(t) & =-2 \sum_{i=0}^{38} \frac{v_{i} t^{e_{i}}}{e_{i}}+\sum_{i, j=0}^{38} \frac{v_{i} v_{j} t^{e_{i}+e_{j}}}{e_{i}+e_{j}}, \\
\widetilde{H}_{k}(t) & =\sum_{i=0}^{38} \frac{v_{i} t^{e_{i}}}{e_{i}+k} .
\end{aligned}
\]

In particular, the table starts propagation at the exact node \(p-.06\) with these values; preceding nodes and cells use (7.8) directly.

There is a useful exact simplification for the sector functions on this first interval. Since \(b_{m}(t)=0, D_{m}(t)=-a_{m} t^{k_{m}}\) and \(D_{0}(t)=0\), substitution in (5.9) cancels every nonconstant mode and gives \(H(r, \varphi)=\gamma(r)\) for \(r \leq t\). Equivalently, every \(Q_{i}\) vanishes. Direct radial integration gives
\[
f_{0}(t)=\left(\pi t^{2}-\frac{1}{2}\right) \log t-\frac{3 \pi^{2} t^{4}}{8}, \quad e(t)=0, \quad 0<t \leq p-.06 .
\]
Indeed,
\[
\int_{0}^{t} \gamma(r) r \mathrm{~d} r=-\frac{t^{2}}{2} \log t+\frac{t^{2}}{4}+\frac{\pi t^{4}}{8}, \quad \int_{0}^{t}{ }^{\text {ren }} \gamma^{\prime}(r)^{2} r \mathrm{~d} r=\log t-\pi t^{2}+\frac{\pi^{2} t^{4}}{4} .
\]
Combining these with the source and energy factors in the sector formula proves (7.9). The identity holds for the full infinite series as well as for every finite truncation. It may therefore replace the mode sums when evaluating \(f_{0}, e\) and their first two derivatives on the first interval, producing tighter enclosures. The full finite-mode values (7.8) at \(p-.06\) are still required to start the continuation of \(S_{1}, S_{2}, H_{k}\).

For a subsequent radial step \([v, u]\), propagate the integrals by
\[
\begin{aligned}
& \widetilde{S}_{1}(u)=\widetilde{S}_{1}(v)+\int_{v}^{u} r \widetilde{B}(r) \mathrm{d} r \\
& \widetilde{S}_{2}(u)=\widetilde{S}_{2}(v)+\int_{v}^{u}\left(-2 \widetilde{B}_{1}(r)+r \widetilde{B}_{1}(r)^{2}\right) \mathrm{d} r \\
& \widetilde{H}_{k}(u)=(v / u)^{k} \widetilde{H}_{k}(v)+\int_{v}^{u}(r / u)^{k} \widetilde{B}_{1}(r) \mathrm{d} r
\end{aligned}
\]
For each integrand \(Y\), the midpoint rule has the rigorous enclosure
\[
\int_{v}^{u} Y(r) \mathrm{d} r \in(u-v) Y((v+u) / 2)+\left[-\frac{(u-v)^{3}}{24} \sup _{[v, u]}\left|Y^{\prime \prime}\right|, \frac{(u-v)^{3}}{24} \sup _{[v, u]}\left|Y^{\prime \prime}\right|\right] .
\]
Midpoint values use point jets; second-derivative bounds use a jet whose leading interval contains \([v, u]\). The formula applies to weak second derivatives bounded almost everywhere as well.

For values inside a step, use the integral equations rather than the midpoint approximation. If \(T=[v, u]\) and \(h=u-v\), then
\[
\begin{aligned}
& \widetilde{S}_{j}(T) \subseteq \widetilde{S}_{j}(v)+[0, h] \operatorname{range}_{T} Y_{j}, \quad j=1,2, \\
& \widetilde{H}_{k}(T) \subseteq(v / T)^{k} \widetilde{H}_{k}(v)+\left[-h\left\|\widetilde{B}_{1}\right\|_{0, T}, h\left\|\widetilde{B}_{1}\right\|_{0, T}\right],
\end{aligned}
\]
where \(Y_{1}=r \widetilde{B}\) and \(Y_{2}=-2 \widetilde{B}_{1}+r \widetilde{B}_{1}^{2}\). For the last inclusion, \((r / t)^{k} \leq 1\) whenever \(v \leq r \leq t \leq u\). Recover the positive jet orders from
\[
\widetilde{S}_{1}^{\prime}=t \widetilde{B}, \quad \widetilde{S}_{2}^{\prime}=-2 \widetilde{B}_{1}+t \widetilde{B}_{1}^{2}, \quad \widetilde{H}_{k}^{\prime}=\widetilde{B}_{1}-k \widetilde{H}_{k} / t .
\]
Substitution into (5.11) produces both node enclosures and cell enclosures of the ordered six-tuple
\[
\left(\widetilde{f}_{0}, \widetilde{f}_{0}^{\prime}, \widetilde{f}_{0}^{\prime \prime}, \widetilde{e}, \widetilde{e}^{\prime}, \widetilde{e}^{\prime \prime}\right) .
\]
No numerical differentiation of table values is used.
Separately, subdivide each interval in (7.6) into steps of length at most .00022. Direct interval jets for \(\widetilde{B}_{1}\) and \(\widetilde{D}_{i}\) test the two finite-core inequalities (6.5). Together with \(\left|c_{1}\right|<1\),
these are the finite premises of the truncation analysis; their verification does not use any infinite-mode error bound. Only after these tests pass is (6.10) invoked.

The spline data are \(C^{2}\) and have bounded one-sided third derivatives. Accordingly \(f_{0}, e\) are \(C^{1}\) with locally bounded weak second derivatives on \((b, \infty)\). A radial cell uses its own spline formula at its endpoints; either one-sided second derivative is valid for its interior. When a query meets a knot, the hull includes both adjacent cells. Thus no jump of a second derivative is mistaken for global classical differentiability.

\subsection*{7.3 Queries for the infinite-mode functions}

Let \(\epsilon=\left[-10^{-11}, 10^{-11}\right]\), and let \(T\) be a valid outward enclosure of the queried true radii. In the fixed production calls every such radius is at least \(b\), although \(T\) may extend below \(b\). For derivatives, take the componentwise hull of (7.14) over every radial cell meeting \(T\) and add \(\epsilon\) to each component. By (6.10), this encloses the full infinite-mode tuple \(\left(f_{0}, f_{0}^{\prime}, f_{0}^{\prime \prime}, e, e^{\prime}, e^{\prime \prime}\right)\) at every queried true radius in \(T \cap[b, l]\). The exact continuation below covers queried true radii at least \(l\). Here is the cell-selection argument for the implementation. In integer endpoint units write the valid query as \(\left[a, b^{\prime}\right]\), let \(j\) be the first index with \(v_{j} \geq a\), and let \(k\) be the first index with \(u_{k}>b^{\prime}\), using \(m+1\) if either index is absent. The closed envelope of cell \(i\) is \(\left[u_{i}, v_{i+1}\right]\). It meets \(\left[a, b^{\prime}\right]\) exactly when \(v_{i+1} \geq a\) and \(u_{i} \leq b^{\prime}\). By the ordering proved above, these conditions are equivalent to \(i \geq j-1\) and \(i<k\). Therefore the binary searches on the upper and lower endpoint arrays select exactly
\[
\mathrm{im}=\max (0, j-1) \leq i<\min (m, k)=\mathrm{ix} .
\]
The non-strict intersection inequalities include both cells at a shared endpoint. Every true cell meeting the query lies in its envelope and is therefore selected; any extra cells only widen the hull. This is a statement about the fixed initialized table, not a general-purpose lookup interface.

For a query requiring values alone, improve the enclosure by linear interpolation of the endpoint values. On a radial cell \([v, u]\) put
\[
X=[0,1] \cap \frac{T-v}{u-v}, \quad L_{Y}(T)=Y(v)+X(Y(u)-Y(v)), \quad Y=\widetilde{f}_{0}, \widetilde{e} .
\]
An empty intersection is discarded. The interpolation error is
\[
\left|Y(t)-L_{Y}(t)\right| \leq \frac{(u-v)^{2}}{8} \sup _{[v, u]}\left|Y^{\prime \prime}\right| .
\]
The cell enclosure supplies the derivative bound. Add this symmetric error and \(\epsilon\), then take the hull over all relevant cells. Shared coefficient uncertainties need not be independent: interval operations enclose all their possible values and hence also their correlated exact values. In particular, the positive stored interval \(H_{i}\) contains the true step \(u-v\), so outward evaluation of the quotient defining \(X\) contains the normalized coordinate of every true queried point in that cell. Intersecting with [0, 1] cannot discard such a point.

Queries that meet \([l, \infty)\) also include the exact continuation (6.11). Enclose its two constants by the last node value plus \(\epsilon\) and by
\[
B(l) \in-\log R_{0}+\pi R_{0}^{2} / 2+\sum_{m=1}^{38} V_{m}\left(R_{0}\right)+\epsilon .
\]
Thus the continuation contributes the tuple
\[
\left(f_{0}(l)-\pi B(l)\left(T^{2}-l^{2}\right),-2 \pi B(l) T,-2 \pi B(l), 0,0,0\right) .
\]

Using the entire query interval in this expression is conservative even if it extends below \(l\), since the relevant exterior subset is contained in it. This rule propagates the constant uncertainties through the exact formula and asserts no radius-independent error on the unbounded tail.

\subsection*{7.4 Enclosing the calibrated constants}

We evaluate the exact integrals defining \(\lambda\) in (5.16). Put \(s_{0}=.01\) and \(t(s)=\sqrt{p^{2}+s^{2}}\). Taylor's formula at \(p\) removes the apparent division by zero in the first integral. Specifically,
\[
\begin{aligned}
\int_{0}^{s_{0}} p \frac{f_{0}(t(s))-f_{0}(p)}{s^{2}} \mathrm{~d} s \in & f_{0}^{\prime}(p)\left(\frac{s_{0}}{2}-\frac{s_{0}^{3}}{24 p^{2}}+\left[0, \frac{s_{0}^{5}}{80 p^{4}}\right]\right) \\
& +\frac{s_{0}^{3}}{6}\left[\frac{p}{\left(\sqrt{p^{2}+s_{0}^{2}}+p\right)^{2}}, \frac{1}{4 p}\right] \operatorname{range}_{\left[p, t\left(s_{0}\right)\right]} f_{0}^{\prime \prime} .
\end{aligned}
\]
Indeed, \(t-p=s^{2} /(t+p)\), while
\[
\frac{p}{t+p}=\frac{1}{2}-\frac{s^{2}}{8 p^{2}}+\left[0, \frac{s^{4}}{16 p^{4}}\right] .
\]
The quadratic Taylor remainder of \(f_{0}\) supplies the second line of (7.18). The derivative range comes from the radial cells with the infinite-mode error added.

The implementation obtains this range by a direct cell scan over \(\left[p, t\left(s_{0}\right)\right]\), and obtains the derivative bounds below by a second direct scan over \(\left[p, R_{0}\right]\). Both use the same closed-cell selection rule, with outward endpoint bounds, but neither adds the exterior formula. This is sufficient here: \(p^{4}=1 / 12\) gives \(p>1 / 2>b, x_{0}=R_{0} / 2>s_{0}\), and
\[
t\left(x_{0}\right)=\sqrt{p^{2}+\left(R_{0} / 2\right)^{2}}=R_{0}<l .
\]
Hence both true scan domains are contained in the finite table \([b, l]\). A nonempty scan alone would not justify a query extending beyond that table.

On \(\left[s_{0}, x_{0}\right]\) integrate \(p\left(f_{0}(t(s))-f_{0}(p)\right) / s^{2}\) by a midpoint sum with 45000 equal steps. Integrate \(e(t(s)) / p\) on \(\left[0, x_{0}\right]\) by a separate midpoint sum with 45000 equal steps. Obtain integer upper bounds
\[
C \geq \sup _{\left[p, R_{0}\right]}\left|f_{0}^{\prime}\right|, \quad C^{\prime} \geq \sup _{\left[p, R_{0}\right]}\left|f_{0}^{\prime \prime}\right|, \quad E \geq \sup _{\left[p, R_{0}\right]}\left|e^{\prime}\right|, \quad E^{\prime} \geq \sup _{\left[p, R_{0}\right]}\left|e^{\prime \prime}\right|
\]
from the cell enclosures plus \(\epsilon\). The two integrands have second derivatives bounded respectively by
\[
\frac{C^{\prime}}{p}+\frac{8 C}{s_{0}^{2}}, \quad \frac{E^{\prime}}{p}+\frac{E}{p^{2}} .
\]
For the first bound, set \(V=f_{0}(t(s))-f_{0}(p)\); then
\[
|V| \leq C s^{2} /(2 p), \quad V^{\prime \prime}=f_{0}^{\prime \prime}(t)(s / t)^{2}+f_{0}^{\prime}(t) p^{2} / t^{3},
\]
and differentiate \(p V / s^{2}\) twice. The resulting terms are \(p\left(V^{\prime \prime} / s^{2}-4 V^{\prime} / s^{3}+6 V / s^{4}\right)\), bounded by the first expression in (7.19). The second follows by twice differentiating \(e(t(s)) / p\). For an interval of length \(L\) and equal step length \(h\), add the symmetric error \(L h^{2} \sup \left|Y^{\prime \prime}\right| / 24\) to each complete midpoint sum. Together with (7.18), the endpoint terms and the factors in (5.16), this encloses \(\lambda\). The same formula then encloses \(\mu\).

To enclose \(K=2 \int_{0}^{x_{0}} G(p, s) \mathrm{d} s\), choose an integer \(n\) and equal steps of length \(h=x_{0} / n \leq\) .0001, and use their midpoint sum. Independently enclose \(G_{s s}(p, s)\) on a partition with step length at most .0002. If \(h\) is the midpoint step length and \(L_{K}\) bounds this second derivative, the enclosure is
\[
K \in 2\left(\sum_{j} h G\left(p, s_{j}\right)+\left[-x_{0} h^{2} L_{K} / 24, x_{0} h^{2} L_{K} / 24\right]\right) .
\]
The factor two multiplies both the sum and its error.
The first sign tests are
\[
\begin{gathered}
-6.731<\lambda<-6.729, \quad K<0, \\
f_{0}(l)-\lambda l^{2} / 2-\mu>0, \quad-\pi B(l)-\lambda / 2>0 .
\end{gathered}
\]
Each strict inequality is accepted only when the corresponding interval endpoint proves it. The bound on \(\lambda\) also serves as a check on the normalization. The last two signs and (6.11) give
\[
f(t)=f(l)+(-\pi B(l)-\lambda / 2)\left(t^{2}-l^{2}\right)>0, \quad G(d, s)>0 \quad \text { if } t=\sqrt{d^{2}+s^{2}} \geq l .
\]
Here \(e(t)=0\) and \(d / t^{2}>0\).

\subsection*{7.5 The compact rectangle and its derivative bounds}

Because \(l<.697\) and \(\sqrt{b^{2}+.65^{2}}>l\), the signs (7.22) reduce the remaining work to
\[
\mathcal{D}=[b, .697] \times[0, .65] .
\]
For \(d \geq .697, G(d, s)>0\) for every \(s \geq 0\) and \(g_{d}(x) \geq 0\). For \(d \geq b\) and \(x \geq .65\), the primitive is increasing in \(x\). The negative part of \(G\) vanishes for \(s \geq .65\).

We obtain derivatives of \(G\) by differentiating its defining formula, using the full radial query enclosures. The following identities specify all needed factors. Put
\[
t=\sqrt{d^{2}+s^{2}}, \quad A=d / t^{2}, \quad Z=-s^{2} /\left(d t^{2}\right)=A-1 / d, \quad r_{d}=d / t, \quad r_{s}=s / t,
\]
and write \(f^{\prime}=f_{0}^{\prime}-\lambda t, f^{\prime \prime}=f_{0}^{\prime \prime}-\lambda\). Then
\[
\begin{aligned}
A_{d} & =\left(1-2 d^{2} / t^{2}\right) / t^{2}, & Z_{d} & =A_{d}+1 / d^{2}, \\
A_{s} & =-2 d s / t^{4}, & Z_{s} & =A_{s}, \\
A_{d d} & =2 d\left(d^{2}-3 s^{2}\right) / t^{6}, & Z_{d d} & =A_{d d}-2 / d^{3}, \\
A_{s s} & =-2 d / t^{4}+8 d s^{2} / t^{6}, & Z_{s s} & =A_{s s} .
\end{aligned}
\]
For \(v=d\) or \(v=s\) let \(r_{v}\) have the meaning above. The derivative formulas are
\[
\begin{aligned}
G_{v}= & A_{v} f+A f^{\prime} r_{v}+Z_{v} e+Z e^{\prime} r_{v}, \\
G_{v v}= & A_{v v} f+2 A_{v} f^{\prime} r_{v}+A\left(f^{\prime \prime} r_{v}^{2}+f^{\prime}\left(1-r_{v}^{2}\right) / t\right) \\
& +Z_{v v} e+2 Z_{v} e^{\prime} r_{v}+Z\left(e^{\prime \prime} r_{v}^{2}+e^{\prime}\left(1-r_{v}^{2}\right) / t\right) .
\end{aligned}
\]
These formulas hold on each smooth piece and almost everywhere across the radial knots. No mixed second derivative of \(G\) is needed.

Partition both sides of (7.23) into intervals of length at most .0008. Interval substitution in (7.25) on every closed rectangle supplies global upper bounds
\[
L_{1} \geq\left\|G_{d}\right\|_{\infty, \mathcal{D}}, \quad L_{2} \geq\left\|G_{s}\right\|_{\infty, \mathcal{D}}, \quad L_{3} \geq\left\|G_{d d}\right\|_{\infty, \mathcal{D}}, \quad L_{4} \geq\left\|G_{s s}\right\|_{\infty, \mathcal{D}} .
\]
The value-only interpolation is not used to obtain these derivative bounds.

\subsection*{7.6 The primitive away from its stationary point}

Let
\[
\mathcal{D}_{0}=[.52528, .54930] \times[.29420, .32621] .
\]
Its interior contains \(\left(p, x_{0}\right)\). To verify the primitive bound on the complement, partition the \(d\) interval at the two vertical sides of \(\mathcal{D}_{0}\), and partition the \(s\) interval at its two horizontal sides. Subdivide these pieces into steps with maximal lengths
\[
D_{h} \leq .00019, \quad S_{h} \leq .00018 .
\]
Every cell therefore lies either in \(\mathcal{D}_{0}\) or outside its interior. For each \(d\) node, form successive midpoint sums from 0 to every \(x\) node, using the actual step lengths:
\[
Q(d, x)=\sum_{\left[s_{j}, s_{j+1}\right] \subseteq[0, x]}\left(s_{j+1}-s_{j}\right) G\left(d, \frac{s_{j}+s_{j+1}}{2}\right) .
\]
The sum at \(x=0\) is zero and is tested as well. The value queries in Section 7.3 may be used here. At every node outside the interior of \(\mathcal{D}_{0}\), enclose \(2 Q(d, x)-K\) and let \(m_{*}\) be a lower bound for all these enclosures.

The quadrature error at grid nodes is bounded by \(E_{0}\), and the additional interpolation error between nodes by \(E_{I}\), where
\[
E_{0}=\frac{2(.65) S_{h}^{2} L_{4}}{24}, \quad E_{I}=\frac{2\left(D_{h}^{2}(.65) L_{3}+S_{h}^{2} L_{2}\right)}{8},
\]
Indeed, the bilinear interpolation estimate follows from
\[
\partial_{d}^{2}\left(2 g_{d}(x)-K\right)=2 \int_{0}^{x} G_{d d}(d, s) \mathrm{d} s, \quad \partial_{x}^{2}\left(2 g_{d}(x)-K\right)=2 G_{s}(d, x) .
\]
Apply the one-dimensional interpolation error in each variable successively; the resulting bounds add and require no mixed derivative. Thus the finite assertion
\[
m_{*}-E_{0}-E_{I}>0
\]
proves \(2 g_{d}(x)>K\) throughout \(\mathcal{D} \backslash \operatorname{int} \mathcal{D}_{0}\). All the derivative estimates are weak derivative estimates, so the same conclusion holds when a quadrature segment or rectangle crosses a radial knot.

\subsection*{7.7 The negative part on the whole rectangle}

At every \(d\) node, including those between the vertical sides of \(\mathcal{D}_{0}\), use the same \(s\) partition to enclose
\[
N(d)=\sum_{j}\left(s_{j+1}-s_{j}\right) \max \left\{0,-G\left(d, \frac{s_{j}+s_{j+1}}{2}\right)\right\} .
\]
Let \(N_{*}\) be an upper bound for all these sums. The function \(y \mapsto \max \{0,-y\}\) is 1-Lipschitz. On a subinterval of length \(h\), its midpoint error is therefore at most \(L_{2} h^{2} / 4\) : integrate \(L_{2}\left|s-s_{\text {mid }}\right|\). Summing the errors gives at most \(.65 S_{h} L_{2} / 4\). Every \(d\) lies within \(D_{h} / 2\) of a node; changing \(d\) to that node changes the integral by at most \(.65 D_{h} L_{1} / 2\). Consequently the assertion
\[
N_{*}+K+.65\left(\frac{S_{h} L_{2}}{4}+\frac{D_{h} L_{1}}{2}\right)<0
\]
proves
\[
\int_{0}^{.65} \max \{0,-G(d, s)\} \mathrm{d} s<-K \quad(b \leq d \leq .697) .
\]
Together with (7.22), this gives the entire negative-part inequality in (5.18).

\subsection*{7.8 Convexity in the stationary rectangle}

It remains to prove the primitive inequality on \(\mathcal{D}_{0}\). Partition its \(d\) interval into steps of length at most .00004. Partition [0, .32621] into steps of length at most .00008, including . 29420 as a node. The accumulation in \(s\) must begin at zero even though the Hessian is tested only above .29420.

For a \(d\) interval \(D\) and an \(s\) interval \(S_{j}\), use the full derivative queries to enclose
\[
F_{1}\left(D, S_{j}\right) \supseteq G_{d d}\left(D, S_{j}\right), \quad F_{2}\left(D, S_{j}\right) \supseteq G_{d}\left(D, S_{j}\right), \quad F_{3}\left(D, S_{j}\right) \supseteq G_{s}\left(D, S_{j}\right) .
\]
For a cell \(D \times S_{j}\) meeting \(\mathcal{D}_{0}\), enclosures of the three Hessian entries of \((d, x) \mapsto g_{d}(x)\) are
\[
\begin{aligned}
A_{j} & =\sum_{i<j}\left|S_{i}\right| F_{1}\left(D, S_{i}\right)+\left[0,\left|S_{j}\right|\right] F_{1}\left(D, S_{j}\right), \\
B_{j} & =F_{2}\left(D, S_{j}\right), \quad C_{j}=F_{3}\left(D, S_{j}\right) .
\end{aligned}
\]
The first line is direct interval integration, not midpoint quadrature: it bounds both the completed subintervals and the partial final subinterval. Test, on every such cell, that
\[
\inf A_{j}>0, \quad \inf C_{j}>0, \quad \inf \left(A_{j} C_{j}-B_{j}^{2}\right)>0 .
\]
Interval multiplication encloses the determinant even when its factors are correlated. These inequalities imply positive definiteness, and in particular positive semidefiniteness, of the Hessian almost everywhere on \(\mathcal{D}_{0}\).

The function \((d, x) \mapsto g_{d}(x)\) belongs to \(W^{2, \infty}\) on a neighbourhood of this rectangle. To justify the passage from Hessian bounds to convexity, mollify on each smaller interior rectangle: the mollified Hessian is positive semidefinite, so the mollified functions are convex. Local uniform convergence proves convexity in the interior, and continuity includes the boundary. By Lemma 5.2, \(\left(p, x_{0}\right)\) is an interior stationary point. Hence
\[
2 g_{d}(x) \geq 2 g_{p}\left(x_{0}\right)=K \quad\left((d, x) \in \mathcal{D}_{0}\right) .
\]
This step uses the exact stationary point and does not infer convexity or stationarity from sampled function values.

\subsection*{7.9 Finite assertions and the scalar conclusion}

For clarity, the finite procedure has the following fixed parameters and obligations.

\begin{tabular}[t]{|l|l|}
\hline Quantity & Parameter or required assertion \\
\hline Arithmetic & Denominator \(2^{144}\), jet order 3 \\
\hline Retained modes & \(i=0,1, \ldots, 38\) \\
\hline Coefficient squares & \(D=256\) for \(m=1, D=48\) otherwise \\
\hline Core mesh & At most . 00022 on each spline interval \\
\hline Core assertions & \(\left|c_{1}\right|<1\) and (6.5) \\
\hline Radial table & Densities 8000 and 24000 as specified above \\
\hline Radial node ordering & Strict separation (7.7) at every adjacent pair \\
\hline \(\lambda\) integrals & 45000 midpoint steps each; \(s_{0}=.01\) \\
\hline \(K\) integral & Steps at most .0001; derivative mesh . 0002 \\
\hline Exterior signs & All assertions in (7.21) \\
\hline Global derivative mesh & At most . 0008 in both coordinates \\
\hline Outer and negative-part mesh & \(D_{h} \leq .00019, S_{h} \leq .00018\) \\
\hline Outer and negative-part assertions & (7.29), (7.30) \\
\hline Hessian mesh & \(d\) steps .00004, \(s\) steps . 00008 or smaller \\
\hline Hessian assertions & (7.32) on every cell \\
\hline
\end{tabular}

Proposition 7.1 (Meaning of the finite assertions). Apply the outward interval procedure specified in this section to the radial data (5.7), retaining modes 0 through 38, with the parameters in the table. If every listed assertion holds, its enclosures establish the finite-core premise (6.5), the exterior positivity (7.22), the primitive bound outside the interior of \(\mathcal{D}_{0}\), the negative-part bound for every \(d \geq b\), and the convexity bound (7.33), all for the exact infinite-mode functions.

Proof. The coefficient sum and its lattice tail enclose each retained coefficient. The direct core tests concern only finitely many modes, so they imply the premise needed for (6.10). Equations (7.8)-(7.13) and the midpoint bound prove the node and cell table enclosures by induction through every radial step. The node-separation guard supplies the positive steps and ordered search arrays used by the table and query arguments. The query rules then enclose the exact infinite-mode functions and their first two derivatives, including the constant-region continuation.

The origin expansion and midpoint errors prove the enclosures of \(\lambda, \mu, K\). The signs (7.21) imply the positive tail. The derivative bounds, quadrature errors and bilinear interpolation prove the outer primitive assertion; the Lipschitz estimate proves the negative-part assertion. Finally, (7.31) encloses the complete Hessian, whose positivity and exact stationarity give (7.33). Every stage uses only enclosures established before that stage. \(\square\)

Finite bounds. The program certificate.cpp implements this procedure using core.hpp and grids.hpp. All three files and an execution wrapper are included in the verification directory. One completed guarded run is documented in verification/README.md, which binds the code and formula hashes, run metadata, saved integer pairs, and their interpretation below. The wrapper compiles and runs the computation; it does not read the TeX manuscript. The source-to-code and analytic correspondences are separate arguments. The interval denominator is \(2^{144}\). The table gives outward-rounded projections, while interval assertions use uncoarsened endpoints.

\begin{tabular}[t]{|l|l|}
\hline Quantity & Recorded projection \\
\hline \(\lambda\) & [-6.7300312, -6.7300275] \\
\hline \(\mu\) & [.4138830, .4138838] \\
\hline \(K\) & [-.0034823, -.0034809] \\
\hline \(B(l)\) & [1.0464643, 1.0464644] \\
\hline \(f_{0}(l)\) & [-1.2135966, -1.2135965] \\
\hline \(f(l)\) & [.0044755, .0044772] \\
\hline \(-\pi B(l)-\lambda / 2\) & [.0774490, .0774509] \\
\hline \(m_{*}-E_{0}-E_{I}\) & \(\geq .0000120\) \\
\hline Negative-part left side of (7.30) & \(\leq-.0004585\) \\
\hline \(g_{d d}\) on \(\mathcal{D}_{0}\) & \(\geq 1.0529222\) \\
\hline \(g_{x x}\) on \(\mathcal{D}_{0}\) & \(\geq .0128335\) \\
\hline \(\operatorname{det} \nabla^{2} g\) on \(\mathcal{D}_{0}\) & \(\geq .0086252\) \\
\hline
\end{tabular}
Here the determinant is enclosed on each individual rectangle before the bounds are combined; it is not computed from separately combined entry ranges. The global derivative bounds, rounded outwards for display, are
\[
L_{1} \leq 7.4636170, \quad L_{2} \leq 2.5091315, \quad L_{3} \leq 143.7890461, \quad L_{4} \leq 315.1489689 .
\]
These derivative numbers are projections of the computed hulls, not separate executable threshold assertions. For the identified sources, under the documented runtime assumptions,
the completed run verifies the listed finite assertions using uncoarsened interval endpoints. Proposition 7.1 explains why these assertions imply the required bounds for the exact infinite-mode functions: the interval formulas and range-coverage arguments identify the quantities enclosed, while the analytic truncation estimates supply the omitted modes. Neither the rounded table nor the execution record alone supplies those mathematical correspondences.

Theorem 7.2 (Scalar inequalities from the finite verification). The exact constants and functions of (5.16) and (5.14) satisfy
\[
K<0, \quad 2 g_{d}(x) \geq K \quad(d \geq b, x \geq 0), \quad \int_{0}^{\infty} \max \{0,-G(d, s)\} \mathrm{d} s \leq-K \quad(d \geq b) .
\]
Proof. The documented finite verification and the correspondences just established supply the hypotheses of Proposition 7.1. The first assertion is part of (7.21). The outer-grid assertion and (7.33) cover all of \(\mathcal{D}\). For \(d \in[b, .697]\) the positive tail makes the primitive increasing after \(x=.65\), so the primitive bound extends to every \(x \geq 0\). For \(d \geq .697, G(d, s)>0\) for all \(s \geq 0\), whence \(g_{d}(x) \geq 0>K / 2\). The negative-part estimate follows from (7.30) on the rectangle; its integrand vanishes outside the rectangle by (7.22). These are exactly (5.18). \(\square\)

\section*{8 The finite-torus and whole-plane bounds}

We now apply the geometric comparison to the certified scalar bounds, then pass from square tori to the plane. The square-torus conclusion of Proposition 4.5 already incorporates the separation of minimizers and the passage to arbitrary configurations.

Proof of Theorem 1.2. The radial data of Section 5 satisfy (4.3)-(4.4) with lower distance \(d_{0}=b=28209 / 100000\). Theorem 7.2 gives \(K<0\) and both bounds in (5.18). By Lemma 4.4 at \(d_{0}=b\) and the primitive identity (5.15), these bounds give (4.14) for every sector with \(d \geq b\), including the signed endpoint cases.

Since \(b<1 /(2 \sqrt{\pi})=d_{*}\), as follows from \(\pi<3.1416\), the square-torus conclusion of Proposition 4.5 applies. For every \(n \geq 2\) and every configuration of \(n\) distinct points it gives, using the exact triangular calibration (5.17),
\[
\mathcal{W}_{n}(h) \geq n(6 K+\lambda+2 \pi \mu)=n W\left(E_{\triangle}\right) .
\]
No separation hypothesis is imposed on this configuration. The same proposition gives the energy penalty \(n|c|^{2} / 2\) for a constant harmonic component and preserves the bound under a fixed orthogonal rotation. \(\square\)

Proof of Theorem 1.1. The periodic triangular field belongs to the admissible class and has finite energy by Lemmas 2.1 and 2.3. Thus \(C=W\left(E_{\triangle}\right)\) is a finite real number. Apply Proposition 2.4 to Theorem 1.2 with this \(C\). It gives the lower bound for every field in the stated admissible class and for each fixed cutoff family (1.1). The triangular field attains the lower bound. \(\square\)

The comparison establishes the minimum of this logarithmic renormalized energy. It does not classify all configurations having that energy per unit area. In particular it supplies no uniqueness or defect-exclusion assertion.

\subsection*{8.1 The spherical logarithmic-energy constant}

Proof of Corollary 1.3. Write \(\mathcal{A}_{m}^{\mathrm{BS}}\) and \(W_{\text {ball }}\) for the admissible class and ball-cutoff energy of Bétermin and Sandier [1, Definitions 2.1-2.4]. Their fields satisfy \(\operatorname{div} E=2 \pi\left(\nu_{\Lambda}-m\right)\) and \(\operatorname{curl} E=0\), with the same charge-growth condition and local puncture functional as here. At \(m=1\) the admissible class is our \(\mathcal{A}_{1}\); the local integrability conventions agree by Lemma 2.1. The outer average, however, is over centered balls rather than squares.

The component rotation \(j \mapsto F=\left(j_{2},-j_{1}\right)\) is a bijection from \(\mathcal{C}_{1}\) to \(\mathcal{A}_{1 /(2 \pi)}^{\mathrm{BS}}\) and preserves the local energy. Thus (2.2) identifies \(M\) with \(\min _{\mathcal{A}_{1 /(2 \pi)}^{\mathrm{BS}}} W_{\text {ball }}\). The scaling formula [1, equation (2.4)] gives
\[
\min _{\mathcal{A}_{1}^{\mathrm{BS}}} W_{\text {ball }}=2 \pi\left(M-\frac{1}{4} \log (2 \pi)\right) .
\]
Lemma 2.2 bounds every square-cutoff energy \(W(E)\) below by the right-hand side. Conversely, periodic averaging applied to the scaled square-periodic sequence in the proof of Proposition 2.4 shows that its square-cutoff energies converge to that value. Theorem 1.1 therefore identifies it with \(W\left(E_{\triangle}\right)\). This uses the common ball and square minimum in (2.2), not equality of those two energies for an arbitrary field. Lemma 2.3 does give equality for the periodic field \(E_{\Delta}\), so this covolume-one triangular field attains the minimum in (8.1). Its value also agrees with the periodic lattice notation in Bétermin and Sandier: replacing their gradient \(\nabla H_{\Lambda}\) by the admissible field \(-\nabla H_{\Lambda}\) leaves the local squared-norm functional unchanged.

Theorem 1.5 of [1] gives the form of (1.7) with \(C\) in place of \(C_{\mathrm{BHS}}\), where
\[
C=\frac{1}{\pi} \min _{\mathcal{A}_{1}^{\mathrm{BS}}} W_{\text {ball }}+\frac{1}{2} \log \pi+\log 2,
\]
and states that \(C=C_{\text {BHS }}\) exactly when the density-one triangular lattice attains this minimum. Its energy is precisely the ordered-pair sum on the unit sphere in \(\mathbb{R}^{3}\) used here. In particular, the \(-n(n-1) \log 2\) term in its passage from the radius-1/2 sphere to the unit sphere contributes both \(-n^{2} \log 2\) and \(+n \log 2\); no further pair-counting or radius factor is needed. The equality clause now gives (1.8) and proves the corollary. \(\square\)

\section*{A Supplementary coefficient and tail estimates}

The proof uses the coefficient enclosures and omitted-mode estimates in Sections 6 and 7. This appendix records an independent integer recurrence for the same finite coefficient sums and alternative exact bounds for the same omitted-mode series. These arguments are supplementary: they do not add a hypothesis to the scalar theorem or replace the analytic derivative bounds and finite retained-mode premises used there.

\section*{A. 1 An independent recurrence for the lattice coefficients}

Fix integers \((n, q) \neq(0,0)\) and write
\[
A=2 n+q, \quad N=n^{2}+n q+q^{2}, \quad \zeta=A+i \sqrt{3} q, \quad w=\frac{\zeta}{2} .
\]
Thus \(w=n+q / 2+i \sqrt{3} q / 2, N=|w|^{2}>0\), and \(|\zeta|^{2}=4 N\). A point of the covolume-one triangular lattice is \(a w\), where \(a=\sqrt{2 / \sqrt{3}}\). For \(m \geq 0\), put
\[
r_{m}(n, q)=\operatorname{Re}\left(\zeta^{6 m}\right) .
\]

The two numbers \(u=\zeta^{6}\) and \(v=\bar{\zeta}^{6}\) have
\[
u+v=2 r_{1}, \quad u v=(4 N)^{6},
\]
and hence satisfy \(X^{2}-2 r_{1} X+(4 N)^{6}=0\). Multiplying this equation by \(u^{m-1}\) and \(v^{m-1}\), respectively, and adding gives the integer recurrence
\[
\begin{aligned}
r_{0} & =1, \\
r_{1} & =A^{6}-45 A^{4} q^{2}+135 A^{2} q^{4}-27 q^{6}, \\
r_{m+1} & =2 r_{1} r_{m}-(4 N)^{6} r_{m-1} \quad(m \geq 1) .
\end{aligned}
\]
Here all the quantities on the right are integers. This proves the recurrence for every individual lattice point, without a numerical approximation to a complex power.

The binomial theorem identifies its numerator exactly. Since only even powers of \(i \sqrt{3} q\) have nonzero real part,
\[
r_{m}(n, q)=\sum_{j=0}^{3 m}(-1)^{j}\binom{6 m}{2 j} A^{6 m-2 j}\left(3 q^{2}\right)^{j} .
\]
This is the numerator in (7.5), after writing \(q\) for its second integer coordinate. Indeed, \(w^{-6 m}=\bar{w}^{6 m} / N^{6 m}\), and therefore
\[
\operatorname{Re}\left(w^{-6 m}\right)=\frac{r_{m}(n, q)}{2^{6 m} N^{6 m}}=\frac{r_{m}(n, q)}{\left(64 N^{6}\right)^{m}} .
\]
Thus the recurrence and the binomial expression agree for every point and every mode, not only for a selected finite list of comparisons.

Grouping by the norm. For a positive integer \(D\), let
\[
\mathcal{Q}_{D}=\left\{(n, q) \in \mathbb{Z}^{2}:|n|,|q| \leq D,(n, q) \neq(0,0)\right\}, \quad R_{m, N}(D)=\sum_{\substack{(n, q) \in \mathcal{Q}_{D} \\ n^{2}+n q+q^{2}=N}} r_{m}(n, q) .
\]
After forming the numerator for each point, one may combine the equal denominators in (A.3):
\[
\sum_{(n, q) \in \mathcal{Q}_{D}} \operatorname{Re}\left(w^{-6 m}\right)=\sum_{N \geq 1} \frac{R_{m, N}(D)}{\left(64 N^{6}\right)^{m}} .
\]
Only finitely many positive norms occur. It is important that the recurrence precede this grouping. For fixed \(D\), summing (A.1) over a norm shell gives
\[
R_{m+1, N}(D)=2 \sum_{\substack{(n, q) \in \mathcal{Q}_{D} \\ n^{2}+n q+q^{2}=N}} r_{1}(n, q) r_{m}(n, q)-(4 N)^{6} R_{m-1, N}(D) .
\]
In general the first sum cannot be replaced by one value of \(r_{1}\) times \(R_{m, N}(D)\). For example, \((7,0)\) and \((5,3)\) both have \(N=49\), but their respective values of \(r_{1}\) are 7529536 and -4912064. One may apply the recurrence either pointwise or within groups having the same pair \(\left(N, r_{1}\right)\), and only then combine all terms of a common norm.

For the finite coefficient enclosures, take \(D=256\) when \(m=1\) and \(D=48\) when \(2 \leq m \leq 38\). The omitted dimensionless sum has absolute value at most
\[
E_{m, D}=8(4 / 3)^{3 m} \frac{D^{2-6 m}}{6 m-2}
\]
by (6.1). The coefficient \(c_{m}\) is consequently enclosed by adding \(\left[-E_{m, D}, E_{m, D}\right]\) to the finite sum in (A.4) and then multiplying by the positive factor \(a^{-6 m} /(6 m)\). The square and its omitted tail are unchanged by grouping.

Complex pairs and interval containment. The finite calculation may instead keep both real components. Write
\[
\zeta^{6}=r_{1}+i \sqrt{3} s_{1}, \quad s_{1}=6 A^{5} q-60 A^{3} q^{3}+54 A q^{5} .
\]
The multiplication rule
\[
(x+i \sqrt{3} y)\left(x^{\prime}+i \sqrt{3} y^{\prime}\right)=\left(x x^{\prime}-3 y y^{\prime}\right)+i \sqrt{3}\left(x y^{\prime}+y x^{\prime}\right)
\]
shows that, starting from \(\left(x_{0}, y_{0}\right)=(1,0)\),
\[
\left(x_{m+1}, y_{m+1}\right)=\left(x_{m} r_{1}-3 y_{m} s_{1}, x_{m} s_{1}+y_{m} r_{1}\right)
\]
represents \(\zeta^{6(m+1)}\) exactly. In particular \(x_{m}=r_{m}\) and its real component obeys (A.1). This is the complex-pair recursion used in the finite calculation, again applied per point before norm grouping. The half square \(n>0\), or \(n=0\) and \(q>0\), contains one point of each pair \((n, q),(-n,-q)\). Because \(6 m\) is even, the two real numerators agree, which justifies doubling each half-square contribution.

For completeness, grouping also explains an interval containment relation. At fixed denominator \(Q=2^{144}\), let
\[
\mathcal{I}_{Q}(x)=\left[\frac{\lfloor Q x\rfloor}{Q}, \frac{\lceil Q x\rceil}{Q}\right] \quad(x \in \mathbb{Q}) .
\]
For any finite rational list \(x_{1}, \ldots, x_{h}\), the elementary inequalities
\[
\left\lfloor\sum_{j} Q x_{j}\right\rfloor \geq \sum_{j}\left\lfloor Q x_{j}\right\rfloor, \quad\left\lceil\sum_{j} Q x_{j}\right\rceil \leq \sum_{j}\left\lceil Q x_{j}\right\rceil
\]
give
\[
\mathcal{I}_{Q}\left(\sum_{j} x_{j}\right) \subseteq \sum_{j} \mathcal{I}_{Q}\left(x_{j}\right) .
\]
Apply this to the exact rationals in each norm shell. Converting the shell sum once and then summing shells is contained in the enclosure obtained by converting every point separately. Adding the same outward tail interval and multiplying by the same positive scaling enclosure preserve containment, because interval addition, multiplication, and outward rounding are monotone under inclusion. This statement assumes the same primitive rounding rule, tail enclosure, and scaling enclosure on both sides; exact algebra alone does not assert endpoint identity or containment between different choices of those enclosures.

\section*{A. 2 Alternative exact bounds for the omitted modes}

For the allowed indices \(k=234,240, \ldots\), split the weighted summand \((k+1)^{4} w_{k}\) of (6.3) into four positive rationals:
\[
\begin{aligned}
t_{1}(k) & =10^{6} 30(k+1)^{4} k^{2}(13 / 20)^{k}, \\
t_{2}(k) & =10^{6}\left(3 \cdot 10^{6}\right)(k+1)^{4} k^{3}(1 / 2)^{k}, \\
t_{3}(k) & =10^{6} 5600(k+1)^{4} k^{5}(3 / 5)^{k}, \\
t_{4}(k) & =10^{6}\left(7 \cdot 10^{11}\right)(k+1)^{4} k^{2}(289 / 500)^{k} .
\end{aligned}
\]
Then
\[
\mathfrak{a}=\sum_{j=0}^{\infty} \sum_{i=1}^{4} t_{i}(234+6 j) .
\]

This is the same \(\mathfrak{a}\) as in (6.6), distinct from the lattice scale \(a\). If
\[
\left(p_{i}, \beta_{i}\right)=(2,13 / 20),(3,1 / 2),(5,3 / 5),(2,289 / 500),
\]
in the order \(i=1,2,3,4\), the exact consecutive ratios are
\[
\rho_{i}(k)=\frac{t_{i}(k+6)}{t_{i}(k)}=\left(\frac{k+7}{k+1}\right)^{4}\left(\frac{k+6}{k}\right)^{p_{i}} \beta_{i}^{6} .
\]
Both rational factors decrease for \(k>0\), so each \(\rho_{i}(k)\) decreases. The four initial ratios, with no rounding, are

\begin{tabular}[t]{|l|l|}
\hline \(i\) & \(\rho_{i}(234)\) \\
\hline 1 & \((241 / 235)^{4}(40 / 39)^{2}(13 / 20)^{6}\) \\
\hline 2 & \((241 / 235)^{4}(40 / 39)^{3}(1 / 2)^{6}\) \\
\hline 3 & \((241 / 235)^{4}(40 / 39)^{5}(3 / 5)^{6}\) \\
\hline 4 & \((241 / 235)^{4}(40 / 39)^{2}(289 / 500)^{6}\). \\
\hline
\end{tabular}
Here is an exact simultaneous check that all four are less than 1/10. The integer comparisons
\[
\begin{gathered}
9 \cdot 241^{4}=30360623049<30498006250=10 \cdot 235^{4}, \\
7 \cdot 40^{5}=716800000<721793592=8 \cdot 39^{5}, \\
800 \cdot 13^{6}=3861447200<4032000000=63 \cdot 20^{6}
\end{gathered}
\]
give, since \(p_{i} \leq 5\) and \(0<\beta_{i} \leq 13 / 20\),
\[
\rho_{i}(234) \leq(241 / 235)^{4}(40 / 39)^{5}(13 / 20)^{6}<\frac{10}{9} \frac{8}{7}(13 / 20)^{6}<\frac{1}{10} \quad(1 \leq i \leq 4) .
\]

Three geometric bounds. Set \(T_{0}=\sum_{i=1}^{4} t_{i}(234)\). One convenient entirely integer form of its exact comparison is obtained by putting
\[
\begin{aligned}
C_{234}= & 30 \cdot 234^{2} \cdot 325^{234}+3 \cdot 10^{6} \cdot 234^{3} \cdot 250^{234} \\
& +5600 \cdot 234^{5} \cdot 300^{234}+7 \cdot 10^{11} \cdot 234^{2} \cdot 289^{234} .
\end{aligned}
\]
The common denominator \(500^{234}\) gives
\[
T_{0}=\frac{10^{6} 235^{4} C_{234}}{500^{234}}, \quad 10^{29} 235^{4} C_{234}<156 \cdot 500^{234} .
\]
The displayed integer inequality is exactly \(T_{0}<156 / 10^{23}\). In particular,
\[
\frac{10}{9} T_{0}<\frac{1560}{9 \cdot 10^{23}}<\frac{2}{10^{21}},
\]
where the last comparison reduces to 1560 < 1800.
Let \(\rho_{\text {max }}=\max _{1 \leq i \leq 4} \rho_{i}(234)\), and define three exact rational upper bounds
\[
A_{\text {coarse }}=\frac{10}{9} T_{0}, \quad A_{\text {common }}=\frac{T_{0}}{1-\rho_{\max }}, \quad A_{\text {component }}=\sum_{i=1}^{4} \frac{t_{i}(234)}{1-\rho_{i}(234)} .
\]
Decreasing ratios imply \(t_{i}(234+6 j) \leq t_{i}(234) \rho_{i}(234)^{j}\). Summing these geometric majorants and using (A.7) proves
\[
\mathfrak{a} \leq A_{\text {component }} \leq A_{\text {common }}<A_{\text {coarse }}<\frac{2}{10^{21}} .
\]
The second inequality holds because \(1-\rho_{i}(234) \geq 1-\rho_{\max }>0\). The common-ratio estimate keeps only the largest initial ratio, whereas the componentwise estimate retains each one; both refine the coarse factor 10/9.

An exact partial sum and a positive remainder bound. There are exactly 62 allowed indices from 234 through 600 , because \(600=234+6 \cdot 61\). Define the finite rational sum
\[
P_{600}=\sum_{i=1}^{4} \sum_{j=0}^{61} t_{i}(234+6 j)
\]
and the positive rational number
\[
R_{606}=\sum_{i=1}^{4} \frac{t_{i}(606)}{1-\rho_{i}(606)}, \quad \rho_{i}(606)=\left(\frac{613}{607}\right)^{4}\left(\frac{102}{101}\right)^{p_{i}} \beta_{i}^{6} .
\]
Every numerator is positive and \(0<\rho_{i}(606)<\rho_{i}(234)<1 / 10\), so \(R_{606}>0\). Starting the geometric estimate at the next mode 606, rather than at the last included mode 600, gives
\[
P_{600}<\mathfrak{a} \leq P_{600}+R_{606} .
\]
The first inequality is strict because all subsequent summands are positive. The number \(R_{606}\) is an upper bound for the remainder, not an assertion that the remainder equals it.

This refinement is no larger than the componentwise bound. For the \(i\)-th component put \(r=\rho_{i}(234)\). Then \(t_{i}(606) \leq t_{i}(234) r^{62}\) and \(\rho_{i}(606) \leq r\), while each term of its partial sum is at most \(t_{i}(234) r^{j}\). Consequently
\[
\sum_{j=0}^{61} t_{i}(234+6 j)+\frac{t_{i}(606)}{1-\rho_{i}(606)} \leq t_{i}(234)\left(\sum_{j=0}^{61} r^{j}+\frac{r^{62}}{1-r}\right)=\frac{t_{i}(234)}{1-r} .
\]
Summing over \(i\) places \(P_{600}+R_{606}\) below \(A_{\text {component }}\) in (A.9). These finite bounds are exact rationals; a rounded display that makes \(P_{600}\) and \(P_{600}+R_{606}\) look equal does not change (A.12).

Rational propagation to the radial errors. The refined bounds can be substituted directly into the propagation estimates of Section 6.5. They do not replace its analytic mode bounds or the finite premises (6.5): the retained second-order \(B_{1}\) norm is still bounded by 6000, and the weighted third-order \(D_{i}\) norm by \(2 \cdot 10^{6}\). Recall also that
\[
W_{*}=4 \sum_{k=234,240, \ldots} w_{k} \leq 4 \sum_{k=234,240, \ldots}(k+1)^{4} w_{k}=4 \mathfrak{a},
\]
so replacing \(W_{*}\) by \(4 \mathfrak{a}\) is an upper bound, not an identity. Collecting the integral and mode-norm contributions in (6.8) and using \(\pi<22 / 7\) gives the rational expression, for \(A, W \geq 0\),
\[
\begin{aligned}
\mathcal{F}(A, W)=2 & \frac{22}{7}(3 W+16 A) \\
& +\frac{1}{2}\left(60000 W+8 A+12\left(2 \cdot 10^{6}\right) W+48(6000+W) A\right. \\
& \left.+8\left(2 \cdot 10^{6}\right) A+16 A^{2}\right) .
\end{aligned}
\]
The terms are respectively the source integral, the \(S_{2}\) error, the linear \(D_{i}\) error, the retained and omitted mixed \(D_{i} H_{k_{i}}\) errors, and the quadratic \(D_{i} D_{j}\) error. The bound \(\pi<22 / 7\) and (6.8) give \(\left|f_{0}-\widetilde{f}_{0}\right|_{2, t} \leq \mathcal{F}\left(\mathfrak{a}, W_{*}\right)\). Every coefficient of \(\mathcal{F}\) is nonnegative. Thus any one of the rational upper bounds \(A\) above, for which \(\mathfrak{a} \leq A\), satisfies
\[
\left|f_{0}-\widetilde{f}_{0}\right|_{2, t} \leq \mathcal{F}\left(\mathfrak{a}, W_{*}\right) \leq \mathcal{F}(A, 4 A) .
\]

Direct collection of the rational terms gives the exact identity
\[
\mathcal{F}(A, 4 A)=A(56264180+104 A) .
\]
For example, the source term contributes \(176 A\); the remaining linear terms contribute \(56264004 A\), and the quadratic terms contribute \(104 A^{2}\).

Put \(A_{0}=2 / 10^{21}\). Each rational upper bound for \(\mathfrak{a}\) above is less than \(A_{0}\), and the coefficient in (A.15) increases with \(A\). The exact comparison
\[
56264180+\frac{208}{10^{21}}<56264181<6 \cdot 10^{7}
\]
therefore supplies the claimed coefficient bound. More explicitly,
\[
\mathcal{F}\left(A_{0}, 4 A_{0}\right)=\frac{112528360}{10^{21}}+\frac{416}{10^{42}}<\frac{12}{10^{14}} .
\]
The order-two norm is \(|F|_{2, t}=|F(t)|+\left|F^{\prime}(t)\right|+\left|F^{\prime \prime}(t)\right| / 2\). Hence the second derivative, unlike the value and first derivative, requires the factor 2:
\[
\left|f_{0}^{\prime \prime}-\widetilde{f}_{0}^{\prime \prime}\right| \leq 2\left|f_{0}-\widetilde{f}_{0}\right|_{2, t}<\frac{24}{10^{14}}=2.4 \cdot 10^{-13} .
\]
For the angular function, (6.9) similarly yields the entirely rational comparison
\[
\left|e^{\prime \prime}-\widetilde{e}^{\prime \prime}\right| \leq 2\left(16\left(2 \cdot 10^{6}\right) A_{0}+32 A_{0}^{2}\right)=\frac{128000000}{10^{21}}+\frac{256}{10^{42}}<\frac{13}{10^{14}}=1.3 \cdot 10^{-13} .
\]
The value and first derivative are bounded by their norms without this factor. Thus these rational alternatives preserve the error threshold \(10^{-11}\) for all six quantities in (6.10) on \([b, l]\). For \(t \geq l\), the exact continuation (6.11), rather than a uniform absolute error at unbounded radius, remains the applicable statement.

