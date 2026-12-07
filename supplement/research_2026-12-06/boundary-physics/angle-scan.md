# Intermediate orientations at a confining optical wall

**Question registered before calculation.** For the same contact LLL model and bulk subtraction as the two endpoint orientations, compare the lowest stationary energies found at intermediate primitive directions \((2,1)\) and \((3,1)\). Test normal buffer depth, multiple initial registries and selected doubled tangential periods. A candidate below both endpoint trials would rule out an endpoint-only comparison among those trials. Without certified global minimization, agreement of numerical rankings is evidence about these computations. The intended outputs are the bulk-coordinate derivation, reproducible coefficients and solver diagnostics, and an angle table at the same \(w,H\) as the endpoint data.

## Bulk geometry and energy convention

Use the manuscript normalization \(\ell^2=2/\sqrt3\) and primitive vectors \(a_1=\ell(1,0),a_2=\ell(1/2,\sqrt3/2)\). Choose the wall tangent \(u=m a_1+n a_2\) with coprime \(m,n\), and choose \(v=r a_1+s a_2\) with \(ms-nr=1\). In coordinates along \(u\) and its positive normal, \(u=(P,0),v=(\tau P,1/P)\) with
\[
 P=\ell\sqrt{m^2+mn+n^2},\qquad
 \tau=\frac{(2m+n)r+(m+2n)s}{2(m^2+mn+n^2)} .
\]
The bulk Landau-gauge coefficients are \(b_j=\exp(i\pi\tau j^2)\). In the expansion in modes \(e^{-2\pi i(j+\zeta)x/P}\exp[-\pi(y-(j+\zeta)/P)^2]\), translating by \(v\) increments the row index. The ratio \(b_{j+1}/b_j=\exp(i\pi\tau(2j+1))\) cancels the \(j\)-dependent phase of the tangential shift. This proves the required primitive magnetic periodicity. Changing a companion \(v\) by an integer multiple of \(u\) amounts to an allowed linear phase. Complex conjugation reflects the lattice tangentially and gives the same wall functional. For the two requested angles one can take \(r=-1,s=0\), so \(\tau=-5/14,-7/26\), respectively. No comparison below uses a common tangential circumference for the different directions.

The numerical energy uses \(g=\bar n=1,\ \mu=\Theta_\triangle\), the wall \(V(y)=2\mu/(1+e^{y/w})\) (step limit at \(w=0\)), and prescribed vacuum/crystal coefficient tails outside a strip of half-width \(H\). Bulk grand energy is subtracted at the physical dividing plane \(y=0\) using the same pair-center endpoint correction as for \(0^\circ,30^\circ\). The pair-center bulk intensities are still constant on the two parity classes: \(b_{j+l}b_{j-l}\) factors into \(\exp(2\pi i\tau j^2)\exp(2\pi i\tau l^2)\), also when \(j,l\) are half-integers. The modulus of the Gaussian pair sum therefore depends only on that parity. The wrapper checks the bulk \(\beta\) reconstructed from these two intensities against \(\Theta_\triangle\) at each direction and period, tolerating \(2\cdot10^{-13}\). When doubling the period \(P\) to \(2P\), the same bulk is represented by \(\sqrt2\,b_j\) on even modes and zero on odd modes; relaxation allows both parity classes.

## Primitive tangential period

**Numerical evidence.** These are the lowest excesses per unit line length found at the same physical half-width \(H=10\) and with primitive tangential period in every column. The endpoint data are from the companion wall computation. The other three columns use unconstrained complex coefficients and several initial conditions per cell. For \((3,2)\), the period is \(\ell\sqrt{19}\), with an admissible companion \((1,1)\) and \(\tau=15/38\).

| \(w\) | \(0^\circ\) | \(13.8979^\circ\) | \(19.1066^\circ\) | \(23.4132^\circ\) | \(30^\circ\) |
|---:|---:|---:|---:|---:|---:|
| 0 | .051959794 | .077149265 | .081002884 | .083908114 | .082373288 |
| .2 | .219538146 | .240045952 | .241967178 | .244003757 | .242064571 |
| .5 | .577887528 | .584554709 | .584840662 | .585212887 | .584946958 |

For each softness the interior angle \(23.4132^\circ\) has a higher energy than \(30^\circ\) in this table. Thus the two endpoint values do not even bracket the lowest **primitive-period trials** found at the other angles. The \(0^\circ\) trials give the smallest values among the five. Increasing \(H\) from 10 to 14 at period \(P\) changed the intermediate-angle energies by at most \(6.4\cdot10^{-7}\). Neither depth convergence nor a low projected gradient certifies optimality over tangential reconstructions.

## A reconstructed edge missed by the primitive-period ansatz

