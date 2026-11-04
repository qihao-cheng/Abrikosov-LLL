This map acts on the finite positive-node coordinates followed by the three extras; the reference lists are supported on these coordinates. The finite geometric identities \((I-D) V_{+}=(I+D) V_{-}=I-D^{512}\) give the exact decomposition
\[
r_{\mathcal{F}}=\binom{\mathcal{J}_{\mathcal{F}} T_{k}-Y q(k)}{0}+\binom{\Delta S_{\mathcal{F}} \mathrm{L}_{2}^{\text {ref }}}{\Delta S_{\mathcal{F}} \ell_{1}^{\text {ref }}}+\binom{D^{512} \gamma_{1}}{D^{512} \gamma_{2}} .
\]
The three terms are the omitted target data, the quadrature error on the full reference lists, and the finite geometric-sum residual.

The vector \(Y q(k)\) reproduces the target jets at 1, 3, 4, 7, 9 and vanishes at the other finite nodes. Summing (4.4) over all integers from 12, a superset of the omitted nodes, and applying the scalar bound in (A.4), gives
\[
\frac{1+(1+2.12) / 2.36}{1.75} \sum_{n=12}^{\infty} e^{-2.36(n-1)}<8 \cdot 10^{-12} .
\]
For the quadrature replacement, each basis column has finite output error less than \(168 \cdot 10^{-29}\). Multiplication by the combined reference norm in (4.9) therefore costs less than \(10^{-24}\), including the extra inputs.

For the third term, we can bound \(\gamma_{i}\) without a further matrix estimate. The elementary bound \(e^{-2.36}<2 / 21\), proved in the local calculation preceding (A.5), and (4.4) give the first five target jets total norm at most
\[
c_{*}\left(1+(2 / 21)^{2}+(2 / 21)^{3}+(2 / 21)^{6}+(2 / 21)^{8}\right)<1.35 .
\]
The exact operator on the extra inputs has norm less than 4000, and its finite quadrature replacement differs by less than \(2 \cdot 10^{-27}\). Since the extras have combined norm less than 4.8,
\[
\left\|\gamma_{1}\right\|_{1}+\left\|\gamma_{2}\right\|_{1}<1.35+\left(4000+2 \cdot 10^{-27}\right) 4.8<20000 .
\]
The geometric-sum residual is consequently less than \(20000 \eta=1.31072 \cdot 10^{-15}<1.4 \cdot 10^{-15}\). Adding the three finite errors yields
\[
\left\|r_{\mathcal{F}}\right\|_{1}<10^{-11} .
\]

The tail residual. The positive-node reference lists vanish on \(\mathcal{T}\). Their transformed outputs there, including the extras, are bounded by \(U_{168}(5, .02)\), using (4.9) and (4.10). For the target part, \(\mathcal{T}\) is contained in the integers above 168, so (4.4) gives
\[
\sum_{n \in \mathcal{T}}\left(\left|\frac{T_{k}(n)}{Q_{n}}\right|+\left|\frac{T_{k}^{\prime}(n)-D_{n} T_{k}(n)}{Q_{n}}\right|\right) \leq c_{*} \frac{e^{-2.36 \cdot 168}}{1-e^{-2.36}}<10^{-170} .
\]
The last inequality is the local target-tail calculation (A.5). The scalar bound (A.4) retains the separate strict margin \(U_{168}(5, .02)<8.3 \cdot 10^{-14}-10^{-170}\). Therefore
\[
\left\|r_{\mathcal{T}}\right\|_{1} \leq U_{168}(5, .02)+10^{-170}<8.3 \cdot 10^{-14} .
\]

Correction size and exact jets. Put \(u_{\mathcal{F}}=\left\|\left(a-a^{\text {ref }}\right)_{\mathcal{F}}\right\|_{1}\) and \(u_{\mathcal{T}}=\left\|\left(a-a^{\text {ref }}\right)_{\mathcal{T}}\right\|_{1}\). Take the finite and tail blocks of \(\mathcal{L}\left(a-a^{\text {ref }}\right)=r\). Using (4.7), (4.8), (4.13), and (4.14) gives
\[
\begin{aligned}
& u_{\mathcal{F}} \leq 40\left(10^{-11}+4000 u_{\mathcal{T}}\right), \\
& u_{\mathcal{T}} \leq 8.3 \cdot 10^{-14}+1.1 \cdot 10^{-14}\left(u_{\mathcal{F}}+u_{\mathcal{T}}\right) .
\end{aligned}
\]
Substituting the first inequality into the second gives
\[
u_{\mathcal{T}} \leq \frac{8.3 \cdot 10^{-14}+4.4 \cdot 10^{-24}}{1-1.760011 \cdot 10^{-9}}<8.31 \cdot 10^{-14}, \quad u_{\mathcal{F}}<1.37 \cdot 10^{-8} .
\]
Their sum is less than \(2 \cdot 10^{-8}\). The extras did not change, so this is the full-list correction in (4.2). Adding (4.9) gives the combined exact norm less than 5.

Finally, (4.3) is exactly \(\mathcal{J} H_{1}=\mathcal{J} T_{k}\) and \(\mathcal{J} H_{2}=0\). The definition of \(\mathcal{J}\) recovers both values and first derivatives at every node of \(\mathcal{N}\), proving (4.1). The functions \(p_{\ell_{i}}\) and \(K_{p_{\ell_{i}}}\) are entire and real on the real axis by Section 2; \(T_{k}\) is entire as well. The jet identities are therefore genuine double zeros. Lemma 2.4 supplies the Schwartz Fourier pair. \(\square\)

\section*{5 Signs on every radius and parameter}

Fix a real \(k \geq 2.36\), and take the exact lists \(\ell_{1}, \ell_{2}\) from Proposition 4.1. Write \(p_{i}=p_{\ell_{i}}\), and combine the two desired inequalities into the slacks
\[
F_{i}(s)=\sigma_{i} H_{i}(s)+\delta_{i} T_{k}(s), \quad\left(\sigma_{1}, \sigma_{2}\right)=(-1,1), \quad \delta_{i}=\mathbf{1}_{\{i=1\}} .
\]
Thus we must prove \(F_{1}, F_{2} \geq 0\) on \([0, \infty)\). Exact interpolation already gives
\[
F_{i}(m)=F_{i}^{\prime}(m)=0 \quad(m \in \mathcal{N}) .
\]
The reference lists are \(X_{i} q(k)\), extended by zero beyond \(M=168\). Throughout this section, \(H_{i}^{\text {ref }}\) denotes the function formed from those lists with the exact direct and transformed spectral integrals. Only the finite coefficient rows of Section 3 use quadrature.

The gaps in the full zero set have repeating lengths \(1,2,1,3,2,3\). The signed half-gaps centered at the nodes through 88 therefore cover exactly
\[
\left[0, s_{0}\right], \quad s_{0}=89.5 .
\]
The last is the right half-gap from 88 to the midpoint 89.5 of the gap to 91. Every signed half-length satisfies \(1 / 2 \leq|y| \leq 3 / 2\). At the origin there is only the half-gap [0, 1/2], with \(\nu=0\); at every positive center, \(\nu=2\). Figure 1 records the junction with the tail.

\subsection*{5.1 Quotients after subtracting values and slopes}

Recall the quotient \(\mathcal{D}_{m, 2}\) introduced before the finite polynomial rows in Section 3. For a twice continuously differentiable function \(u\), Taylor's formula gives
\[
\mathcal{D}_{m, 2} u(s)=\frac{u(s)-u(m)-(s-m) u^{\prime}(m)}{(s-m)^{2}}=\int_{0}^{1}(1-v) u^{\prime \prime}(m+v(s-m)) \mathrm{d} v .
\]
The integral also gives the removable value at \(s=m\). As before, \(\mathcal{D}_{0,0} u=u\) at the origin. On a prescribed half-gap \(s=m+y x, 0 \leq x \leq 1\), the relevant quotient is
\[
\mathcal{D}_{m, \nu} F_{i}(s)=\sigma_{i} \mathcal{D}_{m, \nu} H_{i}(s)+\delta_{i} \mathcal{D}_{m, \nu} T_{k}(s) .
\]

