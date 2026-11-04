Proof. Twice differentiating a wave gives modulus at most \(d_{a}^{2} e^{-s E_{a}}\) on the direct side and \(d_{b}^{2} \ell e^{-s E_{b}}\) on the transformed side. The finite pole columns therefore contribute at most
\[
\frac{a_{L}}{2}\left(\left[d_{a}^{2} e^{-s_{0} E_{a}}, M\right]+\left[d_{b}^{2} \ell e^{-s_{0} E_{b}}, M\right]\right), \quad k=H .
\]
The two terms account for the two input lists, each of norm at most \(a_{L}\); there is no additional factor of two. The corresponding bound for the transformed constant column is \(\left[d_{b}^{2} \ell e^{-s_{0} E_{b}}, V\right] / 2\), with \(k=h\). Lemma 4.1 bounds these finite sums. Increasing \(s\) can only decrease their nonnegative exponential factors.

For a tail column, the folded total variation is less than 119, uniformly in its node. Since \(k=h\), the direct derivative factor \(\pi^{2} t^{2}\) is largest at \(t=5 / 6\). The transformed factor, apart from a positive constant, is
\[
\left(h^{2}+\left(B-2 h^{2}\right) X\right) \sqrt{X} e^{-\pi(h X-h) s} .
\]
At \(s=0\) it is increasing in \(X\), so its maximum occurs at \(t=0\). For \(s \geq 1\), its logarithmic derivative is at most
\[
\frac{3}{2 X}-\pi h s<0 .
\]
Indeed \(X \geq B /\left(h^{2}+25 / 36\right)\) and \(3\left(h^{2}+25 / 36\right) /(2 B)<\pi h\). Consequently its maximum for \(s \geq 1\) occurs at \(t=5 / 6\). Half the sum of the direct and transformed bounds is less than 60 times the sum of these two maxima. The finite endpoint evaluations in Lemma 4.1 give the second row of (41). Uniform variation bounds justify differentiation and summation of the tail, so this estimate applies to its whole \(\ell^{1}\) coefficient list. \(\square\)

We first apply these curvature bounds to the difference between the exact and finite deleted jets. The cells of the first seven positive interpolation nodes, and their signed half-gap lengths, are

\begin{tabular}[t]{|l|l|l|}
\hline \(m\) & cell & two values of \(y\) \\
\hline 1 & [0, 2] & -1, 1 \\
\hline 3 & [2, 3.5] & -1, . 5 \\
\hline 4 & [3.5, 5.5] & -.5, 1.5 \\
\hline 7 & [5.5, 8] & -1.5, 1 \\
\hline 9 & [8, 10.5] & -1, 1.5 \\
\hline 12 & [10.5, 12.5] & -1.5, . 5 \\
\hline 13 & [12.5, 14.5] & -.5, 1.5 \\
\hline
\end{tabular}
Each half-cell is \(s=m+y \tau, 0 \leq \tau \leq 1\). The first cell includes \(s=0\) : its definition uses positive interpolation nodes, although \(P\) itself also vanishes at zero.

Lemma 6.2 (Accuracy after deleting the jets). Let \(T_{i}(\tau)\) be the degree-20 Taylor polynomial (27) for \(U_{m}\left[\widetilde{J}_{i}\right](y \tau)\). Uniformly for the cells in (42) and \(0 \leq \tau \leq 1\),
\[
\left|U_{m}\left[J_{i}\right](y \tau)-T_{i}(\tau)\right|< \begin{cases}.018, & m=1, y=-1, \\ .003, & m=1, y=1, \\ .00016, & m \geq 3 .\end{cases}
\]
Proof. For a wave \(e^{w s}, \operatorname{Re} w=-E\) and \(|w|=d\), the deleted-jet expansion is
\[
U_{m}\left[e^{w \cdot}\right](v)=e^{w m} w^{2} \sum_{j \geq 0} \frac{(w v)^{j}}{(j+2)!} .
\]

