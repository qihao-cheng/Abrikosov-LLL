#set document(title: "From renormalized energy to hexagonal cells on the sphere", date: datetime(year: 2026, month: 11, day: 3))
#let ink = rgb("#182733")
#let teal = rgb("#116960")
#let gray = rgb("#465a63")
#let rule = rgb("#c9d8d6")
#let pale = rgb("#edf4f2")
#let sans = "Calibri"
#set page(paper: "us-letter", margin: (left: 0.83in, right: 0.83in, top: 0.78in, bottom: 0.73in), numbering: "1",
  header: context [#set text(font: sans, size: 8.8pt, fill: gray)
    CRYSTALLIZATION AND LOGARITHMIC ENERGY #h(1fr) RESEARCH PROPOSAL · 03 NOV 2026
    #v(2pt)#line(length: 100%, stroke: 0.6pt + rule)],
  footer: context [#line(length: 100%, stroke: 0.6pt + rule)#v(1pt)
    #set text(font: sans, size: 8.5pt, fill: gray)
    #if counter(page).get().first() <= 2 [Background] else [Proposed research and preliminary results] #h(1fr) #counter(page).display() / 5])
#set text(font: "Libertinus Serif", size: 11.25pt, fill: ink, lang: "en")
#set par(leading: 0.58em, spacing: 0.72em)
#show math.equation.where(block: true): set block(above: 0.6em, below: 0.6em)
#let section-label(t) = [#text(font: sans, weight: "bold", size: 9pt, fill: teal, tracking: 0.8pt)[#t]#v(5pt)]
#let title(t) = [#text(font: "Libertinus Serif", weight: "bold", size: 26pt)[#t]#v(7pt)]
#let sub(t) = [#v(3pt)#text(font: sans, weight: "bold", fill: teal, size: 13pt)[#t]#v(1pt)]
#let note(body) = block(width: 100%, fill: pale, inset: (x: 11pt,y: 7pt), stroke: (left: 2pt + teal), body)
#let cites(body) = [#v(2pt)#text(font: sans, fill: gray, size: 9pt)[#body]]
#show link: set text(fill: teal)
#let atomic = "https://github.com/openai/math/tree/main/preprints/An-atomic-certificate-for-triangular-lattice-universal-optimality-September-26-2026"
#let companion = "https://github.com/openai/math/tree/main/preprints/Universal-optimality-of-the-triangular-lattice-September-23-2026"
#let lattice = $A$
#let coulomb = "https://github.com/openai/math/tree/main/preprints/Triangular-minimality-for-planar-Coulomb-renormalized-energy-September-23-2026"
#let ss = "https://arxiv.org/abs/1011.4617"
#let bs = "https://arxiv.org/abs/1404.4485"
#let kit = "https://github.com/KitaKen1/riesz-energy-spheres/blob/c04a9e6a03da7be8247d9585237a14d918f3775d/PDF/riesz-energy-spheres.pdf"
#let gruber = "https://www.dmg.tuwien.ac.at/gruber/gruber_arbeiten/hexagon.pdf#page=12"
#section-label[BACKGROUND  /  1 OF 2]
#title[From renormalized energy to hexagonal cells on the sphere]
#note[*Research question.* Among $N$ repelling points on the unit sphere, does every configuration within $o(N)$ of the minimum logarithmic energy have only $o(N)$ non-six-sided Voronoi cells?]
#text(size: 10pt, style: "italic")[AI-assisted working proofs. The spherical result is a conditional corollary of recent Gaussian bounds and classical packing stability. The planar quantitative estimates have stronger hypotheses. Independent human verification and priority remain open.]
#sub[What a defect measures]
For distinct sites $X_N$ let $H_N=-sum_(i != j) log |y_i-y_j|$, using Euclidean chords and ordered pairs. Logarithmic Fekete configurations minimize this energy. Their cells consist of the surface points closest to each site. We count a side only when an actual Voronoi edge has positive length. This definition also works at a degenerate vertex where a Delaunay diagonal could be chosen in more than one way.

A triangular lattice in its tangent plane has six-sided cells. The sphere cannot tile itself entirely with regular hexagons. For a triangulated convex hull, Euler’s relation gives $sum_i (6-d_i)=12$. A five-sided cell and a seven-sided cell cancel in this sum. The observable of interest is the *number* of non-six-sided cells, averaged over sites. It detects neutral defect pairs that Euler’s relation misses.
#sub[The scalar minimum and local structure]
Bétermin and Sandier relate the order-$N$ term of the optimal sphere energy to the minimum of a planar renormalized energy $W$. Manuscript ④ claims the triangular value of that minimum and hence the scalar coefficient on the sphere. A value for the minimum alone does not tell us which point patterns occur around a typical site. The field approach therefore needs to classify these microscopic laws and transfer surface-area observations to site counts.
#cites[#link(bs)[Bétermin–Sandier, Thm. 6.1 and §7] · #link(coulomb)[Manuscript ④, Thm. 1.1 and Cor. 1.3] · #link("https://arxiv.org/abs/1202.4037")[Brauchart–Hardin–Saff]]
#sub[Choice of main application]
We found no source stating this site count for every $o(N)$-near-minimizer. Kitamura’s 2026 manuscript gives a lower bound for the spherical Gaussian profile of every distinct-point sequence, assuming sharp triangular Gaussian minorants. Gruber’s Theorem 13 gives six-neighbor order in asymptotically densest packings on the sphere. Page 4 derives the count from these statements. We therefore present the qualitative statistic as a corollary. Quantifying it at finite energy excess remains a separate question.
#cites[#link(kit)[Kitamura, Prop. 5.1 and §18] · #link(gruber)[Gruber, Thm. 13] · #link("https://arxiv.org/pdf/2011.04630#page=3")[Steinerberger, §2.2, Problem 1] · #link("https://arxiv.org/html/2610.41660v1")[Etayo, Thm. 2.4 and Lemma 4.7]]
#pagebreak()
#section-label[BACKGROUND  /  2 OF 2]
#title[What the Gaussian certificate controls]
#sub[How a soft potential produces a packing]
Let $A$ be the triangular lattice of covolume one, $b=sqrt(3)/2$, $a=b^(-1/2)$ its nearest-neighbor distance and $u(x)=b|x|^2$. Manuscript ① minorizes $k_(alpha) (x)=exp(-pi alpha |x|^2)$ by $f_alpha$ with nonnegative Fourier transform. Its Gaussian energy deficit splits into real and reciprocal slacks for periodic arrays. For density-one disk observations the forward peak must first be isolated. The fixed-band limiting estimate follows along radii realizing the lower energy.

The sign margins of ① give both slacks a lower bound $c_(alpha) (S) "dist"(u,cal(N))^2$ on $u<=S$, where $cal(N)$ is the positive interpolation set. In particular a pair with $u<1$ costs at least $c_(alpha) (1)(1-u)^2$. Discarding one endpoint of each sufficiently short pair gives a separated packing with nearly optimal density. Gruber already obtains qualitative six-neighbor order in this setting. Our quantitative steps bound the fraction of deficient centers by truncated Voronoi areas and propagate orientations across edges.
#cites[#link(atomic)[①, §2 and Prop. 6.4] · #link("https://www.dmg.tuwien.ac.at/gruber/gruber_arbeiten/hexagon.pdf")[Gruber, Thm. 13] · #link("https://doi.org/10.1556/SScMath.38.2001.1-4.14")[G. Fejes Tóth (2001)] · #link("https://arxiv.org/abs/2303.07908")[Böröczky–Radchenko–Ramos, introduction]]
#sub[Three fixed frequency bands]
#set table(inset: (x: 5pt, y: 4pt))
#align(center)[#set text(size: 10pt)
#table(columns: (1fr,1.6fr,1.35fr),align: left,stroke: none,
 table.hline(stroke: 0.8pt + teal), [*Band position*],[*Bound for Gaussian excess $delta$*],[*Example*],table.hline(stroke: 0.4pt + rule),
 [Away from every node], [Mass $O(delta)$ at fixed positive distance from $cal(N)$ and zero.], [Two displaced sites give satellite mass of order $delta$.],
 table.hline(stroke: 0.4pt + rule), [Isolated true shell], [Mass tends to its lattice multiplicity. RMS width is $O(sqrt(delta))$ in its nearest-node cell.], [Small strain splits the first shell on that scale.],
 table.hline(stroke: 0.4pt + rule), [False node at 40], [Mass $O(q^(1/12))$ generally, $O(delta)$ for motifs of bounded size.], [A minority strained sector has mass proportional to $delta$.],table.hline(stroke: 0.7pt + rule))]
