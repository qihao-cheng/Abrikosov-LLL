# Triangular order in growing windows

**Standing conditional status.** Assume the relevant claims of the unreviewed manuscripts ①/②/④. The specific input here is the short-pair inequality from ① and the conditional six-neighbor proof. The deductions in this note are AI-assisted working proofs. See the [project dependency and review index](STATUS.md).

The first-shell theorem in [local-order.md](local-order.md) gives six near neighbors around most centers. Here we show that these local hexagons agree in orientation over an increasing range. The rotation can depend on the center and on the observation disk.

## Theorem

Let $b=\sqrt3/2$, $a=b^{-1/2}$ and let $A$ be the triangular lattice of density one and nearest-neighbor distance $a$. Fix $\alpha>0$ and a locally finite planar set $C$ of centered disk density one. Write $C_j=C\cap B_{T_j}(0)$, $N_j=\#C_j$, where $T_j\to\infty$ is **any** sequence on which the ordered-pair Gaussian energy per particle tends to its lower limit $E_\alpha(C)$. Put $\delta=E_\alpha(C)-E_\alpha(A)$, and let $c_\alpha(1)>0$ be the constant in [certificate.md](certificate.md).

There exist absolute constants $q_0>0$ and $K<\infty$ with the following property. Choose any $q$ with $0\le\delta/c_\alpha(1)\le q<q_0$ and $q>0$. Set

$$n=\lfloor q^{-1/12}\rfloor,\qquad R=a\sqrt{n+1/2}.$$

For all but an asymptotic fraction at most $Kq^{1/12}$ of the roots $x\in C_j$, there exists a rotation $U_x$ for which

$$
d_H\!\left(C\cap B_R(x),\; x+U_x(A\cap B_R(0))\right)\le K a q^{1/12}. \tag{1}
$$

Here $d_H$ is the ordinary Euclidean Hausdorff distance between two finite nonempty sets. “Asymptotic fraction at most” means that the limsup, as $j\to\infty$, of the fraction failing (1) is bounded by $Kq^{1/12}$. The same $q$ and $R\asymp a q^{-1/24}$ are used throughout that limit. For $\delta>0$ one may take $q=\delta/c_\alpha(1)$. The chosen squared radius lies halfway between integers, a condition used when both point sets are cut by precisely the same disk.

## 1. Neighborhoods without exceptional sites

Set $t=q^{1/3}$, $\eta=q^{1/6}$ and $d=a\sqrt{1-t}$. Sections 1–2 of [the first-shell proof](local-order.md) produce subsets $Y_j\subset C_j$ of separation at least $d$. Write $Z_j=C_j\setminus Y_j$. Let $F_j\subset Y_j$ consist of centers that lack six retained neighbors at distances in $[d,d(1+\eta)]$. The deletion and truncated-cell estimates there give

