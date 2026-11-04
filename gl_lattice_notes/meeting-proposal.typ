#set document(title: "The Abrikosov ratio beyond lattice states", date: datetime(year: 2026, month: 11, day: 3))
#let ink = rgb("#182733")
#let teal = rgb("#116960")
#let gray = rgb("#465a63")
#let linecol = rgb("#c9d8d6")
#let sans = "Calibri"
#set page(paper: "us-letter", margin: (x: 0.80in, top: 0.77in, bottom: 0.66in),
  header: [#set text(font: sans, size: 8.5pt, fill: gray)
    MATHEMATICAL PHYSICS #h(1fr) MEETING PROPOSAL · 3 NOVEMBER 2026
    #v(2pt)#line(length: 100%, stroke: 0.6pt + linecol)])
#set text(font: "Libertinus Serif", size: 11.75pt, lang: "en", fill: ink)
#set par(leading: 0.63em, spacing: 0.64em)
#show link: set text(fill: teal)
#let label(body) = [#v(6pt)#text(font: sans, size: 11.5pt, weight: "bold", fill: teal)[#body]#v(2pt)]
#let ref(body) = text(font: sans, size: 8.8pt, fill: gray, body)

#text(size: 25pt, weight: "bold")[The Abrikosov ratio beyond lattice states]

Near the upper critical field, the vortex pattern of a type-II superconductor is modeled by a wavefunction $u$ in the lowest Landau level (LLL). Let $M_(k,R)$ denote the area average of $abs(u)^k$ on the disk of radius $R$. Can any sequence of LLL states, without a prescribed period, make $beta_R (u) = M_(4,R) / M_(2,R)^2$ asymptotically smaller than the triangular value $1.15959526696 dots.c$?

#label[The conditional value bound]
Assume that the sharp Gaussian certificate in OpenAI manuscript II, Lemma 6.2, is valid. On a torus carrying any positive integer number of flux quanta, the Fourier coefficients of the LLL density are Gaussian factors times magnetic translation overlaps. The squared moduli of those overlaps and their discrete Fourier transform are nonnegative, with unit mass at the origin on both sides. The certificate gives the triangular lower bound for every pure LLL state. A compactly supported disk cutoff and comparison with Neumann energies on squares extend the bound to growing disks, even when the trial state varies with $R$. The triangular state attains the limiting value. The geometry of all equality cases and of near-minimizers remains open. In rapidly rotating condensates, the same ratio enters the homogenized LLL quartic term.

#label[A numerical check on four flux quanta]
On a supercell compatible with the triangular lattice, removing Fourier positivity lets the linear program reach *1.0532611147392*. Its optimizer has a Fourier mass of $-1/2$. Restoring positivity gives *1.15959526696393*, the triangular value to the precision shown. The analytic argument uses the certificate across all flux numbers. Independent review of that argument and an author-led reconstruction are pending.

#label[Parallel work in the Ginzburg-Landau model]
For $h_"ex"=lambda abs(log epsilon)$ above the first critical threshold, manuscript IV conditionally identifies the minimum of the Coulomb energy $W$. Assuming the stated inputs from manuscripts I, II and IV, the project’s W-v1 estimate bounds both the six-neighbor error and the fraction of bad particle centers by $O(q^(1/6))$ for small normalized $W$ excess $q$ in its periodic or stationary setting. A finite-sample GL rate still requires an energy comparison and quantitative vortex matching, including boundary losses. The course presentation also covers screened London and Yukawa interactions and the renormalized $s=1$ thin-film point model.

#label[One-minute pitch]
“The triangular vortex lattice gives the lowest Abrikosov ratio among one-flux lattices. I want to know whether a nonperiodic wavefunction can do better. A pure state on a magnetic torus has an extra constraint. Its squared translation overlaps stay nonnegative after Fourier transformation. In a four-flux test, dropping this constraint produced a spurious value below the triangle. Restoring it recovers the triangular value. Our working argument combines this observation with a recent, unreviewed Gaussian certificate and a classical bulk-energy limit. It addresses the optimal value. Understanding what the actual vortex neighborhoods look like at equality would require a separate rigidity argument.”

*Question for the meeting.* Is the nonperiodic optimal-value problem still open in this form, and is an independent audit of this conditional proof worth prioritizing before work on rigidity?

#ref[Sources · #link("https://people.kth.se/~haakanh/publications/hed-AJM2020.pdf")[Hedenmalm, Conj. 7.1.2] · #link("https://arxiv.org/pdf/1808.00990#page=15")[Saraceno & Ozorio de Almeida, (65)] · #link("https://arxiv.org/pdf/1507.02775#page=3")[Kachmar, (1.5)–(1.9)] · #link("https://github.com/openai/math/tree/main/preprints/Universal-optimality-of-the-triangular-lattice-September-23-2026")[OpenAI II]]
