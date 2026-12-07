# Gaussian-blurred optical step: two-branch width control

**Question registered before the calculation.** In the rotating-BEC half-cylinder, keep the barrier height \(2\mu\) and the Gibbs dividing line \(y=0\), and replace the logistic wall by its Gaussian-blurred-step counterpart. Compare the continued registered and seven-vortex edge branches of the \(30^\circ\) crystal. The acceptance test is a change in the sign of their energy difference measured in a common physical coordinate \(d_{10-90}/\ell_B\), with independent energy and pressure checks and a normal-width change from 14 to 22. Other surface states may be lower than both branches.

## Optical width and projection — proved

Let \(A_\Phi=2\pi\ell_B^2\) denote the area per circulation quantum, use \(\sqrt{A_\Phi}\) as length unit, and let \(\Phi\) denote the standard normal distribution function. Write \(a=\Phi^{-1}(0.9)=1.2815515655\ldots\). The wall is the convolution of the finite step \(2\mu\mathbf1_{y<0}\) with a centred Gaussian of standard deviation \(s\):
\[
 V_s(y)=\mu\,\operatorname{erfc}\!\left(\frac{y}{\sqrt2s}\right),
 \qquad d_{10-90}=2a\,s,\qquad
 D=\frac{d_{10-90}^{\rm phys}}{\ell_B}=2a\sqrt{2\pi}\,s .
\]
A single guiding-centre orbital at \(y_j\) has normalized normal probability density \(\sqrt2\,e^{-2\pi(y-y_j)^2}\), a Gaussian with variance \(1/(4\pi)\). Since independent normal variances add, its exact optical expectation and normal derivative are
\[
  \widehat V_j=\mu\operatorname{erfc}\!\left(\frac{y_j}{\sqrt2\,s_{\rm eff}}\right),
  \qquad
  \frac{\partial\widehat V_j}{\partial y_j}
  =-\frac{\mu\sqrt{2/\pi}}{s_{\rm eff}}e^{-y_j^2/(2s_{\rm eff}^2)},\qquad
  s_{\rm eff}^2=s^2+\frac1{4\pi}.
\]
The optical calibration \(D\) uses the width of the external optical potential before orbital averaging. For the logistic comparator \(V_w=2\mu/(1+e^{y/w})\), it is \(D=2\log(9)\sqrt{2\pi}\,w\). Both shapes use the same midpoint and height.

## Three continued candidates — numerical evidence

Take \(g=\bar n=1,\ \mu=\Theta_\triangle\). Use the previously defined periodic LLL cylinder and its spatially averaged bulk subtraction. The \(30^\circ\) crystal has primitive tangential period \(P=\sqrt3\sqrt{2/\sqrt3}\). Below, \(P_{\rm reg}\) denotes its primitive registered termination; \(A,C\) denote two terminations at period \(4P\). \(A\) is the seven-vortex sharp-wall solution initially found by interface and noise starts. \(C\) is the additional state found from an eight-row seed with logistic \(w=.09\). That seed label describes an initialization. The relaxed outer rows of \(C\) also contain seven vortices per four periods in the originating calculation. Public labels \(A,C\) in this note are only column labels. The orbitals and vacuum and bulk clamps are specified in [wall-results.md](wall-results.md), and the extra starting state is documented in [wall-incommensurate.md](wall-incommensurate.md).

Both reconstructions were relaxed with the Gaussian optical expectation above, all active complex coefficients and the normal registry free. The \(P_{\rm reg},A\) continuation starts at the sharp wall, whereas \(C\) is continued up and down from the new seed near \(D=1\). We compared the terminations at the common sharp step by continuing to \(D=0\) explicitly. The dimensional line-energy unit is \(g\bar n^2\sqrt{A_\Phi}\).

| Relaxation half-width \(H\) | \(D\) at \(A=P_{\rm reg}\) | \(D\) at \(C=P_{\rm reg}\) | \(D\) at \(C=A\) | \(\sigma_C-\sigma_{\rm reg}\) at \(C=A\) |
|---:|---:|---:|---:|---:|
| 14 | 1.1225973 | 1.1229150 | 1.1383221 | \(+5.8507\,10^{-5}\) |
| 22 | 1.1226456 | 1.1229953 | 1.1399397 | \(+6.4397\,10^{-5}\) |