The first term omitted at degree 20 has denominator 23!. For \(|v| \leq|y|\), the remaining successive ratios are at most \(|y| d / 24\). Hence the remainder is bounded by
\[
g(d, E)=\frac{d^{2}(|y| d)^{21}}{23!} \frac{e^{-m E}}{1-|y| d / 24} .
\]
Here \(d_{a}<3\) and \(d_{b} \leq \pi(B / h-h)<12\) : for \(d_{b}\), use \(B-2 k h>0\) and maximize \(X_{k}\) at \(t=0\). Since \(|y| \leq 1.5\), the denominator is positive. Summing the wave bounds gives
\[
3\left(\left[g\left(d_{a}, E_{a}\right), M\right]+\left[\ell g\left(d_{b}, E_{b}\right), M\right]\right)+.006\left(\left[g\left(d_{a}, E_{a}\right), V\right]+\left[\ell g\left(d_{b}, E_{b}\right), V\right]\right),
\]
where \(k=H\) for \(M\) and \(k=h\) for \(V\). By Lemma 4.1, this is less than .002 at \(m=1\) and . 00001 at the other nodes.

The fixed coefficients cancel in \(J_{i}-\widetilde{J}_{i}\). Lemma 6.1, the two correction norms, and (26) bound its deleted-jet contribution. The whole left half-cell at 1 lies in \(s \geq 0\), the right half-cell lies in \(s \geq 1\), and every later cell lies in \(s \geq 2\). Adding the Taylor remainder gives, respectively,
\[
\begin{aligned}
1510 \cdot 10^{-5}+26500 \cdot 3 \cdot 10^{-9}+.002 & =.0171795<.018 \\
46 \cdot 10^{-5}+1160 \cdot 3 \cdot 10^{-9}+.002 & =.00246348<.003 \\
14 \cdot 10^{-5}+800 \cdot 3 \cdot 10^{-9}+.00001 & =.0001524<.00016 .
\end{aligned}
\] \(\square\)

\subsection*{6.2 The Gaussian comparison near the first nodes}

Lemma 6.3. For \(G(s)=Q_{1} z e^{(1-s) / z}, z>0\), and every \(m, v\),
\[
U_{m}[G](v) \geq Q_{1} e^{(1-m) / z} \begin{cases}(2 z)^{-1}, & v \leq 0 \\ \frac{3 z+v}{6 z^{2}+4 z v+v^{2}}, & v \geq 0\end{cases}
\]
Both bounds have their continuous meaning at \(v=0\).
Proof. We have \(G^{\prime \prime}(s)=Q_{1} z^{-1} e^{(1-s) / z}\). If \(v \leq 0\), insert \(G^{\prime \prime}(m+t v) \geq G^{\prime \prime}(m)\) into (26). For \(v \geq 0\), put \(x=v / z\). The function
\[
q(x)=e^{-x}\left(6+4 x+x^{2}\right)-6+2 x
\]
satisfies \(q(0)=q^{\prime}(0)=0\) and \(q^{\prime \prime}(x)=x^{2} e^{-x} \geq 0\), and therefore is nonnegative. Since
\[
\left(e^{-x}-1+x\right)\left(6+4 x+x^{2}\right)-x^{2}(3+x)=q(x),
\]
division by \(x^{2}\left(6+4 x+x^{2}\right)\) and continuity at zero prove the claim. \(\square\)

Proposition 6.4 (Global signs). The exact interpolation functions satisfy
\[
J_{1}(s) \leq G(s), \quad J_{2}(s) \geq 0 \quad(s \geq 0) .
\]
Proof on \(0 \leq s \leq 14.5\). At an interpolation node the assertion follows from (39). Off the node, (40) reduces the assertion to the two deleted-jet comparisons.

On the left half-cell at 1, the polynomial tests (28) give \(T_{2}>.05\) and \(Q_{1} /(2 Z)-T_{1}>.05\). Since \(z \leq Z\), Lemmas 6.2 and 6.3 leave a margin greater than \(.05-.018=.032\) for each comparison. On the right half-cell at 1 , the side-two margin is greater than \(.01-.003=.007\).

