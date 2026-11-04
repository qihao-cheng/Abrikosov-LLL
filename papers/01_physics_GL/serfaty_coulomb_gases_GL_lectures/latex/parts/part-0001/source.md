\title{
Coulomb Gases and Ginzburg-Landau Vortices
}

\author{
Sylvia Serfaty
}

November 2014

\section*{Acknowledgments}

These are the lecture notes of the "Nachdiplomvorlesung" course that I taught in the Spring of 2013 at the ETH Zürich, at the invitation of the Forschungsinstitut für Mathematik. I would like to express my deep gratitude to Tristan Rivière, director of the FIM, for this invitation, and to him, Thomas Kappeler, Michael Struwe and Francesca da Lio, for making my stay particularly enjoyable and stimulating.

I am grateful to those who followed the course for their constructive questions and comments. A particular acknowledgment goes to Thomas Leblé for taking notes and typing the first draft of the manuscript, as well as for making the figures.

The material covered here is based primarily on works with Etienne Sandier, and with Nicolas Rougerie, I am very grateful to them for the fruitful collaborations we have had. Finally, this manuscript also benefited from comments by Ofer Zeitouni to whom I extend thanks here.

\section*{Contents}
1 Introduction ..... 5
1.1 From the Ginzburg-Landau model to the 2D Coulomb gas ..... 5
1.1.1 Superconductivity and the Ginzburg-Landau model ..... 5
1.1.2 Reduction to a Coulomb interaction ..... 8
1.2 The classical Coulomb gas ..... 9
1.2.1 The general setting ..... 9
1.2.2 Two-dimensional Coulomb gas ..... 10
1.2.3 The one-dimensional Coulomb gas and the log gas ..... 12
2 The leading order behavior of the Coulomb gas ..... 14
\(2.1 \Gamma\)-convergence : general definition ..... 15
\(2.2 \Gamma\)-convergence of the Coulomb gas Hamiltonian ..... 17
2.3 Minimizing the mean-field energy via potential theory ..... 18
2.4 The mean field limit ..... 26
2.5 Linking the equilibrium measure with the obstacle problem ..... 31
2.5.1 Short presentation of the obstacle problem ..... 32
2.5.2 Connection between the two problems ..... 34
2.6 Large deviations for the Coulomb gas with temperature ..... 38
3 Splitting the Hamiltonian ..... 44
3.1 Expanding the Hamiltonian ..... 44
3.2 The truncation procedure and splitting formula ..... 47
3.3 The case \(d=1\) ..... 51
3.4 Almost monotonicity ..... 53
3.5 The splitting lower bound ..... 55
3.6 Consequences ..... 56
3.7 Control of the potential and charge fluctuations ..... 57
4 Definition(s) and properties of the renormalized energy ..... 61
4.1 Motivation and definitions ..... 61
4.2 First properties ..... 65
4.3 Almost monotonicity of \(\mathcal{W}_{\eta}\) and lower bound for \(\mathcal{W}\) ..... 68
4.4 Well separated and periodic configurations ..... 70
4.5 Partial results on the minimization of \(W\) and \(\mathcal{W}\), and the crystal- lization conjecture ..... 76
5 Deriving \(\mathcal{W}\) as the large \(n\) limit : lower bound via a general ab- stract method ..... 81
5.1 Lower bound for 2-scales energies ..... 81
5.2 Next order for the Coulomb gas ..... 86
5.2.1 Assumptions ..... 86
5.2.2 Lower bound ..... 87
6 Deriving \(\mathcal{W}\) as the large \(n\) limit: screening, upper bound, and consequences ..... 93
6.1 Separation of points and screening ..... 93
6.2 Upper bound and consequences for ground states ..... 99
6.3 Consequences on the statistical mechanics ..... 103
7 The Ginzburg-Landau functional: presentation and heuristics ..... 107
7.1 The functional ..... 107
7.2 Types of states, critical fields ..... 108
7.2.1 Types of solutions and phase transitions ..... 108
7.2.2 Vortex solutions ..... 109
7.2.3 Related models ..... 110
7.3 Heuristics ..... 111
7.3.1 Rough heuristics ..... 111
7.3.2 The vorticity measure and the London equation ..... 112
7.3.3 Formal derivation of the first critical field ..... 113
8 Main mathematical tools for Ginzburg-Landau ..... 116
8.1 The ball construction method ..... 116
8.1.1 A sketch of the method ..... 117
8.1.2 A final statement ..... 121
8.2 The "Jacobian estimate" ..... 123
9 The leading order behavior for Ginzburg-Landau ..... 126
9.1 The \(\Gamma\)-convergence result ..... 126
9.2 The proof of \(\Gamma\)-convergence ..... 127
9.2.1 Lower bound ..... 127
9.2.2 Upper bound ..... 129
9.3 Mean-field limit and obstacle problem ..... 131
9.4 The intermediate regime near \(H_{c_{1}}\) ..... 134
10 The splitting and the next order behavior for Ginzburg-Landau ..... 136
10.1 Splitting ..... 136
10.2 Deriving \(W\) from Ginzburg-Landau ..... 140
10.2.1 Rescaling and notation ..... 140
10.2.2 Lower bound ..... 141
10.2.3 Upper bound ..... 144
10.2.4 A statement of main result ..... 145

\section*{1 Introduction}

These lecture notes are devoted to the mathematical study of two physical phenomena that have close mathematical connections: vortices in the Ginzburg-Landau model of superconductivity on the one hand, and classical Coulomb gases on the other hand. A large part of the results we shall present originates in joint work with Etienne Sandier (for Ginzburg-Landau and two dimensional Coulomb gases) and in joint work with Nicolas Rougerie (for higher dimensional Coulomb gases), recently revisited in work with Mircea Petrache. In order to simplify the presentation, we have chosen to present the material in reverse chronological order, starting with the more recent results on Coulomb gases which are simpler to present, and finishing with the more complex study of vortices in the Ginzburg-Landau model. But first, in this introductory chapter, we start by briefly presenting the two topics and the connection between them.

\subsection*{1.1 From the Ginzburg-Landau model to the 2D Coulomb gas}

\subsection*{1.1.1 Superconductivity and the Ginzburg-Landau model}

The Ginzburg-Landau model is a very famous physics model for superconductivity. Superconductors are certain metallic alloys, which, when cooled down below a very low critical temperature, lose their resistivity and let current flow without loss of energy. This is explained at the microscopic level by the creation of superconducting electron pairs called Cooper pairs (Bardeen-Cooper-Schrieffer or BCS theory), and superconductivity is a macroscopic manifestation of this quantum phenomenon. The Ginzburg-Landau theory, introduced on phenomenological grounds by Ginzburg and Landau in the 1950's, some forty years after superconductivity had first been discovered by Kammerling Ohnes in 1911, has proven amazingly effective in describing the experimental results and predicting the behavior of superconductors. It is only very recently that the Ginzburg-Landau theory GL has been rigorously (mathematically) derived from the microscopic theory of Bardeen-Cooper-Schrieffer BCS, also dating from the 50's, by Frank, Hainzl, Seiringer and Solovej [FHSS].

These superconducting alloys exhibit a particular behavior in the presence of a magnetic field : the superconductor levitates above the magnet. This is explained by the Meissner effect : the superconductor expells the magnetic field. This only happens when the external field \(h_{e x}\) is not too large. There are three critical fields \(H_{c_{1}}, H_{c_{2}}, H_{c_{3}}\) for which phase transitions occur. Below the first critical field \(H_{c_{1}}\), the material is everywhere superconducting. At \(H_{c_{1}}\), one first observes local de-
fects of superconductivity, called vortices, around which a superconducting loop of current circulates. As \(h_{e x}\) increases, so does the number of vortices, so that they become densely packed in the sample. The vortices repel each other, while the magnetic field confines them inside the sample, and the result of the competition between these two effects is that they arrange themselves in a particular triangular lattice pattern. It was predicted by Abrikosov [Abri], and later observed experimentally, that there should be periodic arrays of vortices appearing in superconductors, and this was later observed experimentally (Abrikosov and Ginzburg earned the 2003 Nobel Prize for their discoveries on superconductivity), cf. Fig. 1.1 (for more pictures, see www.fys.uio.no/super/vortex/).

