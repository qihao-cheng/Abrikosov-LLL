# Line tension of a registry wall in a weakly pinned Abrikosov lattice

**Question and acceptance criteria.** For a specified periodic one-body potential in the contact-interaction lowest-Landau-level model, identify its exact coupling to the triangular row states. Determine the leading energy per unit wall length of a registry slip, including a lower bound for all states in the stated winding sector and a matching recovery family. Record separately the strength of the conclusion for unrestricted fields, the distinction from a free grain boundary, and the physical conventions needed for the coefficient. A continuum calculation based solely on an assumed elastic functional would leave the microscopic lower bound open.

## The microscopic potential and its bulk ground states

Put \(b=\sqrt3/2,\ \ell=b^{-1/2},\ a_1=\ell(1,0),\ a_2=\ell(1/2,b)\), \(A=\mathbb Za_1+\mathbb Za_2\), and let \(J\) denote positive rotation by \(\pi/2\). Lengths use a unit-area primitive cell. The torus with periods \(mA\), \(m\ge2\), has area \(m^2\). Write \(\langle\cdot\rangle\) for its area average and \(\Theta=\sum_{a\in A}e^{-\pi |a|^2}\). At mean density \(\langle|\Psi|^2\rangle=\bar n>0\) and coupling \(g>0\), use the energy density
\[
 e(\Psi)=\tfrac g2\langle|\Psi|^4\rangle
          -V_0\langle\cos(2\pi k_0\cdot z)|\Psi|^2\rangle,
 \qquad k_0=Ja_1,\quad V_0>0.
\]
Define \(A_0=g\bar n^2/2\), \(B=\bar n V_0e^{-\pi\ell^2/2}\), \(\varepsilon=\sqrt{B/A_0}\). Use the manuscript's reference magnetic holonomy and cell-orthonormal clock-and-shift basis \(e_j\), \(j\bmod m^2\), with \(Xe_j=e_{j+1}, Ze_j=e^{2\pi i j/m^2}e_j,\ X=T_{a_1/m}, Z=T_{-a_2/m}\). Let \(v=\Psi/\|\Psi\|_{L^2}\). The form factor gives the exact identity
\[
 e(\Psi)=A_0\beta(v)-B\,\mathrm{Re}\langle v,X^{-m}v\rangle.
 \tag{1}
\]
Indeed \(Jk_0=-a_1\), and the \(k_0\)-th density coefficient divided by its mean is \(e^{-\pi\ell^2/2}\langle v,T_{-a_1}v\rangle\). For any other holonomy, translate both the field and the origin of the potential by its transporting translation. All resulting formulas are invariant under this simultaneous change.

**Conditional proof, full LLL bulk classification.** Assume the manuscript's Gaussian hypothesis (G) and its resulting sharp bound and equality classification. For any \(V_0>0\), \(\inf e=A_0\Theta-B\). Its projective minimizers are exactly the \(m\) vectors
\[
 v_r=m^{-1/2}\sum_{t=0}^{m-1}e_{r+mt},\qquad 0\le r<m.
 \tag{2}
\]
Indeed, the sharp bound and unitarity bound both terms in (1). Equality forces a triangular one-flux state and \(X^{-m}v=v\), since \(\|X^{-m}v-v\|^2=2-2\mathrm{Re}\langle v,X^{-m}v\rangle\). Its divisor \(z_0+RA\) is invariant under translation by \(a_1\), hence \(a_1\in RA\). It has the shortest possible nonzero length in \(RA\), so \(RA=A\). A one-flux state on \(A\) is a joint eigenvector of \(X^m,Z^m\). The \(Z^m\) eigenspaces are the spans of \(e_{r+mt}\) at each fixed \(r\). In each, \(X^m\) cyclically permutes the \(m\) basis vectors, giving the unique invariant ray (2). Conversely, these two eigenconditions give primitive magnetic boundary phases on \(A\) and the restriction is a one-flux state; equivalently \(v_r=X^rv_0\) is a magnetic translate of the primitive reference field. Thus every listed ray attains the bound. An additional aligned positive harmonic whose magnetic translation is \(Z^m\) selects the single ray \(v_0\) by the same two termwise bounds. A prescribed shift of the potential relative to fixed holonomy can change the finite-cell compatibility of exact locking.