At \(m=3\) the displacement satisfies \(v \leq .5\). For \(v \geq 0\) the rational function \(r(z, v)=\) \((3 z+v) /\left(6 z^{2}+4 z v+v^{2}\right)\) decreases in both variables: the numerators of its partial derivatives are respectively \(-18 z^{2}-12 z v-v^{2}\) and \(-6 z^{2}-6 z v-v^{2}\). Consequently
\[
r(z, v) \geq r(Z, .5)=\frac{836500}{974643}>.8 .
\]
For \(v \leq 0,(2 z)^{-1} \geq(2 Z)^{-1}>.8\). Thus \(U_{3}[G](v) \geq .8 Q_{1} w\), with \(w=e^{-2 / z}\). The tests at 3, followed by (43), give a margin greater than \(.0004-.00016=.00024\) for both signs. At each of the remaining nodes in (42), use \(U_{m}[G] \geq 0\), which follows from convexity, and the tests \(T_{2}>.0004,-T_{1}>.0004\). The same margin applies.

It remains to compare side one on the right half-cell at 1. Here the Gaussian lower bound is rational in \(z\), whereas \(-T_{1}\) is affine in \(z\) on each segment of the containing polytope. Multiplying their comparison by the positive quadratic denominator produces a cubic polynomial. Its four Bernstein coefficients are the reason for the four exceptional tests in (29).

Write \(v=\tau \in[0,1]\). Fix any allowed \(w, \Delta, r, p\) and any pair \((a, u)\) with \(0 \leq u \leq U_{*}\) and \(0 \leq a \leq Z u\). Let \(A(v), D(v)\) denote \(-T_{1}(v)\) at the two endpoints \(z=0, Z\). Only the first component of \(e=(z, 1, Z w-\Delta, w, a, u, r, p)^{\top}\) changes when \(z\) varies in this segment, so
\[
-T_{1}(v)=(1-z / Z) A(v)+(z / Z) D(v) .
\]
This affine interpolation concerns the finite test polynomial on the containing polytope; it does not interpolate the physical exponential data as functions of \(z\).

Put \(\mathcal{B}(z)=v^{2}+4 z v+6 z^{2}\) and \(B_{0}=v^{2}, B_{1}=v^{2}+2 Z v, B_{2}=v^{2}+4 Z v+6 Z^{2}\). By Lemmas 6.2 and 6.3, the desired comparison follows if
\[
Q_{1}(v+3 z)+\mathcal{B}(z)((1-z / Z)(A-.003)+(z / Z)(D-.003)) \geq 0 .
\]
Before the decrease by .003, the four degree-three Bernstein coefficients in \(z / Z\) are
\[
\begin{aligned}
& v\left(Q_{1}+v A\right), \\
& Q_{1}(v+Z)+\left(2 B_{1} A+B_{0} D\right) / 3, \\
& Q_{1}(v+2 Z)+\left(B_{2} A+2 B_{1} D\right) / 3, \\
& Q_{1}(v+3 Z)+B_{2} D .
\end{aligned}
\]
These follow by multiplying the quadratic Bernstein coefficients \(\left(B_{0}, B_{1}, B_{2}\right)\) by the linear coefficients \((A, D)\) and elevating the linear term \(Q_{1}(v+3 z)\) to degree three. They are exactly the expressions in (29), with the first expression multiplied by \(v\). On \(0 \leq v \leq 1\) we have \(0 \leq B_{0} \leq B_{1} \leq B_{2} \leq\) \(3.481286<3.5\). After decreasing \(A, D\) by .003, the first coefficient is nonnegative, and is greater than \(.017 v\) if \(v>0\); each of the other three remains greater than \(.02-.003 \cdot 3.5=.0095\). The Bernstein basis is nonnegative on [0, 1], proving the claim. At \(v=0\) its first coefficient vanishes, but the actual \(z>0\) gives a positive weight to at least one of the other coefficients. Also \(\mathcal{B}(z)>0\) for the actual \(z>0\), so division by \(\mathcal{B}(z)\) is legitimate. This completes the comparison on the exceptional half-cell. Equation (40) and the cell coverage prove the assertion through \(s=14.5\). \(\square\)

