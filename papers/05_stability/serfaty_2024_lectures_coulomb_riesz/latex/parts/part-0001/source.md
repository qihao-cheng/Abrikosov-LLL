\title{
Lectures on Coulomb and Riesz Gases
}

\author{
Sylvia Serfaty
}

\section*{Contents}
Preface ..... 5
Chapter 1. Introduction ..... 7
1.1. Setting: Coulomb, logarithmic and Riesz cases ..... 7
1.2. Motivation ..... 9
1.3. Questions ..... 17
1.4. Plan of the book ..... 21
Part 1. Macroscopic behavior ..... 27
Chapter 2. The equilibrium measure(s) ..... 29
2.1. Existence, uniqueness, and characterization of the equilibrium measure ..... 30
2.2. A first electric rewriting ..... 38
2.3. Linking the equilibrium measure with the obstacle problem in the Coulomb case ..... 42
2.4. The fractional obstacle problem and link with the equilibrium measure in the Riesz case ..... 47
2.5. The thermal equilibrium measure ..... 49
Chapter 3. The leading order behavior ..... 57
3.1. The case of zero temperature ..... 57
3.2. The case with temperature: Large Deviations Principle ..... 62
Part 2. Modulated electric energy ..... 73
Chapter 4. The modulated electric energy ..... 75
4.1. Definition and electric representation ..... 75
4.2. Monotonicity with respect to truncation and consequences ..... 83
4.3. Coercivity of the electric energy ..... 88
4.4. Discrepancy bounds ..... 91
4.5. Localized version of the energy ..... 95
Chapter 5. Splittings, concentration, and separation estimates ..... 99
5.1. Splitting the Hamiltonian ..... 100
5.2. Free energy bounds and concentration ..... 104
5.3. Localization, separation and discrepancy ..... 117
Chapter 6. The commutator estimate and application to dynamics ..... 125
6.1. The functional inequality ..... 125
6.2. Application to dynamics ..... 132
Part 3. Mesoscopic behavior ..... 141
Chapter 7. The two energy quantities and the screening procedure ..... 143
7.1. Dirichlet and Neumann problems ..... 143
7.2. The screening procedure ..... 155
Chapter 8. Local laws and almost additivity of the free energy ..... 163
8.1. Method and heuristics ..... 164
8.2. The case of minimizers ..... 165
8.3. Local laws with temperature ..... 169
8.4. Consequences of the local laws and almost additivity ..... 182
Chapter 9. The transport method and free energy expansions ..... 189
9.1. Transport calculus ..... 190
9.2. Application: Lipschitzness of the free energy ..... 195
9.3. Free energy expansions for inhomogeneous density ..... 198
Chapter 10. Analysis of fluctuations ..... 203
10.1. Improved control of fluctuations ..... 203
10.2. Central limit theorem in the one and two-dimensional Coulomb cases ..... 207
10.3. Nonsmooth test-functions ..... 223
Part 4. Microscopic behavior and local limits ..... 225
Chapter 11. The jellium renormalized energy ..... 227
11.1. Motivation ..... 227
11.2. Definitions and first properties ..... 228
11.3. The case of periodic configurations ..... 233
11.4. Existence of minimizers ..... 235
11.5. Minimization of \(\mathbb{W}\) and the crystallization conjecture ..... 236
Chapter 12. Microscopic characterization of minimizers via the jellium renormalized energy ..... 241
12.1. Tagged empirical field ..... 241
12.2. Energy lower bound in terms of the empirical field ..... 243
12.3. Lower semi-continuity and existence of minimizers for \(\mathbb{W}\) ..... 251
12.4. Next order asymptotics for the minimal energy ..... 252
Chapter 13. LDP for empirical fields ..... 255
13.1. Specific relative entropy ..... 255
13.2. LDP for empirical fields ..... 261
Appendix A. Proof of the screening result ..... 279
Appendix. Index ..... 287
Appendix. Bibliography ..... 289

\section*{Preface}

This book grew out of notes written for graduate courses that I taught at the Courant Institute, at Ecole Normale Supérieure invited by the Fondation Sciences Mathématiques de Paris, and at the 2024 Saint-Flour Probability summer school. They were meant to reflect the advances made since the previous lecture notes [Ser15].

The goal of this book is not to provide an exhaustive view of the topic but rather a necessarily biased but self-contained presentation of the approach to Coulomb gases that has emerged from a body of work initiated in collaboration with Etienne Sandier and continued with Nicolas Rougerie, Mircea Petrache, Thomas Leblé, Simona Rota Nodari, Scott Armstrong and Luke Peilen; and which one may characterize as an electric-formulation-based analysis of the statistical mechanics of Coulomb and Riesz gases.

The book starts by reviewing some standard notions and facts before moving on to the more recent research. It is meant to serve both as a text for researchers interested in learning about the topic, and as a point of reference collecting the various results in one place. It introduces and analyzes the main concepts used in this approach: the modulated energy, the electric formulation, the screening procedure, the renormalized jellium energy, the transport method, with streamlined and updated definitions and results. For instance all cases of \(\mathrm{s} \in[\mathrm{d}-2, \mathrm{~d})\) are treated, including when \(\mathrm{s} \leq 0\) and the Coulomb case in dimension one. I tried to minimize the assumptions as much as possible and to allow for the broadest temperature regimes possible. The text focuses mostly on the analysis of the canonical Gibbs measure of Coulomb and Riesz gases in an external potential, but takes a detour to discuss the application of the tools to the modulated energy method for mean-field limits of the dynamics of such gases. I have chosen to present results for both the Coulomb and Riesz cases whenever treating the Riesz case did not add too much complexity, and to restrict to the Coulomb case and refer the reader to the relevant papers when it did, that is, in all instances where the screening procedure needs to be used.

I thank the students who followed my courses for their feedback. I owe much gratitude to Thomas Leblé for his invaluable help all along this project. Many thanks to Sungsoo Byun, Antonin Chodron de Courcel, Luke Peilen, Matt Rosenzweig and Eric Thoma for their careful reading and feedback. Thanks also to Peter Forrester, Yacin Ameur and Paul Bourgade for help with references.

This project was supported by the Simons Foundation through the Simons Investigator program, by NSF grants DMS-2000205 and DMS-2247846 and by the Fondation Sciences Mathématiques de Paris.

Sylvia Serfaty
New York, July 2024

\section*{CHAPTER 1}

\section*{Introduction}

\subsection*{1.1. Setting: Coulomb, logarithmic and Riesz cases}

Let \(N \geq 1\) and let \(X_{N}\) denote an \(N\)-tuple of points \(\left(x_{1}, \ldots, x_{N}\right)\) in \(\left(\mathbb{R}^{\mathrm{d}}\right)^{N}\), where \(\mathrm{d} \geq 1\) is the dimension. We are interested in energy functionals \(\mathcal{H}_{N}:\left(\mathbb{R}^{\mathrm{d}}\right)^{N} \rightarrow(-\infty,+\infty]\) of the form:
\[
\mathcal{H}_{N}\left(X_{N}\right):=\frac{1}{2} \sum_{1 \leq i \neq j \leq N} \mathrm{~g}\left(x_{i}-x_{j}\right)+N \sum_{i=1}^{N} V\left(x_{i}\right),
\]
where \(\mathrm{g}: \mathbb{R}^{\mathrm{d}} \rightarrow(-\infty,+\infty]\) is called the pair interaction potential, and \(V: \mathbb{R}^{\mathrm{d}} \rightarrow(-\infty,+\infty)\) is called the external field or confining potential.

In the cases that we study, g is given by
\[
\mathrm{g}(x)= \begin{cases}\frac{1}{\mathrm{~s}}|x|^{-\mathrm{s}} & \mathrm{~s} \neq 0 \\ -\log |x| & \mathrm{s}=0,\end{cases}
\]
and we call the first case the Riesz case and the second the logarithmic case. The latter can be obtained as the formal \(\mathrm{s} \rightarrow 0\) limit of the general Riesz case by noting that \(-\log |x|=\) \(\lim _{\mathrm{s} \rightarrow 0}\left(\frac{1}{\mathrm{~s}}|x|^{-\mathrm{s}}-1\right)\). Whenever the parameter s appears, according to the definition (1.1.2) it will be with the convention that \(\mathrm{s}=0\) in the logarithmic cases.

We are particularly interested in the case \(\mathrm{s} \geq 0\) where g is singular, but can handle some instances of \(\mathrm{s} \leq 0\) as well. The text will focus on the more specific regime
\[
d-2 \leq s<d
\]
in all dimensions, which includes the important Coulomb case
\[
s=d-2 .
\]

When \(\mathrm{s}<\mathrm{d}\), the interaction kernel g is integrable near 0, making this the potential case, for which mean-field theory and potential theory can be applied (see Chapters 2 and 3). The case \(\mathrm{s} \geq \mathrm{d}\), where g is not integrable near the origin, is called the hypersingular case. It is not amenable to potential theory, and behaves much more like a short-range interaction problem. We will not at all discuss that case but refer instead to [BHS19,HLSS18] for instance.

Let us underline that the interaction is in all cases purely repulsive, which explains the need for the confining potential \(V\), on which we will make precise assumptions in the next chapters. In short, we take it fairly smooth and growing sufficiently fast at infinity.