## A microscopic line tension

**Proved within the row family, without (G) or (I).** Use \(v_f=m^{-1/2}\sum_t f_t e_{mt}\), \(|f_t|=1\), \(h_t=f_t\bar f_{t-1}\), and \(W(s)=1-\cos s\). Average lists over \(t\bmod m\) using \(\langle\cdot\rangle_m\). Write \(\delta(f)=\beta(v_f)-\Theta\). Since \(\langle v_f,X^{-m}v_f\rangle=\langle h_t\rangle_m\), the energy in excess of \(v_0\) is exactly \(A_0\delta(f)+B\langle1-\mathrm{Re}\,h_t\rangle_m\) per area. If no neighboring \(h_t\) are antipodal, take the principal increments \(J_t=\arg(h_{t+1}\bar h_t)\in(-\pi,\pi)\); \(d=(2\pi)^{-1}\sum_tJ_t\in\mathbb Z\) is the winding of the local registry. The wall runs parallel to \(a_2\) and its period has length \(m\ell\), giving the excess per unit wall length
\[
 \sigma_m(f)=\frac m\ell\left[A_0\delta(f)+B\langle1-\mathrm{Re}\,h_t\rangle_m\right].
\]
Define the Gaussian series
\[
 P=\sqrt b,\quad q=e^{-\pi b},\quad a_{nr}=P(-1)^{nr+1}q^{n^2+r^2},
 \qquad D=\sum_{n\ge1,\ r\in\mathbb Z} a_{nr}n^2r^2.
\]
For each fixed \(d\in\mathbb Z\), for **every joint limit** \(\varepsilon\downarrow0,\ m\varepsilon\to\infty\),
\[
 \lim\frac{\ell}{\sqrt{A_0 B}}\inf_{\deg h=d}\sigma_m(f)
     =8\sqrt{2D}\,|d|.
 \tag{3}
\]
In particular the leading physical tension of one slip is \(8\sqrt{2KB}\), where \(K=A_0D/\ell^2\). The width parameter in the leading profile in physical normal distance is \(\lambda=\sqrt{2K/B}\). Phase advances by \(2\pi\) through a single wall, which changes the registry by one period along the rows. The two sides have the same orientation. The finite energy of each approximating field uses the exact LLL contact and optical terms.

### Lower bound including arbitrary nonsmooth row lists

Write \(L=m\varepsilon\) and
\[
 {\cal F}_{m,\varepsilon}=\ell\sigma_m/\sqrt{A_0B}
       =m\delta(f)/\varepsilon+\varepsilon\sum_t(1-\mathrm{Re}\,h_t).
\]
Only sequences with bounded \({\cal F}_{m,\varepsilon}\) need be considered. The manuscript's direct comparison \(\delta(f)\ge Pq^2\langle |h_{t+1}-h_t|^2\rangle_m\) shows that \(\sum_t J_t^2=O(\varepsilon)\), by the arc–chord inequality on \([-\pi,\pi]\). In particular an antipodal pair is impossible eventually. Lift \(h_t=e^{i\eta_t}\) to the real line with \(\eta_{t+1}-\eta_t=J_t\) and \(\eta_{t+m}=\eta_t+2\pi d\).

