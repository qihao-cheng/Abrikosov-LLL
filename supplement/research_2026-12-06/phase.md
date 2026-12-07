# The optimal phase-family stiffness and its long-wave limit

**Question and criterion.** On the triangular magnetic torus with \(m^2\) flux quanta, determine the leading constant, or the finite-\(m\) value, in the global stability inequality on the equal-modulus one-row phase family. Compare it with the energy of finite-amplitude, slowly varying phases. A two-sided comparison with unspecified unequal constants reproduces the manuscript's order estimate and does not resolve the constant. The intended deliverables are a theorem with proof, an explicit spectral formula, and a statement of the scope of its physical interpretation.

**Manuscript inputs.** We use the exact identity at \(\texttt{eq:phaseenergy}\), the elementary estimate in \(\texttt{prop:phase-comparison}\), and the one-flux classification within a fixed primitive lattice. These results have direct proofs in the current manuscript. Neither Gaussian hypothesis (G) nor interpolation hypothesis (I) enters the phase-family theorems below. A comparison with the full set of minimizers uses the manuscript's equality classification under (G).

## 1. A finite-cell global constant

**Proved.** Write \(b=\sqrt3/2\), \(\ell=b^{-1/2}\), \(a_1=\ell(1,0)\), \(a_2=\ell(1/2,\sqrt3/2)\), \(A=\mathbb Za_1+\mathbb Za_2\). Take the magnetic torus of periods \(mA\), \(m\ge2\), with any fixed holonomy. In its cell-orthonormal clock-and-shift basis take the unit vector \(u_f\) with \(c_{mt}=m^{-1/2}f_t\), \(t\in\mathbb Z/m\mathbb Z\), all other entries zero, and \(|f_t|=1\). We transport the reference basis by the same magnetic translation as the field when changing holonomy. Write \(\Theta_\triangle=\sum_{a\in A}e^{-\pi|a|^2}\) and \(\delta(f)=\beta(u_f)-\Theta_\triangle\), where \(\beta=\langle |u|^4\rangle/\langle |u|^2\rangle^2\) uses cell averages. Let \(d(f)\) be the minimum of \((2-2|\langle u_f,w\rangle|)^{1/2}\) over cell-unit one-flux triangular states \(w\) on **all** compatible primitive triangular lattices with the chosen holonomy. Set \(c_{\rm ph}(m)=\inf_{d(f)>0}\delta(f)/d(f)^2\).

Put \(q=e^{-\pi\sqrt3/2}\), \(P=\sqrt b\), \(a_{nr}=P(-1)^{nr+1}q^{n^2+r^2}\) for \(n\ge1,\ r\in\mathbb Z\). Define the real analytic periodic multiplier

\[
 H(x)=\sum_{n\ge1,r\in\mathbb Z}a_{nr}
      |e^{2\pi i n x}-1|^2 |e^{2\pi i r x}-1|^2,
 \qquad D=\sum_{n\ge1,r\in\mathbb Z}a_{nr}n^2r^2 .
\]

For every integer \(m\ge10^6\),

\[
 \boxed{c_{\rm ph}(m)=H(1/m)=L_-(a_2/m)},\qquad
 c_{\rm ph}(m)=\frac{\kappa_\triangle\ell^4}{m^4}+O(m^{-6}),
 \quad (2\pi)^4D=\kappa_\triangle\ell^4 ,
 \tag{1}
\]

where \(\kappa_\triangle=\pi^4\sum_{a\in A}|a|^4e^{-\pi|a|^2}-\pi^2\Theta_\triangle\) and \(L_-\) is given explicitly below. For each such \(m\) every state with \(d(f)>0\) satisfies the strict inequality \(\delta(f)>c_{\rm ph}(m)d(f)^2\). The infimum is approached at a triangular character ray. The stated threshold is a conservative sufficient value. Under (G), the full-space constant in the manuscript satisfies \(c_{\rm all}(m)\le H(1/m)\). A matching full-space lower bound remains open.

### Exact differences and linearization