At \(D=0\) the three energies in order \((P_{\rm reg},A,C)\) were \((0.0823730281,0.0803612970,0.0803183540)\) for \(H=14\) and \((0.0823730262,0.0803611963,0.0803180473)\) for \(H=22\). At \(A=P_{\rm reg}\), the difference \(\sigma_C-\sigma_A\) is \(-1.198\,10^{-6}\) and \(-1.318\,10^{-6}\), respectively. At \(C=P_{\rm reg}\), the same differences are \(-1.174\,10^{-6}\) and \(-1.292\,10^{-6}\). Thus **the observed lower envelope of the three candidates passes directly from \(C\) to the registered termination at \(D\simeq1.123\)**. When \(A\) and \(C\) cross each other both are already above the registered state. This ordering is based on sampling and following the branches through their sign changes. It is not a certified exhaustive enumeration of branches or crossings.

For the original pair \((P_{\rm reg},A)\), the logistic comparison at \(H=22\) is \(D=1.062484\), against \(1.122646\) for the Gaussian step. Changing the wall shape while holding the calibrated width definition fixed changes this candidate-pair crossing width by 5.66%. At the Gaussian crossing the reconstructed-minus-registered wall-work slope is \(0.0036931\) per unit \(D\), in dimensionless energy units. Direct Gaussian-profile real-space quadrature of the initial pair (16 states) gave maximum energy and force residuals \(5.4\,10^{-15}\) and \(3.3\,10^{-8}\), respectively. The further 54 direct checks of all three candidates gave \(6.2\,10^{-15}\) and \(4.4\,10^{-8}\), including the degenerate pairs. The force residual compares \(\int(-V_s')\langle|u|^2\rangle_x\) to \(\Theta_\triangle/2\).

## Broad-wall coefficient — conditional lower bound, proved upper bound

This Gaussian check also admits an analytic broad-wall comparison. Let \(s\to\infty\), fix the tangential period and clamp the orbitals at half-width \(H=s\log(2+s)\) as in [the slow-wall theorem](wall-slow-limit.md). Then its proof gives
\[
 \frac{\Theta_\triangle}{\sqrt\pi}s-O(\sqrt{s\log(2+s)})
 \le \sigma^*_{\rm erf}(s)
 \le \frac{\Theta_\triangle}{\sqrt\pi}s+O(1).
\]
The lower bound assumes the disk inequality (D) in the linked theorem; it is implied by the upstream hypothesis (G) used in the manuscript. In detail, the local chemical potential \(h(y)=\mu-V_s(y)=\Theta_\triangle\operatorname{erf}(y/(\sqrt2s))\) is monotone, has total variation \(2\Theta_\triangle\) and satisfies \(\|h''\|_\infty=O(s^{-2})\). For \(y>H\) the missing Thomas–Fermi integral and amplitude-clipping cost are \(O(s e^{-H^2/(2s^2)})=O(1)\); the same bound holds for the excess optical potential in the prescribed bulk. These are all wall-dependent bounds used by the slow-wall proof, so the same coefficient coercivity, disk averaging and monotone-orbital trial estimates hold with \(w\) replaced by \(s\). Its leading integral is
\[
 \frac{\Theta_\triangle}{2}\int_0^\infty
   [1-\operatorname{erf}^2(y/(\sqrt2s))]\,dy
   =\frac{\Theta_\triangle}{\sqrt\pi}s .
\]
Indeed, integrating by parts once gives \(\int_0^\infty(1-\operatorname{erf}^2 t)dt=(4/\sqrt\pi)\int_0^\infty t e^{-t^2}\operatorname{erf}(t)dt\). A second integration by parts makes the last expression \((4/\pi)\int_0^\infty e^{-2t^2}dt=\sqrt{2/\pi}\). Restoring dimensional units, the leading energy per physical \(d_{10-90}\) is \(g\bar n^2\Theta_\triangle/(2a\sqrt\pi)\) for the Gaussian wall and \(g\bar n^2\Theta_\triangle/(2\log9)\) for the logistic wall. The microscopic registry choice does not enter this leading term.

## Reproduction and checks

On a NERSC login node, both programs ran with one numerical thread and no scheduler job, using Python 3.12.9, NumPy 2.3.2 and SciPy 1.17.1. In this directory use the following commands after generating the baseline, challenge and incommensurate seed data. There are no new random starts. Both programs read the stated pre-existing coefficients and retain the full orbitals and energy diagnostics.

~~~sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python -u wall-erf.py
python -u wall-erf-registry.py
~~~

The first calculation took 4.01 seconds and the additional three-branch comparison took 11.55 seconds. The [two-branch record](wall-erf.json) contains the primitive and initial seven-vortex profiles. The [three-branch record](wall-erf-registry.json) adds the other reconstruction, both depths, and independent spatial checks of all pairwise crossings. The magnetic length conversion, primitivity of the far crystal and differentiation with respect to \(D\) are independent of branch labels. The latest comparison improves the attainable sharp-wall \(30^\circ\) energy relative to the original seven-vortex branch; the earlier number in [wall-results.md](wall-results.md) is the result of that particular search.
