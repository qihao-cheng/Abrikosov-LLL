# Interacting magnetic half-plane with a prescribed boundary condition

**Question registered 6 December 2026.** Specify the magnetic boundary condition and the allowed variations before defining a surface energy. Determine a nonzero coefficient for a boundary problem with a quartic interaction, and distinguish its area/perimeter normalization, field regime and state space from a passive crop of a bulk triangular state. A controlled asymptotic for an unfrozen minimization with a quantitative remainder or matching upper and lower bounds is a successful result. A restricted trial coefficient alone is insufficient to identify the unrestricted coefficient. If the purely lowest-Landau-level constraint is incompatible with a proposed physical boundary condition, record the obstruction and the minimal required change of model.

## The model and the coefficient

Let \(t>0\) be the inward normal distance and \(0<s<L\) the tangential coordinate, in magnetic lengths. Use uniform field of magnitude one and Landau gauge with covariant tangential momentum \(-i\partial_s-t\). Prescribe twist \(\psi(s+L,t)=e^{i\vartheta}\psi(s,t)\), \(\vartheta\in\mathbb R\). At the sample wall impose the vacuum magnetic Neumann condition \(\partial_t\psi(s,0)=0\) as the natural boundary condition of the following quadratic form. The magnetic field is prescribed and independent of the order parameter. For a fixed quartic coupling \(g>0\), minimize over all complex finite-form-energy fields in \(L^2\cap L^4\)
\[
 {\cal E}_{L,\vartheta}(\psi)=\int_0^L\!\int_0^\infty
  \big\{|\partial_t\psi|^2+|(-i\partial_s-t)\psi|^2
          -\mu|\psi|^2+\tfrac g2|\psi|^4\big\}\,dt\,ds.
 \tag{1}
\]
The energy of the normal bulk \(\psi=0\) is the reference. Write \(e_L=L^{-1}\inf_\psi{\cal E}_{L,\vartheta}\). On the half-line, with Neumann condition at zero, let \(H_k=-d^2/dt^2+(t-k)^2\), \(\lambda(k)=\min\operatorname{spec} H_k\), \(k_0=\arg\min_k\lambda(k)\) and \(\Theta_0=\lambda(k_0)\). The regime \(\Theta_0<\mu<1\) corresponds to a superconducting surface next to a normal bulk.

