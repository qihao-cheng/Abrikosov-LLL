"""Assemble the research reader from its three editable source notes."""
from pathlib import Path
import argparse
import re
import shutil
import subprocess

root = Path(__file__).resolve().parent
build = root / "_build"


def fragment(name):
    result = subprocess.run(
        ["pandoc", "--from=markdown+tex_math_single_backslash", "--to=latex",
         "--wrap=none", str(root / f"{name}.md")],
        check=True, capture_output=True, text=True, encoding="utf-8")
    text = result.stdout
    # Preserve the within-note section numbers quoted by the proofs.
    text = re.sub(r"\\subsection\{(\d+)\.\s+", r"\\subsection*{\1. ", text)
    text = text.replace(r"\subsubsection{",r"\subsubsection*{")
    return text


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--prepare-only", action="store_true")
    options = parser.parse_args()
    build.mkdir(exist_ok=True)
    src = (root/"physics-and-classification.tex").read_text(encoding="utf-8")
    pre, body = src.split(r"\begin{abstract}",1)
    body = body.split(r"\end{abstract}",1)[1].split(r"\end{document}",1)[0]
    pre = pre.replace(r"\usepackage{xcolor}",r"\usepackage{xcolor,array,longtable,booktabs,calc}")
    pre = pre.replace("What the Gaussian certificate measures in a vortex lattice",
                      "Finite-size and interaction effects in an Abrikosov vortex lattice")
    overview = r"""
\begin{abstract}
For a confined observation window, a fixed triangular vortex lattice and an
energy-optimized field have different size dependences. For the latter we
give a one-sided coefficient bound using the sixfold angular selection of
the projected boundary source. For equimodular one-row states we identify
the global phase stiffness in sufficiently large cells and relate the
positions of their vortices to the static shear modulus. We also give a
density test based on the Gaussian certificate, classify exact triangular
rays on a fixed cell, and describe an arithmetic size effect for Bravais
states on square supercells. Statements involving the planar Gaussian
certificate specify their hypotheses.
\end{abstract}
\setcounter{tocdepth}{1}\tableofcontents\clearpage
"""
    src = "\n".join([pre, overview, body, fragment("disk"),
                     fragment("phase"), r"\end{document}"])
    (build/"research-supplement.tex").write_text(src, encoding="utf-8")
    if options.prepare_only:
        return
    for _ in range(2):
        subprocess.run(["pdflatex", "-no-shell-escape", "-interaction=nonstopmode",
                        "-halt-on-error","-file-line-error","research-supplement.tex"],
                       cwd=build,check=True)
    shutil.copyfile(build/"research-supplement.tex", root/"research-supplement.tex")
    shutil.copyfile(build/"research-supplement.pdf", root/"research-supplement.pdf")


if __name__ == "__main__":
    main()
