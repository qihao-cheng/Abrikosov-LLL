# Inserting and removing seven-site rows at the buried interface

**Registered test.** At normal cutoff 22, period \(4P\) and wall widths \(0,0.09\), translate the buried interface of the saved five-row termination by one or two near-crystal row spacings. Test insertion and removal, use the known four-to-five step as a positive control, and count the rows before and after optimization. A lower six-row branch would falsify a proposed five-row minimum in this cylinder. A one-round multistart can compare constructed competitors but cannot exclude all thicker layers.

**Construction and compatibility, proved.** Use the same \(30^\circ\) far-field tangential primitive period \(P=\sqrt3\sqrt{2/\sqrt3}\), \(M=4,\ T=MP\), chemical potential, sharp or logistic barrier and averaged Gibbs subtraction as the wall study. The Gaussian orbital with coefficient \(c_j\) is centered at \((j+M\zeta)/T\). Suppose its wall-adjacent crystal has seven sites across the period. The normal translation for adding \(k\) layers of unit area per site is \(s/T\), with \(s=7k\). Define
\[
 q=\lfloor\zeta+s/M\rfloor,\qquad \zeta'=\zeta+s/M-q .
\]
At common registry \(\zeta'\), form two coefficient lists
\[
 c_j^{\rm near}=c_{j+s-Mq},\qquad
 c_j^{\rm far}=e^{i\pi(qj/M-q^2/2)}c_{j-Mq}.
\]
The near list has its old physical orbital centers; the far list's corresponding centers move by exactly \(s/T\). A phase linear in \(j\) is a tangential magnetic translation up to a constant. In the prescribed bulk only \(j=Mn\) are occupied and their values are \(\sqrt M b_n\), where \(b_n=1\) for even \(n\) and \(i\) for odd \(n\). Directly \(e^{i\pi(qn-q^2/2)}b_{n-q}=b_n\). Thus the constructed far list has the exact original bulk coefficients for its new registry. Both lists have a vacuum tail. In particular the computed change of registry for an extra seven-site layer, \(7/4\bmod 1=3/4\), explains why the saved four- and five-layer terminations differ in registry by very nearly one quarter of a primitive normal period.

Give the near list a tangential translation and scalar phase that maximize its real coefficient overlap with the far list in a Gaussian-weighted interval around a common near-crystal height \(y_c\); then combine the lists with far weight \(f(y)=[1+e^{-(y-y_c)/d}]^{-1}\) at the orbital centers. Clamp only the same exterior orbitals as in the source computation, \(|j|>4\lceil22P\rceil\). The two choices are \(y_c=2+0.45k,\ d=0.24\) and \(y_c=2+0.45k+0.55,\ d=0.36\). Optimize all free complex coefficients and \(\zeta'\), including unit-cell reindexing if the registry crosses an endpoint. The seeds use only an original branch and its translations. The known target's coefficients are withheld from the four-to-five control.

**Checking that the perturbation changes the observed layer count.** For the candidate states, remove the common magnetic phase of the field, compute horizontal phase windings at heights \(0.55+m\sqrt3\,\ell/2\) with \(\ell=\sqrt{2/\sqrt3}\), and subtract consecutive windings to count vortices in those strips of a \(4P\) cylinder. Use 2,048 and 4,096 points around each loop. Also record the first change from harmonic seven to four in the intensities \(|r_7(y)|^2-|r_4(y)|^2\), averaged over the interval \(y\pm1/P\). At both wall widths each of the two initial four-to-five controls showed **five** consecutive seven-site rows. Starting from the original five-row state, \(k=+1,+2,-1,-2\) produced six, seven, four and three rows, respectively, for both choices of splice. The fourier crossover in the prepared sharp states for these four choices occurred at normal depths \(6.05,7.00,4.18,3.23\). Thus the initial states genuinely sample the shifted interface.

**Status: numerical evidence.** All 20 relaxed fields retained the prepared number of consecutive seven-site rows. The table gives the best observed energy per physical line length at each measured row count. The two independent four-to-five starts reproduce the previously saved five-row line energies at both wall widths within \(7\,10^{-11}\) for each start. The best control at each width agrees within \(3.1\,10^{-11}\).

| Consecutive seven-site rows | Sharp wall | \(w=0.09\) |
|---:|---:|---:|
| 3 | 0.0804923624501 | 0.1261344090446 |
| 4 | 0.0803611962768 | 0.1259975185690 |
| 5 | **0.0803180473032** | **0.1259922653865** |
| 6 | 0.0803521968389 | 0.1260251687981 |
| 7 | 0.0803911668750 | 0.1260679311700 |

At \(w=0\) adding the fifth row lowers the energy by \(4.315\,10^{-5}\), while adding the sixth raises it by \(3.415\,10^{-5}\). At \(w=0.09\) these changes are \(-5.253\,10^{-6}\) and \(+3.290\,10^{-5}\). The seventh row raises the energy at both widths. All tests with 4–7 rows reached gradients below \(1.5\,10^{-8}\). Three of the four three-row runs hit their iteration caps, including the lowest entries in the table; the respective gradients for the displayed three-row sharp and smooth entries are \(2.51\,10^{-7}\) and \(2.97\,10^{-6}\). They are feasible upper bounds. Another three-row trial at \(w=0.09\) converged to \(0.1261528130431\) with gradient \(1.33\,10^{-8}\).

**A bulk scale for comparison.** A seven-site crystal exactly commensurate with \(T\) has tangential lattice spacing \(p=T/7=0.9897433\,\ell\). For an ideal uniformly strained one-flux film use the basis \((p,0),(p/2,1/p)\) and
\[
 \beta_p=\sum_{m,n\in\mathbb Z}\exp[-\pi(p^2(m+n/2)^2+n^2/p^2)] .
\]
At chemical potential \(\mu=\Theta_\triangle\), minimizing \(\beta_p \rho^2/2-\mu\rho\) over mean density \(\rho\) gives a bulk penalty per added layer \((7/T)\Theta_\triangle(\beta_p-\Theta_\triangle)/(2\beta_p)\), approximately \(4.89\,10^{-5}\). This comparison concerns a uniformly strained infinite lattice, and makes no estimate of the wall/interface interaction or of when asymptotic layer additivity begins.

**AI adversarial review.** A naive seven-orbital shift would alter the far sublattice. The registry shift and phase above return its prescribed coefficients exactly. The two pre- and post-relaxation winding counts and the displaced diffraction boundary diagnose actual row insertion. The correct five-row energy serves as an independent nonlinear positive control. The table orders the attained finite-period configurations; a universal optimal layer count, the normal infinite-width limit and competitors with other tangential periods remain open.

The script [wall-row-insertion.py](wall-row-insertion.py) and its [20 stored relaxed fields](wall-row-insertion.json) give coefficients, starting and optimized layer counts, optimizer residuals and timings. The single-thread NERSC calculation took 24.55 seconds.

~~~text
python wall-row-insertion.py --output wall-row-insertion.json
~~~

## Continuation through the crossing of the original branches

**Status: numerical evidence.** At \(H=22\) start separately from the converged three-, six- and seven-row \(w=0.09\) trials. For the three-row seed use the converged trial with energy \(0.1261528130431\). Continue each in order to \(w=0.09598,\ 0.09646,\ 0.10\), optimizing all complex coefficients and the registry, without new noise or additional layer insertions. All nine continued fields retain their counted number of rows.

| \(w\) | Three rows | Six rows | Seven rows | Best feasible original branch | Six-row excess |
|---:|---:|---:|---:|---:|---:|
| 0.09598 | 0.131729604132 | 0.131606781809 | 0.131650062624 | 0.131574094482 | \(3.26873\,10^{-5}\) |
| 0.09646 | 0.132169025825 | 0.132063890363 | 0.132107214069 | 0.132030605488 | \(3.32849\,10^{-5}\) |
| 0.10000 | 0.135577373486 | 0.135474583101 | 0.135518228831 | 0.135287262768 | \(1.87320\,10^{-4}\) |

For the comparison column, take the nearest saved coefficient list of each of the original primitive, four- and five-row branches and evaluate its unmodified coefficients in the objective at the exact target \(w\). Take the best of these three feasible energies. This comparison requires no interpolation of the energy or reoptimization of the original branches. The largest optimizer gradient for the nine new trials is \(5.19\,10^{-7}\) for three rows at \(w=0.09646\), where the iteration cap was reached. All other gradients are below \(1.17\,10^{-8}\). The six-row competitor is closest to the incumbent at each of the three tested widths, but exceeds it at each one. This finite continuation is not an exclusion of crossings at other wall widths. [Nine saved fields and exact-target reference evaluations](wall-row-continuation.json)

~~~text
python wall-row-insertion.py --output wall-row-continuation.json --continue-layers
~~~