**Numerical evidence.** On enlarging the tangential period to \(2P\), nonzero odd-index coefficients are a direct test for breaking primitive magnetic periodicity in the fixed even-index bulk sector. Tangential translation by \(P\) multiplies the odd-index modes by minus the eigenphase of the even modes. For \(w=0\) and \((m,n)=(3,2)\), an explicitly saved trial gives .080110715 at \(H=14\), compared with .083907477 in the primitive cell. Continuing this trial to \(H=10\) and 20 gives .080114055 and .080110639. The original \(2P,H=10\) multistart run had returned the embedded primitive branch at .083908114. Thus its agreement between periods was a false negative for reconstruction. At \(H=14\) the odd-mode integrated density per line length, \((2P)^{-1}\sum_{j\ {\rm odd}}|c_j|^2\), is 2.1960; the unperturbed far crystal has this density identically zero.

The relative ranking with \(30^\circ\) reverses in the sharp-wall calculation upon this relaxation. For \(w=.2,.5\) the continued trials at \(23.4132^\circ\) returned to the primitive branch, with odd-mode integrated density below \(10^{-8}\). Its intermediate peak above \(30^\circ\) survives those numerical tests. Tracking a hard-wall reconstruction to other angles also produced a lower doubled-period hard-wall trial at \(13.8979^\circ\). Only trial energies are being compared. Local stationarity, perturbations about some seeds and convergence in sampled strip depth leave open larger periods and other states.

| Hard wall | primitive \(H=14\) | \(2P,\ H=10\) | \(2P,\ H=14\) | \(2P,\ H=20\) |
|---|---:|---:|---:|---:|
| \(13.8979^\circ\) | .077148750 | .076760403 | .076754656 | .076754536 |
| \(23.4132^\circ\) | .083907477 | .080114055 | .080110715 | .080110639 |

An observation in real space distinguishes these states. Put \(T=2P\), \(\rho=|u|^2\), and define
\[
 C(y)=\left[T^{-1}\int_0^T|\rho(x+P,y)-\rho(x,y)|^2dx\right]^{1/2}.
\]
If \(u(x+P,y)\) had identical modulus to \(u(x,y)\) everywhere, the two entire factors in magnetic translation would have the same zeros with multiplicities. Their quotient would extend to a constant of modulus one, so only a single translation parity would occur. More directly, writing the tangential density Fourier coefficients as \(\rho_k(y)\) gives \(C(y)^2=4\sum_{k\ {\rm odd}}|\rho_k(y)|^2\). For the \(H=14,\ w=0\) reconstructed trials, \(C(1)=.91663\) at \(13.8979^\circ\) and .86362 at \(23.4132^\circ\), in units of bulk mean density. At both angles this is the maximum on the sampled mesh \(-.5\le y\le5\), step .1. The \(w=.2,.5\) trials have \(C(y)\le 5.7\cdot10^{-6}\) on the same mesh. The far-field coefficients remain primitive by construction. The density difference therefore resolves an edge response absent from the two endpoint trials. The finite calculations do not determine a sharp transition width.

![Orientation-resolved trial energies at normal half-width 14](angle-scan-figure.png)

The figure gives the energy per unit line in excess of the lowest \(0^\circ\) value at the same \(w\). Each point represents a separate strip with the geometrically required tangential period. Circles denote primitive periods, crosses doubled periods. Dotted segments connect sampled primitive values solely as a visual guide. [Vector figure](angle-scan-figure.pdf)

## Reproduction and adverse checks

The three intermediate orientations use [the angle wrapper](angle-scan.py), the shared optical-wall objective, and [the reconstruction continuation](angle-scan-continuation.py). The initial [39-cell dataset](angle-scan-data.json) and [19 continued cells](angle-scan-continuation.json) include the minimizing trial coefficient vectors, registry, projected gradient and every retained start. The initial runs include 183 optimizations. The continued records contain 97 final starts; earlier exploratory stages that were superseded are excluded from those counts. The 19 continued winners have projected gradient infinity norm at most \(3.46\cdot10^{-8}\). All optimizations ran on one NERSC login-node core. [Commands and timings](angle-scan-computation-record.json)

AI cross-checks used a real-space Fourier grid along each wall, followed by direct Gaussian-weighted field evaluation and quadrature in \(y\), with the physical dividing surface and period-averaged far cutoff. The adapted checker uses the chirp of each prescribed far crystal. In the [18 initial \(H=10\) checks](angle-scan-realspace.json), the maximum difference between the independently integrated grand excess and the pair-sum objective was \(3.90\cdot10^{-12}\). For the [19 continuation checks](angle-scan-reconstruction-check.json) it was \(2.03\cdot10^{-11}\), and the maximum error in the normal-force identity was \(8.86\cdot10^{-8}\). These are floating-point consistency checks. The tangential density traces used for \(C(y)\) are available separately. [Trace data](angle-scan-observable.json)
