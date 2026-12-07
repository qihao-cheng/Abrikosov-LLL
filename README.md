# The Abrikosov ratio in the lowest Landau level

**Qihao Cheng** · [Read the manuscript (PDF)](paper/main_v2_share.pdf) · [LaTeX source](paper/main_v2_share.tex)

The Abrikosov ratio is the mean of the squared particle density divided by the square of its mean. For fields in the lowest Landau level, the paper asks which zero configurations attain the triangular-lattice value and how much the ratio changes when the vortex lattice is distorted or meets a boundary.

Under a planar Gaussian Fourier certificate, the paper classifies equality on magnetic tori of arbitrary integer flux and gives a global stability estimate on each compatible cell. On a disk of radius $R$, a boundary variation gives a gain of at least $c/R$ for large $R$. The certificate gives the matching upper bound $C/R$. A direct Hessian calculation on a torus resolves the dependence of the local stability coefficient on cell shape. The radial correlation estimates additionally use a radial interpolation hypothesis. The final sections include predictions for vortex positions and density images at an optical wall, with the computed stationary branches identified explicitly.

## Record of the independent derivation

On **4 November 2026 at 14:30:56 UTC**, GitHub recorded the creation of this repository's `main` branch at commit `29f24fdce994ed1bf5558b639113504e1fb05a12`. At that time the repository was private. The draft in that revision states the triangular lower bound for every pure lowest-Landau-level state on an integer-flux magnetic torus, under the Gaussian minorant hypothesis. Its proof applies the minorant to the magnetic translation overlaps and uses the triangular contact conditions to identify the constant. The original wording, source files and GitHub activity record are preserved here. [Historical draft (PDF)](provenance/2026-11-04/paper/abrikosov_gaussian_certificate.pdf) · [Proof in the original commit, lines 232–267](https://github.com/qihao-cheng/Abrikosov-LLL/blob/29f24fdce994ed1bf5558b639113504e1fb05a12/paper/merged/torus.tex#L232-L267) · [Provenance and verification instructions](provenance/README.md)

Giovanni Di Fratta and Valeriy V. Slastikov submitted their preprint on **12 November 2026**. They derive the same magnetic-periodic bound from the Gaussian minorant and identify the triangular coefficient in the Thomas–Fermi limit for a rotating condensate. Cheng obtained the magnetic-periodic bound independently using the same upstream certificate. The November 4 record dates the private draft and its contents. The dated claim concerns the argument present in that revision. [Di Fratta and Slastikov, arXiv:2611.17543v1](https://arxiv.org/abs/2611.17543v1) · [Upstream Gaussian certificate, pinned revision](https://github.com/openai/math/tree/4eaee87548250b2682affda7d05d947c05554bae)

## Supporting material

- [Lowest Landau level states](paper/reading-notes/lowest-landau-level-states.pdf) derives the Gaussian-times-holomorphic representation and the quartic variational problem.
- [Torus, disk and stability notes](supplement/gl_lattice_notes/README.md) collect the early mathematical arguments, computational checks and Lean files.
- [Fourier stability and spherical logarithmic energy](supplement/fourier_stability_proposal/README.md) accompanies the spherical defect estimates.
- [Finite-size effects and vortex order](supplement/research_2026-12-06/README.md) contains the later derivations, numerical fields, and scripts for the disk, phase, and optical-wall calculations.

## Building the manuscript

With a TeX installation that includes pdfLaTeX, Latin Modern, and PGFPlots 1.18 or later, run the following from the repository root. The bibliography and the data plotted in the manuscript are embedded in the source.

```sh
cd paper
pdflatex -halt-on-error main_v2_share.tex
pdflatex -halt-on-error main_v2_share.tex
pdflatex -halt-on-error main_v2_share.tex
```

The manuscript includes a disclosure of the author's use of generative AI in developing and checking arguments, preparing the exposition, and working with numerical code and figures.
