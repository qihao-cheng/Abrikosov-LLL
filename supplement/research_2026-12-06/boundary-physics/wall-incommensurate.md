# A change of tangential period near the proposed branch crossing

**Question registered before solving.** At \(30^\circ\), normal half-width \(H=14\), and optical softness \(w=.09,.10\), can a trial with a tangential period different from \(4P\) lower the line energy below both the primitive branch and the seven-vortex \(4P\) reconstruction? Search in \(3P,7P\) using layers initialized with five or twelve near-edge periods and check competing six- and eight-period terminations in \(4P\). Optimize the complex coefficients and relative registry, retain the absolute force residual, and compare with the previously computed branches at the same \(w,H\). A lower trial changes the interpretation of the two-branch crossing. Failure to find one constrains only the attempted finite classes and initial conditions.

**Numerical evidence.** The lower trial comes from a \(4P\) seed biased toward eight vortices. Its relaxed first row actually contains **seven**. It adds one *layer* of seven vortices on the wall side of the boundary with the far crystal. The previously known state also has seven vortices along each near-wall row. The two reconstructed states and the primitive profile give two crossings on the lowest of the three observed energies.

## Period and registry challenge

The optical potential, grand-energy normalization, vacuum/crystal tails and Gaussian basis are those of the [microscopic optical wall](wall-results.md). At \(30^\circ\) the primitive tangential length is \(P=\sqrt3\ell\), where \(\ell^2=2/\sqrt3\). In a period \(T=MP\), a bulk layer rotated toward \(0^\circ\) would prefer roughly \(\sqrt3M\) tangential repetitions. We sampled \(M=3,7\) and also planted alternative \(4P\) profiles to test the known seven-site reconstruction. Each run varied every complex coefficient in \(|j|\le\lceil 14T\rceil\), along with the relative normal placement of the far crystal. Initialization mixed the two primitive endpoint profiles, with four different mixing depths, widths, lateral shifts and relative phases. The optimized registry was allowed to cross a unit-cell endpoint, followed by gauge normalization and polishing. The independent real-space audit of 14 representative stored configurations agreed with the coefficient energies within \(4.68\cdot10^{-12}\), and the maximum normal-force error was \(5.96\cdot10^{-8}\).

| Tangential family / profile | \(H=14,\ w=.09\) | \(H=14,\ w=.10\) |
|---|---:|---:|
| Primitive, in its own cell or replicated | .126259438 | .135287266 |
| Lowest five-site reconstruction found in \(3P\) | .12896146 | .13830452 |
| Lowest twelve-site reconstruction found in \(7P\) | .12674024 | .13613402 |
| Original seven-site reconstruction in \(4P\) | .125997700 | .135438526 |
| New seven-site reconstruction in \(4P\) | .125992571 | .135442357 |

The five-site and twelve-site labels in the table refer to observed first-row zeros. The initial six-site search in \(4P\) recovered known profiles. The new state arose from the eight-site trial layer with depth 3.1, mixing width .47, tangential shift .29 and relative phase 1.3. At \(w=.09\) its advantage over the old seven-site branch was \(5.12918\cdot10^{-6}\). The highest pressure mismatch in the challenge was below \(6\cdot10^{-8}\); real-space grand-energy consistency is the relevant comparison to this small energy splitting. [Trials and coefficients](wall-incommensurate.json) · [Independent integrals and vortices](wall-incommensurate-realspace.json)

## Crossings of the tracked profiles

For historical readability in the machine files, \(\texttt{eight_seeded}\) names the new seven-site branch and \(\texttt{seven_seeded}\) names its shallower predecessor. Starting at \(w=.09\), we tracked all three profiles to either side, using warm starts and free registry. At each trial crossing we evaluated all three energies so that a pairwise intersection hidden above a lower branch could be identified.

| \(H\) | deeper ↔ shallower seven-site layer | deeper ↔ primitive (above the lowest branch) | shallower ↔ primitive |
|---:|---:|---:|---:|
| 14 | .09584297 | .09643855 | .09645143 |
| 22 | .09598032 | .09644562 | .09645569 |
| 30 | .09598036 | .09644562 | .09645569 |

