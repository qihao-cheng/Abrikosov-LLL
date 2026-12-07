# The Abrikosov ratio in a magnetic cell

The November 3 English lecture notes develop the London kernel, renormalized vortices and the Fourier energy method. Their final section records the research questions as they stood at the time. [Lecture notes (PDF)](english/gl_lattice_notes_en.pdf) · [Self-contained XeLaTeX source](english/gl_lattice_notes_en.tex)

The November 4 draft records a derivation of the triangular lower bound on a magnetic torus of arbitrary integer flux. It constructs a positive measure from the overlaps of a pure state with magnetic translates, proves positivity of its Fourier transform, and pairs the two measures with the planar Gaussian certificate. The [English derivation](periodic-gaussian-bound.md) follows the argument in the dated source. The [early TeX manuscript](https://github.com/qihao-cheng/Abrikosov-LLL/blob/29f24fdce994ed1bf5558b639113504e1fb05a12/paper/abrikosov_gaussian_certificate.tex) fixes the original mathematical text at that commit.

| Question | Mathematical record | Data and checks |
| --- | --- | --- |
| Can a cell of more than one flux quantum lower the ratio? | [Original overlap and Gaussian argument](periodic-gaussian-bound.md) | [Weyl formula and linear programs](experiments/) |
| Which pure states reach the bound? | [Early rigidity proof](https://github.com/qihao-cheng/Abrikosov-LLL/blob/29f24fdce994ed1bf5558b639113504e1fb05a12/paper/parts/torus_rigidity.tex) | [Finite-cell stability tests](experiments/stability/) |
| How little can it cost to move zeros? | [Early phase argument](https://github.com/qihao-cheng/Abrikosov-LLL/blob/29f24fdce994ed1bf5558b639113504e1fb05a12/paper/parts/zero_soft_mode.tex) and [two-grain construction](https://github.com/qihao-cheng/Abrikosov-LLL/blob/29f24fdce994ed1bf5558b639113504e1fb05a12/paper/parts/two_grain.tex) | [Zero displacement](experiments/zero_soft_mode/) and [local row projections](experiments/local-grains/) |
| What does a free boundary gain? | The two-sided disk theorem in the [current manuscript](../../paper/main_v2_share.tex) | [Polynomial competitors, coefficients and fitted exponents](experiments/disk-rate/) |
| How does the lowest Hessian eigenvalue depend on the cell? | The fixed-holonomy dispersion theorem and the interval proof in Appendix A | [Bloch spectra and interval certificate](experiments/fixed-cell/) |
| Which assumptions yield a spherical defect bound? | [Related Fourier and Fekete notes](../fourier_stability_proposal/) and Appendix B of the current manuscript | [Ordered-energy and coordination data](experiments/sphere-rate/) |
| Which planar estimates were checked in Lean? | [Gaussian margins and radial interpolation probes](lean/) | [Axioms of the selected declarations](lean/axiom-results.json) |

The later disk trial yields a positive gain of at least order $1/R$ without the planar certificate. Bounding the gain above by the same order uses the torus inequality. For the local Hessian the natural parameter is the shortest reciprocal length. Bounded-shape cells and one-row cells can therefore have different powers of the flux. These later statements have their own proofs in the current manuscript and should be distinguished from the results present in the November 4 commit.
