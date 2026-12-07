# The edge response of the triangular trial state on a disk

**Question and acceptance criterion.** The disk theorem in the current manuscript (\(\texttt{thm:disk}\)) gives the order \(R^{-1}\). The question under \(\texttt{sec:scope}\) asks for the limit of \(R(\Theta_\triangle-b_R^*)\). A value for that limit requires matching bounds over all entire competitors. For the specific projected boundary variation in its proof one can instead seek an exact perimeter coefficient, an explicit one-sided bound for the variational problem, and a finite-radius error estimate. These are the results proved here. Equations (1)–(5) and the disk bound are unconditional. The full limiting coefficient remains open.

## 1. A finite-radius bound

Use area-one triangular \(A=\ell(\mathbb Z+e^{i\pi/3}\mathbb Z)\), \(\ell^2=2/\sqrt3\), and \(A^*=iA\). Put \(\Theta_t=\sum_{k\in A^*}e^{-\pi t|k|^2}\), \(\Theta=\Theta_1\). For \(B_R=\{z:|z|<R\}\), let \(b_R^*\) be the infimum of \(|B_R|\int_{B_R}|w|^4/(\int_{B_R}|w|^2)^2\) over nonzero fields \(w=e^{-\pi |z|^2/2}F(z)\), \(F\) entire. Define the constants
\[
 \alpha_n=\frac{(i\sqrt\pi)^n}{\Theta^{3/2}\sqrt{n!}}
               \sum_{k\in A^*}(k_1+ik_2)^n e^{-\pi |k|^2},
 \quad
 w_n=\frac{\binom{2n}{n}}{4^n(2n-1)}
 \quad(n\ge1),
\]
\[
 S=\sum_{n\ge1}w_n|\alpha_n|^2,\qquad
 Q_{\rm err}=\frac{1}{\sqrt2\,\pi}\sum_{n\ge1}|\alpha_n|^2,
\]
\[
 M=\sqrt{\Theta_{1/2}/\Theta},\quad
 G=\max\{2/(3\sqrt3),M(M^2-1)\},\quad
 C=2(M^2+1)+(2M+2G)^2.
\]