Here $q=delta/(c_alpha (1))$; constants depend on the fixed band and parameter, and the motif bound depends on the maximum motif size. The short-distance estimate, rather than the Fourier behavior at 40, supplies the input to $W$. Positive Gaussian mixtures also give fixed-band results for screened London and Yukawa point models.
#sub[Why the long-range interaction needs another argument]
The bare logarithmic or Riesz pair sum diverges against a uniform background. One must cancel the background and the self contribution before integrating Gaussian deficits. One must also recover the law being tested: periodic configurations approaching the infimum need not approximate a given stationary field. These two distinctions determine the scope of the proposed transfer.
#cites[#link("https://arxiv.org/abs/1908.09714")[Petrache–Serfaty] · #link(companion)[②, Lemma 8.2 and Appendix B] · #link(ss)[Sandier–Serfaty, Cor. 4.5]]
#pagebreak()
#section-label[PROPOSED RESEARCH  /  1 OF 3]
#title[A renormalized-energy budget for close pairs]
#sub[Conditional result · unit-density stationary fields]
Observe a simple stationary configuration from a uniformly sampled particle (its Palm law, with expectation $bb(E)^0$). Write $e_(P) (alpha)=bb(E)^0 sum_(y != 0) k_alpha (y)$. For the logarithmic puncture-first square-cutoff energy, with half the Dirichlet integral and a unit neutralizing background, our working estimate is
#note[$ Delta W_K >= pi/2 integral_0^infinity (e_(P) (alpha)-e_(A) (alpha)) (dif alpha)/alpha
  >= C_"GL" bb(E)^0 sum_(y != 0) (1-b|y|^2)_+^2 . $]
