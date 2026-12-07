# What local triangular order implies for powder diffraction

**Standing conditional status.** Assume the relevant claims of the unreviewed manuscripts ①/②/④. The specific input here is the conditional short-pair, window and Fourier estimates from ①. The deductions in this note are AI-assisted working proofs. See the [project dependency and review index](README.md).

Let $A$ be the density-one triangular lattice with nearest-neighbor spacing $a$, set $b=\sqrt3/2$, and put $q=\delta_\alpha/c_\alpha(1)$. Use the centered windows $C_j=C\cap B_{R_j}$ realizing the lower Gaussian energy and let $N_j=\#C_j$. The [growing-window estimate](windows.md) gives a radius $L\asymp q^{-1/24}$, a matching error $e=O(q^{1/12})$ in physical length units, and an exceptional fraction with limsup $\beta=O(q^{1/12})$. We need only the matching on a smaller ball of radius $L/2$. All constants below refer to a fixed lattice normalization.

**Radial test theorem.** For each fixed real radial Schwartz function $\phi$ on the frequency plane, and all sufficiently small $q>0$,

$$
\limsup_{j\to\infty}
\left|\int\phi(\xi)\,\sigma_j(d\xi)-\sum_{w\in A^*}\phi(w)\right|
\ \le\ C_\phi q^{1/12}. \tag{1}
$$

Here $\sigma_j=N_j^{-1}|\sum_{x\in C_j}e^{2\pi i x\cdot\xi}|^2\,d\xi$. The sum counts every reciprocal vector, including zero. The theorem compares fixed-resolution radial observables. The local crystal axes may vary from center to center.

## Pair counts in translated boxes

Partition the plane into half-open squares $Q_i=h(i+[0,1)^2)$, $i\in\mathbb Z^2$, taking $h>0$ so small that $2bh^2\le1/2$. Let $n_i=\#(C_j\cap Q_i)$. Every distinct ordered pair in the same square has $s\le1/2$, so its real slack is at least $c_\alpha(1)/4$. The [real-space estimate](derivations.md) implies

$$
D_j=N_j^{-1}\sum_i n_i(n_i-1),\qquad \limsup_jD_j\le4q. \tag{2}
$$

For a subset $B_j\subset C_j$ that may depend on the window, put $b_i=\#(B_j\cap Q_i)$ and $p_j=\#B_j/N_j$. For every $k\in\mathbb Z^2$,

$$
\frac1{N_j}\sum_i b_i n_{i+k}
\le p_j+\sqrt{(p_j+D_j)D_j}. \tag{3}
$$

Indeed $\sum b_i^2\le N_j(p_j+D_j)$ and $\sum(n_i-1)_+^2\le N_jD_j$. Apply Cauchy–Schwarz after bounding $n_{i+k}\le1+(n_{i+k}-1)_+$. For $y-x\in Q_k$ and $x\in Q_i$, the index of the square containing $y$ lies in $i+k+\{0,1\}^2$. Consequently (3), multiplied by four, bounds the pair mass with first endpoint in $B_j$ in each displacement square $Q_k$, uniformly in $k$. The contribution of all such pairs against a Schwartz kernel $H$ in absolute value is at most

$$
4\left(\sum_k\sup_{v\in Q_k}|H(v)|\right)
       \left(p_j+\sqrt{(p_j+D_j)D_j}\right). \tag{4}
$$

The same bound holds for a restricted second endpoint, by replacing $H(v)$ with $H(-v)$. Taking $B_j=C_j$ gives a uniform bound per displacement square for all pairs along the selected windows. This controls long pairs without any global minimum distance assumption. For $q\le1$, the right-hand factor in (4) has limsup $O(\limsup_j p_j+q)$, using $2\sqrt{p_jD_j}\le p_j+D_j$.

## From a matched window to a Fourier test

Use $\widehat\phi(v)=\int e^{-2\pi i v\cdot\xi}\phi(\xi)\,d\xi$. Expansion of the finite squared modulus gives

$$
\int\phi\,d\sigma_j=\frac1{N_j}\sum_{x,y\in C_j}H(y-x),\qquad H=\widehat\phi. \tag{5}
$$