\subsection*{6.3 The sine product and the unbounded range}

We next turn the finite midpoint bounds into a lower bound for \(P\) between every pair of consecutive zeros.

Lemma 6.5 (Sine-product lower bound). If \(m\) is a nearest zero of \(P\) to \(s\) and \(s \neq m\), then
\[
P(s)>.054(s-m)^{2} .
\]
For \(14.5 \leq s \leq 23\), choose a nearest node from \{16, 19, 21\}; if \(s \neq m\), then \(P(s)>3(s-m)^{2}\).
Proof. The residues in \(I\) are distinct modulo 36, so every zero \(m\) is double, and \(P(s) /(s-m)^{2}\) has positive removable value \(Q_{m}\) at \(m\). On each half-gap from \(m\) to an adjacent gap midpoint, this quotient is positive and log-concave. Indeed, the logarithmic second derivative of each ordinary sine-square factor is \(-2 \kappa^{2} \csc ^{2}(\kappa(s-a))\). The factor whose zero is divided out contributes
\[
2\left((s-m)^{-2}-\kappa^{2} \csc ^{2}(\kappa(s-m))\right) \leq 0,
\]
using \(|\sin x| \leq|x|\). Continuity gives the log-concave extension at \(m\). Concavity of the logarithm now bounds the quotient below by the smaller of its two endpoint values.

Lemma 4.1 gives \(Q_{m}>.157\), uniformly by periodicity. The lower bounds at the consecutive midpoints in one period are as follows; the quotient uses either adjacent node.

\begin{tabular}[t]{|l|l|l|l|l|l|}
\hline midpoint & bound & midpoint & bound & midpoint & bound \\
\hline . 5 & . 165 & 10.5 & 1.11 & 23 & 19.08 \\
\hline 2 & . 120 & 12.5 & . 337 & 26 & 2.34 \\
\hline 3.5 & . 054 & 14.5 & 3.13 & 27.5 & . 706 \\
\hline 5.5 & . 482 & 17.5 & 9.26 & 29.5 & 6.80 \\
\hline 8 & . 656 & 20 & 8.19 & 33.5 & 14.1 \\
\hline
\end{tabular}
Every entry exceeds or equals .054, with a strict inequality for the actual quotient, proving the global bound. For the specified part of the period, the relevant midpoints are 14.5, 17.5, 20, 23, whose bounds all exceed 3; the node values \(Q_{16}, Q_{19}, Q_{21}\) exceed 16. The same half-gap argument therefore gives the stronger bound. \(\square\)

Completion of the proof of Proposition 6.4. Write \(J_{i}=C_{i} P+J_{i}^{0}\). Removing the direct constant column does not change the positive-node jets, since \(P(m)=P^{\prime}(m)=0\). For \(14.5 \leq s \leq 23\) choose a nearest node as follows: \(m=16\) on [14.5, 17.5], \(m=19\) on [17.5, 20], and \(m=21\) on [20, 23]. Either choice works at an internal tie; at the external endpoints choose 16 at 14.5 and 21 at 23. The entire segment joining \(s\) to \(m\) then stays in [14.5, 23]. If \(s>23\), every nearest node has \(m \geq 25\), and the joining segment stays strictly above 23.

The finite pole lists have norm less than \(3+10^{-5}<3.01\) on each side, and the tail lists have norm less than \(3 \cdot 10^{-9}\). The transformed constant column remains in \(J_{i}^{0}\), with coefficient of magnitude .006. Lemma 6.1 therefore bounds \(\left|\left(J_{i}^{0}\right)^{\prime \prime}\right| / 2\) throughout the appropriate segment by
\[
K=3.01 q+800 \cdot 3 \cdot 10^{-9}+.006 \cdot .002, \quad q= \begin{cases}.00465, & 14.5 \leq s \leq 23, \\ .000023, & s>23 .\end{cases}
\]
The exact numerical comparisons with the sine-product barrier are