Let \(\beta\) be a positive real number called the inverse temperature, which may depend on \(N\). We let \(\mathbb{P}_{N, \beta}\) be the probability measure on \(\left(\mathbb{R}^{\mathrm{d}}\right)^{N}\) whose density with respect to the standard Lebesgue measure \(d X_{N}:=d x_{1} \ldots d x_{N}\) is given by:
\[
\mathrm{d} \mathbb{P}_{N, \beta}\left(X_{N}\right):=\frac{1}{Z_{N, \beta}} \exp \left(-\beta N^{-\frac{\mathrm{s}}{\mathrm{~d}}} \mathcal{H}_{N}\left(X_{N}\right)\right) d X_{N},
\]
where \(Z_{N, \beta}\) is a normalizing constant called the partition function:
\[
Z_{N, \beta}:=\int_{\left(\mathbb{R}^{\mathrm{d}}\right)^{N}} \exp \left(-\beta N^{-\frac{\mathrm{s}}{\mathrm{~d}}} \mathcal{H}_{N}\left(X_{N}\right)\right) d X_{N}
\]
The measure \(\mathbb{P}_{N, \beta}\) is called the canonical Gibbs measure associated to the energy \(\mathcal{H}_{N}\) at inverse temperature \(\beta\). The factor \(N^{-\frac{\mathrm{s}}{\mathrm{d}}}\) is a convenient scaling choice, the reason for which will appear later, but it does not reduce generality, since \(\beta\) may itself depend on \(N\).

Most of our study is focused on understanding the typical and atypical behavior of particles \(X_{N}\) when randomly distributed according to \(\mathbb{P}_{N, \beta}\), or on the deterministic behavior of \(X_{N}\) minimizing \(\mathcal{H}_{N}\) which formally corresponds to taking \(\beta=+\infty\).

It is also of interest to study evolutions, in particular the SDE system
\[
d x_{i}=-\frac{1}{N} \nabla_{i} \mathcal{H}_{N}\left(x_{1}, \ldots, x_{N}\right) d t+\sqrt{\frac{2}{\beta N^{1-\frac{s}{d}}}} d W_{i}^{t}
\]
with \(W_{i}^{t}\) independent Brownian motions, which is the overdamped Langevin / Glauber dynamics for (1.1.5). The measure (1.1.5) can be seen as the invariant measure for this dynamics. Although this is largely open, understanding the features of the evolution (1.1.7) and its convergence to the equilibrium state (1.1.5) is an important statistical mechanics problem of interest in its own right, and can also provide information on the Riesz gas itself.

Other dynamics are possible and also physically very interesting. A first one is the class of conservative dynamics of the form
\[
d x_{i}=\frac{1}{N} \mathbb{J} \nabla_{i} \mathcal{H}_{N}\left(x_{1}, \ldots, x_{N}\right) d t+\sqrt{\frac{2}{\beta N^{1-\frac{s}{d}}}} d W_{i}^{t}
\]
where \(\mathbb{J}\) is an antisymmetric matrix, and another is the class of second-order evolution according to Newton's law
\[
d x_{i}=v_{i} d t, \quad d v_{i}=-\frac{1}{N} \nabla_{i} \mathcal{H}_{N}\left(x_{1}, \ldots, x_{N}\right) d t+\sqrt{\frac{2}{\beta N^{1-\frac{s}{\mathrm{~d}}}}} d W_{i}^{t} .
\]
Dynamics will be discussed in Chapter 6.
Coulomb case. The choice (1.1.4) for the pair interaction potential g is called the Coulomb case, because g is then (up to a multiplicative constant) the Coulomb kernel, i.e. the fundamental solution to the Laplace operator, solving
\[
-\Delta \mathrm{g}=\mathrm{c}_{\mathrm{d}} \delta_{0}
\]
where \(\delta_{0}\) is the Dirac mass at the origin and \(\mathrm{c}_{\mathrm{d}}\) is an explicit constant depending on the dimension, given by: \({ }^{1}\)
\[
\mathrm{c}_{\mathrm{d}}=2 \pi \quad \text { if } \mathrm{d}=2 \quad \mathrm{c}_{\mathrm{d}}=\left|\mathbb{S}^{\mathrm{d}-1}\right| \quad \text { for } \mathrm{d} \geq 3 .
\]
Coulomb interactions are ubiquitous in physics, most notably as the classical electrostatic interaction potential between charged particles. The one-dimensional Coulomb interaction with kernel \(\mathrm{g}(x)=-|x|\) is the most "explicitly solvable", hence the best understood, see [Len61, Len63, Bax63, Kun74, BL75, AM81], however we will still provide new results for this case.

\footnotetext{
\({ }^{1}\) Here \(\mathbb{S}^{d-1}\) is the unit sphere in \(\mathbb{R}^{d}\) and \(\left|\mathbb{S}^{d-1}\right|\) denotes its volume for the standard Lebesgue measure.
}

Logarithmic case. The choice \(\mathrm{s}=0\) or \(\mathrm{g}(x)=-\log |x|\) for the pair interaction potential is called the logarithmic case. It is important in random matrix theory and several physics models, as we will see below. Note that in the logarithmic case, if two particles \(x, y\) are sent to infinity in opposite directions, their pair interaction \(\mathrm{g}(x-y)\) tends to \(-\infty\). Thus being far away from the origin needs to be penalized by the confining potential \(V\), otherwise the integral (1.1.6) defining \(Z_{N, \beta}\) may not converge. A one-dimensional log gas for arbitrary \(\beta>0\) and general confinement \(V\) is also called a \(\beta\)-ensemble. Among all the Coulomb and Riesz gases, the \(\beta\)-ensembles have probably been the most extensively studied in the mathematical literature. They are also the most ubiquitous, as one encounters them in random matrix theory, quantum mechanics, self-avoiding random walks, random tilings, and even proofs of functional inequalities (see [DFGZ23] for an example)!

Riesz cases. The general choices \(\mathrm{d}-2 \leq \mathrm{s}<\mathrm{d}\) in (1.1.2) are called the Riesz cases and the Coulomb case can be considered a special instance of them. As seen above, the logarithmic cases \(\mathrm{s}=0\) can be thought of as the \(\mathrm{s} \rightarrow 0\) limit of Riesz cases, so by extension we will consider them as included in Riesz cases. In the Riesz case with \(\mathrm{d}-2<\mathrm{s}<\mathrm{d}\), instead of (1.1.10), g is known to be the kernel of a fractional Laplacian operator, in the sense that
\[
(-\Delta)^{\frac{\mathrm{d}-\mathrm{s}}{2}} \mathrm{~g}=\mathrm{c}_{\mathrm{d}, \mathrm{~s}} \delta_{0}
\]
for some normalization constant \(\mathrm{c}_{\mathrm{d}, \mathrm{s}}\) given by
\[
c_{d, s}= \begin{cases}\frac{2^{d-s} \pi^{d / 2} \Gamma\left(\frac{d-s}{2}\right)}{\Gamma\left(\frac{s}{2}\right)} & \text { for } s>\max (0, d-2) \\ \frac{2 \pi^{d / 2}}{\Gamma\left(\frac{d}{2}\right)}=\left|\mathbb{S}^{d-1}\right| & \text { if } s=d-2>0 \\ 2 \pi & \text { if } s=0, d=1 \text { or } d=2\end{cases}
\]
see [GS16] for the basis of the computation. The fractional Laplacian is a nonlocal operator, it can be defined via Fourier multipliers or in real space by
\[
(-\Delta)^{\alpha} f(x)=C_{\mathrm{d}, \alpha} \int_{\mathbb{R}^{\mathrm{d}}} \frac{f(x)-f(y)}{|x-y|^{\mathrm{d}+2 \alpha}} d y, \quad \alpha \in(0,1),
\]
see for instance [Kwa17]. This property of g will play an important role for us. Note that it is only true in the super-Coulombic range \(\mathrm{s} \in[\mathrm{d}-2, \mathrm{~d})\), which is the main reason for our focusing on this regime.

\subsection*{1.2. Motivation}
1.2.1. Statistical and quantum mechanics. Classical statistical mechanics views large physical systems of interacting deterministic particles as a random object. If \(X \mapsto \mathcal{H}(X)\) is the interaction energy of the system in a state \(X\) and if the ambient temperature is \(\beta^{-1}\) then at equilibrium the probability of observing a given state \(X\) is proportional to the Boltzmann factor \(\exp (-\beta \mathcal{H}(X))\). This justifies the introduction of the Gibbs measure (1.1.5) from a statistical physics point of view, in order to understand the statistical properties of a hypothetical system of particles in \(\mathbb{R}^{d}\) with interaction energy given by (1.1.1). Grand canonical ensembles, i.e., where the number of points \(N\) is not fixed but also part of the variables, are also considered both in general and in the particular instance of Coulomb and Riesz gases, we refer to the survey [Lew22]. The canonical ensemble is usually considered more difficult to study than the grand canonical one.

Most of the interactions considered here are singular at the origin, and particles live in \(\mathbb{R}^{d}\) and not only on a lattice, which would ensure a minimal particle separation. Moreover,
in the Riesz cases with \(\mathrm{s}<\mathrm{d}\) that we consider, the pair interaction is considered long-range because it decays slower than \(|x|^{-\mathrm{d}}\) at infinity, which gives rise to specific phenomena, see e.g. [BBDR05] and references therein. These are the main difficulties of these models.

Coulomb gas. The most physical case is, of course, the Coulomb case, since Coulomb is the fundamental electrostatic interaction, with the three-dimensional situation being the most natural. The ensemble given by (1.1.5) in the case (1.1.4) is called a Coulomb gas or one-component plasma (which refers to the fact that there is only one type of charges, i.e. positive charges). With a neutralizing background, it is called jellium. Closely related to the jellium is the Uniform Electron Gas (UEG) model which is defined rather via a density constraint, or imposing the one-point marginal. Relations between the jellium and the UEG have been explored in particular recently in [LLS18, Lau21].

The Coulomb gas can be seen as a toy model for classical matter, ignoring quantum effects. For instance, Gamov's "liquid drop model" for the atomic nucleus (see [CMT17]) is also a simplified model for electrons and atoms, and in some regime where one phase is in large majority can be reduced to a system of points interacting like (1.1.1) (see [ACO09, GMS13, GMS14] and references therein).