The diagonal $x=y$ is included. The real even function $H$ is radial and Schwartz. With the same convention Poisson summation at covolume one gives $\sum_{v\in A}H(v)=\sum_{w\in A^*}\phi(w)$, since $\widehat H(w)=\phi(-w)=\phi(w)$.

Write $Y_j$ for the thinned, $d$-separated sets in the [local proof](local-order.md), with $d=a\sqrt{1-q^{1/3}}\ge a/2$. The deleted fraction has limsup $O(q^{1/3})$. Discard all terms in (5) incident to deleted points, then all terms with an exceptional window root $x\in Y_j$. Equation (4), twice for the deletions and once for the exceptional roots, bounds the resulting total error by $O_H(q+\beta+q^{1/3})$ in limsup. The remaining sum uses good roots $x$ and all second endpoints $y\in Y_j$, retaining the normalization $N_j$.

For a good root, the point set $Y_j-x$ and a rotation $U_xA$ admit a one-to-one matching of their inner patches with positional error at most $e$. Indeed, §§1–3 of the [window proof](windows.md) exclude boundary roots and roots within $12L$ of a deleted point, and give a bijection on the full disk $B_L$. Restrict it to lattice vectors of length at most $L/2$. Their partners account for every actual point within $L/2-e$. Because $d\ge a/2$, both sets are separated uniformly. The number of points in any disk of radius $u\ge1$ about its center is at most $C(1+u)^2$. This gives for either set and any $M>2$

$$
\sum_{|v|\ge L/2-e}|H(v)|\le C_{H,M}L^{2-M}, \tag{6}
$$

by summing on dyadic annuli. On matched pairs the individual difference is bounded by $e\sup_{|z-v|\le e}|\nabla H(z)|$ with $v\in U_xA$. The sum of these suprema over $v$ is bounded independently of the rotation and of $L$ because $e\le1$ for small $q$ and $\nabla H$ is rapidly decreasing. Taking $M=4$ in (6) yields, uniformly over the good roots,

$$
\left|\sum_{y\in Y_j}H(y-x)-\sum_{v\in A}H(v)\right|
\le C_H(e+L^{-2}).
$$

Radiality makes the lattice sum independent of $U_x$. The number of good roots divided by $N_j$ differs from one by at most the exceptional and deleted fractions. Combining this with (4)–(6) proves (1) since $L^{-2}=O(q^{1/12})$. First take $j\to\infty$ with $q$ and $\phi$ fixed. At zero excess one may apply arbitrarily small positive upper bounds in place of $q$ and then send them to zero.

## Fixed bands around spurious and genuine shells

Write $\mathcal L=\{m^2+mn+n^2:m,n\in\mathbb Z\}$, including zero. If a compact interval $J\subset(0,\infty)$ avoids $\mathcal L$, take a nonnegative smooth radial cutoff $\phi(\xi)=\chi(b|\xi|^2)$ equal to one on $J$ and supported away from $\mathcal L$. Positivity and (1) give

$$
\limsup_j\sigma_j\{\xi:b|\xi|^2\in J\}\le C_J q^{1/12}. \tag{7}
$$

For example $J=[39.75,40.25]$ works. Although $40$ is an exact zero of both LP slacks, its reciprocal-space mass on this fixed band tends to zero with energy excess. This bound allows positive intensity at a false shell for positive excess.

There is also a positive-weight statement for genuine shells. Fix $m\in\mathcal L$ and a bounded interval $J$ with $m$ in its interior and $\overline J\cap\mathcal L=\{m\}$. Choose nonnegative smooth windows below and above its indicator, both equal to one at $m$ and vanishing on the other lattice shells (for $m=0$ use windows on the half-line and an interval containing zero). Then

$$
\limsup_j\left|\sigma_j\{\xi:b|\xi|^2\in J\}
-\#\{w\in A^*:b|w|^2=m\}\right|\le C_J q^{1/12}. \tag{8}
$$

The constants depend on the fixed windows. As a window narrows, the real-space kernels spread out and their constants can grow. Neither a line shape nor an angular intensity distribution follows from (7)–(8). The exponent records these local-to-global estimates and is not asserted to be sharp.

## A normalized width at a genuine shell