\begin{tabular}[t]{|l|l|l|l|}
\hline range & \(K\) & \(.006 P(s) /(s-m)^{2}\) exceeds & remaining margin \\
\hline [14.5, 23] & . 0140109 & . 018 & . 0039891 \\
\hline \((23, \infty)\) & . 00008363 & . 000324 & . 00024037 \\
\hline
\end{tabular}
for \(s \neq m\), by Lemma 6.5. On side two, the zero jets and (26) imply
\[
J_{2}(s)=.006 P(s)+(s-m)^{2} U_{m}\left[J_{2}^{0}\right](s-m) \geq .006 P(s)-K(s-m)^{2} \geq 0 .
\]

On side one, convexity of \(G\) and the matching jets give
\[
\begin{aligned}
J_{1}(s) & =-.006 P(s)+G(m)+(s-m) G^{\prime}(m)+(s-m)^{2} U_{m}\left[J_{1}^{0}\right](s-m) \\
& \leq G(s)-.006 P(s)+K(s-m)^{2} \leq G(s) .
\end{aligned}
\]
At a node the inequalities are the exact interpolation identities. The preceding argument treats every later gap, including all nodes outside the finite system, and completes the proof on \([0, \infty)\). \(\square\)

\subsection*{6.4 Normalization and completion of the theorems}

Finally \(Q_{1} z e^{1 / z}>0\) and, because \(s=b|x|^{2}\) and \(z^{-1}=\pi(\alpha / b-h)\),
\[
\frac{e^{-\pi h s} G(s)}{Q_{1} z e^{1 / z}}=e^{-\pi \alpha|x|^{2}} .
\]
Thus \(f_{\alpha}=F_{1} /\left(Q_{1} z e^{1 / z}\right)\) is the claimed Gaussian minorant for \(\alpha \geq 1\). Its Fourier transform is \(F_{2} /\left(Q_{1} z e^{1 / z}\right) \geq 0\), and its contact and Fourier-zero conditions follow from the exact positive-node jets. Every nonzero squared-radius coordinate of \(A\) or \(A^{*}\) belongs to \(\mathcal{N}\); the exact positive-node jets therefore supply every contact required by (1). This proves that input for every \(\alpha \geq 1\). Lemma 2.1 completes Theorem 1.2 for all \(\alpha>0\), and the deduction in Section 2 completes Theorem 1.1.

\section*{A Exact evaluation of the finite certificate}

This appendix supplies the arithmetic proof of Lemma 4.1. All its quantities retain the definitions in Section 4; the continuous operator and sign arguments remain in Sections 5 and 6.

Proof of Lemma 4.1. We give the finite recipes and justify the enclosure arithmetic. They provide a reproducible certificate for every inequality in the lemma; the accompanying Python checker, verification/check_certificate.py, implements exactly these recipes using integers and assertions. No floating-point arithmetic, spatial mesh, Gaussian-parameter subdivision, or frequency quadrature is used.

First form the Laurent coefficients from
\[
\prod_{a \in I}\left(2-e^{-i \pi a / 18} X-e^{i \pi a / 18} X^{-1}\right) .
\]
Ordinary convolution stores degrees \(-15, \ldots, 15\); the entries at array indices \(15, \ldots, 30\) are \(P_{0}, \ldots, P_{15}\). For \(p_{j}=P_{j} e^{i \pi t_{j} n}\), compute
\[
Q_{n}=\operatorname{Re} \sum_{j=0}^{15} p_{j}\left(i \pi t_{j}\right)^{2}, \quad D_{n}=\frac{\operatorname{Re} \sum_{j=0}^{15} p_{j}\left(i \pi t_{j}\right)^{3}}{3 Q_{n}} .
\]
The missing factor two from folding cancels the factors 2 and 6 in \(P^{\prime \prime}(n)=2 Q_{n}\) and \(P^{\prime \prime \prime}(n)=6 Q_{n} D_{n}\), respectively. All node quantities repeat with period 36. Equations (11)-(12) give \(M, V\). At a gap midpoint \(s=\left(a+a^{\prime}\right) / 2\), the required ratio is evaluated as \(4 \operatorname{Re} \sum_{j} V_{j} e^{i \pi t_{j} s} /\left(a^{\prime}-a\right)^{2}\).