Here $C_"GL"=(pi/2)integral_1^2 c_alpha (1) (dif alpha)/alpha>0$. We assume finite mean energy of the compatible field law. At periodic canonical fields the first inequality is equality. An admissible gradient satisfies the charge equation with unit background. The comparison uses its energy minus that of the triangular field in the same convention.
#sub[The transfer and its two cutoff orders]
In ②, Lemma 8.2 the background zero modes and coincident self kernels cancel *between two density-one periodic configurations*. Substituting $alpha=1/(4pi t)$ turns the remaining heat integral into nonnegative Gaussian deficits. In ②’s full field units the log weight is $pi dif alpha/alpha$. For $0<s<2$ the Riesz weight is $(4pi pi^(s/2))/(Gamma(s/2)) alpha^(s/2-1) dif alpha$. Scalar ordered-pair energies divide those field weights by $kappa_s$, equal to $2pi$ for log and $4pi$ for Riesz.

For puncture-first log energy, Sandier–Serfaty Cor. 4.5 recovers a prescribed stationary current law with screened boxes. Projection to the canonical torus field lowers energy and leaves charges fixed. Fatou applies to the nonnegative *differences*. For the alternative volume-first smeared field we use ②’s Appendix B cutoff comparison, retained interior and control of close pairs. Its uniform estimates suffice for radial pair statistics at each fixed Gaussian scale. The written derivation keeps the two energy definitions separate.
#sub[What zero and small deficit imply]
With $q=(Delta W_K)/(C_"GL")$ small, the fraction of roots missing a near-regular first shell and its positional tolerance are both $O(q^(1/6))$ in lattice units. A matched patch of radius $L asymp a q^(-1/24)$ has positional error $O(a q^(1/12))$ except with Palm probability $O(q^(1/12))$. At equality the charge law is a mixture of uniformly translated triangular lattices. An ergodic law has one orientation modulo sixty degrees. This concerns typical particles. A finite GL sample would still require an extraction error and an energy bound on its own observation window.
#cites[#link(ss)[Sandier–Serfaty, Prop. 4.1 and Cor. 4.5] · #link(companion)[②, Lemmas B.2–B.4] · #link("https://arxiv.org/abs/1502.02970")[Leblé–Serfaty, Lemma 3.8]]
#pagebreak()
#section-label[PROPOSED RESEARCH  /  2 OF 3]
#title[How the sphere result follows from existing bounds]
#note[*Conditional corollary.* For distinct sites on the unit sphere with $H_(N) (X_N)-min H_N=o(N)$, only $o(N)$ of their actual Voronoi cells have other than six positive-length edges. We use Kitamura’s spherical Gaussian comparison under the unreviewed triangular minorant hypothesis (②, Lemma 6.2) and Gruber’s packing theorem.]
#sub[1. Rule out a positive density of short pairs]
Set $ell_N=sqrt(N/(4pi))$, and let $G_(N) (t)$ be the sum of $exp(-pi t ell_N^2 |y_i-y_j|^2)$ over all ordered pairs, including the diagonal, divided by $N$. Kitamura’s Prop. 5.1 gives $liminf_(N -> infinity) G_(N) (t)>=Theta_(A) (t)$ for each fixed $t>0$. Here $Theta_A$ includes the origin. In (18.2) the profile is centered by the exact sphere background $(1-exp(-N t))/t$ and the diagonal is compensated at zero. The integrand is nonnegative below $1$ and at least $-t^(-2)$ above $1$. By (18.3) differences of these integrals equal twice the log-energy difference per site. Thm. 1.3 and the $o(N)$ excess therefore force convergence to the lattice integral.

