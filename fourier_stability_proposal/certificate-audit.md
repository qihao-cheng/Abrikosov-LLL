# Audit of the atomic certificate and the off-node sharpness example

**Scope and verdict.** This is a second AI calculation of the normalization, reciprocal parameter and finite-band bound in [certificate.md](certificate.md). Both prefactors and the common coefficient \(0.00024\) agree with the primary manuscript. The two-point motif also gives an analytic lower example for the band away from all nodes. The work uses the preprint's exact interpolation and sign estimates as inputs. It does not independently certify their finite arithmetic or provide human sign-off.

The source is OpenAI's *An atomic certificate for triangular-lattice universal optimality*, dated 26 September 2026. The page numbers below refer to the printed original. The corresponding ranges in the local TeX are 338–391 (reciprocity), 661–701 (coordinate and sine product), 730–759 (interpolation), 1692–1718 (jets), 1948–2033 (small cells) and 2088–2149 (tail and normalization). [Original PDF](../papers/00_openai_090/An-atomic-certificate-for-triangular-lattice-universal-optimality-September-26-2026/paper.pdf) · [Original TeX](../papers/00_openai_090/An-atomic-certificate-for-triangular-lattice-universal-optimality-September-26-2026/build/main.tex)

## 1. Undoing the normalization for \(\alpha\ge1\)