Construct \(R_{0}, R\) by (23). On each augmented matrix \((I \mp R \mid I)\), use diagonal-order Gauss-Jordan elimination. All pivot intervals exclude zero and meet the stated bounds. The right half encloses the inverse, so its maximum absolute column sum certifies the inverse-norm bounds. Form \(A_{i}\) by (25). For the bound on \(\left\|A_{i} e\right\|\), the first two columns are combined before taking absolute
values: their norm is a convex function of \(z\), so its maximum on \([0, Z]\) occurs at 0 or \(Z\). Bound the other column contributions separately using
\[
\left(\left|e_{3}\right|,\left|e_{4}\right|,\left|e_{5}\right|,\left|e_{6}\right|,\left|e_{7}\right|,\left|e_{8}\right|\right) \leq\left(0.0024, W_{*}, Z U_{*}, U_{*}, P_{*}, P_{*}\right) .
\]
Here \(|Z w-\Delta| \leq \max \left(Z W_{*}, \Delta_{*}\right)<0.0024\).
For explicit polynomial rows, put \(w_{a}=i \pi\left(t_{j}+i(k-h)\right)\) and \(w_{b}=i \pi \zeta_{k, h}\left(t_{j}\right)\). For each \((k, S)=(H, M),(h, V)\) start with
\[
a_{0}=w_{a}^{2} e^{m w_{a}} / 2, \quad b_{0}=w_{b}^{2} e^{m w_{b}} \lambda_{k} / 2, \quad a_{r+1}=y w_{a} a_{r} /(r+3), \quad b_{r+1}=y w_{b} b_{r} /(r+3) .
\]
If \(A_{i}^{S}\) denotes the rows belonging to \(S\), the degree- \(r\) row acting on \(e\) in \(T_{i}\) is the sum over these two matrices and the frequencies of
\[
\operatorname{Re}\left(a_{r}\left(S A_{i}^{S}\right)_{j}+b_{r}\left(S A_{3-i}^{S}\right)_{j}\right) .
\]
Constants in the tests are added to column 2, and a multiple of \(w\) to column 4. To produce the exceptional polynomials, substitute \(z=0, Z\) in the negative side-one rows by adding column 1 times the chosen endpoint to column 2, then zeroing column 1. Multiplication by \(\tau\) or \(\tau^{2}\) shifts the power rows.

We use the standard power-to-Bernstein conversion and coefficient range enclosure; see [22, Section 3, equations (9)-(10)]. For a degree- \(N\) power-row array \(t_{0}, \ldots, t_{N}\), the Bernstein rows are
\[
b_{i}=\sum_{r=0}^{i} \frac{\binom{i}{r}}{\binom{N}{r}} t_{r}, \quad 0 \leq i \leq N .
\]
This follows from \(\tau^{r}=\sum_{i=r}^{N}\binom{i}{r}\binom{N}{r}^{-1}\binom{N}{i} \tau^{i}(1-\tau)^{N-i}\). Use \(N=20\) for (28) and \(N=22\) for (29), padding with zero rows when necessary. For any scalar row \((b, c, l, d, k, j, n, r)\), its exact minimum on \(\mathcal{E}\) is
\[
\begin{aligned}
c+Z & \min (b, 0)+W_{*} \min (d+Z l, 0)+\Delta_{*} \min (-l, 0) \\
& +U_{*} \min (0, j, j+Z k)+P_{*}(\min (n, 0)+\min (r, 0)) .
\end{aligned}
\]
Indeed the free \(z, w, \Delta, r, p\) coordinates minimize independently, and the triangle \(0 \leq u \leq U_{*}\), \(0 \leq a \leq Z u\) has vertices \((a, u)=(0,0),\left(0, U_{*}\right),\left(Z U_{*}, U_{*}\right)\). Applying (46) to every Bernstein row gives the displayed tables, since the Bernstein basis is nonnegative and sums to one on [0, 1].

