# Independent derivation exercise

Work from the inputs below. Report the strongest statements you can justify and identify the first unsupported inference, if any. Try boundary cases and counterexamples before suggesting a repair. For each objection distinguish a change to the claim from a clarification of its proof. No access to local files or external tools is needed.

## A. From separated points to a window

A finite planar set $Y$ of $M$ points has minimum separation $2$ and is contained in $B_L$. Around each point intersect its Voronoi cell with the disk of radius $r=2/\sqrt3$. A site at distance $\ell<2r$ removes a circular cap of half-angle $u=\arccos(\ell/(2r))$, area $F(u)=r^2(u-\sin(2u)/2)$, and $u\le A=\pi/6$. Let $G(u)=F(u)/u$ with the continuous value at zero. For three centers $p_i$ compare $\sum_{i<k}|p_i-p_k|^2$ with $3\sum_i|p_i-w|^2$ at a candidate common point $w$. Distinguish cap interiors, open arcs and closed boundaries. Subtract $2\sqrt3$ from the truncated cell area. Express the difference using $\pi-\sum u$ and $G(A)-G(u)$. What lower bound does it give if at most five sites are within $2(1+\eta)$? Can seven sites be within that distance for arbitrarily small $\eta$?

In the original units, a window $C_j=C\cap B_{T_j}$ has $N_j/(\pi T_j^2)\to1$ and contains a subset of separation $d=a\sqrt{1-t}$ after removing $Z_j$. Suppose its relative number of deletions has limsup at most $q/(2t^2)$. Put $t=q^{1/3}$ and $\eta=q^{1/6}$. The rescaled packing at separation 2 has relative density at least $(1-t)(1-q/(2t^2))$ in the lower limit. Estimate the fraction missing six near contacts, allowing for the outer annulus of the observation disk.

At a nondeficient point the proposed neighbors have lengths in $[d,d(1+\eta)]$. Suppose their directions approximate six equally spaced directions within $O(\eta)$. Try to synchronize neighboring frames modulo $\pi/3$. A path to a triangular lattice target $w=m v_1+n v_2$ can take $l=|m|+|n|$ nearest-neighbor steps. Bound the directional and positional drift with $l$. Exclude roots within $12R$ of a deleted point, a deficient point or the window boundary and cost out all exclusions. Take $b=\sqrt3/2$, $a=b^{-1/2}$, $bR^2=\lfloor q^{-1/12}\rfloor+1/2$. Does matching targets in $|w|\le R+a/\sqrt3+a$ yield a bijection between both **closed** radius-$R$ patches? Check reverse coverage and the zero-deficit interpretation.

## B. Scalar profiles and their Fourier normalization

Use the transform with kernel $e^{-2\pi i x\cdot\xi}$ in $\mathbb R^2$. For $\alpha\ge1$ take $s=b|x|^2$ (also $s=b|\xi|^2$ on the reciprocal side), $h=17/50$, $z^{-1}=\pi(\alpha/b-h)$, $Q_1>0$, $D=Q_1 z e^{1/z}$ and $G(s)=Q_1 z e^{(1-s)/z}$. Radial functions satisfy $\widehat F_1=F_2$ and $J_i(s)=e^{\pi h s}F_i$. Assume a primary-source bound $G-J_1,J_2\ge m\,\mathrm{dist}(s,N)^2$ in the scalar profiles, where $N$ consists of the positive interpolation nodes. Reconstruct the two physical slacks for $f_\alpha=F_1/D$ and $k_\alpha=e^{-\pi\alpha|x|^2}$. Determine the correct argument and prefactor when extending to $0<\alpha<1$ by Fourier complementation at $\beta=1/\alpha$.

For the exceptional half-cell, $0\le v\le1$, $B=v^2+4zv+6z^2$ and $0<z\le Z=0.391$. A cubic in $z/Z$ bounding the numerator has first Bernstein coefficient at least $0.017v$ and the other three at least $0.0095$. The quadratic Bernstein coefficients of $B$ are $v^2$, $v^2+2Zv$, $v^2+4Zv+6Z^2$. Assess whether they give a uniform positive ratio, including at $v=0$. Treat these tabulated coefficient bounds as inputs, and identify which statements still require their source.

## C. A two-site satellite

Let a density-one triangular lattice point with coordinates $m,n$ move by $(-1)^m h e$, where $|e|=1$ and $a_{mn}\cdot e=\sqrt b\,m$. In the doubled cell, $4s(G)=(u-v)^2+3v^2$ in reciprocal integer coordinates. The per-particle diffraction weight of $g_1/2$ is $\sin^2(\pi h/\sqrt b)$. Determine which reciprocal vectors occur for $1/8\le s\le3/8$. Derive the first nonzero change in the Gaussian ordered-pair energy for $\alpha=1$ independently of this calculation fragment:

~~~python
from math import exp, pi
def coefficient_term(m, a_squared, projection):
    if m % 2 == 0:
        return 0.0
    return exp(-pi * a_squared) * (8 * pi**2 * projection**2 - 4 * pi)
~~~

Distinguish a single reciprocal atom from the mass of the whole band. State the order in which the large observational-radius and small-displacement limits can be used.
