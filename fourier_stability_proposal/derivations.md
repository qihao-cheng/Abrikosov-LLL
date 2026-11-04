# From a Gaussian energy deficit to two shell moments

**Standing conditional status.** Assume the relevant claims of the unreviewed manuscripts ①/②/④. The specific input here is ① Thm. 1.2 and the margins in the proof of Prop. 6.4. The deductions in this note are AI-assisted working proofs. See the [project dependency and review index](STATUS.md).

These proofs use the sharp auxiliary construction in OpenAI, *An atomic certificate for triangular-lattice universal optimality* (26 September 2026), Lemmas 2.1–2.2 and the proof of Proposition 6.4. The explicit lower bound extracted from that proof, including its exceptional half-cell, is worked out in [certificate.md](certificate.md). The results below concern the ordered-pair energy. Halving the energy convention also halves the deficit and the coefficient on the right scale. [Primary manuscript](https://github.com/openai/math/tree/main/preprints/An-atomic-certificate-for-triangular-lattice-universal-optimality-September-26-2026)

## 1. Objects and hypotheses

Put $b=\sqrt3/2$, let $A$ be the density-one triangular lattice with nearest-neighbor distance $a=b^{-1/2}$, and set $s(v)=b|v|^2$. Let $\mathcal N$ be the positive integers with residues $0,1,3,4,7,9,12,13,16,19,21,25,27,28,31$ modulo 36, and $d(s)=\operatorname{dist}(s,\mathcal N)$. In particular $d(0)=1$. Frequencies are in cycles per unit length, with Fourier kernel $e^{-2\pi i x\cdot \xi}$. The positive shell set of $A$ and $A^*$ is $\mathcal L=\{m^2+mn+n^2>0:m,n\in\mathbb Z\}$.

Let $C$ be a locally finite set with $N_R=\#(C\cap B_R)$ and $N_R/(\pi R^2)\to1$. Write $C_R=C\cap B_R$ and define
$$
\nu_R=N_R^{-1}\sum_{x\ne y\in C_R}\delta_{x-y},\qquad
d\sigma_R(\xi)=N_R^{-1}\left|\sum_{x\in C_R}e^{2\pi i x\cdot\xi}\right|^2d\xi .
$$
For $\alpha>0$ put $k_\alpha(v)=e^{-\pi\alpha |v|^2}$, $e_{\alpha,R}=\int k_\alpha\,d\nu_R$, $E_\alpha(C)=\liminf_{R\to\infty}e_{\alpha,R}$ and $\delta_\alpha=E_\alpha(C)-E_\alpha(A)$. We assume $\delta_\alpha<\infty$. Let
$$
P_\alpha=k_\alpha-f_\alpha,\qquad H_\alpha=\widehat f_\alpha .
$$
Both are nonnegative. Sharpness and Poisson summation give $E_\alpha(A)=H_\alpha(0)-f_\alpha(0)$. The explicit certificate gives $\min(P_\alpha(v),H_\alpha(v))\ge c_\alpha(S)d(s(v))^2$ whenever $s(v)\le S$, with $c_\alpha(S)>0$.

## 2. A finite identity and the forward scattering peak

Fourier inversion of each term of the finite exponential sum yields
$$
e_{\alpha,R}=\int P_\alpha\,d\nu_R+\int H_\alpha\,d\sigma_R-f_\alpha(0).
$$
Indeed the integral on the right before subtracting $f_\alpha(0)$ includes all pairs of $f_\alpha$ and the omitted diagonal contributes exactly $N_R f_\alpha(0)$ before normalization. Thus at finite radius, subtracting $E_\alpha(A)$ leaves the full Fourier integral **minus $H_\alpha(0)$**. An arbitrary finite disk need not have nonnegative excess.

For fixed $\eta>0$ one has $\liminf_R\sigma_R(B_\eta)\ge1$. To see the normalization, choose a smooth cutoff $\phi$, equal to 1 on $B_1$, supported in $B_{1+u}$, and between zero and one. Test the window amplitude against $R^2\widehat\phi(R\xi)$. Inversion gives $N_R$ over the full plane. The part outside $B_\eta$ is bounded by $N_R\int_{|v|>\eta R}|\widehat\phi(v)|dv=o(N_R)$. Cauchy–Schwarz and Plancherel on the retained ball give
$$
\sigma_R(B_\eta)\ \ge\ \frac{N_R(1-o(1))^2}{R^2\|\phi\|_2^2}.
$$
Now $\|\phi\|_2^2\le\pi(1+u)^2$. Take the large-radius lower limit, then $u\downarrow0$.

Fix $r>0$ and let $R_j$ be **any** sequence tending to infinity with $e_{\alpha,R_j}\to E_\alpha(C)$. For $0<\eta<r$, nonnegativity allows us to retain the entire real slack, the Fourier slack on $|\xi|\ge r$, and the contribution from $B_\eta$. The latter has lower limit at least $\min_{B_\eta}H_\alpha$. Hence
$$
\limsup_j\left(\int P_\alpha\,d\nu_{R_j}
 +\int_{|\xi|\ge r}H_\alpha\,d\sigma_{R_j}\right)
 \le \delta_\alpha+H_\alpha(0)-\min_{B_\eta}H_\alpha .
$$
The left side is independent of $\eta$. Continuity lets $\eta\downarrow0$ and removes the entire cutoff error. This two-radius argument is stronger than splitting at the observed radius. An estimate with $r=r_j\downarrow0$ would need additional control on the window transform.

## 3. The joint shell bound

For fixed $S>0$ define the observable
$$
T_R(r,S)=\int_{s(x)\le S}d(s(x))^2\,d\nu_R(x)
 +\int_{|\xi|\ge r,\ s(\xi)\le S}d(s(\xi))^2\,d\sigma_R(\xi).
$$
Section 2 and the common lower bound on $P_\alpha,H_\alpha$ prove
$$
\boxed{\displaystyle \limsup_j T_{R_j}(r,S)\le\delta_\alpha/c_\alpha(S).}
$$
By $1_{\{d\ge u\}}\le d^2/u^2$, the sum of the two **unnormalized masses** in these bands with $d\ge u$ has limsup at most $\delta_\alpha/[c_\alpha(S)u^2]$. At $\delta_\alpha=0$, every fixed region bounded away from the nodes and the Fourier origin loses all mass along the specified radii. For positive excess, a normalized root-mean-square deviation of order $\sqrt{\delta_\alpha}$ follows in a subband only if the mass there has a positive lower bound. No mass at a particular node is guaranteed. The result makes no assertion about azimuthal intensities, peak profiles, full widths at half maximum, or scaling the observed frequencies to zero. Up to $S=39$ the nearest positive interpolation nodes can all be chosen from $\mathcal L$ (the last is 39 and the next node is 40). Beyond this range the distinction matters.

## 4. Completely monotone potentials on a common subsequence

Let $g(t)=\int_{(0,\infty)}e^{-\pi\alpha t}\,\mu(d\alpha)$ with a positive, nonzero, locally finite measure, $E_g(A)=\sum_{a\ne0}g(|a|^2)<\infty$, and $E_g(C)<\infty$. Finite lattice energy excludes an atom at $\alpha=0$. Fix a compact interval $I\subset(0,\infty)$ with $0<\mu(I)<\infty$. The explicit $c_\alpha(S)$ is Borel, bounded above and bounded away from zero on $I$ (piecewise continuous at $\alpha=1$, with the same limiting bound). Set $c_{g,I}(S)=\int_I c_\alpha(S)\,\mu(d\alpha)>0$.

Choose an energy-realizing sequence for $g$; pass to a subsequence along which $T_{R_j}\to L=\limsup T_{R_j}$, possibly infinite. For every fixed $\alpha$ and $\eta<r$, the finite identity gives
$$
e_{\alpha,R_j}\ge
c_\alpha(S)T_{R_j}
+\min_{B_\eta}H_\alpha\,\sigma_{R_j}(B_\eta)-f_\alpha(0).
$$
First take the lower limit, then $\eta\downarrow0$. This gives $\liminf e_{\alpha,R_j}\ge E_\alpha(A)+c_\alpha(S)L$ on $I$ and at least $E_\alpha(A)$ elsewhere. Since all $e_{\alpha,R_j}$ are nonnegative, Fatou applies to the original finite energies. Tonelli gives the lattice baseline. Consequently
$$
E_g(C)\ge E_g(A)+c_{g,I}(S)L.
$$
Finiteness rules out $L=\infty$. Thus the same joint bound holds with $\delta_g/c_{g,I}(S)$ on **every** $g$-energy-realizing sequence. Neither a common minimizing sequence for individual Gaussians nor an integral of auxiliary functions is needed. Applying Fatou just to the individual energy gaps would produce a weaker statement with no common observation window.

The geometric and diffraction results transfer on these very same radii. Set $q_g=\delta_g/c_{g,I}(1)$. The restriction $s\le1$ of the real moment controls (i) pairs below $s=1-t$ by $q_g/t^2$ per particle and (ii) same-cell pairs with $s\le1/2$ by $4q_g$ per particle. These are the only energy inputs in [the thinning and cap estimates](local-order.md), [window propagation](windows.md), and [the smooth-test comparison](true-shells.md). All three proofs therefore apply with $q_g$ in place of $q$. On a fixed band around a positive true shell the Fourier part of the mixed moment gives the numerator in Eq. (9) of the true-shell note with $\delta_g/c_{g,I}(S)$; the geometric estimate gives its positive denominator. Each assertion uses finite lattice and configuration energies and a sufficiently small normalized excess for the local claims.

For $\lambda,\kappa>0$ and $t>0$ the relevant measures have densities
$$
\begin{aligned}
K_0(\sqrt t/\lambda)&=\int_0^\infty e^{-\pi\alpha t}
 \frac{e^{-1/(4\pi\lambda^2\alpha)}}{2\alpha}\,d\alpha,\\
\frac{e^{-\kappa\sqrt t}}{\sqrt t}&=\int_0^\infty e^{-\pi\alpha t}
 \alpha^{-1/2}e^{-\kappa^2/(4\pi\alpha)}\,d\alpha .
\end{aligned}
$$
The first is the Schläfli integral with a change of variable. The second follows by evaluating $\int_0^\infty y^{-1/2}e^{-ty-\kappa^2/(4y)}dy=\sqrt{\pi/t}\,e^{-\kappa\sqrt t}$ and setting $y=\pi\alpha$. Both have positive mass on $[1,2]$, both spatial kernels decay exponentially at infinity, and distinct lattice sites stay away from the singularity at zero. These are finite-energy screened pair models. The second is the three-dimensional screened $1/r$ interaction restricted to planar sites; the planar screened Green function is proportional to $K_0$. A statement about a measured scattering signal additionally requires the magnetic form factor, resolution, angular averaging, and a specified specimen. [NIST DLMF, Eq. 10.32.10](https://dlmf.nist.gov/10.32.E10) · [Vortex-lattice SANS analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC9533749/)

## 5. A quantitative reduction to a disk packing

Choose $0<u<1$ and join two distinct centers of $C_{R_j}$ when $s(x-y)<1-u$. On each such pair $d(s)=1-s>u$. Let $D_j$ be the number of unordered edges. Section 3, applied at $S=1$, gives $\limsup_j 2D_j/N_{R_j}\le\delta_\alpha/(c_\alpha(1)u^2)$. A vertex cover with at most $D_j$ vertices is obtained by choosing one endpoint of each edge. Delete it. The retained centers are separated by $a\sqrt{1-u}$. Attach a disk of radius $a\sqrt{1-u}/2$ at each one. In the enclosing disk enlarged by that radius, their occupied area fraction has lower limit at least
$$
\frac{\pi}{4b}(1-u)\left(1-\frac{\delta_\alpha}{2c_\alpha(1)u^2}\right).
$$
Here $\pi/(4b)$ is optimal planar disk packing density. With $u=(\delta_\alpha/c_\alpha(1))^{1/3}$ for sufficiently small positive deficit, the relative packing-density loss and the fraction of deleted points are both $O((\delta_\alpha/c_\alpha(1))^{1/3})$. Each finite window may have its own deletion. This is a direct reduction from a bounded soft potential, even though the original centers have no minimum separation.

The remaining geometric issue is quantitative. A center already known to have six neighbors at distances $a(1+O(u))$ in an $a(1-O(u))$-separated set has an approximately regular first shell. For a concrete version, take radii in $a[1-u,1+u]$ and pairwise separations at least $a(1-u)$. Project the neighbors radially to the radius-$a$ circle. Any two projections are separated by at least $a(1-3u)$. Consecutive angular gaps are therefore at least $\theta=2\arcsin((1-3u)/2)$ for $u<1/3$, and at most $2\pi-5\theta$. Since $\theta=\pi/3-O(u)$, after a rotation the six centers lie within $O(au)$ of the vertices of a regular hexagon. The truncated Voronoi cell argument in [local-order.md](local-order.md) establishes the missing six-neighbor count. The path and boundary estimates in [windows.md](windows.md) propagate orientations over a growing disk. For background on the untruncated Voronoi equality case see the source below. [Mazel, Stuhl and Suhov](https://arxiv.org/abs/2211.03255)

## 6. A periodic identity and a sharp solvable test

Let $C=\Lambda+\{p_1,\ldots,p_n\}$, with distinct centers modulo the period lattice and covolume $n$. Per-particle pair sums include all translates, omitting only $i=j$ with zero translation. They are the centered-disk limits for Gaussian potentials, by periodicity and absolute summability. The normalized diffraction atom at $w\in\Lambda^*$ has weight $a_w=|\sum_i e^{2\pi i w\cdot p_i}|^2/n^2$; $a_0=1$. If $U_f(C)$ is the per-particle sum of $k-f$ over these ordered pairs and $V_f(C)=\sum_{w\ne0}a_w\widehat f(w)$, Poisson summation gives
$$
E_k(C)=\widehat f(0)-f(0)+U_f(C)+V_f(C).
$$
For a sharp certificate $U_f(A)=V_f(A)=0$. For an admissible nonsharp certificate, subtract both lattice residuals before comparing with the excess over $A$. The accompanying experiment exercises this distinction.

At $\alpha=1$ there is also a sharp case with two equal slacks. The planar Gaussian is self-Fourier. Given any real radial sharp $f$, its complement $g=k_1-\widehat f$ is another sharp minorant: $k_1-g=\widehat f$, $\widehat g=k_1-f$, and $A^*$ and $A$ have the same radii. For $\bar f=(f+g)/2$, we have $H=\widehat{\bar f}=k_1-\bar f$. For every density-one Bravais lattice $L$, its dual $L^*$ is a rotation of $L$ through $\pi/2$, and each reciprocal atom has weight one. Radiality therefore gives
$$
U_{\bar f}(L)=\sum_{v\in L\setminus\{0\}}H(v)
=\sum_{w\in L^*\setminus\{0\}}H(w)=V_{\bar f}(L)=\tfrac12\,[E_1(L)-E_1(A)] .
$$
For the diagonal strain with $t=0.01$ the energy table gives each sharp slack as approximately $4.63987\times10^{-5}$. This number follows from the symmetry and the computed energy. It is not an independent evaluation of the interpolant. Non-Bravais motifs need not divide the excess equally.

## What changed during the first cycle

| Initial question | Evidence obtained | Revision made in the proposal |
|---|---|---|
| Must P and Q be estimated by fitting a grid? | The deleted-jet bounds and the cubic comparison already yield an explicit common envelope. The upstream finite checker passed. | Use the exact construction for the theorem. Reserve numerical optimization for improving constants on useful bands. |
| Can the forward peak be subtracted at finite radius? | Inversion leaves a signed baseline. The two-cutoff proof removes it after the thermodynamic lower limit. | State the result for fixed nonzero-frequency bands along energy-realizing radii. |
| Does mixing lose the observation subsequence? | Fatou applies to the nonnegative finite energies after selecting the shell observable's limsup. | Include the screened London and Yukawa corollary in the preliminary results. |
| Does near minimality force narrow lines everywhere? | Strain moves strong lines by order $\sqrt\delta$. A two-point basis creates a weak line at fixed $s=1/4$ with weight of order $\delta$. | Use a second moment and a tail-mass estimate. Require a mass lower bound before quoting a normalized width. |
| Can a triangular simulation cell detect intensity exactly at 40? | Its reciprocal squared radii are rational triangular norms. The inert-prime obstruction excludes all false integer nodes in that geometry. | Compare finite bands across cell sizes and include a noncommensurate control before interpreting missing intensity. |
| What can presently be said about local geometry? | Removing short-pair conflicts produces separated centers with a quantitative packing-density deficit. | The cap-area deficit controls missing neighbors; shared bonds then propagate local frames. The completed window theorem supplies the geometric input for fixed-band diffraction. |