Write $a=(2/sqrt(3))^(1/2)$, the lattice spacing. If at least $rho N$ ordered non-self pairs have scaled length at most $b<a$ along a subsequence, then
$ G_(N) (t)-1 >= rho exp(-pi t b^2), quad Theta_(A) (t)-1 <= C exp(-pi t a^2) quad (t>=1). $
The first bound strictly exceeds the lattice tail on a fixed interval $[T,T+1]$ for large $T$. Fatou’s lemma would then give a strictly larger compensated integral. Hence there are $o(N)$ such pairs for every fixed $b<a$.
#sub[2. Recover the actual cells after deletion]
Choose $b_N$ increasing to $a$ slowly enough to keep the short-pair count $o(N)$. Removing their endpoints leaves $M=N-o(N)$ sites whose geodesic disks of radius $b_N/(2ell_N)$ attain limiting packing density $pi/(2sqrt(3))$. Gruber’s Thm. 13 gives a nearly regular six-neighbor ring at all but $o(M)$ centers. In ring-spacing units the six bisectors bound a cell of radius $1/sqrt(3)+o(1)$ with six active edges. Gruber’s exclusion radius is $1.1$, just below $2/sqrt(3)$. A hypothetical seventh center within $1.2$ is at angle at most $pi/6+o(1)$ to a ring site and violates the retained minimum spacing. A restored site can affect only a bounded number of separated centers in that radius. Thus the count holds for the original sites, including in the presence of degeneracies elsewhere.
#sub[What the field proof needs instead]
Bétermin–Sandier’s Lemma 7.2 and Thm. 6.1, parts A and C, force typical planar fields to minimize $W$. This route still needs to identify their stationary point laws and pass from area sampling to site counts. A scalar minimum alone gives neither. The direct sphere argument above avoids both steps. Neither proof gives a finite-size rate.
#cites[#link(kit)[Kitamura, Def. 4.1, Prop. 5.1, Lemma 6.1, (18.2)–(18.3)] · #link(gruber)[Gruber, §4.3] · #link(companion)[②, Lemma 6.2] · #link(bs)[Bétermin–Sandier, §§6–7] · #link(ss)[Sandier–Serfaty, Cor. 4.5]]
#pagebreak()
#section-label[PROPOSED RESEARCH  /  3 OF 3]
#title[Numerical tests and the next proof]
#sub[Two initial conditions at each size]
We relaxed the unordered chordal logarithmic energy on the unit sphere from a Fibonacci spiral and a perturbed spiral. At $N=1024$ the lower-energy sample has *64* non-six-sided cells; the other has *36*. All eight configurations have Euler charge 12, and their triangulated hulls passed a strict support-plane check. Their finite deficits relative to the true minimum are unknown.
#align(center)[#image("experiments/sphere/defects.svg",width: 95%)]
#cites[*Figure 1.* Each marker represents one numerical stationary candidate. The site fraction depends on the initial condition, and the samples do not determine a decay exponent.]
#sub[A second application · low-temperature jellium]
On a torus with periods in the triangular lattice, put one particle uniformly in each disk of radius $r$ about a lattice site. The log Green function and the harmonic mean-value property give an average excess proportional to $r^2$. Localizing one particle per disk costs $O(1+|log r|)$ in relative entropy per particle. Choosing $r$ proportional to $beta^(-1/2)$ bounds the expected ordered excess by $O((1+log beta)/beta)$, uniformly in the compatible torus size. The same trial controls homogeneous stationary free-energy minimizing laws. Combining it with page 3 gives typical-particle windows of radius proportional to $(beta/(1+log beta))^(1/24)$ at sufficiently large inverse temperature $beta$. This yields a finite-distance bond-orientation estimate. A rate at a specified position in a finite trap still requires a uniform local screening error.
#sub[Verification milestones]
*November.* Seek expert checks of the sharp Gaussian assumption and the deletion and reinsertion argument on page 4. The separate Riesz extension uses exact log minimizers as a separated trial family. *By 15 December.* Reproduce the paired optimizations and the integral normalization test. *January–March.* Seek quantitative finite-size lower bounds with a specified excess rate and a controlled error from localization. The GL/LLL program has separate inputs. A finite-vortex rate does not follow from stationary $W$ alone.
#cites[#link("https://arxiv.org/abs/1502.02970")[Leblé–Serfaty, empirical fields] · #link("https://arxiv.org/abs/1906.09848")[Armstrong–Serfaty, local laws] · #link("https://arxiv.org/abs/1607.04590")[Hardin–Michaels–Saff]]
