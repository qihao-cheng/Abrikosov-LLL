# Normal-depth and doubled-period tests of the reconstructed sharp wall

**Question registered before calculation.** Continue the supplied \(30^\circ\), sharp-wall, four-period reconstructed state beyond its original normal cutoff 14. Test if moving the reconstruction into the bulk or opening odd harmonics at twice the tangential period lowers its line energy, whether seven visible vortices per edge row persist per four-period cell, and how much the surface intensity actually changes. Success requires continuation of the exact supplied coefficients, the same physical subtraction and wall force convention, and independent winding and intensity diagnostics. The comparisons use finite trial classes.

**Model.** Take the same projected sharp wall \(V(y)=2\mu{\bf1}_{y<0}\) with \(g=\bar n=1,\ \mu=\Theta_\triangle\). The far-field \(30^\circ\) triangular tangential period is \(P=\sqrt3\ell\), \(\ell^2=2/\sqrt3\). At tangential period \(T=MP\) a trial has coefficients \(c_j\) of the Gaussian orbitals with centers \(y_j=j/T+\zeta/P\). Within \(|j|\le M\lceil PH\rceil\) every complex coefficient varies along with the registry \(\zeta\); beyond them the coefficients are the prescribed bulk or vacuum values. The input state is the lower \(M=4,H=14\) sharp-wall competitor of [wall-challenge.json](wall-challenge.json), originally discovered from a finite-amplitude random start. Its energy per physical wall length is \(0.0803612969919405\).

**Status: numerical evidence.** Continue this coefficient list successively to widths 20, 22 and 28 with the same period, padding with its exact bulk and vacuum tails. The area-averaged density at the wall is \(0.25000000\) to \(6\,10^{-9}\) at all three depths and the full optimizer gradient is below \(2\,10^{-8}\).

| Normal width \(H\) | Energy per length | Relative intensity change on \(0\le y\le4\) vs. \(H=14\) | Visible vortex counts in four rows |
|---:|---:|---:|:---|
| 20 | 0.0803611965262354 | \(3.79\,10^{-6}\) | 7, 7, 7, 7 |
| 22 | 0.0803611963326028 | \(3.66\,10^{-6}\) | 7, 7, 7, 7 |
| 28 | 0.0803611962839990 | \(3.84\,10^{-6}\) | 7, 7, 7, 7 |

The energy decreases by \(1.01\,10^{-7}\) between widths 14 and 28 and by \(4.86\,10^{-11}\) between 22 and 28. A small line-energy change alone would not determine whether the imaged surface changed. For the density comparison use the common physical period \(T\), with horizontal Fourier coefficients
\[
  r_n(y)=\frac{\sqrt2}{T}\sum_j c_{j+n}\overline{c_j}
                 e^{-\pi[(y-y_{j+n})^2+(y-y_j)^2]} .
\]
Align the surface images by a single horizontal shift and take the relative \(L^2([0,T]\times[0,4])\) distance to the supplied \(H=14\) image. The numerical integral uses 201 heights and \(|n|\le\lceil4T\rceil\). The seventh harmonic carries 86.94% of the nonzero surface Fourier power at all three depths.

Two diagnostics give the four row counts in the table. The root calculation retains vortices whose tangentially averaged density at their height is at least 0.1. Independently, after removing the common magnetic phase, compute the winding of \(\sum_j c_j e^{-\pi(y-y_j)^2}e^{-2\pi ijx/T}\) around the tangential period at heights \(0.55,1.48,2.43,3.36,4.11\). The lower winding minus the upper winding counts all zeros in each intervening strip by the argument principle; the vertical edges cancel by periodicity after the exponential entire-factor gauge. Both 1,024 and 2,048 sample points in \(x\) give the same counts, and the sampled minimum boundary modulus exceeds 0.69. All 28 matched locations satisfy the density threshold. The first visible zero height at \(H=28\) is \(0.979895\). These are numerical winding and root checks, with no interval enclosure of their numerical errors.

**Doubling the tangential period.** Embed a four-period field exactly into the eight-period space by \(c^{(8)}_{2j}=\sqrt2\,c^{(4)}_j,\ c^{(8)}_{2j+1}=0\). Add independent complex Gaussian perturbations only to the newly available odd orbitals, multiplied by \(a\exp[-((y-y_0)/3)^2]\). At both depths 14 and 20 use \((a,y_0,\mathrm{seed})=(0.045,2,1197),(0.21,3.5,33217),(0.45,6,8751)\), then relax all the real and imaginary coefficients and the registry. The best energies are \(0.0803612969473800\) at 14 and \(0.0803611965213235\) at 20. These differ from the corresponding four-period values by \(-4.46\,10^{-11}\) and \(-4.91\,10^{-12}\), respectively. All six calculations reached a gradient below \(2.0\,10^{-8}\). The fraction of nonconstant surface diffraction in the odd harmonics of the \(8P\) cell was at most \(3.26\,10^{-10}\). Independent winding counts at period \(8P\) were \(14,14,14,14\) for every seed and both depths. Thus these tests retain the seven-vortex motif per original \(4P\); they give no resolved gain from doubling again.

**Moving the interface.** Start from the continued \(H=22\) reconstruction and replace its active coefficients by
\[
 c_j^{\rm start}=(1-f(y_j))c_j+f(y_j)c_{j-2Mk},\qquad
 f(y)=\big(1+\exp[-(y-3.2)/0.45]\big)^{-1},
 \qquad k\in\{-1,1,2,4\}.
\]
This shifts the inner part by \(2k/P\) while keeping the far bulk phase, since its coefficients repeat every \(2M\) indices. The surface is nearly unchanged in the start and all coefficients become free in the optimization. The displacements correspond to approximately \(-1.07,1.07,2.15,4.30\) in the normal coordinate. The four starting energies were \(0.252,0.317,0.355,0.735\), respectively. After 1,900 iterations all four retained seven vortices per row; this limit was reached before the optimizer's convergence test, so additional polishing was performed.

