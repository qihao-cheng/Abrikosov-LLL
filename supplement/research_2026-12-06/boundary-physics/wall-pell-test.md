# Sharp optical wall in a 15-period cylinder

**Question registered before the calculation.** For a \(30^\circ\) far crystal and \(15\) primitive wall periods, test a \(26\)-site aligned outer row against the registered termination. Start counter-oriented layers at depths 3, 5 and 7. Record the line energy before and after finite-step relaxation, the residual gradient, visible zeros and near-surface tangential density harmonics. The test succeeds as a variational comparison if a relaxed trial is below the registered branch; no local or global minimality is inferred from a finite iteration budget.

## Results — numerical evidence

Use the sharp optical wall of height \(2\mu\), contact coupling and areal bulk density one, and \(P=\sqrt3\ell\) with \(\ell^2=2/\sqrt3\). Length is in units of the square root of the vortex area. The total circumference is \(T=15P\); an outer row of 26 vortices has mean spacing \(T/26=1.07377484=0.99926008\ell\). The earlier \(4P/7\) state had spacing \(0.98974332\ell\). The squared log-strain at \(15P/26\) is smaller by a factor 194. This factor refers to the leading uniform-layer elastic cost, not the entire computed line energy.

The relaxation half-width was \(H=10\); beyond this width the orbital coefficients are fixed to the \(30^\circ\) crystal or to vacuum. For each planted field use the optimized primitive \(0^\circ\) sharp-wall profile on every 26th orbital, blended back to the registered far field across the indicated normal depth. The logistic interpolation width was 0.37, the tangential shift 0.20, and the relative phase 0.40. All active complex orbitals and the normal registry then varied. These deterministic starts use the same physical bulk subtraction. The reference primitive state was embedded exactly at the common circumference.

| Initial termination | initial line energy | final line energy | initial \(\|\nabla\sigma\|_\infty\) | final \(\|\nabla\sigma\|_\infty\) | iterations | first visible row count | outer power at harmonic 26 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Registered | 0.0823732883 | 0.0823732883 | \(4.71\,10^{-9}\) | \(4.71\,10^{-9}\) | 0 | 15 | \(<10^{-30}\) |
| Depth 3 | 0.2632075592 | 0.0807364763 | 0.0630 | \(8.70\,10^{-7}\) | 600 | 26 | 95.42% |
| Depth 5 | 0.2631873129 | 0.0807364808 | 0.0673 | \(1.26\,10^{-5}\) | 600 | 26 | 95.43% |
| Depth 7 | 0.2684242592 | 0.0809465835 | 0.0513 | \(1.07\,10^{-5}\) | 600 | 26 | 98.81% |

The three planted states reached the iteration cap. Already at that point all three are below the registered state; the best energy difference is \(-0.0016368120\). Independent real-space fourth-moment integration agrees with all four line energies within \(3.7\,10^{-15}\). The absolute force-balance residual for the best field was \(3.0\,10^{-8}\); it reached \(2.35\,10^{-5}\) in the depth-5 field.

The first row was counted from the complex zeros in \(0.55<y<1.12\) with line-averaged density at least \(0.1\). In the lowest trial the 26 heights range from 0.9674 to 1.0248, versus 15 at 0.9070 for the registered state. For the power column, set \(\widehat\rho_k(y)=T^{-1}\int_0^T|u(x,y)|^2e^{-2\pi ikx/T}dx\); the entry is \(\int_{0.55}^{1.12}|\widehat\rho_{26}|^2/\sum_{k\ge1}\int_{0.55}^{1.12}|\widehat\rho_k|^2\). The registered state's dominant harmonic in that band is 15 (69.45%). Wavelength selection survives this change of lattice compatibility in the tested states.

## Depth of the reconstructed layer

Use the fixed cuts \(0.55,1.48,2.43,3.36,4.30,5.23,6.16,7.09,8.02,8.95\). The difference of horizontal windings of the periodic part of the LLL section counts zeros between adjacent cuts. Calculations with 2,048, 4,096 and 8,192 tangential samples agree for every count. The final 8,192-point sampled minimum boundary modulus exceeds 0.015 for all four states; this is a numerical winding check.

| Starting depth | Winding counts in the nine successive strips |
|---|---|
| Registered | 30, 30, 15, 30, 30, 15, 30, 30, 30 |
| 3 | 26, 26, 26, 27, 30, 28, 17, 30, 30 |
| 5 | 26, 26, 26, 27, 30, 28, 17, 30, 30 |
| 7 | 26, 26, 26, 26, 26, 26, 26, 28, 30 |

The wider first winding strip contains both first primitive vortex rows, while the narrower first-visible-row counting interval isolates one. The depth-3 and depth-5 starts reproduce three outer strips with 26 zeros apiece. The count changes in the fourth strip. To compare normal Fourier profiles, average each \(|\widehat\rho_k(y)|^2\) in a window of length \(1/P\) centred at \(y\), one normal period of the bulk line density. Between \(y=0.55\) and \(9\), the averaged powers at \(k=26\) and \(k=15\) cross once, at \(4.15092\) and \(4.15085\) for these two states. Their unaveraged powers have additional crossings on the normal row scale. The higher-energy depth-7 trial retains 26 zeros in seven strips. Its averaged powers cross at \(6.9964,7.5265,7.7823\). This contrast gives no unique layer thickness or infinite-wall wetting criterion.

## Reproduction

With [wall-data.json](wall-data.json), [wall-challenge.py](wall-challenge.py), [wall-solver.py](wall-solver.py) and [optical-wall-check.py](optical-wall-check.py) in this directory, run the first command below with NumPy 2.3.2 and SciPy 1.17.1. It used one NERSC login-node thread for 14.22 seconds with no scheduler or random numbers. The second command only reevaluates the archived fields and was checked locally with NumPy 1.26.4 and SciPy 1.13.1.

~~~sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python -u wall-pell-test.py
python wall-pell-test-depth.py
~~~

The [full solver record](wall-pell-test.json) includes all coefficients, initial and final energies, gradient diagnostics, first visible roots and power spectra. The [depth record](wall-pell-test-depth.json) includes raw and moving-average crossing locations, winding checks and sampled normal profiles.
