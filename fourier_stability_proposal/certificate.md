# A quantitative consequence of the atomic Fourier certificate

**Standing conditional status.** Assume the relevant claims of the unreviewed manuscripts ①/②/④. The specific input here is ① Thm. 1.2 and the source estimates in §§5–6. The deductions in this note are AI-assisted working proofs. See the [project dependency and review index](STATUS.md).

This note extracts a simultaneous lower bound for the two physical slacks in the September 26 atomic construction. The inputs are the interpolation and sign estimates proved in the source. The extra calculation is a comparison of Bernstein coefficients on the first right half-cell. All distances in the estimate are measured in the squared-radius coordinate. [Atomic preprint, §§3, 5–6](https://github.com/openai/math/blob/main/preprints/An-atomic-certificate-for-triangular-lattice-universal-optimality-September-26-2026/paper.pdf)

## Statement

Write $b=\sqrt{3}/2$, $h=17/50$, $s=b|x|^2$ in direct space and $s=b|\xi|^2$ in reciprocal space. Let $N$ be the set of **positive** integers whose residues modulo 36 belong to

$$I=\{0,1,3,4,7,9,12,13,16,19,21,25,27,28,31\},\qquad d(s)=\operatorname{dist}(s,N).$$

For $a\ge1$, define

$$z_a=\frac1{\pi(a/b-h)},\qquad
Q_1=\left(\frac{\pi}{18}\right)^2\prod_{i\in I\setminus\{1\}}\left(2\sin\frac{\pi(1-i)}{36}\right)^2,
\qquad D_a=Q_1 z_a e^{1/z_a}.$$

Here $Q_1=P''(1)/2$ for $P(s)=\prod_{i\in I}(2\sin(\pi(s-i)/36))^2$. Expanding its $i=1$ factor gives the displayed product. Numerically $Q_1\simeq0.3246792542$.

For finite $\alpha>0$ and $S\ge0$, set

$$
c_\alpha(S)=\frac{0.00024\,e^{-\pi h S}}{D_{\max(\alpha,1/\alpha)}}\begin{cases}1,&\alpha\ge1,\\ \alpha^{-1},&0<\alpha<1.\end{cases}
\tag{1}
$$

For the particular radial certificate $f_\alpha$ of the atomic construction and its Fourier complement for $\alpha<1$, the following holds for every $0\le s\le S$:

$$
(k_\alpha-f_\alpha)(x)\ \ge\ c_\alpha(S)d(s)^2,
\qquad \widehat f_\alpha(\xi)\ \ge\ c_\alpha(S)d(s)^2,
\tag{2}
$$

with $k_\alpha(x)=e^{-\pi\alpha|x|^2}$. In fact one can use $c_\alpha(s)$ pointwise. Both slacks are strictly positive off $N$, including at $s=0$. Every positive node is an exact zero of order two in $s$. This proves the positivity and nondegeneracy requested in Lemmas P and Q of the original idea for this certificate. The constants depend on the parameter and on the observation range.

## Proof of the common constant

First consider $\alpha\ge1$ and abbreviate $z=z_\alpha$, $D=D_\alpha$. In the source notation $G(s)=Q_1 z\exp((1-s)/z)$ and $J_i=e^{\pi hs}F_i$, with $\widehat F_1=F_2$. Equation (39) matches $J_1$ and $G$ to first order and sets $J_2=J'_2=0$ at every positive node. By §6.4 the two slacks, in their respective coordinates, are

$$\frac{e^{-\pi hs}}{D}(G-J_1),\qquad \frac{e^{-\pi hs}}{D}J_2.$$

It suffices to work with $G-J_1$ and $J_2$. For a nearest positive node $m$, put $v=s-m$. When $v\ne0$ their quotients by $v^2$ are the differences after deleting the common constant and linear terms, as in Eq. (40). At a tie either adjacent node gives the same $v^2$. Proposition 6.4 establishes the following lower bounds for these quotients, with the first right half-cell completed below. [Atomic preprint, proof of Proposition 6.4 and Lemma 6.5](https://github.com/openai/math/blob/main/preprints/An-atomic-certificate-for-triangular-lattice-universal-optimality-September-26-2026/paper.pdf)

| Range of $s$ | Real quotient | Fourier quotient | Source of the margin |
|---|---:|---:|---|
| $[0,1]$ | $0.032$ | $0.032$ | First left half-cell, $0.05-0.018$ |
| $[1,2]$ | $0.0027$ | $0.007$ | Cubic comparison below and $0.01-0.003$ |
| $[2,14.5]$ | $0.00024$ | $0.00024$ | The cells at $3,4,7,9,12,13$, with $0.0004-0.00016$ |
| $[14.5,23]$ | $0.0039891$ | $0.0039891$ | Sine barrier $0.018$ minus curvature error $0.0140109$ |
| $(23,\infty)$ | $0.00024037$ | $0.00024037$ | Sine barrier $0.000324$ minus curvature error $0.00008363$ |

**The exceptional cell.** At $m=1$, $v\in[0,1]$, write $Z=0.391$ and $t=z/Z\in(0,1]$. Lemmas 6.2–6.3 and the proof of Proposition 6.4 bound the real quotient below by $H(t)/B(t)$, where $B=v^2+4zv+6z^2>0$ and $H$ is the cubic numerator after the $0.003$ error allowance. Its first Bernstein coefficient is at least $0.017v$. Each of its other three coefficients is at least $0.0095$. These inequalities hold over the full Gaussian parameter polytope. The quadratic Bernstein coefficients of $B$ are $B_0=v^2$, $B_1=v^2+2Zv$, $B_2=v^2+4Zv+6Z^2<3.5$. Raising its degree to three gives

$$\left(B_0,\ \tfrac{B_0+2B_1}{3},\ \tfrac{2B_1+B_2}{3},\ B_2\right).$$

The first is at most $v$, and the other three are below $3.5$. Since $0.0027\cdot3.5=0.00945<0.0095$, every degree-three Bernstein coefficient of $H-0.0027B$ is nonnegative. The basis is nonnegative on the whole interval, giving $H/B\ge0.0027$. The division remains valid at $v=0$ for the physical $z>0$.

The smallest tabulated quotient is $0.00024$. Multiplying by the normalization and using $e^{-\pi hs}\ge e^{-\pi hS}$ proves (2). The exact jets extend the inequality at the nodes. Since the profiles are twice differentiable there and their second-order coefficient is bounded below by a positive number, each zero has order exactly two. The left half-cell uses $m=1$ even at the origin, so $d(0)=1$.

Finally, for $0<\alpha<1$, Lemma 2.1 gives

$$k_\alpha-f_\alpha=\alpha^{-1}\widehat f_{1/\alpha},\qquad \widehat f_\alpha=\alpha^{-1}(k_{1/\alpha}-f_{1/\alpha}).$$

This exchanges the two estimates at $1/\alpha$ and supplies the factor in (1). The zero Gaussian parameter corresponds to the constant kernel and is outside this statement. [Atomic preprint, Lemma 2.1](https://github.com/openai/math/blob/main/preprints/An-atomic-certificate-for-triangular-lattice-universal-optimality-September-26-2026/paper.pdf)

## What the bound resolves

On $0\le s\le S$, a mass $M$ carried at distance at least $t>0$ from $N$ costs at least $c_\alpha(S)t^2 M$ in the corresponding slack. When applied to the Fourier term, the unit forward contribution must first be reserved as in the disk-density lemma. A fixed annulus with inner radius $r_0>0$ permits a cutoff of radius $\eta<r_0$ and then $\eta\downarrow0$. The band constant can be numerically small. At $\alpha=1$, (1) gives approximately $2.04\times10^{-6}$ at $S=4$, $3.97\times10^{-10}$ at $S=12$ and $4.07\times10^{-23}$ at $S=40$. These are rounded illustrations of the analytic formula, rather than optimized constants.

The true shell set is $\{j^2+j\ell+\ell^2:j,\ell\in\mathbb Z\}\setminus\{0\}$. The nodes below 40 are $1,3,4,7,9,12,13,16,19,21,25,27,28,31,36,37,39$. Each is represented. At 40 the distinction matters. If the quadratic form is even, reduction modulo 2 forces both arguments to be even. Dividing a hypothetical representation of 40 by four gives a representation of 10 and forces both reduced arguments to be even again, which would make 40 divisible by 16. Both slacks nevertheless vanish there. The September 23 companion prescribes both jets at positive residues $0,1,3,4,7,9$ modulo 12. Every atomic node satisfies this condition, including 40. Varying the Gaussian parameter in the atomic construction, or combining these two constructions, therefore leaves the false shell at 40. Excluding its occupancy requires another argument. [Companion preprint, §§2.1–2.2, Theorem 2.1](https://github.com/openai/math/blob/main/preprints/Universal-optimality-of-the-triangular-lattice-September-23-2026/paper.pdf)

## Verification boundary

The original TeX and its supplied integer-interval checker were inspected. Running `python -I -B verification/check_certificate.py` from the atomic paper directory returned exit code 0. The checker SHA-256 is `5689152e970b652a8e40c3c120eda3b45320c8745968a5cb416fa9b9dbdc5385`. It tests the finite input estimates used by the preprint, including its Bernstein inequalities. The passage from those finite tests to the exact interpolant uses the analytic corrections in §§5–6. The coefficient comparison above and the conversion to physical slacks are derived here. [Checker and verification instructions](https://github.com/openai/math/tree/main/preprints/An-atomic-certificate-for-triangular-lattice-universal-optimality-September-26-2026/verification)