Let \(\|v\|_2^2=m^{-1}\sum_t|v_t|^2\), \(D_n v(t)=v_{t+n}-v_t\), \(F_r(t)=f_t\bar f_{t-r}\). Poisson summation in the manuscript's exact row energy gives
\[
 W_r(x)=Pq^{r^2}\left[1+2\sum_{n\ge1}q^{n^2}(-1)^{nr}\cos(2\pi n x)\right].
\]
Subtract \(W_r(0)\) in each row, using \(\sum_p|\widehat F_r(p)|^2=1\), and apply Parseval with the multiplier \(e^{2\pi i n p/m}-1\). This gives
\[
 \delta(f)=\sum_{n,r}a_{nr}\|D_nF_r\|_2^2 .
 \tag{2}
\]
Each term is invariant under multiplying \(f\) by a character and a constant phase. For a real list \(\psi\), set \(B_{nr}\psi(t)=\psi_{t+n}-\psi_{t+n-r}-\psi_t+\psi_{t-r}\). If \(f=e^{i\psi}\), then \(|D_nF_r(t)|^2=2(1-\cos B_{nr}\psi(t))\). Consequently the quadratic coefficient at the constant ray is
\[
 Q_m(\psi)=\lim_{y\to0}\delta(e^{iy\psi})/y^2
  =\sum_{n,r}a_{nr}\|B_{nr}\psi\|_2^2
  =\sum_{j=0}^{m-1} H(j/m)|\widehat\psi(j)|^2.
 \tag{3}
\]
Here \(\widehat\psi(j)=m^{-1}\sum_t\psi_t e^{-2\pi ijt/m}\). Gaussian decay justifies every interchange of sums and limits, including all differentiations of \(H\).

Write \(h_t=f_t\bar f_{t-1}\) and \(S(f)=\|D_1h\|_2^2\). The manuscript proves \(\delta(f)\ge Pq^2 S(f)\). Linearizing this inequality on real cosine modes gives
\[
 H(x)\ge Pq^2 |e^{2\pi i x}-1|^4
 \tag{4}
\]
at every rational \(x=j/m\), hence everywhere by continuity. Thus \(D\ge Pq^2>0\). Taylor expansion gives \(H(x)=(2\pi)^4D x^4+O(x^6)\), with positive derivative for all small positive \(x\). In fact the first wave number minimizes at every cell size. Define \(U_*=\sum_{n\ge2}n^2q^{n^2}< q/50\) as in the manuscript. Linearizing its upper bound \(\delta\le 2P(q+U_*)^2S(f)\) gives \(H(x)\le 2P(q+U_*)^2 |e^{2\pi i x}-1|^4\). For \(2\le j\le m/2\), the ratio \(\sin(\pi j/m)/\sin(\pi/m)\ge 2\cos(\pi/m)\ge\sqrt2\), so (4) beats this upper bound at \(1/m\). For \(m=2,3\) only the first wave number and its reflection occur. Thus \(\lambda_m:=\min_{1\le j<m}H(j/m)=H(1/m)\). In particular \(m^{-4}/5\le\lambda_m\le40m^{-4}\): use \(1/25<q<1/10\), \(1/2<P<1\), and \(2/m\le\sin(\pi/m)\le\pi/m\).

The triangular comparison set is finite at fixed \(m\): a compatible orientation sends a shortest generator of \(mA\), after inverse rotation, to one of finitely many equal-length vectors of \(A\). For each primitive lattice the permitted one-flux rays are the nonzero joint eigenspaces of two fixed commuting unitary magnetic translations. Every such eigenspace is one-dimensional by the primitive one-flux dimension formula, so there are finitely many. At fixed \(m\), for nonzero mean-zero real \(\psi\), the constant ray is therefore nearest to \(u_{\exp(iy\psi)}\) for all sufficiently small \(|y|\). Expansion of \(2-2|m^{-1}\sum_t e^{iy\psi_t}|\) gives \(y^2\|\psi\|_2^2+o(y^2)\). Using a real mode minimizing (3) gives \(c_{\rm ph}(m)\le\lambda_m\).

### Global lower bound and the role of the projective metric

