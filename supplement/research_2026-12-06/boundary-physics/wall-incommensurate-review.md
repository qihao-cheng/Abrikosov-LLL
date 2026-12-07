# Cross-checks of the three 30-degree wall branches

**Status.** AI numerical and mathematical review. The energy rankings concern the attained stationary profiles in the specified finite cells.

| Risk | Test and consequence |
|---|---|
| Comparing different physical reference surfaces | Every run uses the primitive \(P=\sqrt3\ell\), the same dividing plane \(y=0\), and the same pair-center bulk subtraction. Lattice periods in the five- and twelve-site challenges are \(3P\) and \(7P\); the energy is always per physical line length. |
| A false energy difference from an endpoint registry force | The optimizer first varies the registry freely, then reduces the registry by the exact integer shift and orbital gauge factor and polishes the result. Across the full 142-point branch data, the direct physical normal-force residual is at most \(7.75\cdot10^{-8}\), and the independent energy discrepancy is at most \(4.79\cdot10^{-11}\). This is well below the \(5.13\cdot10^{-6}\) advantage at \(w=.09,H=14\). |
| Counting the imposed seed instead of the observable vortices | Five- and twelve-site seeds produced distinct numerical five- and twelve-site configurations but neither beats the two known energies at the selected widths. The winning eight-site seed produces a seven-site first row. Actual zeros and the leading physical density harmonic agree. |
| Mistaking a hidden pairwise crossing for a change of lowest energy | At each computed root both branches were compared with the third. The direct deeper/primitive equality at \(H=30,\ w=.09644562\) lies above the shallower branch. The two exchanges of the lowest of these three occur at .09598036 and .09645569. |
| Finite-strip drift comparable to the width of the three-branch window | The first exchange shifts from .09584297 to .09598032 when going from \(H=14\) to 22, which is significant on this scale. From \(H=22\) to 30 its shift is \(4.6\cdot10^{-8}\). The second shift between the two larger depths is \(2\cdot10^{-9}\). These are convergence tests, not certified infinite-depth error bounds. |
| The two seven-site branches could be translated copies of the same density | The comparison holds the physical wall fixed; pure tangential shifts preserve the normal traces and their crossover location. The seven/four intensity crossover changes from 4.221 to 5.165, and a fixed normal band acquires an extra seven-site row. Thus the difference survives arbitrary origin choice along the wall. |
| A small phase-grid error could create spurious deep defects | The Landau-gauge field winds increasingly fast in \(x\) with increasing \(y\). The depth-check script removes the local common phase for each winding plaquette and compares recovered roots with independently sampled total horizontal winding. Defect claims are confined to the interface cluster, with an interior periodic Delaunay triangulation. |

**Reproduction.** Use one CPU core with \(\texttt{OPENBLAS_NUM_THREADS=OMP_NUM_THREADS=MKL_NUM_THREADS=1}\). The working environment used Python 3.12.9, NumPy 2.3.2 and SciPy 1.17.1. The alternate profiles are deterministic and their parameters are stored by name in the [challenge file](wall-incommensurate.json). Forty-eight optimized starts took about 95 seconds in total. The main continuation and subsequent depth-30 refinement took about 21 and 8.5 seconds, respectively, excluding SSH and the separate geometry check. Commands below assume the existing endpoint inputs are in the same directory.

~~~sh
python wall-incommensurate.py
python wall-incommensurate-check.py
python wall-incommensurate-branches.py
python wall-incommensurate-depth.py
~~~

The [compact series](wall-incommensurate-series.json) is the input for plotting. Its \(\texttt{runs}\) have branch ID, period, softness, strip depth, energy, raw gradient, dominant harmonic and root counts. The [full records](wall-incommensurate-branches.json) additionally retain the optimized complex coefficients, zeros and physical integral. The [geometry data](wall-incommensurate-depth.json) retain the normal diffraction profiles, individual vortices, winding counts and periodic Delaunay degrees. Labels in these files describe how the branch was initialized. For physical labels use **shallower seven-site layer** for \(\texttt{seven_seeded}\), and **deeper seven-site layer** for \(\texttt{eight_seeded}\).
