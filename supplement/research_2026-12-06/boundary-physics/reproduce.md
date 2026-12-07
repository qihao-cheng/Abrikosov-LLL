# Reproducing the straight-wall comparison

The saved complex fields, expressed in the orbitals defined in the report, suffice to reproduce the two figures, line energies, pressure sums, and roots. The energy unit per physical wall length is \(g\bar n^2\sqrt{A_\Phi}\). Use a fresh working copy of this directory to rerun optimizations. Some drivers resume existing JSON files by design; for a fresh solve, direct them to new outputs or start with only the scripts. The runs used a single BLAS thread per Python process on NERSC login nodes. Set `OPENBLAS_NUM_THREADS=1`, `OMP_NUM_THREADS=1`, and `MKL_NUM_THREADS=1` before invoking Python. The figures and small independent checks can be regenerated with NumPy, SciPy, and Matplotlib.

## Recover the reported signals from the saved coefficients

```sh
python optical-wall-check.py --input wall-data.json --output wall-realspace.json
python optical-wall-check.py --input wall-challenge.json --output wall-challenge-realspace.json
python wall-crossing-check.py
python imaging-transfer.py
python density-readout.py
python commensuration.py
python plot_optical_wall.py
python plot_reconstruction.py
python plot_surface_branches.py
pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error straight-wall.tex
```

The first two invocations integrate the density and its square in physical space and refine zeros of the complex field. The crossing check repeats the integrals at two normal depths and quadrature resolutions. The reconstruction figure also computes its row markers directly from winding and a complex root solve over the entire plotted field. Panel (d) uses Gaussian pair sums for the Fourier coefficients of the density; the magnetic-gauge phase cancels.

The imaging transfer check uses the Gaussian intensity point-spread standard deviation \(0.670\,\mu{\rm m}\) and magnetic length \(1.6\,\mu{\rm m}\) from the transport experiment. The same uniform field is used for both conversions. It convolves the two-dimensional LLL density before normalizing the Fourier amplitude. For an orbital density pair centered at \(u=(k_j+k_{j+m})/2\), a Gaussian optical width \(s\) in model length units maps \(e^{-2\pi(y-u)^2}\) to \((1+4\pi s^2)^{-1/2}e^{-2\pi(y-u)^2/(1+4\pi s^2)}\) and multiplies mode \(m\) by \(e^{-2\pi^2 s^2 m^2/T^2}\). Direct sampled-field Fourier integration and Gaussian quadrature verify the formula. The benchmark incorporates optical blur. Noise, thermal motion and preparation of a low-Landau-level-mixing crystal are separate experimental inputs. [Published apparatus and density calibration](https://arxiv.org/pdf/2304.10468).

## Repeat the nonlinear searches

```sh
python wall-solver.py --output wall-data.json
python wall-solver.py --walls 0 .5 1.5 --widths 10 --periods 3 4 --output wall-data.json
python wall-challenge.py --baseline wall-data.json --output wall-challenge.json
python wall-crossing.py
python wall-crossing.py --width 22 --output wall-crossing-depth22.json
python wall-reconstruction-depth.py --phase depth --output wall-reconstruction-depth.json
python wall-reconstruction-depth.py --phase move --output wall-reconstruction-depth-move.json
python wall-reconstruction-depth.py --phase polish --output wall-reconstruction-depth-polish.json
python wall-reconstruction-depth.py --phase double --output wall-reconstruction-depth-double.json
python wall-reconstruction-depth.py --phase cross --output wall-reconstruction-depth-cross.json
```

The order of the first five invocations matters. The sharp-wall challenge uses both independently relaxed bulk orientations and tests finite layers of the competing orientation and high-amplitude random starts. The continued search translates the crystal registry through cell endpoints, reindexes the coefficients consistently, then reoptimizes. The unwrapped registry and force residual matter near the apparent branch crossing. The depth and doubling tests use the saved sharp-wall competitor at the same physical dividing plane.

The [intermediate-angle experiment](angle-scan-computation-record.json) and [Bloch curvature checks](wall-bloch.md) give their additional commands, discretizations, seeds and search ranges. The [depth and winding audit](wall-reconstruction-depth.md) records the normal-width, tangential-doubling, and displaced-interface tests. The [nonlinear search record](wall-results.md) describes the baseline trials whose optimizers terminated at the iteration limit. The attained surface energies are numerical estimates at fixed far crystal, not certified infima of the half-plane problem.

The [three-branch logistic competition](wall-incommensurate.md) and [Gaussian step](wall-erf.md) include the further seeds and commands required for Figures 1 and 3. The compact logistic series is [wall-incommensurate-series.json](wall-incommensurate-series.json). It contains the energies per unit length and crossovers for each normal depth. The five-row configuration was originally reached from a pattern with eight putative tangential periods. Its final seven-vortex rows and the extra layer are determined from the relaxed field.

The [complete-row insertion trials](wall-row-insertion.md) give the layer-preserving seeds and controls for three through seven rows. The [longer-wall test](wall-pell-test.md) gives the commands for the 26-to-15 spacing comparison, its normal cutoff and finite iteration budget. The commensuration formula and its separate bulk-only normalization are given in [the strain calculation](commensuration.md).