$$
\limsup_j\frac{\#Z_j}{N_j}\le t/2,\qquad
\limsup_j\frac{\#F_j}{N_j}\le K_1\eta . \tag{2}
$$

They also hold when $q$ is an upper bound on the normalized excess, since the pair-count estimate uses only that upper bound. For sufficiently small $q_0$, no retained center has seven neighbors in this range. Every $y\in Y_j\setminus F_j$ therefore has a six-neighbor star with the following property: for an angle $\theta_y$ defined modulo $\pi/3$, its six displacement directions lie, one each, within $K_2\eta$ of the angles $\theta_y+k\pi/3$. This follows from minimum separation and from the angular gap bound in the first-shell proof. All six lengths differ from $a$ by at most $K_2 a(t+\eta)$.

Keep only retained roots $x$ at distance greater than $12R$ from both $F_j\cup Z_j$ and the boundary of $B_{T_j}$. For any exceptional site $w$, the number of retained roots in $B_{12R}(w)$ is at most $(1+24R/d)^2$, by packing disjoint disks of radius $d/2$. This count applies even when discarded sites cluster. At fixed $q$, the original points in the boundary annulus, including its inner circle, number at most $N_j-\#(C\cap B_{T_j-12R-a})=o(N_j)$ by centered disk density. Thus (2) bounds the limsup fraction of excluded roots by

$$
t/2+(1+24R/d)^2(t/2+K_1\eta)=O(q^{1/12}). \tag{3}
$$

On the resulting root ball $B_{12R}(x)$, every original site belongs to $Y_j$ and every retained site has its six-neighbor star.

## 2. Following lattice paths

For two retained sites $y,y'$ in this root ball joined by a star edge, their bond length lies in $[d,d(1+\eta)]$. The reverse bond belongs to the star at $y'$ because its six neighbors exhaust this distance range. Since opposite directions represent the same angle modulo $\pi/3$, the distance between $\theta_y$ and $\theta_{y'}$ in $\mathbb R/(\pi/3)\mathbb Z$ is at most $2K_2\eta$. This comparison controls gradual changes in orientation along any path.

Choose a rotation $U$ taking a nearest lattice direction to $\theta_x$, and start all paths at $x$. Every $w\in A$ is the sum of $m$ and $n'$ integer steps in two basis directions separated by $\pi/3$. There is a path to $w$ of $l=|m|+|n'|\le 2|w|/a$ nearest-neighbor steps, since $m^2+mn'+n'^2\ge (|m|+|n'|)^2/4$. Use target step directions rotated by $U$.

For every $w$ with $|w|\le R+a/\sqrt3+a$, construct an actual path as follows. At each site choose the star direction closest to the next prescribed direction in the root frame. Up to step $i$, the actual path has length at most $2ai$, since each edge is shorter than $2a$. Consequently every site visited lies within $2al\le4|w|<12R$ of $x$ for $q_0$ small, so each choice is available. After $i$ edges the local frame differs from the root frame by at most $2K_2 i\eta$ modulo $\pi/3$. The next chosen direction thus differs from its prescribed direction by at most $(2i+1)K_2\eta$ as an angle on the full circle: all six directions in the local frame occur. As the unit-vector distance is at most the angular distance, comparing step lengths and directions and summing gives a retained endpoint $y_w$ with

$$
 |y_w-(x+Uw)|\le K_3a\,[l(t+\eta)+l^2\eta]
 \le E:=K_4a(1+R/a)^2(t+\eta)\le K_5a q^{1/12}. \tag{4}
$$

Only one path per target is needed. For small $q_0$, two constructions for the same target yield the same endpoint by $d$-separation and $2E<d$. Endpoints for distinct ideal sites are distinct because their ideal separation is at least $a>2E$.

## 3. Covering the actual points and cutting at the boundary

Every squared-radius coordinate $b|w|^2$ of $A$ is an integer. Since $bR^2=n+1/2$, for every target used in (4),

$$
 \big|\,|w|-R\,\big|
 =\frac{|b|w|^2-bR^2|}{b(|w|+R)}
 \ge\frac{a^2}{2(2R+a/\sqrt3+a)}. \tag{5}
$$

This margin is of order $a q^{1/24}$. By decreasing the absolute $q_0$ we can ensure it exceeds $E$. Thus every ideal site inside the closed disk has an actual endpoint inside the same disk by (4).

Conversely, take any $p\in C\cap B_R(x)$. It is retained. The triangular lattice with spacing $a$ has covering radius $a/\sqrt3$, as seen from the circumcenters of its equilateral triangles. Some $w\in A$ therefore satisfies $|p-(x+Uw)|\le a/\sqrt3$, so $|w|\le R+a/\sqrt3$ and (4) is available. Now $|p-y_w|\le a/\sqrt3+E<d$ for sufficiently small $q_0$. Separation forces $p=y_w$. Equation (5) then forces $|w|<R$, because an exterior target could not have its endpoint in the disk. Both directed Hausdorff inequalities in (1) follow from (4). Together with (3) this proves the theorem.

## Zero excess

When $\delta=0$, every $0<q<q_0$ is an admissible upper bound. In particular, for any fixed radius $r>0$ with $r\notin\{|w|:w\in A\}$ and any positional tolerance $\varepsilon>0$, the limsup fraction of roots failing an $\varepsilon$-match in $B_r(x)$ is zero. To see this, take $q\downarrow0$ after the large-disk limit. Then $R>r+a$, the error in (4) is smaller than both $\varepsilon$ and the positive distance from $r$ to the discrete set of shell radii, and the matching above restricts to $B_r(x)$. One may likewise choose growing radii along a sufficiently slow diagonal sequence: for a decreasing sequence $q_k\to0$, take the observation index large enough at each stage that its failure fraction is at most $(K+1)q_k^{1/12}$. Neither conclusion prescribes a rate of growth relative to $T_j$ at zero excess.