Consider any \(d=d(f)>0\) with \(\delta(f)\le\lambda_m d^2\). We shall rule these out for all large \(m\). The phase-family energy comparison gives \(S(f)\le C d^2 m^{-4}\), and \(d\le\sqrt2\). The diameter of the \(h_t\) on the unit circle is at most \(\sum_t|h_{t+1}-h_t|\le m\sqrt{S(f)}\le C d/m\). For large \(m\) all \(h_t\) therefore have real arguments \(\eta_t\) in an interval of length \(C d/m\), chosen on one arc. The product of the \(h_t\) equals one, so \(\bar\eta=2\pi k/m\) for some \(k\in\mathbb Z\). Put \(\theta_t=\eta_t-\bar\eta\). We may solve \(\phi_t-\phi_{t-1}=\theta_t\) by a real periodic list with \(\bar\phi=0\). Up to a constant and a character, \(f=e^{i\phi}\). This removes winding exactly. With \(J_t=\theta_{t+1}-\theta_t\),
\[
 \|\phi\|_\infty\le C d,\qquad
 \|J\|_2\le C d/m^2,\qquad
 \|J\|_\infty\le\sqrt m\,\|J\|_2\le C d/m^{3/2}.
 \tag{5}
\]
Indeed \(\|\phi\|_\infty\le m\|\theta\|_\infty\), and the argument is Lipschitz on that short arc with absolute constant.

Each \(B_{nr}\phi\) is a signed sum of \(n|r|\) translates of \(J\), by two telescoping sums, even when either shift wraps around the cycle. Thus for \(p=2,\infty\), \(\|B_{nr}\phi\|_p\le n|r|\|J\|_p\). The real Taylor bound \(|2(1-\cos x)-x^2|\le |x|^4/12\) gives
\[
 |\delta(f)-Q_m(\phi)|
 \le \frac{\|J\|_\infty^2\|J\|_2^2}{12}
                 \sum_{n,r}|a_{nr}|n^4r^4
 \le C d^4 m^{-7}.
 \tag{6}
\]
Let \(V=\|\phi\|_2^2\). Since \(|\phi_t|\le C\sqrt2=M\), there is \(c_M>0\) such that \(2(1-\cos x)\le x^2-c_M x^4\) on \([-M,M]\). Indeed the continuous quotient \((x^2-2+2\cos x)/x^4\) has value \(1/12\) at zero and is positive elsewhere. Comparing to the character removed above with its scalar phase and using \(m^{-1}\sum\phi_t^4\ge V^2\) gives \(d^2\le V-c_M V^2\). Meanwhile (3) gives \(Q_m(\phi)\ge\lambda_m V\). Combining these two bounds and (6),
\[
 \delta(f)\ge \lambda_m d^2+(c_M\lambda_m-Cm^{-7})d^4>\lambda_m d^2
\]
for large \(m\), a contradiction. All constants here are uniform in the candidate, \(m\), and the transported holonomy. This proves the global part of (1), including strictness. Using an uncorrected quadratic distance in this last step would lose the conclusion at finite \(m\).

For an explicit threshold, \(Pq^2>1/1250\) and \(\lambda_m\le40m^{-4}\) give \(\sqrt{S}\le224\,d/m^2\). On a circle the shortest angular increment is at most \(\pi/2\) times the chord. For \(m\ge1000\) the total angular variation is at most \(352d/m<1\), so a single arc works and (5) holds with \(\|\phi\|_\infty\le352d<512\), \(\|J\|_2\le448d/m^2\). One can take \(c_M=2^{-19}\): for \(|x|\le3\) the degree-six Taylor bound gives quotient at least \(1/12-9/360\), and for \(3\le|x|\le512\), \(x^2-2+2\cos x\ge x^2-4\ge x^2/2\). Also \(\sum|a_{nr}|n^4r^4\le 2(\sum_{n\ge1}n^4\,10^{-n})^2<1\), using \(\sum n^4 z^n=z(1+11z+11z^2+z^3)/(1-z)^5\). Thus the constant in (6) is at most \(448^4/12<4\cdot10^9\). With \(\lambda_m\ge m^{-4}/5\), the last strict inequality holds for \(m\ge10^6\).

### Identification with the manuscript's Bloch coefficient

Set \(g(a)=e^{-\pi|a|^2}\), \(S(t)=\sum_{a\in A}g(a+t)\), \(C(t)=\sum_{a\in A}g(a+t)e^{2\pi i a\wedge t}\), \(L_-(t)=4S(t)-2\Theta_\triangle-2|C(t)|\), with \((x,y)\wedge(X,Y)=xY-yX\) in Cartesian coordinates. Write \(v=u_1\) for the constant-list state, and \(t=-a_2/m\). The coordinate character \(e^{2\pi i j/m}\) on the list gives \(T_t v\). The tangent to \(e^{iy\cos(2\pi j/m)}\) is consequently \(w=i(T_t v+T_{-t}v)/2\). For \(m>2\) the two vectors are orthonormal. Write \(c_{\pm t}\) for their coefficients in \(w\), so \(c_{-t}=-\bar c_t\) and \(\|w\|^2=|c_t|^2+|c_{-t}|^2\).

