# Two ways to leave the triangular lattice

Throughout, \(b=\sqrt{3}/2\), \(v_1=(1,0)/\sqrt b\), \(v_2=(1/2,b)/\sqrt b\) and \(A=\mathbb Zv_1+\mathbb Zv_2\). Its dual basis is \(g_1=(\sqrt b,-1/(2\sqrt b))\), \(g_2=(0,1/\sqrt b)\), with \(v_i\cdot g_j=\delta_{ij}\). We use \(s(k)=b|k|^2\) and \(k_\alpha(x)=e^{-\pi\alpha|x|^2}\). Energies are per particle and count ordered pairs. A density-one Bravais lattice has diffraction weight one at each reciprocal point, including the forward atom. Radial projection sends these atoms to their \(s\)-values and adds weights when radii coincide.

## 1. Strain moves the strongest lines

Set \(T_t=\operatorname{diag}(e^t,e^{-t})\) and \(L_t=T_t A\), so \(\det T_t=1\) and \(L_t^*=T_t^{-T} A^*\). On a lattice the disk-limit Gaussian energy equals the lattice sum by absolute convergence and exhaustion. Fourier duality gives a second numerical expression,

\[
E_\alpha(L_t)=\sum_{a\ne0}e^{-\pi\alpha|T_ta|^2}
=\alpha^{-1}\sum_{g\in A^*}e^{-\pi |T_t^{-T}g|^2/\alpha}-1.
\]

Write \(a=r(\cos\theta,\sin\theta)\) and \(u=\pi\alpha r^2\). The squared norm is \(r^2[\cosh(2t)+\cos(2\theta)\sinh(2t)]\). The sixfold orbit averages of \(\cos(2\theta)\) and \(\cos^2(2\theta)\) are \(0\) and \(1/2\). Termwise differentiation twice is justified by a summable polynomial times a Gaussian, uniformly for \(t\) near zero. Therefore

\[
\delta_\alpha(t)=E_\alpha(L_t)-E_\alpha(A)=C_\alpha t^2+O(t^3),
\qquad C_\alpha=\sum_{a\in A\setminus\{0\}}e^{-u}(u^2-2u).
\]

For \(\alpha\ge1\), \(u\ge\pi/b>2\), so \(C_\alpha>0\) term by term. Let \(W_s\) be the RMS displacement from \(s=1\) of the six reciprocal vectors inherited from the first shell, weighted equally. Substitution of the six reciprocal directions gives

\[
W_s^2=(\cosh(2t)-1)^2+\tfrac12\sinh^2(2t),\qquad
\frac{W_s}{\sqrt{\delta_\alpha(t)}}\longrightarrow \sqrt{2/C_\alpha}.
\]

Consequently the square-root exponent is attained on a family of exact Bravais lattices. The observable measures a split first shell in the squared-radius coordinate. Individual Bragg atoms still have zero intrinsic linewidth.

| \(\alpha\) | \(C_\alpha\) | \(\delta_\alpha(0.01)\) | two-point log slope of \(W_s\) vs. \(\delta\) |
|---:|---:|---:|---:|
| 1 | 0.9530470 | \(9.279743\,10^{-5}\) | 0.500954 |
| 2 | 0.1616217 | \(1.562675\,10^{-5}\) | 0.501214 |
| 4 | 0.0005436471 | \(5.147686\,10^{-8}\) | 0.502018 |

The slope uses \(t=0.001,0.002\). At \(t=0.01\), \(W_s=0.01414449\) for all three interactions. The small \(C_4\) shows why a bound uniform in the interaction parameter requires separate work.

## 2. A two-point basis creates weak lines far from the shells

Set \(e=g_1/|g_1|=(b,-1/2)\). Move each point \(m v_1+n v_2\) by \((-1)^m h e\), keeping periods \(2v_1,v_2\). The motif has two sites per area two. Its reciprocal vectors are \(G=u g_1/2+v g_2\), \(u,v\in\mathbb Z\). The amplitude per particle is the average of the two motif phases. Taking the squared modulus gives the normalized atom weight

\[
w_h(G)=
\begin{cases}
\cos^2(2\pi hG\cdot e),&u\text{ even},\\
\sin^2(2\pi hG\cdot e),&u\text{ odd}.
\end{cases}
\]

In particular, \(G=g_1/2\) has the fixed coordinate \(s=1/4\) and weight \(\sin^2(\pi h/\sqrt b)\). This is the weight of one atom. The opposite vector contributes the same weight to the radial projection. The direct energy averages over both starting sites. For \(a=m v_1+n v_2\) with \(m\) even the displacement cancels. Odd \(m\) contributes the average of \(k_\alpha(a+2he)\) and \(k_\alpha(a-2he)\). With \(p=\pi\alpha\), Taylor expansion and \(a\cdot e=\sqrt b\,m\) yield

\[
\delta_\alpha(h)=D_\alpha h^2+O(h^4),\qquad
D_\alpha=\sum_{m\ {\rm odd},\,n\in\mathbb Z}e^{-p|a|^2}
\left(8p^2b m^2-4p\right).
\]