The Coulomb gas is thus a classical ensemble of statistical mechanics and has been well studied since the 70s, see e.g. [AJ81, JLM93, Jan95, Ala86, SM76, PS72, JLM93, LL69, LN75, Frö76, FS81a, FS81b, Kie93, KS99]. The quantum Coulomb gas has also been the object of much attention, and some of the techniques developed there also apply to the classical setting [GS95,HLS08,LLS18]. Density functional theory also involves the Coulomb interaction in a crucial way [EL81, LS10, LLS18, LLS22, CFK13, CP19], in particular through the "indirect Coulomb energy" and its bounds via Lieb-Oxford's inequality and \(N\) -marginal optimal transport with Coulomb costs.

An important instance of the Coulomb case is the two-dimensional Coulomb gas, which coincides with the two-dimensional logarithmic case, see e.g. [Dys62,Meh04,Mar88,MY80]. It is also called in the physics literature log gas, two-dimensional one-component plasma (which gets abbreviated as 2DOCP), two-dimensional jellium, or Dyson gas. The dynamics (1.1.7) (with proper scaling of \(\beta\) ) is in this two-dimensional logarithmic case called Dyson Brownian motion. The 2DOCP is deemed interesting as a natural toy model to do statistical physics in two dimensions in a singular, long-range setting, as a reasonable model for plasmas in astrophysics (in particular (1.1.9)) and due to its connection with quantum mechanics, the fractional quantum Hall effect and random matrices, as we will see below.

We also refer the reader to the very recent physics book [AMar], which addresses all statistical mechanics aspects (exact results, correlations, phase transitions) of classical and quantum Coulomb gases.

Riesz gases. The Riesz case can be seen as a generalization of the Coulomb case. Motivations for studying Riesz gases are numerous in the physics literature (in solid state physics, ferrofluids, elasticity), see for instance [Maz11, BBDR05, CDR09, CDFR14, Tor18]. For integer \(\mathrm{s}<\mathrm{d}\), the pair interaction Riesz systems can also be seen as systems with Coulomb interaction constrained to a lower-dimensional subspace, take for example \(\mathrm{d}=2\) and \(\mathrm{s}=1\) : one gets the usual three-dimensional Coulomb interaction, only restricted to the two-dimensional plane. The jellium and Uniform Electron gas have also been studied for Riesz interactions [LLS18, CP19]. We note that even one-dimensional Riesz systems, possibly with nonsingular repulsion \(\mathrm{s} \leq 0\), are currently attracting attention \(\left[\mathrm{KKK}^{+} \mathbf{2 2}, \mathrm{KKK}^{+} \mathbf{2 1}, \mathbf{A D K}^{+} \mathbf{1 9 , F M S 2 2}\right]\). We also refer to the very nice recent survey [Lew22] with many open questions.

Link with wave functions. From the physics point of view, another motivation for studying the probability measure \(\mathbb{P}_{N, \beta}\) is that in several cases with logarithmic interaction, it happens to be the square of the wave function of certain quantum systems. Examples corresponding to the one-dimensional logarithmic case are the Tonks-Girardeau model of impenetrable bosons [GWT01, FFGW03], the Calogero-Sutherland quantum many-body Hamiltonian [FJM01, For10] and finally the density of the many-body wave function of non-interacting fermions in a harmonic trap [DLDMS19,KLDMS23].

Examples in the two-dimensional logarithmic case are free fermions in a magnetic field in the lowest Landau level, and the Laughlin wave function for the fractional quantum Hall effect [Gir05,STG99], which is the Gibbs measure (1.1.5) for a 2DOCP. This is called the "plasma analogy" in the physics literature, see [Lau83,Lau,Lau99] and [Rou22b,Rou22a] for an introduction. For recent mathematical progress using this correspondence, see [RSY14, RY15, LRY18]. Moreover, for a certain choice of the inverse temperature \((\beta=2)\), the same measure also arises as the (square of the) wave function of the ground state for \(N\) non-interacting fermions confined to a plane with a perpendicular magnetic field, see [For10, Chap. 15].
1.2.2. Random matrix theory and related questions. The origins of Random Matrix Theory (RMT) trace back to Hurwitz, with later foundational works by statisticians (Wishart) to understand sample covariance matrices and physicists (Wigner, Dyson) to understand the spectrum of large atoms and for mathematical curiosity (Ginibre). We refer to [DF17] for an historical perspective and extensive references, and to [Meh04, AGZ10] for a mathematical introduction. In short, the aim of RMT is to understand the eigenvalues and eigenvectors of (large) matrices drawn at random for certain distributions called ensembles or models, and it has been the object of a vast mathematical literature.

As noticed early on, for certain natural random matrix ensembles the joint law of the eigenvalues can be computed explicitely and happens to coincide with a Gibbs measure of the form (1.1.5) where g is chosen to be the logarithmic interaction \(\mathrm{s}=0\). In particular, choosing \(V: x \mapsto \frac{1}{2}|x|^{2}\) as an external field, the measure (1.1.5) on \(\mathbb{R}^{N}\) or \(\left(\mathbb{R}^{2}\right)^{N}\) coincides in that case with the joint law of eigenvalues of several important random matrix ensembles:
\begin{itemize}
\item[] GUE: With \(\beta=2\), one gets the law of eigenvalues of an \(N \times N\) Hermitian matrix with complex Gaussian entries. This distribution of random matrices is called the Gaussian Unitary Ensemble or GUE.
\item[] GOE: With \(\beta=1\), one gets the law of eigenvalues of an \(N \times N\) real symmetric matrix with real Gaussian entries. This distribution of random matrices is called the Gaussian Orthogonal Ensemble or GOE.
\item[] GSE: With \(\beta=4\), one gets the law of eigenvalues of an \(N \times N\) self-dual matrix with quaternionic Gaussian entries. This distribution of random matrices is called the Gaussian Symplectic Ensemble or GSE.
\item[] Tridiagonal models for arbitrary \(\beta\) : In fact, as was realized much later, for every choice \(\beta>0\) (and still \(V(x)=x^{2}\) ) there exists a random matrix ensemble whose eigenvalues are distributed on the real line according to the law \(\mathbb{P}_{N, \beta}\) for \(\mathrm{s}=0\). Dumitriu-Edelman and Killip-Nenciu [DE02, KN04] construct such models, that are sometimes referred to as the tridiagonal (or pentadiagonal in the case of [KN04]) models.
\item[] Ginibre ensemble: An important addition coming from non-Hermitian random matrix theory is the law of complex eigenvalues of an \(N \times N\) matrix where the entries are
\end{itemize}
chosen to be i.i.d. complex Gaussian variables with no symmetry imposed. This law can again be explicitly computed and coincides with (1.1.5) in the two-dimensional logarithmic case \(\mathrm{s}=0\), choosing \(V(x)=|x|^{2}\) as a confining potential and taking \(\beta=2\). This is called the Ginibre ensemble, after Jean Ginibre, see [Gin65]. Its eigenvalue statistics arise in quantum chaos [BF23]. Quaternionic and real variants are also discussed in [BF23].
We refer to [For10] for an extensive discussion of this connection between random eigenvalues and random particles with logarithmic interaction, which is particularly strong in the one-dimensional case.

This connection is among the reasons why the logarithmic case \(\mathrm{s}=0\), in particular the one-dimensional one, are by far the most intensively studied among Riesz gases. The random matrix correspondence provides a physical intuition as well as tools and methods from mathematical physics in order to study the eigenvalues drawn from certain classical ensembles of random matrices. For example, one may readily give a physical interpretation for a well-known phenomenon called "repulsion of eigenvalues": eigenvalues are less likely to be close to each other than if they were drawn independently at random, in fact after mapping them onto particles interacting through a repulsive logarithmic potential one may say that they repel each other logarithmically. Conversely, the random matrix models provide access to computing explicitly certain quantities for the log gas in one and two dimensions, see below.

Determinantal case. In both the one- and two-dimensional logarithmic cases at the specific temperature \({ }^{2} \beta=2\), the Gibbs measure \(\mathbb{P}_{N, \beta}\) acquires a special algebraic feature, which can be seen by rewriting it as
\[
d \mathbb{P}_{N, 2}\left(X_{N}\right)=\frac{1}{Z_{N, 2}}\left(\prod_{i<j}\left|x_{i}-x_{j}\right|\right)^{2} e^{-2 N \sum_{i=1}^{N} V\left(x_{i}\right)} d X_{N}
\]
with \(\prod_{i<j}\left|x_{i}-x_{j}\right|\) equal to the Vandermonde determinant of the points \(x_{1}, \ldots, x_{N}\). This makes the log gas ensemble in that particular instance belong to the class of determinantal point processes. An important consequence is that all of its correlation functions can be obtained explicitly by computing certain determinants, which allows to give very precise, exact answers to many questions through algebraic computations, see [For10,BF23]. Again, this is the reason why the log gas with \(\beta=2\) is the best understood of all, as we will see with many examples of results. The rewriting (1.2.1) also makes the \(\beta=2 \log\) gases a particular instance of orthogonal polynomial ensembles, which are Gibbs measures on \(\mathbb{R}^{N}\) of the form
\[
\frac{1}{Z_{N}}\left(\prod_{i<j}\left|x_{i}-x_{j}\right|\right)^{2} \prod_{i=1}^{N} d \mu\left(x_{i}\right),
\]
and form another well-developed field of study [K0̈5]. We refer to [HKPV09,Bor11] for more on determinantal point processes. In the physics literature, one sometimes speaks of systems that are exactly solvable.

