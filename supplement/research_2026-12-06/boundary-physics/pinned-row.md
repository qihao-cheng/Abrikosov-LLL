# The energy and penetration depth of a displaced vortex row

**Scope.** A line of strong position pins lies inside a homogeneous contact-interaction LLL crystal, with crystal on both sides. The prescribed objects are the zeros of the order parameter. The rest of the field can relax. This boundary experiment and a wall that separates the condensate from vacuum impose distinct constraints. The statements below concern static linear response with amplitude taken to zero first. All lengths use unit area per vortex.

## Result

Let \(A=\mathbb Za_1+\mathbb Za_2\), \(a_1=\ell(1,0)\), \(a_2=(\ell/2,1/\ell)\), \(\ell^2=2/\sqrt3\). Use a rectangular torus of sides \(L=M\ell,\ W=2H/\ell\), with positive integers \(M,H\). Fix the holonomy for which a triangular field has zeros at \(A\). Normalize the mean density to \(\bar n\). The contact energy is \(E=(g/2)\int |\Psi|^4\), \(g>0\). At \(d=0\) put \(E_0=(g/2)\bar n^2 LW\Theta\), where \(\Theta=\sum_{a\in A}e^{-\pi|a|^2}\). For \(p=j/L\), \(0<p<1/(2\ell)\), \(K=2\pi p\), prescribe the zeros
\[
 x_i+d\,e\cos(K i\ell),\qquad x_i=(i\ell,0),\quad 0\le i<M ,
\]
for a real unit vector \(e=(e_x,e_y)\). Minimize over the local branch through the reference field. Write \(\mathcal S_{L,W,p}(e)=\lim_{d\to0}(E(d)-E_0)/(Ld^2)\).

**Theorem (microscopic linear response).** Put
\[
 \kappa=\pi^4\sum_{a\in A}|a|^4e^{-\pi|a|^2}-\pi^2\Theta,\qquad
 C_2=\frac{g\bar n^2\kappa}{8\pi^2}.
\]
If \(p\downarrow0\) and \(Wp\to\infty\), then
\[
 \frac{\mathcal S_{L,W,p}(e)}{2C_2 K}\longrightarrow 1 .
\]
If \(Wp\to c\in(0,\infty)\), put \(a=\pi c\). The limit of the same ratio is
\[
 \frac{e_x^2}{\coth a-a\,\mathrm{csch}^2a}+
 \frac{e_y^2}{\coth a+a\,\mathrm{csch}^2a}.
\]
At each finite cell the same conclusions use the **global** constrained minimum if one assumes the manuscript's Gaussian hypothesis (G). The local result requires only the microscopic Hessian theorem and its direct lattice estimates.

For the wide sample, \(e=(1,0)\), let \(y\) be the height of another crystal row, and \(x\) an unperturbed vortex coordinate on it. For sequences with \(Ky\) bounded the linearized displacement divided by \(d\) has asymptotic form
\[
 \left((1-|Ky|)e^{-|Ky|}\cos(Kx),\
               Ky\,e^{-|Ky|}\sin(Kx)\right)+o(1).
\]
Thus the tangential Fourier component reverses sign at one decay length \(\lambda/(2\pi)\), where \(\lambda=1/p\). The normal response is in spatial quadrature. A generalized tangential force per length \(f\cos(Kx)\) conjugate to the same displacement does work \(fd/2\) per unit length; on the wide-sample branch the displacement susceptibility is \(d/f\sim1/(8C_2K)\). Here \(f\) is a force applied to the vortices. Converting the strength of a particular optical potential to \(f\) additionally requires its density matrix element.

## Derivation from the microscopic modes

