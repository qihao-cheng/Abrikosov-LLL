# Slowly varying phase: obstruction to uniform global Hilbert stability

This is an analytic argument accompanying the numerical experiment, written
for review. It is not an interval/computer proof certificate. It concerns
distance between normalized states in a fixed magnetic Hilbert space;
it does not concern local zero-pattern distance.

Let A be the unit-area triangular basis in the paper, D=mA, N=m², and use
the standard N-dimensional Weyl coordinates from `lll_lp.py`. For a real
periodic C² function φ, set

\[
 c^{(m)}_{mt}=m^{-1/2}e^{i\phi(t/m)},\quad 0\le t<m,
 \qquad c^{(m)}_j=0\quad(m\nmid j).
\]

These are exact normalized pure states. The choice φ=0 is the standard
triangular comb state, denoted c₀. Below φ(x)=ε√2 cos(2πx), with fixed
0<ε≤1/2, supplies the explicit counterexample.

## Exact energy reduction

The Weyl ambiguity used in the code is

\[
 A_N(p,s)=\sum_{j=0}^{N-1}c_j\overline{c_{j-s}}e^{-2\pi ipj/N}.
\]

It vanishes unless m divides s. For s=mr, define

\[
 F_{m,r}(t)=e^{i[\phi(t/m)-\phi((t-r)/m)]},\qquad
 a_{m,r}(p)=\frac1m\sum_{t=0}^{m-1}F_{m,r}(t)e^{-2\pi ipt/m}.
\]

Then A_N(p,mr)=a_{m,r}(p mod m), and finite Parseval gives
Σ_(p mod m)|a_(m,r)(p)|²=1. Since
|D⁻ᵀ(u,mr)|²=(2/√3)[(u/m)²−(u/m)r+r²], aggregation over u=p+mh yields

\[
 \beta_m=\sum_{r\in\mathbb Z}\sum_{p\bmod m}
 W_r(p/m)|a_{m,r}(p)|^2,
 \quad
 W_r(x)=\sum_{h\in\mathbb Z}e^{-a[(h+x)^2-(h+x)r+r^2]},
 \quad a=2\pi/\sqrt3.
\]

This identity is exact. For φ=0 it reduces to
Θ=Σ_r W_r(0).

## Uniform fourth-order estimate

Completing the square gives

\[
 W_r(x)=e^{-3ar^2/4}\sum_h e^{-a(h+x-r/2)^2}.
\]

Because r is an integer, h↦r−h proves W_r(−x)=W_r(x). Thus W′_r(0)=0.
For some finite constant C_a depending only on a,

\[
 M_r:=\sup_x|W_r''(x)|\le C_a e^{-3ar^2/4}.
\]

The bound follows by differentiating the Gaussian series twice and taking
the maximum of the resulting continuous 1-periodic series. There is no
dependence on m, φ, or r in C_a.

Choose one centered representative p of each class modulo m and put
x_p=p/m∈[−1/2,1/2]. Let L=||φ″||∞. The periodic extension of φ to R gives
the exact double-integral bound

\[
 |[\phi((t+1)/m)-\phi((t+1-r)/m)]
   -[\phi(t/m)-\phi((t-r)/m)]|
 \le L|r|/m^2.
\]

Since |e^(iu)−e^(iv)|≤|u−v|, discrete Parseval for the forward difference
and sin(π|x|)≥2|x| on |x|≤1/2 imply

\[
 16\sum_{p\bmod m}x_p^2|a_{m,r}(p)|^2
 \le4\sum_{p\bmod m}\sin^2(\pi p/m)|a_{m,r}(p)|^2
 =\frac1m\sum_t|F_{m,r}(t+1)-F_{m,r}(t)|^2
 \le\frac{L^2r^2}{m^4}.
\]

Taylor's theorem at zero now gives

\[
 |\beta_m-\Theta|
 \le\frac{L^2}{32m^4}\sum_{r\in\mathbb Z}r^2M_r
 =O(\|\phi''\|_\infty^2m^{-4}).
\]

The series is finite by the Gaussian bound. For the cosine choice,
L=4π²√2 ε, hence the bound is O(ε²m⁻⁴)=O(ε²N⁻²).
No parity assumption on m is needed for this energy estimate. In particular,
no symmetry of |a|² needs to be assumed. If m is even, the Nyquist class has
one representative only; W_r(1/2)=W_r(−1/2), so either endpoint choice works
without double counting. The upper/lower absolute-error estimate is
unconditional. The identification of Θ as a global minimum remains subject
to the paper's certificate hypothesis.

## Distance from every triangular state for powers of two

Now restrict m=2^k. If Q(j₁,j₂)=j₁²−j₁j₂+j₂² is divisible by m², repeated
use of

`Q(a,b) even => a,b even; Q(2a,2b)=4Q(a,b)`

shows that both j coordinates are divisible by m. Consequently the
shell-compatible set is precisely H₀=m(Z/NZ)².

Every triangular state on this torus has a Lagrangian overlap-support
subgroup H of size N, and its nonzero reciprocal vectors have integer
triangular shell parameter Q(j)/m². Hence H⊂H₀ and cardinality forces
H=H₀. Joint eigenstates of this commuting Weyl subgroup form the Bloch basis

\[
 b_{a,b}[a+mt]=m^{-1/2}e^{2\pi ibt/m},\quad 0\le a,b<m.
\]

Thus the comparison includes all triangular stabilizer states compatible
with the fixed torus and holonomy, including their allowed translations;
there is no omitted triangular orientation with a different subgroup.
Scalar phases do not affect the following distances.

The phase state has overlap zero with a≠0. For a=0 its overlaps are the
Fourier coefficients of e^(iφ(t/m)). When 0<ε≤1/2, write z=√2 ε<π/4.
The zeroth coefficient has real part at least cos z, so its squared modulus
is greater than 1/2. By Parseval every other coefficient has squared modulus
less than 1/2. Therefore the largest overlap is always b=0. Riemann sums give

\[
 \max_{a,b}|\langle b_{a,b},c^{(m)}\rangle|^2
 \longrightarrow
 \left|\int_0^1e^{iz\cos(2\pi x)}dx\right|^2
 =J_0(z)^2<1.
\]

The strict inequality holds because the continuous unit-modulus integrand
is nonconstant. For ε=1/2, the limiting infidelity is approximately
0.227618426899052, while β_m−Θ tends to zero at least as fast as O(N⁻²).
The squared distance after optimizing scalar phase is 2−2√(maximum fidelity),
and also stays positive.

Therefore no bound of the form

`distance_to_triangular_states ≤ ω(β−Θ)` with `ω(t)→0 as t→0`

can hold uniformly in flux for this global normalized Hilbert distance,
under the setting where Θ is the minimum. This does not rule out a uniform
modulus for local densities, zeros, or suitably weakened observables.

## Numerical checks and remaining proof dependencies

`exponential-results.json` records ε=0.1,0.3,0.5 and m=4,8,16,32,64,128,
as well as comparison to the original uncompressed formula at m=7 and 20.
The program checks the finite Fourier calculations, not the analytic
all-flux estimate above. The argument uses the standard classification of
triangular states as stabilizer states with support in their reciprocal
lattice, not a classification of all minimizers. Thus it obstructs uniform
distance to the triangular family whether or not additional minimizers exist.