In §3, the two arguments have the same convention \(s(v)=b|v|^2\), \(b=\sqrt3/2\). Fourier transformation acts on the whole radial function on \(\mathbb R^2\), and primes in Eq. (10) denote derivatives in \(s\). The inputs give \(F_1=U_1+\widehat U_2\), \(F_2=U_2+\widehat U_1\). Since \(U_2\) is even, \(\widehat F_1=F_2\) under the transform with phase \(-2\pi i x\cdot\xi\). The functions used for interpolation are \(J_i(s)=e^{\pi h s}F_i(s)\), with \(h=17/50\). [Primary manuscript, p. 10, Eq. (10)](../papers/00_openai_090/An-atomic-certificate-for-triangular-lattice-universal-optimality-September-26-2026/paper.pdf#page=10)

Write \(z^{-1}=\pi(\alpha/b-h)\) and \(G(s)=Q_1 z e^{(1-s)/z}\). Set \(D=G(0)=Q_1 z e^{1/z}>0\). Expanding the vanishing sine factor of \(P\) at \(s=1\) gives \(Q_1=P''(1)/2=(\pi/18)^2\prod_{i\in I\setminus\{1\}}(2\sin(\pi(1-i)/36))^2\). Now
\[
\frac{e^{-\pi h s}G(s)}{D}
=e^{-(\pi h+1/z)s}
=e^{-\pi\alpha s/b}=k_\alpha(v).
\]
Applying the same division by \(D\) to the physical \(F_1\) gives \(f_\alpha(x)=F_1(s(x))/D\), and linearity gives \(\widehat f_\alpha(\xi)=F_2(s(\xi))/D\). Consequently
\[
k_\alpha(x)-f_\alpha(x)=\frac{e^{-\pi hs(x)}}{D}(G-J_1)(s(x)),\qquad
\widehat f_\alpha(\xi)=\frac{e^{-\pi hs(\xi)}}{D}J_2(s(\xi)).
\]
The factor \(b\) enters solely through the two evaluations of \(s\) and the choice of \(z\). One need not transform \(e^{-\pi h s}J_1(s)\) a second time or change variables in the shell distance. [Primary manuscript, §6.4, p. 28](../papers/00_openai_090/An-atomic-certificate-for-triangular-lattice-universal-optimality-September-26-2026/paper.pdf#page=28)

## 2. What the deleted jets imply

For the nearest **positive** node \(m\), put \(v=s-m\). Matching the value and the \(s\)-derivative in Eq. (10), repeated in Eq. (39), identifies \((G-J_1)/v^2\) and \(J_2/v^2\) with the deleted remainders in Eq. (40). At the node interpret each quotient continuously by one half of the relevant second derivative. [Primary manuscript, p. 23, Eqs. (39)–(40)](../papers/00_openai_090/An-atomic-certificate-for-triangular-lattice-universal-optimality-September-26-2026/paper.pdf#page=23)

The ordinary near-cell margins are at least \(0.032\) on the left of 1, \(0.007\) on the Fourier side to the right of 1, and \(0.00024\) on \([2,14.5]\). The two tail margins are \(0.0039891\) and \(0.00024037\). On the remaining real-side half-cell let \(B=v^2+4zv+6z^2\), \(0\le v\le1\). The manuscript bounds the divided remainder below by \(H/B\), where the cubic \(H\) has first Bernstein coefficient at least \(0.017v\) and the other three at least \(0.0095\). In the same variable \(z/Z\), the cubic coefficients of \(B\) are degree elevations of the quadratic ones. The first is \(v^2\le v\), the others at most \(3.5\). Therefore all four coefficients of \(H-0.0027B\) are nonnegative, including at \(v=0\), and \(B>0\) since the physical \(z\) is positive. This checks the extra lower bound used in the working proof. [Primary manuscript, Prop. 6.4, pp. 25–27](../papers/00_openai_090/An-atomic-certificate-for-triangular-lattice-universal-optimality-September-26-2026/paper.pdf#page=25)

Since \(|v|=d(s,\mathcal N)\), the common minimum of these margins yields \(c_\alpha(S)=0.00024 e^{-\pi h S}/D\) on \(0\le s\le S\). At \(s=0\), \(m=1\), so \(d=1\); there is no added zero at the origin. At positive nodes the prescribed jets vanish and the quotient has a strictly positive limit. This proves exact order two in the coordinate \(s\) for both slacks, using the smoothness supplied by the manuscript.

## 3. The reciprocal parameter \(0<\alpha<1\)

Put \(\beta=1/\alpha\). The product of two one-dimensional Gaussian transforms is \(\widehat k_\alpha(\xi)=\alpha^{-1}\exp(-\pi|\xi|^2/\alpha)=\alpha^{-1}k_\beta(\xi)\). Define \(f_\alpha=k_\alpha-\alpha^{-1}\widehat f_\beta\) as in Lemma 2.1. Direct subtraction gives \(k_\alpha-f_\alpha=\alpha^{-1}\widehat f_\beta\). Fourier inversion gives \(\widehat{\widehat f_\beta}(\xi)=f_\beta(-\xi)=f_\beta(\xi)\), so \(\widehat f_\alpha=\alpha^{-1}(k_\beta-f_\beta)\). Both identities act at the same argument. Applying the large-parameter bounds at that argument gives \(c_\alpha(S)=\alpha^{-1}c_\beta(S)\). The factor \(\alpha^{-1}\) comes from the Fourier transform in dimension two. No factor of \(\alpha\) enters \(S\), \(s\), or \(d(s,\mathcal N)\). [Primary manuscript, p. 5, Lemma 2.1](../papers/00_openai_090/An-atomic-certificate-for-triangular-lattice-universal-optimality-September-26-2026/paper.pdf#page=5)

## 4. A lower example for the first frequency band

Take the doubled triangular cell with sites displaced by \((-1)^m h e\) along \(e=g_1/|g_1|\), as in [the experiment notes, §2](experiments/analysis.md). For the reciprocal site \(G=u g_1/2+v g_2\),
\[
4s(G)=(u-v)^2+3v^2 .
\]
The fixed band \(1/8\le s\le3/8\) has distance at least \(5/8\) from the positive interpolation nodes and avoids the forward peak. Exactly the two reciprocal sites \(G=\pm g_1/2\) lie there. At either site the two motif phases give the intensity \(\sin^2(\pi h/\sqrt b)\). Take the disk limit first. Periodic diffraction gives total band mass \(M(h)=2\sin^2(\pi h/\sqrt b)\), since neither endpoint of the band carries a reciprocal atom.

At \(\alpha=1\), let \(a=m v_1+n v_2\) and use \(a\cdot e=\sqrt b\,m\). For odd \(m\) the kernel is averaged at \(a\pm2he\), and the even \(m\) terms cancel in the energy difference. Taylor expansion of the average gives
\[
\delta_1(h)=B_1h^2+O(h^4),\qquad
B_1=\sum_{m\ {\rm odd},\,n\in\mathbb Z}e^{-\pi|a|^2}(8\pi^2 b m^2-4\pi)>0 .
\]
Termwise expansion follows from Gaussian decay and a summable envelope for the fourth derivatives for bounded \(h\). Each summand is positive because \(m^2\ge1\) and \(2\pi b>1\). Thus
\[
\lim_{h\to0}\frac{M(h)}{\delta_1(h)}=\frac{2\pi^2}{bB_1}>0 .
\]
This example makes the linear upper rate sharp in general, already at the fixed parameter \(\alpha=1\). It does not prescribe a lower rate in every band or for every configuration. The argument is analytic and does not rely on a fitted numerical slope.
