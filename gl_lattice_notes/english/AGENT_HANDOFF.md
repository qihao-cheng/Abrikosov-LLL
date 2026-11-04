# Continuation guide for subsequent agents

This directory connects GL theory, the London point model, the Coulomb renormalized energy W, Gaussian universal optimality, and energy stability. The first section of the notes is the canonical notation and normalization table. Use distinct symbols for the electromagnetic vector potential and the triangular lattice.

## Start here

1. `sections/00_scope_notation.tex`: common conventions.
2. `sections/04_research_handoff.tex`: objectives, dependencies, and task completion criteria.
3. The physics, renormalization, or Fourier chapter relevant to the current question. The bibliography is at the end of `main.tex`.

## Core normalizations

- Physical fields: `A_em`, `B`, and vacuum permeability `mu_0`; physical density `rho_phys`.
- Lengths: `xi_coh` and `lambda_L`; `kappa_GL = lambda_L / xi_coh`.
- Mathematical GL: `x = r / lambda_L`, `epsilon = 1 / kappa_GL`, dimensionless vector potential `a`. The background vorticity `mu_bg` is distinguished from vacuum permeability.
- Density one: `y = sqrt(rho_phys) r`, `L = lambda_L sqrt(rho_phys)`.
- Fourier kernel: `exp(-2 pi i x dot xi)`; physical wave vector `k = 2 pi sqrt(rho_phys) xi`.
- Gaussian: `k_alpha(x) = exp(-pi alpha |x|^2)`. Pair energies are ordered and normalized per point.
- W: `-Delta U = 2 pi (sum delta_p - rho)`. Field energy includes `1/2`, and W is normalized per unit area. Divide by rho to obtain the energy per point.
- Unit-winding self-energy counterterm: `+pi N log eta`. The positive divergence is `pi N log(1/eta)`.
- Physical London unordered-pair coefficient: `C_L = Phi_0^2 / (2 pi mu_0 lambda_L^2)`. Physical per-point energy excess is the mathematical ordered-pair excess multiplied by `C_L/2`.
- Core constants: `gamma_core = pi c_core`; the latter is defined in the physics chapter.

## Interfaces that must remain explicit

For renormalization, record the cutoff radius, reference length, ultraviolet self-energy subtraction, infrared neutralizing background, outer-boundary or zero-mode terms, and the order of limits. Comparing regulators requires matching their finite constants.

For stability, record the configuration assumptions, energy-realizing sequence, fixed observation band, forward-peak treatment, certificate zero set, and nondegeneracy constant. An RMS conclusion relative to a specified true shell additionally requires the band to lie within that node's nearest-node cell and its mass to have a positive lower bound.

## Priorities

1. Review and freeze the joint Fourier moment theorem and London corollary.
2. Independently check the project's growing-window geometry, exceptional-pair counts, and diffraction-tail estimates. Find the existing arguments through `SOURCE_MAP.md`.
3. Improve certificate constants on the first few shells; add London numerical tests and finite-window comparisons.
4. Use the fixed-cell W-excess integral to study periodic stability, then check whether screening preserves the desired observables.
5. Quantify the comparison between GL next-order excess and mean W excess, including vortex-extraction and scattering-observable errors.

Track dependent conclusions when changing an input. Distinguish cited theorems, direct derivations in these notes, project arguments awaiting review, and new research targets. Successful compilation does not change a claim's proof status.
