# Lean formalization of selected Abrikosov arguments

This project targets Lean 4.34.1 (commit `5045d0056413266e57c625dcd7c365b10e377c52`)
and Mathlib `d13f23b723b8a846827a245b89c10fc7d3f11612`. It was written against
the December 6, 2026 version of the manuscript. The results below specify
their integrability hypotheses, arithmetic domains and external inputs.

## Reproduction

From this folder, with `elan` and Git available, run

~~~sh
lake exe cache get
lake build
lake env lean Audit.lean
~~~

The default targets use the pinned Mathlib and Lean's standard library. The
manifest includes the transitive Git revisions. `Dyadic.lean` and
`SquareCell.lean` can also be checked directly with `lean -j 1 FILE.lean` on a
fresh installation of the pinned compiler, without fetching Mathlib.

`AtomicBridge.lean` separately imports the audited `AtomicMargins.lean`
(under [gl_lattice_notes/lean](../../gl_lattice_notes/lean/AtomicMargins.lean)) and the upstream `OAI` modules. To check it
in another environment, build the upstream triangular modules from commit
`4eaee87548250b2682affda7d05d947c05554bae`, then compile `AtomicMargins.lean`
to `AtomicMargins.olean` with that checkout's `lake env lean -o`. Put the
directory containing the resulting `.olean` plus all the checkout's package
library directories on `LEAN_PATH` when checking `AtomicBridge.lean`.

The initial `verification.json` records an earlier Lake target list. The final package configuration is recorded in `verification-lake.json`. The module source hashes match the successful receipts
`verification.json` (16 printed declarations), `verification-finiteoverlap.json`
(six) and `verification-atomic.json` (six). The 28 distinct transitive axiom
reports contain only `propext`, `Classical.choice` and `Quot.sound`. Independent
Windows checks of the standard-library arithmetic are recorded in
`verification-dyadic.json` and `verification-square.json`.
The complete package build in `verification-lake.json` reused all 3,323
prerequisite targets, compiled all four portable modules, and then
reran `Audit.lean`. The upstream bridge has its own successful receipt.



## What each theorem proves

| Source | Theorems | Scope and connection to the manuscript |
| --- | --- | --- |
| `Abrikosov.lean` | `split_unit_atom`, `two_slacks` | For arbitrary real integrable data, splitting a unit Dirac mass, the Fourier pairing of the complete measures, and calibration at the origin give the exact identity `eq:two-slacks`. The pairing and calibration appear as hypotheses. The conclusion is derived with Bochner integrals. |
| `Abrikosov.lean` | `sharp_and_contact` | Two nonnegative integrable slacks yield a nonnegative deficit. Equality is equivalent to the two slacks vanishing almost everywhere for the corresponding measures. Lattice classification of such a zero is a separate argument. |
| `Abrikosov.lean` | `doubled_margin`, `signed_test`, `perturbation` | The same radial off-origin measure on both sides gives twice a common lower bound. Domination of the signed interpolation remainders yields an integral bound with the same constant. If a change in energy is relatively bounded by the deficit and the relative coupling is strictly smaller than one, both quantitative bounds and equality propagate. Identifying a given torus state with this measure uses the manuscript's form factor and Fourier identity. |
| `Abrikosov.lean` | `amplitude`, `disk_coefficient_remainder`, `disk_slope_transfer`, `disk_trial_bound` | Exact quartic square completion (`eq:amplitude`), the finite-radius discrepancy-to-ratio remainder, convergence of the ratio slope to θ² times any discrepancy slope along the same filter, and conversion of a boundary trial inequality into a positive-part ratio bound. The limit theorem explicitly assumes convergence. The existence or value of the unrestricted disk coefficient is outside the theorem. |
| `Abrikosov.lean` | `phase_strict` | For positive squared ray distance, a quadratic variance gap and a sufficiently small quartic energy error imply a strict inequality. Applying this scalar step requires the independently proved variance and energy estimates. |
| `Dyadic.lean` | `divisibility` | For all integers p,s and all natural k, divisibility of p²−ps+s² by 4ᵏ is equivalent to divisibility of both p and s by 2ᵏ. The proof gives the parity step and the full induction used in the dyadic phase obstruction. |
| `SquareCell.lean` | `discriminant`, `discrete_gap`, `pell_attains` | The integer Eisenstein Gram distortion equals (U+V)²−3N². For nonzero determinant it is at least one, by infinite descent in the hypothetical equality. Pell pairs attain one. This is the arithmetic step in the square-period Bravais result. The conversion to energy uses the theta variation. |
| `FiniteOverlap.lean` | `inverse_power`, `forward_correlation`, `ambiguity_self_dual`, `cyclic_self_dual`, `cyclic_fourier_quarter_turn`, `cyclic_total_mass` | Starting from one complex vector, expand its ambiguity intensities and prove their finite Fourier self-duality. For the explicit cyclic negative-sign DFT, the transformed intensities acquire a quarter turn and a unit vector has total overlap mass N. The cyclic statements prove character orthogonality for the concrete characters. Identification of these coordinates with the analytic torus Hilbert space uses the manuscript's magnetic-translation basis. |
| `AtomicBridge.lean` | `margin_pos`, `normalizer_upper`, `compact_all_radii`, `compact_first_shell`, `calibration`, `calibrated_compact_margin` | Imports the actual physical two-sided Gaussian slacks and pinned Poisson theorem. A uniform constant works on each compact parameter interval [1,B]. It gives a short-pair margin as well as an exponentially weighted margin for every radius, and the positive-scale Gaussian pair is calibrated by the full real-valued theta sum including the origin. On [1,B] both statements use the same witness. |

The additional theorem `positive_mixture` integrates a componentwise
coercivity estimate over a positive measure on the parameter space. Its
conclusion gives the integrated stiffness explicitly and identifies the
zero set, assuming the component energies vanish on the reference states.
It only needs positive measure on the support of the integrable weight.

## Remaining mathematical interfaces

The torus Landau-level Hilbert space, its reproducing projection, full
Bloch spectrum, projective equality classification for arbitrary integer
flux, boundary optimization, bad-window matching and spherical Voronoi
counting are proved at manuscript level. This project does not register
them as Lean axioms. The integration lemmas make the missing Fourier and
geometric bridge from actual torus states explicit. The existing atomic
interpolation and margin developments provide additional, separately
verified upstream inputs.

## Checks on quantifiers and possible failure modes

The factor two in `doubled_margin` requires both terms to use the same
radial pushforward. Two arbitrary positive Fourier-paired measures have
separate weighted integrals. In `sharp_and_contact`, equality means
almost-everywhere vanishing with the indicated measure. For an atom of
positive weight this gives genuine pointwise vanishing. At the coupling
threshold the zero-set assertion in `perturbation` can fail: take δ=C=1,
ε=1 and B=−1.

In `compact_all_radii`, d must be nonnegative and at most the distance to
each **positive** interpolation node. On the first cell, s≤1 implies
1−s≤|s−n| for each such node n, including s=0. For the upper endpoint B,
0<z(α)<Z and 1/z(α)≤π(B/b−h), so Q(1)Z exp(π(B/b−h)) is an *upper* bound
on the denominator. The resulting *lower* margin deteriorates as B grows.
The same `gaussianPair` occurs in the calibration and the uniform bound.

A zero determinant is an excluded case of `discrete_gap`: the zero pair
has zero distortion. A Pell pair witnesses equality in this integer
inequality. Passing from distortion to energy and determining the
best unrestricted magnetic-periodic state require separate mathematics.
