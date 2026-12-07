# Exact leading surface coefficient for a broad rotating-BEC optical wall

**Question and criterion.** For the logistic wall of height \(2\mu\), determine the minimized surface grand potential per unit length as the wall width \(w\) grows, with the near-wall LLL field free to rearrange. A matching lower bound must hold for every admissible complex coefficient sequence. Trial estimates and a numerical fit alone establish only an upper bound and numerical evidence, respectively.

## Statement

Use dimensionless units \(g=\bar n=A_v=1\), with \(A_v\) the area per vortex. Fix a tangential period \(T=MP\), with \(M\) a positive integer and \(P=\ell\) or \(\sqrt3\ell\), where \(\ell=(2/\sqrt3)^{1/2}\). Let \(\Theta\) denote the exact triangular Abrikosov ratio, \(\mu=\Theta\), and put
\[
    V_w(y)=\mu(1-\tanh(y/(2w))),\quad
    h(y)=\mu-V_w(y),\quad H=w\log(2+w).
\]
Use the half-cylinder of [wall-results.md](wall-results.md). More explicitly, \(u=2^{1/4}T^{-1/2}\sum_j c_j e^{-2\pi i y_j x-\pi(y-y_j)^2}\), where \(y_j=(j+M\zeta)/T,\ 0\le\zeta\le1\). The coefficients for \(j<-M\lceil HP\rceil\) vanish; those for \(j>M\lceil HP\rceil\) equal the bulk triangular coefficients \(d_{Mk}=\sqrt M e^{i\pi k^2/2}\), \(d_j=0\) for \(M\nmid j\). All other complex coefficients are unrestricted. The bulk has mean density one. Denote by \(s_{P,M}(w)\) the infimum of the bulk-subtracted integral of \(|u|^4/2-h|u|^2\) per unit length, with dividing line \(y=0\), bulk grand density \(e_b=-\Theta/2\), and spatial distant cutoff averaged over a bulk period as in the linked note.

**Theorem, upper bound proved; lower bound conditional.** For fixed \(P,M\) and all sufficiently large \(w\),
\[
   \Theta w-C_{P,M}\sqrt{w\log(2+w)}
       \ \le\ s_{P,M}(w)\ \le\ \Theta w+C_{P,M}.
\]
The lower bound assumes that there are \(C,R_0>0\) such that every LLL section on a disk \(B_R\), \(R\ge R_0\), obeys
\[
 \fint_{B_R}|u|^4\ge(\Theta-C/R)
                   \left(\fint_{B_R}|u|^2\right)^2. \tag{D}
\]
The disk theorem of the manuscript derives this input under its upstream Gaussian-certificate hypothesis (G). The upper bound uses only the triangular section and its cell average. In particular, assuming (D), the leading physical line energy in this family is \(g\bar n^2\Theta w_{\rm phys}+o(w_{\rm phys})\). The coordinate \(w_{\rm phys}\) is the logistic scale length, not the 10–90 percent wall width. The estimate is for fixed \(T/\sqrt{A_v}\), growing normal relaxation width \(H\sqrt{A_v}\), and a step height fixed at \(2g\bar n\Theta\). It does not compute the angular splitting of the subleading microscopic term.

## Proof of the upper bound

It suffices to use the primitive period and embed its admissible section at period \(MP\) by \(c_{Mj}=\sqrt M c_j^{(1)}\), all other coefficients zero. Take registry zero. Consider \(c_j=b_jA(j/P)\), \(b_j=e^{i\pi j^2/2}\), where \(0\le A\le1\) is nondecreasing, zero on \(y<0\) and one for \(y>H\). The integrated square amplitude of a single orbital is \(1/P\). Replacing its Gaussian expectation of \(h\) by \(h(j/P)\) costs \(O_P(1)\) in total, uniformly in \(w\). In fact, for any shift \(s\), the sum over rows of \(|h(j/P+s)-h(j/P)|\) is bounded by \((P|s|+1)\operatorname{Var}(h)\): each interval of length \(|s|\) contributes its variation and the overlap multiplicity is at most \(P|s|+1\). Integrate this bound against the normalized Gaussian.

