# Cross-check of the pinned-row coefficient and polarization

**Scope.** This AI review starts from the microscopic small-wave-vector displacement compliance \( (Jq)(Jq)^T/(2\kappa |q|^4)\), where \(q=(p,\eta)\) is measured in cycles per unit length, \(p>0\), and \(\kappa\) is the positive quartic coefficient. The following continuum integrals and energy check are proved. Derivation of this compliance from the microscopic variational problem, including its normalization, belongs to the pinned-row analysis.

Write \(K=2\pi p\), \(s=Ky\), \(Jq=(-\eta,p)\). With the physical inverse Fourier convention \(e^{2\pi i\eta y}\), the transverse integral of this compliance is
\[
 G(y)=\frac{\pi}{4\kappa p}e^{-|s|}
 \begin{pmatrix}1-|s|&-is\\-is&1+|s|\end{pmatrix}.
\]
Indeed \(\int_{\mathbb R}e^{i a\eta}/(\eta^2+p^2)\,d\eta=(\pi/p)e^{-p|a|}\) by residues. Differentiating in \(p\) gives the squared-denominator integral. Differentiating that integral in \(a=2\pi y\) gives the off-diagonal term. Thus \(G(0)=\pi I/(4\kappa p)\). A peak row displacement \(d\cos(Kx)\) along \(x\) gives the displacement vector
\[
 d e^{-|s|}\big((1-|s|)\cos(Kx),\,s\sin(Kx)\big).
\]
Its divergence vanishes on both half-planes. At positive depth \(s=1\), the tangential displacement changes sign while the normal displacement has a quarter-period phase shift.

For an independent normalization check, use the incompressible two-dimensional isotropic elastic density \(C_2[(\partial_x u_x-\partial_y u_y)^2+(\partial_y u_x+\partial_x u_y)^2]\), which gives \(C_2\gamma^2\) for simple shear of engineering strain \(\gamma\). Over the full two-sided strip its integral equals \(C_2\int|\nabla u|^2\), since the difference is an integrated Jacobian, zero by periodicity in \(x\) and decay in \(y\). The two half-planes contribute equally by symmetry. On \(y>0\) the horizontal average of \(|\nabla u|^2\) equals \(d^2K^2e^{-2s}(4s^2-8s+6)/2\). Its integral in \(y\) is \(d^2K\). The energy per unit row length for the two sides is \(2C_2 Kd^2\). A one-sided half-plane gives \(C_2 Kd^2\) for this displacement profile. Expressing the imposed amplitude as a root mean square gives a further factor of two relative to the coefficient for peak amplitude.

For a periodically repeated row at spacing \(W\), the leading discrete compliance per width has diagonal entries
\[
 \frac{\pi}{4\kappa p}\big(\coth\alpha-\alpha\,{\rm csch}^2\alpha,\ 
                              \coth\alpha+\alpha\,{\rm csch}^2\alpha\big),
 \qquad \alpha=\pi pW .
\]
This follows by summing the Lorentzian over \(\eta=n/W\), then differentiating in \(p\); the cross term is odd. Agreement with the isolated-row coefficient requires \(pW\to\infty\). For a fixed width-to-wavelength ratio these factors persist. In passing from a full microscopic symbol to the integral, a uniform \(O(|q|^{-1})\) remainder near zero contributes \(O(\log(1/p))\) per width in the wide-strip regime. After multiplying by \(p\) this goes to zero. Away from the reciprocal origin the proof requires the manuscript's positive uniform Bloch gap; strict positivity only at each finite flux would not establish the necessary limit.