In the Bloch expansion in the proof of \(\texttt{thm:cell-dispersion}\), the diagonal terms in this pair give \((4S(t)-2\Theta_\triangle)\|w\|^2\). The off-diagonal term is \(4\operatorname{Re}(\bar C(t)c_tc_{-t})\): at displacement \(a+t\) expand the square of \(e^{-i\pi t\wedge a}\bar c_t+e^{i\pi t\wedge a}c_{-t}\) and reindex \(a\mapsto-a\) in the \(-t\) coset. Reflection in the \(a_2\) axis preserves \(A\) and reverses \(a\wedge t\), so \(C(t)\) is real. It is positive for small \(t\) because \(C(0)=\Theta_\triangle>0\). The quadratic coefficient per \(\|w\|^2\) is thus \(L_-(t)\). The manuscript's expansion has zero first variation at the triangular ray, so the value is the same along the curved exponential path with this tangent. Equation (3) identifies it with \(H(1/m)\). Now \(L_-(t)=\kappa_\triangle |t|^4+O(|t|^6)\) and \(|t|=\ell/m\); comparison with (4) and the Taylor expansion proves the last identity of (1).

To check the positive sign for every \(m\) in (1), factor \(e^{-\pi|t|^2}\) out of \(C(t)\). The origin term is one. The sum of the absolute values of the remaining terms is at most \(\sum_{a\ne0}e^{-(1-2/m)\pi |a|^2}\), since \(|a|\ge\ell\) and \(|t|=\ell/m\). For \(a=i a_1+j a_2\), \(|a|^2\ge\ell^2(i^2+j^2)/2\). For \(m\ge1000\), \(e^{-(1-2/m)\pi\ell^2/2}<1/6\); the last sum is therefore less than \((1+2\sum_{j\ge1}6^{-j})^2-1<1\). This also certifies selection of the soft branch at the stated threshold.

## 2. Energy and vortex positions for a smooth phase pattern

**Proved.** Fix a real \(C^2\) function \(\phi\) of period one, take \(f_t=e^{i\phi(t/m)}\), and fix a zero \(z_0\) of the primitive reference field. Then
\[
 \lim_{m\to\infty} m^4\delta(f)=D\int_0^1|\phi''(x)|^2\,dx .
 \tag{7}
\]
All \(m^2\) zeros are simple for large \(m\), and can be lifted near \(z_0+r a_1+s a_2\), for \(0\le r,s<m\), with
\[
 z_{r,s}=z_0+r a_1+s a_2+u_r,\qquad
 u_r=-\frac{a_2}{2\pi m}\phi'(r/m)+O_\phi(m^{-2})
 \tag{8}
\]
uniformly in both indices. If \(\phi\in C^3\), then also
\[
 u_{r+1}-u_r=-\frac{a_2}{2\pi m^2}\phi''(r/m)+O_\phi(m^{-3})
 \tag{9}
\]
uniformly with periodic indices. Adding a constant phase and multiplying by any discrete character preserves (7) and translates the reference crystal for (8). The formulas apply at finite, fixed phase amplitude.

For (7), \(B_{nr}(\phi(\cdot/m))\) is an integral of \(\phi''\) over two directed intervals of lengths \(n/m\) and \(r/m\). For fixed \(n,r\), its product with \(m^2\) approaches \(nr\,\phi''(t/m)\) uniformly in \(t\). Its magnitude is bounded by \(n|r|\|\phi''\|_\infty/m^2\) for every \(n,r\). In (2), use \(2(1-\cos y)\le y^2\), the Riemann sums for \(|\phi''|^2\), and summability of \(|a_{nr}|n^2r^2\) to pass to the limit.

