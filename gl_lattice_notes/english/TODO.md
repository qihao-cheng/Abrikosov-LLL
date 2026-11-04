# GL and triangular-lattice stability TODO

First milestone: the course presentation on December 15, 2026. The immediate objective is a reviewable Gaussian/London stability result. Develop quantitative transfer to periodic Coulomb energy, nonperiodic W, and full GL in that order. Definitions and notation are fixed by the lecture notes; use this file to record progress.

The existing notes already contain derivations and experiments. The review tasks below do not assert that those proofs have received independent confirmation.

## Main theorem and proof review

- [ ] Fix models and normalization. Check SI units, mathematical GL variables, density-one coordinates, pair counting, and physical wave vectors. Completion: new derivations have no undefined scales or unexplained factors of 2, 2 pi, or density.
- [ ] Freeze a main theorem. State the joint shell-moment bound on fixed frequency bands and the London corollary, including configuration assumptions, observation sequences, parameter ranges, and constant dependencies. Completion: the theorem needs no oral qualifications.
- [ ] Review Fourier and mixture proofs. Check the forward peak, the order of the two cutoffs, the nonnegative quantities used in Fatou's lemma, and the common observation sequence. Deliver a record of the key steps and any gaps.
- [ ] Review the geometry/diffraction interface. Check six-neighbor structure, propagation of orientation, two-sided window matching, exceptional points, and long-range tails. Deliver the qualitative conclusion, provable exponents, and their dependencies. A progress flag does not constitute a proof.
- [ ] Review the RMS statement for a specified true shell. Verify that the frequency band lies in that node's nearest-node cell, that its mass has a positive lower bound, and that the radius/squared-radius conventions agree.

## London application and course deliverable

- [ ] Improve rigorous constants on the first few shells. Certify lower bounds on a compact Gaussian-parameter interval and integrate them into London constants. Report the energy range in which the estimates are useful.
- [ ] Add London numerical examples. Use homogeneous strain and periodic displacement to test strong-peak motion and weak satellite intensity separately. Cross-check real-space and reciprocal-space energies and truncation errors.
- [ ] Refine the shell-40 and polycrystal controls. Vary grain fraction, orientation, window size, and band width. Separate finite-window bias from the thermodynamic limit.
- [ ] Fix a scattering observable. Specify the magnetic form factor, resolution, angular averaging, and specimen geometry, and write the map from the point-configuration measure to the measured signal.
- [ ] Check novelty and prepare the presentation. Compare with BRR and existing energy-optimality and local-optimality results. Deliver a main theorem, proof appendix, London application, numerical figures, and reproduction instructions.

## Coulomb and full GL extensions

- [ ] Derive periodic W stability from the same-cell Gaussian-excess integral. First fix the periodic cell and nonzero-frequency band, then check whether constants remain uniform across supercells. Deliver an estimate with errors or a precise obstruction from degenerating constants.
- [ ] Check the nonperiodic screening transfer. Quantify whether the boundary layer preserves local order, pair measures, or the chosen diffraction test. Record the required compactness, uniform integrability, and cutoff assumptions.
- [ ] Quantify the comparison between GL next-order excess and mean W excess. Choose the correct next-order energy scale, control vortex extraction, background variation, boundary effects, and recovery-sequence errors, and then transfer the observable.

When completing an item, record the inputs, the changed proposition, the proof/code location, the verification scope, and the remaining questions. A quantitative full-GL result is complete only when its error estimates have been established.