Let $m>0$ be a genuine shell, $h_m=\#\{w\in A^*:b|w|^2=m\}$, and $s=b|\xi|^2$. Fix a bounded interval $J$ with $m$ in its interior and $\inf J>0$. Require that throughout $\overline J$ the nearest positive **interpolation** node can be chosen to be $m$. This uses the Voronoi cell of $m$ in the full node set $\mathcal N$, including its spurious nodes. Put $S=\sup J$, $D_J=\{\xi:s\in J\}$ and $M_j=\sigma_j(D_J)$. Equation (8) gives $\liminf_j M_j\ge h_m-C_Jq^{1/12}>0$ for all sufficiently small $q$. The [joint moment estimate](derivations.md) with observation radius $\sqrt{\inf J/b}>0$ gives

$$
\limsup_j\int_{D_J}|s-m|^2\,d\sigma_j\le\frac{\delta_\alpha}{c_\alpha(S)},
$$

since $|s-m|=\operatorname{dist}(s,\mathcal N)$ throughout this band. Dividing by its measured total intensity yields the angularly integrated root-mean-square deviation about the specified shell:

$$
\limsup_j
\left(\frac{\int_{D_J}|s-m|^2\,d\sigma_j}{M_j}\right)^{1/2}
\le
\left(\frac{\delta_\alpha}
{c_\alpha(S)\,[h_m-C_Jq^{1/12}]}\right)^{1/2}. \tag{9}
$$

This is $O_{\alpha,J}(\sqrt{\delta_\alpha})$ for a fixed shell and fixed band. For the ordinary frequency radius, the same bound applies multiplied by
$1/[\sqrt b\,(\sqrt{\inf J}+\sqrt m)]$, since
$\bigl||\xi|-\sqrt{m/b}\bigr|=|s-m|/[\sqrt b(\sqrt s+\sqrt m)]$.
The width is measured relative to the lattice shell center and includes all angular directions. It requires neither fitting a peak shape nor finding its half maximum. The observation-window limit precedes the small-excess limit.

## Angular diffraction at fixed resolution

Let $G_j$ be the good roots chosen in the [window proof](windows.md). For each $x\in G_j$ choose once a rotation $U_x$ furnished there. Take one fixed rotation $U_0$, for example the identity, for every other root. The empirical orientation measure on $\mathrm{SO}(2)$ is

$$
\lambda_j=\frac1{N_j}\left(\sum_{x\in G_j}\delta_{U_x}
                 +(N_j-\#G_j)\delta_{U_0}\right).
$$

This probability measure depends on the window, the admissible upper bound $q$, and the choice of matches. It can be fixed before selecting any frequency test. Representatives differing by a sixty-degree rotation produce identical lattice sums.

For every fixed Schwartz function $\phi:\mathbb R^2\to\mathbb C$, including nonradial tests, one has

$$
\limsup_j\left|
\int\phi(\xi)\,\sigma_j(d\xi)
-\int_{\mathrm{SO}(2)}
      \left(\sum_{w\in A^*}\phi(Uw)\right)\lambda_j(dU)
\right|\le C_\phi q^{1/12}. \tag{10}
$$

The complex pairing here is linear in $\phi$. Formula (5) remains exact with $H=\widehat\phi$ because the factor $e^{2\pi i(x-y)\cdot\xi}$ integrates to $H(y-x)$. Bounds (4) and (6), and the gradient estimate for matched points, use absolute values and are uniform in the rotations. For a good root keep its orientation in the comparison sum. Since $(U_x A)^*=U_x A^*$, Poisson summation gives

$$
\sum_{v\in A}H(U_xv)=
\sum_{w\in A^*}\widehat H(U_xw)=
\sum_{w\in A^*}\phi(-U_xw)=
\sum_{w\in A^*}\phi(U_xw).
$$

The last equality uses inversion symmetry of the full reciprocal lattice. There is no complex conjugation of the test. The lattice sums are uniformly bounded by a Schwartz seminorm of $\phi$, so filling the exceptional mass with $U_0$ costs $O_\phi(\beta)$ in limsup. This proves (10) for the same $\lambda_j$ for every fixed test; its error constant can depend on the test. A common distribution of local orientations therefore constrains the angular patterns at all reciprocal shells. The estimate allows that distribution to vary with $j$ and does not prescribe a uniform angular distribution or control resolution that improves with $j$.
