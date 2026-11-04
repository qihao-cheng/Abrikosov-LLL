# A linear false-band bound for Bravais phases

**Standing conditional status.** Assume the relevant claims of the unreviewed manuscripts ①/②/④. The specific input here is the fixed-density Gaussian comparison of ① (Montgomery suffices for the Bravais-only gap). The deductions in this note are AI-assisted working proofs. See the [project dependency and review index](STATUS.md).

**Question.** For a fixed compact band $J\subset(0,\infty)$ in the coordinate $s=b|\xi|^2$ containing no true triangular shell, is its diffraction mass at most $K_{\alpha,J}\delta_\alpha$? This note gives a working proof for unimodular Bravais lattices and finite mixtures realized by macroscopic angular sectors. The constant is uniform over their shapes, orientations, translations and phase fractions. The argument applies when $J$ contains false interpolation nodes. Fix $\alpha>0$ throughout.

## A gap for lattices that put a reciprocal vector in the band

Write $\Delta(L)=E_\alpha(L)-E_\alpha(A)$ and $m_J(L)=\#\{w\in L^*:b|w|^2\in J\}$. For unit covolume, the periodic diffraction atom at each $w$ has weight one. There is $d_{\alpha,J}>0$ such that $m_J(L)>0$ implies $\Delta(L)\ge d_{\alpha,J}$ (the claim is vacuous if no lattice hits $J$).

Suppose to the contrary that $\Delta(L_n)\to0$ while $m_J(L_n)>0$. The shortest-vector lengths $\ell_n$ stay bounded away from zero. Otherwise the Gaussian energy from the multiples $\pm k v_n$, $1\le k\le \lfloor1/\ell_n\rfloor$, would be at least $2e^{-\pi\alpha}\lfloor1/\ell_n\rfloor$. Also $\ell_n\le2/\sqrt{\pi}$ because density-one disjoint disks of radius $\ell_n/2$ have area fraction at most one. Use a shortest primitive vector as first basis vector. Choose a second basis vector with perpendicular component $1/\ell_n$ and parallel component of absolute value at most $\ell_n/2$ by subtracting integer multiples of the first. The resulting basis matrices $B_n$ are bounded and can be chosen of determinant one, so a subsequence tends to an invertible $B$. The Gaussian series converges uniformly on this compact family since $|B_n j|\ge c|j|$. Thus $B\mathbb Z^2$ is a minimizer. By Montgomery's strict theta minimum it is congruent to $A$. [Montgomery, *Minimal theta functions*, Theorem 1](https://doi.org/10.1017/S0017089500007047)

Choose $w_n=B_n^{-\top}j_n$ hitting $J$. Its norm is bounded, and $j_n=B_n^\top w_n$ is a bounded sequence of integer vectors. Pass to a constant nonzero $j$. Then $B^{-\top}j$ lies in the same closed band, contradicting the choice of $J$. This proves the gap without estimating its size.

## A uniform linear bound

The planar Gaussian and Poisson summation give
$$
\sum_{w\in L^*} e^{-\pi |w|^2/\alpha}=\alpha(1+E_\alpha(L)).
$$
For $m_J(L)>0$, every vector counted on the left has Gaussian weight at least $\exp(-\pi\sup J/(b\alpha))$. Hence
$$
m_J(L)\le\underbrace{\alpha e^{\pi\sup J/(b\alpha)}
\left(1+\frac{1+E_\alpha(A)}{d_{\alpha,J}}\right)}_{K_{\alpha,J}}\Delta(L).
$$
The inequality is immediate if $m_J(L)=0$. In particular a single Bravais phase with $\Delta(L)<d_{\alpha,J}$ puts no peak in $J$. The bound concerns fixed bands. Its constant can deteriorate as $J$ approaches a true shell or as $\alpha$ varies.

## Why sectors preserve the bound

Partition the plane into finitely many angular sectors, place one translated or rotated density-one Bravais lattice $L_i$ in each, and denote its area fraction by $p_i$. At each fixed displacement cutoff the points within that distance of an interface or the observation boundary number $O(R)$, and the remaining roots see only their own phase. The finite union of lattices has a uniform count in translated unit disks, so Schwartz tails can be removed after this limit. Consequently both the averaged pair energy and the limiting diffraction measure are convex combinations of their pure-phase counterparts; see the [sector calculation](experiments/false-shell-example.md). In particular
$$
\sigma\{b|\xi|^2\in J\}=\sum_i p_i m_J(L_i)
\le K_{\alpha,J}\sum_i p_i\Delta(L_i)=K_{\alpha,J}\delta_\alpha.
$$
For a closed band the finite-window limsup is bounded by this limiting mass by vague convergence and compactness. Equality of finite-window limits for an indicator follows when the limiting measure assigns its boundary zero mass. The $s=40$ sector construction attains mass $2p$ at deficit $p\Delta(L)$ for a sufficiently narrow fixed band, so the linear order is attained in this class.

**Remaining gap.** A general locally finite configuration need not have finitely many homogeneous Bravais phases or a diffraction measure given by their exact mixture. Multi-point motifs can produce satellites without a change of lattice shape. The compactness argument gives no linear bound on that contribution. The research question is the same estimate for all density-one configurations along energy-realizing radii, starting with $J=[39.75,40.25]$.