Use primitive mean-square-one field \(U=e^{-\pi|z|^2/2}F(z)\), \(F(0)=0,\ F'(0)\ne0\), and its magnetic translates \(T_t U(z)=e^{i\pi \operatorname{Im}(z\bar t)}U(z-t)\). On the compatible large torus they provide an orthonormal basis for the area-average inner product, labeled by \(t\in J\Lambda^*/A\), \(J(x,y)=(-y,x)\). Let \(z\) encode position as its two real coordinates in one complex number. The derivative of the zero at the origin along \(T_tU\) is
\[
 d(t)=-U(-t)/F'(0)=t+O(|t|^2).
\]
At a lattice site \(x_i\), an additional character \(e^{2\pi i q\cdot x_i}\) occurs when \(t=-Jq\). This follows by dividing the magnetic translation law of \(T_tU\) by that of the derivative of \(U\) at its zero. Both the derivative and its phase enter this formula.

At the given horizontal frequency choose \(q=(p,\eta)\), \(\eta=n/W\) in \([-\ell/2,\ell/2)\). These are distinct cosets including every label with this horizontal character: the primitive reciprocal basis is \((1/\ell,-\ell/2),(0,\ell)\). The negative-horizontal cosets pair with them and are distinct. In the pair put \(z=(c_t,\overline{c_{-t}})^T\). Write \(B\) for the complex \(2\times2\) matrix taking \(z\) to the positive-frequency coefficient of the real two-component displacement. Its rows are
\[
 B_1=\tfrac12(d(t),\overline{d(-t)}),\qquad
 B_2=\tfrac1{2i}(d(t),-\overline{d(-t)}).
\]
For a tangent vector \(w\), let its dimensionless energy be the coefficient of \(s^2\) in \(\beta(U+sw)\). This normalization accounts for the density constraint. The manuscript's magnetic Bloch calculation gives the pair matrix
\[
 M_t=\begin{pmatrix} 4S(t)-2\Theta&2C(t)\\2\overline{C(t)}&4S(t)-2\Theta\end{pmatrix},\quad
 S(t)=\sum_a e^{-\pi|a+t|^2},\quad C(t)=\sum_a e^{-\pi|a+t|^2+2\pi i\,a\wedge t}
\]
with \(a\in A\), \(a\wedge t=a_xt_y-a_yt_x\). Indeed the contribution coupling the two amplitudes is \(4\operatorname{Re}(\overline{C(t)}c_tc_{-t})\). The omitted horizontal sectors have positive energy. The row constraint in the positive sector is \(\sum_\eta Bz=b\) with \(b=e/2\) for unit amplitude. Its sharp energy is \(b^*G^{-1}b\), where \(G=\sum_\eta BM_t^{-1}B^*\). Completing the square gives the minimizing coefficients \(z=M_t^{-1}B^*G^{-1}b\).

These linear constraints give the actual second variation of constrained minima. At the unperturbed sites the map from the field to all row zeros is a real submersion: in each horizontal character choose an available \(t\ne0\); then \(d(t)\ne0\), since \(U\) vanishes exactly at \(A\). A full complex coefficient controls this complex zero Fourier component. For the horizontal zero character a nonzero vertical frequency is available since \(W\ell=2H\ge2\). The implicit function theorem provides a local constrained manifold and lifts every feasible tangent to the prescribed path. After removing constant phase the Hessian is positive definite in a fixed cell, giving a local minimizing branch and the quadratic coefficient above. Under (G) all global minimizers without pins are triangular. At zero drive a compatible triangular zero set through \(0\) and \(a_1\) must be \(A\) because \(a_1\) has shortest possible length. Its divisor at fixed holonomy determines the ray. Compactness therefore forces global constrained minimizers to approach that unique branch as \(d\to0\) in each finite cell.

Near \(t=0\) the small eigenvalue of \(M_t\) is \(\kappa |t|^4+O(|t|^6)\) and the other stays positive. The phase of \(C(t)\) is \(O(|t|^6)\) by sixfold symmetry. Hence the soft normalized eigenvector tends to \((1,-1)/\sqrt2\) with error \(O(|t|^6)\). Its displacement is \((t_x,t_y)^T/\sqrt2+O(|t|^2)\). In operator norm
\[
 BM_t^{-1}B^*=\frac{(Jq)(Jq)^T}{2\kappa |q|^4}+O(|q|^{-1}).
\]
Away from zero the blocks are bounded by compactness and the Bloch gap; when a chosen rectangular representative is outside the Voronoi cell one uses the unitarily equivalent lift. For small \(p\) only \(q=0\) in the closure of this strip can approach the zero coset. The summed remainder divided by \(W\) is \(O(1+\log(1/p)+(Wp)^{-1})\), uniformly if \(Wp\) is bounded below. The symbol error is therefore \(o(1/p)\).

If \(Wp\to\infty\), rescaling \(\eta=pv\) gives a Riemann integral with step \(1/(Wp)\) and integrable majorant \(C/(1+v^2)\), so that \(G/W=(\pi/(4\kappa p))(I+o(1))\). The normal and tangential entries use respectively \(\int_{\mathbb R}(1+v^2)^{-2}dv=\int_{\mathbb R}v^2(1+v^2)^{-2}dv=\pi/2\). The physical energy coefficient is \((g/2)\bar n^2 W b^*G^{-1}b\), proving the first formula. If \(Wp\to c>0\) the same rescaling gives a convergent discrete sum. Logarithmic differentiation of the product for \(\sinh(\pi c)\) gives \(\sum_{n\in\mathbb Z}(n^2+c^2)^{-1}=\pi\coth(\pi c)/c\). Differentiating once more gives the two displayed denominators; the cross term is odd. For the displacement on a second row insert \(e^{2\pi i\eta y}\) into the same Gram sum and multiply by \(G^{-1}b\). The Fourier transform of \((p^2+\eta^2)^{-1}\) is \(\pi e^{-2\pi p|y|}/p\); differentiating in \(p,y\) gives the stated two components. Integrable domination gives uniformity for \(Ky\) in compact sets. This proof takes the small-drive limit before the long-wavelength limit.

## Computational and physical checks

### A calibrated optical probe of the bulk soft mode

There is an explicit probe when a vortex-force calibration is unavailable. Apply a weak one-body potential \(-V_s\cos(2\pi(G+q)\cdot x+\phi)\) to the bulk crystal, with \(G\ne0\) a primitive reciprocal vector, \(q\) a small allowed wave vector and \(2Jq\notin A\). A corresponding real perturbation is physically a grating slightly detuned from a Bragg peak. Use the branch through the reference crystal and measure the peak amplitude \(d_\perp\) of the Fourier component of vortex displacement at \(q\), polarized along \(e=-Jq/|q|\). For a fixed direction with \(G\cdot e\ne0\), the response satisfies
\[
 \lim_{|q|\to0}(2\pi|q|)^2
  \left.\frac{d\,d_\perp}{dV_s}\right|_{0^+}
 =\frac{\pi\bar n e^{-\pi|G|^2/2}|G\cdot e|}{C_2}.
\]
Set the phase of the response by the grating and the known phase of the bulk Bragg amplitude; the formula gives its magnitude. At the first allowed \(q\) parallel to an axis of length \(L\), the susceptibility consequently grows as \(L^2\), at fixed strain normalization and fixed angle to \(G\). This is an infinitesimal static response at each fixed cell. A fixed nonzero laser intensity taken all the way to infinite wavelength can leave the linear regime.

To verify the coupling, write \(a=JG,\ t=-Jq,\ \xi=\pi q\wedge G\). The magnetic translation form factor gives the first variation of the normalized Fourier amplitude at \(G+q\) as
\[
 e^{-\pi|G+q|^2/2}\chi_a
      \big(e^{i\xi}c_t+e^{-i\xi}\overline{c_{-t}}\big),
\]
where \(T_a U=\chi_a U\). On the unit soft direction this coefficient is \(i\sqrt2\,e^{-\pi|G|^2/2}\chi_a\pi(q\wedge G)+O(|q|^2)\); the \(O(|q|^6)\) correction to the soft eigenvector is harmless. On the hard direction the coefficient stays bounded. If the complex soft amplitude is \(h\), the energy per area to quadratic and linear orders is \(g\bar n^2 L_-|h|^2/2-V_s\bar n\operatorname{Re}(e^{-i\phi}A h)\), with \(A\) the displayed soft coupling. Minimizing gives \(|h|/V_s=|A|/(g\bar n L_-)\). The peak displacement is \(\sqrt2|q||h|(1+O(|q|))\); hard modes contribute \(O(|q|V_s/(g\bar n))\). This proves the limit. For \(G\parallel q\) the leading coupling is zero; on a reflection axis of \(A\), \(C(t)\) is real positive near zero and the entire soft matrix element vanishes. The direction of the optical grating matters even when the underlying small eigenvalue is unchanged.

[Numerical figure](pinned-row-figure.pdf) · [finite-cell data](pinned-row-data.json) · [reproduction script](check_pinned_row.py). The solid energy curves have \(W/\lambda\simeq4\); dashed curves have \(W/\lambda\simeq1/2\). The second panel overlays the microscopic minimizers with the analytic profile. For the largest displayed wavelength, 160 lattice periods, the two wide-cell energy ratios to \(2C_2Kd^2\) are 1.00283 and 0.99945. The corresponding narrow-cell ratios are 1.26724 and 0.71869. Direct real-space theta quadrature on an off-axis mode reproduces the independent Bloch quadratic form within \(4\times10^{-15}\); the script also follows an actual perturbed zero. These checks illustrate the proof.

The static shear normalization agrees with [Sonin](https://arxiv.org/abs/cond-mat/0411641). Finite-waist vortex manipulation has been demonstrated for individual vortices by [Samson et al.](https://arxiv.org/abs/1508.05110). Hard pins, homogeneous bulk, and infinitesimal displacements define the observable here. No assertion is made about Tkachenko frequencies or the absolute line energy of a condensate–vacuum wall.
