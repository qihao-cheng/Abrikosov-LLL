# Geometry audit · 3 November 2026

**Scope.** A separate GPT reviewer rederived the estimates in [the six-neighbor proof](local-order.md) and [the growing-window proof](windows.md). The input was the short-pair moment bound on the chosen energy-realizing disks. The review found two minor endpoint issues, corrected in the linked files. Neither changes the theorem or its exponents. Human sign-off remains pending. The [literature comparison](prior-art.md) addresses a separate question of priority.

## What the geometric proof assumes

For $a^2=1/b$, any $0<t<1$ and $d=a\sqrt{1-t}$, the only energy input used here is
$$
\limsup_j N_j^{-1}\#\{(x,y)\in C_j^2:x\ne y,\ |x-y|<d\}\le q/t^2 .
$$
The bound counts ordered pairs. Choosing one endpoint per unordered edge deletes a fraction with limsup at most $q/(2t^2)$. Rescale the retained sites by $2/d$. Their separation is at least 2 and their relative density in the observation disk is at least $(1-t)(1-q/(2t^2))$ in the lower limit, because $2\sqrt3\,d^2/4=1-t$. This operation is performed separately in each disk. No nested choice of retained sites is used.

## Truncated Voronoi cells

1. **Overlap, including the equality case.** Put $r=2/\sqrt3$. If three separated centers $z_i$ all lie within $r$ of $w$, then
   $12\le\sum_{i<k}|z_i-z_k|^2=3\sum_i|z_i-w|^2-9|\bar z-w|^2\le9r^2=12$.
   Equality forces all mutual distances to be 2, all distances to $w$ to be $r$, and $\bar z=w$. An overlap of two cap interiors or of their open arcs requires at least one strict inequality. Consequently their areas add and their total half-angle is at most $\pi$. Two *closed* caps can meet at the circumcenter of an equilateral triple. This is the first corrected wording in the source proof. Hales uses this truncation in §1.5, pp. 14–15. [Hales, *Dense Sphere Packings*](https://culturemath.ens.fr/sites/default/files/hales.pdf)

2. **Area paid by a missing neighbor.** For $A=\pi/6$, $F(u)=r^2(u-\sin(2u)/2)$, set $G(u)=F(u)/u$, $k=G(A)$. Let $U=\pi-\sum u\ge0$. The excess of the truncated cell over $2\sqrt3$ is $kU+\sum u[k-G(u)]$. At most five near centers contribute total half-angle $\le5A$. If $F_{\rm far}$ denotes the sum of half-angles of farther centers, then $U+F_{\rm far}\ge A$. For these farther centers $u\le A_\eta=\arccos((1+\eta)/r)$, so their terms plus the uncovered term contribute at least $A[k-G(A_\eta)]$. The derivative
   $$
   G'(u)=r^2\frac{\sin(2u)-2u\cos(2u)}{2u^2}
   $$
   is positive on $(0,A]$, since the numerator has derivative $4u\sin(2u)>0$. Also $A'_\eta|_{\eta=0}=-\sqrt3$. Hence $D'(0)=A\sqrt3\,G'(A)>0$. Continuity of $D(\eta)/\eta$, with its positive limit at zero, proves $D(\eta)\ge c_0\eta$ uniformly up to $\eta=1/100$. Boundary cells may be unbounded before truncation. All truncated cells fit into $B_{L+r}$ and their total area is at most $\pi(L+r)^2$ even for a nonsaturated finite packing.

3. **Exclusion of a seventh neighbor.** Project each vector of length $2(1+h_i)$ with $0\le h_i\le\eta$ onto its unit direction. Pairwise separation gives $|e_i-e_k|\ge1-2\eta$. For $\eta\le1/100$, $1-2\eta\ge0.98>2\sin(\pi/7)$ (even $2\pi/7<0.98$). Thus every consecutive angular gap exceeds $2\pi/7$. With six neighbors the lower bound $m=2\arcsin((1-2\eta)/2)$ on each gap gives an upper bound $2\pi-5m$ on each. Since $m=\pi/3+O(\eta)$, the vectors have errors $O(a(t+\eta))$ about a regular star after rotation. The area estimate gives a deficient fraction $O((t+q/t^2)/\eta)$. Taking $t=q^{1/3}$, $\eta=q^{1/6}$ gives $O(q^{1/6})$. Each deletion can additionally affect only $O(1)$ separated retained centers at this distance.

## Growing windows

1. **Exceptional roots.** Set $R=a\sqrt{\lfloor q^{-1/12}\rfloor+1/2}$. Each deficient or deleted site can exclude at most $(1+24R/d)^2$ retained roots within $12R$, by comparing disjoint disks of radius $d/2$ to an enclosing disk of radius $12R+d/2$. This uses separation of the *roots*, including when many deleted sites have clustered. The total loss is $O(q^{1/3})+O((R/a)^2(q^{1/3}+q^{1/6}))=O(q^{1/12})$. At fixed $q$, centered density gives $N_j-\#(C\cap B_{T_j-12R-a})=o(N_j)$. The extra $a$ makes this upper bound include sites exactly $12R$ from the boundary of the closed observation disk. This is the second correction in the source proof.

2. **Shared frames and path drift.** At a retained nondeficient site the star consists of *all* retained near neighbors. A shared edge is therefore in both stars. Its two opposite directions agree modulo $\pi/3$, bounding the change of frame per edge by $2K\eta$. For $w$ with $|w|\le R+a/\sqrt3+a$, a signed basis path has $l\le2|w|/a$ because $4(m^2+mn+n^2)\ge(|m|+|n|)^2$. Every lifted step has length $<2a$, so the whole path stays in $B_{4|w|}(x)\subset B_{12R}(x)$ for sufficiently small $q$. After $i$ steps the full set of six directions allows one to choose a direction at angular distance $\le(2i+1)K\eta$ from the next target step. Summing length and angle errors yields $O(a[l(t+\eta)+l^2\eta])$. For this $R$, the bound is $E=O(aq^{1/12})$. If two paths represent the same target, their endpoints are within $2E<d$ and coincide. Distinct targets have distinct endpoints since $2E<a$. No consistent global angle or loop choice is assumed.

3. **Reverse inclusion and the common disk boundary.** A point $p$ of the original configuration in $B_R(x)$ is retained. The covering radius gives an ideal site within $a/\sqrt3$ of it. This target may be exterior to $B_R(x)$, which is why the extended target range in step 2 matters. The realized endpoint is within $a/\sqrt3+E<d$ of $p$ and must equal it. For every target considered,
   $$
   \big||w|-R\big|\ge\frac{a^2}{2(2R+a/\sqrt3+a)}
   $$
   since $b|w|^2$ is integral and $bR^2$ is half-integral. This margin has order $a q^{1/24}$ and exceeds $E$ for small $q$. Both members of each pair are thus on the same side of the boundary. This supplies both directions of the Hausdorff estimate.

4. **Zero excess.** Use a positive upper budget $q$ even when the actual deficit is zero. Fix a radius strictly between shell radii and a positional tolerance. First take the upper limit in $j$ at fixed $q$. Once the matching error is smaller than the tolerance and than the radius's distance to the nearest shell, the large-window matching restricts to the fixed disk. Then send $q$ to zero. For growing radii at zero excess the diagonal sequence can be chosen arbitrarily slowly subject to these inequalities. No prescribed growth in the observation radius follows.

**Status for discussion.** The six-neighbor and window estimates follow from the stated short-distance input in this AI audit. The proof does not determine optimal exponents. The factors for the exceptional fraction and the matching error are upper bounds with unspecified constants, and the author has yet to certify personal understanding.