For (8), let \(u_0=\sqrt{m^2}\,u_1\) denote the primitive reference field of mean-square one; its global phase can be chosen independent of \(m\). Define \(G(v,z)=(T_{-v a_2}u_0)(z)\), a smooth function of \(v\) of period one, with Fourier coefficients \(g_n(z)\). The local expansion in the proof of \(\texttt{thm:phase-windows}\) gives, after translation by \(-r a_1-s a_2\) and a constant phase, the exact local field \(\sum_n g_n(z)f_{r+n}\). Indeed checking on the character \(e^{2\pi i kt/m}\) gives \(e^{2\pi i kr/m}G(k/m,z)\), and the characters are a basis. On each fixed disk \(B\), integrating four times by parts gives \(\|g_n\|_{L^\infty(B)}\le C_B(1+|n|)^{-4}\). Define for all real \(x\)
\[
 W_m(x,z)=\sum_n g_n(z)e^{i[\phi(x+n/m)-\phi(x)]},\qquad
 v_m(x)=\frac{\phi'(x)}{2\pi m}.
\]
Taylor's bound \(|\phi(x+n/m)-\phi(x)-(n/m)\phi'(x)|\le\|\phi''\|_\infty n^2/(2m^2)\) gives
\[
 \sup_{x\in\mathbb R,\,z\in B}|W_m(x,z)-G(v_m(x),z)|\le C_{\phi,B}/m^2
\]
uniformly on each such disk. The translated reference has a simple zero at \(p_m(x)=z_0-v_m(x)a_2\). On a fixed small disk about this point its modulus is bounded below by \(c\,|z-p_m(x)|\), uniformly for large \(m\), from the simple zero and periodic modulus of \(u_0\). After removing the common Gaussian factor, Rouché's theorem on radius \(K_\phi/m^2\) about \(p_m(x)\) gives a unique zero \(p_m(x)+e_m(x)\) with \(\sup_x|e_m(x)|=O_\phi(m^{-2})\). Translating back gives (8); different reference sites stay separated, and the total number of zeros including multiplicity equals \(m^2\). The local expression has no \(s\)-dependence after the constant phase is removed.