After allowing another 4,800 steps, the first three trials reached energies \(0.080361196490,\ 0.080361196763,\ 0.080361196507\), against the direct continuation value \(0.080361196333\). The \(k=4\) start ended at \(0.082038021399\), with a visibly different surface (relative \(L^2\) image difference 0.113) and still seven vortices in each of the four strips. The \(k=-1,2\) trials reached the stopping tolerance with gradients below \(2\,10^{-8}\). The two others reached the additional iteration cap, with residuals \(3.82\,10^{-7}\) and \(2.45\,10^{-7}\). Their final energies are trial upper bounds. None of the four searches found a branch below direct depth continuation.

**Data and reproduction.** The recorded normal-depth coefficients and diagnostics are in [wall-reconstruction-depth.json](wall-reconstruction-depth.json). The [eight-period runs](wall-reconstruction-depth-double.json), [four shifted starts](wall-reconstruction-depth-move.json) and [polished shifted starts](wall-reconstruction-depth-polish.json) preserve all final coefficients, seeds and stopping information. With [the computation script](wall-reconstruction-depth.py), [the sharp-wall input](wall-challenge.json) and [the wall objective](wall-solver.py) in one directory, run the following in order, or use the NERSC wrapper with its `--reconstruction` option. Each computation used one BLAS thread on a login node.

~~~text
python wall-reconstruction-depth.py --phase depth --output wall-reconstruction-depth.json
python wall-reconstruction-depth.py --phase move --output wall-reconstruction-depth-move.json
python wall-reconstruction-depth.py --phase polish --output wall-reconstruction-depth-polish.json
python wall-reconstruction-depth.py --phase double --output wall-reconstruction-depth-double.json
~~~

**AI adversarial review.** Energy and vortex counts were compared per the same *physical* period after enlarging the cell. The depth continuation and all doubled starts kept the same chemical potential, fixed far-field orientation, vacuum, physical cutoff convention and line-energy subtraction. The winding test counts zeros independently of fitting polynomial roots; the additional density threshold checks whether those zeros would be counted as visible under the chosen contrast convention. The measured surface mismatch removes a rigid shift along the wall only. This experiment has no lower bound excluding other interface textures, registry branches, reconstructions at larger period or a change of interior orientation.

## Eight-period mixed starts near the branch crossing

**Question.** At wall widths \(w=0.09,0.10\) and cutoff 14, do the two stored primitive and reconstructed branches persist when each is embedded into period \(8P\) and the odd orbitals are opened? Can an along-wall mixture lie below the better of the two pure terminations? The finite test uses the exact two coefficient lists in [wall-crossing.json](wall-crossing.json) at each width.

Two odd-orbital seeds per branch have \((a,\mathrm{seed})=(0.18,25971),(0.35,6281)\), with perturbations centered at \(y=3\). Two further starts use both terminations in the same tangential cell. Align their orbital index convention at the registry of one of the branches. This permits a small normal shift \(|\Delta\zeta|/P\) of the second branch. Make a difference of their coefficients after a tangential shift and a relative phase; damp the difference toward the far bulk by \((1+\exp((y-7)/0.8))^{-1}\). Add the difference to the first branch in approximately half the tangential supercell. The horizontal mask is \(m(x)=[1+\tanh(3\cos(2\pi x/T))]/2\). In the LLL basis, multiplication by \(m\) followed by projection sends coefficients \(d_j\) to \(\sum_k\widehat m_k e^{-\pi(k/T)^2/2}d_{j-k}\), by a Gaussian orbital inner product. The implemented starts use \(|k|\le25\). The pairs of additional tangential shifts and relative phases are \((0,0)\) and \((0.29,1.1)\), with the host branch interchanged. All coefficients and the registry then vary freely.

**Status: numerical evidence.** The best energy for each termination continued into \(8P\) is given below. Here \(\Delta\) means reconstructed minus primitive per unit length.

| \(w\) | Primitive start | Four-period reconstruction start | \(\Delta\) at \(8P\) | Best of the two mixed starts |
|---:|---:|---:|---:|---:|
| 0.09 | 0.126259437616 | 0.125997700308 | \(-0.000261737308\) | 0.125997700544 |
| 0.10 | 0.135287265612 | 0.135438526198 | \(+0.000151260586\) | 0.135438527683 |

At each width the change in the branch energy difference from the saved smaller-period answer is below \(10^{-10}\). The primitive and reconstruction starts retained distinct surface images; all eight odd-orbital perturbed branches reached gradients below \(2\,10^{-8}\). The reconstructed solutions had 14 zeros per tested strip and a relative \(L^2\) image difference from the \(4P\) crystal below \(4.1\,10^{-5}\). The mixed starts on the primitive host returned a field close to the reconstructed branch at both widths. Those on the reconstructed host stopped with a high-energy defect in the fourth strip (13 vortices instead of 14) and residual gradients of order \(5\,10^{-6}\). Neither mixed start yielded a lower trial than the favored pure termination. The two endpoints preserve the sign reversal and bound a crossover of the sampled branches; the sweep gives no independent equality point or exhaustive minimization over intermediate widths, periods or interface shapes. [Twelve eight-period coefficient lists](wall-reconstruction-depth-cross.json)

~~~text
python wall-reconstruction-depth.py --phase cross --output wall-reconstruction-depth-cross.json
~~~