**Theorem (proved, fixed-field model).** As \(L\to\infty\), uniformly in the imposed twist, \(e_L\to e(\mu,g)\), where
\[
 e(\mu,g)=\min_{k\in\mathbb R,\, f\in H^1(\mathbb R_+),\,tf\in L^2}
  \int_0^\infty \big\{|f'|^2+[(t-k)^2-\mu]|f|^2+\tfrac g2|f|^4\big\}\,dt .
 \tag{2}
\]
For any minimizing pair \(k_*,f_*\) in (2),
\[
 0\le e_L-e(\mu,g)\le \pi^2\|f_*\|_2^2/L^2 .
 \tag{3}
\]
Equality \(e_L=e\) holds at every \(L\) for the matched twist \(k_*L\bmod 2\pi\). With \(\epsilon=\mu-\Theta_0\downarrow0\), the coefficient and its first correction are
\[
 e(\Theta_0+\epsilon,g)=-g^{-1}
       [A_2\epsilon^2+A_3\epsilon^3+O(\epsilon^4)],\qquad
 k_*=k_0-\frac{I'}{2\lambda'' I}\epsilon+O(\epsilon^2).
 \tag{4}
\]
Here and below \(g>0\) rescales the whole infimum exactly by \(1/g\). The powers and coefficients in (4) refer to the thermodynamic limit in (2). Equation (3) controls the finite-circumference correction if the limits are taken together.

For the normalized positive eigenfunction \(\phi_k\) of \(H_k\), put \(I(k)=\int\phi_k^4\). In the next display evaluate \(\phi,I,I',\lambda''\) at \(k_0\), set \(Q=1-|\phi\rangle\langle\phi|\), and invert on \(\phi^\perp\):
\[
 {\cal B}=\big\langle Q\phi^3,(H_{k_0}-\Theta_0)^{-1}_{\perp}Q\phi^3\big\rangle,
 \qquad A_2=\frac{1}{2I},\qquad
 A_3=\frac{{\cal B}}{I^3}+\frac{(I')^2}{8\lambda'' I^3}.
 \tag{5}
\]
The first cubic term is the gain from adjusting the transverse density profile. The second comes from letting the preferred tangential wave number vary. A wave frozen to the linear eigenfunction and wave number captures only the quadratic term.

|Quantity|Numerical evaluation|
|---|---:|
|\(\Theta_0,\ k_0\)|\(0.5901061250,\ 0.7681836531\)|
|\(I,\ I',\ \lambda''\)|\(0.5843856566,\ -0.3098871179,\ 1.171025801\)|
|\(A_2\)|\(0.8555993707\)|
|profile and wave-number parts of \(A_3\)|\(0.0733509338,\ 0.0513631856\)|
|\(A_3,\ -I'/(2\lambda'' I)\)|\(0.1247141194,\ 0.2264162096\)|

The flat-wall one-dimensional surface model and the reduction using a positive cost function belong to the established Ginzburg–Landau theory of surface superconductivity. The proof below gives the flat version directly with a twist, states the physical units and expands both minimizations to cubic order. The decimals are numerical evaluations of (5). See [Correggi and Rougerie](https://arxiv.org/abs/1406.2259) and [Correggi, Devanarayanan and Rougerie](https://arxiv.org/abs/1706.00654).

## From all two-dimensional variations to the half-line

The half-line oscillator has compact resolvent and simple positive ground state by one-dimensional Sturm theory. Its eigenpair depends analytically on \(k\) locally, since the family has common Neumann domain and an isolated simple eigenvalue. Differentiating the eigenvalue gives \(\lambda'=-2\int(t-k)\phi_k^2\). Integrating its real eigenvalue equation against \(\phi_k'\) gives
\[
 \lambda'(k)=(k^2-\lambda(k))\phi_k(0)^2.
 \tag{6}
\]
At \(k=0\) the even oscillator has energy one. At \(k<0\), \(\lambda'<0\); at \(k>0\) the unrestricted form trial \(e^{-(t-k)^2/2}\) has quotient strictly below one (the integrated numerator minus its squared norm is \(-k e^{-k^2}\)). Every zero of \(k^2-\lambda(k)\) with \(k>0\) is therefore an upwards crossing of derivative \(2k\), and there is exactly one such zero between 0 and 1. Hence \(k_0^2=\Theta_0\), \(\lambda''(k_0)=2k_0\phi(0)^2>0\). Moreover \(\lambda(k)\to1\) as \(k\to+\infty\): split functions by a smooth quadratic partition of unity between \(t=k/3\) and \(t=k/2\) with derivative bound \(C/k\). The piece supported in \(t\le k/2\) has potential at least \(k^2/4\); the other extends by zero to a whole-line oscillator of bottom one. The derivative error in the quadratic form is at most \(C/k^2\) times the squared norm. For \(k\to-\infty\) the potential itself tends to infinity uniformly.

In (2) a small multiple of \(\phi_{k_0}\) has negative energy. Every negative competitor has \(\lambda(k)<\mu<1\), hence \(k\) is confined to a compact set. One may replace \(f\) by \(\min(|f|,\sqrt{\mu/g})\): both the derivative term and the potential plus quartic term decrease under the truncation. For bounded \(k\), split the mass at \(t=T\) with \((T-|k|)^2>2\mu\). The mass inside is now uniformly bounded and the tail is controlled by the oscillator potential, giving a uniform bound on \(H^1\) and \(\|tf\|_2\) along a minimizing sequence. Compactness locally and small \(L^2\) tails yield a minimizer \(f\), strictly positive by the ordinary differential equation, satisfying
\[
 H_k f+g f^3=\mu f,\qquad f'(0)=0,\qquad
 \int_0^\infty (t-k)f^2=0 .
 \tag{7}
\]
The last equation is stationarity in \(k\); in particular \(k>0\). Define \(F(t)=2\int_0^t (r-k)f(r)^2dr\). Then \(F(0)=F(\infty)=0\) and \(F\le0\). We need \(K=f^2+F\ge0\). The differential equation gives
\[
 [e^{-(t-k)^2/2}(f'+(t-k)f)]'
 =(1-\mu+g f^2)e^{-(t-k)^2/2} f>0.
\]
The quantity being differentiated tends to zero along a sequence since \(f',(t-k)f\in L^2\). It is therefore negative. Thus \(K'=2f[f'+(t-k)f]<0\); \(K(\infty)=0\) since \(f\in H^1(\mathbb R_+)\). This proves the required inequality.

For a smooth twisted competitor compactly supported in \(t\) factor \(\psi=e^{iks}f(t)w(s,t)\). Let \(j_s=\operatorname{Im}(\bar w\partial_sw)\) and \(j_t=\operatorname{Im}(\bar w\partial_tw)\). Integration by parts using (7) gives the exact difference from \(Le\):
\[
 {\cal E}_{L,\vartheta}(\psi)-Le
 =\int \left\{f^2|\nabla w|^2-F'j_s+
                      \tfrac g2 f^4(1-|w|^2)^2\right\}.
\]
The currents are periodic for any twist. Integrating in \(t,s\) changes the middle term to the integral of \(2F\operatorname{Im}(\partial_t\bar w\,\partial_s w)\). It is bounded below by \(-|F|\,|\nabla w|^2\) in the integral. This proves the lower bound in (3) since \(f^2-|F|=K\ge0\). Density follows by cutting off in \(t\) in the magnetic form norm and in \(L^4\), then smoothing locally on the twisted cylinder with free trace at the wall. For the upper bound choose \(k_L=(\vartheta+2\pi m)/L\) nearest \(k\) and the trial \(e^{ik_Ls}f(t)\). The linear momentum variation vanishes by (7), leaving exactly \((k_L-k)^2\|f\|^2\) per unit length. This proves (2) and (3).

## Expansion near surface nucleation

Rescale \(f\) by \(g^{-1/2}\) to set \(g=1\). For a minimizing pair and small \(\epsilon\), \(\lambda(k)<\Theta_0+\epsilon\) forces \(k=k_0+O(\sqrt\epsilon)\) by (6) and the unique strict minimum. Put \(\sigma=\mu-\lambda(k)\). At a nonzero profile, (7) with \(h=f/\|f\|_2\) implies
\[
 \|f\|_2^2\,\|h\|_4^4
   =\mu-\langle h,H_k h\rangle \le \sigma .
\]
The normalized \(h\) has bounded second moment uniformly in \(k\) since its oscillator energy is at most \(\mu\). Some fixed interval therefore carries at least half its \(L^2\) mass and \(\|h\|_4^4\ge c>0\). It follows that \(\|f\|_2=O(\sqrt{\sigma})\); (7) gives the same bound in \(H^1\), then in \(L^\infty\) by one-dimensional embedding, and finally in the graph norm of \(H_k\) by the equation. Thus every nonzero global minimizer is on the small branch described next.

Choose \(f=a\phi_k+w\) with real \(a>0\), \(w\perp\phi_k\). On that orthogonal space the derivative of (7) in \(w\) is invertible at \(a=\sigma=0\) by the spectral gap. The analytic implicit function theorem in the oscillator graph domain gives
\[
 w=-a^3(H_k-\lambda(k))^{-1}_{\perp}Q_k\phi_k^3+
         O(|a|^3|\sigma|+|a|^5).
\]
All estimates here are uniform on a compact neighborhood of \(k_0\). Indeed one may identify the varying orthogonal complements using the analytic rank-one projections there, while the cubic map from the common graph domain into \(L^2\) is analytic by the \(H^1\) bound. Substituting into the energy gives
\[
 -\sigma a^2+\tfrac12 I(k)a^4-{\cal B}(k)a^6+
           O(|\sigma|a^6+a^8),
\]
where \(\mathcal B(k)\) is (5) evaluated at \(k\). The energy is analytic and even in \(a\). The nonzero critical amplitude satisfies \(a^2=\sigma/I(k)+O(\sigma^2)\) by the implicit function theorem after dividing the amplitude equation by \(2a\). Substitution yields the analytic reduced energy
\[
 e_k=-\sigma^2 J(k,\sigma),\qquad
 J(k,\sigma)=\tfrac1{2I(k)}+
       \sigma\,{\cal B}(k)/I(k)^3+O(\sigma^2).
 \tag{8}
\]
Optimizing \(k\) gives \(\lambda'(k)[2J+\sigma J_\sigma]=\sigma J_k\), with the right-hand derivative at fixed \(\sigma\). Its \(k\) derivative on the left minus right at \((k_0,\epsilon=0)\), on inserting \(\sigma=\Theta_0+\epsilon-\lambda(k)\), is \(\lambda''/I>0\). The local implicit branch covers every global minimizer. Therefore
\(k-k_0=-\epsilon I'/(2\lambda''I)+O(\epsilon^2)\). In (8), writing \(x=k-k_0\), the \(x\)-dependent part to cubic order is \(\epsilon\lambda''x^2/(2I)+\epsilon^2I'x/(2I^2)\). Its minimum contributes \(-\epsilon^3(I')^2/(8\lambda''I^3)\). This proves (4)–(5).

## Observable units and independent numerical checks

Take a physical fixed-induction GL functional per film thickness with gradient coefficient \(K_{\rm GL}=\hbar^2/(2m_*)\), negative quadratic coefficient \(-|a|\), positive quartic coefficient \(\beta_{\rm GL}/2\), and pair charge magnitude \(|q|\). Put \(\ell_B=\sqrt{\hbar/(|q|B)}\). Rescale length by \(\ell_B\) and the order parameter by \(\sqrt{K_{\rm GL}/(\beta_{\rm GL}\ell_B^2)}\). Then \(g=1\), \(\mu=|a|\ell_B^2/K_{\rm GL}=B_{c2}/B\), and the **energy per physical boundary length per film thickness** is
\[
 \gamma_{\rm edge}(B)=\frac{K_{\rm GL}^2}{\beta_{\rm GL}\ell_B^3}\,
           e(B_{c2}/B,1),\qquad
 B_{c2}<B<B_{c3}=B_{c2}/\Theta_0 .
\]
Equation (4) gives its onset as \(B\uparrow B_{c3}\). The density profile is \(g|f(t)|^2=\epsilon\,\phi(t)^2/I+O(\epsilon^2)\) uniformly in \(t\), by the graph-domain bounds and the shift \(k_*-k_0=O(\epsilon)\). In this gauge the dimensionless momentum current density along the wall is proportional to \((k_*-t)|f(t)|^2\). Its sign changes at the measurable depth \(\ell_B[k_0+0.2264162\,\epsilon+O(\epsilon^2)]\); (7) makes its total integral zero. The normalization of \(\gamma_{\rm edge}\) involves the material coefficients, so the two dimensionless numbers in (4) alone are insufficient to predict energy in SI units.

For reproducibility, [edge-spectrum.py](edge-spectrum.py) solves the ground band using the decaying parabolic cylinder function
\(\phi(t)\propto D_{(k_0^2-1)/2}(\sqrt2(t-k_0))\) and \(D'_{(k_0^2-1)/2}(-\sqrt2 k_0)=0\). The derivative of the spectral index vanishes at the optimum. Differentiating the translate and its norm gives \(\partial_k\phi|_{k_0}=-\phi'-\phi(0)^2\phi/2\), hence \(I'=\phi(0)^4-2\phi(0)^2 I\). For the resolvent put \(w=\phi h\); its equation is \(-(\phi^2h')'=\phi^4-I\phi^2\). Integrating with \(h'(0)=0\) and using the zero integral of its source gives
\[
 {\cal B}=\int_0^\infty\frac{1}{\phi(t)^2}
       \left(\int_t^\infty [\phi(r)^4-I\phi(r)^2]\,dr\right)^2\,dt .
\]
The numerical quadrature checks two grids and cutoffs. An independent nonlinear boundary-value solve imposes the Neumann condition, mass normalization for \(h=f/\|f\|_2\), and \(\int(t-k)h^2=0\), with both \(k\) and \(\|f\|_2^2\) as unknowns. For \(\epsilon=.04,.02,.01,.005,.0025\), the values of \([ -e-A_2\epsilon^2]/\epsilon^3\) are \(0.1251691,0.1249427,0.1248287,0.1247715,0.1247428\), approaching \(A_3\). Direct integration of the nonlinear energy and the identity \(e=-\tfrac12\int f^4\) agree within \(3\times10^{-14}\) on these grids. See [data](edge-spectrum.json). These numerical checks are independent of the proof of the expansion and do not give interval-certified decimal digits.

## Why a hard wall changes the lowest-Landau-level model

There is a direct consistency test. In the gauge of (1), an exact bulk LLL mode satisfies \((\partial_t+i\partial_s+t)\psi=0\), so its twisted Fourier modes have the form \(c_m e^{ik_m s}e^{-(t-k_m)^2/2}\), \(k_m=(2\pi m+\vartheta)/L\). With a strong magnetic Robin condition \(-\partial_t\psi+\gamma\psi=0\) at \(t=0\), \((\gamma-k_m)c_m=0\) for every \(m\). Only the \(k_m=\gamma\) mode survives when the twist permits it. A Dirichlet wall kills all modes. In particular a triangular bulk LLL solution satisfying one of these strong boundary conditions along a complete straight wall cannot be used as an admissible bulk reference. For the vacuum Neumann wall (\(\gamma=0\)) the surviving Gaussian, if present, has transverse energy one, while the actual linear threshold of (1) is \(\Theta_0<1\). Imposing the bulk projection first would therefore lose the edge nucleation altogether. Equations (1)–(5) keep the modes required by that physical boundary.

The original manuscript's disk infimum lets an entire field vary with the measurement radius. Its bulk is triangular. Equations (1)–(5) solve the insulating flat sample edge with normal bulk, in a different field interval. A wall against an ordered Abrikosov bulk below \(B_{c2}\) requires subtracting that bulk energy, matching an interior crystal with a specified orientation or minimizing over orientations, and permitting boundary layer mixing with higher Landau levels. The calculation here supplies a distinct sample-edge coefficient and a useful control case. It does not evaluate the triangular-bulk or window coefficient by changing their interpretation.
