# Six nearest neighbors at low excess energy

**Standing conditional status.** Assume the relevant claims of the unreviewed manuscripts ①/②/④. The specific input here is the short-pair inequality proved from ①. The deductions in this note are AI-assisted working proofs. See the [project dependency and review index](README.md).

Fix a Gaussian parameter $\alpha>0$. Let $a=(\sqrt3/2)^{-1/2}$ be the nearest-neighbor distance of the density-one triangular lattice. Let $C$ be locally finite with centered disk density one, and choose radii $R_j\to\infty$ on which the lower energy is attained. Write $C_j=C\cap B_{R_j}$, $N_j=\#C_j$, $\delta=E_\alpha(C)-E_\alpha(A)$, and $q=\delta/c_\alpha(1)$. The positive constant $c_\alpha(1)$ is defined in the [certificate estimate](certificate.md). We use only its real-space bound below the first node and the [limiting slack inequality](derivations.md).

## The one-shell theorem

For sufficiently small $q>0$, put $t=q^{1/3}$, $\eta=q^{1/6}$, and $d=a\sqrt{1-t}$. There is an absolute $K$ such that

$$\limsup_{j\to\infty}\frac{\#\{x\in C_j:\ x\text{ fails the following test}\}}{N_j}\le Kq^{1/6}.$$

The test requires exactly six other points of $C$ within distance $d(1+\eta)$ of $x$. For some angle $\theta_x$, their displacement vectors can be labeled $v_0,\ldots,v_5$ so that

$$
d\le |v_k|\le d(1+\eta),\qquad
\max_k\left|v_k-a\,e(\theta_x+k\pi/3)\right|\le K a q^{1/6},
\qquad e(\theta)=(\cos\theta,\sin\theta).
$$

Thus the test concerns the six nearest neighbors of an original point, with its own local orientation. The order of limits is to fix $q$ first, take the limsup along the chosen radii, and only then consider $q\downarrow0$. The theorem gives one layer of neighbors. Alignment on a growing window requires a separate argument.

### 1. Removing short pairs

Use the graph on $C_j$ with an edge for each unordered pair at distance $<d$. On these pairs $s=b|x-y|^2<1-t$, where $b=\sqrt3/2$. The real slack is at least $c_\alpha(1)t^2$ per ordered pair. If there are $e_j$ edges, the [slack estimate](derivations.md) gives $\limsup_j 2e_j/N_j\le q/t^2$. Choose one endpoint of each edge and delete the union of the chosen endpoints. This gives a $d$-separated set $Y_j\subset C_j$ with

$$
\limsup_j\frac{N_j-\#Y_j}{N_j}\le\frac{q}{2t^2}=\tfrac12 q^{1/3}.
$$

The subset can depend on $j$. Dilate by $2/d$ to obtain centers of separation at least $2$ in $B_L$, with $L=2R_j/d$. Write $M=\#Y_j$. Relative to the triangular array of separation $2$, their nominal density in this disk is $2\sqrt3\,M/(\pi L^2)$. Since $2\sqrt3\,d^2/4=1-t$ and $N_j/(\pi R_j^2)\to1$, its liminf is at least $(1-t)(1-q/(2t^2))$.

### 2. A quantitative finite packing estimate

Take any nonempty finite set of $M$ points separated by at least $2$ in $B_L$. Around each center $z$ intersect its Voronoi cell with $B_r(z)$, where $r=2/\sqrt3$. These truncated cells have disjoint interiors and all lie in $B_{L+r}$. The truncation and cap geometry below are those of Hales's proof of Thue's theorem. We keep the unused area to count centers missing near neighbors. [Hales, *Dense Sphere Packings*, §1.5, pp. 14–15](https://culturemath.ens.fr/sites/default/files/hales.pdf)

For a second center at distance $\ell<2r$ from $z$, its bisector cuts a cap off $B_r(z)$ with half-angle $u=\arccos(\ell/(2r))\le A=\pi/6$. Its area is $F(u)=r^2(u-\tfrac12\sin(2u))$. The cap interiors are pairwise disjoint, and so are their open arcs on the circle. Closed caps may share an endpoint in an equilateral triple. Indeed, three centers $z_i$ of separation at least $2$ cannot simultaneously lie within radius $r$ of a point $w$ with even one distance strictly less than $r$. With $\bar z=(z_1+z_2+z_3)/3$,

$$
12\le\sum_{i<k}|z_i-z_k|^2
=3\sum_i|z_i-w|^2-9|\bar z-w|^2\le9r^2=12.
$$

An interior cap overlap violates this equality, as does a shared point of two open arcs (its distances to the two cutting centers would both be $<r$). Thus $\sum u\le\pi$. Set $G(u)=F(u)/u$ for $u>0$, $G(0)=0$, and $k=G(A)$. The function $G$ is strictly increasing on $[0,A]$, with $G'(A)>0$, since $\sin v/v$ decreases with strictly negative derivative on $(0,\pi)$. From $\pi r^2-6F(A)=2\sqrt3$ the excess of the truncated cell area above the hexagonal value is exactly

$$
k(\pi-\textstyle\sum u)+\sum u[k-G(u)]\ge0.
$$

Call a center deficient if at most five other centers have distance $\le2(1+\eta)$. Take $0<\eta\le\eta_0=1/100$ so $1+\eta<r$. The sum of $u$ for these near centers is at most $5\pi/6$. All farther cap-producing centers have $u\le A_\eta=\arccos((1+\eta)/r)$. Combining the uncovered angle with these farther caps shows that a deficient center has area excess at least

$$
D(\eta)=\frac{\pi}{6}\,[G(A)-G(A_\eta)]\ge c_0\eta .
$$

Here $c_0>0$ is absolute. The ratio $D(\eta)/\eta$ has a positive limit at zero since $G'(A)>0$ and $A'_\eta|_{\eta=0}<0$, and is positive and continuous up to $\eta_0$. Summing over the disjoint truncated cells gives the finite estimate

$$
\frac{\#\{\text{deficient centers}\}}{M}
\le\frac{\pi(L+r)^2/M-2\sqrt3}{D(\eta)}. \tag{1}
$$

Nondeficient centers have exactly six near neighbors. For two such vectors $p_i=2(1+h_i)e_i$, with $0\le h_i\le\eta$ and unit directions $e_i$, separation gives $|e_1-e_2|\ge1-2\eta$. Their angular separation is at least $m(\eta)=2\arcsin((1-2\eta)/2)>2\pi/7$. Seven directions would violate the total angle $2\pi$. With six directions each successive angular gap lies in $[m(\eta),2\pi-5m(\eta)]$, and $m(\eta)=\pi/3+O(\eta)$. Taking the first direction as the reference, all six directions are within $O(\eta)$ of the angles of a regular contact hexagon.

### 3. Returning to the original configuration

For the dilated $Y_j$, (1) and the density estimate bound the limsup of the deficient fraction by $O((t+q/t^2)/\eta)$. The finite-disk correction $(1+r/L)^2$ tends to one for fixed $q$. Returning to original units, the six distances lie in $[d,d(1+\eta)]$, and $|d-a|\le at$. The vector error relative to a triangular contact hexagon of radius $a$ is $O(a(t+\eta))$.

To recover statements about $C$, exclude the deleted points themselves and every retained center within $d(1+\eta)$ of a deleted point. One deletion affects at most $(3+2\eta)^2$ retained centers, since the disjoint disks of radius $d/2$ about those centers lie in a disk of radius $d(3/2+\eta)$ about the deleted point. Also exclude retained centers within $d(1+\eta)$ of $\partial B_{R_j}$, so the original test can see no point outside $C_j$. The same disjoint disks fit inside an annulus of width $O(d)$ and area $O(R_jd+d^2)$, so this boundary contribution is $o(N_j)$ for fixed $d$. Every remaining nondeficient center passes the test in the full configuration $C$. Substitution of $t=q^{1/3}$ and $\eta=q^{1/6}$ proves the claim. The exponent comes from balancing the two elementary losses and carries no claim of optimality.

For zero excess, the same proof gives concentration for every fixed positive positional tolerance. Indeed one may use arbitrarily small $q>0$ as an upper bound on $\delta/c_\alpha(1)$ and test against a fixed larger tolerance. It does not assert exact contacts at individual points. None of the estimates requires a common crystal orientation or prescribes diffraction peak heights.