\begin{figure}
\includegraphics[alt={},max width=\textwidth]{https://cdn.mathpix.com/cropped/6e39b838-2765-4323-b197-c739a39086c3-27.jpg?height=319&width=1046&top_left_y=253&top_left_x=533}
\captionsetup{labelformat=empty}
\caption{Figure 1: The finite inequalities cover the half-gaps through \(s_{0}\). In the tail, 91 is a nearest node on [89.5, 92], then 93 on [92, 94.5], and so on. A double zero at the chosen node turns the uniform second-derivative estimate into a quadratic remainder bound.}
\end{figure}
For \(m>0\), (5.1) makes this equal to \(F_{i}(s) /(s-m)^{2}\) away from the center. The deletion is performed on each function before any approximation is made, so a nonzero constant or linear approximation error is never divided by \((s-m)^{2}\).

Moving from the exact lists to the reference lists. Their combined \(\ell^{1}\) distance is less than \(2 \cdot 10^{-8}\). A unit list has spectral variation at most 36, direct frequency modulus at most one, and transformed bounds \(|\lambda|<3,|z|<3\). The transformed damping has positive exponent \(\pi \operatorname{Im} z\), so there is no exponential growth at nonnegative radii. Taylor's integral formula and the derivative estimates of Section 2 therefore give the following bound. Each \(H_{i}-H_{i}^{\text {ref }}\) contains a direct error from one list and a transformed error from the other. The \(\ell^{1}\) norms of the two list differences add to less than \(2 \cdot 10^{-8}\), so the larger of the two kernel bounds controls the sum:
\[
\begin{aligned}
\sup _{s \text { in the half-gap }}\left|\mathcal{D}_{m, \nu}\left(H_{i}-H_{i}^{\text {ref }}\right)(s)\right| & \leq \frac{36}{\nu!}\left(2 \cdot 10^{-8}\right) \max \left\{\pi^{\nu}, 3(3 \pi)^{\nu}\right\} \\
& <.00011 \text {. }
\end{aligned}
\]
For \(\nu=0\), this is the zeroth-derivative estimate. For \(\nu=2\), the factor \(1 / 2\) is \(\int_{0}^{1}(1-v) \mathrm{d} v\), and the last comparison is the scalar bound in (A.4). No zero jet is required of the reference function; only the exact slack uses (5.1).

Replacing the reference quotient by its finite polynomial. The entire Taylor series gives, in both cases \(\nu=0,2\),
\[
\sigma_{i} \mathcal{D}_{m, \nu} H_{i}^{\mathrm{ref}}(m+y x)=\sum_{r=0}^{\infty} \sigma_{i} \frac{y^{r}}{(r+\nu)!}\left(H_{i}^{\mathrm{ref}}\right)^{(r+\nu)}(m) x^{r} .
\]
The rows \(l_{i, r}\) in (3.8) replace the included derivatives by quadrature. We claim
\[
\sup _{0 \leq x \leq 1}\left|\sigma_{i} \mathcal{D}_{m, \nu} H_{i}^{\mathrm{ref}}(m+y x)-\sum_{r=0}^{40} l_{i, r} q(k) x^{r}\right|<.000001 .
\]
For the included coefficients, Lemma 3.1 controls the scaled moment of order \(r+\nu\). The row above has the additional multiplier \(y^{-\nu}\), whose absolute value is at most 4. By (4.9), the combined reference-list norm is less than \(4.8<5\). Summing the 41 coefficient errors therefore gives at most \(41 \cdot 4 \cdot 5 \cdot 10^{-31}\).

For the omitted powers, put \(Y=|y|\) and \(l=41+\nu\). Their total is at most
\[
\frac{Y^{-\nu} 36 \cdot 5}{l!(1-3 \pi Y /(l+1))}\left((\pi Y)^{l}+3 \max _{1 \leq j \leq 6} e^{-\pi \operatorname{Im} z\left(t_{j}\right) m}\left(\pi\left|z\left(t_{j-1}\right)\right| Y\right)^{l}\right) .
\]
Indeed, each direct derivative contributes a factor \(i \pi t\), and each transformed derivative a factor \(i \pi z(t)\). On \(\left[t_{j-1}, t_{j}\right]\), both \(\operatorname{Im} z(t)\) and \(|z(t)|\) decrease. Thus the right endpoint maximizes \(e^{-\pi \operatorname{Im} z(t) m}\), while the left endpoint bounds the largest frequency modulus, including the endpoint atoms. For each fixed frequency, the ratio of successive terms in the absolute exponential series is at most \(3 \pi Y /(l+1)<1\). Summing this geometric majorant and then integrating against total variation gives the displayed denominator. The factor \(36 \cdot 5\) bounds the combined spectral variation of the reference inputs.

The scalar calculation in Appendix A replaces the maximum in (5.5) by the larger sum over all six intervals. For
\[
(m, Y, \nu)=(0,1 / 2,0), \quad(1,1,2), \quad(3,1,2), \quad(4,3 / 2,2),
\]
it gives, respectively, upper bounds \(1.8 \cdot 10^{-19}, 10^{-11}, 3 \cdot 10^{-16}\), and \(2 \cdot 10^{-11}\), all below \(10^{-8}\). These four cases cover every half-gap. The origin is the first case; the largest half-lengths at 1 and 3 are one; and every later center is at least 4 with half-length at most \(3 / 2\). For fixed \(\nu\), the expression decreases as \(m\) increases or \(Y\) decreases: its powers contain \(Y^{l-\nu}=Y^{41}\), and the positive geometric denominator also improves when \(Y\) decreases. Adding the included quadrature error proves (5.4).

\subsection*{5.2 Lower supports for every target regime}

Lemma 5.1 (Exponential supports). Let \(K, J\) be consecutive endpoints of the parameter partition in Section 3, and let \(K \leq k \leq J\), with no upper restriction when \(J=\infty\). On every prescribed half-gap, the coefficients \(a_{r}^{*}\) from (3.9) satisfy
\[
\mathcal{D}_{m, \nu} T_{k}(m+y x) \geq \sum_{r=0}^{40} a_{r}^{*} x^{r}-.000001 \quad(0 \leq x \leq 1)
\]
Proof. At the origin, \(0 \leq s \leq 1 / 2\), and
\[
\frac{\partial T_{k}(s)}{\partial k}=T_{k}(s)\left(1-s-\frac{1}{k}\right)>0
\]
because \(k \geq 2.36>2\). Replacing \(k\) by \(K\) therefore lowers the target. The Taylor polynomial of \(T_{K}(y x)\) through degree 40 has coefficients \(\left(e^{K} / K\right)(-K y)^{r} / r!\), exactly the first case in (3.9).

At the first positive node, write \(u=s-1\). The deleted quotient is
\[
\mathcal{D}_{1,2} T_{k}(1+u)=\frac{e^{-k u}-1+k u}{k u^{2}},
\]
with value \(k / 2\) at \(u=0\). For \(u \neq 0\), its derivative with respect to \(k\) is
\[
\frac{1-(1+k u) e^{-k u}}{k^{2} u^{2}} \geq 0,
\]
by \(e^{k u} \geq 1+k u\). The same monotonicity holds at the removable value. This works for both signed half-gaps, including negative \(u\). Replacing \(k\) by \(K\) again lowers the quotient, and its Taylor coefficients are \(K(-K y)^{r} /(r+2)!\), the second case in (3.9).

In both cases the left endpoint satisfies \(K \leq 6\), even for the last, unbounded parameter interval. At the origin \(K|y| \leq 3\), and at node \(1 K|y| \leq 6\). Also \(e^{K} / K\) increases for \(K>1\), so its value is at most \(e^{6} / 6\). The absolute tails after degree 40 are bounded by
\[
\frac{e^{6}}{6} \frac{3^{41}}{41!(1-3 / 42)}<8 \cdot 10^{-29}<10^{-6}, \quad \frac{6 \cdot 6^{41}}{43!(1-6 / 44)}<10^{-20}<10^{-6}
\]
using the scalar comparisons in Appendix A. Thus no Taylor estimate with unbounded \(k\) is needed.
At every positive node, Taylor's integral formula also gives the general nonnegative support
\[
\mathcal{D}_{m, 2} T_{k}(m+u)=k \int_{0}^{1}(1-v) e^{-k(m-1+v u)} \mathrm{d} v \geq 0
\]
This handles all cases in which (3.9) prescribes zero. It remains to justify the stronger constant at \(m=3\) for finite \(J\). Here \(-1 \leq u \leq 1 / 2\), so \(a=2+v u \geq 1\). The function \(k e^{-a k}\) decreases for \(k \geq 2.36\), and (5.6) is at least
\[
J \int_{0}^{1}(1-v) e^{-J(2+v u)} \mathrm{d} v .
\]
The probability density \(2(1-v)\) on [0, 1] has mean 1/3. Jensen's inequality for the exponential therefore bounds this expression below by
\[
\frac{J}{2} e^{-J(2+u / 3)} \geq \frac{J}{2} e^{-13 J / 6},
\]
which is the third case of (3.9). When \(J=\infty\), the prescribed support is zero and (5.6) applies. \(\square\)

\subsection*{5.3 The bounded radial range}

Lemma 5.2 (Signs on the finite half-gaps). For every real \(k \geq 2.36\), the exact slacks satisfy \(F_{i}(s) \geq 0\) for \(0 \leq s \leq s_{0}, i=1,2\).

Proof. Choose a half-gap and a parameter interval containing \(k\). Combine the finite rows and the target support into
\[
\Phi_{i}(x ; k)=\sum_{r=0}^{40}\left(l_{i, r} q(k)+\delta_{i} a_{r}^{*}\right) x^{r} .
\]
By the Bernstein conversion defining (3.8), the coefficient of the \(d\)-th degree-40 Bernstein basis function is
\[
L_{i, d} q(k)+\delta_{i} \sum_{r=0}^{d} \omega_{d r} a_{r}^{*} .
\]
The containing-box lower evaluation (3.7) applies to the physical vector \(q(k)\). Together with Proposition 3.3, it makes every coefficient above strictly greater than .001. The Bernstein basis functions are nonnegative and sum to one on [0, 1], so \(\Phi_{i}(x ; k)>.001\) on that entire interval.

Apply (5.3), (5.4), and Lemma 5.1 to (5.2). The result is the strict quotient margin
\[
\mathcal{D}_{m, \nu} F_{i}(m+y x)>.001-.00011-.000001-.000001=.000888>0 .
\]
At the origin this is the desired inequality. At a positive center, multiplication by \((s-m)^{2}\) proves the inequality away from the center, and (5.1) supplies equality at the center. The half-gaps cover \(\left[0, s_{0}\right]\), while the five parameter intervals cover every finite \(k \geq 2.36\). \(\square\)

\subsection*{5.4 The tail and its quadratic scale}

Beyond \(s_{0}\), the low-node rational part of each direct cardinal function has a positive signed value. We will group the high-node terms, the transformed function, and the target into a single remainder. That sum has a small second derivative and exact double zeros; its individual terms need not have zero jets. The following geometric bound lets us compare the positive part and the remainder on the same squared-distance scale.

Lemma 5.3 (Quadratic barrier for the sine product). For every real \(s\), let \(m \in \mathcal{Z}\) be any nearest point of the full periodic zero set, so \(|s-m|=\min _{n \in \mathcal{Z}}|s-n|\). Then
\[
P(s) \geq .68(s-m)^{2} .
\]
Proof. The set \(\mathcal{Z}\) is discrete and periodic, so a nearest point exists. Between a zero \(m\) and either adjacent midpoint, the quotient \(P(s) /(s-m)^{2}\) is positive after its removable value is filled in. Its logarithm is concave. For the factor vanishing at \(m\), with \(u=s-m\),
\[
\frac{\mathrm{d}^{2}}{\mathrm{~d} u^{2}} \log \left(\frac{\sin ^{2}(\pi u / 12)}{u^{2}}\right)=\frac{2}{u^{2}}-2\left(\frac{\pi}{12}\right)^{2} \csc ^{2}\left(\frac{\pi u}{12}\right) \leq 0
\]
for \(u \neq 0\), by \(|\sin x| \leq|x|\), and the inequality extends through the removable value. Every other sine factor has nonpositive logarithmic second derivative on this half-gap. A concave function is bounded below by the smaller of its endpoint values, so the quotient is bounded below by its smaller value at the center and the midpoint.

At the center, the periodicity of \(P\) reduces the removable value to the corresponding node value \(Q_{n}>1.75\) in (2.9). At the midpoints, the exact values are

\begin{tabular}[t]{|l|l|}
\hline gap modulo 12 & \(P(s) /(s-m)^{2}\) at its midpoint \\
\hline [0, 1], [3, 4] & \(12-8 \sqrt{2}\) \\
\hline [1,3] & 1 \\
\hline [4, 7], [9, 12] & \(\frac{8}{9}(3+\sqrt{2}+\sqrt{3}+\sqrt{6})\) \\
\hline [7, 9] & 9 \\
\hline
\end{tabular}
Here the denominator is the square of the half-gap length, independent of which endpoint is chosen at a tie. For clarity, the smallest entry can be derived directly. At \(s=1 / 2\), put \(\theta=\pi / 24\) and pair the unsquared factors for residues (1, 7), (3, 9), and (0, 4). Product-to-sum gives
\[
\begin{aligned}
(2 \sin (-\theta))(2 \sin (-13 \theta)) & =2 \sin (\pi / 12), \\
(2 \sin (-5 \theta))(2 \sin (-17 \theta)) & =2 \sin (5 \pi / 12), \\
(2 \sin \theta)(2 \sin (-7 \theta)) & =1-\sqrt{2} .
\end{aligned}
\]
The product of the first two right sides is one. Thus \(P(1 / 2) /(1 / 2)^{2}=4(1-\sqrt{2})^{2}=12-8 \sqrt{2}\). The same product-to-sum calculation at the other midpoints gives the remaining entries. The identity \(P(4-s)=P(s)\), which follows from invariance of \(L\) under \(a \mapsto 4-a\) modulo 12, accounts for the paired gap types in the table. The smallest entry satisfies \(12-8 \sqrt{2}>.6862>.68\), as recorded in Appendix A; every other entry is larger than . 68 as well. The half-gaps cover the real line, proving the claim, including the zero values themselves. \(\square\)

Lemma 5.4 (Signs in the tail). For every real \(k \geq 2.36\), the exact slacks satisfy \(F_{i}(s) \geq 0\) for \(s \geq s_{0}, i=1,2\).

Proof. We first bound the low-node rational contribution, then compare the remaining term on the same quadratic scale.

The low-node rational part. Separate each direct cardinal function as
\[
\begin{aligned}
R_{i, 0}(s) & =C_{i}+\sum_{\substack{n \in \mathcal{N}_{0} \\
n \leq 88}}\left(\frac{c_{i n}}{(s-n)^{2}}+\frac{d_{i n}}{s-n}\right), \\
p_{i}(s) & =P(s) R_{i, 0}(s)+p_{i, \text { high }}(s) .
\end{aligned}
\]
The high function contains precisely the node columns beginning at 91 and no constant column. Every denominator in \(R_{i, 0}\) is positive for \(s \geq s_{0}\). We claim
\[
\sigma_{i} R_{i, 0}(s)>.002 \quad\left(s \geq s_{0}\right) .
\]
For the reference lists, use the decomposition preceding (3.12), which groups the simple-pole rows into their common \(1 / s\) numerator before taking negative parts. In the parameter box containing \(k\), each numerator row \(l\) has the nonpositive lower bound \(\eta_{K, J}(l)=\min \left(0,[l]_{K, J}\right)\). The reciprocal factors are nonnegative and nonincreasing for \(s \geq s_{0}\), so their products with these lower bounds give a value at least as large as at \(s_{0}\); the constant row retains its full lower bound \(\left[C_{i}^{*}\right]_{K, J}\). Thus (3.12) gives \(\sigma_{i} R_{i, 0}^{\text {ref }}(s)>.0021\).

The passage to the exact list changes this rational function by less than \(2 \cdot 10^{-8}\). Indeed, \(s-n \geq 1.5\) for every low node, so both reciprocal coefficient factors have modulus at most one, as does the constant factor; apply the full-list correction in (4.2). Since \(.0021-2 \cdot 10^{-8}>.002\), this proves (5.8).

The high-node list and the remainder. For the exact pair define the coupled input sizes
\[
w=\sum_{i=1}^{2} \sum_{n \in \mathcal{N}_{0}}\left(\left|c_{i n}\right|+\left|d_{i n}\right|\right), \quad c=\sum_{i=1}^{2}\left|C_{i}\right| .
\]
The full-list norm and the fixed extras give \(w+c<5\) and \(c<.02\), by (4.2) and (4.10). At every node \(n \geq 91\), the exact equations (4.3) read
\[
\left(c_{1 n}, d_{1 n}\right)=\left(S \ell_{2}\right)_{n}+\left(\mathcal{J} T_{k}\right)_{n}, \quad\left(c_{2 n}, d_{2 n}\right)=\left(S \ell_{1}\right)_{n} .
\]
Here \(S \ell_{i}=-\mathcal{J} K_{p_{i}}\) includes all input coordinates, including the extras. Applying Lemma 2.5 to both lists with their summed input bounds \(w, c\), the combined high-node norm is at most \(U_{91}(w, c)\) plus the target geometric majorant
\[
\frac{1+(1+2.12) / 2.36}{1.75} \frac{e^{-2.36 \cdot 90}}{1-e^{-2.36}}<10^{-89} .
\]
This follows from (4.4) by overcounting with all integers from 91; the last comparison is the local calculation (A.6). The finer scalar bound in (A.4) is \(U_{91}(5, .02)<2.2711 \cdot 10^{-7}\). Since \(U_{91}\) is increasing in both input bounds, we obtain
\[
\sum_{i=1}^{2} \sum_{\substack{n \in \mathcal{N} \\ n \geq 91}}\left(\left|c_{i n}\right|+\left|d_{i n}\right|\right)<2.2711 \cdot 10^{-7}+10^{-89}<2.4 \cdot 10^{-7} .
\]
The difference between \(2.2711 \cdot 10^{-7}\) and \(2.4 \cdot 10^{-7}\) leaves room for this target contribution.
Define
\[
Z_{i}(s)=\sigma_{i}\left(p_{i, \operatorname{high}}(s)+K_{p_{3-i}}(s)\right)+\delta_{i} T_{k}(s) .
\]

Then
\[
F_{i}(s)=\sigma_{i} P(s) R_{i, 0}(s)+Z_{i}(s) .
\]
We have the uniform bound
\[
\sup _{s \geq s_{0}}\left|Z_{i}^{\prime \prime}(s)\right|<.0002 .
\]
To verify it, the direct high columns contribute at most \(36 \pi^{2}\left(2.4 \cdot 10^{-7}\right)\). For the low-frequency transformed term, the actual coupled full-list norm gives the important estimate
\[
25 c+36 w \leq 36(c+w)<180 .
\]
Thus the [0, 5/6] variation in (2.28), which includes the atom at \(5 / 6\), is bounded by \(36 \cdot 5\). On (5/6, 1], we may separately use \(w<5\) and \(c<.02\); the only atom there is at 1 and contributes \(2 c<.04\). Finally, \(T_{k}^{\prime \prime}(s)=k e^{-k(s-1)}\). Its supremum over \(s \geq s_{0}, k \geq 2.36\), occurs at \(s=s_{0}, k=2.36\), since \(s_{0}-1>1 / 2.36\). The resulting four-term bound is
\[
\begin{aligned}
& 36 \pi^{2}\left(2.4 \cdot 10^{-7}\right)+3(3 \pi)^{2} 36 \cdot 5 e^{-.70 s_{0}} \\
& \quad+1.25(1.32 \pi)^{2}\left(\frac{2.54 \cdot 5}{s_{0}}+.04\right) e^{-.187 s_{0}}+2.36 e^{-2.36\left(s_{0}-1\right)}<8.5485 \cdot 10^{-5}<.0002
\end{aligned}
\]
by the scalar comparison in Appendix A. This proves (5.10).
At every node \(m \in \mathcal{N}\) with \(m \geq 91, R_{i, 0}\) is regular and \(P\) has a double zero. Subtracting its product from the exact slack jets in (5.9) therefore gives
\[
Z_{i}(m)=Z_{i}^{\prime}(m)=0 \quad(m \in \mathcal{N}, m \geq 91) .
\]
These zeros use the exact interpolation equations, not merely the small norm of the high list.
Comparison at a nearest zero. For \(s \geq s_{0}\), choose a nearest point \(m \in \mathcal{Z}\) with \(m \geq 91\). Such a choice is possible throughout the tail; at \(s=s_{0}\), choose 91 from the tied points 88 and 91. The segment joining \(s\) and \(m\) stays in \(\left[s_{0}, \infty\right)\). Taylor's integral formula, using (5.10) and (5.11), gives
\[
\left|Z_{i}(s)\right| \leq .0001(s-m)^{2} .
\]
On the other hand, (5.8) and Lemma 5.3 imply
\[
\sigma_{i} P(s) R_{i, 0}(s) \geq .68 \cdot .002(s-m)^{2} .
\]
Since \(.68 \cdot .002>.0001\), (5.9) gives \(F_{i}(s) \geq 0\). At a node the exact zero value gives the same conclusion, without division by a vanishing factor. \(\square\)

Proof of Theorem 2.1. For every real \(k \geq 2.36\), Proposition 4.1 supplies real summable lists with the prescribed extras. Section 2 makes \(H_{1}, H_{2}\) entire and real on the real axis, and Lemma 2.4 gives the real radial Schwartz Fourier pair
\[
f(x)=e^{-\pi h b|x|^{2}} H_{1}\left(b|x|^{2}\right), \quad \widehat{f}(\xi)=e^{-\pi h b|\xi|^{2}} H_{2}\left(b|\xi|^{2}\right) .
\]
Lemmas 5.2 and 5.4 cover all \(s \geq 0\), so \(H_{1}(s) \leq T_{k}(s)\) and \(H_{2}(s) \geq 0\). The exact jets are
\[
H_{1}(n)=T_{k}(n), \quad H_{1}^{\prime}(n)=T_{k}^{\prime}(n), \quad H_{2}(n)=H_{2}^{\prime}(n)=0 \quad(n \in \mathcal{N}) .
\]
This proves the theorem. \(\square\)

\section*{6 From Gaussian pairs to energy comparisons}

The preceding sections construct the Fourier pair in Theorem 2.1. We now turn that pair into a sharp energy bound for every Gaussian. Two steps are needed. First, Fourier nonnegativity gives a lower bound for any locally finite configuration with the stated centered density. Second, scaling and Fourier complementation turn the normalized pair into a minorant for every positive Gaussian parameter. Section 7 then completes the universal-energy theorem by positive mixtures. The renormalized and jellium consequences are treated separately in Section 8.

\subsection*{6.1 An area comparison under centered density}

Recall that \(B_{R}\) is the centered closed disk, \(\mathcal{C}_{R}=\mathcal{C} \cap B_{R}\), and \(N_{R}=\# \mathcal{C}_{R}\). The only geometric limit used below is \(N_{R} /\left(\pi R^{2}\right) \rightarrow 1\). The density-only linear-programming argument is due to Cohn and de Courcy-Ireland [5, Proposition 2.2], whose background-measure comparison follows Cohn and Zhao [10, Theorem 3.3]. The latter is a packing theorem; its exclusion-distance hypothesis is not an assumption here. We give the argument for the exact auxiliary class used in this paper.

Proposition 6.1 (Linear programming with centered disk density). Let \(f\) be a real even Schwartz function on \(\mathbb{R}^{2}\) whose Fourier transform is nonnegative. Every locally finite configuration \(\mathcal{C} \subset \mathbb{R}^{2}\) with centered disk density one satisfies
\[
\liminf _{R \rightarrow \infty} \frac{1}{N_{R}} \sum_{\substack{x, y \in \mathcal{C}_{R} \\ x \neq y}} f(x-y) \geq \hat{f}(0)-f(0) .
\]
The same lower bound holds if \(f(x-y)\) is replaced by \(\Phi(x-y)\), where \(\Phi: \mathbb{R}^{2} \backslash\{0\} \rightarrow[0, \infty)\) satisfies \(\Phi(z) \geq f(z)\).

Proof. For finite real signed measures \(\mu, \nu\) on \(\mathbb{R}^{2}\), define
\[
Q(\mu, \nu)=\iint f(x-y) \mathrm{d} \mu(x) \mathrm{d} \nu(y), \quad \widehat{\mu}(\xi)=\int e^{-2 \pi i x \cdot \xi} \mathrm{~d} \mu(x) .
\]
Fourier inversion and Fubini's theorem give
\[
Q(\mu, \nu)=\int_{\mathbb{R}^{2}} \widehat{f}(\xi) \overline{\widehat{\mu}(\xi)} \widehat{\nu}(\xi) \mathrm{d} \xi .
\]
Indeed, \(\widehat{f}\) is integrable and the transforms of finite measures are bounded. Since \(\widehat{f} \geq 0\), this is a positive-semidefinite form and therefore satisfies Cauchy-Schwarz.

Put \(a=\widehat{f}(0)=\int f \geq 0\) and \(\mu_{R}=\sum_{x \in \mathcal{C}_{R}} \delta_{x}\). If \(a=0\), positivity gives \(Q\left(\mu_{R}, \mu_{R}\right) / N_{R} \geq a\) whenever \(N_{R}>0\). Suppose now that \(a>0\). Fix \(\varepsilon>0\) and let
\[
\nu_{R}=1_{B_{(1+\varepsilon) R}} \mathrm{~d} x, \quad V_{R}=\pi(1+\varepsilon)^{2} R^{2} .
\]
For every \(x \in B_{R}\), the disk \(B_{(1+\varepsilon) R}-x\) contains \(B_{\varepsilon R}\). Thus
\[
\left|Q\left(\mu_{R}, \nu_{R}\right)-N_{R} a\right| \leq N_{R} \int_{|z| \geq \varepsilon R}|f(z)| \mathrm{d} z=o\left(N_{R}\right) .
\]
The estimate is uniform in the locations of all points of \(\mathcal{C}_{R}\); it does not use a bound on their number in any smaller disk.

\begin{figure}
\includegraphics[alt={},max width=\textwidth]{https://cdn.mathpix.com/cropped/6e39b838-2765-4323-b197-c739a39086c3-34.jpg?height=550&width=856&top_left_y=255&top_left_x=626}
\captionsetup{labelformat=empty}
\caption{Figure 2: The comparison disk contains a disk of radius \(\varepsilon R\) around every \(x \in \mathcal{C}_{R}\). This containment gives the uniform tail error in (6.2), including for clustered points.}
\end{figure}

The area self-term has the limit
\[
\frac{Q\left(\nu_{R}, \nu_{R}\right)}{V_{R}}=\int_{\mathbb{R}^{2}} f(z) \frac{\left|B_{(1+\varepsilon) R} \cap\left(B_{(1+\varepsilon) R}-z\right)\right|}{V_{R}} \mathrm{~d} z \longrightarrow a .
\]
For each fixed \(z\), the overlap fraction tends to one and is between zero and one. Dominated convergence therefore applies with dominator \(|f|\). In particular, \(Q\left(\nu_{R}, \nu_{R}\right)>0\) for all sufficiently large \(R\). Cauchy-Schwarz and (6.2) now yield
\[
\frac{Q\left(\mu_{R}, \mu_{R}\right)}{N_{R}} \geq \frac{\left|Q\left(\mu_{R}, \nu_{R}\right)\right|^{2}}{N_{R} Q\left(\nu_{R}, \nu_{R}\right)}=\frac{N_{R}}{V_{R}} \frac{(a+o(1))^{2}}{a+o(1)} .
\]
Since \(N_{R} / V_{R} \rightarrow(1+\varepsilon)^{-2}\), taking the lower limit in \(R\) and then letting \(\varepsilon \downarrow 0\) proves
\[
\liminf _{R \rightarrow \infty} \frac{Q\left(\mu_{R}, \mu_{R}\right)}{N_{R}} \geq a .
\]
There are exactly \(N_{R}\) diagonal terms, each equal to \(f(0)\), so removing them proves (6.1). The assertion for \(\Phi\) follows by termwise comparison of each finite off-diagonal sum. \(\square\)

\subsection*{6.2 Sharp pairs for every Gaussian parameter}

The normalized theorem directly covers \(\alpha \geq 1\). Fourier complementation supplies \(0<\alpha<1\). This is the Gaussian form of the duality in Cohn and Miller [9, Section 6]; we give the calculation to fix the dimension-two factor and the two contact sets.

Lemma 6.2 (Gaussian duality). For every \(\alpha>0\), let \(G_{\alpha}(x)=e^{-\pi \alpha|x|^{2}}\). There is a real radial Schwartz function \(f_{\alpha}\) such that, pointwise,
\[
\begin{aligned}
f_{\alpha} \leq G_{\alpha}, & \widehat{f}_{\alpha} \geq 0, \\
f_{\alpha}(a)=G_{\alpha}(a) \quad(a \in A \backslash\{0\}), & \widehat{f}_{\alpha}(w)=0 \quad\left(w \in A^{*} \backslash\{0\}\right) .
\end{aligned}
\]
Proof. For \(\alpha \geq 1\), take
\[
k=\pi(\alpha / b-h) \geq \pi(2 / \sqrt{3}-2 / 5)>2.36 .
\]

The elementary comparison is proved in Appendix A. Let \(f\) be the function supplied by Theorem 2.1 for this \(k\), and define \(f_{\alpha}=k e^{-k} f\). The multiplier is positive, so \(\widehat{f}_{\alpha} \geq 0\). With \(s=b|x|^{2}\), the upper bound for \(f_{\alpha}\) becomes
\[
k e^{-k} e^{-\pi h s} T_{k}(s)=e^{-(\pi h+k) s}=e^{-\pi \alpha|x|^{2}} .
\]
The shell containment and \(A^{*}=J A\) from Section 2 place every nonzero direct and dual shell in \(\mathcal{N}\). The value contacts in (2.4) therefore give (6.3).

For \(0<\alpha<1\), put \(\beta=1 / \alpha\) and use the function already constructed for \(\beta>1\). Define its nonnegative radial Schwartz slacks
\[
q_{\beta}=G_{\beta}-f_{\beta}, \quad r_{\beta}=\widehat{f}_{\beta} .
\]
The Fourier transform applied twice is reflection, which is immaterial for these radial functions. Thus \(G_{\beta}=q_{\beta}+\widehat{r}_{\beta}\). The dimension-two Gaussian transform from (2.20) gives
\[
\beta^{-1} G_{\alpha}=\widehat{G}_{\beta}=\widehat{q}_{\beta}+r_{\beta} .
\]
Set
\[
f_{\alpha}=\beta \widehat{q}_{\beta} .
\]
Then \(G_{\alpha}-f_{\alpha}=\beta r_{\beta} \geq 0\) and \(\widehat{f}_{\alpha}=\beta q_{\beta} \geq 0\). The known contacts say that \(q_{\beta}\) vanishes on \(A \backslash\{0\}\) and \(r_{\beta}\) vanishes on \(A^{*} \backslash\{0\}\). Since \(A^{*}\) is a rotation of \(A\) and both functions are radial, \(q_{\beta}\) also vanishes on the nonzero dual shells and \(r_{\beta}\) on the nonzero direct shells. The two displayed slack identities give the required contacts for \(f_{\alpha}\). \(\square\)

It remains to identify the lower bound with the Gaussian lattice sum. Periodize the fixed Schwartz function \(f_{\alpha}\) over \(A\). Schwartz decay makes the periodization smooth, and termwise integration over a unit-area fundamental cell gives Fourier coefficients \(\widehat{f}_{\alpha}(w)\) for \(w \in A^{*}\). These coefficients are absolutely summable. Evaluating the Fourier series at zero gives \(\sum_{a \in A} f_{\alpha}(a)=\sum_{w \in A^{*}} \widehat{f}_{\alpha}(w)\). Using (6.3) and removing the origin yields
\[
\sum_{a \in A \backslash\{0\}} G_{\alpha}(a)=\widehat{f}_{\alpha}(0)-f_{\alpha}(0) .
\]
Only the lattice has been periodized; no periodicity is assumed of the competitor. Proposition 6.1 with \(\Phi=G_{\alpha}\) therefore proves, for every locally finite \(\mathcal{C}\) of centered disk density one and every \(\alpha>0\),
\[
\liminf _{R \rightarrow \infty} \frac{1}{N_{R}} \sum_{\substack{x, y \in \mathcal{C}_{R} \\ x \neq y}} e^{-\pi \alpha|x-y|^{2}} \geq \sum_{a \in A \backslash\{0\}} e^{-\pi \alpha|a|^{2}} .
\]
This scalar inequality is the input for the positive-mixture argument in the next section. No measurable choice of the functions \(f_{\alpha}\) will be needed there.

\section*{7 Shifted moments and positive mixtures}

Equation (6.6) compares the configuration with the triangular lattice for every kernel \(e^{-\pi \alpha t}\). To pass to a completely monotone interaction, we represent it by positive mixtures of these kernels. A potential may be singular at zero, so a finite representing measure need not be available for the unshifted function. We instead construct one for each positive shift and remove the shift only after taking the lattice sum.

\subsection*{7.1 A finite moment representation}

The representation belongs to the classical Hausdorff-Bernstein-Widder theory [1, 16, 33]. We prove precisely the finite-measure form needed here. The construction first solves a discrete moment problem using finite differences, then passes to all positive real exponents. It also identifies the endpoint masses that enter the energy argument.

Lemma 7.1 (Positive mixtures). Let \(F:[0, \infty) \rightarrow[0, \infty)\) be smooth, with one-sided derivatives at zero, and suppose \((-1)^{j} F^{(j)}(t) \geq 0\) for every integer \(j \geq 0\) and every \(t \geq 0\). There is a finite positive Borel measure \(\rho\) on [0, 1] of total mass \(F(0)\) such that
\[
F(t)=\int_{[0,1]} v^{t} \mathrm{~d} \rho(v) \quad(t>0)
\]
Moreover, \(\rho(\{0\})=0\). An atom at 1 is allowed and contributes a constant function.
Proof. Compactness of the measures. We first record an elementary compactness argument that preserves the limiting total mass without discarding possible endpoint atoms. Let \(\left(\mu_{n}\right)\) be any sequence of positive measures on [0, 1] with uniformly bounded masses. By a diagonal subsequence, arrange that the masses converge to \(m\) and that \(\mu_{n}([0, q])\) converges to \(a(q)\) for every rational \(q \in(0,1)\). For \(0 \leq x<1\), set
\[
H(x)=\inf _{\substack{x<q<1 \\ q \text { rational }}} a(q), \quad H(1)=m .
\]
The function \(H\) is nondecreasing and right-continuous. Its associated positive Borel measure \(\mu\) has distribution \(\mu([0, x])=H(x)\), including mass \(H(0)\) at zero and mass \(m-H(1-)\) at one. At every continuity point \(x \in(0,1)\) of \(H\), rational points on either side of \(x\) bracket \(\mu_{n}([0, x])\) and give convergence to \(H(x)\). Step-function approximations on partitions with such internal endpoints, together with convergence of the total masses and uniform continuity, then give
\[
\int \varphi \mathrm{d} \mu_{n} \longrightarrow \int \varphi \mathrm{~d} \mu \quad \text { for every continuous } \varphi:[0,1] \rightarrow \mathbb{R} .
\]
Thus the subsequence converges weakly. The endpoint atoms have not been discarded in this construction.

Discrete moments. Fix \(d>0\) and put \(m_{j}=F(j d)\) for integers \(j \geq 0\). Writing \(\Delta m_{j}=m_{j+1}-m_{j}\), repeated integration gives, for \(r \geq 1\),
\[
(-1)^{r} \Delta^{r} m_{j}=\int_{[0, d]^{r}}(-1)^{r} F^{(r)}\left(j d+u_{1}+\cdots+u_{r}\right) \mathrm{d} u_{1} \cdots \mathrm{~d} u_{r} \geq 0
\]
Define a linear functional on polynomials by \(\Lambda\left(x^{j}\right)=m_{j}\). For every integer \(M \geq 1\), place at \(p / M\), \(0 \leq p \leq M\), the mass
\[
w_{M, p}=\Lambda\left(\binom{M}{p} x^{p}(1-x)^{M-p}\right)=\binom{M}{p}(-1)^{M-p} \Delta^{M-p} m_{p} \geq 0 .
\]
Let \(\mu_{M, d}=\sum_{p=0}^{M} w_{M, p} \delta_{p / M}\). Its total mass is \(m_{0}\), because the Bernstein basis sums to one. For fixed \(0 \leq j \leq M\), the identity \(\binom{M}{p}\binom{p}{j}=\binom{M}{j}\binom{M-j}{p-j}\) gives
\[
\sum_{p=0}^{M} \frac{\binom{p}{j}}{\binom{M}{j}}\binom{M}{p} x^{p}(1-x)^{M-p}=x^{j} .
\]

Applying \(\Lambda\) shows that \(\sum_{p} w_{M, p}\binom{p}{j} /\binom{M}{j}=m_{j}\). For fixed \(j\) and \(M \geq \max \{1, j\}\), put
\[
P_{M, j}(x)=\prod_{r=0}^{j-1} \frac{M x-r}{M-r} .
\]
These polynomials converge uniformly to \(x^{j}\) on [0, 1] as \(M \rightarrow \infty\) : each of their finitely many factors converges uniformly to \(x\). At \(x=p / M\) their values are exactly \(\binom{p}{j} /\binom{M}{j}\), so the identity above says \(\int P_{M, j} \mathrm{~d} \mu_{M, d}=m_{j}\). Since \(\mu_{M, d}\) is positive with mass \(m_{0}\),
\[
\left|\int x^{j} \mathrm{~d} \mu_{M, d}-m_{j}\right| \leq m_{0}\left\|x^{j}-P_{M, j}\right\|_{\infty} \longrightarrow 0 .
\]
The compactness argument supplies one weakly convergent subsequence of \(\left(\mu_{M, d}\right)_{M \geq 1}\). Since the moment convergence holds for every fixed \(j\) along the full sequence, its limit \(\eta_{d}\) satisfies all the moment identities
\[
F(j d)=\int_{[0,1]} x^{j} \mathrm{~d} \eta_{d}(x) \quad(j=0,1,2, \ldots)
\]
In particular, \(\eta_{d}\) has mass \(F(0)\).
Positive real exponents. For each positive integer \(l\), push \(\eta_{1 / l}\) forward by \(x \mapsto x^{l}\) and call the resulting measure \(\rho_{l}\). It has mass \(F(0)\) and
\[
\int_{[0,1]} v^{j / l} \mathrm{~d} \rho_{l}(v)=F(j / l) \quad(j=1,2, \ldots) .
\]
Choose one weakly convergent subsequence \(\rho_{l_{n}} \rightarrow \rho\); necessarily \(l_{n} \rightarrow \infty\), and the limit still has mass \(F(0)\). Now fix any \(t>0\) and set \(t_{n}=\left\lceil l_{n} t\right\rceil / l_{n}\). Since \(0 \leq t_{n}-t<1 / l_{n}\) and \(\sup _{0<v \leq 1} v^{t}|\log v|=1 /(e t)\), the mean value theorem in the exponent gives the following bound; at \(v=0\) both powers are zero because their exponents are positive:
\[
\sup _{0 \leq v \leq 1}\left|v^{t_{n}}-v^{t}\right| \leq \frac{t_{n}-t}{e t} \longrightarrow 0 .
\]
Continuity of \(F\) and weak convergence against the continuous function \(v^{t}\) now imply
\[
F(t)=\lim _{n} F\left(t_{n}\right)=\lim _{n} \int v^{t_{n}} \mathrm{~d} \rho_{l_{n}}=\int v^{t} \mathrm{~d} \rho .
\]
The subsequence was chosen before \(t\), so the same \(\rho\) works for every \(t>0\). Finally, as \(t \downarrow 0\), the functions \(v^{t}\) increase to \(1_{(0,1]}(v)\). Monotone convergence and continuity of \(F\) at zero give \(\rho((0,1])=F(0)=\rho([0,1])\), proving \(\rho(\{0\})=0\). \(\square\)

\subsection*{7.2 Lower limits and singular interactions}

The next proposition isolates the positive-mixture step. Its Gaussian hypothesis has already been proved for every configuration considered here in (6.6).

Proposition 7.2 (Positive-mixture transfer). Let \(\mathcal{C} \subset \mathbb{R}^{2}\) be locally finite with centered disk density one. Suppose that, for every \(\alpha>0\),
\[
\liminf _{R \rightarrow \infty} \frac{1}{N_{R}} \sum_{\substack{x, y \in \mathcal{C}_{R} \\ x \neq y}} e^{-\pi \alpha|x-y|^{2}} \geq \sum_{a \in A \backslash\{0\}} e^{-\pi \alpha|a|^{2}} .
\]

Then every smooth completely monotone \(g:(0, \infty) \rightarrow[0, \infty)\) satisfies
\[
E_{g}(\mathcal{C}) \geq \sum_{a \in A \backslash\{0\}} g\left(|a|^{2}\right)
\]
in the extended nonnegative reals, with the ordered-pair energy defined in (1.1).
Proof. Fix \(\varepsilon>0\) and set \(F_{\varepsilon}(t)=g(\varepsilon+t)\) for \(t \geq 0\). It satisfies Lemma 7.1, with a finite representing measure \(\rho_{\varepsilon}\) of mass \(g(\varepsilon)\). Choose any real sequence \(R_{n} \rightarrow \infty\), discarding finitely many terms so that \(N_{R_{n}}>0\), and define
\[
A_{n}(v)=\frac{1}{N_{R_{n}}} \sum_{\substack{x, y \in \mathcal{C}_{R_{n}} \\ x \neq y}} v^{|x-y|^{2}} \quad(0 \leq v \leq 1) .
\]
Every exponent is positive, so \(A_{n}\) is continuous and nonnegative on [0, 1], with \(0^{t}=0\) for \(t>0\). Define the nonnegative extended-valued function
\[
L(v)=\sum_{a \in A \backslash\{0\}} v^{|a|^{2}} \quad(0 \leq v \leq 1) .
\]
For \(0<v<1\), the Gaussian hypothesis with \(\alpha=-\log (v) / \pi\) gives
\[
\liminf _{n} A_{n}(v) \geq L(v) .
\]
A full-radius lower-limit inequality holds along every sequence tending to infinity. The same comparison holds at the endpoints: \(A_{n}(0)=L(0)=0\), while \(A_{n}(1)=N_{R_{n}}-1 \rightarrow \infty=L(1)\).

The finite-sum representation, Fatou's lemma, and Tonelli's theorem now give
\[
\begin{aligned}
& \liminf _{n} \frac{1}{N_{R_{n}}} \sum_{\substack{x, y \in \mathcal{C}_{R_{n}} \\
x \neq y}} F_{\varepsilon}\left(|x-y|^{2}\right) \\
& \quad=\liminf _{n} \int A_{n}(v) \mathrm{d} \rho_{\varepsilon}(v) \\
& \quad \geq \int \liminf _{n} A_{n}(v) \mathrm{d} \rho_{\varepsilon}(v) \geq \int L(v) \mathrm{d} \rho_{\varepsilon}(v) \\
& \quad=\sum_{a \in A \backslash\{0\}} F_{\varepsilon}\left(|a|^{2}\right)
\end{aligned}
\]
Every integrand and summand is nonnegative, so these steps remain valid when the last sum is infinite. Since the sequence \(R_{n}\) was arbitrary, this is the full-radius lower bound for \(F_{\varepsilon}\).

Complete monotonicity gives \(g^{\prime} \leq 0\), hence \(g(t) \geq F_{\varepsilon}(t)\) for \(t>0\). Termwise comparison therefore yields
\[
E_{g}(\mathcal{C}) \geq \sum_{a \in A \backslash\{0\}} g\left(\varepsilon+|a|^{2}\right) \quad(\varepsilon>0) .
\]
As \(\varepsilon \downarrow 0\), the summands increase to \(g\left(|a|^{2}\right)\). Monotone convergence in the lattice sum proves (7.2). No limit in \(\varepsilon\) has been interchanged with the configuration lower limit, and no unshifted representing measure has been used. \(\square\)

Completion of the proof of Theorem 1.1. Equation (6.6) verifies the proposition's hypothesis for every locally finite configuration of centered disk density one. This proves the inequality in Theorem 1.1. We finish by checking attainment, including the case of an infinite lattice sum.

Choose a bounded half-open fundamental cell of \(A\) with vertex zero and area one, and let \(d\) bound the distance of its points from its lattice vertex. Up to boundary sets of area zero, for \(R>d\) the union of cells whose vertices lie in \(A \cap B_{R}\) contains \(B_{R-d}\) and is contained in \(B_{R+d}\). Its area is \(\#\left(A \cap B_{R}\right)\), so \(A\) has centered disk density one. For each \(x \in A \cap B_{R}\), the differences \(y-x\) with \(y \in A \cap B_{R} \backslash\{x\}\) form a subset of \(A \backslash\{0\}\). Nonnegativity gives
\[
\sum_{\substack{y \in A \cap B_{R} \\ y \neq x}} g\left(|x-y|^{2}\right) \leq \sum_{a \in A \backslash\{0\}} g\left(|a|^{2}\right) .
\]
If the lattice sum is finite, averaging gives the upper bound for \(E_{g}(A)\), and (7.2) applied to \(A\) gives the reverse bound. If the lattice sum is infinite, the same lower bound gives \(E_{g}(A)=\infty\). Thus the equality in Theorem 1.1 holds in every case. \(\square\)

\section*{8 Renormalized and jellium energies}

The universal-energy theorem is now proved. For the nonsummable Riesz kernels with \(0<s<2\) and for the logarithm, the meaningful finite comparison comes from neutralizing the points against a uniform background and removing their self-energy. Petrache and Serfaty established the implication from universal optimality to these crystallization conclusions [27, Theorem 2]. We give the transfer for the field normalization and order of limits specified below.

The decisive intermediate comparison allows arbitrary period lattices. Consequently the squareperiodic approximation of the field infimum in Appendix B suffices, although the minimizing lattice is triangular.

\subsection*{8.1 Field and scalar energy conventions}

Following the field-first construction of Petrache and Serfaty [26, Definitions 1.2-1.3], we define the energy with its full-space normalization fixed by the fundamental-solution equation below. The truncation limit and cubic approximation for this convention are established in Proposition B.1. For \(0 \leq s<2\), put
\[
g_{s}(X)=\left\{\begin{array}{ll}
-\log |X|, & s=0, \\
|X|^{-s}, & 0<s<2,
\end{array} \quad(k, \gamma)= \begin{cases}(0,0), & s=0, \\
(1, s-1), & 0<s<2 .\end{cases}\right.
\]
Write \(X=(x, y) \in \mathbb{R}^{2} \times \mathbb{R}^{k}\), with the extra coordinate omitted when \(k=0\), and let \(w_{s}=|y|^{\gamma}\) for \(k=1\) and \(w_{0}=1\). The full-space identity
\[
-\operatorname{div}\left(w_{s} \nabla g_{s}\right)=\kappa_{s} \delta_{0}
\]
gives \(\kappa_{0}=2 \pi\) and, for \(0<s<2\),
\[
\kappa_{s}=s \int_{S^{2}}\left|\omega_{y}\right|^{s-1} d \sigma(\omega)=4 \pi
\]
Here \(\omega_{y}\) is the vertical coordinate on the unit sphere, and \(\delta_{\mathbb{R}^{2}}\) denotes area measure on \(\mathbb{R}^{2} \times\{0\}\).
Fix once and for all \(p\) with \(1<p<2\) if \(s=0\), and
\[
1<p<\min \left(2, \frac{2}{s}, \frac{3}{s+1}\right) \quad \text { if } 0<s<2 .
\]

For a locally finite configuration \(\mathcal{C}\), admissible fields are gradients \(E=\nabla h\) in \(L_{\text {loc }}^{p}\left(\mathbb{R}^{2+k} ; \mathbb{R}^{2+k}\right)\) with \(w_{s} E \in L_{\text {loc }}^{1}\), satisfying
\[
-\operatorname{div}\left(w_{s} E\right)=\kappa_{s}\left(\sum_{p \in \mathcal{C}} \delta_{(p, 0)}-\delta_{\mathbb{R}^{2}}\right) .
\]
This is the local integrability range following Petrache and Serfaty [26, Definition 1.2]. Set
\[
f_{s, \eta}=\left(g_{s}-g_{s}(\eta)\right)_{+}, \quad E_{\eta}=E-\sum_{p \in \mathcal{C}} \nabla f_{s, \eta}(X-(p, 0)) .
\]
Thus the scalar potential subtracts \(f_{s, \eta}\) and its gradient subtracts \(\nabla f_{s, \eta}\). For \(K_{R}=[-R / 2, R / 2]^{2}\), define
\[
\begin{aligned}
\mathcal{W}_{s, \eta}(E) & =\limsup _{R \rightarrow \infty}\left[\frac{1}{R^{2}} \int_{K_{R} \times \mathbb{R}^{k}} w_{s}\left|E_{\eta}\right|^{2}-\kappa_{s} g_{s}(\eta)\right], \\
\mathcal{W}_{s}(E) & =\lim _{\eta \downarrow 0} \mathcal{W}_{s, \eta}(E), \quad W_{s}(\mathcal{C})=\inf _{E} \mathcal{W}_{s}(E) .
\end{aligned}
\]
The truncation limit exists in \(\mathbb{R} \cup\{+\infty\}\) by Proposition B.1; the infimum is over compatible admissible fields and is \(+\infty\) if there are none. In particular, the configuration infimum is outside both limits.

The periodic energy has the same field normalization. For a torus \(T=\mathbb{R}^{2} / L\) of area \(N \in \mathbb{N}\) and distinct points \(a_{1}, \ldots, a_{N}\), let \(H\) be the canonical potential with mean-zero trace satisfying
\[
-\operatorname{div}\left(w_{s} \nabla H\right)=\kappa_{s}\left(\sum_{i=1}^{N} \delta_{\left(a_{i}, 0\right)}-\delta_{T}\right),
\]
with finite truncated energy on \(T \times \mathbb{R}^{k}\). Truncations include the periodic images of the charges. Set
\[
W_{s, L}\left(a_{1}, \ldots, a_{N}\right)=\lim _{\eta \downarrow 0}\left[\frac{1}{N} \int_{T \times \mathbb{R}^{k}} w_{s}\left|\nabla H_{\eta}\right|^{2}-\kappa_{s} g_{s}(\eta)\right] .
\]
If \(\mathcal{G}_{L}\) is the mean-zero unit-source extension Green function,
\[
-\operatorname{div}\left(w_{s} \nabla \mathcal{G}_{L}\right)=\delta_{(0,0)}-N^{-1} \delta_{T},
\]
integration by parts gives
\[
W_{s, L}=\kappa_{s}^{2}\left[\frac{1}{N} \sum_{i \neq j} \mathcal{G}_{L}\left(a_{i}-a_{j}, 0\right)+\lim _{x \rightarrow 0}\left(\mathcal{G}_{L}(x, 0)-\frac{g_{s}(x)}{\kappa_{s}}\right)\right] .
\]
This follows the integration-by-parts argument of Petrache and Serfaty [26, Proposition 1.5], using the Green function and coefficient determined by the displayed extension equation.

For \(N \in \mathbb{N}\), set \(R=\sqrt{N}\) and \(K_{R}=[-R / 2, R / 2]^{2}\). The finite ordered-pair jellium energy is
\[
\begin{aligned}
J_{s, R}\left(a_{1}, \ldots, a_{N}\right)= & \sum_{i \neq j} g_{s}\left(a_{i}-a_{j}\right)-2 \sum_{i=1}^{N} \int_{K_{R}} g_{s}\left(a_{i}-x\right) \mathrm{d} x \\
& +\int_{K_{R}} \int_{K_{R}} g_{s}\left(x-x^{\prime}\right) \mathrm{d} x \mathrm{~d} x^{\prime} .
\end{aligned}
\]
Here the particles are distinct; collisions have energy \(+\infty\). We use the density-one thermodynamic minimum
\[
e_{\mathrm{Jel}}^{(s)}=\lim _{N \rightarrow \infty} \frac{1}{N} \min _{a_{1}, \ldots, a_{N} \in K \sqrt{N}} J_{s, \sqrt{N}}\left(a_{1}, \ldots, a_{N}\right) .
\]
Since \(\left|K_{\sqrt{N}}\right|=N\), normalization per particle and per unit area coincide. The scalar thermodynamic results and finite confinement argument below establish the existence of this limit.

\subsection*{8.2 The triangular minimum}

Corollary 8.1 (Planar renormalized and jellium energies). Let \(0 \leq s<2\). For every positive integer \(n\), put \(N=n^{2}\) and enumerate \(A /(n A)\) by \(a_{1}^{\triangle}, \ldots, a_{N}^{\triangle}\). Every configuration of \(N\) distinct points in \(\mathbb{R}^{2} /(n A)\) satisfies
\[
W_{s, n A}\left(a_{1}, \ldots, a_{N}\right) \geq W_{s, n A}\left(a_{1}^{\triangle}, \ldots, a_{N}^{\triangle}\right) .
\]
Moreover, A minimizes \(W_{s}\) among density-one planar configurations, and \(e_{\mathrm{Jel}}^{(s)}=\kappa_{s}^{-1} W_{s}(A)\).
For a density-one periodic configuration \(\mathcal{C}=\bigcup_{i=1}^{N}\left(a_{i}+L\right)\), write \(V_{s}(\mathcal{C})=W_{s, L}\left(a_{1}, \ldots, a_{N}\right)\) for its canonical periodic value. The following identity compares these values without requiring the configurations to share a period lattice.

Lemma 8.2 (Heat comparison across period lattices). Let \(0 \leq s<2\), and let \(\mathcal{C}\) and \(\mathcal{D}\) be simple periodic configurations of density one. Put
\[
q_{0}=2 \pi, \quad q_{s}=\frac{2^{2-s} \pi \Gamma(1-s / 2)}{\Gamma(s / 2)} \quad(0<s<2), \quad \Psi_{t}(x)=(4 \pi t)^{-1} e^{-|x|^{2} /(4 t)} .
\]
If \(\mathcal{C}=\bigcup_{i=1}^{N}\left(a_{i}+L\right)\), where \(\left|\mathbb{R}^{2} / L\right|=N\), define
\[
P_{t, L}(x)=\sum_{v \in L} \Psi_{t}(x-v), \quad H_{\mathcal{C}}(t)=\frac{1}{N} \sum_{i, j=1}^{N} P_{t, L}\left(a_{i}-a_{j}\right)-\Psi_{t}(0),
\]
and define \(H_{\mathcal{D}}\) using its own period lattice and point count. Then the following integral is absolutely convergent and satisfies
\[
V_{s}(\mathcal{C})-V_{s}(\mathcal{D})=\frac{\kappa_{s} q_{s}}{\Gamma(1-s / 2)} \int_{0}^{\infty}\left(H_{\mathcal{C}}(t)-H_{\mathcal{D}}(t)\right) t^{-s / 2} \mathrm{~d} t .
\]
Proof. Put \(\alpha=1-s / 2\). We first identify the scalar Green function whose heat representation has the field normalization used here. On the base plane, \((-\Delta)^{\alpha} g_{s}(\cdot, 0)=q_{s} \delta_{0}\), with the extra coordinate omitted when \(s=0\). On \(T=\mathbb{R}^{2} / L\), the spectral operator \((-\Delta)^{\alpha}\) multiplies the Fourier mode \(e^{2 \pi i \xi \cdot x}, \xi \in L^{*}\), by \(\lambda_{\xi}^{\alpha}\), where \(\lambda_{\xi}=(2 \pi|\xi|)^{2}\). Its mean-zero unit-source Green function \(G_{L}\) therefore has coefficient \(N^{-1} \lambda_{\xi}^{-\alpha}\) for each \(\xi \neq 0\). To compare it with the full-space extension, suppose first that \(0<s<2\). For \(\lambda>0\), the even profile
\[
u_{\lambda}(y)=\frac{1}{\Gamma(\alpha)} \int_{0}^{\infty} t^{\alpha-1} e^{-\lambda t-y^{2} /(4 t)} \mathrm{d} t
\]
decays at infinity and satisfies
\[
u_{\lambda}(0)=\lambda^{-\alpha}, \quad u_{\lambda}^{\prime \prime}+\frac{1-2 \alpha}{y} u_{\lambda}^{\prime}-\lambda u_{\lambda}=0 \quad(y>0) .
\]
Differentiation and the substitution \(v=y^{2} /(4 t)\) give its full, two-sided weighted flux:
\[
-2 \lim _{y \downarrow 0} y^{1-2 \alpha} u_{\lambda}^{\prime}(y)=2^{2-2 \alpha} \frac{\Gamma(1-\alpha)}{\Gamma(\alpha)}=\frac{\kappa_{s}}{q_{s}} .
\]
Thus the unit-source extension mode is \(\left(q_{s} /\left(N \kappa_{s}\right)\right) u_{\lambda_{\xi}}\), whose trace is \(\left(q_{s} / \kappa_{s}\right) N^{-1} \lambda_{\xi}^{-\alpha}\). The zero mode has no source: finite tail energy forces it to be constant, and the mean-zero trace sets that constant to zero. For \(s=0\) there is no extension coordinate; both Green functions solve
\(-\Delta G=\delta_{0}-N^{-1}\) on \(T\) with zero mean, and \(q_{0} / \kappa_{0}=1\). Hence, throughout \(0 \leq s<2, \mathcal{G}_{L}(x, 0)=\) \(\left(q_{s} / \kappa_{s}\right) G_{L}(x)\), with the trace notation omitted at \(s=0\). The periodic formula above consequently becomes
\[
W_{s, L}=\kappa_{s} q_{s}\left[\frac{1}{N} \sum_{i \neq j} G_{L}\left(a_{i}-a_{j}\right)+\lim _{x \rightarrow 0}\left(G_{L}(x)-\frac{g_{s}(x)}{q_{s}}\right)\right] .
\]

Set
\[
B_{\mathcal{C}}(t, x)=\frac{1}{N} \sum_{i, j} P_{t, L}\left(a_{i}-a_{j}+x\right),
\]
so \(B_{\mathcal{C}}(t, 0)=H_{\mathcal{C}}(t)+\Psi_{t}(0)\). The heat representation [27, Lemma 1] is
\[
G_{L}(x)=\frac{1}{\Gamma(\alpha)} \int_{0}^{\infty}\left(P_{t, L}(x)-\frac{1}{N}\right) t^{\alpha-1} \mathrm{~d} t .
\]
Its spectral proof applies to any flat torus. To compare two periodic configurations \(\mathcal{C}\) and \(\mathcal{D}\), set \(S_{\mathcal{C}}(x)=N^{-1} \sum_{i, j} G_{L}\left(a_{i}-a_{j}+x\right)\), and define \(S_{\mathcal{D}}\) using its own period lattice and point count. Each \(S\) has singular part \(g_{s}(x) / q_{s}\). In their heat-integrand difference the background terms are both 1 and the diagonal terms are both \(\Psi_{t}(x)\), so these terms cancel. Uniformly for \(x\) near zero, the remaining difference is bounded by \(C t^{-1} e^{-c / t}\) as \(t \downarrow 0\), because the other image distances are positive, and by \(C e^{-\lambda t}\) as \(t \rightarrow \infty\), by the two torus spectral gaps. Dominated convergence as \(x \rightarrow 0\) consequently gives
\[
V_{s}(\mathcal{C})-V_{s}(\mathcal{D})=\frac{\kappa_{s} q_{s}}{\Gamma(1-s / 2)} \int_{0}^{\infty}\left(H_{\mathcal{C}}(t)-H_{\mathcal{D}}(t)\right) t^{-s / 2} \mathrm{~d} t .
\]
This calculation also covers \(s=0\) : the logarithmic singularity cancels before either endpoint is integrated. \(\square\)

Proof of Corollary 8.1. Periodic configurations. The subtraction in \(H_{\mathcal{C}}\) removes only the coincident point; all other images, including images of the same point, remain. Periodic counting gives
\[
H_{\mathcal{C}}(t)=\frac{1}{4 \pi t} E_{g_{t}}(\mathcal{C}), \quad g_{t}(u)=e^{-u /(4 t)} .
\]
Indeed, every fixed image displacement has its periodic frequency in large disks, and the Gaussian tail is summable uniformly over the finitely many point types. The Gaussian estimate (6.6), with Gaussian parameter \(1 /(4 \pi t)\), multiplied by the positive factor \((4 \pi t)^{-1}\), therefore gives \(H_{\mathcal{C}}(t) \geq H_{A}(t)\) for every \(t>0\).

Applying Lemma 8.2 with \(\mathcal{D}=A\) therefore proves \(V_{s}(\mathcal{C}) \geq V_{s}(A)\) for every periodic \(\mathcal{C}\). Repetition on \(n A\) preserves \(H_{A}\) and hence \(V_{s}(A)\), which proves the stated torus inequality.

The infinite-system field infimum.
Put \(m_{s}=\inf _{E} \mathcal{W}_{s}(E)\), where the infimum runs over all compatible gradients in the fixed- \(p\) class with simple locally finite configurations and unit background. No centered-density assumption is added to this infimum. Proposition B. 1 supplies canonical periodic gradients whose values tend to \(m_{s}\). Each value is at least \(V_{s}(A)\) by the preceding inequality, so \(m_{s} \geq V_{s}(A)\). Conversely the canonical field of \(A\) is admissible, so \(m_{s} \leq V_{s}(A)\). For the configuration infimum we now have
\[
m_{s} \leq W_{s}(A) \leq V_{s}(A)=m_{s},
\]
and every configuration has \(W_{s}(\mathcal{C}) \geq m_{s}\). This lower bound uses inclusion in the field class, not a conversion between disk and square density. The cubic sequence suffices because the heat comparison applies to every period lattice.

The scalar jellium value. Let \(G_{L}\) again denote the mean-zero unit-source Green function of \((-\Delta)^{1-s / 2}\) on \(\mathbb{R}^{2} / L\), as in the heat-comparison lemma. To identify the jellium value, use the physical periodic kernel \(v_{L}=q_{s} G_{L}\) and its regular part \(r_{L}=\lim _{x \rightarrow 0}\left(v_{L}(x)-g_{s}(x)\right)\). The unordered scalar periodic energy, including its self term, is
\[
\mathcal{E}_{\mathrm{per}, L}=\sum_{i<j} v_{L}\left(a_{i}-a_{j}\right)+\frac{N}{2} r_{L}, \quad \frac{2 \mathcal{E}_{\mathrm{per}, L}}{N}=\frac{W_{s, L}}{\kappa_{s}} .
\]
The scalar thermodynamic input, in this notation, is
\[
\lim _{N \rightarrow \infty} \frac{1}{2 N} \min _{\mathbf{a} \in\left(\mathbb{R}^{2}\right)^{N}} J_{s, \sqrt{N}}(\mathbf{a})=\liminf _{N \rightarrow \infty} \frac{1}{N} \min _{\mathbf{a} \in\left(\mathbb{R}^{2} /\left(\sqrt{N} \mathbb{Z}^{2}\right)\right)^{N}} \mathcal{E}_{\mathrm{per}, \sqrt{N} \mathbb{Z}^{2}}(\mathbf{a})=: e_{\mathrm{per}}^{(s)} .
\]
For \(0<s<2\), this is Lewin et al. [20, Section II, (3)-(4), and Section VI, (25), (27)-(31), Theorem 2]; for \(s=0\), it is Lauritsen [18, Section II and Theorem II.1], who also proves existence of the full periodic limit. Both inputs use \(N\) particles against a background of density one and area \(N\), with unrestricted particle positions on the left. Their scalar energies count each pair once. Their periodic kernels have zero mean, and their self contribution is \(N r_{L} / 2\), exactly as in \(\mathcal{E}_{\text {per }, L}\) above.

The approximating periods in Proposition B. 1 are cubic. Every canonical periodic value is at least \(m_{s}\), and the values along that sequence tend to \(m_{s}\). The finite identity \(2 \mathcal{E}_{\text {per }, L} / N=W_{s, L} / \kappa_{s}\) therefore identifies the lower limit in (8.2) as \(e_{\text {per }}^{(s)}=m_{s} /\left(2 \kappa_{s}\right)\).

Confinement to the background square. Finite minimization is unchanged by restricting the particles to \(K_{R}\). Fix the other \(N-1\) particles. For \(0<s<2\), their one-particle potential extends to \(X=(x, z) \in \mathbb{R}^{3}\) as
\[
U(X)=\sum_{j \neq i}\left|X-\left(a_{j}, 0\right)\right|^{-s}-\int_{K_{R}}|X-(y, 0)|^{-s} \mathrm{~d} y .
\]
The background potential is continuous because \(s<2\), the point poles tend to \(+\infty\), and \(U(X)=\) \(-|X|^{-s}+O\left(|X|^{-s-1}\right)\) at infinity. Hence \(U\) attains a negative global minimum away from its point poles.

We use the weighted strong minimum principle: a continuous weak solution \(u \in H_{\text {loc }}^{1}\left(D,|z|^{\gamma} \mathrm{d} X\right)\) of \(\operatorname{div}\left(|z|^{\gamma} \nabla u\right)=0\) on a connected open set \(D\), with \(-1<\gamma<1\), cannot attain an interior minimum unless it is constant [13, Corollary 2.3.10, p. 98]. This follows from their Harnack inequality for \(A_{2}\) weights, Theorem 2.3.8; here \(|z|^{\gamma} \in A_{2}\).

Apply this principle on
\[
D=\mathbb{R}^{3} \backslash\left(\left(K_{R} \times\{0\}\right) \cup\left\{\left(a_{j}, 0\right): j \neq i\right\}\right), \quad \gamma=s-1 .
\]
The function \(U\) is smooth away from these sources and belongs to \(H_{\text {loc }}^{1}\left(D,|z|^{s-1} \mathrm{~d} X\right)\). It is weighted harmonic also across the source-free part of \(z=0\) : there \(\partial_{z} U=O(|z|)\), so \(|z|^{s-1} \partial_{z} U=O\left(|z|^{s}\right) \rightarrow 0\) from both sides. The set \(D\) is connected. Constancy there is incompatible with the negative minimum and \(U \rightarrow 0\) at infinity, so a minimum lies on \(K_{R} \times\{0\}\). For \(s=0\), ordinary harmonicity outside the square and the point poles, together with \(U(x)=\log |x|+o(1)\) at infinity, gives the same conclusion by the ordinary strong minimum principle. Moving each exterior particle to such a minimum does not increase the energy or create a collision. On \(K_{R}^{N}\), the extended energy is lower semicontinuous, finite at a distinct tuple, and diverges at collisions, so its infimum is attained. The confined and unrestricted minima therefore agree, and
\[
e_{\mathrm{Jel}}^{(s)}=2 e_{\mathrm{per}}^{(s)}=\frac{m_{s}}{\kappa_{s}} .
\] \(\square\)

\section*{A Scalar bounds for the Gaussian construction}

The elementary inequalities and scalar error budgets below are the numerical inputs to the interpolation and sign arguments in Sections 4 and 5. We give rational proofs of these bounds. The supplied program verification/arithmetic_bounds.py checks these scalar budgets and the numerical error-propagation majorants in Appendix C, using 512-bit Arb balls, exact rational arithmetic, and exact integer samples of the rounded exponential routine. It does not implement the degree-2000 rational exponential enclosures described below.

The finite matrix certificate has a separate verification. The program verification/numeric_balls.py encloses the exact quadrature arrays at 256-bit precision and tests every strict comparison in Tables 1-3. This is the finite route used in Proposition 3.3; its relation to the exact spectral integrals is supplied by Lemma 3.1.

Appendix C gives a separate conditional floor-rounded rational procedure, with all its error estimates and finite loops. That full matrix construction is not executed by the supplied programs. Commands and dependencies for the two programs are listed in verification/README.md.

\section*{A. 1 Rational enclosures of elementary constants}

Every terminating decimal specifying a parameter or comparison threshold is an exact rational number. Set \(\epsilon=10^{-80}\) and define
\[
\begin{aligned}
& p_{*}=3.14159265358979323846264338327950288419716939937510582097494459230781640628620899, \\
& b_{*}=0.86602540378443864676372317075293618347140262690519031402790348972596650845440001 .
\end{aligned}
\]

Lemma A. 1 (Decimal enclosures). For \(b=\sqrt{3} / 2\), these rationals satisfy
\[
p_{*}<\pi<p_{*}+\epsilon, \quad b_{*}<b<b_{*}+\epsilon .
\]
Proof. Put
\[
A(x)=\sum_{j=0}^{65} \frac{(-1)^{j} x^{2 j+1}}{2 j+1} .
\]
For \(0<x<1\), integrate the finite geometric expansion of \(1 /\left(1+x^{2}\right)\). Its remainder has the sign and magnitude giving \(A(x)<\arctan x<A(x)+x^{133} / 133\). The tangent addition formula gives \(\tan (4 \arctan (1 / 5))=120 / 119\); subtracting an angle with tangent 1/239 gives tangent one, and the resulting angle is in \((0, \pi / 2)\). Therefore \(\pi / 4=4 \arctan (1 / 5)-\arctan (1 / 239)\). The two required rational comparisons are
\[
\begin{aligned}
p_{*} & <16 A(1 / 5)-4\left(A(1 / 239)+239^{-133} / 133\right), \\
16\left(A(1 / 5)+5^{-133} / 133\right)-4 A(1 / 239) & <p_{*}+\epsilon .
\end{aligned}
\]
They follow by clearing positive denominators. Likewise, the second bracket is exactly the pair of integer-square comparisons \(b_{*}^{2}<3 / 4<\left(b_{*}+\epsilon\right)^{2}\). \(\square\)

The threshold in Lemma 6.2 needs only a shorter rational comparison. Squaring gives \(\sqrt{3}<\) 1733/1000. Using the Machin identity proved above, the alternating arctangent series gives
\[
\pi>16\left(\frac{1}{5}-\frac{1}{3 \cdot 5^{3}}\right)-\frac{4}{239}=\frac{281476}{89625}>\frac{157}{50} .
\]
Consequently
\[
\pi(2 / \sqrt{3}-2 / 5)>\frac{157}{50}\left(\frac{2000}{1733}-\frac{2}{5}\right)=\frac{1025838}{433250}>\frac{59}{25}=2.36 .
\]

We will also use a rational enclosure of a real exponential. For rational \(a \geq 0\) and an integer \(q \geq 0\), put \(P_{q}(a)=\sum_{j=0}^{q} a^{j} / j!\). If \(a>0\) and \(q+2>a\), comparison of successive terms in the positive tail gives
\[
\begin{gathered}
P_{q}(a)<e^{a}<P_{q}(a)+\frac{a^{q+1}}{(q+1)!} \frac{1}{1-a /(q+2)}, \\
\frac{1}{P_{q}(a)+\frac{a^{q+1}}{(q+1)!} \frac{1}{1-a /(q+2)}}<e^{-a}<\frac{1}{P_{q}(a)} .
\end{gathered}
\]
Indeed, the first omitted term is \(a^{q+1} /(q+1)!\), and every subsequent ratio is at most \(a /(q+2)<1\). The lower bound is the positive partial sum, and reciprocation reverses the two positive bounds. At \(a=0\) both exponentials equal one. Lemma 3.1 uses only the \(a=1, q=6\) instance to prove \(e<2719 / 1000\); its three final numerical allowances have already been established there.

\section*{A. 2 Scalar bounds for interpolation and signs}

We now evaluate the scalar majorants derived in Sections 4 and 5. The first is the tail bound from Lemma 2.5, for a positive integer \(r\) :
\[
U_{r}(w, c)=\frac{800(w+c) e^{-.70 r}}{1-e^{-.70}}+\frac{5.3(2.54 w / r+2 c) e^{-.187 r}}{1-e^{-.187}} .
\]
In each application, \(w\) bounds the sum of the absolute node coefficients and \(c\) bounds the absolute constant coordinate, summed over the input lists when there are two. Lemma 2.5 then bounds the sum of the absolute transformed jet coordinates over all output nodes \(n \geq r\) by \(U_{r}(w, c)\).

The following strict outward bounds collect the numerical inputs for interpolation and the first sign estimates:

\begin{tabular}[t]{|l|l|l|}
\hline quantity & outward upper bound & allowance used \\
\hline \(U_{168}(1,0)\) & \(1.0670 \cdot 10^{-14}\) & \(1.1 \cdot 10^{-14}\) \\
\hline \(U_{168}(5, .02)\) & \(8.1575 \cdot 10^{-14}\) & \(8.3 \cdot 10^{-14}-10^{-170}\) \\
\hline \(U_{91}(5, .02)\) & \(2.2711 \cdot 10^{-7}\) & \(2.4 \cdot 10^{-7}\) \\
\hline \(\frac{1+(1+2.12) / 2.36}{1.75} \frac{e^{-2.36 \cdot 11}}{1-e^{-2.36}}\) & \(7.7915 \cdot 10^{-12}\) & \(8 \cdot 10^{-12}\) \\
\hline \((2.3+5.6 / 2.36) \sum_{n \in\{1,3,4,7,9\}} e^{-2.36(n-1)}\) & 4.7185 & 4.8 \\
\hline \(\frac{36}{2}\left(2 \cdot 10^{-8}\right) 3(3 \pi)^{2}\) & \(9.5933 \cdot 10^{-5}\) & . 00011 \\
\hline
\end{tabular}
The first tail residual has a deliberately finer margin: \(\left.8.3 \cdot 10^{-14}-8.1575 \cdot 10^{-14}=1.425 \cdot 10^{-15}\right\rangle\) \(10^{-170}\). For the high-node list, the finer \(2.2711 \cdot 10^{-7}\) bound is retained before the target jets are added.

Local target tails and interpolation arithmetic. Write
\[
c_{\text {jet }}=\frac{1+(1+2.12) / 2.36}{1.75}=\frac{548}{413}, \quad \rho=e^{-2.36} .
\]
The target-jet estimate (4.4), monotonicity in \(k \geq 2.36\), and overcounting by all integers show that the target cost from nodes \(n \geq r+1\) is at most \(c_{\text {jet }} \rho^{r} /(1-\rho)\). A small rational check suffices even for the very distant tail:
\[
P_{7}(59 / 25)>1+2.36+2.78+2.19+1.29+.61+.239+.08=10.549>21 / 2 .
\]

Each termwise lower comparison is rational. Thus \(\rho<2 / 21\). Also
\[
\frac{548}{413} \frac{21}{19}<\frac{3}{2}, \quad(21 / 20)^{168}>(21 / 20)^{160}>(3 / 2)^{16}>150 .
\]
The middle inequality follows from \((1+1 / 20)^{10}>1+10 / 20=3 / 2\), and the last follows by comparing \(3^{16}\) with \(150 \cdot 2^{16}\). Therefore the target tail above 168 satisfies the explicit local bound
\[
c_{\text {jet }} \frac{\rho^{168}}{1-\rho}<\frac{548}{413} \frac{21}{19}(2 / 21)^{168}<\frac{3}{2} \frac{10^{-168}}{150}=10^{-170} .
\]
Combining this with the finer \(U_{168}(5, .02)\) row of (A.4) proves the tail allowance \(U_{168}(5, .02)+\) \(10^{-170}<8.3 \cdot 10^{-14}\). This direct rational bound handles the exponent \(2.36 \cdot 168=396.48\), outside the range of exponents used in the degree-2000 comparisons below.

The same local estimate for the first high node 91 gives
\[
c_{\text {jet }} \frac{e^{-2.36 \cdot 90}}{1-e^{-2.36}}<\frac{3}{2} 10^{-90}<10^{-89} .
\]
Thus the transformed and target contributions to the high-list norm obey \(U_{91}(5, .02)+10^{-89}<\) \(2.4 \cdot 10^{-7}\). The finer \(U_{91}\) bound leaves the margin needed to include the target jets.

The same \(\rho<2 / 21\) gives a direct bound for the first five target jets:
\[
\frac{548}{413}\left(1+(2 / 21)^{2}+(2 / 21)^{3}+(2 / 21)^{6}+(2 / 21)^{8}\right)<1.35 .
\]
The reference-list bound in (A.4) includes the extras, so their combined norm is below 4.8. Their constant coordinates also retain a stronger bound. For \(k \geq 2.36\), the first expression below is negative and the second positive, whence
\[
|-.0074+.0115 / k|+|.0096-.017 / k|=.017-.0285 / k<.02 .
\]
The first-five jet bound and the quadrature-operator bound imply \(1.35+\left(4000+2 \cdot 10^{-27}\right) 4.8<20000\) for the combined data norm used in the geometric residual.

For clarity, the remaining local inverse and residual arithmetic is
\[
\begin{gathered}
\frac{36}{1-.004^{8}}<37, \quad \frac{37}{1-37\left(2 \cdot 10^{-27}\right)}<40, \\
\left(1.1 \cdot 10^{-14}\right)(1+40 \cdot 4000)=1.760011 \cdot 10^{-9}<1, \\
20000(.004)^{8}=1.31072 \cdot 10^{-15}<1.4 \cdot 10^{-15} .
\end{gathered}
\]
The finite residual is consequently bounded by \(8 \cdot 10^{-12}+10^{-24}+1.4 \cdot 10^{-15}<10^{-11}\) after its three terms have been derived in Section 4. For the correction inequalities (4.15), put \(\beta=1.1 \cdot 10^{-14}\). Their rational solution is bounded by
\[
u_{\mathcal{T}} \leq \frac{8.3 \cdot 10^{-14}+40 \beta \cdot 10^{-11}}{1-\beta(1+40 \cdot 4000)}, \quad u_{\mathcal{F}} \leq 40\left(10^{-11}+4000 u_{\mathcal{T}}\right) .
\]
The denominator is positive by the preceding Schur bound, and the two right sides give \(u_{\mathcal{F}}+u_{\mathcal{T}}<\) \(1.3681 \cdot 10^{-8}<2 \cdot 10^{-8}\). Together with the operator-derived inequalities (4.15), this proves the correction bound. The reference norm then gives a combined exact-list norm below \(4.8+2 \cdot 10^{-8}<5\), with the fixed constant coordinates still bounded by .02.

Half-gap and tail sign arithmetic. For the Taylor remainder in (5.5), put
\[
\mathcal{R}(m, Y, \nu)=\frac{Y^{-\nu} 36 \cdot 5}{(41+\nu)!(1-3 \pi Y /(42+\nu))}\left((\pi Y)^{41+\nu}+3 \sum_{j=1}^{6} e^{-\pi \operatorname{Im} z\left(t_{j}\right) m}\left(\pi\left|z\left(t_{j-1}\right)\right| Y\right)^{41+\nu}\right) .
\]
The denominators are positive for the four tuples below; for example, \(3 \pi Y /(42+\nu) \leq(9 \pi / 2) / 42<1\). The sum of six nonnegative candidates dominates the maximum in the analytic remainder. The strict outward bounds are

\begin{tabular}[t]{|l|l|}
\hline \((m, Y, \nu)\) & \(\mathcal{R}(m, Y, \nu)\) is below \\
\hline (0, 1/2, 0) & \(1.8 \cdot 10^{-19}\) \\
\hline (1,1,2) & \(1.0 \cdot 10^{-11}\) \\
\hline (3, 1, 2) & \(3.0 \cdot 10^{-16}\) \\
\hline (4,3/2,2) & \(2.0 \cdot 10^{-11}\). \\
\hline
\end{tabular}
The included-moment quadrature cost is separately at most \(41 \cdot 4 \cdot 5 \cdot 10^{-31}=8.2 \cdot 10^{-29}\). Adding it to each displayed remainder still gives less than \(10^{-8}\). As proved after (5.5), the bound decreases when \(m\) increases or \(Y\) decreases, so these four tuples cover every half-gap.

The two target-support Taylor tails satisfy
\[
\frac{e^{6}}{6} \frac{3^{41}}{41!} \frac{1}{1-3 / 42}<8 \cdot 10^{-29}<10^{-6}, \quad 6 \frac{6^{41}}{43!} \frac{1}{1-6 / 44}<10^{-20}<10^{-6} .
\]
These estimates are applied after the parameter monotonicity and signed half-gap cases in Lemma 5.1; in particular, \(K \leq 6\) also in the final unbounded parameter box.

At \(s_{0}=89.5\), the four terms in the tail second-derivative majorant obey
\[
\begin{aligned}
& 36 \pi^{2}\left(2.4 \cdot 10^{-7}\right)+3(3 \pi)^{2} 36 \cdot 5 e^{-.70 s_{0}} \\
& \quad+1.25(1.32 \pi)^{2}\left(2.54 \cdot 5 / s_{0}+.04\right) e^{-.187 s_{0}}+2.36 e^{-2.36\left(s_{0}-1\right)}<8.5485 \cdot 10^{-5}<.0002 .
\end{aligned}
\]
The last term is the supremum of \(k e^{-k\left(s_{0}-1\right)}\) for \(k \geq 2.36\) : its logarithmic derivative is \(1 / k-\left(s_{0}-1\right)<\) 0 there. The smallest endpoint ratio for the divided periodic product satisfies \(12-8 \sqrt{2}>.6862>.68\). The midpoint identities and logarithmic concavity in Lemma 5.3 extend this endpoint bound to every nearest-node half-gap.

The final numerical implications are elementary once their separate error terms and barriers have been proved:
\[
.001-.00011-.000001-.000001=.000888>0, \quad .0021-2 \cdot 10^{-8}>.002, \quad .68 \cdot .002>.0001 .
\]
These give, respectively, the bounded-range quotient margin, the exact low-node rational margin, and the comparison with the tail remainder.

A nonmatrix rational route for these scalars. For the three \(U_{r}\) evaluations and the referencelist, omitted-jet, deleted-quotient, four half-gap-remainder, two target-support-tail, second-derivative, and product endpoint comparisons above, use (A.3) with \(q=2000\). Square roots, when present, are enclosed between positive rationals of width \(10^{-80}\) whose squares straddle the radicand. Explicitly, write a radicand as \(A_{\text {num }} / A_{\text {den }}\) with positive integers \(A_{\text {num }}, A_{\text {den }}\). Integer search over \(0 \leq m<3 \cdot 10^{80}\) finds \(m\) with \(m^{2} A_{\text {den }} \leq 10^{160} A_{\text {num }}<(m+1)^{2} A_{\text {den }}\). Then \(m / 10^{80} \leq \sqrt{A_{\text {num }} / A_{\text {den }}}<(m+1) / 10^{80}\); equality at the lower endpoint is kept exact. The radicands used here exceed one, so both bracket endpoints are positive. The tail and interpolation comparisons need only rational arithmetic and
exponential enclosures, with positive geometric denominators. The deleted-quotient, half-gap-remainder, and second-derivative comparisons also use the \(\pi\) output of Lemma A.1; they do not need its \(b\) output. For the half-gap remainders,
\[
\operatorname{Im} z(t)=\frac{B h}{t^{2}+h^{2}}-h, \quad|z(t)|^{2}=h^{2}+\frac{B\left(B-2 h^{2}\right)}{t^{2}+h^{2}}
\]
at rational \(t=t_{j}\), so only the latter positive rational radicand needs a square-root bracket. For \(0 \leq t \leq 1,1<4 / 25+304 / 261 \leq|z(t)|^{2}<9\), by this formula and \(|z|<3\). The endpoint ratio uses a bracket for \(\sqrt{2}\), whose radicand also lies between one and nine. Thus each of these scalar comparisons requires no matrix construction.

All exponential magnitudes in this list are below 250: the largest explicit target phase is \(2.36\left(s_{0}-1\right)=208.86\), the largest tail phase is \(.70 \cdot 168=117.6\), and the four half-gap phases are below \(\pi \cdot 3 \cdot 4<38\) by \(|z|<3\). Finite rational evaluation with \(q=2000\) and the indicated root brackets gives the printed outward margins. The two more distant target-jet tails instead use the local \(P_{7}(59 / 25)\) calculation above; the quadrature proof uses \(q=6\).

\section*{B Periodic approximation for the field energy}

Fix \(s\) and the exponent \(p\) as in Section 8. Throughout this appendix we suppress the subscript \(s\) in \(g_{s}, w_{s}, \kappa_{s}, f_{s, \eta}, \mathcal{W}_{s, \eta}, \mathcal{W}_{s}\), and \(V_{s}\), retaining the same order of limits. Thus \(L=-\operatorname{div}(w \nabla \cdot)\), \(L g=\kappa \delta_{0}\), and \(\kappa=2 \pi\) for the planar logarithm, whereas \(\kappa=4 \pi\) for \(g(X)=|X|^{-s}, 0<s<2\), with \(k=1, \gamma=s-1\), and \(w=|y|^{\gamma}\) on the full extension space; for the logarithm set \(k=0, \gamma=0\), and \(w=1\). A compatible field also satisfies \(w E \in L_{\text {loc }}^{1}\); its equation is understood through the finite weak integrals \(\int \omega E \cdot \nabla \varphi\). This requirement is automatic whenever a truncation has finite local weighted energy. Write \(K_{R}=[-R / 2, R / 2]^{2}\) and
\[
Q_{\eta}(E, R)=\int_{K_{R} \times \mathbb{R}^{k}} w\left|E_{\eta}\right|^{2}, \quad F_{\eta}=\int_{\mathbb{R}^{2}} f_{\eta}(x, 0) d x= \begin{cases}\pi \eta^{2} / 2, & s=0, \\ \pi s \eta^{2-s} /(2-s), & s>0 .\end{cases}
\]