Write \(A_j=A(j/P)\). In the pair coefficient \(Q_{2r+\epsilon}\), \(\epsilon=0,1\), consider the term with indices \(r+k,r+\epsilon-k\). Replacing \(A_{r+k}A_{r+\epsilon-k}\) by \(A_r^2\) gives an error in absolute value bounded by
\[
 |A_{r+k}-A_r|+|A_{r+\epsilon-k}-A_r|.
\]
Its sum over all \(r\) is at most \(|k|+|\epsilon-k|\) by monotonicity. The Gaussian pair weight is \(e^{-\pi(2k-\epsilon)^2/(2P^2)}\). Summing over \(k,\epsilon\) gives an \(O_P(1)\) bound for the sum of the absolute errors in \(Q\). The pair coefficients are uniformly bounded, so the same bound holds for their squared moduli. Translating both bulk indices by \(r\) changes every summand in \(Q_\epsilon(b)\) by the same unit phase, since \(b_{j+r}b_{l+r}/(b_jb_l)=e^{i\pi(r(j+l)+r^2)}\). As \((|Q_0(b)|^2+|Q_1(b)|^2)/P=\Theta\), the quartic contribution after bulk subtraction equals the corresponding Riemann sum of \((\Theta/2)A^4\), up to \(O_P(1)\). The half-row offsets of the geometric bulk subtraction are bounded constants independent of \(w\), by the explicit formula in [wall-results.md](wall-results.md).

Assembling the terms, the energy is
\[
  \sigma=\int_{\mathbb R}
   \left[\tfrac{\Theta}{2}A(y)^4-h(y) A(y)^2+
        \tfrac{\Theta}{2}\mathbf1_{y>0}\right]dy+O_P(1).
\]
Indeed the Riemann-sum error for each renormalized integrand of bounded variation on mesh \(1/P\) is at most its total variation divided by \(P\). Here the variation bound is uniform, by boundedness and monotonicity of both factors and by the single reference step. Choose \(A^2=(h/\Theta)_+\) for \(y\le H\), and \(A=1\) for \(y>H\). The pointwise minimum of \(\Theta a^2/2-ha\) over densities \(a\ge0\) equals \(-h_+^2/(2\Theta)\). The cost of replacing the optimal density by one past \(H\) is \(O(w e^{-2H/w})\), by the completed square. Thus
\[
 \int_0^\infty \frac{\Theta}{2}\,[1-\tanh^2(y/(2w))]\,dy=\Theta w,
\]
which proves the upper bound.

## Proof of the lower bound

Write \(\rho=|u|^2\) and use \(\int_I f\) below for the integral in \(y\in I\) of the \(x\)-average. All constants in the sequel may depend on \(P,M,\Theta\) and the constants in (D). They are uniform in registry, \(w\), and the free coefficients. We may restrict to \(\sigma\le 2\Theta w\) for large \(w\), by the upper bound.

**1. Coercivity and tails.** Put \(A=\max(1,\sqrt M,\max_j|c_j|)\) and let \(u_b\) be the infinite bulk section with the same registry. For \(s\ge1\), outside \(|y|\le H+C_0+s\), the exterior field \(u\), respectively the interior difference \(u-u_b\), has absolute value at most \(C A e^{-c s^2}\). Here \(C_0\) accounts for rounding the last row and shifting the registry. On either side this follows by summing the half-line Gaussian tail of lattice spacing \(1/T\); the infinite interior coefficients agree precisely. The bulk field is uniformly bounded. Take
\[
    Y_0=H+C_0+C_1(1+\sqrt{\log(2+A)}).
\]
With \(C_1\) sufficiently large the differences just estimated, to powers \(1,2,3,4\), have integrals \(O(1)\) beyond \(Y_0\) on either side, uniformly in \(A\). On the positive side the extra potential \(V_w\rho\) is nonnegative, and the unperturbed bulk density \(\langle |u_b|^4/2-\mu|u_b|^2\rangle_x-e_b\) is periodic of zero mean with bounded primitive. On the negative side \(h\le0\) makes the grand density nonnegative. Therefore for \(Y\ge Y_0\),
\[
 \sigma\ge \int_{[-Y,Y]}(\rho^2/2-h\rho)+\Theta Y/2-C . \tag{1}
\]
The bounded term includes the phase at the distant spatial cutoff.