The ordinary table comprises 27 degree- 20 polynomial tests on the 14 signed half-cells: side two on every half-cell and side one on all but the right half-cell at 1. There are 21 Bernstein rows per test. The four exceptional tests have degree at most 22 and use 23 rows each. Thus the sign tables require \(27 \cdot 21+4 \cdot 23=659\) row minima, each over the full stated polytope, not values at sampled parameter points.

We finally justify rigorous evaluation of these finite expressions. Represent each real interval by two integers divided by \(10^{60}\). After addition, multiplication, division, and integer powers, round the lower endpoint downward and the upper endpoint upward. Multiplication takes the minimum and maximum of all four endpoint products. Reciprocal endpoints are reversed, and reciprocation is performed only when zero is excluded. Square roots are enclosed by integer square roots of the scaled endpoints; a negative lower endpoint is clipped to zero only when the quantity being square-rooted is known nonnegative. Complex intervals are rectangles with these real component intervals. For minima and maxima, apply the operation separately to lower and upper endpoints. These operations enclose their exact real or complex results, regardless of dependencies among arguments.

The interval for \(\pi\) is
\[
3.14159265358979323846264338327950288419716939937510+\left[0,10^{-50}\right] .
\]
It is checked using \(16 \arctan (1 / 5)-4 \arctan (1 / 239)\) and the alternating series through power 81. The total omitted absolute error is less than \(16 /\left(83 \cdot 5^{83}\right)+4 /\left(83 \cdot 239^{83}\right)<10^{-58}\); the Machin identity follows directly from the tangent addition formula and the angles' location in \((0, \pi / 2)\). To enclose \(e^{w}\), divide \(w\) by 1024, checking \(|w / 1024| \leq 1\). Sum its Taylor terms through degree 60, add \(\left[-10^{-60}, 10^{-60}\right]\) to each real component used, then square ten times. The omitted complex-modulus error is at most \(2 / 61!<10^{-60}\), so this process encloses \(e^{w}\). Integer phase arguments for \(e^{i \pi n / 18}\) are reduced modulo 36.

Interval Gauss-Jordan elimination is sound by induction: each exact pivot lies in its computed interval, each allowed division preserves inclusion, and each subsequent row operation does likewise. Entries known algebraically to be zero or one after an elimination step may be set to those exact values. Thus no approximate inverse is silently treated as exact. Each threshold comparison made by the checker's lt helper compares the upper endpoint of the smaller quantity with the lower endpoint of the larger; separate assertions enforce the interval, type, pivot, and range preconditions. Every asserted strict comparison succeeds with this fixed precision. This certifies the finite inequalities in the lemma. \(\square\)