Understanding the behavior of eigenvalues in certain ensembles can, for some questions, be sufficient because one expects many properties to be universal accross a broad family

\footnotetext{
\({ }^{2}\) For \(\mathbf{s}=0\) at \(\beta=1\) and 4, which correspond to the GOE and GSE models mentioned above, there is another specific algebraic structure called pfaffian process, for which exact computations are still possible in principle, but less tractable.
}
of random matrix models (see for instance [TV11, EPR \({ }^{+} \mathbf{1 0}\) ]). Universality has been well understood in determinantal cases \(\beta=2\), see [DKM \({ }^{+}\)99,Joh98, DG07, AHM11] and the survey [Kui11].

Self-avoiding walks in probability and random tilings. Motivated by statistical physics, the analysis of self-avoiding walks and random tilings has been a very active field of probability and integrable probability. At the heart one encounters again points with logarithmic-like repulsion and a discretized log gas on the real line at general temperature \(\beta\) [BGG17, Gor21], leading to similar limit point processes, questions and results as those encountered for the log gas. For reference on these topics as well as a general introduction to the field of integrable probability, see [BG16b].

For more on the aspects mentioned in Sections 1.2.1 and 1.2.2, we also refer to the very nice recent survey [Cha23a].
1.2.3. Vortices in condensed matter physics and fluids. In superconductors with applied magnetic fields, in rotating superfluids and in Bose-Einstein condensates, one observes the occurrence of quantized vortices, which are local point defects of superconductivity or superfluidity, surrounded by a current loop. The vortices repel each other, while being confined together by the effect of the magnetic field or rotation, and the result of the competition between these two effects is that, as predicted by Abrikosov [Abr57], they arrange themselves in a particular triangular lattice pattern, called Abrikosov lattice, cf. Fig. 1.1 (for more pictures, see www.fys.uio.no/super/vortex/). Superconductors and superfluids are