\begin{figure}
\includegraphics[alt={},max width=\textwidth]{https://cdn.mathpix.com/cropped/2dc3ac62-ec3d-49f7-8ef7-ddd579cb3e1e-006.jpg?height=556&width=501&top_left_y=883&top_left_x=888}
\captionsetup{labelformat=empty}
\caption{Figure 1.1. Abrikosov lattice, H. F. Hess et al. Bell Labs Phys. Rev. Lett. 62, 214 (1989)}
\end{figure}

These triangular lattices (originally Abrikosov predicted a square lattice but he had made a small mistake) then became called Abrikosov lattices. A part of our study, detailed in this course, is aimed towards understanding why this particular lattice appears.

The second and third critical fields correspond respectively to the loss of superconductivity in the sample bulk and to the complete loss of superconductivity. These two transitions are not the focus of our study, and for more mathematical details on them, we refer to the monograph by Fournais and Helffer [FH1]. For a physics presentation of superconductivity and the Ginzburg-Landau model we refer to the standard texts [SST, DeG, Ti], for a mathematical presentation one can see [SS4, FH1] and references therein.

In non-dimensionalized form and in a simply connected domain \(\Omega\) of the plane, the model proposed by Ginzburg-Landau can be written as the functional
\[
G_{\varepsilon}(u, A)=\frac{1}{2} \int_{\Omega}|(\nabla-i A) u|^{2}+\left|\operatorname{curl} A-h_{\mathrm{ex}}\right|^{2}+\frac{\left(1-|u|^{2}\right)^{2}}{2 \varepsilon^{2}} .
\]
This may correspond to the idealized situation of an infinite vertical cylindrical
sample of cross-section \(\Omega\) and a vertical external field of intensity \(h_{\mathrm{ex}}\), or to a thin film.

Here
\begin{itemize}
\item[-] \(u: \Omega \rightarrow \mathbb{C}\), usually denoted by \(\psi\) in the physics literature, is called the order parameter. Its modulus (the density of Cooper pairs of superconducting electrons in the BCS theory) indicates the local state of the material: where \(|u| \approx 1\), the material is in the superconducting phase, where \(|u| \approx 0\) in the normal phase. The vortices correspond to isolated zeroes of \(u\), and since \(u\) is complex-valued each zero carries an integer topological degree, like a "topological charge."
\item[-] \(A: \Omega \rightarrow \mathbb{R}^{2}\) is the vector potential of the magnetic field \(h=\operatorname{curl} A\) (defined by \(\operatorname{curl} A:=\partial_{1} A_{2}-\partial_{2} A_{1}\) ), which is thus a real-valued function.
\item[-] The parameter \(h_{\mathrm{ex}}>0\) is the intensity of the applied (or external) magnetic field.
\item[-] The parameter \(\varepsilon>0\) is a material constant, corresponding to the ratio between characteristic lengthscales of the material (the coherence length over the penetration depth). We will be interested in the asymptotic regime \(\varepsilon \rightarrow 0\). The functional is generally expressed in the physics literature in terms of the inverse of the constant \(\varepsilon\), denoted \(\kappa\), and called the Ginzburg-Landau parameter. Materials with high- \(\kappa\) (the case we are interested in) are sometimes called "extreme type-II superconductors," and the limit \(\kappa \rightarrow \infty\) is often called the London limit.
\end{itemize}
When considering the problem of minimizing the functional \(G_{\varepsilon}\), a heuristic examination leads to observing that :
\begin{itemize}
\item[-] The term \(\left(1-|u|^{2}\right)^{2}\) favors \(u\) close to 1 , hence \(u\) should not vanish too often, especially as \(\varepsilon \rightarrow 0\). A dimensional analysis in fact shows that the regions where \(|u|\) is small have lengthscale \(\varepsilon\).
\item[-] The quantity \(\left|\operatorname{curl} A-h_{\mathrm{ex}}\right|^{2}\) is smaller when \(\operatorname{curl} A=h \approx h_{\mathrm{ex}}\), that is, when the magnetic field penetrates the material so that the induced magnetic field equals the external magnetic field.
\end{itemize}

Minimizers and critical points of the Ginzburg-Landau functional without boundary constraints solve the associated set of Euler-Lagrange equations, called the Ginzburg-Landau equations :
\[
\text { (GL) }\left\{\begin{array}{cc}
-\nabla_{A}^{2} u=\frac{1}{\varepsilon^{2}} u\left(1-|u|^{2}\right) & \text { in } \Omega \\
-\nabla^{\perp} h=\left\langle i u, \nabla_{A} u\right\rangle & \text { in } \Omega
\end{array}\right.
\]
where \(\nabla_{A}:=\nabla-i A,\langle\cdot, \cdot\rangle\) denotes the scalar product in \(\mathbb{C}\) as identified with \(\mathbb{R}^{2}\), \(\nabla^{\perp}=\left(-\partial_{2}, \partial_{1}\right)\) and again \(h=\operatorname{curl} A\); with natural boundary conditions
\[
\left\{\begin{array}{cc}
\nabla_{A} u \cdot \nu=0 & \text { on } \partial \Omega \\
h=h_{\mathrm{ex}} & \text { on } \partial \Omega .
\end{array}\right.
\]

\subsection*{1.1.2 Reduction to a Coulomb interaction}

More details on the analysis of the Ginzburg-Landau model will be given in Chapter 7, which will be devoted to it, but for now let us try to explain the Coulombic flavor of the phenomenon.

In the regime with vortices (for \(H_{c_{1}} \leq h_{\mathrm{ex}} \ll H_{c_{2}}\) ), formal computations that will be better detailed in Chapter 7 show that in the asymptotic regime \(\varepsilon \rightarrow 0\), the functional \(G_{\varepsilon}(u, A)\) behaves as if it were :
\[
G_{\varepsilon}(u, A) \approx \frac{1}{2} \int_{\Omega}|\nabla h|^{2}+\left|h-h_{e x}\right|^{2}, \text { where } h=\operatorname{curl} A
\]
with what is known in the physics literature as the London equation :
\[
\begin{cases}-\Delta h+h \approx 2 \pi \sum d_{i} \delta_{a_{i}}^{(\varepsilon)} & \text { in } \Omega \\ h=h_{\mathrm{ex}} & \text { on } \partial \Omega\end{cases}
\]
where the \(a_{i}\) 's are the centers of the vortices of \(u\) and the coefficients \(d_{i} \in \mathbb{Z}\) their (topological) degrees. One should think of \(\delta_{a_{i}}^{(\varepsilon)}\) as being formally a Dirac mass at \(a_{i}\), smoothed out at the scale \(\varepsilon\), or some approximation of it. A large part of our analysis in [SS4, SS7] is devoted to giving rigorous statements and proofs of these heuristics.

Inserting the London equation (1.3) into the approximation (1.2) leads to the following electrostatic analogy:
\[
G_{\varepsilon}(u, A) \approx \frac{1}{2} \int_{\Omega \times \Omega} G_{\Omega}(x, y)\left(2 \pi \sum_{i} d_{i} \delta_{a_{i}}^{(\varepsilon)}-h_{\mathrm{ex}}\right)(x) d x\left(2 \pi \sum_{i} d_{i} \delta_{a_{i}}^{(\varepsilon)}-h_{\mathrm{ex}}\right)(y) d y
\]
where \(G_{\Omega}\) is a Green kernel (or more accurately, Yukawa or screened Green kernel), solution to
\[
\begin{cases}-\Delta G_{\Omega}+G_{\Omega}=\delta_{y} & \text { in } \Omega \\ G_{\Omega}=0 & \text { on } \partial \Omega .\end{cases}
\]
This kernel is logarithmic to leading order : we may write
\[
G_{\Omega}(x, y)=-\frac{1}{2 \pi} \log |x-y|+R_{\Omega}(x, y)
\]
where \(R_{\Omega}\) is a nonsingular function of \((x, y)\). Approximating \(G_{\Omega}\) by \(-\frac{1}{2 \pi} \log\) gives that the leading terms in (1.4) are
\[
G_{\varepsilon}(u, A) \approx-\pi \sum_{i, j} d_{i} d_{j} \log \left|a_{i}-a_{j}\right|
\]
which is a sum of pairwise logarithmic or Coulombic interactions, weighted by the degrees \(d_{i}\). Two such topological charges repel each other when they have the same sign, and attract each other if they have different signs. Rigorously, this is of course wrong, because we have replaced the smoothed out Diracs by true Dirac masses,
leading to infinite contributions when \(i=j\) in (1.7). One needs to analyze more carefully the effects of the smearing out, and to remove the infinite self-interaction of each "charge" at \(a_{i}\) in (1.7). One also needs to retain the interaction of these charges with the "background charge" \(-h_{\mathrm{ex}} d x\) appearing in (1.4). This is what leads to the analogy with the Coulomb gas that we will define and describe just below.

When looking for a model that retains these features : Coulombic interactions of points, combined with the confinement by a background charge, the simplest is to consider a discrete model with all charges equal to 1, and consider the Hamiltonian of a Coulomb gas with confining potential in dimension 2 :
\[
H_{n}\left(x_{1}, \ldots, x_{n}\right)=-\sum_{i \neq j} \log \left|x_{i}-x_{j}\right|+n \sum_{i=1}^{n} V\left(x_{i}\right),
\]
where \(x_{i} \in \mathbb{R}^{2}, V\) is the confining potential (smooth, growing faster than \(\log |x|\) at infinity), and the number of points \(n\) tends to infinity.

It turns out that this much simpler model (compared to \(G_{\varepsilon}\) ) does retain many of the essential features of the vortex interaction, and is also of independent interest for physics and mathematics, as we will see. The study of (1.8) and its higher-dimensional analogues will occupy the largest part of these notes. We will then see how to use the perspective and knowledge gained on this to analyze the Ginzburg-Landau model (again, this is the reverse of the literature chronology, since we first studied the Ginzburg-Landau model and then adapted our analysis to the Coulomb gas situation!).

\subsection*{1.2 The classical Coulomb gas}

\subsection*{1.2.1 The general setting}

The Hamiltonian given by (1.8) corresponds to the energy of a gas of charged particles in \(\mathbb{R}^{2}\) interacting via the Coulomb kernel in two dimension. To be more precise, \(-\log |x-y|\) is a multiple of the Coulomb kernel (or the fundamental solution of the Laplacian in the plane) in dimension 2. The counterpart in higher dimension corresponds to the \(d\)-dimensional Coulomb kernel, which is a multiple of \(|x|^{2-d}\) for \(d \geq 3\). The Hamiltonian of a classical Coulomb gas in any dimension \(d \geq 2\) is thus given by
\[
H_{n}\left(x_{1}, \ldots, x_{n}\right)=\sum_{i \neq j} g\left(x_{i}-x_{j}\right)+n \sum_{i=1}^{n} V\left(x_{i}\right)
\]
where
\[
g(x)=\left\{\begin{array}{cc}
-\log |x| & \text { for } d=2 \\
\frac{1}{|x|^{d-2}} & \text { for } d \geq 3 .
\end{array}\right.
\]

The statistical mechanics of a Coulomb gas, also called in physics a two-dimensional one-component plasma, is described by the corresponding Gibbs measure :
\[
d \mathbb{P}_{n, \beta}\left(x_{1}, \ldots, x_{n}\right):=\frac{1}{Z_{n, \beta}} e^{-\frac{\beta}{2} H_{n}\left(x_{1}, \ldots, x_{n}\right)} d x_{1} \ldots d x_{n}
\]
where \(\beta>0\) is the inverse temperature and \(Z_{n, \beta}\) is a normalization constant, the partition function, defined by
\[
Z_{n, \beta}=\int_{\left(\mathbb{R}^{d}\right)^{n}} e^{-\frac{\beta}{2} H_{n}\left(x_{1}, \ldots, x_{n}\right)} d x_{1} \ldots d x_{n}
\]
The probability measure \(\mathbb{P}_{n, \beta}\) gives the probability of finding the particles at \(\left(x_{1}, \ldots, x_{n}\right)\) at (inverse) temperature \(\beta\). The object of statistical mechanics is then to analyze possible transitions in the types of states that can be effectively observed (i.e. those that have probability 1 or almost 1), according to the value of the inverse temperature \(\beta\) (e.g. transitions from ordered to disordered states at critical temperatures, such as liquid to solid phases etc). For general reference, we refer to standard statistical mechanics textbooks such as [Huan], and with increasing order of specificity to the books HMD Fo .

This model is one of the most basic statistical mechanics models not confined to a lattice, and it is considered difficult because of the long-range nature of the electrostatic interaction. Moreover, it can play the role of a toy model of the structure of matter, even if it is a purely classical - and not quantum - model. Studies in this direction include SM, LieOx, AJ, JLM, PenSm.

The macroscopic distribution of the points as their number \(n\) goes to infinity is well understood and relatively simple to derive, this will be the object of Chapter 2. On the other hand, their microscopic distribution, more precisely the one seen at the scale \(n^{-1 / d}\), is less understood, and will be the main object of these lectures.

Let us now see some more specific motivations for studying the classical Coulomb gas, many of them being specific to dimension \(d=2\).

\subsection*{1.2.2 Two-dimensional Coulomb gas}

This is the setting that is the closest to the Ginzburg-Landau setting, as we discussed above. In this setting, the microscopic distribution of the points in the plane is expected in crystallize (most likely to the Abrikosov lattice triangular pattern) at low temperature. In fact there is some controversy in the physics literature as to whether there is a finite temperature phase transition for this crystallization which is numerically observed, cf. e.g. [BST Sti, AJ.

Vortices in superfluids and superconductors A first motivation for studying the two-dimensional Coulomb gas is the analysis of vortices in the Ginzburg-Landau model of superconductivity, but also more generally of vortex systems in classical fluids [CLMP], in quantum fluids such as in superfluids or Bose-Einstein condensates CPRY, and in fractional quantum Hall physics Gir, RSY1, RSY2.

All these systems share a lot of mathematics in common, and it is also of interest to understand their statistical physics (critical temperatures and phase transitions).

Fekete sets This motivation no longer comes from physics but rather from a very different area of mathematics: interpolation theory. Fekete points are defined to be points that maximize the quantity
\[
\prod_{1 \leq i<j \leq n}\left|x_{i}-x_{j}\right|,
\]
among all families of \(n\) points defined on a certain subset of \(\mathbb{R}^{d}\), or a manifold (or any metric space, replacing modulus by the distances). The Fekete points have the property of minimizing the error when interpolating a function by its value at points, see [SaTo] for reference, or SK] for more details on the motivation, and BrGr, Gra for surveys of recent results on the sphere. A whole literature is also devoted to understanding Fekete points on complex manifolds, possibly in higher dimension, see e.g. Ber, BBN, LevOrC and references therein.

Of course, in the setting of the Euclidean space, maximizing (1.12) is equivalent to minimizing the logarithmic interaction
\[
-\sum_{1 \leq i \neq j \leq n} \log \left|x_{i}-x_{j}\right|
\]
which takes us back to the setting of the two-dimensional Coulomb gas. Indeed, Fekete sets confined to a set \(K \subset \mathbb{R}^{d}\) correspond to minimizers of \(H_{n}\) with \(V\) taken to be 0 in \(K\) and \(+\infty\) in \(K^{c}\). Minimizers of (1.8) for general \(V\) 's are in fact called weighted Fekete sets, also defined as maximizers of
\[
\prod_{1 \leq i<j \leq n}\left|x_{i}-x_{j}\right| \prod_{i=1}^{n} e^{-\frac{n}{2} V\left(x_{i}\right)}
\]
where \(V\) is the weight. For definitions and the connection to logarithmic potential theory, see again [SaTo] and references therein. Weighted Fekete sets are also naturally related to the theory of weighted orthogonal polynomials (cf. the surveys Sim ,Ko or again SaTo ).

The correspondence can also be made via a mapping, e.g. the important question of finding the Fekete points on the (2-)sphere is equivalent, by stere-ographical projection, to studying the weighted Fekete sets on \(\mathbb{R}^{2}\) with weight \(V(x)=\frac{1}{2} \log \left(1+|x|^{2}\right)\), for details see [Ha] Bet.

Random matrix theory Random matrix theory (RMT) is a relatively old theory, pionereed by statisticians and physicists such as Wishart, Wigner and Dyson, and originally motivated by the understanding of the spectrum of heavy atoms, see [Me]. For more recent mathematical reference see AGZ, D, Fo]. An important model of random matrices is the so-called Ginibre ensemble [Gin] : the
law is that of an \(n \times n\) complex matrix whose coefficients are i.i.d. complex normal random variables. The main question asked by RMT is : what is the law of the spectrum of a large random matrix ? In the case of the Ginibre ensemble, the law is known exactly : upon rescaling the (complex) eigenvalues \(x_{1}, \ldots, x_{n}\) by a factor \(\frac{1}{\sqrt{n}}\), it is given by the following density
\[
d \mathbb{P}_{n}\left(x_{1}, \ldots, x_{n}\right)=\frac{1}{Z_{n}} e^{-H_{n}\left(x_{1}, \ldots, x_{n}\right)} d x_{1} \ldots d x_{n}
\]
with
\[
H_{n}\left(x_{1}, \ldots, x_{n}\right)=-\sum_{i \neq j} \log \left|x_{i}-x_{j}\right|+n \sum_{i=1}^{n}\left|x_{i}\right|^{2}
\]
and \(Z_{n}\) a normalization constant. We recognize in (1.14) the 2D Coulomb gas Hamiltonian with potential \(V(x)=|x|^{2}\), and the law \(d \mathbb{P}_{n}\) is the Gibbs measure (1.11) at inverse temperature \(\beta=2\). This analogy between random matrices and the statistical mechanics of Coulomb gases was first noticed by Wigner Wi and Dyson Dy, see Fo for more on this link. Writing the law in the form (1.13) immediately displays the phenomenon of repulsion of eigenvalues: eigenvalues in the complex plane interact like Coulomb particles, i.e. they do not "like" to be too close and repel each other logarithmically.

At this specific temperature \(\beta=2\), the law of the spectrum acquires a special algebraic feature : it becomes a determinantal process, part of a wider class of processes (see HKPV, Bor ) for which the correlation functions are explicitly given by certain determinants. This allows for many explicit algebraic computations. However, many relevant quantities that can be computed explicitly for \(\beta=2\) are not exactly known for the \(\beta \neq 2\) case, even in the case of the potential \(V(x)=|x|^{2}\). In this course, in contrast, we will work for any \(\beta\), and with a wide class of potentials.

\subsection*{1.2.3 The one-dimensional Coulomb gas and the log gas}

We have not mentioned yet the one-dimensional Coulomb gas, which corresponds to (1.9) with the Coulomb kernel (up to a constant) \(g(x)=|x|\). The reason is that we will not be interested in it, because it has already been well-understood Le1, Le2, Ku, BraLie, AlMu. It can be "solved" almost explicitly and crystallization at zero temperature is established.

We are interested however in another one-dimensional model (i.e. with points \(x_{i} \in \mathbb{R}\) ), where the two-dimensional logarithmic interaction \(g(x)=-\log |x|\) is used in (1.9). This is usually called a log gas, and its motivation also comes from Random Matrix Theory (see [Fo]): one-dimensional counterparts to the Ginibre ensemble are the Gaussian Unitary Ensemble (GUE) and the Gaussian Orthogonal Ensemble (GOE), which are symmetric analogues of it. The law of the GUE (resp. the GOE) is that of a \(n \times n\) matrix whose coefficients are complex (resp. real) normal random variables, independent up to a Hermitian (resp. symmetry) condition. Because of the Hermitian or symmetric nature of the matrix, its eigenvalues
lie on the real line (hence the one dimensionality of the model), but they still repel each other logarithmically: again, the law of the spectrum (the distribution of eigenvalues) can be given explicitly by the following density on \(\mathbb{R}\)
\[
d \mathbb{P}_{n}\left(x_{1}, \ldots, x_{n}\right)=\frac{1}{Z_{n}} e^{-\frac{\beta}{2} H_{n}\left(x_{1}, \ldots, x_{n}\right)} d x_{1} \ldots d x_{n}
\]
where \(H_{n}\) is still defined as
\[
H_{n}\left(x_{1}, \ldots, x_{n}\right)=-\sum_{i \neq j} \log \left|x_{i}-x_{j}\right|+n \sum_{i=1}^{n}\left|x_{i}\right|^{2}, \quad x_{i} \in \mathbb{R}
\]
with \(\beta=1\) for the GOE and \(\beta=2\) for GUE. This is thus a particular case of a log gas, at specific temperature \(\beta=1\) or 2 and with quadratic potential, and the phenomenon of repulsion of eigenlevels is visible in the same way as for the Ginibre ensemble. Again, in these cases of the GOE and GUE, a lot about (1.15) can be understood and computed explicitly thanks to the underlying random matrix structure and its determinantal nature. In fact the global and local statistics of eigenvalues are completely understood.

Considering the coincidence between a statistical mechanics model and the law of the spectrum of a random matrix model for several values of the inverse temperature, it is also natural to ask whether such a correspondence exists for any value of \(\beta\). The answer is yes for \(\beta=4\), it corresponds to the Gaussian Symplectic Ensemble (GSE) of Hermitian matrices with quaternionic coefficients, and for any \(\beta\) a somehow complicated model of tridiagonal matrices can be associated to the Gibbs measure of the one-dimensional log gas at inverse temperature \(\beta\), see [DE]. This and other methods allow again to compute a lot explicitly, and to derive that the microscopic laws of the eigenvalues are those of a so called sine- \(\beta\) process [VV].

Generally speaking, much is known for log gases in one dimension, for any value of \(\beta\) and a wide class of potentials \(V\). In particular, a lot of attention has been devoted to proving that many of the features of the system at the microscopic scale are universal, i.e. independent on the particular choice of \(V\). For recent results, see BEY1, BEY2, Shch1, Shch2, Shch3, BoGui, BG2, BFG . In contrast, the analogue is true in dimension 2 only for \(\beta=2\) Gin, BSi, AHM. Thus the topic of log/Coulomb gases does not seem reducible to just a subset of Random Matrix Theory. This is of course even more true in dimension 3 and higher, which we will also treat, and where we leave the realm of RMT.

\section*{2 The leading order behavior of the Coulomb gas}

In this chapter, we study the leading order or "mean field" behavior of the Coulomb gas Hamiltonian. The results are quite standard and borrowed or adapted from the literature. However, we try to give here a self-contained and general treatment, since results in the literature are a bit scattered between the potential theory literature, the probability and statistical mechanics literature and the PDE literature, and not all situations seem to be systematically covered.

Let us recall the setting : for \(\left(x_{1}, \ldots, x_{n}\right)\) in \(\left(\mathbb{R}^{d}\right)^{n}\), we define the Hamiltonian
\[
H_{n}\left(x_{1}, \ldots, x_{n}\right)=\sum_{i \neq j} g\left(x_{i}-x_{j}\right)+n \sum_{i=1}^{n} V\left(x_{i}\right)
\]
where \(g\) is a multiple of the Coulomb kernel in dimension \(d \geq 2\) (the fundamental solution of the Laplacian) and is - log in dimension 1 (this choice is made to treat the case of log gases mentioned in the previous chapter):
\[
g(x)=\left\{\begin{array}{cc}
-\log |x| & \text { for } d=1,2 \\
\frac{1}{|x|^{d-2}} & \text { for } d \geq 3
\end{array}\right.
\]
The results we present here are in fact valid for a much more general class of radial interaction kernels, as an inspection of the proof shows.

We need to keep track of the proportionality factor between \(g\) and the true Coulomb kernel, and note that, for \(d \geq 2\), we have
\[
-\Delta g=c_{d} \delta_{0}
\]
where \(\delta_{0}\) is the Dirac mass at \(0 \in \mathbb{R}^{d}\), and where the constant \(c_{d}\) is given by :
\[
c_{2}=2 \pi \text { and } c_{d}=(d-2)\left|\mathbb{S}^{d-1}\right| \text { for } d \geq 3,
\]
see e.g. LiLo, Chap. 6]. In dimension \(d=1\), instead of (2.3), \(g\) solves the non-local equation
\[
-\Delta^{1 / 2} g=c_{1} \delta_{0} \quad c_{1}=\pi,
\]
where \(\Delta^{s}\) is the fractional Laplacian (in this situation one can check that \(\Delta^{1 / 2}\) coincides with the Dirichlet-to-Neumann operator in the upper half-plane, see e.g. [CaffSi]). We will sometimes abuse notation by considering also \(g\) as a function on \(\mathbb{R}\), by writing \(g(r)= \begin{cases}-\log r & \text { for } d=1,2 \\ r^{2-d} & \text { for } d \geq 3 .\end{cases}\)

The function \(V\) is called the (confining) potential, precise assumptions on \(V\) will be made later. The Hamiltonian \(H_{n}\) may be physically interpreted as follows : it is
the sum of an interaction term \(\sum_{i \neq j} g\left(x_{i}-x_{j}\right)\) and a confining term \(n \sum_{i=1}^{n} V\left(x_{i}\right)\). The first term describes the pairwise interaction of charged particles of same sign, interacting via (a multiple of) the Coulomb potential in dimension \(d\). Since all the charges have the same sign, their natural behavior is to repel each other, and potentially escape to infinity. The potential \(V\), however, is there to confine the particles to a compact set of \(\mathbb{R}^{d}\). Note that the sum of pairwise interactions is expected to scale like the number of pairs of points, i.e. \(n^{2}\), while the sum of the potential terms is expected to scale like \(n\) times the number of points, i.e. \(n^{2}\) again. The factor \(n\) in front of \(V\) in (2.1) is there precisely so that this happens, in such a way that the opposing effects of the repulsion and of the confinement balance each other. This is called the "mean-field scaling". It is the scaling in which the force acting on each particle is given in terms of the average field generated by the other particles. For general reference on mean-field theory, see statistical mechanics textbooks such as [Huan].

The beginning of this chapter is devoted to the analysis of \(H_{n}\) only, via \(\Gamma\) -convergence, leading to the mean-field description of its minimizers. Later, in Section 2.6 we apply these results to the statistical mechanics model associated to the Hamiltonian \(H_{n}\), i.e. to characterizing the states with nonzero temperature.

\section*{\(2.1 \Gamma\)-convergence : general definition}

The result we want to show about the leading order behavior of \(H_{n}\) can be formalized in terms of the notion of \(\Gamma\)-convergence, in the sense of De Giorgi (see Braides1, Braides2 for an introduction, or DalM for an advanced reference). It is a notion of convergence for functions (or functionals) which ensures that minimizers tend to minimizers. This notion is popular in the community of calculus of variations and very much used in the analysis of sharp-interface and fracture models, dimension reduction for variational problems, homogeneization... (see again Braides1] for a review) and even more recently in the study of some evolution problems [Braides3]. Using this formalism here is convenient but not essential.

Let us first give the basic definitions.
Definition 2.1 ( \(\Gamma\)-convergence). We say that a sequence \(\left\{F_{n}\right\}_{n}\) of functions on a metric space \(X \Gamma\)-converges to a function \(F: X \rightarrow(-\infty,+\infty]\) if the following two inequalities hold :
\begin{itemize}
\item[1.] ( \(\Gamma\)-lim inf) If \(x_{n} \rightarrow x\) in \(X\), then \(\liminf _{n \rightarrow+\infty} F_{n}\left(x_{n}\right) \geq F(x)\).
\item[2.] ( \(\Gamma\)-lim sup) For all \(x\) in \(X\), there is a sequence \(\left\{x_{n}\right\}_{n}\) in \(X\) such that \(x_{n} \rightarrow\) \(x\) and \(\limsup _{n \rightarrow+\infty} F_{n}\left(x_{n}\right) \leq F(x)\). Such a sequence is called a recovery sequence.
\end{itemize}

The second inequality is essentially saying that the first one is sharp, since
it implies that there is a particular sequence \(x_{n} \rightarrow x\) for which the equality \(\lim _{n \rightarrow+\infty} F_{n}\left(x_{n}\right)=F(x)\) holds.

Remark 2.2. In practice a compactness assumption is generally needed and sometimes added in the definition, requiring that if \(\left\{F_{n}\left(x_{n}\right)\right\}_{n}\) is bounded, then \(\left\{x_{n}\right\}_{n}\) has a convergent subsequence. A similar compactness requirement also appears in the definition of a good rate function in large deviations theory (see Definition 2.24 below).

Remark 2.3. The first inequality is usually proven by functional analysis methods, without making any "ansatz" on the precise form of \(x_{n}\), whereas the second one is usually obtained by an explicit construction, during which one constructs "by hand" the recovery sequence such that that \(F_{n}\left(x_{n}\right)\) has asymptotically less energy than \(F(x)\). Note also that by a diagonal argument, one may often reduce to constructing a recovery sequence for a dense subset of \(x\) 's.

Remark 2.4. A \(\Gamma\)-limit is always lower semi-continuous (l.s.c.) as can be checked. (In particular, a function which is not l.s.c. is a bad candidate for being a \(\Gamma\)-limit.) Thus, a functional is not always its own \(\Gamma\)-limit : in general \(\Gamma-\lim F=\bar{F}\) where \(\bar{F}\) is the l.s.c. envelope of \(F\).

Remark 2.5. The notion of \(\Gamma\)-convergence can be generalized to the situation where \(F_{n}\) and \(F\) are not defined on the same space. One may instead refer to a sense of convergence of \(x_{n}\) to \(x\) which is defined via the convergence of any specific function of \(x_{n}\) to \(x\), which may be a nonlinear function of \(x_{n}\), cf. SS3, JSt for instances of this.

We now state the most important property of \(\Gamma\)-convergence : \(\Gamma\)-convergence sends minimizers to minimizers.

Proposition 2.6 (Minimizers converge to minimizers under \(\Gamma\)-convergence). Assume \(F_{n} \Gamma\)-converges to \(F\) in the sense of Definition 2.1. If for every \(n, x_{n}\) minimizes \(F_{n}\), and if the sequence \(\left\{x_{n}\right\}_{n}\) converges to some \(x\) in \(X\), then \(x\) minimizes \(F\), and moreover, \(\lim _{n \rightarrow+\infty} \min _{X} F_{n}=\min _{X} F\).

Proof. Let \(y \in X\). By the \(\Gamma\)-lim sup inequality, there is a recovery sequence \(\left\{y_{n}\right\}_{n}\) converging to \(y\) such that \(F(y) \geq \limsup _{n \rightarrow+\infty} F_{n}\left(y_{n}\right)\). By minimality of \(x_{n}\), we have \(F_{n}\left(y_{n}\right) \geq F_{n}\left(x_{n}\right)\) for all \(n\) and by the \(\Gamma\)-liminf inequality it follows that \(\liminf _{n \rightarrow+\infty} F_{n}\left(x_{n}\right) \geq F(x)\), hence \(F(y) \geq F(x)\). Since this is true for every \(y\) in \(X\), it proves that \(x\) is a minimizer of \(F\). The relation \(\lim _{n \rightarrow+\infty} \min F_{n}=\min F\) follows from the previous chain of inequalities applied with \(y=x\). \(\square\)

Remark 2.7. An additional compactness assumption as in Remark 2.2 ensures that if \(\left\{\min F_{n}\right\}_{n}\) is bounded then a sequence \(\left\{x_{n}\right\}_{n}\) of minimizers has a limit, up to extraction. That limit must then be a minimizer of \(F\). If moreover it happens that \(F\) has a unique minimizer, then the whole sequence \(\left\{x_{n}\right\}_{n}\) must converge to it.

\section*{\(2.2 \Gamma\)-convergence of the Coulomb gas Hamiltonian}

The example of \(\Gamma\)-convergence of interest for us here is that of the sequence of functions \(\left\{\frac{1}{n^{2}} H_{n}\right\}_{n}\) defined as in (2.1). The space \(\mathcal{P}\left(\mathbb{R}^{d}\right)\) of Borel probability measures on \(\mathbb{R}^{d}\) endowed with the topology of weak convergence (i.e. that of the dual of bounded continuous functions in \(\mathbb{R}^{d}\) ), which is metrizable, will play the role of the metric space \(X\) above. We may view \(H_{n}\) as being defined on \(\mathcal{P}\left(\mathbb{R}^{d}\right)\) through the map
\[
\left\{\begin{array}{ccc}
\left(\mathbb{R}^{d}\right)^{n} & \longrightarrow & \mathcal{P}\left(\mathbb{R}^{d}\right) \\
\left(x_{1}, \ldots, x_{n}\right) & \mapsto & \frac{1}{n} \sum_{i=1}^{n} \delta_{x_{i}}
\end{array}\right.
\]
which associates to any configuration of \(n\) points the probability measure \(\frac{1}{n} \sum_{i=1}^{n} \delta_{x_{i}}\), also called the empirical measure, or spectral measure in the context of random matrices. More precisely, for any \(\mu\) in \(\mathcal{P}\left(\mathbb{R}^{d}\right)\), we let \(H_{n}(\mu)\) be :
\[
H_{n}(\mu)=\left\{\begin{array}{cl}
H_{n}\left(x_{1}, \ldots, x_{n}\right) & \text { if } \mu \text { is of the form } \frac{1}{n} \sum_{i=1}^{n} \delta_{x_{i}} \\
+\infty & \text { otherwise } .
\end{array}\right.
\]
The first main result that we prove here is that the sequence \(\left\{\frac{1}{n^{2}} H_{n}\right\}_{n}\), has an explicit \(\Gamma\)-limit. It should not be surprising that we first need to divide by \(n^{2}\) in order to get a limit, since we have seen that all the terms in \(H_{n}\) are expected to be proportional to \(n^{2}\).

Proposition 2.8 ( \(\Gamma\)-convergence of \(\frac{1}{n^{2}} H_{n}\) ). Assume \(V\) is continuous and bounded below. The sequence \(\left\{\frac{1}{n^{2}} H_{n}\right\}_{n}\) of functions (defined on \(\mathcal{P}\left(\mathbb{R}^{d}\right)\) as above) \(\Gamma\)-converges as \(n \rightarrow+\infty\), with respect to the weak convergence of probability measures, to the function \(I: \mathcal{P}\left(\mathbb{R}^{d}\right) \rightarrow(-\infty,+\infty]\) defined by :
\[
I(\mu):=\iint_{\mathbb{R}^{d} \times \mathbb{R}^{d}} g(x-y) d \mu(x) d \mu(y)+\int_{\mathbb{R}^{d}} V(x) d \mu(x) .
\]

Note that \(I(\mu)\) is simply a continuous version of the discrete Hamiltonian \(H_{n}\) defined over all \(\mathcal{P}\left(\mathbb{R}^{d}\right)\), which may also take the value \(+\infty\). From the point of view of statistical mechanics, \(I\) is the "mean-field" limit energy of \(H_{n}\), while we will see below in Section 2.6 that from the point of view of probability, \(I\) also plays the role of a rate function.

In the next sections, we focus on the analysis of \(I\) and its minimization. This analysis will provide ingredients for the proof of Proposition 2.8, which is postponed to Section 2.4.

\subsection*{2.3 Minimizing the mean-field energy via potential theory}

In this section, we focus on the study of \(I\) defined in (2.7), and the associated minimization problem of finding
\[
\min _{\mu \in \mathcal{P}\left(\mathbb{R}^{d}\right)} \iint_{\mathbb{R}^{d} \times \mathbb{R}^{d}} g(x-y) d \mu(x) d \mu(y)+\int_{\mathbb{R}^{d}} V(x) d \mu(x)
\]

This turns out to be a classical electrostatic problem, that of finding the equilibrium distribution of charges in a capacitor with an external potential, also called the "capacitance problem," historically studied by Gauss, and rigorously solved by Frostman Fro . It thus is a fundamental question in potential theory, which itself grew out of the study of the electrostatic or gravitational potential. One may see e.g. AdHed, Doob, SaTo and references therein. The case of \(d=2\) and \(g(x)=-\log |x|\) is precisely treated in [SaTo, Chap. 1]. Higher dimensional and more general singular interaction potentials are treated in [CGZ]. The general case is not more difficult.

We start with
Lemma 2.9. The functional \(I\) is strictly convex on \(\mathcal{P}\left(\mathbb{R}^{d}\right)\).
Proof. Since \(\mu \mapsto \int V d \mu\) is linear, it suffices to notice that the quadratic function \(f \mapsto \iint g(x-y) d f(x) d f(y)\), defined over all (signed) Radon measures, is positive. This is true in dimension \(\geq 3\) (cf. [LiLo, Theorem 9.8]), or when \(g=-\log\) in dimension 2 (for a proof cf. [RSY2, Lemma 3.2], which itself relies on SaTo, Chap. 1, Lemma 1.8].) \(\square\)

Note that less restrictive assumptions, such as \(g>0\) or \(\hat{g}>0\), where \(\hat{g}\) stands for the Fourier transform, would also suffice.

As a consequence, there is a unique (if any) minimizer to (2.8). In potential theory it is called the equilibrium measure or the Frostman equilibrium measure, or sometimes the extremal measure.

The question of the existence of a minimizer is a bit more delicate. In order to show it, we start by making the following assumptions on the potential \(V\) :
(A1) \(V\) is l.s.c. and bounded below.
(A2) (growth assumption)
\[
\lim _{|x| \rightarrow+\infty}\left(\frac{V(x)}{2}+g(x)\right)=+\infty
\]
The first condition is there to ensure the lower semi-continuity of \(I\) and that \(\inf I>-\infty\), the second is made to ensure that \(I\) is coercive. Of course, in the Coulomb case with \(d \geq 3\), condition (A2) is equivalent to the condition that \(V\) tends to \(+\infty\) at infinity.

Lemma 2.10. Assume (A1) and (A2) are satisfied, and let \(\left\{\mu_{n}\right\}_{n}\) be a sequence in \(\mathcal{P}\left(\mathbb{R}^{d}\right)\) such that \(\left\{I\left(\mu_{n}\right)\right\}_{n}\) is bounded. Then, up to extraction of a subsequence \(\mu_{n}\) converges to some \(\mu \in \mathcal{P}\left(\mathbb{R}^{d}\right)\) in the weak sense of probabilities, and
\[
\liminf _{n \rightarrow \infty} I\left(\mu_{n}\right) \geq I(\mu) .
\]
Proof. Assume that \(I\left(\mu_{n}\right) \leq C_{1}\) for each \(n\). Given any constant \(C_{2}>0\) there exists a compact set \(K \subset \mathbb{R}^{d}\) such that
\[
\min _{(K \times K)^{c}}\left[g(x-y)+\frac{V}{2}(x)+\frac{V}{2}(y)\right]>C_{2} .
\]
Indeed, it suffices to show that \(g(x-y)+\frac{V}{2}(x)+\frac{V}{2}(y) \rightarrow+\infty\) as \(x \rightarrow \infty\) or \(y \rightarrow \infty\). To check this, one may separate the cases \(d=1,2\) and \(d \geq 3\). In the latter case, the Coulomb kernel \(g\) is positive and \(V\) is bounded below, so that \(g(x-y)+\frac{V}{2}(x)+\frac{V}{2}(y)\), which is greater than \(\frac{V}{2}(x)+\frac{V}{2}(y)\), can be made arbitrarily large if \(x\) or \(y\) gets large by assumption (A2). When \(d=1,2\), since \(g(x-y)=-\log |x-y| \geq-\log 2-\log \max (|x|,|y|)\), we also have from assumptions (A1) and (A2) that \(\frac{1}{2}(V(x)+V(y))+g(x-y)\) is arbitrarily large if \(|x|\) or \(|y|\) is large enough.

In addition, by (A1), (A2), we have in all cases that \(g(x-y)+\frac{1}{2} V(x)+\frac{1}{2} V(y)\) is bounded below on \(\mathbb{R}^{d} \times \mathbb{R}^{d}\) by a constant, say \(-C_{3}\), with \(C_{3}>0\). Rewriting then \(I\) as
\[
I(\mu)=\iint_{\mathbb{R}^{d}}\left[g(x-y)+\frac{V}{2}(x)+\frac{V}{2}(y)\right] d \mu(x) d \mu(y),
\]
the relation (2.9) and our assumption on \(\mu_{n}\) imply that
\[
C_{1} \geq I\left(\mu_{n}\right) \geq-C_{3}+C_{2}\left(\mu_{n} \otimes \mu_{n}\right)\left((K \times K)^{c}\right) \geq-C_{3}+C_{2} \mu_{n}\left(K^{c}\right) .
\]
Since \(C_{2}\) can be made arbitrarily large, \(\mu_{n}\left(K^{c}\right)\) can be made arbitrarily small, which means precisely that \(\left\{\mu_{n}\right\}_{n}\) is a tight sequence of probability measures. By Prokhorov's theorem, it thus has a convergent subsequence (still denoted \(\left\{\mu_{n}\right\}_{n}\) ), which converges to some probability \(\mu\). For any \(n\) and any \(M>0\), we may then write
\[
\iint g(x-y) d \mu_{n}(x) d \mu_{n}(y) \geq \iint(g(x-y) \wedge M) d \mu_{n}(x) d \mu_{n}(y)
\]
where \(\wedge\) denotes the minimum of two numbers. For each given \(M\), the integrand in the right-hand side is continuous, and thus the weak convergence of \(\mu_{n}\) to \(\mu\), which implies the weak convergence of \(\mu_{n} \otimes \mu_{n}\) to \(\mu \otimes \mu\), yields
\[
\liminf _{n \rightarrow+\infty} \iint g(x-y) d \mu_{n}(x) d \mu_{n}(y) \geq \iint(g(x-y) \wedge M) d \mu(x) d \mu(y) .
\]
A monotone convergence theorem argument allows one to let \(M \rightarrow+\infty\), and using assumption (A1) for the weak l.s.c of the potential part of the functional, we conclude that
\[
\liminf _{n \rightarrow+\infty} I\left(\mu_{n}\right) \geq I(\mu) .
\] \(\square\)

We have seen above that \(\inf I>-\infty\) (indeed the integrand in \(I\) is bounded below thanks to assumption (A1)). The next question is to see whether \(\inf I<\) \(+\infty\), i.e. that there exist probabilities with finite \(I\) 's. This is directly related to the notion of (electrostatic, Bessel, or logarithmic) capacity, whose definition we now give. One may find it [SaTo, EvGar, AdHed or [LiLo, Sec. 11.15], the formulations differ a bit but are essentially equivalent. It is usually not formulated this way in dimension 1 but it can be extended to that case with our choice of \(g=-\log\) without trouble.

Definition 2.11 (Capacity of a set). We define the capacity of a compact set \(K \subset \mathbb{R}^{d}\) by
\[
\operatorname{cap}(K):=\Phi\left(\inf _{\mu \in \mathcal{P}(K)} \iint_{\mathbb{R}^{d}} g(x-y) d \mu(x) d \mu(y)\right),
\]
with \(\Phi(t)=e^{-t}\) if \(d=1,2\) and \(\Phi(t)=t^{-1}\) if \(d \geq 3\), and where \(\mathcal{P}(K)\) denotes the set of probability measures supported in \(K\). Here the inf can be \(+\infty\) if there exists no probability measure \(\mu \in \mathcal{P}(K)\) such that \(\iint_{\mathbb{R}^{d}} g(x-y) d \mu(x) d \mu(y)<+\infty\). For a general set \(E\), we define \(\operatorname{cap}(E)\) as the supremum of \(\operatorname{cap}(K)\) over the compact sets \(K\) included in \(E\). It is easy to check that capacity is increasing with respect to the inclusion of sets.

A basic fact is that a set of zero capacity also has zero Lebesgue measure (see the references above).

Lemma 2.12. If \(\operatorname{cap}(E)=0\), then \(|E|=0\).
In fact \(\operatorname{cap}(E)=0\) is stronger than \(|E|=0\), it implies for example that the perimeter of \(E\) is also 0 . A property is said to hold "quasi-everywhere" (q.e.) if it holds everywhere except on a set of capacity zero. By the preceding lemma a property that holds q.e. also holds Lebesgue-almost everywhere (a.e.), whereas the converse is, in general, not true.

For the sake of generality, it is interesting to consider potential \(V\) 's which can take the value \(+\infty\) (this is the same as imposing the constraint that the probability measures only charge a specific set, the set where \(V\) is finite). We then need to place a third assumption
(A3) \(\left\{x \in \mathbb{R}^{d} \mid V(x)<+\infty\right\}\) has positive capacity.
Lemma 2.13. Under assumptions (A1)-(A3), we have \(\inf I<+\infty\).
Proof. Let us define for any \(\varepsilon>0\) the set \(\Sigma_{\varepsilon}=\left\{x \left\lvert\, V(x) \leq \frac{1}{\varepsilon}\right.\right\}\). Since \(V\) is l.s.c the sets \(\Sigma_{\varepsilon}\) are closed, and it is easy to see that assumption (A2) implies that they are also bounded, since \(V(x)\) goes to \(+\infty\) when \(|x| \rightarrow+\infty\).

The capacity of \(\Sigma_{0}=\left\{x \in \mathbb{R}^{d} \mid V(x)<+\infty\right\}\) is positive by assumption. It is easily seen that the sets \(\left\{\Sigma_{\varepsilon}\right\}_{\varepsilon>0}\) form a decreasing family of compact sets with \(\bigcup_{\varepsilon>0} \Sigma_{\varepsilon}=\Sigma_{0}\), and by definition (see Definition 2.11 or the references given above)
the capacity of \(\Sigma_{0}\) is the supremum of capacities of compact sets included in \(\Sigma_{0}\). Hence we have that \(\operatorname{cap}\left(\Sigma_{\varepsilon}\right)\) is positive for \(\varepsilon\) small enough. Then by definition there exists a probability measure \(\mu_{\varepsilon}\) supported in \(\Sigma_{\varepsilon}\) such that
\[
\iint g(x-y) d \mu_{\varepsilon}(x) d \mu_{\varepsilon}(y)<+\infty .
\]
Of course, we also have \(\int V d \mu_{\varepsilon}<+\infty\) by definition of \(\Sigma_{\varepsilon}\). Hence \(I\left(\mu_{\varepsilon}\right)<+\infty\), in particular \(\inf I<+\infty\). \(\square\)

We may now give the main existence result, together with the characterization of the minimizer.

Theorem 2.1 (Frostman Fro , existence and characterization of the equilibrium measure). Under the assumptions (A1)-(A2)-(A3), the minimum of \(I\) over \(\mathcal{P}\left(\mathbb{R}^{d}\right)\) exists, is finite and is achieved by a unique \(\mu_{0}\), which has a compact support of positive capacity. In addition \(\mu_{0}\) is uniquely characterized by the fact that
\[
\left\{\begin{aligned}
h^{\mu_{0}}+\frac{V}{2} & \geq c \quad \text { q.e. in } \mathbb{R}^{d} \\
h^{\mu_{0}}+\frac{V}{2} & =c \quad \text { q.e. in the support of } \mu_{0}
\end{aligned}\right.
\]
where
\[
h^{\mu_{0}}(x):=\int_{\mathbb{R}^{d}} g(x-y) d \mu_{0}(y)
\]
is the electrostatic potential generated by \(\mu_{0}\); and then the constant \(c\) must be
\[
c=I\left(\mu_{0}\right)-\frac{1}{2} \int_{\mathbb{R}^{d}} V(x) d \mu_{0}(x)
\]

Remark 2.14. Note that by (2.3), in dimension \(d \geq 2\), the function \(h^{\mu_{0}}\) solves :
\[
-\Delta h^{\mu_{0}}=c_{d} \mu_{0} .
\]

Example 2.15 (Capacity of a compact set). Let \(K\) be a compact set of positive capacity, and let \(V=0\) in \(K\) and \(V=+\infty\) in \(K^{c}\). In that case the minimization of \(I\) is the same as the computation of the capacity of \(K\) as in (2.13). The support of the equilibrium measure \(\mu_{0}\) is contained in \(K\), and the associated Euler-Lagrange equation (2.15) states that the electrostatic potential (if in dimension \(d \geq 2\) ) \(h^{\mu_{0}}\) is constant q.e. on the support of \(\mu_{0}\) (a well-known result in physics). If \(K\) is sufficiently regular, one can apply the Laplacian on both sides of this equality, and in view of Remark 2.14, find that \(\mu_{0}=0\) q.e. in \(K\), which indicates that \(\mu_{0}\) is supported on \(\partial K\).

Example 2.16 ( \(C^{1,1}\) potentials and RMT examples). In general, the relations (2.15) say that the total potential \(h^{\mu_{0}}+\frac{V}{2}\) is constant on the support of the charges. Moreover, in dimension \(d \geq 2\), applying the Laplacian on both sides of (2.15) and using again Remark 2.14 gives that, on the interior of the support of the equilibrium measure, if \(V \in C^{1,1}\),
\[
c_{d} \mu_{0}=\frac{\Delta V}{2}
\]
(where \(c_{d}\) is the constant defined in (2.4)), i.e. the density of the measure on the interior of its support is given by \(\frac{\Delta V}{2 c_{d}}\). This will be proven in Proposition 2.22. For example if \(V\) is quadratic, then the measure \(\mu_{0}=\frac{\Delta V}{2 c_{d}}\) is constant on the interior of its support. This corresponds to the important examples of the Hamiltonians that arise in random matrix theory, more precisely :
\begin{itemize}
\item[-] in dimension \(d=2\), for \(V(x)=|x|^{2}\), one may check that \(\mu_{0}=\frac{1}{\pi} \mathbf{1}_{B_{1}}\) where 1 denotes a characteristic function and \(B_{1}\) is the unit ball, i.e. the equilibrium measure is the normalized Lebesgue measure on the unit disk (by uniqueness, \(\mu_{0}\) should be radially symmetric, and the combination of (2.18) with the constraint of being a probability measure imposes the support to be \(B_{1}\) ). This is known as the circle law for the Ginibre ensemble in the context of Random Matrix Theory (RMT). Its derivation (which we will see in Section 2.6 below) is attributed to Ginibre, Mehta, an unpublished paper of Silverstein and Girko Gi.
\item[-] in dimension \(d \geq 3\), the same holds, i.e. for \(V(x)=|x|^{2}\) we have \(\mu_{0}=\) \(\frac{d}{c_{d}} \mathbf{1}_{B_{(d-2)^{1 / d}}}\) by the same reasoning.
\item[-] in dimension \(d=1\), with \(g=-\log |\cdot|\) and \(V(x)=x^{2}\), the equilibrium measure is \(\mu_{0}(x)=\frac{1}{2 \pi} \sqrt{4-x^{2}} \mathbf{1}_{|x| \leq 2}\), which corresponds in the context of RMT (GUE and GOE ensembles) to Wigner's semi-circle law, cf. [Wi, Me].
\end{itemize}

We now turn to the proof of Theorem 2.1, adapted from [SaTo, Chap. 1].

Proof. The existence of a minimizer \(\mu_{0}\) follows directly from Lemmas 2.10 and 2.13, its uniqueness from Lemma 2.9. It remains to show that \(\mu_{0}\) has compact support of finite capacity and that (2.15) holds.

Step 1. We prove that \(\mu_{0}\) has compact support. Using (2.9), we may find a compact set \(K\) such that \(g(x-y)+\frac{V}{2}(x)+\frac{V}{2}(y) \geq I\left(\mu_{0}\right)+1\) outside of \(K \times K\).

Assume that \(\mu_{0}\) has mass outside \(K\), i.e. assume \(\mu_{0}(K)<1\), and define the new probability measure
\[
\tilde{\mu}:=\frac{\left(\mu_{0}\right)_{\mid K}}{\mu_{0}(K)} .
\]
We want to show that \(\tilde{\mu}\) has less or equal energy \(I(\tilde{\mu})\) than \(\mu_{0}\), in order to get a
contradiction. One may compute \(I\left(\mu_{0}\right)\) in the following way :
\[
\begin{aligned}
I\left(\mu_{0}\right)= & \iint_{K \times K}\left[g(x-y)+\frac{V}{2}(x)+\frac{V}{2}(y)\right] d \mu_{0}(x) d \mu_{0}(y) \\
& +\iint_{(K \times K)^{c}}\left[g(x-y)+\frac{V}{2}(x)+\frac{V}{2}(y)\right] d \mu_{0}(x) d \mu_{0}(y) \\
\geq & \mu_{0}(K)^{2} I(\tilde{\mu})+\left(1-\mu_{0}(K)^{2}\right) \min _{(K \times K)^{c}}\left[g(x-y)+\frac{V}{2}(x)+\frac{V}{2}(y)\right] .
\end{aligned}
\]
By choice of \(K\), and since we assumed \(\mu_{0}(K)<1\), this implies that
\[
I\left(\mu_{0}\right) \geq \mu_{0}(K)^{2} I(\tilde{\mu})+\left(1-\mu_{0}(K)^{2}\right)\left(I\left(\mu_{0}\right)+1\right)
\]
and thus
\[
I(\tilde{\mu}) \leq I\left(\mu_{0}\right)+\frac{\mu_{0}(K)^{2}-1}{\mu_{0}(K)^{2}}<I\left(\mu_{0}\right),
\]
a contradiction with the minimality of \(\mu_{0}\). We thus conclude that \(\mu_{0}\) has compact support. The fact that the support of \(\mu_{0}\) has positive capacity is an immediate consequence of the fact that \(I\left(\mu_{0}\right)<\infty\) and the definition of capacity.
Step 2. We turn to the proof of the Euler-Lagrange equations (2.15). For this, we use the "method of variations" which consists in continuously deforming \(\mu_{0}\) into other admissible probability measures.
Let \(\nu\) in \(\mathcal{P}\left(\mathbb{R}^{d}\right)\) such that \(I(\nu)<+\infty\), and consider the probability measure \((1-t) \mu_{0}+t \nu\) for all \(t\) in \([0,1]\). Since \(\mu_{0}\) minimizes \(I\), we have
\[
I\left((1-t) \mu_{0}+t \nu\right) \geq I\left(\mu_{0}\right), \text { for all } t \in[0,1] .
\]
By letting \(t \rightarrow 0^{+}\)and keeping only the first order terms in \(t\), one obtains the "functional derivative" of \(I\) at \(\mu_{0}\). More precisely, writing
\[
\iint g(x-y) d\left((1-t) \mu_{0}+t \nu\right)(x) d\left((1-t) \mu_{0}+t \nu\right)(y)+\int V(x) d\left((1-t) \mu_{0}+t \nu\right)(x) \geq I\left(\mu_{0}\right)
\]
one easily gets that
\[
\begin{array}{r}
I\left(\mu_{0}\right)+t\left[\iint g(x-y) d\left(\nu-\mu_{0}\right)(x) d \mu_{0}(y)+\iint g(x-y) d\left(\nu-\mu_{0}\right)(y) d \mu_{0}(x)\right. \\
\left.+\int V(x) d\left(\nu-\mu_{0}\right)(x)\right]+O\left(t^{2}\right) \geq I\left(\mu_{0}\right)
\end{array}
\]
Here, we may cancel the identical order 0 terms \(I\left(\mu_{0}\right)\) on both sides, and note that in view of (2.16) the expression between brackets can be rewritten as \(2 \int h^{\mu_{0}}(x) d(\nu-\) \(\left.\mu_{0}\right)(x)+\int V(x) d\left(\nu-\mu_{0}\right)(x)\). Next, dividing the inequality by \(t>0\), and letting \(t \rightarrow 0^{+}\), it appears that for all \(\nu\) in \(\mathcal{P}\left(\mathbb{R}^{d}\right)\) such that \(I(\nu)<+\infty\), the following inequality holds :
\[
2 \int h^{\mu_{0}}(x) d\left(\nu-\mu_{0}\right)(x)+\int V(x) d\left(\nu-\mu_{0}\right)(x) \geq 0
\]
or equivalently
\[
\int\left(h^{\mu_{0}}+\frac{V}{2}\right)(x) d \nu(x) \geq \int\left(h^{\mu_{0}}+\frac{V}{2}\right)(x) d \mu_{0}(x) .
\]
Defining the constant \(c\) by
\[
\begin{aligned}
c=I\left(\mu_{0}\right)-\frac{1}{2} \int V d \mu_{0}=\iint g(x-y) d \mu_{0}(x) d \mu_{0}(y) & +\frac{1}{2} \int V d \mu_{0} \\
& =\int\left(h^{\mu_{0}}+\frac{V}{2}\right) d \mu_{0}
\end{aligned}
\]
(2.26) asserts that
\[
\int\left(h^{\mu_{0}}+\frac{V}{2}\right) d \nu \geq c
\]
for all probability measures \(\nu\) on \(\mathbb{R}^{d}\) such that \(I(\nu)<+\infty\). Note that at this point, if we relax the condition \(I(\nu)<+\infty\), then choosing \(\nu\) to be a Dirac mass when applying (2.28) would yield
\[
h^{\mu_{0}}+\frac{V}{2} \geq c
\]
pointwise. However, Dirac masses have infinite energy \(I\), and we can only prove that (2.29) holds quasi-everywhere, which we do now.

Assume not, then there exists a set \(K\) of positive capacity such that (2.29) is false on \(K\), and by definition of the capacity of \(K\) as as supremum of capacities over compact sets included in \(K\), we may in fact suppose that \(K\) is compact. By definition, this means that there is a probability measure \(\nu\) supported in \(K\) such that
\[
\iint g(x-y) d \nu(x) d \nu(y)<+\infty .
\]
Let us observe that \(-h^{\mu_{0}}\) is bounded above on any compact set (this is clear in dimension \(d \geq 3\) because the Coulomb kernel is positive and so is \(h^{\mu_{0}}\), and can be easily checked in \(d=1,2\) because log is bounded above on any compact set and \(\mu_{0}\) has compact support). By assumption, equation (2.29) is false on \(K\), that is \(V<2 c-2 h^{\mu_{0}}\) on \(K\). Integrating this inequality against \(\nu\) gives
\[
\int V d \nu=\int_{K} V d \nu<\int_{K}\left(2 c-2 h^{\mu_{0}}\right) d \nu<+\infty
\]
which, combined with (2.30) ensures that \(I(\nu)\) is finite. But then (2.31) contradicts (2.28). We thus have shown that
\[
h^{\mu_{0}}+\frac{V}{2} \geq c \text { q.e. }
\]
which is the first of the relations (2.15).

For the second one, let us denote by \(E\) the set where the previous inequality (2.32) fails. We know that \(E\) has zero capacity, but since \(\mu_{0}\) satisfies \(I\left(\mu_{0}\right)<+\infty\), it does not charge sets of zero capacity (otherwise one could restrict \(\mu_{0}\) on such a set, normalize its mass to 1 and get a contradiction with the definition of a zero capacity set). Hence we have
\[
h^{\mu_{0}}+\frac{V}{2} \geq c \quad \mu_{0} \text {-a.e. }
\]
Integrating this relation against \(\mu_{0}\) yields
\[
\int\left(h^{\mu_{0}}+\frac{V}{2}\right) d \mu_{0} \geq c
\]
but in view of (2.27) this implies that equality must hold in (2.33) \(\mu_{0}\)-almost everywhere. This establishes the second Euler-Lagrange equation.

Step 3. We show that the relations (2.15) uniquely characterize the minimizer of \(I\). Assume that \(\mu\) is another probability solving (2.15) with some constant \(c^{\prime}\), and set, for \(t \in(0,1), \mu_{t}:=t \mu+(1-t) \mu_{0}\), hence \(h^{\mu_{t}}=t h^{\mu}+(1-t) h^{\mu_{0}}\). We have
\[
\begin{aligned}
I\left(\mu_{t}\right)=\int\left(t h^{\mu}(x)+\right. & \left.(1-t) h^{\mu_{0}}(x)+V(x)\right) d \mu_{t}(x) \\
& =\frac{t}{2} \int\left(2 h^{\mu}(x)+V(x)\right) d \mu_{t}(x) \\
& +\frac{(1-t)}{2} \int\left(2 h^{\mu_{0}}(x)+V(x)\right) d \mu_{t}(x)+\frac{1}{2} \int V(x) d \mu_{t}(x)
\end{aligned}
\]
By assumption, \(h^{\mu}+\frac{V}{2} \geq c^{\prime}\) and \(h^{\mu_{0}}+\frac{V}{2} \geq c\) almost everywhere. We hence get that
\[
\begin{aligned}
I\left(\mu_{t}\right) \geq t c^{\prime}+(1-t) c & +\frac{1}{2} \int V(x)\left(t d \mu(x)+(1-t) d \mu_{0}(x)\right) \\
& =t\left(c^{\prime}+\frac{1}{2} \int V d \mu\right)+(1-t)\left(c+\frac{1}{2} \int V d \mu_{0}\right) .
\end{aligned}
\]
On the other hand, integrating the second Euler-Lagrange equation in (2.15) for both \(\mu\) and \(\mu_{0}\), with respect to \(\mu\) and \(\mu_{0}\) respectively, yields, after rearranging terms,
\[
I(\mu)=c^{\prime}+\frac{1}{2} \int V d \mu \text { and } I\left(\mu_{0}\right)=c+\frac{1}{2} \int V d \mu_{0} .
\]
Hence \(I\left(\mu_{t}\right) \geq t I(\mu)+(1-t) I\left(\mu_{0}\right)\), which is impossible by strict convexity of \(I\) unless \(\mu=\mu_{0}\). This proves that the two measures \(\mu\) and \(\mu_{0}\) must coincide. \(\square\)

Remark 2.17. In all this section, we did not use much all the particulars of the Coulomb kernel. The theorem still holds for a much more general class of \(g\) 's, say \(g\) positive, monotone radial and satisfying \(\iint g(x-y) d x d y<\infty\).

Definition 2.18. From now on, we denote by \(\zeta\) the function
\[
\zeta=h^{\mu_{0}}+\frac{V}{2}-c .
\]
We note that in view of (2.15), \(\zeta \geq 0\) a.e. and \(\zeta=0 \mu_{0}\)-a.e.

\subsection*{2.4 Proof of the \(\Gamma\)-convergence and consequences for minimizers of the Hamiltonian : the meanfield limit}

We now proof Proposition 2.8. The proof uses the same ingredients as the proof of the existence of a minimizer of \(I\) in the previous section. A statement and a proof with \(\Gamma\)-convergence in dimension 2 for \(V\) quadratic appeared in SS4, Proposition 11.1]. It is not difficult to adapt them to higher dimensions and more general potentials. Similar arguments are also found in the large deviations proofs of BG, BZ, CGZ.

In what follows, when considering sequences of configurations \(\left(x_{1}, \ldots, x_{n}\right)\) we will make the slight abuse of notation that consists in neglecting the dependency of the points \(\left(x_{1}, \ldots, x_{n}\right)\) on \(n\), while one should formally write \(\left(x_{1, n}, \ldots, x_{n, n}\right)\).

Proof of Proposition 2.8. In the following, we denote the diagonal of \(\mathbb{R}^{d} \times \mathbb{R}^{d}\) by △ and its complement by \(\triangle^{c}\).
Step 1. We first need to prove that if \(\frac{1}{n} \sum_{i=1}^{n} \delta_{x_{i}} \rightarrow \mu \in \mathcal{P}\left(\mathbb{R}^{d}\right)\), then
\[
\liminf _{n \rightarrow+\infty} \frac{1}{n^{2}} H_{n}\left(x_{1}, \ldots, x_{n}\right) \geq I(\mu) .
\]
Letting \(\mu_{n}\) denote the empirical measure \(\frac{1}{n} \sum_{i=1}^{n} \delta_{x_{i}}\), we may write
\[
\frac{1}{n^{2}} H_{n}\left(\mu_{n}\right)=\iint_{\triangle^{c}} g(x-y) d \mu_{n}(x) d \mu_{n}(y)+\int V(x) d \mu_{n}(x) .
\]
The last term in the right-hand side is harmless : since \(V\) is assumed to be continuous and bounded below, it is lower-semicontinous and bounded below and since the sequence \(\left\{\mu_{n}\right\}_{n}\) converges weakly to \(\mu\), we have :
\[
\liminf _{n \rightarrow+\infty} \int V d \mu_{n} \geq \int V d \mu .
\]
In order to treat the first term in the right-hand side of (2.37), following SaTo, Chap. 1], let us truncate the singularity of \(g\) by writing :
\[
\iint_{\triangle^{c}} g(x-y) d \mu_{n}(x) d \mu_{n}(y) \geq \iint(g(x-y) \wedge M) d \mu_{n}(x) d \mu_{n}(y)-\frac{M}{n}
\]
where \(M>0\) and \(\wedge\) still denotes the minimum of two numbers. Indeed one has \(\mu_{n} \otimes \mu_{n}(\triangle)=\frac{1}{n}\) as soon as the points of the configuration \(\left(x_{1}, \ldots, x_{n}\right)\) are simple (i.e. \(x_{i} \neq x_{j}\) for \(i \neq j\) ). The function \((x, y) \mapsto g(x-y) \wedge M\) is continuous, and by taking the limit of (2.39) as \(n \rightarrow+\infty\) one gets, by weak convergence of \(\mu_{n}\) to \(\mu\) (hence of \(\mu_{n} \otimes \mu_{n}\) to \(\mu \otimes \mu\) ) that for every \(M>0\) :
\[
\liminf _{n \rightarrow+\infty} \iint_{\triangle^{c}} g(x-y) d \mu_{n}(x) d \mu_{n}(y) \geq \iint(g(x-y) \wedge M) d \mu(x) d \mu(y) .
\]

By the monotone convergence theorem, the (possibly infinite) limit of the righthand side as \(M \rightarrow+\infty\) exists and equals \(\iint g(x-y) d \mu(x) d \mu(y)\). Combining with (2.38) and (2.39), this concludes the proof of the \(\Gamma\)-lim inf convergence. Let us note that for this part, we really only needed to know that \(V\) is lower semi-continuous and bounded below.

Step 2. We now need to construct a recovery sequence for each measure \(\mu\) in \(\mathcal{P}\left(\mathbb{R}^{d}\right)\). First, we show that we can reduce to measures which are in \(L^{\infty}\left(\mathbb{R}^{d}\right)\), supported in a cube \(K\) and such that the density \(\mu(x)\) is bounded below by \(\alpha>0\) in \(K\). Let \(\mu\) be an arbitrary measure in \(\mathcal{P}\left(\mathbb{R}^{d}\right)\) such that \(I(\mu)<+\infty\). Given \(\alpha>0\), by tightness of \(\mu\), we may truncate it outside of a compact set which contains all its mass but \(\alpha\). Making the compact set larger if necessary, and normalizing the truncated measure to make it a probability, the argument of Step 1 of the proof of Theorem 2.1 shows that this decreases \(I\). In other words we have a family \(\mu_{\alpha}\) with \(\mu_{\alpha} \rightharpoonup \mu\) and \(\limsup _{\alpha \rightarrow 0} I\left(\mu_{\alpha}\right) \leq I(\mu)\). Thus, by a diagonal argument, it suffices to prove our statement for probability measures \(\mu\) which have compact support.

Let us next consider such a probability \(\mu\). Convoling \(\mu\) with smooth mollifiers \(\chi_{\eta}\) (positive of integral 1), we may approximate \(\mu\) by smooth \(\mu_{\eta}\), these converge to \(\mu\) in the weak sense of probabilities, as \(\eta \rightarrow 0\). Let us denote
\[
\Phi(\mu)=\iint g(x-y) d \mu(x) d \mu(y)
\]
As seen in the proof of Lemma 2.9, the function \(\Phi\) is strictly convex. Writing \(\tau_{y} \mu\) for the translate of \(\mu\) by \(y\), we deduce, using Jensen's inequality, that
\[
\Phi\left(\chi_{\eta} * \mu\right)=\Phi\left(\int \tau_{y} \mu \chi_{\eta}(y) d y\right) \leq \int \chi_{\eta}(y) \Phi\left(\tau_{y} \mu\right) d y .
\]
Since \(\Phi\) is translation-invariant, we have \(\Phi\left(\tau_{y} \mu\right)=\Phi(\mu)\) and thus we have obtained \(\Phi\left(\mu_{\eta}\right) \leq \Phi(\mu)\). On the other hand, \(\lim _{\eta \rightarrow 0} \int V d\left(\mu_{\eta}\right)=\int V d \mu\) since \(V\) is assumed to be continuous and \(\mu_{\eta} \rightarrow \mu\) and they all are supported in the same compact set. We have thus established that \(\limsup _{\eta \rightarrow 0} I\left(\mu_{\eta}\right) \leq I(\mu)\). Thus, by a diagonal argument, it suffices to prove our statement for probability measures \(\mu\) which have a smooth density and compact support.

Let us next consider such a probability measure \(\mu\). We may find a cube \(K\) that contains its support and consider the probability measure \(\mu_{\alpha}=\frac{\mu+\alpha \mathbf{1}_{K}}{1+\alpha|K|}\). It is supported in the cube \(K\), has an \(L^{\infty}\) density which is bounded below by \(\alpha\) in \(K\),
as desired, and \(\mu_{\alpha} \rightarrow \mu\) in the weak sense of probabilities, but also in \(L^{\infty}\). It is easy to deduce from this fact that since \(\iint g(x-y) d x d y<+\infty\) (cf. (2.2)) and \(V\) is continuous, we have \(I\left(\mu_{\alpha}\right) \rightarrow I(\mu)\). Again, a diagonal argument allows us to reduce to proving the desired \(\Gamma\)-limsup statement for such measures.

Step 3. Henceforth we assume that \(\mu\) is in \(L^{\infty}\left(\mathbb{R}^{d}\right)\), supported in a cube \(K\) and such that the density \(\mu(x)\) is bounded below by \(\alpha>0\) in \(K\). Since we are going to construct a configuration of \(n\) points in a cube \(K\), the typical lengthscale of the distance between two points is \(\frac{1}{n^{1 / d}}\). Let us then choose a sequence \(c_{n}\) such that \({ }^{1}\) \(\frac{1}{n^{1 / d}} \ll c_{n} \ll 1\) as \(n \rightarrow+\infty\), and for each \(n\), split \(K\) into cubes \(K_{k}\) (depending on \(n\) ) whose sidelength is in \(\left[c_{n}, 2 c_{n}\right]\), cf. Fig. 2.1.

\begin{figure}
\includegraphics[alt={},max width=\textwidth]{https://cdn.mathpix.com/cropped/2dc3ac62-ec3d-49f7-8ef7-ddd579cb3e1e-028.jpg?height=407&width=550&top_left_y=922&top_left_x=860}
\captionsetup{labelformat=empty}
\caption{Figure 2.1. Splitting the cube}
\end{figure}

Claim 1. We may place \(n_{k}=\left\lfloor n \mu\left(K_{k}\right)\right\rfloor \pm 0,1\) points in \(K_{k}\) (where \(\lfloor\cdot\rfloor\) denotes the integer part), with \(\sum_{k} n_{k}=n\), and such that the resulting sets of points \(\left\{x_{i}\right\}_{i=1}^{n}\) satisfy that the balls \(B\left(x_{i}, \frac{4 \lambda}{n^{1 / d}}\right)\) are disjoint, for some \(\lambda>0\) independent of \(n\).

It is possible to do so because the density of \(\mu\) is bounded above and below on \(K\), for a proof see e.g. [SS4, Lemma 7.4 and below]. Then a Riemann sum argument, combined with the facts that \(\left|n_{k}-n \mu\left(K_{k}\right)\right| \leq 1\) and \(c_{n} \ll 1\), easily allows to show that the measure \(\mu_{n}:=\frac{1}{n} \sum_{i=1}^{n} \delta_{x_{i}}\) converges weakly to \(\mu\). We are then left with estimating \(\frac{1}{n^{2}} H_{n}\left(x_{1}, \ldots, x_{n}\right)\) from above.

For each \(0<\eta<1\), let us select \(\chi_{\eta}\) a smooth function on \(\mathbb{R}^{d}\), radial and such that \(\chi_{\eta}(x)=0\) if \(|x|<\frac{1}{2} \eta\) and \(\chi_{\eta}=1\) when \(|x| \geq \eta\). We may write
\[
\begin{aligned}
\frac{1}{n^{2}} \iint_{\triangle^{c}} g(x-y) d \mu_{n}(x) d \mu_{n}(y)=\frac{1}{n^{2}} & \left(\iint_{\triangle c}\left[\left(1-\chi_{\eta}\right) g\right](x-y) d \mu_{n}(x) d \mu_{n}(y)\right. \\
& \left.+\iint\left[\chi_{\eta} g\right](x-y) d \mu_{n}(x) d \mu_{n}(y)\right)
\end{aligned}
\]

\footnotetext{
\({ }^{1}\) The notation \(a_{n} \ll b_{n}\) means that \(a_{n}=o\left(b_{n}\right)\)
}

Since the function \(\chi_{\eta} g\) is bounded and continuous on the cube \(K\) where \(\mu_{n}\) and \(\mu\) are supported, the last term in the right-hand side converges to \(\iint\left[\chi_{\eta} g\right](x-\) \(y) d \mu(x) d \mu(y)\) by weak convergence of \(\mu_{n}\) to \(\mu\). We next turn to the first term in the right-hand side of (2.41), and show that there is, in fact, no problem near the diagonal because we have sufficient control on the accumulation of points.

Since \(1-\chi_{\eta}\) is bounded by 1 and vanishes outside \(B(0, \eta)\), we may write, by definition of \(\mu_{n}\) and positivity of \(g\) in \(B(0,1)\) (which is true in all dimensions) :
\[
\iint_{\triangle^{c}}\left[\left(1-\chi_{\eta}\right) g\right](x-y) d \mu_{n}(x) d \mu_{n}(y) \leq \frac{1}{n^{2}} \sum_{i \neq j,\left|x_{i}-x_{j}\right|<\eta} g\left(x_{i}-x_{j}\right) .
\]

Claim 2. For all \(x, y \in B\left(x_{i}, \frac{\lambda}{n^{1 / d}}\right) \times B\left(x_{j}, \frac{\lambda}{n^{1 / d}}\right), i \neq j\), we have \(g\left(x_{i}-x_{j}\right) \leq\) \(g\left(\frac{1}{2}(x-y)\right)\).

This is due to the fact that the balls \(B\left(x_{i}, \frac{4 \lambda}{n^{1 / d}}\right)\) are disjoint from each other hence for \(i \neq j,\left|x_{i}-x_{j}\right| \geq \frac{8 \lambda}{n^{1 / d}}\), which implies, by the triangle inequality, that if \(x \in B\left(x_{i}, \frac{\lambda}{n^{1 / d}}\right)\) and \(y \in B\left(x_{j}, \frac{\lambda}{n^{1 / d}}\right)\), then \(\left|x_{i}-x_{j}\right| \geq \frac{1}{2}|x-y|\). But in all the cases we consider (cf. (2.2)), \((x, y) \mapsto g(x-y)\) is a decreasing function of the distance between the two points, hence we may write \({ }^{2}\) :
\[
\begin{aligned}
g\left(x_{i}-x_{j}\right) \leq f_{B\left(x_{i}, \frac{\lambda}{n^{1 / d}}\right)} & f_{B\left(x_{j}, \frac{\lambda}{n^{1 / d}}\right)} g\left(\frac{1}{2}(x-y)\right) d x d y \\
& \leq \frac{C_{d}}{\lambda^{2 d}} n^{2} \int_{B\left(x_{i}, \frac{\lambda}{n^{1 / d}}\right)} \int_{B\left(x_{j}, \frac{\lambda}{n^{1 / d}}\right)} g\left(\frac{1}{2}(x-y)\right) d x d y
\end{aligned}
\]
where \(C_{d}\) is a constant depending only on the dimension \(d\). Because the balls do not overlap, one may sum the inequalities (2.43) for \(i \neq j\) to find, with (2.42),
\[
\begin{array}{r}
\iint_{\triangle^{c}}\left(1-\chi_{\eta}\right) g(x-y) d \mu_{n}(x) d \mu_{n}(y) \leq \frac{1}{n^{2}} \sum_{i \neq j,\left|x_{i}-x_{j}\right|<\eta} g\left(x_{i}-x_{j}\right) \\
\leq \frac{C_{d}}{\lambda^{2 d}} \sum_{i \neq j,\left|x_{i}-x_{j}\right|<\eta} \int_{B\left(x_{i}, \frac{\lambda}{n^{1 / d}}\right)} \int_{B\left(x_{j}, \frac{\lambda}{n^{1 / d}}\right)} g\left(\frac{1}{2}(x-y)\right) d x d y \\
\leq \frac{C_{d}}{\lambda^{2 d}} \iint_{|x-y|<2 \eta} g\left(\frac{1}{2}(x-y)\right) d x d y,
\end{array}
\]
for \(n\) large enough. The last term in (2.44) is \(o(1)\) when \(\eta \rightarrow 0\) because we have \(\iint g(x-y) d x d y<+\infty\). Combining with (2.41) we deduce
\[
\limsup _{n \rightarrow+\infty} \frac{1}{n^{2}} \iint_{\triangle^{c}} g(x-y) d \mu_{n}(x) d \mu_{n}(y) \leq \iint_{\mathbb{R}^{d} \times \mathbb{R}^{d}} g(x-y) d \mu(x) d \mu(y)+o_{\eta}(1) .
\]

\footnotetext{
\({ }^{2}\) We will always use the notation \(f_{U} f\) for the average of \(f\) on \(U\), that is \(\frac{1}{|U|} \int_{U} f\).
}

