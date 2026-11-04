# GL vortices and triangular-lattice energy stability

This directory contains the complete English edition of the introductory lecture notes. The assumed background is Maxwell's equations and basic quantum field theory. GL theory, vortex point models, and the classical-field renormalization procedure are developed from the beginning. The main comparison principles and renormalization calculations are included in the text.

## Reading and compilation

- Read `gl_lattice_notes_en.pdf`.
- Portable, self-contained LaTeX source: `gl_lattice_notes_en.tex`. It requires no other TeX source files.
- Maintenance sources: `main.tex` and the five files in `sections/`. The build script expands these into the portable source and compiles it.
- On Windows, double-click `build.cmd` or run `./build.ps1` in PowerShell.
- Dependencies: XeLaTeX, standard AMS packages, fontspec, and the Latin Modern fonts supplied with the TeX distribution. The English edition does not require Chinese fonts or ctex.
- Intermediate output goes into `build/`; the final PDF is written to this directory. Edit the maintenance sources and rerun the script when changing content. The portable source is a generated delivery copy.

The Chinese edition remains in the parent directory.

## Contents

1. `sections/00_scope_notation.tex`: model scope, proof status, common notation, and normalization.
2. `sections/01_gl_london.tex`: GL variation, length scales, vortex winding, the London PDE, the K0 kernel, pair-energy coefficients, core matching, and the SI/density-one dictionary.
3. `sections/02_renormalized_bridge.tex`: GL energy splitting, punctured-domain self-energy subtraction, backgrounds and boundaries, infinite-volume limits, density scaling, periodic Green functions, heat kernels, Ewald representations, and the Gaussian comparison leading to W.
4. `sections/03_fourier_stability.tex`: Poisson summation, packing and energy LP bounds, interpolation in dimensions 8 and 24, the planar certificate, the forward peak, energy-excess slacks, mixtures on a common sequence, true and spurious shells, and stability.
5. `sections/04_research_handoff.tex`: main-theorem templates, quantitative transfer to GL, proof dependencies, and task completion criteria.

`TODO.md` is the checkable work list, `AGENT_HANDOFF.md` is the continuation guide, and `SOURCE_MAP.md` locates the underlying papers and project arguments. The notation table in the first section is authoritative.

## Proof boundaries

The notes expand the model derivations, the main renormalization calculations, and the comparison principles. The full construction and arithmetic verification of the special Fourier auxiliary functions, screening constructions, GL compactness, and Gamma-convergence remain explicitly stated inputs from the literature. Existing project arguments about growing windows and transfer from geometry to diffraction retain their status as inputs awaiting independent review. Quantitative stability for the full GL model remains a research target.

The English edition preserves the derivations and proof-status qualifications of the Chinese edition. Translation checks compare labels, references, and mathematical content. Compilation and visual inspection check the resulting artifact; they do not replace verification of the imported theorems or project geometry proofs.
