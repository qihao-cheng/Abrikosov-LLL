# From renormalized energy to hexagonal cells on the sphere

**[Five-page English proposal](proposal.pdf)** · [Editable Typst source](proposal.typ) · [当前研究状态](STATUS.md) · [会面提纲与本人复述清单](meeting.md)

Pages 1–2 introduce spherical Fekete points and the Gaussian packing input. Pages 3–5 give the renormalized-energy interface, the conditional sphere theorem, the numerical evidence and the low-temperature application. The results are AI-assisted working proofs conditional on the stated unreviewed manuscripts. Independent human verification and an assessment of priority are pending. [Current results and shared GL interface](STATUS.md)

## Main research line

| File | What to read |
|---|---|
| [Direction decision](round-gate.md) | The novelty and feasibility checks for the sphere and plasma, the September–November competition scan, and the limits of the search. |
| [W stability](W-stability.md) | The heat weights in three conventions, law-preserving screening, the Palm short-pair budget, equality classification and window scales. |
| [Sphere proof](sphere-fekete.md) | Section 0 proves the logarithmic count directly from Kitamura and Gruber. The tagged-field argument and the Riesz recovery family are recorded separately. |
| [Fekete literature](prior-art-fekete.md) | Theorem-by-theorem hypotheses for the conditional log corollary, including short-pair exclusion, packing stability and recovery of the original cells. |
| [Low-temperature plasma](prior-art-ocp.md) | A jittered-lattice energy/entropy bound on compatible tori and for thermodynamic minimizing laws, with a remaining gap for prescribed locations in traps. |
| [Sphere experiments](experiments/sphere/README.md) | Eight log-energy relaxations with saved coordinates, cell counts, forces and Euler checks, plus a regular-tetrahedron normalization test. |
| [Gaussian fallback](phase3-notes.md) | Frozen screened-potential scope, three diffraction regimes, and a [linear bound for bounded periodic motifs](finite-motif.md). |

**Review materials.** [Original review](REVIEW_claude_2026-11-03.md) · [Independent geometry calculations](geometry-audit.md) · [Certificate normalization and the satellite example](certificate-audit.md) · [Comparison with planar packing and quantization theorems](prior-art.md).

## Original idea

[English translation](idea.en.md). All ten sections, both tables and the original status markers are preserved. Its conjectures describe the starting point of the project. The proposal and proof notes record which ones survived investigation.

## Read the argument in order

| File | What it establishes |
|---|---|
| [Certificate margins](certificate.md) | Extracts a common explicit quadratic lower bound for both Gaussian slacks from the original Bernstein inequalities, including the exceptional half-cell. Records the finite checker and its verification boundary. |
| [Energy and shell moments](derivations.md) | Controls the two slacks on energy-realizing windows, removes the forward-peak cutoff error, transfers the estimate to screened mixtures and gives a periodic identity with a sharp solvable case. |
| [Six-neighbor theorem](local-order.md) | Converts the short-pair budget into a hard-disk packing, then uses truncated Voronoi areas to locate six near neighbors at most sites. |
| [Growing windows](windows.md) | Matches most neighborhoods of radius proportional to $q^{-1/24}$ to a rotated triangular patch, with exceptional fraction and positional error of order $q^{1/12}$. |
| [True-shell intensities and texture](true-shells.md) | Recovers fixed-band radial weights and an isolated-shell RMS width. Gives a test against local orientation mixtures for nonradial diffraction. |
| [A peak on the first false shell](experiments/false-shell-example.md) | Builds a two-phase near-minimizer with an exact positive diffraction atom at $s=40$. Supplies a lower obstruction to improving the general bound. |
| [Linear bound for Bravais phases](linear-band.md) | Obtains the linear upper bound for unimodular Bravais lattices and finite macroscopic sectors made from them. The proof identifies the gap for general configurations. |

Here $q=\delta_\alpha/c_\alpha(1)$. The constants can be small, and all large-window limits precede the small-deficit limit. The experiments use controlled mathematical configurations.

## Reproduce the numerical controls

From this folder run `python experiments/run.py`. The script uses the Python standard library and writes into [experiments](experiments/README.md). The [experiment notes](experiments/analysis.md) give analytic expansions, cutoff estimates and normalizations. The [figure](experiments/scaling.svg), [strain table](experiments/strain.csv), [satellite table](experiments/satellites.csv) and [false-shell table](experiments/false-shell.csv) are the data used in the proposal. The [computation record](experiments/computation-record.json) identifies the executed code, output checks and evidence level.

To build the PDF, run `typst compile proposal.typ proposal.pdf` in this folder. The source uses the local vector figure, Libertinus Serif and Calibri. It was rendered with Typst 0.15.1. The manuscript links in the proposal open the primary sources; the original local papers are not duplicated in this folder.