\section*{References}
\begin{itemize}
\item[] [1] Serge Bernstein. Sur les fonctions absolument monotones. Acta Mathematica, 52:1-66, 1929. doi:10.1007/BF02592679.
\item[] [2] Emanuel Carneiro, Friedrich Littmann, and Jeffrey D. Vaaler. Gaussian subordination for the Beurling-Selberg extremal problem. Transactions of the American Mathematical Society, 365(7):3493-3534, 2013. doi:10.1090/S0002-9947-2013-05716-9.
\item[] [3] J. W. S. Cassels. On a problem of Rankin about the Epstein zeta-function. Proceedings of the Glasgow Mathematical Association, 4(2):73-80, 1959. See corrigendum, volume 6 (1963), page 116, and the 1964 corrections by Ennola and Diananda. doi:10.1017/S2040618500033906.
\item[] [4] J. W. S. Cassels. Corrigendum. Proceedings of the Glasgow Mathematical Association, 6(2):116, 1963. Corrigendum to "On a problem of Rankin about the Epstein zeta-function". doi:10.1017/S2040618500034833.
\item[] [5] Henry Cohn and Matthew de Courcy-Ireland. The Gaussian core model in high dimensions. Duke Mathematical Journal, 167(13):2417-2455, 2018. doi:10.1215/00127094-2018-0018.
\item[] [6] Henry Cohn and Noam Elkies. New upper bounds on sphere packings I. Annals of Mathematics, 157(2):689-714, 2003. doi:10.4007/annals.2003.157.689.
\item[] [7] Henry Cohn and Abhinav Kumar. Universally optimal distribution of points on spheres. Journal of the American Mathematical Society, 20(1):99-148, 2007. doi:10.1090/S0894-0347-06-00546-7.
\item[] [8] Henry Cohn, Abhinav Kumar, Stephen D. Miller, Danylo Radchenko, and Maryna Viazovska. Universal optimality of the \(E_{8}\) and Leech lattices and interpolation formulas. Annals of Mathematics, 196(3):983-1082, 2022. doi:10.4007/annals.2022.196.3.3.
\end{itemize}
\begin{itemize}
\item[] [9] Henry Cohn and Stephen D. Miller. Some properties of optimal functions for sphere packing in dimensions 8 and 24, 2016. Version 1, March 15, 2016. https://arxiv.org/abs/1603.04759v1.
\item[] [10] P. H. Diananda. Notes on two lemmas concerning the Epstein zeta-function. Proceedings of the Glasgow Mathematical Association, 6(4):202-204, 1964. doi:10.1017/S2040618500035036.
\item[] [11] M. J. Dubourdieu. Sur un théorème de M. S. Bernstein relatif à la transformation de Laplace-Stieltjes. Compositio Mathematica, 7:96-111, 1940. https://www.numdam.org/item/CM_1940__7__96_0/.
\item[] [12] Veikko Ennola. A lemma about the Epstein zeta-function. Proceedings of the Glasgow Mathematical Association, 6(4):198-201, 1964. doi:10.1017/S2040618500035024.
\item[] [13] Markus Faulhuber, Irina Shafkulovska, and Ilia Zlotnikov. A note on energy minimization in dimension 2. Proceedings of the American Mathematical Society, Series B, 11:664-679, 2024. doi:10.1090/bproc/247.
\item[] [14] Douglas P. Hardin and Nathaniel J. Tenpas. Universally optimal periodic configurations in the plane. Discrete Analysis, 2025. Paper No. 26, 63 pp. doi:10.19086/da.144978.
\item[] [15] Thomas Leblé. The hexagonal lattice is universally locally optimal, 2025. Version 1, submitted November 5, 2025. https://arxiv.org/abs/2511.03353v1.
\item[] [16] Hugh L. Montgomery. Minimal theta functions. Glasgow Mathematical Journal, 30(1):75-85, 1988. doi:10.1017/S0017089500007047.
\item[] [17] OpenAI. A sharp Fourier certificate for planar circle packing. OpenAI Math Release preprint OAI:A-sharp-Fourier-certificate-for-planar-circle-packing-September-23-2026, 2026.
\item[] [18] OpenAI. Universal optimality of the triangular lattice. OpenAI Math Release preprint OAI:Universal-optimality-of-the-triangular-lattice-September-23-2026, 2026.
\item[] [19] Danylo Radchenko and Maryna Viazovska. Fourier interpolation on the real line. Publications Mathématiques de l'IHÉS, 129:51-81, 2019. doi:10.1007/s10240-018-0101-z.
\item[] [20] R. A. Rankin. A minimum problem for the Epstein zeta-function. Proceedings of the Glasgow Mathematical Association, 1(4):149-158, 1953. doi:10.1017/S2040618500035668.
\item[] [21] Naser Talebizadeh Sardari. Higher Fourier interpolation on the plane, 2021. Version 2, May 4, 2021. https://arxiv.org/abs/2102.08753v2.
\item[] [22] Jihad Titi and Jürgen Garloff. Matrix methods for the tensorial Bernstein form. Applied Mathematics and Computation, 346:254-271, 2019. doi:10.1016/j.amc.2018.08.049.
\item[] [23] D. V. Widder. Necessary and sufficient conditions for the representation of a function as a Laplace integral. Transactions of the American Mathematical Society, 33(4):851-892, 1931. doi:10.1090/S0002-9947-1931-1501621-6.
\end{itemize}