Since \(\rho^2/2-h\rho\ge \rho^2/4-\mu^2\), taking \(Y=Y_0\) in (1) gives \(\int_{[-Y_0,Y_0]}\rho^2\le C(w+Y_0)\). If the largest coefficient is a free one, the unit normal interval centered at its guiding centre lies inside this window after enlarging \(C_0\). Orthogonality in \(x\) gives
\[
   \langle\rho\rangle_x=\frac{\sqrt2}{T}\sum_j |c_j|^2 e^{-2\pi(y-y_j)^2}.
\]
Keeping this term and using \(\langle\rho^2\rangle_x\ge \langle\rho\rangle_x^2\) shows \(A^4\le C(w+H+1+\sqrt{\log(2+A)})\). The same inequality holds when the fixed bulk coefficients realize the maximum. Absorbing the logarithm yields \(A\le C(1+H)^{1/4}\). It follows that for \(R=\sqrt H\) and
\[
    Y=H+C_0+C_2(1+\sqrt{\log(2+H)})+2R
\]
the fields and densities are uniformly bounded in the two collars of thickness \(2R\) centered at \(\pm Y\). On \([-Y,Y]\), (1) gives the integral bounds \(\int\rho^2\le CH\), \(\int\rho\le CH\), the latter by Cauchy–Schwarz.

**2. Local disk inequalities.** Extend the cylinder field quasiperiodically across the plane. Its modulus and the energy density are periodic in \(x\), and magnetic gauge changes on disks preserve \(\rho\). Write \(\kappa_R=\mathbf1_{B_R}/(\pi R^2)\), \(m_R=\kappa_R*\rho,\ q_R=\kappa_R*\rho^2\), and \(I=[-Y,Y]\). Condition (D) gives \(q_R\ge(\Theta-C/R)m_R^2\) at every centre. Fubini and periodicity in \(x\) imply
\[
 \left|\int_I(q_R-\rho^2)\right|\le CR,\qquad
 \left|\int_I(h m_R-h\rho)\right|\le C(R+H R^2/w^2). \tag{2}
\]
For the first bound the difference is confined, after transferring the convolution to \(\mathbf1_I\), to the collars of total length \(O(R)\), where the density is bounded. For the second, transfer it to \(h\mathbf1_I\). The collars again cost \(O(R)\), since \(h\) is bounded. On the remaining interior \(|\kappa_R*h-h|\le CR^2\|h''\|_\infty\le CR^2/w^2\), by symmetry of the disk and Taylor's theorem. Multiply by the preceding integrated mass bound to get (2).

**3. Minimize the local density.** For \(R\) sufficiently large and \(m_R\ge0\), completing the square in \((\Theta-C/R)m_R^2/2-hm_R\) gives a lower bound \(-h_+^2/(2(\Theta-C/R))\). Replacing the denominator by \(\Theta\) costs \(O(Y/R)\) after integration over \(I\). Combining (1) and (2), and adding back the reference \(\Theta Y/2\), gives the pointwise Thomas–Fermi energy integrated over \(I\), less \(O(R+HR^2/w^2+Y/R)\). The omitted positive tail of that Thomas–Fermi integrand beyond \(Y\) is \(O(w e^{-Y/w})=O(1)\), and its negative-side value is zero. As \(R=\sqrt H\), the error is \(O(\sqrt H+H^2/w^2)=O(\sqrt H)\) for large \(w\). This proves the claim.

## Scope and review

The proof allows arbitrary complex changes of the edge coefficients in the whole indicated band and optimization of the normal registry. Neither orientation nor a prescribed density envelope is imposed in the lower bound beyond the exterior clamps. The subleading width dependence contains the orientation splitting seen in the simulations; this bound gives neither its sign nor its coefficient. Constants may deteriorate as the tangential period grows. Allowing the relaxation width to tend to infinity arbitrarily fast at fixed \(w\) requires a lower bound for distant defects with cost uniform in that width.

**AI review.** A separate agent checked the disk inequality input, the collar contribution, the periodic primitive at the distant cutoff, the \(\int\rho=O(H)\) step, and the \(O(\log^2w)\) convolution error. This does not constitute independent non-GPT review.