Put \(F_r(t)=f_t\bar f_{t-r}\). The Gaussian row formula and Parseval give exactly \(\delta=\sum_{n,r}a_{nr}\langle|F_r(t+n)-F_r(t)|^2\rangle_m\). For \(r>0\) the summand inside the average is \(2(1-\cos T_{nr}J(t))\), where \(T_{nr}J(t)=\sum_{i=0}^{r-1}\sum_{j=0}^{n-1}J_{t-i+j}\); for negative \(r\) the sum has \(|r|\) translates with the opposite sign and a shifted starting index, by reversing the product that defines \(F_r\). For \(r=0\) it vanishes. With the unnormalized sequence norms, \(\|T_{nr}J\|_p\le n|r|\|J\|_p\) for \(p=2,\infty\). Since \(|2(1-\cos z)-z^2|\le |z|^4/12\), it follows that
\[
 m\delta=\mathcal Q_m(J)+O\left(\|J\|_\infty^2\|J\|_2^2
               \sum_{n,r}|a_{nr}|n^4r^4\right)
          =\mathcal Q_m(J)+O(\varepsilon^2),
 \quad \mathcal Q_m(J)=\sum_{n,r}a_{nr}\sum_t|T_{nr}J(t)|^2 .
 \tag{4}
\]
For \(S_j(x)=\sum_{l=0}^{j-1}e^{2\pi i lx}\), \(S_0=0\), the Fourier multiplier of \(\mathcal Q_m\) is
\[
 M(x)=\sum_{n,r}a_{nr}|S_n(x)|^2|S_{|r|}(x)|^2,\qquad M(0)=D.
\]
It is real, even, smooth and \(M(x)\ge Pq^2\) for all \(x\). To see the latter bound, substitute \(f_t=e^{iy\psi_t}\) into the manuscript comparison and take its quadratic coefficient as \(y\to0\); \(J_t=y(\psi_{t+1}-2\psi_t+\psi_{t-1})\) for small \(y\). Each nonconstant real cosine mode yields the asserted estimate at \(x=p/m\), \(p\ne0\), as its second difference is nonzero. Continuity gives the assertion everywhere, including zero. This step handles the signs of \(a_{nr}\).

Take integer \(k=\lfloor\varepsilon^{-1/2}\rfloor\). Let \(\eta(x)\) be the linear interpolation of the lift at \(x=t\varepsilon\), and set \(v(x)=k^{-1}\sum_{j=0}^{k-1}\eta(x+j\varepsilon)\). It has the same winding and
\[
 (D-o(1))\int_0^L|v'|^2\,dx\le\mathcal Q_m(J)/\varepsilon.
 \tag{5}
\]
Indeed the derivative has averaged increments with multiplier \(R_k=S_k/k\); its squared integral is \(\varepsilon^{-1}\) times the unnormalized squared norm of these averaged increments. For \(\operatorname{dist}(x,\mathbb Z)\le k^{-1/2}\), use continuity of \(M\) at zero and \(|R_k|\le1\). On the complement, \(|R_k|\le[2k\operatorname{dist}(x,\mathbb Z)]^{-1}\) and the uniform lower bound on \(M\) suffice. Parseval gives (5), including the constant Fourier mode produced by winding.