For \(\phi\in C^3\), the same \(O(m^{-2})\) estimate holds for the \(x\)-derivative of \(W_m-G\). For the \(n\)th term subtract the derivatives of the two exponential factors. The difference between their phase derivatives is at most \(\|\phi'''\|_\infty n^2/(2m^2)\). The derivative of the first phase is bounded by \(2\|\phi'\|_\infty\). These two facts and the preceding Taylor bound suffice to sum the derivative errors. Removing the Gaussian on a larger fixed disk and using Cauchy's estimate gives \(O(m^{-2})\) also for the difference of the first holomorphic derivatives. Implicit differentiation at the two simple roots now gives \(e_m'(x)=O_\phi(m^{-2})\): both denominators are uniformly separated from zero; the reference field, its space derivatives and their \(x\)-derivatives are uniformly bounded on the disk, so moving between its two evaluation points costs \(O(m^{-2})\). The uniqueness of the root makes the resulting branches periodic. Apply the mean value estimate on a step \(1/m\) to \(e_m\) and to \(v_m'\) to get (9).

## 3. A global matching threshold for the entire phase family

**Proved.** There are absolute \(c,C>0\) such that whenever \(m\sqrt{\delta(f)}\le c\), all zeros of \(u_f\) can be matched to a single translate of \(A\) on the torus, with every matched point at distance at most \(C m\sqrt{\delta(f)}\). The factor \(m\) is optimal in order even if one is allowed to minimize the root-mean-square distance over every compatible rotation and translation.

For the upper bound use \(S(f)\le (Pq^2)^{-1}\delta(f)\). The unwrapping argument used for (5) applies as soon as \(m\sqrt{S(f)}\) is sufficiently small and gives \(|\eta_t-\bar\eta|\le C m\sqrt{S(f)}\), \(\bar\eta=2\pi k/m\). The exact local expansion above still holds for arbitrary \(f\). Replacing successive unit factors in \(f_{r+n}/f_r\) by \(e^{i\bar\eta}\), telescoping yields
\[
 |f_{r+n}/f_r-e^{in\bar\eta}|\le C |n|m\sqrt{S(f)}
\]
also for negative \(n\). Thus on a fixed disk the local field divided by \(f_r\) approximates the *same* \(G(k/m,z)\) to \(C m\sqrt{S(f)}\) at every site. We may take \(0\le k/m<1\) modulo integers and use a disk covering the compact segment \(z_0-[0,1]a_2\) and a small neighborhood of it. The same simple-zero Rouché estimate, now of radius \(K m\sqrt{S(f)}\), is uniform in \(k/m\). Taking \(c\) small makes these disks disjoint. The zero count again exhausts the divisor. When \(\delta=0\) the sequence is a character and the equality statement is exact.

For sharpness take a nonconstant real periodic \(C^2\) phase in (7)–(8) and \(m=2^j\). Every compatible triangular lattice is \(A\) as a set. In fact \(R^{-1}(ma_1)\in A\) has normalized squared length \(m^2\); the form \(p^2+ps+s^2\) can be even only for even \(p,s\). Dividing by four \(j\) times gives \(R^{-1}(a_1)\in A\) of shortest length, so \(R\) is a symmetry of \(A\). Reduce an arbitrary comparison translation modulo \(A\) to a shortest representative relative to \(z_0\). Since all displacements \(u_r\) are \(O_\phi(m^{-1})\), any minimizing translation must be \(O_\phi(m^{-1})\): the aligned reference achieves this error and every match is bounded below by the distance of that translation to \(A\) minus \(\max|u_r|\). For such a translation each point has its indexed partner as unique nearest site, and those partners already form a bijection. The least squared RMS distance is consequently the variance \(m^{-1}\sum_r|u_r-\bar u|^2\). Equation (8) and \(\int_0^1\phi'=0\) give
\[
 \lim_{j\to\infty}m\inf_{R,t,\mathrm{matching}}\mathrm{RMS}
      =\frac{\ell}{2\pi}\left(\int_0^1|\phi'|^2\right)^{1/2}>0 .
\]
By (7) the deficit is asymptotic to a positive constant times \(m^{-4}\), proving the asserted sharpness and showing that these particular phase fields have a vanishing absolute vortex displacement.

## 4. Energy in terms of a measurable transverse strain

**Proved within the uniform contact-interaction LLL model.** Let \(\bar n\) denote mean particle density and \(g>0\) the two-dimensional coupling in the convention \(E_{\rm int}/|Q|=(g/2)\langle |\Psi|^4\rangle_Q\) with \(\langle|\Psi|^2\rangle_Q=\bar n\). The excess contact energy density is \((g/2)\bar n^2\delta(f)\). The covector that advances the row index by one evaluates to one on \(a_1\) and zero on \(a_2\); its Euclidean length is \(\ell\). The spacing between parallel rows is therefore \(1/\ell\). With \(e_\parallel=a_2/\ell\), the engineering shear of neighboring rows in (9) is
\[
 \gamma_r=\ell\,(u_{r+1}-u_r)\cdot e_\parallel
          =-\frac{\ell^2}{2\pi m^2}\phi''(r/m)+O_\phi(m^{-3}).
\]
For the \(C^3\) profiles of (9), (1) and (7) give the directly comparable formula
\[
 \frac{E_{\rm int}(u_f)-E_{\rm int}(u_1)}{|Q|}
 = C_2\,\frac1m\sum_r\gamma_r^2+o_\phi(m^{-4}),\qquad
 \frac{C_2}{g\bar n^2}=\frac{\kappa_\triangle}{8\pi^2}\simeq0.1191 .
 \tag{10}
\]
Energy here is evaluated after both fields have been normalized to density \(\bar n\). Changing the magnetic length scales row spacing and vortex displacement by the same factor, leaving this engineering strain unchanged. For \(\phi(x)=y\cos(2\pi x)\) with \(y\) fixed, the predicted transverse displacement is \((a_2 y/m)\sin(2\pi r/m)+O_y(m^{-2})\) and \(m^4\delta\to \kappa_\triangle\ell^4 y^2/2\). A joint static test would use the row-resolved vortex positions to form \(\gamma_r\) and the density image to form \(\langle|\Psi|^4\rangle/\bar n^2\) on the same approximately homogeneous region. Trap gradients, boundaries, or excitation of additional modes require their own model before identifying this ratio with (10).

Sonin obtained \(C_2=0.1191\,g\bar n^2\) for an affine distortion of the triangular LLL condensate. In his convention the elastic density for a simple shear is \(C_2\gamma^2\), since the off-diagonal symmetrized strain is \(\gamma/2\). Equation (10) recovers this coefficient for finite-amplitude phase lists with slowly varying spatial shear, including the positions of the individual vortices and the large-cell restricted global stability coefficient. Mode frequencies require dynamics, as in Baym's treatment of vortex-lattice and inertial modes. The experimental work of Schweikhard and coauthors provides context for observing lattices in the rapidly rotating, near-LLL regime. [Sonin, Eqs. (13)–(14)](https://arxiv.org/pdf/cond-mat/0411641#page=3) · [Baym](https://arxiv.org/abs/cond-mat/0308342) · [Schweikhard et al.](https://arxiv.org/abs/cond-mat/0308582)