The coefficient is positive for \(2\pi\alpha b>1\). The satellite persists for all sufficiently small nonzero \(h\), even though its weight vanishes proportionally to \(\delta_\alpha\). Any assertion that every nonzero peak must approach the interpolation nodes fails on this family. At \(\alpha=1\), \(D_1=5.9381364\).

| \(h\) | \(\delta_1(h)\) | single-atom weight at \(s=1/4\) | weight / excess |
|---:|---:|---:|---:|
| 0.001 | 0.000005938136 | 0.00001139639 | 1.91919 |
| 0.010 | 0.0005938124 | 0.001139211 | 1.91847 |

For the reciprocal energy check we use \(E_\alpha=\alpha^{-1}\sum_G e^{-\pi |G|^2/\alpha}w_h(G)-1\). The forward weight is one.

## 3. Nonsharp control for both slacks

Choose \(f=k_2/2\) at \(\alpha=1\). Then \(0\le f\le k_1\) and \(\widehat f(G)=e^{-\pi|G|^2/2}/4>0\). Let \(P\) be the ordered-pair sum per particle of \(k_1-f\) and \(F=\sum_{G\ne0}\widehat f(G)w_h(G)\). Periodic Poisson summation gives \(E_1=P+F+\widehat f(0)-f(0)=P+F-1/4\). Neither raw lattice slack vanishes. The check computes \(P\) in real space and \(F\) in reciprocal space, with \(G=0\) explicitly excluded from \(F\).

| configuration | \(P\) | \(F\) |
|---|---:|---:|
| \(A\) | 0.1574757873144484 | 0.2521194796494800 |
| two-point basis, \(h=0.01\) | 0.1580344202073638 | 0.2521546591596102 |

The increment \([P(h)-P(0)]+[F(h)-F(0)]\) and the independently accumulated real-space energy excess both give \(0.0005938124030455683\) in binary64. This checks the self and forward terms in the periodic implementation. Evaluation of the atomic sharp certificate on this two-point basis is a separate step.

## 4. False shells and a supercell selection effect

Enumeration of \(m^2+mn+n^2\) through 165 gives the following interpolation nodes with no triangular vector:

\[
40,45,55,72,85,88,99,115,120,135,136,145,153,160,165.
\]

The enumeration is exhaustive since \(m^2+mn+n^2\ge3\max(m^2,n^2)/4\). There is a stronger restriction on a cell whose periods are commensurate with \(A\). Every allowed reciprocal vector has rational coordinates \(x,y\) in the dual basis. Thus \(s=x^2-xy+y^2\) is a rational Eisenstein norm. For any prime \(p\equiv2\bmod3\), the congruence \(u^2-uv+v^2\equiv0\bmod p\) forces \(p\) to divide both \(u\) and \(v\). Indeed, if \(v\) is a unit and \(u/v\ne-1\), its negative would be a nontrivial cube root of unity modulo \(p\); the exceptional value \(-1\) cannot solve the congruence for \(p\ne3\). Removing common factors of \(p\) shows that all such primes have even valuation in a nonzero rational norm. The usual Eisenstein norm criterion is also sufficient for a positive integer to be represented by \(m^2+mn+n^2\): in the Euclidean Eisenstein integer ring, 3 is ramified, primes \(p\equiv1\bmod3\) split, and inert factors of even multiplicity are norms of rational integers. Hence a false integer shell cannot carry an exact reciprocal atom of an \(A\)-commensurate periodic cell, for any motif. For 40 the obstructing prime 5 already occurs to odd order.

This restriction concerns reciprocal positions only. Real-space motif differences can vary continuously. Future numerical work should tabulate mass in a band around 40, varying its width and the cell size or orientation. A single commensurate cell measured exactly at 40 would give a zero by construction for every motif.

## 5. Numerical accuracy and scope

The script uses ordinary IEEE binary64 arithmetic, compensated-quality summation via Python’s \(\mathrm{fsum}\), and all pairs of integer indices between \(-24\) and \(24\). The maximum absolute direct–reciprocal discrepancy over both families and all tabulated perturbations, including negative \(t\) for the symmetric derivative, was \(2.18\,10^{-16}\).

An analytic bound separates failure to cover the infinite sums from floating-point error. In the slowest reciprocal sum \(s=b|u g_1/2+v g_2|^2\ge(u^2+v^2)/8\). For \(|t|,|h|\le0.04\), \(1\le\alpha\le4\), every energy summand is bounded by \(1.1\exp[-c(m^2+n^2)]\), \(c=\pi/(32b)\). This uses the least eigenvalue \(1/2\) of the triangular coordinate quadratic form, the strain factor \(e^{-0.08}\), and the displacement bound \(|a+d|^2\ge|a|^2/2-|d|^2\), \(|d|\le0.08\). Summing over the union of the two tails beyond \(K=24\) gives

\[
1.1\cdot4(1+\sqrt{\pi/c})\,\frac{e^{-cK^2}}{2cK}<3\cdot10^{-28}.
\]

This tail estimate applies to the energy sums. The analytic coefficient formulas were evaluated by the same cutoff, with their small-amplitude limits checked separately against the energies. The reported floating-point values are numerical evidence. The two explicit models probe a homogeneously strained single crystal and a bounded periodic basis displacement. Neither model samples grain boundaries or thermal equilibrium.