\begin{figure}
\includegraphics[alt={},max width=\textwidth]{https://cdn.mathpix.com/cropped/3ed073c3-ea7d-4ae2-ad19-0e6af763acde-013.jpg?height=522&width=469&top_left_y=1288&top_left_x=812}
\captionsetup{labelformat=empty}
\caption{Figure 1.1. Abrikosov lattice, H. F. Hess et al. Bell Labs Phys. Rev. Lett. 62, 214 (1989)}
\end{figure}
modelled by the celebrated Ginzburg-Landau energy [GL65], which in simplified form \({ }^{3}\) can be written
\[
\int|\nabla \psi|^{2}+\frac{\left(1-|\psi|^{2}\right)^{2}}{2 \varepsilon^{2}},
\]
where \(\psi\) is a complex-valued unknown function (the "order parameter" in physics) and \(\varepsilon\) is a small parameter, and gives rise to the associated Ginzburg-Landau equation
\[
\Delta \psi+\frac{1}{\varepsilon^{2}} \psi\left(1-|\psi|^{2}\right)=0
\]

\footnotetext{
\({ }^{3}\) The complete form for superconductivity contains a gauge field, but we omit it here for simplicity.
}
and its dynamical versions, the heat flow
\[
\partial_{t} \psi=\Delta \psi+\frac{1}{\varepsilon^{2}} \psi\left(1-|\psi|^{2}\right)
\]
and Schrödinger-type flow (called the Gross-Pitaevskii equation in the physics literature)
\[
i \partial_{t} \psi=\Delta \psi+\frac{1}{\varepsilon^{2}} \psi\left(1-|\psi|^{2}\right) .
\]

When restricting to a two-dimensional situation, it can be shown rigorously (this was pioneered by [BBH94] for (1.2.2) and extended to the full gauged model [BR95,SS07,SS12]) that the minimization of (1.2.2) can be reduced, in terms of the vortices and as \(\varepsilon \rightarrow 0\), to the minimization of an energy of the form (1.1.1) in the case \(\mathrm{d}=2, \mathrm{~s}=0\), (for a formal derivation, see also [Ser15]) and this naturally leads to the question of understanding the connection between minimizers of (1.1.1) and the Abrikosov triangular lattice. Similarly, the dynamics of vortices under (1.2.4) can be formally reduced to the gradient flow of (1.1.1) which is (1.1.7) with \(\beta=\infty\), respectively under (1.2.5) to the Hamiltonian flow associated to (1.1.1), (1.1.8) with \(\beta=\infty\) and \(\mathbb{J}\) equal to the matrix of rotation by \(\pi / 2\). This was established formally for instance in [PR93, CRS96, E94] and proven for a fixed number of vortices \(N\) and in the limit \(\varepsilon \rightarrow 0\) in [Lin96, JS98, CJ98,LX99a,LX99b,BJS08] until the first collision time and in [BOS05,BOS07,SBO07,Ser07] including after collision.

Vortices also arise in classical fluids, where in contrast with the situation of supercon-ductors and superfluids, their charge is not quantized. In that context the energy (1.1.1) with \(\mathrm{d}=2, \mathrm{~s}=0\), is sometimes called the Kirchhoff energy and the corresponding Hamiltonian system (1.1.8) with \(\mathbb{J}\) taken to be a rotation by \(\pi / 2\), known as the point-vortex system, corresponds to the dynamics of idealized vortices in an incompressible fluid whose statistical mechanics analysis was initiated by Onsager, see [ES06]. One of the motivations for studying the gradient flow with additive noise, as in (1.1.8), is precisely to understand fluid turbulence as he conceived. It has thus been quite studied as such, see [MP84] for further reference. The study of Newton's law (1.1.9) with interaction (1.1.1) is also motivated by plasma physics in which the interaction between ions is Coulombic, see the review [Jab14].

\subsection*{1.2.4. Energy minimizers, Fekete points and approximation theory.}

Best packings and minimal energy configurations. Finding point configurations that are optimal in some respect is an old, recurrent question in mathematics. One may think of the famous optimal (sphere) packing problem: among all possible arrangements of disks, balls, etc. of fixed radius, which one is the most compact, i.e., has the highest density? Since the radius is fixed, only the centers can be chosen, so it is really a problem about point configurations, that can be seen as the \(\mathrm{s} \rightarrow \infty\) limit of the minimization of the s-Riesz energy \(\mathcal{H}_{N}\). In the more general problem of energy minimization, one fixes a certain pair potential and asks: among all point configurations of fixed density, which one has the minimal interaction energy? Perhaps surprisingly, these questions are extremely difficult to answer in general, except in dimension 1. It is believed that in low enough dimension, many such problems are minimized by lattice point configurations. This is the so-called crystallization conjecture, we refer to [BL15] for a recent survey.

The solution to the optimal sphere packing problem is for instance only known for a handful of dimensions: \(\mathrm{d}=1,2,3\) and thanks to very recent progress \(\mathrm{d}=8,24\). This is a special case of the Cohn-Kumar conjecture [CK07] (relying on linear programming bounds at the level of Fourier transforms), which asserts that there are some universally minimizing
lattices in dimensions \(\mathrm{d}=2,8,24\), more precisely the triangular lattice \(A_{2}\) in dimension 2, the \(E_{8}\) lattice in dimension 8 and the Leech \(\Lambda_{24}\) lattice in dimension 24, which minimize not only the sphere packing problem but also all interaction energies which are of the form
\[
\sum_{i, j} f\left(\left|x_{i}-x_{j}\right|^{2}\right)
\]
with \(f\) a completely monotonic \({ }^{4}\) function. This conjecture was recently proven for \(\mathrm{d}=8,24\), first for the sphere packing problem in \(\left[\mathbf{V i a 1 7}, \mathbf{C K M}^{+} 17\right]\), and then in \(\left[\mathbf{C K M}^{+} \mathbf{2 2}\right]\) for all completely monotonic interactions, and it implies the same result for Coulomb and Riesz interactions in the same dimensions, as shown in [PS20]. The conjecture remains open for \(\mathrm{d}=2\). If proven true, it implies in view of [PS20] that points that minimize \(\mathcal{H}_{N}\) in the two-dimensional logarithmic or Riesz cases \(\mathrm{d}-2 \leq \mathrm{s}<\mathrm{d}\) arrange themselves along a triangular lattice, the same as the Abrikosov lattice in superconductors.

In high dimension, where the problem is important for error-correcting codes, it is expected that the solution is not a lattice (in dimension 10 already, the so-called "best lattice", a non-lattice competitor, is known to beat the lattices), see [CS99] for these aspects. We refer to [Coh17] for an introduction to this topic, which we will discuss further in Chapter 11.

Fekete points. Fekete points arise in approximation theory as the points minimizing interpolation errors for numerical integration [ST97]. More precisely, if one is looking for \(N\) interpolation points \(\left\{x_{1}, \ldots, x_{N}\right\}\) in some nice compact subset \(K \subset \mathbb{R}^{\mathrm{d}}\) such that the relation
\[
\int_{K} f(x) d x=\sum_{j=1}^{N} w_{j} f\left(x_{j}\right)
\]
holds when \(f\) is an arbitrary polynomial of degree \(\leq N-1\), one needs to compute the coefficients \(w_{j}\) such that \(\int_{K} x^{k}=\sum_{j=1}^{N} w_{j} x_{j}^{k}\) for \(0 \leq k \leq N-1\). This computation turns out to be easy if one knows how to invert the Vandermonde matrix of the \(\left\{x_{j}\right\}_{j=1 \ldots N}\). The numerical stability of this operation is as large as the condition number of the matrix, i.e., as the Vandermonde determinant of the \(x_{j}\) 's. In fact, the \(N\)-tuple of points that minimize the maximal interpolation error for general functions can be shown to be the Fekete points, defined as those that maximize the Vandermonde determinant \(\prod_{1 \leq i<j \leq N}\left|x_{i}-x_{j}\right|\), or equivalently minimize the energy \(-\frac{1}{2} \sum_{1 \leq i \neq j \leq N} \log \left|x_{i}-x_{j}\right|\) among all configurations in \(K\). Such problems are often studied on compact manifolds, such as the \(\mathbb{D}\)-dimensional sphere [Bra08,BH19, BS18].

In Euclidean space, one also considers weighted Fekete points, by introducing a weight \(V\) and asking which configuration maximizes the weighted Vandermonde determinant
\[
\prod_{1 \leq i<j \leq N}\left|x_{i}-x_{j}\right| e^{-N \sum_{i=1}^{N} V\left(x_{i}\right)}
\]
or equivalently minimizes the logarithmic energy functional
\[
-\frac{1}{2} \sum_{1 \leq i \neq j \leq N} \log \left|x_{i}-x_{j}\right|+N \sum_{i=1}^{N} V\left(x_{i}\right),
\]
which corresponds exactly to the minimization of \(\mathcal{H}_{N}\) with \(\mathrm{s}=0\). Fekete points can also be characterized as the zeroes of a family of orthogonal polynomials, see [Sim08].

\footnotetext{
\({ }^{4}\) A function \(f\) is said to be completely monotonic when \((-1)^{k} f^{(k)} \geq 0\) for each \(k \geq 0\), an important example \(e^{-c t}\) leading to Gaussian interactions.
}

Finally there is also interest in the approximation theory literature in studying Riesz "s-energies," i.e., the minimization of \(\sum_{1 \leq i \neq j \leq N} \frac{1}{\left|x_{i}-x_{j}\right|^{\mathrm{s}}}\) for all possible s, which provides a motivation for studying the Riesz case (1.1.2). For these aspects, we refer to the review papers [SK97,BHS14] and the recent book [BHS19].

Let us note that varying s from 0 to \(+\infty\) connects Fekete points to the sphere packing problem (which as mentioned above formally corresponds to \(\mathrm{s}=\infty\) ).

\subsection*{1.2.5. Other systems and further motivations.}

Two-component plasma. The two-dimensional, two-component plasma or 2DTCP is a counterpart to the 2DOCP introduced above, which consists in \(N\) particles \(X_{N}=\left(x_{1}, \ldots, x_{N}\right)\) of charge +1 and \(N\) particles \(Y_{N}=\left(y_{1}, \ldots, y_{N}\right)\) of charge -1 with a logarithmic interaction, which is now attractive for particles with opposite charges. The interaction energy is given by:
\[
\mathcal{H}_{N}\left(X_{N}, Y_{N}\right):=-\frac{1}{2} \sum_{1 \leq i \neq j \leq N} \log \left|x_{i}-x_{j}\right|-\frac{1}{2} \sum_{1 \leq i \neq j \leq N} \log \left|y_{i}-y_{j}\right|+\sum_{1 \leq i, j \leq N} \log \left|x_{i}-y_{j}\right|,
\]
and the particles are for instance constrained to a square in \(\mathbb{R}^{2}\). The canonical Gibbs measure associated to the system is again defined as:
\[
\frac{1}{Z_{N, \beta}} \exp \left(-\beta \mathcal{H}_{N}\left(X_{N}, Y_{N}\right)\right) d X_{N} d Y_{N}
\]
with obvious notation.
The energy is no longer bounded below. In fact \(\mathcal{H}_{N}\left(X_{N}, Y_{N}\right)=-\infty\) if two particles with opposite charges happen to have the same position, and more generally, \(\mathcal{H}_{N}\) can be very negative if two such particles are very close. However, since such configurations are rare for the Lebesgue measure \(d X_{N} d Y_{N}\), the Gibbs measure is still well defined for high temperatures, i.e. small values of \(\beta\). More precisely, the partition function converges for \(\beta<2\), the threshold for convergence of \(\int e^{-\beta \log |x-y|} d x d y\). Note that the convergence at high temperature is only true for attractive interactions that are less singular than the logarithm.

The 2DTCP is interesting due to its close relation to two important theoretical physics models: the XY model and the sine-Gordon model, which exhibit a Berezinski-Kosterlitz-Thouless phase transition [BG16a]. We refer to [Spe97] for a presentation of this connection, and [Frö76,DL74,FS81a,FS81b,GP77] for studies of the 2DTCP in the physics literature. We will not discuss the 2DTCP further in this book, but the techniques developed here can be adapted to a mathematical investigation of its properties, see [LSZ17].

Multi-component Coulomb gas. Even further, one can consider multi-component Coulomb systems, including a mixture of charges of arbitrary integer values with a neutralizing background [Mar88].

Other boundary conditions. There has also been interest in considering a Coulomb gas in a domain with boundary conditions, other Dirichlet condition (corresponding to a "metal wall") [JT96], or Neumann boundary condition [KS99,For16,BKS23]. Predictions are made for the decay of the correlations along the boundary (exponentially fast rather than the algebraic decay with free boundary conditions), and of the coefficient \(D_{\beta}\) in (1.3.5) below. Authors discuss We also refer to the related discussion in Chapter 7.

Complex geometry and theoretical physics. Coulomb systems and higher-dimensional analogues involving powers of determinantal densities are also of interest to geometers as a
way to construct Kähler-Einstein metrics with negative Ricci curvature on complex manifolds [Ber14,BBWN11]. Another motivation is the construction of Laughlin states for the fractional quantum Hall effect on complex manifolds, which effectively reduces to the study of a two-dimensional Coulomb gas on a manifold, possibly with nontrivial topology. The coefficients in the expansion of the (logarithm of the) partition function have interpretations as geometric invariants and conformal field theories, see for instance [Kle16, Kle19, Kle14, KMMW17], and the end of Section 9.3. Finally, recent work studying the Coulomb gas on a Jordan curve or a Jordan domain in the determinantal case \(\beta=2\) [JV23, CJ24] highlights the connection with geometry via Grunsky operators and the Loewner energy of Weil-Peterson curves.

\subsection*{1.3. Questions}

As usual in statistical mechanics [Hua63,Rue99], one would like to understand the typical behavior of the system under (1.1.5) in the thermodynamic limit \(N \rightarrow \infty\), and investigate hypothetical phase transitions and critical phenomena as the inverse temperature \(\beta\) varies. Compared to many of the topics listed above where exact formulae and determinantal structures play an important role, we will be looking for methods and results that apply to all inverse temperatures \(\beta\) even possibly depending on \(N\), and to the whole class of Coulomb and Riesz interactions constrained by (1.1.3).

Let us now list a set of questions that naturally arise, noting that we are still far from able to address them all.

We note that the scaling of the problem is set up so that most particles will be confined to a region of size \(O(1)\) of the space, which we call the macroscale, while the scale at which we see a finite number of particles in a box is the microscale \(N^{-1 / \mathrm{d}}\). Intermediate scales are called mesoscales.

Universality, phase portrait, phase transitions. Looking back to the very definition of our systems in (1.1.1) and (1.1.5), we see that there are three natural parameters: the pair interaction g, the confining potential \(V\) and the inverse temperature \(\beta\). Every time one studies the behavior of, say, a given observable, one may ask:
\begin{itemize}
\item[-] Does it depend on \(V\) ? A negative answer is usually called a form of universality. For example, the global distribution of the particles depends on \(V\) but their local arrangement is expected to be mostly universal, i.e. be independent of \(V\) up to rescalings. This has been proven only in the one-dimensional logarithmic case of \(\beta\)-ensembles in [BEY14, BEY12], and in the two-dimensional Coulomb case only for \(\beta=2\) [AHM11,HW21].
\item[-] How much does it depend on g ? This kind of universality with respect to the interaction is, in fact, not much explored, besides extensions to log-like cases in dimension 1 [BGG17,BGK15, Ven13]. In the present text, we rely crucially on the fact that g has a very specific form, but it would be very interesting to understand how much of the qualitative properties of Riesz gases are preserved under perturbation and depend only on the singularity of g at the origin and at infinity.
\item[-] Does it depend on \(\beta\) ? If so, is there any critical point, i.e. value of \(\beta\) at which the dependence as a function of the inverse temperature ceases to be smooth? Usually, this never happens at finite \(N\), but may arise in the thermodynamic limit \(N \rightarrow \infty\). If one may pinpoint a significant order parameter (an observable that encodes the order/disorder of the system) which, in the thermodynamic limit, does not depend
\end{itemize}
\begin{itemize}
\item[] smoothly on the inverse temperature, then there is a phase transition. Drawing the phase portrait of a system consists in listing such critical phenomena. It is a very delicate problem and, in a sense, the ultimate goal.
\end{itemize}

Observables. Many questions about such systems can be formulated as follow. Given a map \(\mathcal{O}_{N}\) from \(\left(\mathbb{R}^{\mathrm{d}}\right)^{N}\) to some space, we call observable the random variable \(\mathcal{O}_{N}\left(X_{N}\right)\), whose law is the push-forward of \(\mathbb{P}_{N, \beta}\) by \(\mathcal{O}_{N}\). Natural questions include:
\begin{itemize}
\item[-] Does the observable have a limit in law as \(N \rightarrow \infty\) ? Can we characterize this limit (besides its mere existence)? How does it depend on the scale at which the observable lives?
\item[-] Does the observable concentrate around certain values as \(N \rightarrow \infty\) ? If yes, at which speed: can we state concentration inequalities? Can we find a physical or mathematical characterization of those values?
\item[-] If the observable has a typical value in the limit, can we study the fluctuations? Are they Gaussian?
\end{itemize}
By extension, one can ask exactly the same questions about energy minimizers, for which observables and their limits are deterministic instead of random.

A first natural observable is the empirical measure \(\widehat{\mu_{N}}\) with values \(\mathcal{P}\left(\mathbb{R}^{\mathrm{d}}\right)\), defined by
\[
\widehat{\mu_{N}}\left(X_{N}\right):=\frac{1}{N} \sum_{i=1}^{N} \delta_{x_{i}} .
\]
Understanding its limit as \(N \rightarrow \infty\) corresponds to a Law of Large Numbers and provides a description of the particles density at the global or macroscale. This is well understood, see Chapters 2 and 3.

Another important class of observables consists in counting the number of points in balls (or other more general sets), or rather its difference with the expected limit,
\[
D(x, R):=\int_{B(x, R)} d\left(\sum_{i=1}^{N} \delta_{x_{i}}-N \mu\right)
\]
which we call the discrepancy in the ball \(B(x, R)\). We can here let \(R\) depend on \(N\), allowing to study point discrepancies at the macroscale \((R=1)\) down to the microscale \(R=N^{-1 / \mathrm{d}}\). The discrepancy in the number of points measures how regular a point distribution is, and, together with its variance, is a very important quantity from the point of view of the analysis of point processes, see e.g. [Tor18, TS03]. Also in approximation theory, the discrepancy is exactly the measure of the accuracy (or error) in the approximation, see for instance the surveys [Bil20, Cos]. We refer to Section 10.3 for a discussion of conjectures and results on the discrepancy in the two-dimensional Coulomb case.

A variant of the discrepancy consists in testing \(\sum_{i=1}^{N} \delta_{x_{i}}-N \mu\), where \(\mu=\lim _{N \rightarrow \infty} \widehat{\mu_{N}}\), not against indicator functions as in (1.3.1), but against more regular (say smooth) functions \(\varphi\), and study the size and fluctuations of regular linear statistics \(\sum_{i=1}^{N} \varphi\left(x_{i}\right)\) in the form
\[
\int_{\mathbb{R}^{d}} \varphi d\left(\sum_{i=1}^{N} \delta_{x_{i}}-N \mu\right)=N \int_{\mathbb{R}^{d}} \varphi d\left(\widehat{\mu_{N}}-\mu\right) .
\]
Again, \(\varphi\) can be taken to depend on \(N\) and be supported at macro, meso or microscales. Precise results are known for one and two-dimensional logarithmic cases, see Chapter 10.

For other relevant observables, one may think of something that encodes the arrangement of the particles at a certain scale. At the local or microscale, a natural choice would be the local configuration observable \(\mathcal{C}_{N, \bar{x}}^{\text {loc }}\) defined by fixing some point \(\bar{x}\) in \(\mathbb{R}^{\mathrm{d}}\) and looking at:
\[
\mathcal{C}_{N, \bar{x}}^{\mathrm{loc}}\left(X_{N}\right):=\sum_{i=1}^{N} \delta_{N^{1 / \mathrm{d}}\left(x_{i}-\bar{x}\right)},
\]
with values in the space of point configurations. The law on the limit of \(\mathcal{C}_{N, \bar{x}}^{\text {loc }}\) as \(N \rightarrow \infty\) is called a limiting point process, or local limit, for the ensemble. Even for energy minimizers, understanding the patterns formed by the points in the limit is very hard, except in dimension 1 which is the only one for which the interaction is convex. In contrast to the macroscopic behavior, several observations, (e.g. by numerical simulations, see Figure 1.2) indicate that

\begin{figure}
\includegraphics[alt={},max width=\textwidth]{https://cdn.mathpix.com/cropped/3ed073c3-ea7d-4ae2-ad19-0e6af763acde-019.jpg?height=376&width=1099&top_left_y=988&top_left_x=495}
\captionsetup{labelformat=empty}
\caption{Figure 1.2. Case \(\mathrm{d}=2, \mathrm{~s}=0\), with \(N=100\) and \(V(x)=|x|^{2}\), for \(\beta=400\) (left) and \(\beta=5\) (right).}
\end{figure}
the behavior of the system at the microscopic scale depends on \(\beta\) in a clear, non-trivial way. It is one of our main goals to analyze and characterize that \(\beta\)-dependence and the microscopic behavior.

Limit point processes. There are only few instances where the existence and nature of a limiting point process is known. The central ones are the case of the logarithmic interaction in dimension 1 with \(\beta=2\) for which the process is the sine-process [Meh04,For10,Bor11], and the case of the logarithmic interaction in dimension 2 with \(\beta=2\), or Ginibre ensemble, for which the limit is the Ginibre point process [Meh04, For10]. These are all instances of determinantal point processes. The special cases \(\beta=1\) and \(\beta=4\) also allow a similar treatment as pfaffian point processes. In the case of the logarithmic interaction in dimension 1 with general \(\beta\), the existence of a limiting point process, called the sine- \(\beta\) process, was established in [VV09, KS09]. Recently [GK24] proposed an approach to defining a \(G_{\infty} E\) ensemble corresponding to \(\beta=\infty\), and which also appears as a universal limit. Also recently, [Bou23a] established the existence of a limit point process in the case of the one-dimensional circular Riesz gas [Bou23a].

We will discuss the existence of subsequential limit points, and other ways to characterize the limits of (1.3.3) in Chapters 12 and 13. Once limiting point processes are obtained, one can ask for instance whether they satisfy Dobrushin-Lanford-Ruelle equations, whether these point processes are number rigid in the sense of [GP17], and whether they are hyperuniform
in the sense of [Tor18, TS03]. We refer to [OS08, DHLM21, DV23, Tho23, Leb23] for some results and to [Cos] for a survey of questions.

Correlations and statistics. With a slightly different mindset, one can try to understand the law of \(X_{N}\) itself. The \(k\)-point correlation function, or \(k\)-marginal (for \(k \geq 1\) ) is the function \(\rho_{N}^{(k)}:\left(\mathbb{R}^{\mathbf{d}}\right)^{k} \rightarrow[0,+\infty)\) defined by:
\[
\rho_{N}^{(k)}\left(x_{1}, \ldots, x_{k}\right)=\frac{1}{Z_{N, \beta}} \int_{\left(\mathbb{R}^{\mathrm{d}}\right)^{N-k}} \exp \left(-\beta N^{-\frac{\mathrm{s}}{\mathrm{~d}}} \mathcal{H}_{N}\left(X_{N}\right)\right) d x_{k+1} \ldots d x_{N}
\]
It can be thought of as giving the probability density of observing simultaneously a particle at \(x_{1}\), a particle at \(x_{2}, \ldots\), and a particle at \(x_{k}\). Correlation functions are a very powerful tool, and getting knowledge of the \(\rho_{N}^{(k)}\) 's allows one to answer many of the relevant questions about the system through (possibly challenging) computations. In particular the decay rate as \(\left|x_{1}-x_{2}\right| \rightarrow \infty\) of \(\rho^{(2)}\left(x_{1}, x_{2}\right)\), defined as the scaled \(N \rightarrow \infty\)-limit of \(\rho_{N}^{(2)}\left(x_{1}, x_{2}\right)\) indicates the state of the gas (roughly: solid if no decay, liquid for algebraic decay, and gas for exponential decay), and transitions in that decay rate depending on \(\eta\) correspond to phase-transitions.

In the special cases \(\beta=2\) and \(\mathrm{s}=0\) mentioned above where the particles form a determinantal point process, the \(N \rightarrow \infty\) limits of the \(\rho_{N}^{(k)}\) are identified as determinants of the form \(\rho^{(k)}=\operatorname{det}\left[K\left(x_{i}, x_{j}\right)\right]_{1 \leq i, j \leq k}\) for an explicit kernel \(K(x, y)\) : the sine-kernel for the case of the sine process, and an exponential kernel for the Ginibre point process. Aside from these special cases and other cases where correlation functions can be accessed via kernels expressed via orthogonal polynomials, no explicit formulae exist in general and estimating the correlation functions (let alone computing them exactly) or getting a handle on their decay rate is extremely difficult, with the exception of the one-dimensional situations. Note that a lot of the statistical physics literature [Mar88,MY80] establishes "sum rules" and charge fluctuations estimates but implicitly assuming properties of \(\rho^{(2)}\) at large distances and bootstrapping via BBGKY hierarchies satisfied by the higher order correlation functions, see also comments in Section 5.3.2.

A weaker form of the question consists in fixing a test function \(\varphi:\left(\mathbb{R}^{\mathrm{d}}\right)^{k} \rightarrow \mathbb{R}\) and considering the \(k\)-point statistics
\[
\sum_{1 \leq i_{1}, \ldots, i_{k} \leq N} \varphi\left(x_{i_{1}}, \ldots, x_{i_{k}}\right)
\]
as a random variable whose law we try to understand as \(N \rightarrow \infty\), which is the generalization of the linear statistics case \(k=1\) of (1.3.2).

For the one-dimensional Coulomb gas, the behavior of \(\rho^{(1)}\) and \(\rho^{(2)}\) was elucidated, proving crystallisation [Kun74, BL75, AM81], see also the discussion in [Lew22, p. 54]. For the one-dimensional Riesz case with \(\mathrm{s}>0\), [Bou23a] proves a rate of decay of correlations of the particles gaps.

For the two and three-dimensional Coulomb gas, a phase transition at finite, non-zero temperature has been conjectured in the physics literature based on numerical observations : in dimension 2 it happens around \(\beta=140\) [CLWH82, CC83] and in dimension 3 around \(\beta=175\) [BST66, JC96], see also the review [KK16]. This transition should correspond to a change of decay of \(\rho^{(2)}\) from exponential to algebraic as \(\beta\) crosses the hypothetical transition temperature. Its existence and precise nature is still disputed in the physics literature, see [CSA21], and getting any mathematical understanding about it remains a fascinating challenge.

Free/minimal energy expansions. For energy minimizers, it is natural to understand the value of \(\min \mathcal{H}_{N}\) and its asymptotic expansion in \(N \rightarrow \infty\), if it exists.

In the statistical mechanics setting, a similar role is played by the partition function defined in (1.1.6), and more precisely by the free energy \(-\frac{1}{\beta} \log Z_{N, \beta}\). Knowing it is important because it gives access to many physical quantities associated to the system (for e.g. differentiating \(Z_{N, \beta}\) with respect to \(\beta\) yields the average energy, etc), see statistical mechanics textbooks such as [Hua63]. We will also see that evaluating the free energy is directly connected with (hence key to understanding) the fluctuations of linear statistics.

For the one-dimensional Coulomb gas with quadratic confinement, the \(N \rightarrow \infty\) expansion of \(\log Z_{N, \beta}\) is given in [Kun74], and the coefficients are shown to be analytic in \(\beta\). For the one-dimensional log gas, the value of \(Z_{N, \beta}\) is known explicitly for all \(\beta>0\) when \(V(x)=x^{2}\) via the exact computation of the integral in (1.1.6), which uses so-called Selberg integrals (see e.g. [Meh04]). For more general \(V\) 's an expansion in \(N\) to any order is also known [BG13, Shc13]. For the two-dimensional Coulomb gas however, no equivalent of the Selberg integral exists and the exact value of \(Z_{N, \beta}\) is only known for the Ginibre case \(\beta=2\) and \(V(x)=|x|^{2}\) [Meh04], and a few other determinantal cases mentioned at the end of Chapter 9.

Works of [Imb83,BF80b,BF80a] studied the grand canonical case for small \(\beta\) in dimensions 2 or 3, mapping the model to a quantum field theory by sine-Gordon transformation. This leads to believe that the coefficients of \(\log Z_{N, \beta}\) should be analytic in \(\beta\) when \(\beta\) is close enough to 0.

There are conjectures on the expansion of \(\min \mathcal{H}_{N}\) for Fekete points (energy minimizers for \(\mathrm{s}=0\) ) on the 2-sphere [RSZ94], see also [BHS12], as well as conjectures for the expansion of the free energy in the two-dimensional logarithmic case [JGP94,TF99,ZW06,CFTW15, Kle16], in both cases the (free) energy expansion is conjectured to be of the form
\[
\log Z_{N, \beta}=A_{\beta} N^{2}+\frac{1}{4} N \log N+B_{\beta} N+C_{\beta} \sqrt{N}+D_{\beta} \log N+E_{\beta}+o(1),
\]
with the coefficients having physical and geometric interpretations (we refer to the end of Section 9.3 for the precise formulas). The existence of the \(B_{\beta} N\) term corresponds to a thermodynamic limit (or limit of free energy per particle) in the statistical mechanics language. In particular, if these coefficients are found to depend on the inverse temperature in a nonsmooth way, it is again an indication of a phase transition - in fact a phase transition can be expected to be manifested by a joint change of smoothness of the free energy and change of decay rate of the two-point correlation function as described in the previous paragraph.

Other observables. One can think of other natural observables, such as the minimal distance between two particles [BAB13, FW21, FTW19, Ame18, AR23, Tho24], or the maximal distance to the support of \(\mu\) [Ame21]. We will discuss them a bit in Section 5.3. The electrostatic field generated by the particles, and its maximal value, are also observables of interest, see [Lew22]. Closely related is the characteristic polynomial for \(\beta\)-ensembles and the two-dimensional log gas, together with its maximum, which have been the object of many studies [CMN18, BMP22, ?, LP23, ABZ23, LLZ24].

\subsection*{1.4. Plan of the book}

The book starts with the analysis of the macroscopic behavior of the Coulomb or Riesz gas, which is governed by the Frostman equilibrium measure \(\mu_{V}\), unique minimizer among
probability densities of
\[
\mathcal{E}(\mu)=\frac{1}{2} \iint_{\mathbb{R}^{d} \times \mathbb{R}^{d}} \mathrm{~g}(x-y) d \mu(x) d \mu(y)+\int_{\mathbb{R}^{d}} V(x) d \mu(x)
\]
We start in Chapter 2 with the characterization and description of the equilibrium measure, which are basics of potential theory. We then describe the less well-known connection of this minimization problem with the classical obstacle problem of calculus of variation in the Coulomb case, and the fractional obstacle problem in the general Riesz case. We then examine and describe the thermal equilibrium measure, a version of the minimization problem (1.4.1) with an added entropy cost \(\int \mu \log \mu\), for which we present a general existence theorem. Even though the equilibrium measure is what is generally used, the thermal measure provides a more accurate description of the particles density, particularly when the inverse temperature gets small.

Chapter 3 connects the Coulomb/Riesz gas to the (thermal) equilibrium measure, via the framework of \(\Gamma\)-convergence and large deviations, which we start by reviewing. The first main result is that, for minimizers of \(\mathcal{H}_{N}\), the large \(N\) limit of the empirical measure \(\frac{1}{N} \sum_{i=1}^{N} \delta_{x_{i}}\) converges to the equilibrium measure \(\mu_{V}\). For general configurations the energy \(\mathcal{H}_{N}\) can be described in terms of the limit energy (1.4.1) for the limit of the empirical measure. These facts are standard for logarithmic interactions but here we give a presentation that applies to fairly general interaction g, often left out in the literature. In particular we present a streamlined generalization to all Riesz cases and all temperature regimes of the Large Deviations Principles of [HP00,BAZ98,BAG97], asserting roughly that
\[
\mathbb{P}_{N, \beta}\left(\mu_{N} \simeq \mu\right) \approx e^{-\beta N^{1-\frac{\mathrm{s}}{\mathrm{~d}}}(\mathcal{E}(\mu)-\min \mathcal{E})},
\]
i.e. the probability that the empirical measures limits to something else than the equilibrium measure is exponentially small as \(N \rightarrow \infty\). This elucidates the macroscopic behavior of the Coulomb/Riesz gas.

The second part of the book is focused on the next-order electric (called modulated in the dynamical context) energy. This quantity, defined for any configuration \(X_{N}\) and any reference probability density \(\mu\) by
\[
\begin{aligned}
\mathrm{F}_{N}\left(X_{N}, \mu\right) & =\frac{1}{2} \iint_{\{x \neq y\}} \mathrm{g}(x-y) d\left(\sum_{i=1}^{N} \delta_{x_{i}}-N \mu\right)(x) d\left(\sum_{i=1}^{N} \delta_{x_{i}}-N \mu\right)(x) \\
& =\frac{N^{2}}{2} \iint_{\{x \neq y\}} \mathrm{g}(x-y) d\left(\widehat{\mu_{N}}-\mu\right)^{\otimes 2}(x, y),
\end{aligned}
\]
corresponds to a Coulomb/Riesz interaction of a system discrete point charges and a negative background charge \(-\mu\). It can be used as a "metric" to quantify the convergence of the empirical measure to the reference measure \(\mu\). In Chapter 4, the energy is studied in detail, in particular we present its electric reformulation as the (weighted) Dirichlet energy of the electric potential
\[
h_{N}=\mathrm{g} *\left(\sum_{i=1}^{N} \delta_{x_{i}}-N \mu\right),
\]
or square of the electric field \(\int\left|\nabla h_{N}\right|^{2}\), which in particular allows to localize the energy. The electric reformulation involves a renormalization of the integral, performed via a truncation procedure by smearing of the charges on spheres with point-dependent radii. We describe a
crucial monotonicity property, with respect to the truncation radii, of this renormalization, which allows to deduce the coercivity of the modulated energy and the fact that \(\frac{1}{N^{2}} \mathrm{~F}_{N}\) is essentially a metric \(\left\|\widehat{\mu_{N}}-\mu\right\|^{2}\) in a weak Sobolev norm, but computed in a renormalized fashion. This way, it controls charge discrepancies as in (1.3.1) or the difference between the empirical measure and the reference measure \(\mu\).

In Chapter 5, we show how the quantity \(\mathrm{F}_{N}\) appears at the next order in an exact splitting formula for \(\mathcal{H}_{N}\), after subtracting off the energy of either the equilibrium measure or the thermal equilibrium measure. More precisely, one checks that for any configuration
\[
\mathcal{H}_{N}\left(X_{N}\right)=N^{2} \mathcal{E}\left(\mu_{V}\right)+\mathrm{F}_{N}\left(X_{N}, \mu_{V}\right)+\text { effective confinement energy },
\]
and a convenient variant with respect to the thermal equilibrium measure. This allows to effectively reduce the Riesz gas energy to the modulated energy \(\mathrm{F}_{N}\). Inserting the general lower bound on \(\mathrm{F}_{N}\) found in Chapter 4, one then obtains an easy lower bound on the partition function in terms of \(N\). It can be complemented with an upper bound, and together these very directly imply concentration bounds quantifying the closeness of the empirical measure to \(\mu_{V}\) thanks to the fact that \(\mathrm{F}_{N}\left(X_{N}, \mu_{V}\right)\) is like a (square) distance between them. At the end of Chapter 5 we discuss various questions of localization (near the support of \(\mu_{V}\) ), separation, charge excess and discrepancy; on these topics we describe some results of Ameur et. al. and the isotropic averaging method of Thoma.

Chapter 6 makes a detour through the question of dynamics for systems with Coulomb/Riesz interactions, i.e. analyzing the large \(N\) limit of (1.1.7) and (1.1.8). We first present a functional inequality on \(\mathrm{F}_{N}\) that has been termed commutator estimate. This functional inequality allows to control derivatives of \(\mathrm{F}_{N}\left(X_{N}, \mu\right)\) along a generic transport applied to both the points of the configuration \(X_{N}\) and \(\mu\). These derivatives are bounded in terms of \(\mathrm{F}_{N}\) and the Lipschitz norm of the transport map. This commutator estimate is the key to proving quantitative mean-field convergence for dynamics of systems of points with Coulomb /Riesz interactions, either conservative (1.1.8) or gradient flows (1.1.7), via the modulated energy method, or modulated free energy method in the case with noise. These convergence results are presented in that chapter and of independent interest. The commutator estimate is also important later for the transport calculus approach to fluctuations of Chapter 9.

The third part of the book concerns the mesoscopic behavior of Coulomb gases (in that part we focus exclusively on the Coulomb case for simplicity) and in particular in proving local laws, i.e. exponential moment bounds on the localized version of \(\mathrm{F}_{N}\) introduced in Chapter 4. The idea to do so, presented in Chapter 7, is to use a bootstrap on scales and compare two energy quantities, one defined with Dirichlet boundary conditions and one with Neumann boundary condition, and show that they are close. The crucial technical tool to show this is the screening procedure. In Chapter 8, we explain how to perform the bootstrap on scales to derive local laws: local laws at the macroscale are easy consequences of the free energy bounds of Chapter 5, then the screening procedure allows to deduce almost additivity of the free energy and of the system along slightly smaller than macroscopic boxes, up to surface errors. The local laws then hold down to this slightly smaller scale. The reasoning can then be iterated to get the local law on smaller and smaller scales, until the estimates saturate at a new (temperature-dependent) minimal scale, which is the microscale \(N^{-\frac{1}{d}}\) if \(\beta\) is bounded below, \(\beta^{-\frac{1}{2}} N^{-\frac{1}{\mathrm{~d}}}\) otherwise. The local laws being a byproduct of the almost additivity of the free energy, they naturally come together with free energy expansions with explicit error rates in \(N^{1-\frac{1}{\mathrm{~d}}}\) corresponding to surface errors, for uniform equilibrium measures.

In Chapter 9, we introduce the transport method and transport calculus with a view on studying fluctuations. This method consists in viewing the comparison of the free energy of a Coulomb gas with an external potential \(V\) and that of a Coulomb gas with perturbed potential \(V+t \xi\) in terms of a transport map between the corresponding equilibrium measures. This allows in particular to obtain free energy expansions with explicit error rates for varying equilibrium measures, corresponding to the expansion down to the \(B_{\beta} N\) term in (1.3.5), with explicit \(o(N)\) error. In Chapter 10, we combine the transport method of Chapter 9 and the commutator estimates of Chapter 6 to obtain bounds on fluctuations of linear statistics, again for Coulomb gases in arbitrary dimension. When specializing to one and two-dimensional Coulomb gases, we prove a complete central limit theorem, which we now state for dimension 2.

Theorem. If \(\mathrm{d}=2\) and \(\mathrm{s}=0\), for \(\xi\) regular enough,
\[
\int \xi d\left(\sum_{i=1}^{N} \delta_{x_{i}}-N \mu_{V}\right)
\]
converges as \(N \rightarrow \infty\) to a Gaussian with explicit mean and variance \(\frac{1}{2 \beta} \int|\nabla \xi|^{2}\). In particular, for \(\beta=\infty\), i.e. for minimizers of \(\mathcal{H}_{N}, \int \xi d\left(\sum_{i=1}^{N} \delta_{x_{i}}-N \mu_{V}\right)\) converges as \(N \rightarrow \infty\) to an explicit constant.

This result can be rephrased as the convergence of the electric potential (1.4.2) to the 2D Gaussian free field. It is also valid for test-functions \(\xi\) that are localized on mesoscales, all the way down to large multiples of the microscale. Chapters 9-10 are rather independent from what follows.

The last part of the book focuses on the microscopic description of the configurations via the jellium renormalized energy W, an infinite volume energy version of the Coulomb / Riesz interaction of an infinite system of point charges neutralized by a uniform background charge (i.e. a jellium), defined via the electric formulation of the energy. In this part we return to the general setting of Riesz interactions. This jellium energy is introduced in Chapter 11 and its properties are described. The question of its minimization is connected with crystallization questions and the Cohn-Kumar conjecture alluded to above.

Chapter 12 derives this energy \(\mathbb{W}\) as the \(N \rightarrow \infty\) limit energy of the next order energy \(\mathrm{F}_{N}\). This is expressed in terms of empirical fields or limit point processes, i.e. probability measures \(P\) on point configurations that are obtained as limits of quantities like (1.3.3). The connection between \(\mathrm{F}_{N}\) and \(\mathbb{W}\), again obtained via the electric formulation of the energy, is first expressed via a general lower bound on \(\mathrm{F}_{N}\) by the average of \(\mathbb{W}\) with respect to the probability \(P\). We then obtain the main theorem stating that the empirical fields (i.e. local limits at the microscale) of minimizers of \(\mathcal{H}_{N}\) must converge to minimizers of \(\mathbb{W}\), thus connecting to the crystallization questions of the prior chapter. This is proven by combining the general lower bound with an upper bound construction relying on the screening procedure.

In Chapter 13, we adapt this to the probabilistic situation of the Coulomb/Riesz gas ensemble. This requires combining the energetic effects (the derivation of W) with the entropic effects, which are accounted for via a Sanov-type theorem at the level of empirical fields. The combination of the two allows to derive a Large Deviations Principle for the empirical field, with a rate function that takes the form of a free energy, as a sum of \(\beta\) times the energy W and the specific relative entropy of the limit point process with respect to the Poisson point process. This provides a variational interpretation of the limiting point processes, where the
energetic (favoring ordered configurations) and entropic (favoring disorder) effects compete. The LDP, which is for macroscopic averages of the empirical field, is complemented in the Coulomb case by a local version, for mesoscopic and down to microscopic averages.

\section*{Part 1}

\title{
Macroscopic behavior
}

\section*{CHAPTER 2}

\section*{The equilibrium measure(s)}

As mentioned in the previous chapter, our setting in this text is that of Riesz interaction potentials
\[
g(x)= \begin{cases}\frac{1}{s}|x|^{-s} & s \neq 0 \\ -\log |x| & s=0 \\ d-2 \leq s<d . & \end{cases}
\]
We note that either \(\mathrm{s} \geq 0\) and g is singular at the origin, or \(\mathrm{d}=1\) and \(-1 \leq \mathrm{s}<0\). In all cases, g is radial decreasing.

As mentioned previously, the leading order behavior of the energy \(\mathcal{H}_{N}\) is governed by the functional
\[
\mathcal{E}(\mu):=\frac{1}{2} \iint_{\mathbb{R}^{d} \times \mathbb{R}^{d}} \mathrm{~g}(x-y) d \mu(x) d \mu(y)+\int_{\mathbb{R}^{d}} V(x) d \mu(x)
\]
defined over the space \(\mathcal{P}\left(\mathbb{R}^{d}\right)\) of probability measures on \(\mathbb{R}^{d}\).
Note that \(\mathcal{E}(\mu)\) is simply a continuum version of the discrete Hamiltonian \(\mathcal{H}_{N}\) defined over all \(\mathcal{P}\left(\mathbb{R}^{\mathrm{d}}\right)\), which may also take the value \(+\infty\). From the point of view of statistical mechanics, \(\mathcal{E}\) is the "mean-field" limit energy of \(\frac{1}{N^{2}} \mathcal{H}_{N}\), while we will see in the next chapter that from the point of view of probability, \(\mathcal{E}\) also plays the role of a rate function.

Its minimization turns out to be a classical problem of electrostatics, that of finding the equilibrium distribution of charges in a capacitor with an external potential also called the "capacitance problem." It was historically studied by Gauss and settled by Frostman [Fro35]. It is thus a fundamental question in potential theory, a topic which itself grew out of the study of the electrostatic or gravitational potential, see e.g. [Lan72, AH96, Doo01, ST97] and references therein. The case of \(\mathrm{d}=2\) and \(\mathrm{g}(x)=-\log |x|\) is precisely treated in [ST97, Chap. 1]. Higher dimensional and more general singular interaction potentials are treated for instance in [CGZ14]. The general case, that we will treat, is not more difficult.

We will see that, under appropriate assumptions, \(\mathcal{E}\) has a unique minimizer \(\mu_{V}\), called the equilibrium measure, or the Frostman equilibrium measure, or sometimes the extremal measure. The equilibrium measure arises as the Law of Large Numbers limit of the Gibbs measure (1.1.5), we will show in the next chapter a stronger version of this result in the form of a Large Deviations Principle.

We will also discuss the thermal equilibrium measure \(\mu_{\theta}\) defined for any given inverse temperature \(\theta\) as the minimizer in \(\mathcal{P}\left(\mathbb{R}^{d}\right)\) of the functional \(\mathcal{E}\) with an added entropy term, i.e.,
\[
\mathcal{E}_{\theta}(\mu):=\mathcal{E}(\mu)+\frac{1}{\theta} \int_{\mathbb{R}^{\mathrm{d}}} \mu \log \mu .
\]

This energy functional arises when taking into account temperature effects in the study of (1.1.5), this was previously used for instance in [CLMP92,Kie93,RSY14,ABG12]. As we will see throughout the text, when temperature is present, the thermal equilibrium measure, with the choice \(\theta=\beta N^{1-\frac{s}{\mathrm{~d}}} \gg 1\) in our scaling, always provides a more precise description of the point distribution (see already Remark 2.21 below), and it will help in our study of regimes of \(\beta\) very small when \(N \rightarrow \infty\). The discussion of the thermal equilibrium measure is new in this level of generality and we have reduced to rather minimal assumptions for its existence.

\subsection*{2.1. Existence, uniqueness, and characterization of the equilibrium measure}

