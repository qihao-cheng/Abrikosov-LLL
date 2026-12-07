# How to measure a difference of optical-wall energies from density profiles

**Question.** Can equilibrium density images of the two bulk orientations determine how their surface-energy difference changes as the wall is softened? A useful relation must use areal particle density averaged along the wall, admit a direct wall-force normalization check, and have the same Gibbs dividing line for the two terminations.

**Model and convention.** Set \(g,\bar n>0\) and \(\mu=g\Theta_\triangle\bar n\). The homogeneous crystalline grand potential per area is \(\omega_b=-P_b=-g\Theta_\triangle\bar n^2/2\). The optical potential \(V_w(y)=V_0/(1+\exp(y/w))\) grows toward vacuum on the negative \(y\) side. The dividing line is \(y=0\) at all \(w\). For \(V_0=2\mu\) this is where \(V_w=\mu\). Write \(\rho_\theta(y)\) for the areal density averaged along the wall. Fix the bulk orientation and permit normal registry to relax. For a straight crystalline branch of tangential period \(T\) with bulk normal repeat \(h\) for line averages, put
\[
 f_\theta(y)=\frac1T\int_0^T
       \left[\tfrac g2|\psi(x,y)|^4+(V_w(y)-\mu)|\psi(x,y)|^2\right]dx .
\]
Use a **spatial** far cutoff \(s\) averaged uniformly over one bulk period:
\[
 \sigma_\theta=
 \lim_{Y\to\infty}\frac1h\int_Y^{Y+h}
  \left[\int_{-\infty}^{s} f_\theta(y)\,dy+P_b s\right]ds .
\]
This prescription removes the phase of the last row at the distant cutoff. Its dividing line is the same in physical space for both orientations. For the finite orbital relaxation with Gaussian vacuum tails and exactly crystalline deep coefficients, the limit exists by exponential convergence at fixed wall width. The following identities also apply to stationary infinite branches for which the limit and indicated variations converge. They do not assume that all infinite-wall minimizers have been found.

**Force balance.** At a stationary registry,
\[
  \int_\mathbb R[-V'_w(y)]\,\rho_\theta(y)\,dy=P_b .
\]
Indeed translate the whole profile physically by \(a\) toward positive \(y\), using a magnetic translation. The interaction and chemical-potential terms translate with it. In a finite integral, changing variable to \(y-a\) moves the far endpoint by \(-a\). Averaging the far endpoint over a full bulk period yields the contribution \(-a\omega_b=aP_b\). The remaining variation is \(\int [V_w(y+a)-V_w(y)]\rho_\theta(y)dy\). Differentiate at zero and use stationarity. A holonomy that pins the registry admits a reaction force; the zero derivative uses the explicit registry freedom. In the finite orbital ansatz the positions of the fixed bulk guiding centers must translate in this variation as well.

For a finite step \(V_0\mathbf1_{y<0}\), continuity of an LLL density gives the exact line-averaged contact value
\[
 \rho_\theta(0)=P_b/V_0 .
\]
In particular at \(V_0=2\mu\) it is \(\bar n/4\), the same for both orientations at stationary registry. For a finite-width wall the measured quantity is the density weighted by \(-V'_w/V_0\). Its average equals \(\bar n/4\) for every \(w\) when \(V_0=2\mu\). This identity concerns the line average; the crystal can show large modulation along that line.

**Work under a change of softness.** On a smoothly minimizing branch, stationarity removes derivatives of the state and registry in the change of minimum energy. For a finite orbital family this is ordinary differentiation at a stationary point. For an exact minimum, comparison with the optimizer of the neighboring parameter gives the same formula at differentiable points when optimal profiles are compact. At competing branches use the individual one-sided slopes. Exponential decay of \(\partial_w V_w\) makes the work integral absolutely convergent:
\[
 \frac{d\sigma_\theta}{dw}
 =\int \rho_\theta(y)\partial_w V_w(y)\,dy
 =\frac1w\int y[-V'_w(y)]\rho_\theta(y)\,dy .
\]
Consequently, if \(Y_\theta=P_b^{-1}\int y[-V'_w(y)]\rho_\theta(y)\,dy\) is the centroid of the normal force distribution, then
\[
 \frac{d}{d\log w}(\sigma_{30}-\sigma_0)=P_b(Y_{30}-Y_0).
\]
Integrating this relation between two wall widths measures the change of orientation contrast from density alone. One reference value is required for the absolute difference. A force centroid at one wall width alone does not determine the favored orientation. Both orientations may satisfy precisely the same normal-force sum rule and have different surface energies and vortex positions.

**Checks.** The main simulation uses the bulk grand potential and these same length and density units. The [independent real-space check](optical-wall-check.py) reconstructs the section from the saved orbitals, averages its second and fourth moments over the tangential coordinate, performs the spatial far-cutoff integral above, and evaluates the normal-force balance. It locates zeros by winding and complex root refinement. Mechanically measured changes of surface energy and direct root positions supply two different tests of the proposed effect. Optical boundaries in a fast rotating bosonic gas were realized for chiral transport by [Yao et al.](https://www.nature.com/articles/s41567-024-02617-7); the quantities here are static.