At \(H=22\), the three-profile ordering from the sharp to the smooth wall is deeper seven-site layer, shallower seven-site layer, then primitive crystal. The intermediate winning window is only \(0.0004754\) wide. For the sharp wall itself the \(H=22\) energies are .080318047, .080361196 and .082373026 in this order. The values describe stationary branches in prescribed periods; they do not rule out another termination. The floating-point root-finding tolerance is \(2\cdot10^{-8}\) in \(w\), and the larger shift between cutoff depths must be retained in interpreting the physical location. [Compact energy series for plotting](wall-incommensurate-series.json) · [All continued coefficients and real-space evaluations](wall-incommensurate-branches.json)

## What changes across the first crossing?

At \(w=.09,H=22\), the first row of the shallower branch has seven vortex heights between 1.0243 and 1.0759; in the deeper branch their range is 1.0313 to 1.0490. For a direct thickness measurement write
\[
 h_n(y)=T^{-1}\int_0^T |u(x,y)|^2 e^{-2\pi i n x/T}\,dx,\qquad
 S_n(y)=\frac P2\int_{y-1/P}^{y+1/P}|h_n(t)|^2dt,\qquad T=4P.
\]
We evaluated \(S_n\) by averaging samples at physical normal spacing .035 and locating intersections of \(S_7,S_4\) on a .05 mesh by linear interpolation. The seven-repeat modulation belongs to the reconstructed edge, the four-repeat modulation to the primitive far crystal in the same \(4P\) cell. In both branches their powers cross once. The crossing is at \(y=4.221\) in the shallower branch and \(y=5.165\) in the deeper branch. Their difference .944 is close to the guiding-center displacement \(7/T=.94025\), and to the ideal \(0^\circ\) crystal's normal row spacing \(\sqrt3\ell/2=.9306\). The registry shift \(\zeta_{\rm deep}-\zeta_{\rm shallow}=.75041\) agrees closely with \(7/4\bmod1\). Replacing \(H=22\) by 14 changes both measured power crossovers by less than .00002, substantially less than the optical sampling resolution. The near-wall fraction of nonconstant Fourier power in harmonic seven, integrated over \(0\le y\le4\), is 86.75% and 94.17%, respectively.

Take fixed horizontal cuts \(y_j=.55+j\sqrt3\ell/2\). The numbers of vortices between consecutive cuts, obtained from tangential phase winding, start \(7,7,7,7,8,5,\ldots\) and \(7,7,7,7,7,8,\ldots\). A cut may split a corrugated row, so the later strip counts alone are not layer labels. Taken together, the real-space counts, bulk registry and diffraction measurements identify a change of thickness by one reconstructed row. [Depth-resolved profiles and zero coordinates](wall-incommensurate-depth.json)

The defect geometry gives an independent measurement. We found vortices through phase winding on small plaquettes after removal of the local tangential magnetic phase and then refined the zeros by the field and its analytic derivatives. On each of the 13 bands the number recovered was checked against the separately computed total winding. We computed Delaunay degrees using five lateral copies of the cylinder and retained points in \(1.48<y<12\), away from the two artificial edges of the point sample. At \(H=22,w=.09\) each branch has four five-coordinated and four seven-coordinated vortices. The shallower branch's cluster lies in \(3.737\le y\le5.018\); the deeper branch's lies in \(4.675\le y\le5.959\). Minimizing the periodic assignment error over translations with degree-preserving pairings gives displacement \((2.79162,0.94015)\), RMS positional error .00222 and largest error .00315. The first component depends on the choice of tangential origin. The normal shift is set relative to the fixed physical wall and differs from \(7/T\) by about .00010. Independent positional perturbations of scale \(10^{-5}\) leave the detected degrees unchanged. Thus it is the same defect cluster, within these numerical tolerances, displaced inward by one layer. [Adversarial checks and reproducibility index](wall-incommensurate-review.md)
