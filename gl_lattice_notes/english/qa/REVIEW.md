# English edition verification

Date: November 3, 2026.

## Deliverables

- `../gl_lattice_notes_en.pdf`: 42 A4 pages.
- `../gl_lattice_notes_en.tex`: standalone source generated from `main.tex` and the five section files; this standalone source was the actual compilation input.
- English README, TODO, agent continuation guide, and source map.

## Translation checks

All 161 labels retain the same order as in the Chinese section sources. All source paths in the English source map resolve. The English prose, source files, and supporting documents contain no residual Chinese characters.

The physics chapter preserves its display equations and inline mathematical expressions exactly. The Fourier chapter preserves the mathematical blocks, with the text inside one formula translated into English. Normalized labeled equations in the renormalization chapter were compared automatically; four differences were inspected individually:

- `w:finite-renormalized`: alignment, line breaks, and an extra grouping around the limit.
- `w:periodic-approximation`: the wording and placement of the condition specifying configurations periodic with respect to the lattice n Lambda.
- `w:future-quantitative-bridge`: final punctuation.
- `w:Abrikosov-parameter`: final punctuation.

These differences do not change the mathematical content. The scope/notation and research-handoff chapters were also compared with the Chinese sources for completeness and proof-status preservation. The London-model display in the handoff chapter was split across lines for English typesetting.

The translation retains the original distinction between direct derivations, imported theorems, project arguments awaiting independent review, and research targets. It does not constitute a new full verification of the imported theorems, arithmetic certificates, or project geometry proofs.

## Compilation and visual review

- Three XeLaTeX passes succeeded.
- No duplicate labels, unresolved references, unresolved citations, missing glyphs, or overfull boxes remain.
- All 42 PDF pages have extractable text and were rendered as PNG images.
- All seven contact sheets were inspected.
- Pages 18, 23, and 35 were inspected at higher resolution for the self-energy subtraction, heat-kernel conversion, and shell/RMS/mixture arguments.
- No visible cropping, overlapping formulas, or text overflow was found.

The JSON reports and rendered images are retained in this directory. Their checks apply to this delivered version; content changes require corresponding review.