**Theorem (proved).** For every real \(R>0\), with \(x_+=\max(x,0)\),
\[
 b_R^*\le
 \frac{\Theta}{1+\dfrac{4\Theta}{\pi C}
       \left(\dfrac{S}{R}-\dfrac{Q_{\rm err}}{R^3}\right)_+}.
 \tag{1}
\]
In particular
\[
 \liminf_{R\to\infty}R(\Theta-b_R^*)\ge
 \frac{4\Theta^2S}{\pi C}>0.000066815917.
 \tag{2}
\]
**Sharper bound (proved).** The phases of the six shortest Fourier coefficients improve (1) to
\[
 b_R^*\le
 \frac{\Theta}{1+\dfrac{\Theta F_*}{\pi}
       \left(\dfrac{S}{R}-\dfrac{Q_{\rm err}}{R^3}\right)_+},\qquad
 \liminf_{R\to\infty} R(\Theta-b_R^*)\ge \frac{\Theta^2 F_* S}{\pi}
 \ge 0.000254381473 .
 \tag{1'}
\]
Here \(F_*\) is the maximum of the explicit quartic lower estimate in Section 2. The coefficient \(S\) has a separate, exact meaning as the response to an infinitesimal change of field in one specified direction, as shown below.

| quantity | enclosure by rational endpoints |
|---|---|
| \(S\) | \([0.001024389074,\;0.001024389075]\) |
| sixth-level contribution \(w_6|\alpha_6|^2\) | \([0.001021240552,\;0.001021240553]\) |
| \(Q_{\rm err}\) | \([0.011309778416,\;0.011309778418]\) |
| \(C\) | \([26.248711305964,\;26.248711305965]\) |
| \(4\Theta^2 S/(\pi C)\) | \([0.000066815917,\;0.000066815918]\) |
| \(F_*\) | \([0.580173042549,\;0.580173042550]\) |
| \(\Theta^2 F_* S/\pi\) | \([0.000254381473,\;0.000254381474]\) |
| \(\sqrt{Q_{\rm err}/S}\) | \([3.322726377,\;3.322726379]\) |

The estimate gives a strict gain for every \(R\ge3.322727\). For example, (1') guarantees \(\Theta-b_R^*\ge 0.000028407587,\ 0.000022629204,\ 0.000012367879\) at \(R=5,10,20\), respectively. These lower bounds on the optimal gain provide targets that an LLL variational calculation can try to exceed. The sixth level accounts for more than \(99.6\%\) of \(S\). Section 4 specifies the integer arithmetic and the tails of the two infinite sums behind this table.

## 2. The projection and the disk covariogram

Choose a one-flux LLL section \(v\) on \(A\) with \(\int_Q|v|^2=1\) on a primitive cell \(Q\) of area one. Write \(\rho=|v|^2\). The one-flux form factor in the manuscript (\(\texttt{prop:form-factor}\) and \(\texttt{eq:one-flux-theta}\)) gives
\[
 \rho_k=\int_Q e^{-2\pi i k\cdot x}\rho(x)\,dx,\qquad
 |\rho_k|=e^{-\pi|k|^2/2},\qquad
 \int_Q|v|^4=\Theta .
\]
The first equality of moduli follows because the associated magnetic translation acts on the one-dimensional section space by a phase. Let \(u=v/\sqrt\Theta\), \(W(z)=(|z|^2-1)^2\), \(d_\triangle=1-\Theta^{-1}\), and \(g=(|u|^2-1)u\). Then \(\int_Q W(u)=d_\triangle\) and \(\int_Q\bar v g=0\).

Let \(P\) be the plane LLL projection with kernel \(K(z,w)=\exp[\pi z\bar w-\pi(|z|^2+|w|^2)/2]\). Its integral applies also to bounded inputs. Since \(g\) is a magnetic-periodic section on \(A\), folding the integral to one cell gives the cell LLL projection. This projection has range \(\mathbb C v\). Consequently \(Pg=0\). Let \(T_a u(z)=e^{i\pi\operatorname{Im}(z\bar a)}u(z-a)\), \(u_a=T_a u\), \(g_a=T_a g\), and \(v_{a,R}=P(\mathbf1_{B_R}g_a)\). The energy observable is
\[
 E_R=\int_Q\|v_{a,R}\|^2_{L^2(\mathbb C)}\,da .
\]
The full-plane integral has no infinite-area ambiguity here, since the truncated input is in \(L^2(\mathbb C)\).

For \(h\in\mathbb C\), define \(U(h)f(z)=e^{i\pi\operatorname{Im}(z\bar h)}f(z+h)\). Its sign of displacement differs from that of \(T_h\). It preserves the fixed boundary phases and is unitary in the primitive-cell norm, as follows by substitution in the magnetic boundary equations. Set
\[
 c(h)=e^{-\pi|h|^2/2}\operatorname{Re}\langle g,U(h)g\rangle_Q,
 \qquad \langle f,g\rangle_Q=\int_Q\bar f g.
\]
Orthogonality gives \(\|v_{a,R}\|^2=\langle\mathbf1_{B_R}g_a,P(\mathbf1_{B_R}g_a)\rangle\). Expand the double integral, write its two arguments as \(z,z+h\), and average in \(a\). The integrand phase times the product of the two translated fields equals
\(e^{i\pi\operatorname{Im}((z-a)\bar h)}\overline{g(z-a)}g(z-a+h)\), apart from the real Gaussian. This is periodic in \(z-a\), giving
\[
 E_R=\int_{\mathbb C}c(h)A_R(|h|)\,dh,\qquad
 A_R(|h|)=|B_R\cap(B_R-h)|,\qquad \int_{\mathbb C}c(h)\,dh=0 .
 \tag{3}
\]
The last identity is \(\operatorname{Re}\langle g,Pg\rangle_Q=0\) by the same kernel. All integrals are justified by \(|c(h)|\le e^{-\pi |h|^2/2}\|g\|_Q^2\).

For \(0<r<2R\), differentiating the areas of the two circular caps gives \(A_R'(r)=-\sqrt{4R^2-r^2}\); for \(r\ge2R\) the overlap is zero. Hence
\[
 0\le A_R(r)-\pi R^2+2Rr\le \frac{r^3}{6R}\qquad(r\ge0).
\]
Up to \(2R\), the derivative of the middle expression is \(r^2/(2R+\sqrt{4R^2-r^2})\le r^2/(2R)\). Beyond \(2R\) its derivative is \(2R\le r^2/(2R)\). Integrating from zero proves the claim. Since \(\int_{\mathbb C}|h|^3 e^{-\pi |h|^2/2}dh=3\sqrt2/\pi\), (3) yields
\[
 \left|E_R-RS\right|\le\frac{\|g\|_Q^2}{\sqrt2\,\pi R},
 \qquad S=-2\int_{\mathbb C}|h|c(h)\,dh .
 \tag{4}
\]
For example the next term is explicitly \(\tfrac1{12R}\int|h|^3c(h)\,dh\), with error \(O(R^{-3})\) for \(R\ge1\). Indeed on \(r\le R\) expand the displayed derivative with error \(O(r^4/R^3)\) before integration. On \(r>R\) the Gaussian majorant bounds all omitted moments exponentially.

The absolute Fourier convergence of \(\rho\) gives \(\|u\|_\infty\le M\), so \(\|g\|_\infty\le G\) by maximizing \(y|y^2-1|\) for \(0\le y\le M\). Also \(\|v_{a,R}\|_\infty\le2G\). For real \(0\le t\le1\), writing \(V=v_{a,R}\), direct expansion of the squared modulus gives
\[
 W(u_a-tV)\le W(u_a)-4t\,\operatorname{Re}(\bar g_aV)+Ct^2|V|^2.
\]
Use \(\operatorname{Re}\int_{B_R}\bar g_aV=\|V\|_2^2\). The quadratic remainder is integrated only over the disk and is bounded by its full-plane integral. Taking \(t=2/C\) gives an average integrated gain at least \(4E_R/C\). For \(d_R^*=\inf_F\langle W(e^{-\pi|\cdot|^2/2}F)\rangle_{B_R}\), the translated \(u_a\) have average discrepancy \(d_\triangle\), so \(d_R^*\le d_\triangle-4E_R/(\pi R^2 C)\). This argument provides an entire competitor for each radius because \(P\) maps to the LLL. The amplitude minimization identity \(b_R^*=(1-d_R^*)^{-1}\), together with \(E_R\ge0\) and (4), proves (1) once Section 3 identifies the sums. The limit inferior in (2) follows directly from (1).

To prove (1'), take reciprocal generators \(k,l\) of length \(\ell\) at angle \(\pi/3\). Write \(\omega_k=\rho_k/|\rho_k|\). By the one-flux form factor each \(\omega_k\) is a scalar magnetic translation eigenvalue or its conjugate, so the product law and \(k\wedge l=1\) give \(\omega_{k-l}=-\omega_k\bar\omega_l\). Thus the six terms at \(\pm k,\pm l,\pm(k-l)\) sum at each point to
\[
 2e^{-\pi\ell^2/2}\{\cos x+\cos y-\cos(x-y)\}
 \le 3 e^{-\pi\ell^2/2}.
\]
Indeed for \(h=|e^{ix}+e^{iy}|\), \(\cos x+\cos y\le h\) and \(\cos(x-y)=(h^2-2)/2\). Bound all remaining Fourier terms by their absolute values. Consequently
\[
 \|u\|_\infty\le m=\sqrt{(\Theta_{1/2}-3e^{-\pi\ell^2/2})/\Theta},
 \qquad
 \|g\|_\infty\le g_*=\max\{2/(3\sqrt3),m(m^2-1)\}.
\]
For any real \(t\ge0\), expand \(W(u_a-tV)\) with \(r=\operatorname{Re}(\bar u_a V)\). The part beyond the first variation is
\[
 t^2\{2(|u_a|^2-1)|V|^2+4r^2\}-4t^3 r|V|^2+t^4|V|^4 .
\]
Using \(|r|\le m|V|\) and \(|V|\le2g_*\), this is bounded above by \((A_2t^2+A_3t^3+A_4t^4)|V|^2\), where \(A_2=6m^2-2\), \(A_3=8mg_*\), \(A_4=4g_*^2\). All three are positive (\(m>1\) is also certified). The gain in integrated energy averaged over \(a\) is therefore at least \(F(t)E_R\) with
\[
 F(t)=4t-A_2t^2-A_3t^3-A_4t^4,\qquad F_*=\max_{t\ge0}F(t).
\]
The quartic is strictly concave for \(t\ge0\). Its unique positive critical point lies in
\[
 [0.270959766755,\;0.270959766756].
\]
Using it in the same finite-disk argument proves (1'). The verifier bisects \(F'\) with interval signs and evaluates the whole polynomial on the resulting interval.

## 3. Sixfold Landau-level expansion

Put \(D=\partial_{\bar z}+\pi z/2\), \(D^*=-\partial_z+\pi\bar z/2\), with the cell inner product. Opposite boundary integrals cancel by magnetic periodicity. The commutator is \([D,D^*]=\pi\) and \(Dv=0\). Induction gives orthonormal vectors \(v_n=(\pi^n n!)^{-1/2}(D^*)^n v\), \(n\ge0\), with \(Dv_n=\sqrt{\pi n}\,v_{n-1}\) for \(n\ge1\). Write \(e_k(z)=e^{2\pi i k\cdot z}\). Integration by parts and \(D(e_kv)=i\pi(k_1+ik_2)e_kv\) give
\[
 \langle v_n,e_kv\rangle
 =\frac{(i\sqrt\pi(k_1+ik_2))^n}{\sqrt{n!}}\overline{\rho_k}.
\]
The squares sum to \(|\rho_k|^2 e^{\pi|k|^2}=1=\|e_kv\|_Q^2\). Therefore every \(e_kv\) lies in the closed span of the displayed vectors. The absolutely convergent Fourier series of \(\rho\) implies the same for \(g\). We obtain \(g=\sum_{n\ge1}\alpha_n v_n\), \(\|g\|_Q^2=\sum_{n\ge1}|\alpha_n|^2\). Rotation through \(\pi/3\) in the lattice sum forces \(\alpha_n=0\) unless \(6\mid n\).

The angular mean of the displacement is diagonal on these vectors. To check its constants, write \(v=e^{-\pi|z|^2/2}F(z)\). In the formula for \(U(h)v\), expand the entire function \(e^{-\pi h\bar z}F(z+h)\) in \(h\) at zero. The coefficients are the powers of \(-D^*\) acting on \(v\), after the fixed Gaussian is restored. The series converges uniformly in \(z\) on the closed cell for \(h\) in compact sets, giving
\[
 U(h)v=e^{-\pi|h|^2/2}\sum_{n\ge0}\frac{(-\sqrt\pi h)^n}{\sqrt{n!}}v_n .
\]
Since \(U(h)D^*=(D^*+\pi\bar h)U(h)\), this also computes \(U(h)v_n\). In its \(v_m\)-coefficient all monomials have angular factor \(e^{i(m-n)\arg h}\). For \(m=n\), the binomial expansion gives \(e^{-\pi|h|^2/2}L_n(\pi|h|^2)\), with \(L_n(x)=\sum_{j=0}^n\binom nj(-x)^j/j!\). In particular the modulus of this diagonal entry is at most one by unitarity. Applying this calculation to finite truncations of \(g\), then using cell norm convergence, proves
\[
 \frac1{2\pi}\int_0^{2\pi}c(re^{i\theta})\,d\theta
   = e^{-\pi r^2}\sum_{n\ge1}|\alpha_n|^2 L_n(\pi r^2).
\]
For the integral in (4), these individual absolute contributions are summably dominated by \(|\alpha_n|^2 r e^{-\pi r^2/2}\) against plane area. On substituting \(x=\pi r^2\), the remaining scalar integral is
\(\int_0^\infty x^{1/2}e^{-x}L_n(x)\,dx=\Gamma(3/2)(-1/2)_n/n!\), with \((z)_n=z(z+1)\cdots(z+n-1)\). Indeed one may use the formula \(e^{-x}L_n(x)=(d/dx)^n(e^{-x}x^n)/n!\) and integrate by parts \(n\) times: each boundary term at zero is \(O(x^{3/2})\) and each term at infinity decays exponentially. Consequently \(-2\int |h|c(h)\,dh=\sum_{n\ge1}[-(-1/2)_n/n!]|\alpha_n|^2=\sum_{n\ge1}w_n|\alpha_n|^2\), as asserted.

## 4. Rigorous computation and interpretation

The [verifier](disk-computation/verify.py) uses integer intervals on the grid \(2^{-1024}\), rounding both endpoints outward. The integral reduction above has removed the need to discretize either the disk or a Landau wavefunction. Rotate \(A^*\) to \(A\) when taking the magnitude of each sum. For \(\eta=e^{i\pi/3}\), use \(\eta^2=\eta-1\) to take exact real parts of \((p+q\eta)^n\). Reflection cancels the imaginary parts. The radial weights are integer powers of \(e^{-2\pi/\sqrt3}\). Evaluate \(\pi=16\arctan(1/5)-4\arctan(1/239)\) by 256 terms and the alternating remainder for each arctangent. Take square roots by integer square root of the scaled endpoints. To enclose \(e^{-c}\) for \(c=2\pi/\sqrt3\), sum the degree-200 Taylor polynomial for \(e^{-c/8}\), add one grid unit at either end for the remainder \(2(1/2)^{201}/201!<2^{-1024}\), and take the eighth power.

For \(x=\pi |k|^2\) and \(n\ge1\),
\[
 \frac{x^{n/2}e^{-x}}{\sqrt{n!}}
 \le (3/4)^{n/2}e^{-x/3}.
\]
This follows by maximizing \(x^{n/2}e^{-2x/3}\) and using \(n!\ge(n/e)^n\). The ring \(j=\max(|p|,|q|,|p+q|)\) has \(6j\) sites and \(|k|\ge(\sqrt3\,\ell/2)j\). Thus \(e^{-x/3}<2^{-j^2}\) for \(j\ge1\). We have \(\Theta_{1/3}\le1+6\sum_{j\ge1}j\,2^{-j}=13\). Dropping \(j\ge15\) costs less than \(10^{-60}\) in each normalized \(\alpha_n\), in \(\Theta\), and in \(\Theta_{1/2}\), since \(6\sum_{j\ge15}j\,2^{-j^2}<180\,2^{-225}\). Dropping \(n\ge121\) costs at most \(676(3/4)^{121}\) in the sum of squares and in \(S\), since \(\Theta\ge1\), \(|\alpha_n|\le13(3/4)^{n/2}\) and \(0<w_n\le1\). These explicit tails are included in the [result](disk-computation/result.json).

In physical length units write \(A_\Phi=\Phi_0/B=2\pi\ell_B^2\), where \(B>0\) is the uniform induction, \(\Phi_0=2\pi\hbar/|q|\) is the flux quantum for charge \(q\), and \(\ell_B=\sqrt{\hbar/(|q|B)}\). For a disk of physical radius \(r\), use \(R=r/\sqrt{A_\Phi}\) in (1). A dimensionless bound on the coefficient of \(R^{-1}\) therefore corresponds to that bound times \(\sqrt{A_\Phi}\) for the coefficient of \(r^{-1}\). The susceptibility \(S\) is the squared projected gradient per unit radius after averaging the position of a triangular crystal within a primitive cell. Its \(n=6\) term expresses sixfold selection in the cubic source \(g\); every trial field used to prove (1) still lies in the LLL. This predicts a benchmark for optimizing a disk-window fourth moment with free entire LLL fields. An actual superconducting sample with fixed edge boundary conditions or a specified confining potential requires its own Hamiltonian and a comparison on the perimeter scale.

For context, the planar discrepancy model is discussed by [Hedenmalm](https://arxiv.org/abs/1602.03358) and the dynamics of a triangular LLL lattice on strips by [Germain, Schwinte and Thomann](https://jep.centre-mersenne.org/item/10.5802/jep.298/). These references concern different observables. The proof here uses the one-flux identities from the current manuscript and its explicit plane projection.

## 5. The variational constant that is still missing

There is also an exact boundary coefficient for each fixed amplitude of this trial direction. For a unit normal \(\nu=e^{i\theta}\), let \(H_\nu=\{w:w\cdot\nu<0\}\), \(V_{a,\nu}=P(\mathbf1_{H_\nu}g_a)\), and write \(ds\,da\,d\theta\) for Lebesgue measure on \((-\infty,0)\times Q\times[0,2\pi]\). Define the quartic
\[
 D(t)=\int_0^{2\pi}\int_Q\int_{-\infty}^0
 [W(u_a(s\nu))-W(u_a(s\nu)-t V_{a,\nu}(s\nu))]\,ds\,da\,d\theta .
 \tag{5}
\]
For every fixed real \(t\), the average total discrepancy gain for \(u_a-t v_{a,R}\), divided by \(R\), tends to \(D(t)\). In polar coordinates \(z=(R+s)\nu\), shift by \(-R\nu\) using magnetic covariance. Translation of \(a\) preserves the cell average of the joint integrand, since its factors acquire the same unimodular phase. The translated disk is \(2R\,w\cdot\nu+|w|^2<0\), which converges pointwise off a line to \(H_\nu\). For \(-R\le s<0\), \(Pg_a=0\) gives
\[
 |v_{a,R}((R+s)\nu)|\le \|g\|_\infty\int_{|h|\ge |s|}e^{-\pi |h|^2/2}\,dh
 =2\|g\|_\infty e^{-\pi s^2/2}.
\]
For \(s>0\) the same inequality follows directly by integrating on the disk. The identical bounds hold in the half-plane limit. They justify dominated convergence for each coefficient of the quartic inside the disk, with Jacobian factor \(1+s/R\), and for the squared norm inside and outside (bounded by \(1+s\) outside for \(R\ge1\)). Equations (3)–(4) now also yield
\[
 \int_0^{2\pi}\!\int_Q\!\int_\mathbb R |V_{a,\nu}(s\nu)|^2\,ds\,da\,d\theta=S,
 \qquad D'(0)=4S .
\]
The derivative uses the finite-disk projection identity. Since \(S>0\) and \(D'(0)>0\), the integral of \(|V_{a,\nu}|^4\) over the inside half-lines is positive. Thus \(D\) has negative leading quartic coefficient and a positive maximum. The same translation argument and amplitude minimization give
\[
 \liminf_{R\to\infty}R(\Theta-b_R^*)\ \ge\
 \frac{\Theta^2}{\pi}\max_{t\in\mathbb R} D(t)
 \ \ge\ \frac{\Theta^2 F_* S}{\pi}.
\]
This evaluates the first variation and identifies the finite-dimensional optimization available for this family. To obtain the optimum over all entire fields, one needs a lower bound on the discrepancy of every nearly minimizing sequence at order \(R\) in total energy, and a matching recovery sequence for that same boundary energy. An averaged linear response around a prescribed triangular bulk state supplies neither minimizer compactness at the boundary nor exclusion of more efficient boundary reconstructions. The bulk inequality under (G) supplies an order bound, with a separate constant. The existence and value of the full optimum's limit remain undetermined here.