Let \(\eta_{\rm st}(x)=\eta_t\) on the \(t\)-th interval. We have \(\|\eta'\|_{L^2(0,L)}^2=\|J\|_2^2/\varepsilon=O(1)\), and \(\|\eta_{\rm st}-\eta\|_2\le\varepsilon\|\eta'\|_2,\ \|v-\eta\|_2\le k\varepsilon\|\eta'\|_2\), by integrating the periodic derivative over each translation interval. These estimates also hold for nonzero winding. The function \(\sqrt W=\sqrt2|\sin(\cdot/2)|\) is Lipschitz. The \(L^2\) norms of \(\sqrt{W(v)}\) and \(\sqrt{W(\eta_{\rm st})}\) consequently differ by \(o(1)\), uniformly for bounded energy even as \(L\to\infty\). Their squared norms differ by \(o(1)\) because the discrete pinned energy is bounded. Equations (4)–(5) give
\[
 {\cal F}_{m,\varepsilon}\ge\int_0^L[D|v'|^2+W(v)]\,dx-o(1).
 \tag{6}
\]
The arithmetic–geometric mean bounds this integral below by \(2\sqrt D\,|\int_0^L v'\sqrt{W(v)}\,dx|\). A primitive of \(\sqrt W\) gains \(\int_0^{2\pi}\sqrt W=4\sqrt2\) per period. This proves the lower bound \(8\sqrt{2D}|d|\) independent of the endpoints, wall positions and growth rate of \(L\).

### Recovery and the length scale

For one increasing slip the first-order equation \(\sqrt D\,p'=\sqrt{1-\cos p}\) on \(\mathbb R\) has the solution \(p(x)=4\arctan\exp[(x-x_0)/\sqrt{2D}]\). It connects \(0\) to \(2\pi\) and its energy is \(8\sqrt{2D}\). Its tails and their first derivatives decay exponentially. Multiplying the deviation from the nearer asymptotic constant by smooth cutoffs on two intervals of length one makes its derivative compactly supported, with energy converging to that value. Join \(|d|\) such profiles, reversing them when \(d<0\), with constant plateaux between them. Place the resulting fixed smooth transition inside \([0,L]\) once \(L\) is large and continue the lift by its degree. The case \(d=0\) is given by the constant field.

Sample \(h_t=\exp(ip(t\varepsilon))\). Multiplying all \(h_t\) by the same \(e^{ic_m}\), \(|c_m|\le\pi/m\), enforces \(\prod h_t=1\), so the list integrates exactly to a periodic \(f\). Its increments and degree are unchanged. The squared \(L^2\) difference between square roots of the corrected and uncorrected pinned density is \(O(L/m^2)=O(\varepsilon/m)\). Riemann sums on the compact transition region therefore give the desired integral of \(W\). For each fixed \((n,r)\), the increments of \(p\) give \(\varepsilon^{-1}\sum_t|T_{nr}J(t)|^2\to n^2r^2\int |p'|^2\) by Riemann sums and translation continuity. This expression is bounded by \(n^2r^2\int|p'|^2\) by Cauchy–Schwarz on each sampling interval and the sequence norm bound preceding (4). Gaussian summability and (4) prove convergence of the contact term to \(D\int |p'|^2\). Letting the tail cutoffs recede proves the upper bound in (3). Since one row advances the normal physical coordinate by \(1/\ell\), the slow coordinate is \(x=\varepsilon\ell\, x_{\rm phys}\). This gives the stated width \(\lambda\) for the limiting one-slip profile.

The primitive translate selected by constant \(h=e^{i\eta}\) has displacement \(-\eta a_2/(2\pi)\) modulo \(A\). This also holds locally with \(O(\varepsilon)\) spatial error for each fixed smooth recovery profile. In the local representation of the manuscript's phase-window proof, the field in row \(t\), after dividing by its overall unit phase, is \(\sum_s g_s(z)f_{t+s}/f_t\) with \(\sum_s(1+|s|)^2\|g_s\|_{L^\infty(U)}<\infty\) on any fixed disk \(U\). The ratio differs from \(e^{is\eta_t}\) by at most \(C\varepsilon (|s|+1)^2\), by telescoping and \(\max |J_t|=O(\varepsilon)\). Replacing the ratio gives the exactly translated primitive field. Its simple zeros and Rouché's theorem give the asserted error uniformly on local disks, with displacement understood modulo \(A\). Thus the field producing the upper bound has an identifiable transverse registry profile.

## A detuned optical wave

**Proved for the continuum limit of the same row sector.** Let \(a_1^*\cdot a_j=\mathbf1_{j=1}\) and apply a single optical wave at \(k=k_0+(p/m)a_1^*\), \(p\in\mathbb Z\). The magnitude \(B_p=\bar nV_0e^{-\pi |k|^2/2}\) is known exactly. Choose the origin of the driving wave to cancel the constant phase of the magnetic translation in the clock representation. Its contribution to the energy density is exactly
\[
 -B_p\,\mathrm{Re}\left[\frac1m\sum_t h_t e^{-2\pi i pt/m}\right].
\]
This follows either by applying \(Z^{-p}X^{-m}\) to the basis or by substituting \(s=m\) in the manuscript's ambiguity amplitude \(A_c(p,s)\). A fixed extra phase can be retained as a constant offset in the cosine.

Fix \(L>0\) and \(p\in\mathbb Z\), set \(\varepsilon=L/m\), choose \(V_0\) so \(B_p=A_0\varepsilon^2\), and write \(Q=2\pi p/L\). After subtracting \(A_0\Theta-B_p\) and using the same scale as in (3), the minimum in the degree-\(d\) row family converges to the minimum over real \(H^1\) lifts \(\eta(L)=\eta(0)+2\pi d\) of
\[
 \int_0^L \!\big[D|\eta'|^2+1-\cos(\eta-Qx)\big]\,dx.
 \tag{7}
\]
For completeness, a bounded-energy sequence has \(\|\eta'\|_2=O(1)\). Choose \(\eta(0)\in[-\pi,\pi]\), then the interpolants are uniformly bounded and equicontinuous and converge along a subsequence uniformly and weakly in \(H^1\). The averaging in (5) gives the same limit in \(L^2\) and a weakly convergent derivative. Lower semicontinuity gives its sharp elastic coefficient; the potential follows by Riemann sampling since \(Q\) is fixed. Conversely sample any smooth quasiperiodic lift and make the product correction above. The same difference estimates give its energy (7). Subtracting its affine winding and approximating the remaining periodic \(H^1\) function by smooth ones gives recovery for every lift. Compactness also yields a continuum minimizer.

Set \(\theta=\eta-Qx\). Relative to the locked profile \(\eta=Qx\), the energy is
\[
 \int_0^L[D|\theta'|^2+W(\theta)]\,dx+4\pi DQ\,d_{\rm rel},
 \qquad d_{\rm rel}=d-p .
\]
Allow all winding sectors. The limiting continuum theory has the threshold
\[
 |Q|_{\rm c}=\frac{2\sqrt2}{\pi\sqrt D},\qquad
 |q_{\rm phys}|_{\rm c}=\frac{2\sqrt2}{\pi}\sqrt{B_p/K},
 \tag{8}
\]
where \(q_{\rm phys}=2\pi |k-k_0|=\varepsilon\ell|Q|\) is an angular wave number. The physical formula is the leading weak-driving prediction of the row model. Indeed (6)'s continuum square completion gives the lower bound \(8\sqrt{2D}|d_{\rm rel}|+4\pi DQd_{\rm rel}\), nonnegative below or at threshold. Above threshold, a compactly truncated kink of the opposite sign to \(Q\) lowers the relative energy on a sufficiently large interval. Repetition on disjoint intervals yields negative energy per length on large tori, allowing a last constant interval; \(p\) can be chosen so \(2\pi p/L\) tends to the prescribed detuning. This is an onset criterion in the fixed-\(L\) continuum limit followed by increasing \(L\). It leaves the spacing and dynamics of a dense wall array unresolved.

In conventions where the area energy for engineering shear \(\gamma\) is \(C_2\gamma^2\), the relation from the Gaussian Hessian, \((2\pi)^4D=\kappa_\triangle\ell^4\), gives \(K=C_2\ell^2/(4\pi^2)\) and \(C_2/(g\bar n^2)=\kappa_\triangle/(8\pi^2)\). The wall width and single-slip tension therefore predict \(\sigma_1\lambda\sim16K\) and \(\sigma_1/\lambda\sim 8B\) in this limit. Here \(\lambda\) is the exponential tail length of the limiting kink. Restoring laboratory units requires expressing all lengths, including \(\ell\), in a common physical convention and the two-dimensional density and energy density in the corresponding physical units.

**Proved linear response to a slowly varying optical phase.** One can measure the same length \(\lambda\) with a small modulation about the locked bulk. On the fixed slow interval \(L\), prescribe angular frequency \(\nu=2\pi r/L\), \(r\) a nonzero integer, and modulation parameter \(\alpha\). Choose three optical harmonics at \(k_0,k_0\pm(r/m)a_1^*\). The detuned-wave formula above permits choice of their phases and amplitudes so that their total coupling to \(h\) is exactly
\[
 -B\,\big\langle \cos\eta_t+
       \alpha\cos(2\pi rt/m)\sin\eta_t\big\rangle_m .
\]
Indeed choose the central complex coefficient one and the two sideband coefficients of \(1-i\alpha\cos(2\pi rt/m)\); divide each by its nonzero LLL form factor and cancel its constant magnetic phase. Taking the real part gives a real external potential. The substrate's preferred registry angle is \(\arg(1+i\alpha\cos(\nu x))\), whose first variation is \(\alpha\cos(\nu x)\).

Take the weak-pinning continuum limit at fixed \(L,r,\alpha\) and then \(\alpha\to0\). Relative to the unmodulated locked bulk, the limiting functional is
\[
 \int_0^L \big[D|\eta'|^2+1-\cos\eta-
                   \alpha\cos(\nu x)\sin\eta\big]dx.
\]
The compactness, lower bound and recovery used for (7) still apply because the new potential is uniformly bounded and converges under uniform convergence of the interpolants. At \(\alpha=0\) the unique minimum modulo \(2\pi\) is the zero profile. All minimizers at \(\alpha\to0\), even allowing all windings, approach this constant uniformly after adjusting an additive \(2\pi\) multiple: comparison to zero bounds the nonnegative unforced energy by \(L|\alpha|\), which bounds the oscillation by Cauchy–Schwarz and the constant by the potential. They eventually lie in a convex neighborhood of zero and have degree zero. On this neighborhood the second derivative of the potential \(\cos\eta+\alpha\cos(\nu x)\sin\eta\) is positive. The Euler equation has linearization \(1-2D\partial_x^2\), invertible on periodic \(H^2\) functions into \(L^2\) by its Fourier series. The implicit-function theorem, together with the Euler equation (which gives \(H^2\) control from uniform control), identifies the same unique minimizer and gives
\[
 \eta_\alpha(x)=\frac{\alpha\cos(\nu x)}{1+2D\nu^2}+O_L(\alpha^2),
 \qquad \min\mathcal F=-\frac{L\alpha^2}{4(1+2D\nu^2)}+O_L(\alpha^3).
\]
The energy coefficient follows by substitution and \(\int_0^L\cos^2(\nu x)\,dx=L/2\). In physical wave number \(k_{\rm mod}=\nu\varepsilon\ell\), the first-order registry response is reduced by the factor \(1/[1+(k_{\rm mod}\lambda)^2]\). This prediction uses static equilibrium of the specified row sector and calibrated sideband amplitudes. It supplies wavelength and line-tension measurements of the same inferred shear coefficient, using a perturbation with no registry slip.

**Scope and source check.** The commensurate substrate, externally specified forcing, fixed mean density, contact interaction, and zero-temperature energy minimization are part of the model. A free boundary between different lattice orientations has no such potential and winding sector. An extension of the tension lower bound to every two-dimensional LLL field would require an observable registry degree and a coercive estimate for variations that leave the equimodular row sector. This proof supplies neither a line tension for that free grain boundary nor a measured value for a trapped gas. For physical context, Reijnders and Duine study a rotating condensate subjected to an optical lattice, and Pokrovsky and Talapov study commensurate–incommensurate substrate transitions. The coefficient and the lower bound in (3) are derived above for the specified LLL model. [Reijnders and Duine, Physical Review A 71 (2005)](https://journals.aps.org/pra/abstract/10.1103/PhysRevA.71.063607) · [Pokrovsky and Talapov (1980)](https://www.sciencedirect.com/science/article/pii/0038109880908236)
