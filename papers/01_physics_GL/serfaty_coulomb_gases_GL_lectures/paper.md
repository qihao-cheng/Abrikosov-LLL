---
title: "Coulomb Gases and Ginzburg–Landau Vortices"
author: ["Sylvia Serfaty"]
---

Sylvia Serfaty

[原版 PDF](source.pdf) · [全部论文](../../../library.md)

November 2014

## Acknowledgments

These are the lecture notes of the "Nachdiplomvorlesung" course that I taught in the Spring of 2013 at the ETH Zürich, at the invitation of the Forschungsinstitut für Mathematik. I would like to express my deep gratitude to Tristan Rivière, director of the FIM, for this invitation, and to him, Thomas Kappeler, Michael Struwe and Francesca da Lio, for making my stay particularly enjoyable and stimulating.

I am grateful to those who followed the course for their constructive questions and comments. A particular acknowledgment goes to Thomas Leblé for taking notes and typing the first draft of the manuscript, as well as for making the figures.

The material covered here is based primarily on works with Etienne Sandier, and with Nicolas Rougerie, I am very grateful to them for the fruitful collaborations we have had. Finally, this manuscript also benefited from comments by Ofer Zeitouni to whom I extend thanks here.

> [!note]- Original contents · PDF page numbers
> - 1 Introduction ..... 5
> - 1.1 From the Ginzburg-Landau model to the 2D Coulomb gas ..... 5
> - 1.1.1 Superconductivity and the Ginzburg-Landau model ..... 5
> - 1.1.2 Reduction to a Coulomb interaction ..... 8
> - 1.2 The classical Coulomb gas ..... 9
> - 1.2.1 The general setting ..... 9
> - 1.2.2 Two-dimensional Coulomb gas ..... 10
> - 1.2.3 The one-dimensional Coulomb gas and the log gas ..... 12
> - 2 The leading order behavior of the Coulomb gas ..... 14
> - $2.1 \Gamma$-convergence : general definition ..... 15
> - $2.2 \Gamma$-convergence of the Coulomb gas Hamiltonian ..... 17
> - 2.3 Minimizing the mean-field energy via potential theory ..... 18
> - 2.4 The mean field limit ..... 26
> - 2.5 Linking the equilibrium measure with the obstacle problem ..... 31
> - 2.5.1 Short presentation of the obstacle problem ..... 32
> - 2.5.2 Connection between the two problems ..... 34
> - 2.6 Large deviations for the Coulomb gas with temperature ..... 38
> - 3 Splitting the Hamiltonian ..... 44
> - 3.1 Expanding the Hamiltonian ..... 44
> - 3.2 The truncation procedure and splitting formula ..... 47
> - 3.3 The case $d=1$ ..... 51
> - 3.4 Almost monotonicity ..... 53
> - 3.5 The splitting lower bound ..... 55
> - 3.6 Consequences ..... 56
> - 3.7 Control of the potential and charge fluctuations ..... 57
> - 4 Definition(s) and properties of the renormalized energy ..... 61
> - 4.1 Motivation and definitions ..... 61
> - 4.2 First properties ..... 65
> - 4.3 Almost monotonicity of $\mathcal{W}_{\eta}$ and lower bound for $\mathcal{W}$ ..... 68
> - 4.4 Well separated and periodic configurations ..... 70
> - 4.5 Partial results on the minimization of $W$ and $\mathcal{W}$, and the crystal- lization conjecture ..... 76
> - 5 Deriving $\mathcal{W}$ as the large $n$ limit : lower bound via a general ab- stract method ..... 81
> - 5.1 Lower bound for 2-scales energies ..... 81
> - 5.2 Next order for the Coulomb gas ..... 86
> - 5.2.1 Assumptions ..... 86
> - 5.2.2 Lower bound ..... 87
> - 6 Deriving $\mathcal{W}$ as the large $n$ limit: screening, upper bound, and consequences ..... 93
> - 6.1 Separation of points and screening ..... 93
> - 6.2 Upper bound and consequences for ground states ..... 99
> - 6.3 Consequences on the statistical mechanics ..... 103
> - 7 The Ginzburg-Landau functional: presentation and heuristics ..... 107
> - 7.1 The functional ..... 107
> - 7.2 Types of states, critical fields ..... 108
> - 7.2.1 Types of solutions and phase transitions ..... 108
> - 7.2.2 Vortex solutions ..... 109
> - 7.2.3 Related models ..... 110
> - 7.3 Heuristics ..... 111
> - 7.3.1 Rough heuristics ..... 111
> - 7.3.2 The vorticity measure and the London equation ..... 112
> - 7.3.3 Formal derivation of the first critical field ..... 113
> - 8 Main mathematical tools for Ginzburg-Landau ..... 116
> - 8.1 The ball construction method ..... 116
> - 8.1.1 A sketch of the method ..... 117
> - 8.1.2 A final statement ..... 121
> - 8.2 The "Jacobian estimate" ..... 123
> - 9 The leading order behavior for Ginzburg-Landau ..... 126
> - 9.1 The $\Gamma$-convergence result ..... 126
> - 9.2 The proof of $\Gamma$-convergence ..... 127
> - 9.2.1 Lower bound ..... 127
> - 9.2.2 Upper bound ..... 129
> - 9.3 Mean-field limit and obstacle problem ..... 131
> - 9.4 The intermediate regime near $H_{c_{1}}$ ..... 134
> - 10 The splitting and the next order behavior for Ginzburg-Landau ..... 136
> - 10.1 Splitting ..... 136
> - 10.2 Deriving $W$ from Ginzburg-Landau ..... 140
> - 10.2.1 Rescaling and notation ..... 140
> - 10.2.2 Lower bound ..... 141
> - 10.2.3 Upper bound ..... 144
> - 10.2.4 A statement of main result ..... 145

## 1 Introduction

These lecture notes are devoted to the mathematical study of two physical phenomena that have close mathematical connections: vortices in the Ginzburg-Landau model of superconductivity on the one hand, and classical Coulomb gases on the other hand. A large part of the results we shall present originates in joint work with Etienne Sandier (for Ginzburg-Landau and two dimensional Coulomb gases) and in joint work with Nicolas Rougerie (for higher dimensional Coulomb gases), recently revisited in work with Mircea Petrache. In order to simplify the presentation, we have chosen to present the material in reverse chronological order, starting with the more recent results on Coulomb gases which are simpler to present, and finishing with the more complex study of vortices in the Ginzburg-Landau model. But first, in this introductory chapter, we start by briefly presenting the two topics and the connection between them.

### 1.1 From the Ginzburg-Landau model to the 2D Coulomb gas

### 1.1.1 Superconductivity and the Ginzburg-Landau model

The Ginzburg-Landau model is a very famous physics model for superconductivity. Superconductors are certain metallic alloys, which, when cooled down below a very low critical temperature, lose their resistivity and let current flow without loss of energy. This is explained at the microscopic level by the creation of superconducting electron pairs called Cooper pairs (Bardeen-Cooper-Schrieffer or BCS theory), and superconductivity is a macroscopic manifestation of this quantum phenomenon. The Ginzburg-Landau theory, introduced on phenomenological grounds by Ginzburg and Landau in the 1950’s, some forty years after superconductivity had first been discovered by Kammerling Ohnes in 1911, has proven amazingly effective in describing the experimental results and predicting the behavior of superconductors. It is only very recently that the Ginzburg-Landau theory GL has been rigorously (mathematically) derived from the microscopic theory of Bardeen-Cooper-Schrieffer BCS, also dating from the 50’s, by Frank, Hainzl, Seiringer and Solovej \[FHSS\].

These superconducting alloys exhibit a particular behavior in the presence of a magnetic field : the superconductor levitates above the magnet. This is explained by the Meissner effect : the superconductor expells the magnetic field. This only happens when the external field $h_{e x}$ is not too large. There are three critical fields $H_{c_{1}}, H_{c_{2}}, H_{c_{3}}$ for which phase transitions occur. Below the first critical field $H_{c_{1}}$, the material is everywhere superconducting. At $H_{c_{1}}$, one first observes local de- fects of superconductivity, called vortices, around which a superconducting loop of current circulates. As $h_{e x}$ increases, so does the number of vortices, so that they become densely packed in the sample. The vortices repel each other, while the magnetic field confines them inside the sample, and the result of the competition between these two effects is that they arrange themselves in a particular triangular lattice pattern. It was predicted by Abrikosov \[Abri\], and later observed experimentally, that there should be periodic arrays of vortices appearing in superconductors, and this was later observed experimentally (Abrikosov and Ginzburg earned the 2003 Nobel Prize for their discoveries on superconductivity), cf. Fig. 1.1 (for more pictures, see www.fys.uio.no/super/vortex/).

![Figure 1](<https://cdn.mathpix.com/cropped/2dc3ac62-ec3d-49f7-8ef7-ddd579cb3e1e-006.jpg?height=556&width=501&top_left_y=883&top_left_x=888>)

Figure 1.1. Abrikosov lattice, H. F. Hess et al. Bell Labs Phys. Rev. Lett. 62, 214 (1989)

These triangular lattices (originally Abrikosov predicted a square lattice but he had made a small mistake) then became called Abrikosov lattices. A part of our study, detailed in this course, is aimed towards understanding why this particular lattice appears.

The second and third critical fields correspond respectively to the loss of superconductivity in the sample bulk and to the complete loss of superconductivity. These two transitions are not the focus of our study, and for more mathematical details on them, we refer to the monograph by Fournais and Helffer \[FH1\]. For a physics presentation of superconductivity and the Ginzburg-Landau model we refer to the standard texts \[SST, DeG, Ti\], for a mathematical presentation one can see \[SS4, FH1\] and references therein.

In non-dimensionalized form and in a simply connected domain $\Omega$ of the plane, the model proposed by Ginzburg-Landau can be written as the functional

$$
G_{\varepsilon}(u, A)=\frac{1}{2} \int_{\Omega}|(\nabla-i A) u|^{2}+\left|\operatorname{curl} A-h_{\mathrm{ex}}\right|^{2}+\frac{\left(1-|u|^{2}\right)^{2}}{2 \varepsilon^{2}} .
$$

This may correspond to the idealized situation of an infinite vertical cylindrical sample of cross-section $\Omega$ and a vertical external field of intensity $h_{\mathrm{ex}}$, or to a thin film.

Here

- -  $u: \Omega \rightarrow \mathbb{C}$, usually denoted by $\psi$ in the physics literature, is called the order parameter. Its modulus (the density of Cooper pairs of superconducting electrons in the BCS theory) indicates the local state of the material: where $|u| \approx 1$, the material is in the superconducting phase, where $|u| \approx 0$ in the normal phase. The vortices correspond to isolated zeroes of $u$, and since $u$ is complex-valued each zero carries an integer topological degree, like a "topological charge."

- -  $A: \Omega \rightarrow \mathbb{R}^{2}$ is the vector potential of the magnetic field $h=\operatorname{curl} A$ (defined by $\operatorname{curl} A:=\partial_{1} A_{2}-\partial_{2} A_{1}$ ), which is thus a real-valued function.

- -  The parameter $h_{\mathrm{ex}}>0$ is the intensity of the applied (or external) magnetic field.

- -  The parameter $\varepsilon>0$ is a material constant, corresponding to the ratio between characteristic lengthscales of the material (the coherence length over the penetration depth). We will be interested in the asymptotic regime $\varepsilon \rightarrow 0$. The functional is generally expressed in the physics literature in terms of the inverse of the constant $\varepsilon$, denoted $\kappa$, and called the Ginzburg-Landau parameter. Materials with high- $\kappa$ (the case we are interested in) are sometimes called "extreme type-II superconductors," and the limit $\kappa \rightarrow \infty$ is often called the London limit.

When considering the problem of minimizing the functional $G_{\varepsilon}$, a heuristic examination leads to observing that :

- -  The term $\left(1-|u|^{2}\right)^{2}$ favors $u$ close to 1 , hence $u$ should not vanish too often, especially as $\varepsilon \rightarrow 0$. A dimensional analysis in fact shows that the regions where $|u|$ is small have lengthscale $\varepsilon$.

- -  The quantity $\left|\operatorname{curl} A-h_{\mathrm{ex}}\right|^{2}$ is smaller when $\operatorname{curl} A=h \approx h_{\mathrm{ex}}$, that is, when the magnetic field penetrates the material so that the induced magnetic field equals the external magnetic field.

Minimizers and critical points of the Ginzburg-Landau functional without boundary constraints solve the associated set of Euler-Lagrange equations, called the Ginzburg-Landau equations :

$$
\text { (GL) }\left\{\begin{array}{cc}
-\nabla_{A}^{2} u=\frac{1}{\varepsilon^{2}} u\left(1-|u|^{2}\right) & \text { in } \Omega \\
-\nabla^{\perp} h=\left\langle i u, \nabla_{A} u\right\rangle & \text { in } \Omega
\end{array}\right.
$$

where $\nabla_{A}:=\nabla-i A,\langle\cdot, \cdot\rangle$ denotes the scalar product in $\mathbb{C}$ as identified with $\mathbb{R}^{2}$, $\nabla^{\perp}=\left(-\partial_{2}, \partial_{1}\right)$ and again $h=\operatorname{curl} A$; with natural boundary conditions

$$
\left\{\begin{array}{cc}
\nabla_{A} u \cdot \nu=0 & \text { on } \partial \Omega \\
h=h_{\mathrm{ex}} & \text { on } \partial \Omega .
\end{array}\right.
$$

### 1.1.2 Reduction to a Coulomb interaction

More details on the analysis of the Ginzburg-Landau model will be given in Chapter 7, which will be devoted to it, but for now let us try to explain the Coulombic flavor of the phenomenon.

In the regime with vortices (for $H_{c_{1}} \leq h_{\mathrm{ex}} \ll H_{c_{2}}$ ), formal computations that will be better detailed in Chapter 7 show that in the asymptotic regime $\varepsilon \rightarrow 0$, the functional $G_{\varepsilon}(u, A)$ behaves as if it were :

$$
G_{\varepsilon}(u, A) \approx \frac{1}{2} \int_{\Omega}|\nabla h|^{2}+\left|h-h_{e x}\right|^{2}, \text { where } h=\operatorname{curl} A
$$

with what is known in the physics literature as the London equation :

$$
\begin{cases}-\Delta h+h \approx 2 \pi \sum d_{i} \delta_{a_{i}}^{(\varepsilon)} & \text { in } \Omega \\ h=h_{\mathrm{ex}} & \text { on } \partial \Omega\end{cases}
$$

where the $a_{i}$ ’s are the centers of the vortices of $u$ and the coefficients $d_{i} \in \mathbb{Z}$ their (topological) degrees. One should think of $\delta_{a_{i}}^{(\varepsilon)}$ as being formally a Dirac mass at $a_{i}$, smoothed out at the scale $\varepsilon$, or some approximation of it. A large part of our analysis in \[SS4, SS7\] is devoted to giving rigorous statements and proofs of these heuristics.

Inserting the London equation (1.3) into the approximation (1.2) leads to the following electrostatic analogy:

$$
G_{\varepsilon}(u, A) \approx \frac{1}{2} \int_{\Omega \times \Omega} G_{\Omega}(x, y)\left(2 \pi \sum_{i} d_{i} \delta_{a_{i}}^{(\varepsilon)}-h_{\mathrm{ex}}\right)(x) d x\left(2 \pi \sum_{i} d_{i} \delta_{a_{i}}^{(\varepsilon)}-h_{\mathrm{ex}}\right)(y) d y
$$

where $G_{\Omega}$ is a Green kernel (or more accurately, Yukawa or screened Green kernel), solution to

$$
\begin{cases}-\Delta G_{\Omega}+G_{\Omega}=\delta_{y} & \text { in } \Omega \\ G_{\Omega}=0 & \text { on } \partial \Omega .\end{cases}
$$

This kernel is logarithmic to leading order : we may write

$$
G_{\Omega}(x, y)=-\frac{1}{2 \pi} \log |x-y|+R_{\Omega}(x, y)
$$

where $R_{\Omega}$ is a nonsingular function of $(x, y)$. Approximating $G_{\Omega}$ by $-\frac{1}{2 \pi} \log$ gives that the leading terms in (1.4) are

$$
G_{\varepsilon}(u, A) \approx-\pi \sum_{i, j} d_{i} d_{j} \log \left|a_{i}-a_{j}\right|
$$

which is a sum of pairwise logarithmic or Coulombic interactions, weighted by the degrees $d_{i}$. Two such topological charges repel each other when they have the same sign, and attract each other if they have different signs. Rigorously, this is of course wrong, because we have replaced the smoothed out Diracs by true Dirac masses, leading to infinite contributions when $i=j$ in (1.7). One needs to analyze more carefully the effects of the smearing out, and to remove the infinite self-interaction of each "charge" at $a_{i}$ in (1.7). One also needs to retain the interaction of these charges with the "background charge" $-h_{\mathrm{ex}} d x$ appearing in (1.4). This is what leads to the analogy with the Coulomb gas that we will define and describe just below.

When looking for a model that retains these features : Coulombic interactions of points, combined with the confinement by a background charge, the simplest is to consider a discrete model with all charges equal to 1, and consider the Hamiltonian of a Coulomb gas with confining potential in dimension 2 :

$$
H_{n}\left(x_{1}, \ldots, x_{n}\right)=-\sum_{i \neq j} \log \left|x_{i}-x_{j}\right|+n \sum_{i=1}^{n} V\left(x_{i}\right),
$$

where $x_{i} \in \mathbb{R}^{2}, V$ is the confining potential (smooth, growing faster than $\log |x|$ at infinity), and the number of points $n$ tends to infinity.

It turns out that this much simpler model (compared to $G_{\varepsilon}$ ) does retain many of the essential features of the vortex interaction, and is also of independent interest for physics and mathematics, as we will see. The study of (1.8) and its higher-dimensional analogues will occupy the largest part of these notes. We will then see how to use the perspective and knowledge gained on this to analyze the Ginzburg-Landau model (again, this is the reverse of the literature chronology, since we first studied the Ginzburg-Landau model and then adapted our analysis to the Coulomb gas situation!).

### 1.2 The classical Coulomb gas

### 1.2.1 The general setting

The Hamiltonian given by (1.8) corresponds to the energy of a gas of charged particles in $\mathbb{R}^{2}$ interacting via the Coulomb kernel in two dimension. To be more precise, $-\log |x-y|$ is a multiple of the Coulomb kernel (or the fundamental solution of the Laplacian in the plane) in dimension 2. The counterpart in higher dimension corresponds to the $d$-dimensional Coulomb kernel, which is a multiple of $|x|^{2-d}$ for $d \geq 3$. The Hamiltonian of a classical Coulomb gas in any dimension $d \geq 2$ is thus given by

$$
H_{n}\left(x_{1}, \ldots, x_{n}\right)=\sum_{i \neq j} g\left(x_{i}-x_{j}\right)+n \sum_{i=1}^{n} V\left(x_{i}\right)
$$

where

$$
g(x)=\left\{\begin{array}{cc}
-\log |x| & \text { for } d=2 \\
\frac{1}{|x|^{d-2}} & \text { for } d \geq 3 .
\end{array}\right.
$$

The statistical mechanics of a Coulomb gas, also called in physics a two-dimensional one-component plasma, is described by the corresponding Gibbs measure :

$$
d \mathbb{P}_{n, \beta}\left(x_{1}, \ldots, x_{n}\right):=\frac{1}{Z_{n, \beta}} e^{-\frac{\beta}{2} H_{n}\left(x_{1}, \ldots, x_{n}\right)} d x_{1} \ldots d x_{n}
$$

where $\beta>0$ is the inverse temperature and $Z_{n, \beta}$ is a normalization constant, the partition function, defined by

$$
Z_{n, \beta}=\int_{\left(\mathbb{R}^{d}\right)^{n}} e^{-\frac{\beta}{2} H_{n}\left(x_{1}, \ldots, x_{n}\right)} d x_{1} \ldots d x_{n}
$$

The probability measure $\mathbb{P}_{n, \beta}$ gives the probability of finding the particles at $\left(x_{1}, \ldots, x_{n}\right)$ at (inverse) temperature $\beta$. The object of statistical mechanics is then to analyze possible transitions in the types of states that can be effectively observed (i.e. those that have probability 1 or almost 1), according to the value of the inverse temperature $\beta$ (e.g. transitions from ordered to disordered states at critical temperatures, such as liquid to solid phases etc). For general reference, we refer to standard statistical mechanics textbooks such as \[Huan\], and with increasing order of specificity to the books HMD Fo .

This model is one of the most basic statistical mechanics models not confined to a lattice, and it is considered difficult because of the long-range nature of the electrostatic interaction. Moreover, it can play the role of a toy model of the structure of matter, even if it is a purely classical - and not quantum - model. Studies in this direction include SM, LieOx, AJ, JLM, PenSm.

The macroscopic distribution of the points as their number $n$ goes to infinity is well understood and relatively simple to derive, this will be the object of Chapter 2. On the other hand, their microscopic distribution, more precisely the one seen at the scale $n^{-1 / d}$, is less understood, and will be the main object of these lectures.

Let us now see some more specific motivations for studying the classical Coulomb gas, many of them being specific to dimension $d=2$.

### 1.2.2 Two-dimensional Coulomb gas

This is the setting that is the closest to the Ginzburg-Landau setting, as we discussed above. In this setting, the microscopic distribution of the points in the plane is expected in crystallize (most likely to the Abrikosov lattice triangular pattern) at low temperature. In fact there is some controversy in the physics literature as to whether there is a finite temperature phase transition for this crystallization which is numerically observed, cf. e.g. \[BST Sti, AJ.

Vortices in superfluids and superconductors A first motivation for studying the two-dimensional Coulomb gas is the analysis of vortices in the Ginzburg-Landau model of superconductivity, but also more generally of vortex systems in classical fluids \[CLMP\], in quantum fluids such as in superfluids or Bose-Einstein condensates CPRY, and in fractional quantum Hall physics Gir, RSY1, RSY2.

All these systems share a lot of mathematics in common, and it is also of interest to understand their statistical physics (critical temperatures and phase transitions).

Fekete sets This motivation no longer comes from physics but rather from a very different area of mathematics: interpolation theory. Fekete points are defined to be points that maximize the quantity

$$
\prod_{1 \leq i<j \leq n}\left|x_{i}-x_{j}\right|,
$$

among all families of $n$ points defined on a certain subset of $\mathbb{R}^{d}$, or a manifold (or any metric space, replacing modulus by the distances). The Fekete points have the property of minimizing the error when interpolating a function by its value at points, see \[SaTo\] for reference, or SK\] for more details on the motivation, and BrGr, Gra for surveys of recent results on the sphere. A whole literature is also devoted to understanding Fekete points on complex manifolds, possibly in higher dimension, see e.g. Ber, BBN, LevOrC and references therein.

Of course, in the setting of the Euclidean space, maximizing (1.12) is equivalent to minimizing the logarithmic interaction

$$
-\sum_{1 \leq i \neq j \leq n} \log \left|x_{i}-x_{j}\right|
$$

which takes us back to the setting of the two-dimensional Coulomb gas. Indeed, Fekete sets confined to a set $K \subset \mathbb{R}^{d}$ correspond to minimizers of $H_{n}$ with $V$ taken to be 0 in $K$ and $+\infty$ in $K^{c}$. Minimizers of (1.8) for general $V$ ’s are in fact called weighted Fekete sets, also defined as maximizers of

$$
\prod_{1 \leq i<j \leq n}\left|x_{i}-x_{j}\right| \prod_{i=1}^{n} e^{-\frac{n}{2} V\left(x_{i}\right)}
$$

where $V$ is the weight. For definitions and the connection to logarithmic potential theory, see again \[SaTo\] and references therein. Weighted Fekete sets are also naturally related to the theory of weighted orthogonal polynomials (cf. the surveys Sim ,Ko or again SaTo ).

The correspondence can also be made via a mapping, e.g. the important question of finding the Fekete points on the (2-)sphere is equivalent, by stere-ographical projection, to studying the weighted Fekete sets on $\mathbb{R}^{2}$ with weight $V(x)=\frac{1}{2} \log \left(1+|x|^{2}\right)$, for details see \[Ha\] Bet.

Random matrix theory Random matrix theory (RMT) is a relatively old theory, pionereed by statisticians and physicists such as Wishart, Wigner and Dyson, and originally motivated by the understanding of the spectrum of heavy atoms, see \[Me\]. For more recent mathematical reference see AGZ, D, Fo\]. An important model of random matrices is the so-called Ginibre ensemble \[Gin\] : the law is that of an $n \times n$ complex matrix whose coefficients are i.i.d. complex normal random variables. The main question asked by RMT is : what is the law of the spectrum of a large random matrix ? In the case of the Ginibre ensemble, the law is known exactly : upon rescaling the (complex) eigenvalues $x_{1}, \ldots, x_{n}$ by a factor $\frac{1}{\sqrt{n}}$, it is given by the following density

$$
d \mathbb{P}_{n}\left(x_{1}, \ldots, x_{n}\right)=\frac{1}{Z_{n}} e^{-H_{n}\left(x_{1}, \ldots, x_{n}\right)} d x_{1} \ldots d x_{n}
$$

with

$$
H_{n}\left(x_{1}, \ldots, x_{n}\right)=-\sum_{i \neq j} \log \left|x_{i}-x_{j}\right|+n \sum_{i=1}^{n}\left|x_{i}\right|^{2}
$$

and $Z_{n}$ a normalization constant. We recognize in (1.14) the 2D Coulomb gas Hamiltonian with potential $V(x)=|x|^{2}$, and the law $d \mathbb{P}_{n}$ is the Gibbs measure (1.11) at inverse temperature $\beta=2$. This analogy between random matrices and the statistical mechanics of Coulomb gases was first noticed by Wigner Wi and Dyson Dy, see Fo for more on this link. Writing the law in the form (1.13) immediately displays the phenomenon of repulsion of eigenvalues: eigenvalues in the complex plane interact like Coulomb particles, i.e. they do not "like" to be too close and repel each other logarithmically.

At this specific temperature $\beta=2$, the law of the spectrum acquires a special algebraic feature : it becomes a determinantal process, part of a wider class of processes (see HKPV, Bor ) for which the correlation functions are explicitly given by certain determinants. This allows for many explicit algebraic computations. However, many relevant quantities that can be computed explicitly for $\beta=2$ are not exactly known for the $\beta \neq 2$ case, even in the case of the potential $V(x)=|x|^{2}$. In this course, in contrast, we will work for any $\beta$, and with a wide class of potentials.

### 1.2.3 The one-dimensional Coulomb gas and the log gas

We have not mentioned yet the one-dimensional Coulomb gas, which corresponds to (1.9) with the Coulomb kernel (up to a constant) $g(x)=|x|$. The reason is that we will not be interested in it, because it has already been well-understood Le1, Le2, Ku, BraLie, AlMu. It can be "solved" almost explicitly and crystallization at zero temperature is established.

We are interested however in another one-dimensional model (i.e. with points $x_{i} \in \mathbb{R}$ ), where the two-dimensional logarithmic interaction $g(x)=-\log |x|$ is used in (1.9). This is usually called a log gas, and its motivation also comes from Random Matrix Theory (see \[Fo\]): one-dimensional counterparts to the Ginibre ensemble are the Gaussian Unitary Ensemble (GUE) and the Gaussian Orthogonal Ensemble (GOE), which are symmetric analogues of it. The law of the GUE (resp. the GOE) is that of a $n \times n$ matrix whose coefficients are complex (resp. real) normal random variables, independent up to a Hermitian (resp. symmetry) condition. Because of the Hermitian or symmetric nature of the matrix, its eigenvalues lie on the real line (hence the one dimensionality of the model), but they still repel each other logarithmically: again, the law of the spectrum (the distribution of eigenvalues) can be given explicitly by the following density on $\mathbb{R}$

$$
d \mathbb{P}_{n}\left(x_{1}, \ldots, x_{n}\right)=\frac{1}{Z_{n}} e^{-\frac{\beta}{2} H_{n}\left(x_{1}, \ldots, x_{n}\right)} d x_{1} \ldots d x_{n}
$$

where $H_{n}$ is still defined as

$$
H_{n}\left(x_{1}, \ldots, x_{n}\right)=-\sum_{i \neq j} \log \left|x_{i}-x_{j}\right|+n \sum_{i=1}^{n}\left|x_{i}\right|^{2}, \quad x_{i} \in \mathbb{R}
$$

with $\beta=1$ for the GOE and $\beta=2$ for GUE. This is thus a particular case of a log gas, at specific temperature $\beta=1$ or 2 and with quadratic potential, and the phenomenon of repulsion of eigenlevels is visible in the same way as for the Ginibre ensemble. Again, in these cases of the GOE and GUE, a lot about (1.15) can be understood and computed explicitly thanks to the underlying random matrix structure and its determinantal nature. In fact the global and local statistics of eigenvalues are completely understood.

Considering the coincidence between a statistical mechanics model and the law of the spectrum of a random matrix model for several values of the inverse temperature, it is also natural to ask whether such a correspondence exists for any value of $\beta$. The answer is yes for $\beta=4$, it corresponds to the Gaussian Symplectic Ensemble (GSE) of Hermitian matrices with quaternionic coefficients, and for any $\beta$ a somehow complicated model of tridiagonal matrices can be associated to the Gibbs measure of the one-dimensional log gas at inverse temperature $\beta$, see \[DE\]. This and other methods allow again to compute a lot explicitly, and to derive that the microscopic laws of the eigenvalues are those of a so called sine- $\beta$ process \[VV\].

Generally speaking, much is known for log gases in one dimension, for any value of $\beta$ and a wide class of potentials $V$. In particular, a lot of attention has been devoted to proving that many of the features of the system at the microscopic scale are universal, i.e. independent on the particular choice of $V$. For recent results, see BEY1, BEY2, Shch1, Shch2, Shch3, BoGui, BG2, BFG . In contrast, the analogue is true in dimension 2 only for $\beta=2$ Gin, BSi, AHM. Thus the topic of log/Coulomb gases does not seem reducible to just a subset of Random Matrix Theory. This is of course even more true in dimension 3 and higher, which we will also treat, and where we leave the realm of RMT.

## 2 The leading order behavior of the Coulomb gas

In this chapter, we study the leading order or "mean field" behavior of the Coulomb gas Hamiltonian. The results are quite standard and borrowed or adapted from the literature. However, we try to give here a self-contained and general treatment, since results in the literature are a bit scattered between the potential theory literature, the probability and statistical mechanics literature and the PDE literature, and not all situations seem to be systematically covered.

Let us recall the setting : for $\left(x_{1}, \ldots, x_{n}\right)$ in $\left(\mathbb{R}^{d}\right)^{n}$, we define the Hamiltonian

$$
H_{n}\left(x_{1}, \ldots, x_{n}\right)=\sum_{i \neq j} g\left(x_{i}-x_{j}\right)+n \sum_{i=1}^{n} V\left(x_{i}\right)
$$

where $g$ is a multiple of the Coulomb kernel in dimension $d \geq 2$ (the fundamental solution of the Laplacian) and is - log in dimension 1 (this choice is made to treat the case of log gases mentioned in the previous chapter):

$$
g(x)=\left\{\begin{array}{cc}
-\log |x| & \text { for } d=1,2 \\
\frac{1}{|x|^{d-2}} & \text { for } d \geq 3
\end{array}\right.
$$

The results we present here are in fact valid for a much more general class of radial interaction kernels, as an inspection of the proof shows.

We need to keep track of the proportionality factor between $g$ and the true Coulomb kernel, and note that, for $d \geq 2$, we have

$$
-\Delta g=c_{d} \delta_{0}
$$

where $\delta_{0}$ is the Dirac mass at $0 \in \mathbb{R}^{d}$, and where the constant $c_{d}$ is given by :

$$
c_{2}=2 \pi \text { and } c_{d}=(d-2)\left|\mathbb{S}^{d-1}\right| \text { for } d \geq 3,
$$

see e.g. LiLo, Chap. 6\]. In dimension $d=1$, instead of (2.3), $g$ solves the non-local equation

$$
-\Delta^{1 / 2} g=c_{1} \delta_{0} \quad c_{1}=\pi,
$$

where $\Delta^{s}$ is the fractional Laplacian (in this situation one can check that $\Delta^{1 / 2}$ coincides with the Dirichlet-to-Neumann operator in the upper half-plane, see e.g. \[CaffSi\]). We will sometimes abuse notation by considering also $g$ as a function on $\mathbb{R}$, by writing $g(r)= \begin{cases}-\log r & \text { for } d=1,2 \\ r^{2-d} & \text { for } d \geq 3 .\end{cases}$

The function $V$ is called the (confining) potential, precise assumptions on $V$ will be made later. The Hamiltonian $H_{n}$ may be physically interpreted as follows : it is the sum of an interaction term $\sum_{i \neq j} g\left(x_{i}-x_{j}\right)$ and a confining term $n \sum_{i=1}^{n} V\left(x_{i}\right)$. The first term describes the pairwise interaction of charged particles of same sign, interacting via (a multiple of) the Coulomb potential in dimension $d$. Since all the charges have the same sign, their natural behavior is to repel each other, and potentially escape to infinity. The potential $V$, however, is there to confine the particles to a compact set of $\mathbb{R}^{d}$. Note that the sum of pairwise interactions is expected to scale like the number of pairs of points, i.e. $n^{2}$, while the sum of the potential terms is expected to scale like $n$ times the number of points, i.e. $n^{2}$ again. The factor $n$ in front of $V$ in (2.1) is there precisely so that this happens, in such a way that the opposing effects of the repulsion and of the confinement balance each other. This is called the "mean-field scaling". It is the scaling in which the force acting on each particle is given in terms of the average field generated by the other particles. For general reference on mean-field theory, see statistical mechanics textbooks such as \[Huan\].

The beginning of this chapter is devoted to the analysis of $H_{n}$ only, via $\Gamma$ -convergence, leading to the mean-field description of its minimizers. Later, in Section 2.6 we apply these results to the statistical mechanics model associated to the Hamiltonian $H_{n}$, i.e. to characterizing the states with nonzero temperature.

## $2.1 \Gamma$-convergence : general definition

The result we want to show about the leading order behavior of $H_{n}$ can be formalized in terms of the notion of $\Gamma$-convergence, in the sense of De Giorgi (see Braides1, Braides2 for an introduction, or DalM for an advanced reference). It is a notion of convergence for functions (or functionals) which ensures that minimizers tend to minimizers. This notion is popular in the community of calculus of variations and very much used in the analysis of sharp-interface and fracture models, dimension reduction for variational problems, homogeneization... (see again Braides1\] for a review) and even more recently in the study of some evolution problems \[Braides3\]. Using this formalism here is convenient but not essential.

Let us first give the basic definitions.

**Definition 2.1** ( $\Gamma$-convergence). We say that a sequence $\left\{F_{n}\right\}_{n}$ of functions on a metric space $X \Gamma$-converges to a function $F: X \rightarrow(-\infty,+\infty]$ if the following two inequalities hold :

- 1.  ( $\Gamma$-lim inf) If $x_{n} \rightarrow x$ in $X$, then $\liminf _{n \rightarrow+\infty} F_{n}\left(x_{n}\right) \geq F(x)$.

- 2.  ( $\Gamma$-lim sup) For all $x$ in $X$, there is a sequence $\left\{x_{n}\right\}_{n}$ in $X$ such that $x_{n} \rightarrow$ $x$ and $\limsup _{n \rightarrow+\infty} F_{n}\left(x_{n}\right) \leq F(x)$. Such a sequence is called a recovery sequence.

The second inequality is essentially saying that the first one is sharp, since it implies that there is a particular sequence $x_{n} \rightarrow x$ for which the equality $\lim _{n \rightarrow+\infty} F_{n}\left(x_{n}\right)=F(x)$ holds.

**Remark 2.2**. In practice a compactness assumption is generally needed and sometimes added in the definition, requiring that if $\left\{F_{n}\left(x_{n}\right)\right\}_{n}$ is bounded, then $\left\{x_{n}\right\}_{n}$ has a convergent subsequence. A similar compactness requirement also appears in the definition of a good rate function in large deviations theory (see Definition 2.24 below).

**Remark 2.3**. The first inequality is usually proven by functional analysis methods, without making any "ansatz" on the precise form of $x_{n}$, whereas the second one is usually obtained by an explicit construction, during which one constructs "by hand" the recovery sequence such that that $F_{n}\left(x_{n}\right)$ has asymptotically less energy than $F(x)$. Note also that by a diagonal argument, one may often reduce to constructing a recovery sequence for a dense subset of $x$ ’s.

**Remark 2.4**. A $\Gamma$-limit is always lower semi-continuous (l.s.c.) as can be checked. (In particular, a function which is not l.s.c. is a bad candidate for being a $\Gamma$-limit.) Thus, a functional is not always its own $\Gamma$-limit : in general $\Gamma-\lim F=\bar{F}$ where $\bar{F}$ is the l.s.c. envelope of $F$.

**Remark 2.5**. The notion of $\Gamma$-convergence can be generalized to the situation where $F_{n}$ and $F$ are not defined on the same space. One may instead refer to a sense of convergence of $x_{n}$ to $x$ which is defined via the convergence of any specific function of $x_{n}$ to $x$, which may be a nonlinear function of $x_{n}$, cf. SS3, JSt for instances of this.

We now state the most important property of $\Gamma$-convergence : $\Gamma$-convergence sends minimizers to minimizers.

**Proposition 2.6** (Minimizers converge to minimizers under $\Gamma$-convergence). Assume $F_{n} \Gamma$-converges to $F$ in the sense of Definition 2.1. If for every $n, x_{n}$ minimizes $F_{n}$, and if the sequence $\left\{x_{n}\right\}_{n}$ converges to some $x$ in $X$, then $x$ minimizes $F$, and moreover, $\lim _{n \rightarrow+\infty} \min _{X} F_{n}=\min _{X} F$.

> [!proof]- Proof
> Let $y \in X$. By the $\Gamma$-lim sup inequality, there is a recovery sequence $\left\{y_{n}\right\}_{n}$ converging to $y$ such that $F(y) \geq \limsup _{n \rightarrow+\infty} F_{n}\left(y_{n}\right)$. By minimality of $x_{n}$, we have $F_{n}\left(y_{n}\right) \geq F_{n}\left(x_{n}\right)$ for all $n$ and by the $\Gamma$-liminf inequality it follows that $\liminf _{n \rightarrow+\infty} F_{n}\left(x_{n}\right) \geq F(x)$, hence $F(y) \geq F(x)$. Since this is true for every $y$ in $X$, it proves that $x$ is a minimizer of $F$. The relation $\lim _{n \rightarrow+\infty} \min F_{n}=\min F$ follows from the previous chain of inequalities applied with $y=x$. $\square$



**Remark 2.7**. An additional compactness assumption as in Remark 2.2 ensures that if $\left\{\min F_{n}\right\}_{n}$ is bounded then a sequence $\left\{x_{n}\right\}_{n}$ of minimizers has a limit, up to extraction. That limit must then be a minimizer of $F$. If moreover it happens that $F$ has a unique minimizer, then the whole sequence $\left\{x_{n}\right\}_{n}$ must converge to it.

## $2.2 \Gamma$-convergence of the Coulomb gas Hamiltonian

The example of $\Gamma$-convergence of interest for us here is that of the sequence of functions $\left\{\frac{1}{n^{2}} H_{n}\right\}_{n}$ defined as in (2.1). The space $\mathcal{P}\left(\mathbb{R}^{d}\right)$ of Borel probability measures on $\mathbb{R}^{d}$ endowed with the topology of weak convergence (i.e. that of the dual of bounded continuous functions in $\mathbb{R}^{d}$ ), which is metrizable, will play the role of the metric space $X$ above. We may view $H_{n}$ as being defined on $\mathcal{P}\left(\mathbb{R}^{d}\right)$ through the map

$$
\left\{\begin{array}{ccc}
\left(\mathbb{R}^{d}\right)^{n} & \longrightarrow & \mathcal{P}\left(\mathbb{R}^{d}\right) \\
\left(x_{1}, \ldots, x_{n}\right) & \mapsto & \frac{1}{n} \sum_{i=1}^{n} \delta_{x_{i}}
\end{array}\right.
$$

which associates to any configuration of $n$ points the probability measure $\frac{1}{n} \sum_{i=1}^{n} \delta_{x_{i}}$, also called the empirical measure, or spectral measure in the context of random matrices. More precisely, for any $\mu$ in $\mathcal{P}\left(\mathbb{R}^{d}\right)$, we let $H_{n}(\mu)$ be :

$$
H_{n}(\mu)=\left\{\begin{array}{cl}
H_{n}\left(x_{1}, \ldots, x_{n}\right) & \text { if } \mu \text { is of the form } \frac{1}{n} \sum_{i=1}^{n} \delta_{x_{i}} \\
+\infty & \text { otherwise } .
\end{array}\right.
$$

The first main result that we prove here is that the sequence $\left\{\frac{1}{n^{2}} H_{n}\right\}_{n}$, has an explicit $\Gamma$-limit. It should not be surprising that we first need to divide by $n^{2}$ in order to get a limit, since we have seen that all the terms in $H_{n}$ are expected to be proportional to $n^{2}$.

**Proposition 2.8** ( $\Gamma$-convergence of $\frac{1}{n^{2}} H_{n}$ ). Assume $V$ is continuous and bounded below. The sequence $\left\{\frac{1}{n^{2}} H_{n}\right\}_{n}$ of functions (defined on $\mathcal{P}\left(\mathbb{R}^{d}\right)$ as above) $\Gamma$-converges as $n \rightarrow+\infty$, with respect to the weak convergence of probability measures, to the function $I: \mathcal{P}\left(\mathbb{R}^{d}\right) \rightarrow(-\infty,+\infty]$ defined by :

$$
I(\mu):=\iint_{\mathbb{R}^{d} \times \mathbb{R}^{d}} g(x-y) d \mu(x) d \mu(y)+\int_{\mathbb{R}^{d}} V(x) d \mu(x) .
$$

Note that $I(\mu)$ is simply a continuous version of the discrete Hamiltonian $H_{n}$ defined over all $\mathcal{P}\left(\mathbb{R}^{d}\right)$, which may also take the value $+\infty$. From the point of view of statistical mechanics, $I$ is the "mean-field" limit energy of $H_{n}$, while we will see below in Section 2.6 that from the point of view of probability, $I$ also plays the role of a rate function.

In the next sections, we focus on the analysis of $I$ and its minimization. This analysis will provide ingredients for the proof of Proposition 2.8, which is postponed to Section 2.4.

### 2.3 Minimizing the mean-field energy via potential theory

In this section, we focus on the study of $I$ defined in (2.7), and the associated minimization problem of finding

$$
\min _{\mu \in \mathcal{P}\left(\mathbb{R}^{d}\right)} \iint_{\mathbb{R}^{d} \times \mathbb{R}^{d}} g(x-y) d \mu(x) d \mu(y)+\int_{\mathbb{R}^{d}} V(x) d \mu(x)
$$

This turns out to be a classical electrostatic problem, that of finding the equilibrium distribution of charges in a capacitor with an external potential, also called the "capacitance problem," historically studied by Gauss, and rigorously solved by Frostman Fro . It thus is a fundamental question in potential theory, which itself grew out of the study of the electrostatic or gravitational potential. One may see e.g. AdHed, Doob, SaTo and references therein. The case of $d=2$ and $g(x)=-\log |x|$ is precisely treated in \[SaTo, Chap. 1\]. Higher dimensional and more general singular interaction potentials are treated in \[CGZ\]. The general case is not more difficult.

We start with

**Lemma 2.9**. The functional $I$ is strictly convex on $\mathcal{P}\left(\mathbb{R}^{d}\right)$.

> [!proof]- Proof
> Since $\mu \mapsto \int V d \mu$ is linear, it suffices to notice that the quadratic function $f \mapsto \iint g(x-y) d f(x) d f(y)$, defined over all (signed) Radon measures, is positive. This is true in dimension $\geq 3$ (cf. \[LiLo, Theorem 9.8\]), or when $g=-\log$ in dimension 2 (for a proof cf. \[RSY2, Lemma 3.2\], which itself relies on SaTo, Chap. 1, Lemma 1.8\].) $\square$



Note that less restrictive assumptions, such as $g>0$ or $\hat{g}>0$, where $\hat{g}$ stands for the Fourier transform, would also suffice.

As a consequence, there is a unique (if any) minimizer to (2.8). In potential theory it is called the equilibrium measure or the Frostman equilibrium measure, or sometimes the extremal measure.

The question of the existence of a minimizer is a bit more delicate. In order to show it, we start by making the following assumptions on the potential $V$ : (A1) $V$ is l.s.c. and bounded below. (A2) (growth assumption)

$$
\lim _{|x| \rightarrow+\infty}\left(\frac{V(x)}{2}+g(x)\right)=+\infty
$$

The first condition is there to ensure the lower semi-continuity of $I$ and that $\inf I>-\infty$, the second is made to ensure that $I$ is coercive. Of course, in the Coulomb case with $d \geq 3$, condition (A2) is equivalent to the condition that $V$ tends to $+\infty$ at infinity.

**Lemma 2.10**. Assume (A1) and (A2) are satisfied, and let $\left\{\mu_{n}\right\}_{n}$ be a sequence in $\mathcal{P}\left(\mathbb{R}^{d}\right)$ such that $\left\{I\left(\mu_{n}\right)\right\}_{n}$ is bounded. Then, up to extraction of a subsequence $\mu_{n}$ converges to some $\mu \in \mathcal{P}\left(\mathbb{R}^{d}\right)$ in the weak sense of probabilities, and

$$
\liminf _{n \rightarrow \infty} I\left(\mu_{n}\right) \geq I(\mu) .
$$

> [!proof]- Proof
> Assume that $I\left(\mu_{n}\right) \leq C_{1}$ for each $n$. Given any constant $C_{2}>0$ there exists a compact set $K \subset \mathbb{R}^{d}$ such that
>
> $$
> \min _{(K \times K)^{c}}\left[g(x-y)+\frac{V}{2}(x)+\frac{V}{2}(y)\right]>C_{2} .
> $$
>
> Indeed, it suffices to show that $g(x-y)+\frac{V}{2}(x)+\frac{V}{2}(y) \rightarrow+\infty$ as $x \rightarrow \infty$ or $y \rightarrow \infty$. To check this, one may separate the cases $d=1,2$ and $d \geq 3$. In the latter case, the Coulomb kernel $g$ is positive and $V$ is bounded below, so that $g(x-y)+\frac{V}{2}(x)+\frac{V}{2}(y)$, which is greater than $\frac{V}{2}(x)+\frac{V}{2}(y)$, can be made arbitrarily large if $x$ or $y$ gets large by assumption (A2). When $d=1,2$, since $g(x-y)=-\log |x-y| \geq-\log 2-\log \max (|x|,|y|)$, we also have from assumptions (A1) and (A2) that $\frac{1}{2}(V(x)+V(y))+g(x-y)$ is arbitrarily large if $|x|$ or $|y|$ is large enough.
>
> In addition, by (A1), (A2), we have in all cases that $g(x-y)+\frac{1}{2} V(x)+\frac{1}{2} V(y)$ is bounded below on $\mathbb{R}^{d} \times \mathbb{R}^{d}$ by a constant, say $-C_{3}$, with $C_{3}>0$. Rewriting then $I$ as
>
> $$
> I(\mu)=\iint_{\mathbb{R}^{d}}\left[g(x-y)+\frac{V}{2}(x)+\frac{V}{2}(y)\right] d \mu(x) d \mu(y),
> $$
>
> the relation (2.9) and our assumption on $\mu_{n}$ imply that
>
> $$
> C_{1} \geq I\left(\mu_{n}\right) \geq-C_{3}+C_{2}\left(\mu_{n} \otimes \mu_{n}\right)\left((K \times K)^{c}\right) \geq-C_{3}+C_{2} \mu_{n}\left(K^{c}\right) .
> $$
>
> Since $C_{2}$ can be made arbitrarily large, $\mu_{n}\left(K^{c}\right)$ can be made arbitrarily small, which means precisely that $\left\{\mu_{n}\right\}_{n}$ is a tight sequence of probability measures. By Prokhorov’s theorem, it thus has a convergent subsequence (still denoted $\left\{\mu_{n}\right\}_{n}$ ), which converges to some probability $\mu$. For any $n$ and any $M>0$, we may then write
>
> $$
> \iint g(x-y) d \mu_{n}(x) d \mu_{n}(y) \geq \iint(g(x-y) \wedge M) d \mu_{n}(x) d \mu_{n}(y)
> $$
>
> where $\wedge$ denotes the minimum of two numbers. For each given $M$, the integrand in the right-hand side is continuous, and thus the weak convergence of $\mu_{n}$ to $\mu$, which implies the weak convergence of $\mu_{n} \otimes \mu_{n}$ to $\mu \otimes \mu$, yields
>
> $$
> \liminf _{n \rightarrow+\infty} \iint g(x-y) d \mu_{n}(x) d \mu_{n}(y) \geq \iint(g(x-y) \wedge M) d \mu(x) d \mu(y) .
> $$
>
> A monotone convergence theorem argument allows one to let $M \rightarrow+\infty$, and using assumption (A1) for the weak l.s.c of the potential part of the functional, we conclude that
>
> $$
> \liminf _{n \rightarrow+\infty} I\left(\mu_{n}\right) \geq I(\mu) .
> $$
>
> $\square$



We have seen above that $\inf I>-\infty$ (indeed the integrand in $I$ is bounded below thanks to assumption (A1)). The next question is to see whether $\inf I<$ $+\infty$, i.e. that there exist probabilities with finite $I$ ’s. This is directly related to the notion of (electrostatic, Bessel, or logarithmic) capacity, whose definition we now give. One may find it \[SaTo, EvGar, AdHed or \[LiLo, Sec. 11.15\], the formulations differ a bit but are essentially equivalent. It is usually not formulated this way in dimension 1 but it can be extended to that case with our choice of $g=-\log$ without trouble.

**Definition 2.11** (Capacity of a set). We define the capacity of a compact set $K \subset \mathbb{R}^{d}$ by

$$
\operatorname{cap}(K):=\Phi\left(\inf _{\mu \in \mathcal{P}(K)} \iint_{\mathbb{R}^{d}} g(x-y) d \mu(x) d \mu(y)\right),
$$

with $\Phi(t)=e^{-t}$ if $d=1,2$ and $\Phi(t)=t^{-1}$ if $d \geq 3$, and where $\mathcal{P}(K)$ denotes the set of probability measures supported in $K$. Here the inf can be $+\infty$ if there exists no probability measure $\mu \in \mathcal{P}(K)$ such that $\iint_{\mathbb{R}^{d}} g(x-y) d \mu(x) d \mu(y)<+\infty$. For a general set $E$, we define $\operatorname{cap}(E)$ as the supremum of $\operatorname{cap}(K)$ over the compact sets $K$ included in $E$. It is easy to check that capacity is increasing with respect to the inclusion of sets.

A basic fact is that a set of zero capacity also has zero Lebesgue measure (see the references above).

**Lemma 2.12**. If $\operatorname{cap}(E)=0$, then $|E|=0$. In fact $\operatorname{cap}(E)=0$ is stronger than $|E|=0$, it implies for example that the perimeter of $E$ is also 0 . A property is said to hold "quasi-everywhere" (q.e.) if it holds everywhere except on a set of capacity zero. By the preceding lemma a property that holds q.e. also holds Lebesgue-almost everywhere (a.e.), whereas the converse is, in general, not true.

For the sake of generality, it is interesting to consider potential $V$ ’s which can take the value $+\infty$ (this is the same as imposing the constraint that the probability measures only charge a specific set, the set where $V$ is finite). We then need to place a third assumption (A3) $\left\{x \in \mathbb{R}^{d} \mid V(x)<+\infty\right\}$ has positive capacity.

**Lemma 2.13**. Under assumptions (A1)-(A3), we have $\inf I<+\infty$.

> [!proof]- Proof
> Let us define for any $\varepsilon>0$ the set $\Sigma_{\varepsilon}=\left\{x \left\lvert\, V(x) \leq \frac{1}{\varepsilon}\right.\right\}$. Since $V$ is l.s.c the sets $\Sigma_{\varepsilon}$ are closed, and it is easy to see that assumption (A2) implies that they are also bounded, since $V(x)$ goes to $+\infty$ when $|x| \rightarrow+\infty$.
>
> The capacity of $\Sigma_{0}=\left\{x \in \mathbb{R}^{d} \mid V(x)<+\infty\right\}$ is positive by assumption. It is easily seen that the sets $\left\{\Sigma_{\varepsilon}\right\}_{\varepsilon>0}$ form a decreasing family of compact sets with $\bigcup_{\varepsilon>0} \Sigma_{\varepsilon}=\Sigma_{0}$, and by definition (see Definition 2.11 or the references given above) the capacity of $\Sigma_{0}$ is the supremum of capacities of compact sets included in $\Sigma_{0}$. Hence we have that $\operatorname{cap}\left(\Sigma_{\varepsilon}\right)$ is positive for $\varepsilon$ small enough. Then by definition there exists a probability measure $\mu_{\varepsilon}$ supported in $\Sigma_{\varepsilon}$ such that
>
> $$
> \iint g(x-y) d \mu_{\varepsilon}(x) d \mu_{\varepsilon}(y)<+\infty .
> $$
>
> Of course, we also have $\int V d \mu_{\varepsilon}<+\infty$ by definition of $\Sigma_{\varepsilon}$. Hence $I\left(\mu_{\varepsilon}\right)<+\infty$, in particular $\inf I<+\infty$. $\square$



We may now give the main existence result, together with the characterization of the minimizer.

**Theorem 2.1** (Frostman Fro , existence and characterization of the equilibrium measure). Under the assumptions (A1)-(A2)-(A3), the minimum of $I$ over $\mathcal{P}\left(\mathbb{R}^{d}\right)$ exists, is finite and is achieved by a unique $\mu_{0}$, which has a compact support of positive capacity. In addition $\mu_{0}$ is uniquely characterized by the fact that

$$
\left\{\begin{aligned}
h^{\mu_{0}}+\frac{V}{2} & \geq c \quad \text { q.e. in } \mathbb{R}^{d} \\
h^{\mu_{0}}+\frac{V}{2} & =c \quad \text { q.e. in the support of } \mu_{0}
\end{aligned}\right.
$$

where

$$
h^{\mu_{0}}(x):=\int_{\mathbb{R}^{d}} g(x-y) d \mu_{0}(y)
$$

is the electrostatic potential generated by $\mu_{0}$; and then the constant $c$ must be

$$
c=I\left(\mu_{0}\right)-\frac{1}{2} \int_{\mathbb{R}^{d}} V(x) d \mu_{0}(x)
$$

**Remark 2.14**. Note that by (2.3), in dimension $d \geq 2$, the function $h^{\mu_{0}}$ solves :

$$
-\Delta h^{\mu_{0}}=c_{d} \mu_{0} .
$$

**Example 2.15** (Capacity of a compact set). Let $K$ be a compact set of positive capacity, and let $V=0$ in $K$ and $V=+\infty$ in $K^{c}$. In that case the minimization of $I$ is the same as the computation of the capacity of $K$ as in (2.13). The support of the equilibrium measure $\mu_{0}$ is contained in $K$, and the associated Euler-Lagrange equation (2.15) states that the electrostatic potential (if in dimension $d \geq 2$ ) $h^{\mu_{0}}$ is constant q.e. on the support of $\mu_{0}$ (a well-known result in physics). If $K$ is sufficiently regular, one can apply the Laplacian on both sides of this equality, and in view of Remark 2.14, find that $\mu_{0}=0$ q.e. in $K$, which indicates that $\mu_{0}$ is supported on $\partial K$.

**Example 2.16** ( $C^{1,1}$ potentials and RMT examples). In general, the relations (2.15) say that the total potential $h^{\mu_{0}}+\frac{V}{2}$ is constant on the support of the charges. Moreover, in dimension $d \geq 2$, applying the Laplacian on both sides of (2.15) and using again Remark 2.14 gives that, on the interior of the support of the equilibrium measure, if $V \in C^{1,1}$,

$$
c_{d} \mu_{0}=\frac{\Delta V}{2}
$$

(where $c_{d}$ is the constant defined in (2.4)), i.e. the density of the measure on the interior of its support is given by $\frac{\Delta V}{2 c_{d}}$. This will be proven in Proposition 2.22. For example if $V$ is quadratic, then the measure $\mu_{0}=\frac{\Delta V}{2 c_{d}}$ is constant on the interior of its support. This corresponds to the important examples of the Hamiltonians that arise in random matrix theory, more precisely :

- -  in dimension $d=2$, for $V(x)=|x|^{2}$, one may check that $\mu_{0}=\frac{1}{\pi} \mathbf{1}_{B_{1}}$ where 1 denotes a characteristic function and $B_{1}$ is the unit ball, i.e. the equilibrium measure is the normalized Lebesgue measure on the unit disk (by uniqueness, $\mu_{0}$ should be radially symmetric, and the combination of (2.18) with the constraint of being a probability measure imposes the support to be $B_{1}$ ). This is known as the circle law for the Ginibre ensemble in the context of Random Matrix Theory (RMT). Its derivation (which we will see in Section 2.6 below) is attributed to Ginibre, Mehta, an unpublished paper of Silverstein and Girko Gi.

- -  in dimension $d \geq 3$, the same holds, i.e. for $V(x)=|x|^{2}$ we have $\mu_{0}=$ $\frac{d}{c_{d}} \mathbf{1}_{B_{(d-2)^{1 / d}}}$ by the same reasoning.

- -  in dimension $d=1$, with $g=-\log |\cdot|$ and $V(x)=x^{2}$, the equilibrium measure is $\mu_{0}(x)=\frac{1}{2 \pi} \sqrt{4-x^{2}} \mathbf{1}_{|x| \leq 2}$, which corresponds in the context of RMT (GUE and GOE ensembles) to Wigner’s semi-circle law, cf. \[Wi, Me\].

We now turn to the proof of Theorem 2.1, adapted from \[SaTo, Chap. 1\].

> [!proof]- Proof
> The existence of a minimizer $\mu_{0}$ follows directly from Lemmas 2.10 and 2.13, its uniqueness from Lemma 2.9. It remains to show that $\mu_{0}$ has compact support of finite capacity and that (2.15) holds.
>
> Step 1. We prove that $\mu_{0}$ has compact support. Using (2.9), we may find a compact set $K$ such that $g(x-y)+\frac{V}{2}(x)+\frac{V}{2}(y) \geq I\left(\mu_{0}\right)+1$ outside of $K \times K$.
>
> Assume that $\mu_{0}$ has mass outside $K$, i.e. assume $\mu_{0}(K)<1$, and define the new probability measure
>
> $$
> \tilde{\mu}:=\frac{\left(\mu_{0}\right)_{\mid K}}{\mu_{0}(K)} .
> $$
>
> We want to show that $\tilde{\mu}$ has less or equal energy $I(\tilde{\mu})$ than $\mu_{0}$, in order to get a contradiction. One may compute $I\left(\mu_{0}\right)$ in the following way :
>
> $$
> \begin{aligned}
> I\left(\mu_{0}\right)= & \iint_{K \times K}\left[g(x-y)+\frac{V}{2}(x)+\frac{V}{2}(y)\right] d \mu_{0}(x) d \mu_{0}(y) \\
> & +\iint_{(K \times K)^{c}}\left[g(x-y)+\frac{V}{2}(x)+\frac{V}{2}(y)\right] d \mu_{0}(x) d \mu_{0}(y) \\
> \geq & \mu_{0}(K)^{2} I(\tilde{\mu})+\left(1-\mu_{0}(K)^{2}\right) \min _{(K \times K)^{c}}\left[g(x-y)+\frac{V}{2}(x)+\frac{V}{2}(y)\right] .
> \end{aligned}
> $$
>
> By choice of $K$, and since we assumed $\mu_{0}(K)<1$, this implies that
>
> $$
> I\left(\mu_{0}\right) \geq \mu_{0}(K)^{2} I(\tilde{\mu})+\left(1-\mu_{0}(K)^{2}\right)\left(I\left(\mu_{0}\right)+1\right)
> $$
>
> and thus
>
> $$
> I(\tilde{\mu}) \leq I\left(\mu_{0}\right)+\frac{\mu_{0}(K)^{2}-1}{\mu_{0}(K)^{2}}<I\left(\mu_{0}\right),
> $$
>
> a contradiction with the minimality of $\mu_{0}$. We thus conclude that $\mu_{0}$ has compact support. The fact that the support of $\mu_{0}$ has positive capacity is an immediate consequence of the fact that $I\left(\mu_{0}\right)<\infty$ and the definition of capacity. Step 2. We turn to the proof of the Euler-Lagrange equations (2.15). For this, we use the "method of variations" which consists in continuously deforming $\mu_{0}$ into other admissible probability measures. Let $\nu$ in $\mathcal{P}\left(\mathbb{R}^{d}\right)$ such that $I(\nu)<+\infty$, and consider the probability measure $(1-t) \mu_{0}+t \nu$ for all $t$ in $[0,1]$. Since $\mu_{0}$ minimizes $I$, we have
>
> $$
> I\left((1-t) \mu_{0}+t \nu\right) \geq I\left(\mu_{0}\right), \text { for all } t \in[0,1] .
> $$
>
> By letting $t \rightarrow 0^{+}$and keeping only the first order terms in $t$, one obtains the "functional derivative" of $I$ at $\mu_{0}$. More precisely, writing
>
> $$
> \iint g(x-y) d\left((1-t) \mu_{0}+t \nu\right)(x) d\left((1-t) \mu_{0}+t \nu\right)(y)+\int V(x) d\left((1-t) \mu_{0}+t \nu\right)(x) \geq I\left(\mu_{0}\right)
> $$
>
> one easily gets that
>
> $$
> \begin{array}{r}
> I\left(\mu_{0}\right)+t\left[\iint g(x-y) d\left(\nu-\mu_{0}\right)(x) d \mu_{0}(y)+\iint g(x-y) d\left(\nu-\mu_{0}\right)(y) d \mu_{0}(x)\right. \\
> \left.+\int V(x) d\left(\nu-\mu_{0}\right)(x)\right]+O\left(t^{2}\right) \geq I\left(\mu_{0}\right)
> \end{array}
> $$
>
> Here, we may cancel the identical order 0 terms $I\left(\mu_{0}\right)$ on both sides, and note that in view of (2.16) the expression between brackets can be rewritten as $2 \int h^{\mu_{0}}(x) d(\nu-$ $\left.\mu_{0}\right)(x)+\int V(x) d\left(\nu-\mu_{0}\right)(x)$. Next, dividing the inequality by $t>0$, and letting $t \rightarrow 0^{+}$, it appears that for all $\nu$ in $\mathcal{P}\left(\mathbb{R}^{d}\right)$ such that $I(\nu)<+\infty$, the following inequality holds :
>
> $$
> 2 \int h^{\mu_{0}}(x) d\left(\nu-\mu_{0}\right)(x)+\int V(x) d\left(\nu-\mu_{0}\right)(x) \geq 0
> $$
>
> or equivalently
>
> $$
> \int\left(h^{\mu_{0}}+\frac{V}{2}\right)(x) d \nu(x) \geq \int\left(h^{\mu_{0}}+\frac{V}{2}\right)(x) d \mu_{0}(x) .
> $$
>
> Defining the constant $c$ by
>
> $$
> \begin{aligned}
> c=I\left(\mu_{0}\right)-\frac{1}{2} \int V d \mu_{0}=\iint g(x-y) d \mu_{0}(x) d \mu_{0}(y) & +\frac{1}{2} \int V d \mu_{0} \\
> & =\int\left(h^{\mu_{0}}+\frac{V}{2}\right) d \mu_{0}
> \end{aligned}
> $$
>
> (2.26) asserts that
>
> $$
> \int\left(h^{\mu_{0}}+\frac{V}{2}\right) d \nu \geq c
> $$
>
> for all probability measures $\nu$ on $\mathbb{R}^{d}$ such that $I(\nu)<+\infty$. Note that at this point, if we relax the condition $I(\nu)<+\infty$, then choosing $\nu$ to be a Dirac mass when applying (2.28) would yield
>
> $$
> h^{\mu_{0}}+\frac{V}{2} \geq c
> $$
>
> pointwise. However, Dirac masses have infinite energy $I$, and we can only prove that (2.29) holds quasi-everywhere, which we do now.
>
> Assume not, then there exists a set $K$ of positive capacity such that (2.29) is false on $K$, and by definition of the capacity of $K$ as as supremum of capacities over compact sets included in $K$, we may in fact suppose that $K$ is compact. By definition, this means that there is a probability measure $\nu$ supported in $K$ such that
>
> $$
> \iint g(x-y) d \nu(x) d \nu(y)<+\infty .
> $$
>
> Let us observe that $-h^{\mu_{0}}$ is bounded above on any compact set (this is clear in dimension $d \geq 3$ because the Coulomb kernel is positive and so is $h^{\mu_{0}}$, and can be easily checked in $d=1,2$ because log is bounded above on any compact set and $\mu_{0}$ has compact support). By assumption, equation (2.29) is false on $K$, that is $V<2 c-2 h^{\mu_{0}}$ on $K$. Integrating this inequality against $\nu$ gives
>
> $$
> \int V d \nu=\int_{K} V d \nu<\int_{K}\left(2 c-2 h^{\mu_{0}}\right) d \nu<+\infty
> $$
>
> which, combined with (2.30) ensures that $I(\nu)$ is finite. But then (2.31) contradicts (2.28). We thus have shown that
>
> $$
> h^{\mu_{0}}+\frac{V}{2} \geq c \text { q.e. }
> $$
>
> which is the first of the relations (2.15).
>
> For the second one, let us denote by $E$ the set where the previous inequality (2.32) fails. We know that $E$ has zero capacity, but since $\mu_{0}$ satisfies $I\left(\mu_{0}\right)<+\infty$, it does not charge sets of zero capacity (otherwise one could restrict $\mu_{0}$ on such a set, normalize its mass to 1 and get a contradiction with the definition of a zero capacity set). Hence we have
>
> $$
> h^{\mu_{0}}+\frac{V}{2} \geq c \quad \mu_{0} \text {-a.e. }
> $$
>
> Integrating this relation against $\mu_{0}$ yields
>
> $$
> \int\left(h^{\mu_{0}}+\frac{V}{2}\right) d \mu_{0} \geq c
> $$
>
> but in view of (2.27) this implies that equality must hold in (2.33) $\mu_{0}$-almost everywhere. This establishes the second Euler-Lagrange equation.
>
> Step 3. We show that the relations (2.15) uniquely characterize the minimizer of $I$. Assume that $\mu$ is another probability solving (2.15) with some constant $c^{\prime}$, and set, for $t \in(0,1), \mu_{t}:=t \mu+(1-t) \mu_{0}$, hence $h^{\mu_{t}}=t h^{\mu}+(1-t) h^{\mu_{0}}$. We have
>
> $$
> \begin{aligned}
> I\left(\mu_{t}\right)=\int\left(t h^{\mu}(x)+\right. & \left.(1-t) h^{\mu_{0}}(x)+V(x)\right) d \mu_{t}(x) \\
> & =\frac{t}{2} \int\left(2 h^{\mu}(x)+V(x)\right) d \mu_{t}(x) \\
> & +\frac{(1-t)}{2} \int\left(2 h^{\mu_{0}}(x)+V(x)\right) d \mu_{t}(x)+\frac{1}{2} \int V(x) d \mu_{t}(x)
> \end{aligned}
> $$
>
> By assumption, $h^{\mu}+\frac{V}{2} \geq c^{\prime}$ and $h^{\mu_{0}}+\frac{V}{2} \geq c$ almost everywhere. We hence get that
>
> $$
> \begin{aligned}
> I\left(\mu_{t}\right) \geq t c^{\prime}+(1-t) c & +\frac{1}{2} \int V(x)\left(t d \mu(x)+(1-t) d \mu_{0}(x)\right) \\
> & =t\left(c^{\prime}+\frac{1}{2} \int V d \mu\right)+(1-t)\left(c+\frac{1}{2} \int V d \mu_{0}\right) .
> \end{aligned}
> $$
>
> On the other hand, integrating the second Euler-Lagrange equation in (2.15) for both $\mu$ and $\mu_{0}$, with respect to $\mu$ and $\mu_{0}$ respectively, yields, after rearranging terms,
>
> $$
> I(\mu)=c^{\prime}+\frac{1}{2} \int V d \mu \text { and } I\left(\mu_{0}\right)=c+\frac{1}{2} \int V d \mu_{0} .
> $$
>
> Hence $I\left(\mu_{t}\right) \geq t I(\mu)+(1-t) I\left(\mu_{0}\right)$, which is impossible by strict convexity of $I$ unless $\mu=\mu_{0}$. This proves that the two measures $\mu$ and $\mu_{0}$ must coincide. $\square$



**Remark 2.17**. In all this section, we did not use much all the particulars of the Coulomb kernel. The theorem still holds for a much more general class of $g$ ’s, say $g$ positive, monotone radial and satisfying $\iint g(x-y) d x d y<\infty$.

**Definition 2.18**. From now on, we denote by $\zeta$ the function

$$
\zeta=h^{\mu_{0}}+\frac{V}{2}-c .
$$

We note that in view of (2.15), $\zeta \geq 0$ a.e. and $\zeta=0 \mu_{0}$-a.e.

### 2.4 Proof of the $\Gamma$-convergence and consequences for minimizers of the Hamiltonian : the meanfield limit

We now proof Proposition 2.8. The proof uses the same ingredients as the proof of the existence of a minimizer of $I$ in the previous section. A statement and a proof with $\Gamma$-convergence in dimension 2 for $V$ quadratic appeared in SS4, Proposition 11.1\]. It is not difficult to adapt them to higher dimensions and more general potentials. Similar arguments are also found in the large deviations proofs of BG, BZ, CGZ.

In what follows, when considering sequences of configurations $\left(x_{1}, \ldots, x_{n}\right)$ we will make the slight abuse of notation that consists in neglecting the dependency of the points $\left(x_{1}, \ldots, x_{n}\right)$ on $n$, while one should formally write $\left(x_{1, n}, \ldots, x_{n, n}\right)$.

> [!proof]- Proof of Proposition 2
> 8. In the following, we denote the diagonal of $\mathbb{R}^{d} \times \mathbb{R}^{d}$ by △ and its complement by $\triangle^{c}$. Step 1. We first need to prove that if $\frac{1}{n} \sum_{i=1}^{n} \delta_{x_{i}} \rightarrow \mu \in \mathcal{P}\left(\mathbb{R}^{d}\right)$, then
>
> $$
> \liminf _{n \rightarrow+\infty} \frac{1}{n^{2}} H_{n}\left(x_{1}, \ldots, x_{n}\right) \geq I(\mu) .
> $$
>
> Letting $\mu_{n}$ denote the empirical measure $\frac{1}{n} \sum_{i=1}^{n} \delta_{x_{i}}$, we may write
>
> $$
> \frac{1}{n^{2}} H_{n}\left(\mu_{n}\right)=\iint_{\triangle^{c}} g(x-y) d \mu_{n}(x) d \mu_{n}(y)+\int V(x) d \mu_{n}(x) .
> $$
>
> The last term in the right-hand side is harmless : since $V$ is assumed to be continuous and bounded below, it is lower-semicontinous and bounded below and since the sequence $\left\{\mu_{n}\right\}_{n}$ converges weakly to $\mu$, we have :
>
> $$
> \liminf _{n \rightarrow+\infty} \int V d \mu_{n} \geq \int V d \mu .
> $$
>
> In order to treat the first term in the right-hand side of (2.37), following SaTo, Chap. 1\], let us truncate the singularity of $g$ by writing :
>
> $$
> \iint_{\triangle^{c}} g(x-y) d \mu_{n}(x) d \mu_{n}(y) \geq \iint(g(x-y) \wedge M) d \mu_{n}(x) d \mu_{n}(y)-\frac{M}{n}
> $$
>
> where $M>0$ and $\wedge$ still denotes the minimum of two numbers. Indeed one has $\mu_{n} \otimes \mu_{n}(\triangle)=\frac{1}{n}$ as soon as the points of the configuration $\left(x_{1}, \ldots, x_{n}\right)$ are simple (i.e. $x_{i} \neq x_{j}$ for $i \neq j$ ). The function $(x, y) \mapsto g(x-y) \wedge M$ is continuous, and by taking the limit of (2.39) as $n \rightarrow+\infty$ one gets, by weak convergence of $\mu_{n}$ to $\mu$ (hence of $\mu_{n} \otimes \mu_{n}$ to $\mu \otimes \mu$ ) that for every $M>0$ :
>
> $$
> \liminf _{n \rightarrow+\infty} \iint_{\triangle^{c}} g(x-y) d \mu_{n}(x) d \mu_{n}(y) \geq \iint(g(x-y) \wedge M) d \mu(x) d \mu(y) .
> $$
>
> By the monotone convergence theorem, the (possibly infinite) limit of the righthand side as $M \rightarrow+\infty$ exists and equals $\iint g(x-y) d \mu(x) d \mu(y)$. Combining with (2.38) and (2.39), this concludes the proof of the $\Gamma$-lim inf convergence. Let us note that for this part, we really only needed to know that $V$ is lower semi-continuous and bounded below.
>
> Step 2. We now need to construct a recovery sequence for each measure $\mu$ in $\mathcal{P}\left(\mathbb{R}^{d}\right)$. First, we show that we can reduce to measures which are in $L^{\infty}\left(\mathbb{R}^{d}\right)$, supported in a cube $K$ and such that the density $\mu(x)$ is bounded below by $\alpha>0$ in $K$. Let $\mu$ be an arbitrary measure in $\mathcal{P}\left(\mathbb{R}^{d}\right)$ such that $I(\mu)<+\infty$. Given $\alpha>0$, by tightness of $\mu$, we may truncate it outside of a compact set which contains all its mass but $\alpha$. Making the compact set larger if necessary, and normalizing the truncated measure to make it a probability, the argument of Step 1 of the proof of Theorem 2.1 shows that this decreases $I$. In other words we have a family $\mu_{\alpha}$ with $\mu_{\alpha} \rightharpoonup \mu$ and $\limsup _{\alpha \rightarrow 0} I\left(\mu_{\alpha}\right) \leq I(\mu)$. Thus, by a diagonal argument, it suffices to prove our statement for probability measures $\mu$ which have compact support.
>
> Let us next consider such a probability $\mu$. Convoling $\mu$ with smooth mollifiers $\chi_{\eta}$ (positive of integral 1), we may approximate $\mu$ by smooth $\mu_{\eta}$, these converge to $\mu$ in the weak sense of probabilities, as $\eta \rightarrow 0$. Let us denote
>
> $$
> \Phi(\mu)=\iint g(x-y) d \mu(x) d \mu(y)
> $$
>
> As seen in the proof of Lemma 2.9, the function $\Phi$ is strictly convex. Writing $\tau_{y} \mu$ for the translate of $\mu$ by $y$, we deduce, using Jensen’s inequality, that
>
> $$
> \Phi\left(\chi_{\eta} * \mu\right)=\Phi\left(\int \tau_{y} \mu \chi_{\eta}(y) d y\right) \leq \int \chi_{\eta}(y) \Phi\left(\tau_{y} \mu\right) d y .
> $$
>
> Since $\Phi$ is translation-invariant, we have $\Phi\left(\tau_{y} \mu\right)=\Phi(\mu)$ and thus we have obtained $\Phi\left(\mu_{\eta}\right) \leq \Phi(\mu)$. On the other hand, $\lim _{\eta \rightarrow 0} \int V d\left(\mu_{\eta}\right)=\int V d \mu$ since $V$ is assumed to be continuous and $\mu_{\eta} \rightarrow \mu$ and they all are supported in the same compact set. We have thus established that $\limsup _{\eta \rightarrow 0} I\left(\mu_{\eta}\right) \leq I(\mu)$. Thus, by a diagonal argument, it suffices to prove our statement for probability measures $\mu$ which have a smooth density and compact support.
>
> Let us next consider such a probability measure $\mu$. We may find a cube $K$ that contains its support and consider the probability measure $\mu_{\alpha}=\frac{\mu+\alpha \mathbf{1}_{K}}{1+\alpha|K|}$. It is supported in the cube $K$, has an $L^{\infty}$ density which is bounded below by $\alpha$ in $K$, as desired, and $\mu_{\alpha} \rightarrow \mu$ in the weak sense of probabilities, but also in $L^{\infty}$. It is easy to deduce from this fact that since $\iint g(x-y) d x d y<+\infty$ (cf. (2.2)) and $V$ is continuous, we have $I\left(\mu_{\alpha}\right) \rightarrow I(\mu)$. Again, a diagonal argument allows us to reduce to proving the desired $\Gamma$-limsup statement for such measures.
>
> Step 3. Henceforth we assume that $\mu$ is in $L^{\infty}\left(\mathbb{R}^{d}\right)$, supported in a cube $K$ and such that the density $\mu(x)$ is bounded below by $\alpha>0$ in $K$. Since we are going to construct a configuration of $n$ points in a cube $K$, the typical lengthscale of the distance between two points is $\frac{1}{n^{1 / d}}$. Let us then choose a sequence $c_{n}$ such that ${ }^{1}$ $\frac{1}{n^{1 / d}} \ll c_{n} \ll 1$ as $n \rightarrow+\infty$, and for each $n$, split $K$ into cubes $K_{k}$ (depending on $n$ ) whose sidelength is in $\left[c_{n}, 2 c_{n}\right]$, cf. Fig. 2.1.
>
> ![Figure 1](<https://cdn.mathpix.com/cropped/2dc3ac62-ec3d-49f7-8ef7-ddd579cb3e1e-028.jpg?height=407&width=550&top_left_y=922&top_left_x=860>)
>
> Figure 2.1. Splitting the cube
>
> Claim 1. We may place $n_{k}=\left\lfloor n \mu\left(K_{k}\right)\right\rfloor \pm 0,1$ points in $K_{k}$ (where $\lfloor\cdot\rfloor$ denotes the integer part), with $\sum_{k} n_{k}=n$, and such that the resulting sets of points $\left\{x_{i}\right\}_{i=1}^{n}$ satisfy that the balls $B\left(x_{i}, \frac{4 \lambda}{n^{1 / d}}\right)$ are disjoint, for some $\lambda>0$ independent of $n$.
>
> It is possible to do so because the density of $\mu$ is bounded above and below on $K$, for a proof see e.g. \[SS4, Lemma 7.4 and below\]. Then a Riemann sum argument, combined with the facts that $\left|n_{k}-n \mu\left(K_{k}\right)\right| \leq 1$ and $c_{n} \ll 1$, easily allows to show that the measure $\mu_{n}:=\frac{1}{n} \sum_{i=1}^{n} \delta_{x_{i}}$ converges weakly to $\mu$. We are then left with estimating $\frac{1}{n^{2}} H_{n}\left(x_{1}, \ldots, x_{n}\right)$ from above.
>
> For each $0<\eta<1$, let us select $\chi_{\eta}$ a smooth function on $\mathbb{R}^{d}$, radial and such that $\chi_{\eta}(x)=0$ if $|x|<\frac{1}{2} \eta$ and $\chi_{\eta}=1$ when $|x| \geq \eta$. We may write
>
> $$
> \begin{aligned}
> \frac{1}{n^{2}} \iint_{\triangle^{c}} g(x-y) d \mu_{n}(x) d \mu_{n}(y)=\frac{1}{n^{2}} & \left(\iint_{\triangle c}\left[\left(1-\chi_{\eta}\right) g\right](x-y) d \mu_{n}(x) d \mu_{n}(y)\right. \\
> & \left.+\iint\left[\chi_{\eta} g\right](x-y) d \mu_{n}(x) d \mu_{n}(y)\right)
> \end{aligned}
> $$
>
> > [!note]- Source note
> > ${ }^{1}$ The notation $a_{n} \ll b_{n}$ means that $a_{n}=o\left(b_{n}\right)$
>
> Since the function $\chi_{\eta} g$ is bounded and continuous on the cube $K$ where $\mu_{n}$ and $\mu$ are supported, the last term in the right-hand side converges to $\iint\left[\chi_{\eta} g\right](x-$ $y) d \mu(x) d \mu(y)$ by weak convergence of $\mu_{n}$ to $\mu$. We next turn to the first term in the right-hand side of (2.41), and show that there is, in fact, no problem near the diagonal because we have sufficient control on the accumulation of points.
>
> Since $1-\chi_{\eta}$ is bounded by 1 and vanishes outside $B(0, \eta)$, we may write, by definition of $\mu_{n}$ and positivity of $g$ in $B(0,1)$ (which is true in all dimensions) :
>
> $$
> \iint_{\triangle^{c}}\left[\left(1-\chi_{\eta}\right) g\right](x-y) d \mu_{n}(x) d \mu_{n}(y) \leq \frac{1}{n^{2}} \sum_{i \neq j,\left|x_{i}-x_{j}\right|<\eta} g\left(x_{i}-x_{j}\right) .
> $$
>
> Claim 2. For all $x, y \in B\left(x_{i}, \frac{\lambda}{n^{1 / d}}\right) \times B\left(x_{j}, \frac{\lambda}{n^{1 / d}}\right), i \neq j$, we have $g\left(x_{i}-x_{j}\right) \leq$ $g\left(\frac{1}{2}(x-y)\right)$.
>
> This is due to the fact that the balls $B\left(x_{i}, \frac{4 \lambda}{n^{1 / d}}\right)$ are disjoint from each other hence for $i \neq j,\left|x_{i}-x_{j}\right| \geq \frac{8 \lambda}{n^{1 / d}}$, which implies, by the triangle inequality, that if $x \in B\left(x_{i}, \frac{\lambda}{n^{1 / d}}\right)$ and $y \in B\left(x_{j}, \frac{\lambda}{n^{1 / d}}\right)$, then $\left|x_{i}-x_{j}\right| \geq \frac{1}{2}|x-y|$. But in all the cases we consider (cf. (2.2)), $(x, y) \mapsto g(x-y)$ is a decreasing function of the distance between the two points, hence we may write ${ }^{2}$ :
>
> $$
> \begin{aligned}
> g\left(x_{i}-x_{j}\right) \leq f_{B\left(x_{i}, \frac{\lambda}{n^{1 / d}}\right)} & f_{B\left(x_{j}, \frac{\lambda}{n^{1 / d}}\right)} g\left(\frac{1}{2}(x-y)\right) d x d y \\
> & \leq \frac{C_{d}}{\lambda^{2 d}} n^{2} \int_{B\left(x_{i}, \frac{\lambda}{n^{1 / d}}\right)} \int_{B\left(x_{j}, \frac{\lambda}{n^{1 / d}}\right)} g\left(\frac{1}{2}(x-y)\right) d x d y
> \end{aligned}
> $$
>
> where $C_{d}$ is a constant depending only on the dimension $d$. Because the balls do not overlap, one may sum the inequalities (2.43) for $i \neq j$ to find, with (2.42),
>
> $$
> \begin{array}{r}
> \iint_{\triangle^{c}}\left(1-\chi_{\eta}\right) g(x-y) d \mu_{n}(x) d \mu_{n}(y) \leq \frac{1}{n^{2}} \sum_{i \neq j,\left|x_{i}-x_{j}\right|<\eta} g\left(x_{i}-x_{j}\right) \\
> \leq \frac{C_{d}}{\lambda^{2 d}} \sum_{i \neq j,\left|x_{i}-x_{j}\right|<\eta} \int_{B\left(x_{i}, \frac{\lambda}{n^{1 / d}}\right)} \int_{B\left(x_{j}, \frac{\lambda}{n^{1 / d}}\right)} g\left(\frac{1}{2}(x-y)\right) d x d y \\
> \leq \frac{C_{d}}{\lambda^{2 d}} \iint_{|x-y|<2 \eta} g\left(\frac{1}{2}(x-y)\right) d x d y,
> \end{array}
> $$
>
> for $n$ large enough. The last term in (2.44) is $o(1)$ when $\eta \rightarrow 0$ because we have $\iint g(x-y) d x d y<+\infty$. Combining with (2.41) we deduce
>
> $$
> \limsup _{n \rightarrow+\infty} \frac{1}{n^{2}} \iint_{\triangle^{c}} g(x-y) d \mu_{n}(x) d \mu_{n}(y) \leq \iint_{\mathbb{R}^{d} \times \mathbb{R}^{d}} g(x-y) d \mu(x) d \mu(y)+o_{\eta}(1) .
> $$
>
> > [!note]- Source note
> > ${ }^{2}$ We will always use the notation $f_{U} f$ for the average of $f$ on $U$, that is $\frac{1}{|U|} \int_{U} f$.
>
> Also $\int V d \mu_{n} \rightarrow \int V d \mu$, since $V$ is continuous, $\mu_{n} \rightharpoonup \mu$, and $\mu_{n}$ and $\mu$ are supported in the same compact set, so in fact we have established that
>
> $$
> \limsup _{n \rightarrow+\infty} \frac{1}{n^{2}} H_{n}\left(\mu_{n}\right) \leq I(\mu)+o_{\eta}(1)
> $$
>
> and letting $\eta \rightarrow 0$ finally gives us the $\Gamma$-lim sup inequality, which concludes the proof. $\square$



**Remark 2.19**. Again we have not really used the fact that $g$ is a Coulombic kernel, rather we only used the fact that $g$ is monotone radial, positive in $B(0,1)$ and $\iint g(x-y) d x d y<\infty$. This shows that the result still holds for all such interaction kernels.

**Remark 2.20**. To prove the $\Gamma$-liminf relation, we have only used that $V$ is l.s.c. and bounded below. To prove the $\Gamma$-limsup relation, we have assumed that $V$ is continuous for convenience. In fact the construction works for more general $V$ ’s, for example it suffices to assume that $V$ continuous on the set where it is finite.

We next derive the consequence of the $\Gamma$-convergence Proposition 2.8 given by Proposition 2.6. In order to do so, we must prove the compactness of sequences with suitably bounded energy, as in Remark 2.7.

**Lemma 2.21**. Assume that $V$ satisfies (A1)-(A2). Let $\left\{\left(x_{1}, \ldots, x_{n}\right)\right\}_{n}$ be a sequence of configurations in $\left(\mathbb{R}^{d}\right)^{n}$, and let $\left\{\mu_{n}\right\}_{n}$ be the associated empirical measures (defined by $\mu_{n}=\frac{1}{n} \sum_{i=1}^{n} \delta_{x_{i}}$ ). Assume $\left\{\frac{1}{n^{2}} H_{n}\left(\mu_{n}\right)\right\}_{n}$ is a bounded sequence. Then the sequence $\left\{\mu_{n}\right\}_{n}$ is tight, and as $n \rightarrow \infty$, it converges weakly in $\mathcal{P}\left(\mathbb{R}^{d}\right)$ (up to extraction of a subsequence) to some probability measure $\mu$.

> [!proof]- Proof
> The proof is completely analogous to that of Lemma 2.10. First, by assumption, there exists a constant $C_{1}$ independent of $n$ such that $H_{n} \leq C_{1} n^{2}$, and in view of (2.37)-(2.39) we may write, for every $M>0$,
>
> $$
> \begin{aligned}
> & C_{1} \geq \iint(g(x-y) \wedge M) d \mu_{n}(x) d \mu_{n}(y)-\frac{M}{n}+\int V d \mu_{n} \\
> & \quad=\iint\left[g(x-y) \wedge M+\frac{1}{2} V(x)+\frac{1}{2} V(y)\right] d \mu_{n}(x) d \mu_{n}(y)-\frac{M}{n} .
> \end{aligned}
> $$
>
> In view of (2.9), given any constant $C_{2}>0$, we may find $M$ large enough and a compact set $K$ such that
>
> $$
> \min _{(K \times K)^{c}}\left[g(x-y) \wedge M+\frac{1}{2} V(x)+\frac{1}{2} V(y)\right]>C_{2} .
> $$
>
> The rest of the proof is virtually as in Lemma 2.10 $\square$



To conclude, we will make the assumptions on $V$ that ensure both the $\Gamma$ -convergence result Proposition 2.6 and the existence result Theorem 2.1 Since we assumed for simplicity that $V$ is continuous and finite, it suffices to assume (A2) to have (A1) and (A3).

With all the precedes, we may conclude with the following result, which goes back to Cho.

**Theorem 2.2** (Convergence of minimizers and minima of $H_{n}$ ). Assume that $V$ is continuous and satisfies (A2). Assume that for each $n,\left\{\left(x_{1}, \ldots, x_{n}\right)\right\}_{n}$ is a minimizer of $H_{n}$. Then,

$$
\frac{1}{n} \sum_{i=1}^{n} \delta_{x_{i}} \rightarrow \mu_{0} \text { in the weak sense of probability measures }
$$

where $\mu_{0}$ is the unique minimizer of $I$ as in Theorem 2.1, and

$$
\lim _{n \rightarrow+\infty} \frac{H_{n}\left(x_{1}, \ldots, x_{n}\right)}{n^{2}}=I\left(\mu_{0}\right) .
$$

> [!proof]- Proof
> Applying the $\Gamma$-limsup part of the definition of $\Gamma$-convergence, for example to $\mu_{0}$, ensures that $\limsup _{n \rightarrow+\infty} \frac{1}{n^{2}} \min H_{n}$ is bounded above (by $I\left(\mu_{0}\right)$ ), hence in particular sequences of minimizers of $H_{n}$ satisfy the assumptions of Lemma 2.21. It follows that, up to a subsequence, we have $\frac{1}{n} \sum_{i=1}^{n} \delta_{x_{i}} \rightarrow \mu$ for some $\mu \in \mathcal{P}\left(\mathbb{R}^{d}\right)$. By Propositions 2.6 and 2.8, $\mu$ must minimize $I$, hence, in view of Theorem 2.1, it must be equal to $\mu_{0}$. This implies that the convergence must hold along the whole sequence. We also get (2.48) from Proposition 2.6. $\square$



In the language of statistical mechanics or mean field theory, this result gives the mean-field behavior or average behavior of ground states, and the functional $I$ is called the mean-field energy functional. It tells us that points distribute themselves macroscopically according to the probability law $\mu_{0}$ as their number tends to $\infty$, and we have the leading order asymptotic expansion of the ground state energy

$$
\min H_{n} \sim n^{2} \min I .
$$

This is not very precise in the sense that it tells us nothing about the precise patterns they follow. Understanding this is the object of the following chapters.

### 2.5 Linking the equilibrium measure with the obstacle problem

In Section 2.3 we described the characterization of the equilibrium measure minimizing $I$ via tools of potential theory. In this section, we return to this question and connect it instead to a well-studied problem in the calculus of variations called the obstacle problem. This connection is not very much emphasized in the literature. It is however mentioned in passing in SaTo and used intensively in HenMa with the point of view of \[Sak\]. It allows us to use PDE theory results, such as methods based on the maximum principle methods and regularity theory to obtain additional information on $\mu_{0}$.

### 2.5.1 Short presentation of the obstacle problem

The obstacle problem is generally formulated over a bounded domain $\Omega \in \mathbb{R}^{d}$ : given an $H^{1}(\Omega)$ function $\psi: \Omega \rightarrow \mathbb{R}$ (called the obstacle), which is nonpositive on $\partial \Omega$, find the function that achieves

$$
\min \left\{\int_{\Omega}|\nabla h|^{2}, h \in H_{0}^{1}(\Omega), h \geq \psi\right\} .
$$

For general background and motivation for this problem, see e.g. \[KS\], Fri, CaffKin.

Here the space $H_{0}^{1}(\Omega)$ is the Sobolev space of trace-zero functions which is the completion of $C_{c}^{1}(\Omega)$ ( $C^{1}$ functions with compact support in $\Omega$ ) under the $H^{1}$ -Sobolev norm $\|h\|_{H^{1}}=\|h\|_{L^{2}}+\|\nabla h\|_{L^{2}}$. The zero trace condition $h \in H_{0}^{1}(\Omega)$ may be replaced by different boundary conditions, e.g. a translation $h \in H_{0}^{1}(\Omega)+f$, where $f$ is a given function. Note that the minimization problem (2.49) is a convex minimization problem under a convex constraint, hence it has at most one minimizer (it is not too hard to show that the minimum is achieved, hence there actually is a unique minimizer).

An admissible function for (2.49) has two options at each point : to touch the obstacle or not (and typically uses both possibilities). If $h$ is the optimizer, the set $\{x \in \Omega \mid h(x)=\psi(x)$ q.e. $\}$ is closed and called the coincidence set or the contact set. It is unknown (part of the problem), and its boundary is called a "free boundary." The obstacle problem thus belongs to the class of so-called free-boundary problems, cf. \[Fri\].

Trying to compute the Euler-Lagrange associated to this problem by perturbing $h$ by a small function, one is led to two possibilities depending on whether $h=\psi$ or $h>\psi$. In a region where $h>\psi$, one can do infinitesimal variations of $h$ of the form $(1-t) h+t v$ with $v$, say, smooth (this still gives an admissible function, i.e. lying above the obstacle, as soon as $t$ is small enough) which shows that $\Delta h=0$ there (since the "functional" derivative of the Dirichlet energy is the Laplacian). In the set where $h=\psi$, only variations of the same form $(1-t) h+t v$ but with $v \geq \psi$ (equivalent to $v \geq h$ there!) and $t \geq 0$ provide admissible functions, and this only leads to an inequality $-\Delta h \geq 0$ there. These two pieces of information can be grouped in the following more compact form:

$$
\text { for all } v \text { in } H_{0}^{1} \text { such that } v \geq \psi \text { q.e., } \int_{\Omega} \nabla h \cdot \nabla(v-h) \geq 0 \text {. }
$$

This relation is called a variational inequality, and it uniquely characterizes the solution to (2.49), in particular the coincidence set is completely determined as part of the solution.

In Fig. 2.2 below, we describe a few instances of solutions to one-dimensional obstacle problems, and in Fig. 2.3 to higher dimensional obstacle problems.

![Figure 1](<https://cdn.mathpix.com/cropped/2dc3ac62-ec3d-49f7-8ef7-ddd579cb3e1e-033.jpg?height=687&width=838&top_left_y=565&top_left_x=487>)

Figure 2.2. The coincidence set for a one-dimensional obstacle problem

![Figure 1](<https://cdn.mathpix.com/cropped/2dc3ac62-ec3d-49f7-8ef7-ddd579cb3e1e-033.jpg?height=635&width=778&top_left_y=1441&top_left_x=631>)

Figure 2.3. A higher-dimensional obstacle problem

The regularity theory of the solutions to obstacle problems and of their coincidence sets has been developed for many years, culminating with the work of

Caffarelli (for a review see Caff). This sophisticated PDE theory shows, for example, that the solution $h$ is as regular as $\psi$ up to $C^{1,1}$ \[Fre\]. The boundary $\partial \Sigma$ of the coincidence set is $C^{1, \alpha}$ except for cusps \[Caff\]. These are points of $\partial \Sigma$ at which, locally, the coincidence set can fit in the region between two parallel planes separated by an arbitrarily small distance (the smallness of the neighborhood depends of course on this desired distance). Fig. 2.4 gives examples of coincidence sets, one regular one, and one with cusps.

![Figure 1](<https://cdn.mathpix.com/cropped/2dc3ac62-ec3d-49f7-8ef7-ddd579cb3e1e-034.jpg?height=320&width=1109&top_left_y=790&top_left_x=592>)

Figure 2.4. Examples of coincidence sets

Moreover, if $\psi$ is $C^{1,1}$, since $\nabla h$ is continuous, the graph of $h$ must leave the coincidence set tangentially. This formally leads to the following system of equations, where $\omega$ denotes the coincidence set :

$$
\begin{cases}-\Delta h=0 & \text { in } \Omega \backslash \omega \\ h=\psi & \text { in } \omega \\ \frac{\partial h}{\partial \nu}=\frac{\partial \psi}{\partial \nu} & \text { on } \partial \omega \\ h=0 & \text { on } \Omega .\end{cases}
$$

This relation cannot be made rigorous in all cases, because $\omega$ is not an open domain, however it gives the right intuition and is correct when $\omega$ is nice enough. Note that on the boundary of $\Omega \backslash \omega$ we must have a Dirichlet condition $h=\psi$, together with a Neumann condition $\frac{\partial h}{\partial \nu}=\frac{\partial \psi}{\partial \nu}$. These two boundary conditions make what is called an overdetermined problem and this overdetermination explains why there is only one possible coincidence set.

### 2.5.2 Connection between the two problems

The problem we examined, that of the minimization of $I$, is phrased in the whole space, and not in a bounded domain. While the minimization problem (2.49) may not have a meaning over all $\mathbb{R}^{d}$ (because the integral might not converge), the corresponding variational inequality (2.50) can still be given a meaning over $\mathbb{R}^{d}$ as follows : given $\psi \in H_{\text {loc }}^{1}\left(\mathbb{R}^{d}\right)$ solve for $h$ such that

$$
h \geq \psi \text { q.e. and } \forall v \in \mathcal{K}, \quad \int_{\mathbb{R}^{d}} \nabla h \cdot \nabla(v-h) \geq 0
$$

where

$$
\mathcal{K}=\left\{H_{\text {loc }}^{1}\left(\mathbb{R}^{d}\right) \text { such that } v-h \text { has bounded support and } v \geq \psi \text { q.e. }\right\} .
$$

Solving this is in fact equivalent to the statement that for every $R>0, h$ is the unique solution to

$$
\min \left\{\int_{B_{R}}|\nabla v|^{2}, v \in H^{1}\left(B_{R}\right), v-h \in H_{0}^{1}\left(B_{R}\right), v \geq \psi \text { in } B_{R}\right\},
$$

which replaces (2.49). The problem (2.51) is easily seen to have a unique solution : if there are two solutions $h_{1}$ and $h_{2}$ it suffices to apply (2.51) for $h_{1}$, with $h_{2}$ as a test-function, and then reverse the roles of the two and add the two relations to obtain $h_{1}=h_{2}$.

Let us now compare the two problems side by side : Equilibrium measure. $\mu_{0}$ is characterized by the relations

$$
\left\{\begin{array}{l}
h^{\mu_{0}}+\frac{V}{2} \geq c \quad \text { quasi everywhere } \\
h^{\mu_{0}}+\frac{V}{2}=c \quad \text { q.e. in the support of } \mu_{0} .
\end{array}\right.
$$

## Obstacle problem.

$$
\begin{cases}h \geq \psi & \text { q.e. } \\ h=\psi & \text { q.e. in the coincidence set }\end{cases}
$$

It is then not surprising to expect a correspondence between the two settings, once one chooses the obstacle to be $\psi=c-\frac{V}{2}$.

**Proposition 2.22** (Equivalence between the minimization of $I$ and the obstacle problem). Assume $d \geq 2, V$ is continuous and satisfies (A2). If $\mu_{0}$ is the equilibrium measure associated to the potential $V$ as in Theorem 2.1, then its potential $h^{\mu_{0}}$, as defined in (2.16), is the unique solution to the obstacle problem with obstacle $\psi=c-\frac{V}{2}$ in the sense of (2.51). If in addition $V \in C^{1,1}$ then $\mu_{0}=\left(\frac{1}{2} \Delta V\right) \mathbf{1}_{\omega}$.

Note that the converse might not be true, because a solution of the obstacle problem can fail to provide a probability measure, however it does in general when shifting $c$ appropriately.

When one works on a bounded domain, this result can be obtained by observing that the problem of minimizing $I$ and that of minimizing (2.49) are essentially convex duals of each other (see Bre BrSer ). When working in an infinite domain, the correspondence is probably folklore and could also be worked out by convex duality, but we were not able to find it completely written in the literature, except for \[HenMa\] who follow a slightly different formulation. Here, for the proof, we follow the approach of \[ASZ\] where the result is established in dimension 2 for the particular case of $V$ quadratic (but with more general constraints), the adaptation to any dimension and to general $V$ ’s is not difficult.

> [!proof]- Proof
> Step 1. We show that $\nabla h^{\mu_{0}}$ is in $L_{\text {loc }}^{2}\left(\mathbb{R}^{d}, \mathbb{R}^{d}\right)$. It is a consequence of the fact that $I\left(\mu_{0}\right)<\infty$ hence, in view of the assumptions on $V, \iint g(x-$ $y) d \mu_{0}(x) d \mu_{0}(y)$. In the case $d \geq 3$, it can be proven that this implies $\nabla h^{\mu_{0}} \in$ $L^{2}\left(\mathbb{R}^{d}\right)$ for example by using the Fourier transform, first approximating $\mu_{0}$ by smooth measures, and combining Corollary 5.10 and Theorem 7.9 in LiLo\].
>
> In the case $d=2$, we need to consider a reference probability measure $\bar{\mu}$ for which $h^{\bar{\mu}}$ is $C_{\text {loc }}^{1}\left(\mathbb{R}^{2}\right)$. It suffices to consider for example $\bar{\mu}=\frac{1}{\pi} \mathbf{1}_{B_{1}}$, the circle law, for which $h^{\bar{\mu}}$ is radial and can be computed explicitly. Then, let us consider $\rho=\mu_{0}-\bar{\mu}$. Using the fact that $\int d \rho=0, \rho$ is compactly supported, and $\iint g(x-$ $y) d \mu(x) d \mu(y)<\infty$ holds for both $\mu=\mu_{0}$ and $\mu=\bar{\mu}$, we have the following statement
>
> $$
> \iint_{\mathbb{R}^{2} \times \mathbb{R}^{2}}-\log |x-y| d \rho(x) d \rho(y)=\frac{1}{2 \pi} \int_{\mathbb{R}^{2}}\left|\nabla h^{\rho}(x)\right|^{2} d x,
> $$
>
> where $h^{\rho}(x)=\int g(x-y) d \rho(y)$. Indeed, in the proof of \[SaTo, Lemma 1.8\] it is shown that
>
> $$
> \int_{\mathbb{R}^{2}} \int_{\mathbb{R}^{2}}-\log |x-y| d \rho(x) d \rho(y)=\frac{1}{2 \pi} \int_{\mathbb{R}^{2}}\left(\int_{\mathbb{R}^{2}} \frac{1}{|x-y|} d \rho(y)\right)^{2} d x
> $$
>
> and (2.54) follows, since $\int_{\mathbb{R}^{2}} \frac{(x-y) d \rho(y)}{|x-y|^{2}}=-\nabla h^{\rho}(x)$ in the distributional sense. This shows that $\nabla h^{\rho} \in L^{2}\left(\mathbb{R}^{2}\right)$ and thus, since $h^{\bar{\mu}}$ is $C_{\text {loc }}^{1}\left(\mathbb{R}^{2}\right)$, we deduce that $\nabla h^{\mu_{0}}=\nabla h^{\rho}+\nabla h^{\bar{\mu}}$ is also in $L_{\text {loc }}^{2}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)$, as desired.
>
> Step 2. Let $v$ be admissible in (2.51), i.e belong to $\mathcal{K}$, and set $\varphi=v-h^{\mu_{0}}$. If $\varphi$ is smooth and compactly supported, then
>
> $$
> \int_{\mathbb{R}^{d}} \nabla h^{\mu_{0}} \cdot \nabla\left(v-h^{\mu_{0}}\right)=c_{d} \int_{\mathbb{R}^{d}} \varphi d \mu_{0} \geq 0 .
> $$
>
> Indeed, by (2.15), we know that $h^{\mu_{0}}=\psi$ q.e. in the support of $\mu_{0}$ and by assumption $v \geq \psi$ q.e. in $\mathbb{R}^{d}$. Hence $\varphi$ is q.e. nonnegative on the support of $\mu_{0}$ and the inequality (2.55) follows, since $\mu_{0}$ does not charge sets of zero capacity. To obtain (2.55) for any $v \in \mathcal{K}$, it suffices to show that the subset of $\mathcal{K}$ consisting of $v$ ’s for which $v-h^{\mu_{0}}$ is smooth and compactly supported is dense in $\mathcal{K}$ for the topology of $H^{1}$. Fix some $v$ in the admissible set and $R>1$ such that $v-h^{\mu_{0}}$ is supported in $B_{R / 2}$. Let $\eta_{\varepsilon}$ be a standard mollifier and $\chi_{R}$ a smooth function supported in $B_{2 R}$ with $0 \leq \chi_{R} \leq 1$ and $\chi_{R} \equiv 1$ in $B_{R}$. One may check that
>
> $$
> v_{\varepsilon, \delta}=h^{\mu_{0}}+\left(v-h^{\mu_{0}}\right) * \eta_{\varepsilon} \delta \chi_{R}
> $$
>
> satisfies that $v_{\varepsilon, \delta}-h^{\mu_{0}}$ is smooth and approximates $v$ arbitrarily well in $H^{1}$ when $\delta$ is small enough, and is $\geq \psi$ when $\varepsilon$ is chosen small enough relative to $\delta$. This concludes the proof of (2.55).
>
> Step 3. We prove the statements about $\mu_{0}$. First, since the coincidence set $\omega$ is closed, its complement is open, and the function $h^{\mu_{0}}$ is harmonic on that set. One can note also that in view of (2.15) and the definition of the coincidence set $\omega$, the support of $\mu_{0}$ is included in $\omega$ up to a set of capacity 0.
>
> If we assume that $V \in C_{\text {loc }}^{1,1}$, then by Frehse’s regularity theorem mentioned above, it follows that $h^{\mu_{0}}$ is also $C_{\text {loc }}^{1,1}$. In particular $h^{\mu_{0}}$ is continuous, and so is $V$, so the relations (2.15) hold pointwise and not only q.e. This means that we have
>
> $$
> h^{\mu_{0}}+\frac{1}{2} V=c \quad \text { on } \omega
> $$
>
> and $\operatorname{Supp}\left(\mu_{0}\right) \subset \omega$. Also $C_{\text {loc }}^{1,1}=W_{\text {loc }}^{2, \infty}$ hence $\Delta h^{\mu_{0}}$ and $\Delta V$ both make sense as $L_{\text {loc }}^{\infty}$ functions, and it suffices to determine $\mu_{0}$ up to sets of measure 0. We already know that $\mu_{0}=0$ in the complement of $\omega$ since $h^{\mu_{0}}$ is harmonic there, and it suffices to determine it in $\stackrel{\circ}{\omega}$. But taking the Laplacian on both sides of (2.56), since $\mu_{0}=-\frac{1}{c_{d}} \Delta h^{\mu_{0}}$, one finds
>
> $$
> \mu_{0}=\frac{1}{2 c_{d}} \Delta V \text { in } \stackrel{\circ}{\omega},
> $$
>
> and the results follows. $\square$



By definition of $\zeta$ (2.36), we have that

$$
\left\{x \in \mathbb{R}^{d} \mid \zeta(x)=0\right\}=\omega .
$$

Since $\mu_{0}$ is a compactly supported probability measure, we have that $h^{\mu_{0}}=\int g(x-$ $y) d \mu_{0}(y)$ asymptotically behaves like $g(x)$ as $|x| \rightarrow \infty$. Since $h^{\mu_{0}}+\frac{1}{2} V=c$ q.e. in $\omega$ and since (A2) holds, it follows that $\omega$ must be a bounded, hence compact, set.

We have seen that $\omega$ contains, but is not always equal to, the support of $\mu_{0}$. The latter is called the droplet in \[HenMa\], where similar results to this proposition are established. There, it is also discussed how $\operatorname{Supp}\left(\mu_{0}\right)$ differs from $\omega$ (they are equal except at "shallow points", cf. definition there).

**Remark 2.23** (Note on dimension one). For $d=1$ and $g=-\log |\cdot|$, as seen before $h^{\mu_{0}}$ solves

$$
-\Delta^{1 / 2} h^{\mu_{0}}=c_{1} \mu_{0},
$$

and the equivalent of the obstacle problem is instead a fractional obstacle problem for which a good theory also exists \[CSS\]. One could also write the analogue of Proposition 2.22

We have seen how the correspondence between the minimization of $I$ and the obstacle problem thus allows, via the regularity theory of the obstacle problem, to identify the equilibrium measure in terms of $V$ when the former is regular enough. The known techniques on the obstacle problem Caff also allow for example to analyze the rate at which the solution leaves the obstacle (they say it is subquadratic), which gives us information on the size of the function $\zeta$, defined in (2.36).

### 2.6 Large deviations for the Coulomb gas with temperature

At this point, we know the $\Gamma$-convergence of $\frac{1}{n^{2}} H_{n}$ and its consequence, Theorem 2.2 for ground states of the Coulomb gas. In this section, we turn for the first time to states with temperature and derive rather easy consequences of the previous sections on the Gibbs measure, which we recall is defined by

$$
d \mathbb{P}_{n, \beta}\left(x_{1}, \ldots, x_{n}\right):=\frac{1}{Z_{n, \beta}} e^{-\frac{\beta}{2} H_{n}\left(x_{1}, \ldots, x_{n}\right)} d x_{1} \ldots d x_{n}
$$

with

$$
Z_{n, \beta}=\int e^{-\frac{\beta}{2} H_{n}\left(x_{1}, \ldots, x_{n}\right)} d x_{1} \ldots d x_{n}
$$

Pushing $\mathbb{P}_{n, \beta}$ forward by the map $\left(x_{1}, \ldots, x_{n}\right) \mapsto \frac{1}{n} \sum_{i=1}^{n} \delta_{x_{i}}$, we may view it as a probability measure on $\mathcal{P}\left(\mathbb{R}^{d}\right)$, called the Gibbs measure at (inverse) temperature $\beta$. Note that considering $\beta$ that depends on $n$ can correspond to other temperature regimes (very high or very low temperatures) and is also interesting.

Formally, taking $\beta=+\infty$ above reduces to the study to the minimizers of $H_{n}$, whose behavior when $n \rightarrow+\infty$ we already established (weak convergence of the empirical measure to the equilibrium measure $\mu_{0}$ ). For $\beta<+\infty$ we will see that the behavior of a "typical" configuration" $\left(x_{1}, \ldots, x_{n}\right)$ under the measure $\mathbb{P}_{n, \beta}$ is not very different, and we can even characterize the probability of observing a "non-typical" configuration. The sense given to "typical" and "non-typical" will be that of the theory of large deviations, which we first briefly introduce. For more reference, one can see the textbooks \[DenH, DS , DZ.

**Definition 2.24** (Rate function). Let $X$ be a metric space (or a topological space). A rate function is a l.s.c. function $I: X \rightarrow[0,+\infty]$, it is called a "good rate function" if its sub-level sets $\{x, I(x) \leq \alpha\}$ are compact (see Remark 2.2).

**Definition 2.25** (Large deviations). Let $\left\{P_{n}\right\}_{n}$ be a sequence of Borel probability measures on $X$ and $\left\{a_{n}\right\}_{n}$ a sequence of positive real numbers diverging to $+\infty$. Let also $I$ be a (good) rate function on $X$. The sequence $\left\{P_{n}\right\}_{n}$ is said to satisfy a large deviation principle (LDP) at speed $a_{n}$ with (good) rate function $I$ if for every Borel set $E \subset X$ the following inequalities hold :

$$
-\inf _{\stackrel{\circ}{E}} I \leq \liminf _{n \rightarrow+\infty} \frac{1}{a_{n}} \log P_{n}(E) \leq \limsup _{n \rightarrow+\infty} \frac{1}{a_{n}} \log P_{n}(E) \leq-\inf _{\bar{E}} I
$$

where $\stackrel{\circ}{E}$ (resp. $\bar{E}$ ) denotes the interior (resp. the closure) of $E$ for the topology of $X$.

Formally, it means that $P_{n}(E)$ should behave roughly like $e^{-a_{n} \inf _{E} I}$. The rate function $I$ is the rate of exponential decay of the probability of rare events, and the events with larger probability are the ones on which $I$ is smaller.

**Remark 2.26**. At first sight, Definition 2.25 looks very close to the $\Gamma$-convergence

$$
\frac{\log p_{n}}{a_{n}} \stackrel{\Gamma}{\rightarrow}-I
$$

where $p_{n}$ is the density of the measure $P_{n}$. However, in general there is no equivalence between the two concepts. For example, in order to estimate the quantity

$$
\log P_{n}(E)=\log \int_{E} p_{n}(x) d x
$$

it is not sufficient to know the asymptotics of $p_{n}$, one really also needs to know the size of the volume element $\int_{E} d x$, which plays a large role in large deviations and usually comes up as an entropy term. There are however some rigorous connections between $\Gamma$-convergence and LDP (see \[Mar\]).

We will need an additional assumption on $V$ : (A4) There exists $\alpha>0$ such that

$$
\int_{\mathbb{R}^{d}} e^{-\alpha V(x)} d x<+\infty .
$$

We will also keep the other assumptions that $V$ is continuous and (A2) holds, which ensure the existence of the equilibrium measure $\mu_{0}$, and the $\Gamma$-convergence of $\frac{H_{n}}{n^{2}}$ to $I$. In dimension $d=2$, the growth assumption (A2) $\frac{V}{2}-\log \rightarrow+\infty$ ensures that the condition (A4) is also satisfied, however in dimension $d \geq 3$ we need to assume (2.62), which is a slight strengthening of (A2), in order to avoid very slow divergence of $V$ such as $V(x) \sim \log \log x$ at infinity. Note in particular that (A4) ensures that the integral in (2.59) is convergent, hence $Z_{n, \beta}$ well-defined, as soon as $n$ is large enough.

We may now state the LDP for the Gibbs measure associated to the Coulomb gas Hamiltonian. This result is due to PeHi (in dimension 2), BG (in dimension 1) and BZ (in dimension 2) for the particular case of a quadratic potential (and $\beta=2$ ), see also \[Ber\] for results in a more general (still determinantal) setting of multidimensional complex manifolds. CGZ recently treated more general singular $g$ ’s and $V$ ’s. We present here the proof for the Coulomb gas in any dimension and general potential, which is not more difficult.

**Theorem 2.3** (Large deviations principle for the Coulomb gas at speed $n^{2}$ ). Assume $V$ is continuous and satisfies (A2) and (A4). For any $\beta>0$, the sequence $\left\{\mathbb{P}_{n, \beta}\right\}_{n}$ of probability measures on $\mathcal{P}\left(\mathbb{R}^{d}\right)$ satisfies a large deviations principle at speed $n^{2}$ with good rate function $\frac{\beta}{2} \hat{I}$ where $\hat{I}=I-\min _{\mathcal{P}\left(\mathbb{R}^{d}\right)} I=I-I\left(\mu_{0}\right)$. Moreover

$$
\lim _{n \rightarrow+\infty} \frac{1}{n^{2}} \log Z_{n, \beta}=-\frac{\beta}{2} I\left(\mu_{0}\right)=-\frac{\beta}{2} \min _{\mathcal{P}\left(\mathbb{R}^{d}\right)} I .
$$

Here of course, the underlying topology is still that of weak convergence on $\mathcal{P}\left(\mathbb{R}^{d}\right)$.

The heuristic reading of the LDP is that

$$
\mathbb{P}_{n, \beta}(E) \approx e^{-\frac{\beta}{2} n^{2}\left(\min _{E} I-\min I\right)} .
$$

As a consequence, the only likely configurations of points (under $\mathbb{P}_{n, \beta}$ ) are those for which the empirical measures $\mu_{n}=\frac{1}{n} \sum_{i=1}^{n} \delta_{x_{i}}$ converge to $\mu=\mu_{0}$, for otherwise $I(\mu)>I\left(\mu_{0}\right)$ by uniqueness of the minimizer of $I$, and the probability decreases exponentially fast according to (2.64). Thus, $\mu_{0}$ is not only the limiting distribution of minimizers of $H_{n}$, but also the limiting distribution for all "typical" (or likely) configurations, at finite temperature. Moreover, we can estimate the probability under $\mathbb{P}_{n, \beta}$ of the "non-typical" configurations and see that it has exponential decay at speed $n^{2}$. Recall that the cases of the classic random matrix ensembles GOE, GUE and Ginibre correspond respectively to $d=1, \beta=1,2$ and $V(x)=x^{2}$, and $d=2, \beta=2$, and $V(x)=|x|^{2}$. The corresponding equilibrium measures were given in Example 2 above. As a consequence of Theorem 2.3, we have a proof - modulo the fact that their laws are given by (1.15), (1.13) - that the distribution of eigenvalues (more precisely the spectral or empirical measure) has to follow Wigner’s semi-circle law $\mu_{0}=\frac{1}{2 \pi} \sqrt{4-x^{2}} \mathbf{1}_{|x|<2}$ for the GUE and GOE, and the circle law $\mu_{0}=\frac{1}{\pi} \mathbf{1}_{B_{1}}$ for the Ginibre ensemble, in the sense of the LDP (which is in fact stronger than just establishing these laws). These are the cases originally treated in PeHi, BZ, BG.

In addition, knowing the partition function $Z_{n, \beta}$ is important because it gives access to many physical quantities associated to the system (for e.g. by differentiating $Z_{n, \beta}$ with respect to $\beta$ yields the average energy, etc), see statistical mechanics textbooks such as \[Huan\]. In particular $-\frac{2}{\beta} \log Z_{n, \beta}$ in our context is physically the free energy of the system, and the existence of a limit for $\frac{1}{n} \log Z_{n, \beta}$ (or for the free energy per particle) is called the existence of thermodynamic limit. For the one-dimensional log gas, the value of $Z_{n, \beta}$ is known explicitly for all $\beta>0$ when $V(x)=x^{2}$ via the exact computation of the integral in (2.59), which uses so-called Selberg integrals (see e.g. \[Me\]). For more general $V$ ’s an expansion in $n$ to any order is also known BoGui. In dimension 2 however, no equivalent of the Selberg integral exists and the exact value of $Z_{n, \beta}$ is only known for the Ginibre case $\beta=2$ and $V(x)=|x|^{2}$ (there are a few other exceptions). In dimension $d \geq 3$, we know of no such explicit computation or expansion.

> [!proof]- Proof of the theorem
> The intuition behind the LDP might be that since the sequence $\frac{1}{n^{2}} H_{n} \Gamma$-converges to $I$, we should have
>
> $$
> \mathbb{P}_{n, \beta} \approx \frac{1}{Z_{n}} e^{-\frac{\beta}{2} n^{2} I}
> $$
>
> however such an approach is too naive to work directly, for the reasons explained in Remark 2.26. We will use the $\Gamma$-convergence result in a more precise way, also estimating the size of the appropriate sets in configuration space.
>
> Step 1. We first prove the large deviations upper bound, that is :
>
> $$
> \limsup _{n \rightarrow+\infty} \frac{\log \mathbb{P}_{n, \beta}(E)}{n^{2}} \leq-\inf _{\bar{E}} \hat{I}
> $$
>
> up to an estimate on $\log Z_{n, \beta}$, then we will turn to the proof of the lower bound and get in passing the missing estimate on $\log Z_{n, \beta}$.
>
> Let us define $\widehat{H}_{n}\left(x_{1}, \ldots, x_{n}\right)=H_{n}\left(x_{1}, \ldots, x_{n}\right)-\sqrt{n} \sum_{i=1}^{n} V\left(x_{i}\right)$. This amounts to changing $V$ to $\left(1-\frac{1}{\sqrt{n}}\right) V$ in the definition of $H_{n}$. Of course, $\frac{\widehat{H}_{n}}{n^{2}}$ still $\Gamma$-converges to $I$, by the same proof as Proposition 2.8. We want to show that
>
> $$
> \liminf _{n \rightarrow+\infty} \inf _{E} \frac{\widehat{H}_{n}}{n^{2}} \geq \inf _{\bar{E}} I .
> $$
>
> We may assume that the left-hand side is finite, otherwise there is nothing to prove. Upon passing to a subsequence, suppose that $\mu_{n}=\frac{1}{n} \sum_{i=1}^{n} \delta_{x_{i}}$ is a minimizer (or almost minimizer) of $\widehat{H_{n}}$ on $E$, more precisely satisfies
>
> $$
> \lim _{n \rightarrow+\infty} \frac{\widehat{H}_{n}\left(\mu_{n}\right)}{n^{2}}=\liminf _{n \rightarrow+\infty} \inf _{E} \frac{\widehat{H}_{n}}{n^{2}} .
> $$
>
> By applying Lemma 2.21 (applied to $\widehat{H_{n}}$ instead of $H_{n}$ but this induces no change), the sequence $\left\{\mu_{n}\right\}_{n}$ is tight and has a subsequence which converges to some $\mu$ in the sense of weak convergence in $\mathcal{P}\left(\mathbb{R}^{d}\right)$. Then by the $\Gamma$-convergence of $\frac{\widehat{H}_{n}}{n^{2}}$ to $I$, it follows that
>
> $$
> \liminf _{n \rightarrow+\infty} \frac{\widehat{H}_{n}\left(\mu_{n}\right)}{n^{2}} \geq I(\mu) \geq \inf _{\bar{E}} I
> $$
>
> and (2.66) is proven. In particular, (2.66) implies that $\frac{1}{n^{2}} \widehat{H}_{n} \geq \inf _{\bar{E}} I+o(1)$ on $E$, the $o(1)$ being uniform on $E$. Inserting this inequality into the definition of $\mathbb{P}_{n, \beta}$, one gets
>
> $$
> \begin{aligned}
> \mathbb{P}_{n, \beta}(E) \leq \frac{1}{Z_{n, \beta}} \int e^{-\frac{\beta}{2} n^{2} \inf _{\bar{E}} I+o\left(n^{2}\right)} & e^{-\frac{\beta}{2} \sqrt{n} \sum_{i=1}^{n} V\left(x_{i}\right)} d x_{1} \ldots d x_{n} \\
> & =\frac{1}{Z_{n, \beta}} e^{-\frac{\beta}{2} n^{2}\left(\inf _{\bar{E}} I+o(1)\right)}\left(\int_{\mathbb{R}^{d}} e^{-\frac{\beta}{2} \sqrt{n} V(x)} d x\right)^{n} .
> \end{aligned}
> $$
>
> The last integral in the right-hand side is bounded by a constant for $n$ large enough by the assumption (A4). Hence, taking the logarithm of both sides, we find
>
> $$
> \log \mathbb{P}_{n, \beta}(E) \leq-\log Z_{n, \beta}-\frac{\beta}{2} n^{2} \inf _{\bar{E}} I+o\left(n^{2}\right)+O(n) \quad \text { as } n \rightarrow+\infty,
> $$
>
> and the lim sup of (2.68) when $n \rightarrow+\infty$ gives, for each $E \subset \mathcal{P}\left(\mathbb{R}^{d}\right)$
>
> $$
> \limsup _{n \rightarrow+\infty} \frac{1}{n^{2}} \log \mathbb{P}_{n, \beta}(E) \leq \limsup _{n \rightarrow+\infty}\left(-\frac{1}{n^{2}} \log Z_{n, \beta}\right)-\frac{\beta}{2} \inf _{\bar{E}} I .
> $$
>
> This is not exactly the large deviations upper bound relation, because we cannot yet bound the term $-\frac{1}{n^{2}} \log Z_{n, \beta}$. However, by taking $E$ to be the whole space $\mathcal{P}\left(\mathbb{R}^{d}\right)$ in (2.68), we already get that
>
> $$
> \frac{1}{n^{2}} \log Z_{n, \beta} \leq-\frac{\beta}{2} I\left(\mu_{0}\right)+o(1) \quad \text { as } \quad n \rightarrow+\infty .
> $$
>
> Step 2. We prove the large deviations lower bound. Let $\mu$ be in the interior $\stackrel{\circ}{E}$. By the $\Gamma$-lim sup result of Proposition 2.8, there exists a sequence of $n$-tuples $\left(x_{1}, \ldots, x_{n}\right)$ such that the empirical measures $\frac{1}{n} \sum_{i=1}^{n} \delta_{x_{i}}$ converges weakly to $\mu$ and
>
> $$
> \limsup _{n \rightarrow+\infty} \frac{H_{n}}{n^{2}}\left(x_{1}, \ldots, x_{n}\right) \leq I(\mu) .
> $$
>
> Moreover, in the construction for the $\Gamma$-limsup made in Step 2 of the proof of Proposition 2.8, the balls $B\left(x_{i}, \frac{4 \lambda}{n^{1 / d}}\right)$ were disjoint. Consequently, if $\left(y_{1}, \ldots, y_{n}\right)$ is such that for each $i=1 \ldots n$, the point $y_{i}$ is in the (Euclidean) ball $B\left(x_{i}, \frac{\lambda}{n^{1 / d}}\right)$, then the same will hold with $2 \lambda$ instead of $4 \lambda$, and one can check that the proof carries through in the same way, yielding that the empirical measure $\frac{1}{n} \sum_{i=1}^{n} \delta_{y_{i}}$ converges weakly to $\mu$ and we have
>
> $$
> \limsup _{n+\infty} \frac{H_{n}}{n^{2}}\left(y_{1}, \ldots, y_{n}\right) \leq I(\mu) .
> $$
>
> This is helpful because it shows that there are configurations whose Hamiltonian is not too large (the upper bound (2.72) holds) and, as shown below, that these configurations occupy enough volume in phase space to contribute significantly to the partition function $Z_{n, \beta}$. Denote by $\mathcal{V}$ the set
>
> $$
> \mathcal{V}:=\bigcup_{\sigma \in \mathbb{S}_{n}} \prod_{i=1}^{n} B\left(x_{\sigma(i)}, \frac{\lambda}{n^{1 / d}}\right)
> $$
>
> where $\mathbb{S}_{n}$ is the set of all permutations of $\{1, \cdots, n\}$. Since the Hamiltonian $H_{n}$ is symmetric, it is invariant under the action of permutation of points in phase space. Thus, in view of (2.72), we have
>
> $$
> \limsup _{n+\infty} \max _{\mathcal{V}} \frac{H_{n}}{n^{2}} \leq I(\mu) .
> $$
>
> Moreover, for $n$ large enough the measures $\frac{1}{n} \sum_{i=1}^{n} \delta_{y_{i}}$ (with $\left(y_{1}, \ldots, y_{n}\right) \in \mathcal{V}$ ) are in $E$, because $\frac{1}{n} \sum_{i=1}^{n} \delta_{y_{i}}$ converges weakly to $\mu \in \stackrel{\circ}{E}$. Therefore, we may write
>
> $$
> \begin{aligned}
> \mathbb{P}_{n, \beta}(E) \geq \frac{1}{Z_{n, \beta}} \int_{\mathcal{V}} e^{-\frac{\beta}{2} H_{n}\left(x_{1}, \ldots, x_{n}\right)} d x_{1} \ldots d x_{n} & \\
> & \geq \frac{|\mathcal{V}|}{Z_{n, \beta}} e^{-\frac{\beta}{2}\left(n^{2} I(\mu)+o\left(n^{2}\right)\right)} \text { as } n \rightarrow+\infty .
> \end{aligned}
> $$
>
> We need to estimate the volume $|\mathcal{V}|$ of $\mathcal{V}$, and it is easy to see that (for a certain constant $C$ depending only on the dimension)
>
> $$
> |\mathcal{V}|=n!\left(\frac{C \lambda^{d}}{n}\right)^{n}
> $$
>
> hence
>
> $$
> \log |\mathcal{V}|=\log n!-n \log n+O(n)=O(n),
> $$
>
> where we used that, by Stirling’s formula, $\log n!=n \log n+O(n)$. Taking the logarithm of (2.75) and inserting (2.76), one gets
>
> $$
> \frac{1}{n^{2}} \log \mathbb{P}_{n, \beta}(E) \geq-\frac{1}{n^{2}} \log Z_{n, \beta}-\frac{\beta}{2} I(\mu)+o(1) .
> $$
>
> Since this is true for any $\mu \in \stackrel{\circ}{E}$, taking the supremum with respect to $\mu \in \stackrel{\circ}{E}$ and the $\liminf _{n \rightarrow+\infty}$ of (2.77) gives, for each $E \subset \mathcal{P}\left(\mathbb{R}^{d}\right)$ :
>
> $$
> \liminf _{n \rightarrow+\infty} \frac{1}{n^{2}} \log \mathbb{P}_{n, \beta}(E) \geq \liminf _{n \rightarrow+\infty}\left(-\frac{1}{n^{2}} \log Z_{n, \beta}\right)-\frac{\beta}{2} \inf _{\underset{E}{\circ}} I .
> $$
>
> Moreover, choosing $E=\mathcal{P}\left(\mathbb{R}^{d}\right)$ and $\mu=\mu_{0}$ in (2.77), we obtain
>
> $$
> \frac{\log Z_{n, \beta}}{n^{2}} \geq-\frac{\beta}{2} I\left(\mu_{0}\right)+o(1) .
> $$
>
> Combining the two inequalities (2.70) and (2.79) we get the second part of the theorem, that is the thermodynamic limit at speed $n^{2}$ :
>
> $$
> \lim _{n \rightarrow+\infty} \frac{\log Z_{n, \beta}}{n^{2}}=-\frac{\beta}{2} I\left(\mu_{0}\right)=-\frac{\beta}{2} \min _{\mathcal{P}\left(\mathbb{R}^{d}\right)} I .
> $$
>
> Finally, inserting (2.80) into (2.69) and (2.78) completes the proof of Theorem 2.3. $\square$



## 3 The next order behavior : splitting the Hamiltonian, first lower bound

In Chapter 2, we examined the leading order behavior of the Hamiltonian $H_{n}$ of the Coulomb gas, which can be summarized by :

- -  The minimal energy $\min H_{n}$ behaves like $n^{2} \min I$, where $I$ is the mean-field limit energy, defined on the set of probability measures of $\mathbb{R}^{d}$.

- -  If each $\left(x_{1}, \ldots, x_{n}\right)$ minimizes $H_{n}$, the empirical measures $\frac{1}{n} \sum_{i=1}^{n} \delta_{x_{i}}$ converge weakly to the unique minimizer $\mu_{0}$ of $I$, also known as Frostman’s equilibrium measure, which can be characterized via an obstacle problem.

- -  This behavior also holds when $\beta<+\infty$, except with a very small probability determined by a large deviation principle.

The following questions thus arise naturally :

- 1.  What lies beyond the term $n^{2} I\left(\mu_{0}\right)$ in the asymptotic expansion of $\min H_{n}$ as $n \rightarrow+\infty$ and in the expansion of the partition function $\log Z_{n, \beta}=$ $\frac{\beta}{2} n^{2} I\left(\mu_{0}\right)+o\left(n^{2}\right)$ ? Is the next term of order $n$ ?

- 2.  What is the optimal microscopic distribution of the points ?

To study these questions, we wish to zoom or blow-up the configurations by the factor $n^{1 / d}$ (the inverse of the typical distance between two points), so that the points are well-separated (typically with distance $O(1)$ ), and find a way of expanding the Hamiltonian to next order.

Henceforth, we will keep the same notation as in Chapter 2 and in this chapter we will make the following assumptions: $V$ is such that the unique Frostman equilibrium measure $\mu_{0}$ exists (for example, as we saw it suffices to require that $V$ is continuous and satisfies (A3)), and $\mu_{0}$ is absolutely continuous with respect to the Lebesgue measure, with a density $m_{0}(x)$ which is bounded above, or in $L^{\infty}\left(\mathbb{R}^{d}\right)$. By abuse of notation, we will often write $\mu_{0}(x)$ instead of $m_{0}(x)$.

The results we present originate in SS7, RouSe, but we follow in large part the simplified approach of \[PS\], which is also valid for more general interactions than Coulomb.

### 3.1 Expanding the Hamiltonian

The "splitting" of the Hamiltonian consists in an exact formula that separates the leading $\left(n^{2}\right)$ order term in $H_{n}$ from next order terms, by using the quadratic nature of the Hamiltonian.

The starting point is the following : given a configuration of points $\left(x_{1}, \ldots, x_{n}\right) \in$ $\left(\mathbb{R}^{d}\right)^{n}$, let us set $\nu_{n}=\sum_{i=1}^{n} \delta_{x_{i}}$ (which is not a probability measure anymore, but merely a purely atomic Radon measure). Since we expect $\frac{1}{n} \nu_{n}$ to converge to $\mu_{0}$, let us expand $\nu_{n}$ as

$$
\nu_{n}=n \mu_{0}+\left(\nu_{n}-n \mu_{0}\right) .
$$

The first term in the right-hand side gives the leading order, and the second one describes the fluctuation of $\nu_{n}$ around it. Note that in contrast to the equilibrium measure $\mu_{0}$ assumed to be a nice measure with a bounded density, the fluctuation $\nu_{n}-n \mu_{0}$ is still singular, with an atom at each point of the configuration.

Inserting the splitting (3.1) into the definition of $H_{n}$, one finds

$$
\begin{aligned}
H_{n}\left(x_{1}, \ldots, x_{n}\right) & =\sum_{i \neq j} g\left(x_{i}-x_{j}\right)+n \sum_{i=1}^{n} V\left(x_{i}\right) \\
& =\iint_{\Delta^{c}} g(x-y) d \nu_{n}(x) d \nu_{n}(y)+n \int V d \nu_{n} \\
& =n^{2} \iint_{\Delta^{c}} g(x-y) d \mu_{0}(x) d \mu_{0}(y)+n^{2} \int V d \mu_{0} \\
& +2 n \iint_{\Delta^{c}} g(x-y) d \mu_{0}(x) d\left(\nu_{n}-n \mu_{0}\right)(y)+n \int V d\left(\nu_{n}-n \mu_{0}\right) \\
& +\iint_{\Delta^{c}} g(x-y) d\left(\nu_{n}-n \mu_{0}\right)(x) d\left(\nu_{n}-n \mu_{0}\right)(y)
\end{aligned}
$$

We now recall that $\zeta$ was defined in (2.36) by

$$
\zeta=h^{\mu_{0}}+\frac{V}{2}-c=\int g(x-y) d \mu_{0}(y)+\frac{V}{2}-c
$$

and that $\zeta=0$ in $\Sigma$, the support of $\mu_{0}$ (with the assumptions we made, one can check that $\zeta$ is continuous, so the q.e. relation can be upgraded to everywhere).

With the help of this we may rewrite the medium line in the right-hand side of (3.2) as

$$
\begin{aligned}
& 2 n \iint_{\triangle^{c}} g(x-y) d \mu_{0}(x) d\left(\nu_{n}-n \mu_{0}\right)(y)+n \int V d\left(\nu_{n}-n \mu_{0}\right) \\
& \quad=2 n \int\left(h^{\mu_{0}}+\frac{V}{2}\right) d\left(\nu_{n}-n \mu_{0}\right)=2 n \int(\zeta+c) d\left(\nu_{n}-n \mu_{0}\right) \\
& \quad \quad=2 n \int \zeta d \nu_{n}-2 n^{2} \int \zeta d \mu_{0}+2 n c \int d\left(\nu_{n}-n \mu_{0}\right)=2 n \int \zeta d \nu_{n}
\end{aligned}
$$

The last equality is due to the facts that $\zeta \equiv 0$ on the support of $\mu_{0}$ and that $\nu_{n}$ and $n \mu_{0}$ have the same mass $n$. We also have to notice that since $\mu_{0}$ has a $L^{\infty}$ density with respect to the Lebesgue measure, it does not charge the diagonal △ (whose Lebesgue measure is zero) and we can include it back in the domain of integration. By that same argument, one may recognize in the first line of the right-hand side of (3.2), the quantity $n^{2} I\left(\mu_{0}\right)$, cf. (2.7).

We may thus rewrite (3.2) as

$$
\begin{aligned}
H_{n}\left(x_{1}, \ldots, x_{n}\right)=n^{2} I\left(\mu_{0}\right) & +2 n \sum_{i=1}^{n} \zeta\left(x_{i}\right) \\
& +\iint_{\triangle^{c}} g(x-y) d\left(\nu_{n}-n \mu_{0}\right)(x) d\left(\nu_{n}-n \mu_{0}\right)(y) .
\end{aligned}
$$

Note that this is an exact relation, valid for any configuration of points. The first term in the right-hand side gives the leading order, i.e. the energy of the equilibrium measure. In the second term, $\zeta$ plays the role of an effective confining potential, which is active only outside of $\Sigma$ (recall $\zeta \geq 0$, and $\zeta=0$ in $\Sigma$ ). The last term in the right-hand side is the most interesting, it measures the discrepancy between the diffuse equilibrium measure $\mu_{0}$ and the discrete empirical measure $\frac{1}{n} \nu_{n}$. It is an electrostatic (Coulomb) interaction between a "negatively charged background" $-n \mu_{0}$ and the $n$ positive discrete charges at the points $x_{1}, \ldots, x_{n}$. In the sequel, we will express this energy term in another fashion, and show that it is indeed a lower-order term.

To go further, we introduce $h_{n}$, the potential generated by the distribution of charges $\nu_{n}-n \mu_{0}$, defined by

$$
h_{n}:=g *\left(\nu_{n}-n \mu_{0}\right)=\int g(x-y) d\left(\nu_{n}-n \mu_{0}\right)(y) .
$$

In dimension $d \geq 2$ this is equivalent to

$$
h_{n}=-c_{d} \Delta^{-1}\left(\nu_{n}-n \mu_{0}\right),
$$

and in dimension 1 to

$$
h_{n}=-c_{1} \Delta^{-1 / 2}\left(\nu_{n}-n \mu_{0}\right) .
$$

Note that $h_{n}$ decays at infinity, because the charge distribution $\nu_{n}-n \mu_{0}$ is compactly supported and has zero total charge, hence, when seen from infinity behaves like a dipole. More precisely, $h_{n}$ decays like $\nabla g$ at infinity, that is $O\left(\frac{1}{r^{d-1}}\right)$ and its gradient $\nabla h_{n}$ decays like the second derivative $D^{2} g$, that is $O\left(\frac{1}{r^{d}}\right)$ (in dimension 1, like $1 / r$ and $1 / r^{2}$ ). Formally, using Green’s formula (or Stokes’ theorem) and the definitions, one would like to say that, at least in dimension $d \geq 2$,

$$
\begin{aligned}
\iint_{\triangle^{c}} g(x-y) d\left(\nu_{n}-n \mu_{0}\right)(x) d\left(\nu_{n}-n \mu_{0}\right) & (y)=\int h_{n} d\left(\nu_{n}-n \mu_{0}\right) \\
= & \int h_{n}\left(-\frac{1}{c_{d}} \Delta h_{n}\right) \approx \frac{1}{c_{d}} \int\left|\nabla h_{n}\right|^{2}
\end{aligned}
$$

This is the place where we really use for the first time in a crucial manner the Coulombic nature of the interaction kernel $g$. Such a computation allows to replace the sum of pairwise interactions of all the charges and "background" by an integral (extensive) quantity, which is easier to handle in some sense. However, (3.8) does not make sense because $\nabla h_{n}$ fails to be in $L^{2}$ due to the presence of Dirac masses. Indeed, near each atom $x_{i}$ of $\nu_{n}$, the vector-field $\nabla h_{n}$ behaves like $\nabla g$ and the integrals $\int_{B(0, \eta)}|\nabla g|^{2}$ are divergent in all dimensions. Another way to see this is that the Dirac masses charge the diagonal △ and so $\triangle^{c}$ cannot be reduced to the full space.

### 3.2 The truncation procedure and splitting formula

In this section we give a rigorous meaning to the formal computation (3.8) and thus to (3.4). We restrict for now to the case of $d \geq 2$. The case $d=1$ will be dealt with in the next section.

Given $\eta>0$, we truncate the potential $g$ by setting

$$
f_{\eta}(x)=\max (g(x)-g(\eta), 0) .
$$

We note that $\min (g, g(\eta))=g-f_{\eta}$, and observe that $f_{\eta}$ solves

$$
-\Delta f_{\eta}=c_{d}\left(\delta_{0}-\delta_{0}^{(\eta)}\right)
$$

where $\delta_{0}^{(\eta)}$ denotes the uniform measure of mass 1 on $\partial B(0, \eta)$. Indeed, it is clear that $-\Delta f_{\eta}-c_{d} \delta_{0}$ can only be supported on $\partial B(0, \eta)$ and has to be uniform since $f_{\eta}$ is radial. It then suffices to verify that it is a positive measure of mass 1, which is easily done by integrating against a test-function.

By analogy with (3.5)-(3.6), we may then define the truncated potential

$$
h_{n, \eta}(x)=h_{n}(x)-\sum_{i=1}^{n} f_{\eta}\left(x-x_{i}\right)
$$

and note that it solves

$$
-\Delta h_{n, \eta}=c_{d}\left(\sum_{i=1}^{n} \delta_{x_{i}}^{(\eta)}-n \mu_{0}\right) .
$$

This way, the truncation of the potential is simply equivalent to "smearing out" each Dirac charge uniformly onto the sphere of radius $\eta$ centered at the charge.

We then have the right quantity to make sense of (3.8), as shown by the following exact formula :

**Lemma 3.1**. Let $d \geq 2$, and $\mu_{0}$ be a measure with a bounded density. For any configuration of distinct points $\left(x_{1}, \ldots, x_{n}\right) \in\left(\mathbb{R}^{d}\right)^{n}, h_{n, \eta}$ being defined in (3.11), the following identity holds :

$$
\iint_{\triangle^{c}} g(x-y) d\left(\nu_{n}-n \mu_{0}\right)(x) d\left(\nu_{n}-n \mu_{0}\right)(y)=\lim _{\eta \rightarrow 0}\left(\frac{1}{c_{d}} \int_{\mathbb{R}^{d}}\left|\nabla h_{n, \eta}\right|^{2}-n g(\eta)\right) .
$$

> [!proof]- Proof
> Let us compute the right-hand side of this relation. Let us choose $R$ so that all the points are in $B(0, R-1)$ in $\mathbb{R}^{d}$, and $\eta$ small enough that $2 \eta<\min _{i \neq j}\left|x_{i}-x_{j}\right|$. We note that $f_{\eta}$ vanishes outside of $B(0, \eta)$ thus $h_{n, \eta}=h_{n}$ at distance $\geq \eta$ from the points. By Green’s formula and (3.11), we thus have
>
> $$
> \begin{aligned}
> \int_{B_{R}}\left|\nabla h_{n, \eta}\right|^{2}=\int_{\partial B_{R}} h_{n} & \frac{\partial h_{n}}{\partial \nu}-\int_{B_{R}} h_{n, \eta} \Delta h_{n, \eta} \\
> & =\int_{\partial B_{R}} h_{n} \frac{\partial h_{n}}{\partial \nu}+c_{d} \int_{B_{R}} h_{n, \eta}\left(\sum_{i=1}^{n} \delta_{x_{i}}^{(\eta)}-n \mu_{0}\right) .
> \end{aligned}
> $$
>
> In view of the decay of $h_{n}$ and $\nabla h_{n}$ at infinity mentioned above, the boundary integral tends to 0 as $R \rightarrow \infty$. We thus find
>
> $$
> \begin{aligned}
> \int_{\mathbb{R}^{d}}\left|\nabla h_{n, \eta}\right|^{2}=c_{d} & \int_{\mathbb{R}^{d}} h_{n, \eta}\left(\sum_{i=1}^{n} \delta_{x_{i}}^{(\eta)}-n \mu_{0}\right) \\
> & =c_{d} \int_{\mathbb{R}^{d}}\left(h_{n}-\sum_{i=1}^{n} f_{\eta}\left(x-x_{i}\right)\right)\left(\sum_{i=1}^{n} \delta_{x_{i}}^{(\eta)}-n \mu_{0}\right) .
> \end{aligned}
> $$
>
> Since $f_{\eta}\left(x-x_{i}\right)=0$ on $\partial B\left(x_{i}, \eta\right)=\operatorname{Supp}\left(\delta_{x_{i}}^{(\eta)}\right)$ and outside of $B\left(x_{i}, \eta\right)$, and since the balls $B\left(x_{i}, \eta\right)$ are disjoint by choice of $\eta$, we may write
>
> $$
> \int_{\mathbb{R}^{d}}\left|\nabla h_{n, \eta}\right|^{2}=c_{d} \int_{\mathbb{R}^{d}} h_{n}\left(\sum_{i=1}^{n} \delta_{x_{i}}^{(\eta)}-n \mu_{0}\right)-n c_{d} \int_{\mathbb{R}^{d}} \sum_{i=1}^{n} f_{\eta}\left(x-x_{i}\right) \mu_{0} .
> $$
>
> Let us now use (temporarily) the notation $h_{n}^{i}(x)=h_{n}(x)-g\left(x-x_{i}\right)$ (for the potential generated by the distribution bereft of the point $x_{i}$ ). The function $h_{n}^{i}$ is regular near $x_{i}$, hence $\int h_{n}^{i} \delta_{x_{i}}^{(\eta)} \rightarrow h_{n}^{i}\left(x_{i}\right)$ as $\eta \rightarrow 0$. It follows that
>
> $$
> \begin{aligned}
> & c_{d} \int_{\mathbb{R}^{d}} h_{n}\left(\sum_{i=1}^{n} \delta_{x_{i}}^{(\eta)}-n \mu_{0}\right)-n c_{d} \int_{\mathbb{R}^{d}} \sum_{i=1}^{n} f_{\eta}\left(x-x_{i}\right) \mu_{0} \\
> & =n c_{d} g(\eta)+c_{d} \sum_{i=1}^{n} h_{n}^{i}\left(x_{i}\right)-n c_{d} \int_{\mathbb{R}^{d}} h_{n} \mu_{0}+O\left(n^{2}\left\|\mu_{0}\right\|_{L^{\infty}}\right) \int_{B(0, \eta)}\left|f_{\eta}\right|+o_{\eta}(1) .
> \end{aligned}
> $$
>
> We can check that
>
> $$
> \int_{B(0, \eta)}\left|f_{\eta}\right| \leq C \max \left(\eta^{2}, \eta^{2} \log \eta\right)
> $$
>
> according to whether $d \geq 3$ or $d=2$, because $f_{\eta}$ is bounded by $2|g|$. Thus
>
> $$
> \lim _{\eta \rightarrow 0} \frac{1}{c_{d}} \int_{\mathbb{R}^{d}}\left|\nabla h_{n, \eta}\right|^{2}-n g(\eta)=\sum_{i=1}^{n} h_{n}^{i}\left(x_{i}\right)-n \int_{\mathbb{R}^{d}} h_{n} \mu_{0} .
> $$
>
> Now, from the definitions it is easily seen that
>
> $$
> h_{n}^{i}\left(x_{i}\right)=\int_{\mathbb{R}^{d} \backslash\left\{x_{i}\right\}} g\left(x_{i}-y\right) d\left(\nu_{n}-n \mu_{0}\right)(y),
> $$
>
> from which it follows that
>
> $$
> \begin{aligned}
> & \iint_{\triangle^{c}} g(x-y) d\left(\nu_{n}-n \mu_{0}\right)(x) d\left(\nu_{n}-n \mu_{0}\right)(y) \\
> = & \sum_{i=1}^{n} \int_{\mathbb{R}^{d} \backslash\left\{x_{i}\right\}} g\left(x_{i}-y\right) d\left(\nu_{n}-n \mu_{0}\right)(y)-n \int_{\mathbb{R}^{d}} h_{n} \mu_{0}=\sum_{i=1}^{n} h_{n}^{i}\left(x_{i}\right)-n \int_{\mathbb{R}^{d}} h_{n} \mu_{0} .
> \end{aligned}
> $$
>
> In view of (3.18), we conclude that the formula holds. $\square$



The quantity appearing in the right-hand side of (3.13) thus provides a way of computing $\int|\nabla h|^{2}$ in a "renormalized" fashion, by truncating the divergent parts of $\nabla h$ and subtracting off from $\int|\nabla h|^{2}$ the expected divergence $c_{d} g(\eta)$ corresponding to each point. We may write that near each point $x_{i}$, we have

$$
h(x)=c_{d} g\left(x-x_{i}\right)+\varphi(x) \text { with } \varphi \text { of class } C^{1} .
$$

Thus $\int_{B(p, \eta)^{c}}|\nabla h|^{2} \approx c_{d}^{2} \int_{B(p, \eta)^{c}}|\nabla g|^{2} \approx c_{d} g(\eta)$ as $\eta \rightarrow 0$, which is the contribution that appears in the second term of the right-hand side in (3.13). We will sometimes call this quantity a "precursor to the renormalized energy" which will itself be defined in Chapter 4. The name renormalized energy originates in BBH where a related way of computing such integrals was first introduced in the context of two-dimensional Ginzburg-Landau vortices, based on cutting out holes instead of truncating. More precisely, if one uses the way of "renormalizing" of \[BBH\] as was originally done in \[SS7\], then one writes instead of (3.13)

$$
\begin{aligned}
\iint_{\triangle^{c}} g(x-y) d\left(\nu_{n}-n \mu_{0}\right) & (x) d\left(\nu_{n}-n \mu_{0}\right)(y) \\
& =\lim _{\eta \rightarrow 0}\left(\frac{1}{c_{d}} \int_{\mathbb{R}^{d} \backslash \cup_{i=1}^{n} B\left(x_{i}, \eta\right)}\left|\nabla h_{n}\right|^{2}-n g(\eta)\right) .
\end{aligned}
$$

The right-hand side is thus equal to that of (3.13).

**Remark 3.2**. When examining the proof, we see that one does not really need $\mu_{0}$ to have bounded density, but only that $\int_{B(x, \eta)} g(x-y) d \mu_{0}(y) \rightarrow 0$ as $\eta \rightarrow 0$. A sufficient condition is for example that for any $x, \mu_{0}(B(x, \eta))$ grows no faster than $\eta^{\alpha}$ with $\alpha>d-2$ so that $g(\eta) \eta^{\alpha} \rightarrow 0$ as $\eta \rightarrow 0$. This encompasses a whole class of singular measures, such as measures supported on a rectifiable $(d-1)$-dimensional set.

Before stating the final formula, we want to blow-up at a scale where the points are well-separated. The convergence of the empirical measure of the $n$ points to a fixed compactly supported measure suggests that there are typically $n$ points in a bounded domain, so that the distance between two points should be of order $n^{-1 / d}$. To get a $O(1)$ distance, one thus has to change the scale by a factor $n^{1 / d}$. We will use a ’ (prime) symbol to denote the blown-up quantities :

$$
x^{\prime}:=n^{1 / d} x \text { for all } x \in \mathbb{R}^{d} \text {, in particular } x_{i}^{\prime}=n^{1 / d} x_{i} .
$$

Let us also define :

$$
h_{n}^{\prime}:=g *\left(\sum_{i=1}^{n} \delta_{x_{i}^{\prime}}-\mu_{0}^{\prime}\right), \text { so that } h_{n}^{\prime}\left(x^{\prime}\right)=n^{2 / d-1} h_{n}(x)
$$

where $\mu_{0}^{\prime}$ is the blown-up measure associated to $\mu_{0}$ :

$$
d \mu_{0}^{\prime}\left(x^{\prime}\right)=m_{0}(x) d x^{\prime}=m_{0}\left(x^{\prime} n^{-1 / d}\right) d x^{\prime} .
$$

Note that $\mu_{0}^{\prime}$ has total mass $n$. The function $h_{n}^{\prime}$ is the potential generated by the blown-up distribution $\sum_{i=1}^{n} \delta_{x_{i}^{\prime}}-\mu_{0}^{\prime}$ of support $\Sigma^{\prime}=n^{1 / d} \Sigma$. As above, we define the truncated version of this potential

$$
h_{n, \eta}^{\prime}=h_{n}^{\prime}-\sum_{i=1}^{n} f_{\eta}\left(x-x_{i}^{\prime}\right),
$$

and of course we have

$$
-\Delta h_{n}^{\prime}=c_{d}\left(\sum_{i=1}^{n} \delta_{x_{i}^{\prime}}-\mu_{0}^{\prime}\right) \quad-\Delta h_{n, \eta}^{\prime}=c_{d}\left(\sum_{i=1}^{n} \delta_{x_{i}^{\prime}}^{(\eta)}-\mu_{0}^{\prime}\right) .
$$

The effect of the rescaling can be seen by a change of variables, indeed

$$
\int_{\mathbb{R}^{d}}\left|\nabla h_{n, n^{-1 / d} \eta}\right|^{2}=n^{1-2 / d} \int_{\mathbb{R}^{d}}\left|\nabla h_{n, \eta}^{\prime}\right|^{2},
$$

so that we have

$$
\begin{array}{r}
\lim _{\eta \rightarrow 0}\left(\int_{\mathbb{R}^{d}}\left|\nabla h_{n, \eta}\right|^{2}-n c_{d} g(\eta)\right)=\lim _{\eta \rightarrow 0}\left(\int_{\mathbb{R}^{d}}\left|\nabla h_{n, n^{-1 / d} \eta}\right|^{2}-n c_{d} g\left(n^{-1 / d} \eta\right)\right) \\
=\lim _{\eta \rightarrow 0}\left(n^{1-2 / d} \int_{\mathbb{R}^{d}}\left|\nabla h_{n, \eta}^{\prime}\right|^{2}-n c_{d} g\left(n^{-1 / d} \eta\right)\right)
\end{array}
$$

For $d=2$, one has $g\left(\eta n^{-1 / d}\right)=\frac{1}{2} \log n+g(\eta)$ whereas for $d \geq 3, g\left(\eta n^{-1 / d}\right)=$ $n^{1-2 / d} g(\eta)$. Consequently we get the following formulae for the change of scale on the expression of the precursor to the renormalized energy in (3.13) :

$$
\begin{aligned}
\lim _{\eta \rightarrow 0}\left(\int_{\mathbb{R}^{d}}\left|\nabla h_{n, \eta}\right|^{2}\right. & \left.-n c_{d} g(\eta)\right) \\
& =\lim _{\eta \rightarrow 0}\left(\int_{\mathbb{R}^{d}}\left|\nabla h_{n, \eta}^{\prime}\right|^{2}-n c_{d} g(\eta)\right)-\left(\frac{c_{2}}{2} n \log n\right) \mathbf{1}_{d=2} .
\end{aligned}
$$

Equation (3.4) and Lemma 3.1, together with (3.25) yield the first important conclusion :

**Proposition 3.3** (Splitting formula). Let $V$ be such that a unique equilibrium measure $\mu_{0}$ exists, and $\mu_{0}$ has an $L^{\infty}$ density (or is as in Remark 3.2). For any $n \geq 1$, for any configuration of distinct points $x_{1}, \ldots, x_{n}$ in $\mathbb{R}^{d}, d \geq 2$, the following identity holds :

$$
H_{n}\left(x_{1}, \ldots, x_{n}\right)=n^{2} I\left(\mu_{0}\right)+2 n \sum_{i=1}^{n} \zeta\left(x_{i}\right)+\left(-\frac{n}{2} \log n\right) \mathbf{1}_{d=2}+\frac{n^{1-2 / d}}{c_{d}} \mathcal{H}_{n}\left(x_{1}^{\prime}, \ldots, x_{n}^{\prime}\right),
$$

where $\zeta$ is as in (2.36), $x_{i}^{\prime}=n^{1 / d} x_{i}$, and $\mathcal{H}_{n}$ is defined with the help of (3.21)-(3.22) by

$$
\mathcal{H}_{n}\left(x_{1}^{\prime}, \ldots, x_{n}^{\prime}\right)=\lim _{\eta \rightarrow 0}\left(\int_{\mathbb{R}^{d}}\left|\nabla h_{n, \eta}^{\prime}\right|^{2}-n c_{d} g(\eta)\right) .
$$

We emphasize that here again there is no error term, it is an equality for every $n$ and every configuration. This formula was first established in \[SS7\] in dimension $d=2$, and generalized (with the same proof) to higher dimension in RouSe.

Since $\zeta$ plays no other role than confining the points to $\Sigma$ (the support of $\mu_{0}$ ), this formula shows that it suffices to analyze the behavior of $\mathcal{H}_{n}\left(x_{1}^{\prime}, \ldots, x_{n}^{\prime}\right)$. We will show later that for good configurations (those that do not have too much energy) $\mathcal{H}_{n}\left(x_{1}^{\prime}, \ldots, x_{n}^{\prime}\right)$ is proportional to $n$, the number of points. We have thus separated orders in the expansion of $H_{n}$ : after the leading order term $n^{2} I\left(\mu_{0}\right)$ and an exceptional term $-\frac{1}{2} n \log n$ in dimension 2, a next term of order $n^{2-2 / d}$ appears.

The analysis of $\mathcal{H}_{n}\left(x_{1}^{\prime}, \ldots, x_{n}^{\prime}\right)$ as $n$ goes to infinity will be the object of Chapter 5, but prior to that we will introduce its limit $\mathcal{W}$ in Chapter 4.

### 3.3 The case $d=1$

With our choice of $g(x)=-\log |x|$ in dimension 1, $g$ is no longer the Coulomb kernel, so the formal computation (3.8) does not work. However $g$ is the kernel of the half-Laplacian, and it is known that the half-Laplacian can be made to correspond to the Laplacian by adding one extra space dimension. In other words, we should imbed the one-dimensional space $\mathbb{R}$ into the two-dimensional space $\mathbb{R}^{2}$ and consider the harmonic extension of $h_{n}$, defined in (3.5), to the whole plane. That extension will solve an appropriate Laplace equation, and we will reduce dimension 1 to a special case of dimension 2. This is the approach proposed in \[SS8\].

Let us now get more specific. Let us consider $\mu_{0}$ the one-dimensional equilibrium measure associated to $I$ (with $g=-\log$ ) as in Theorem 2.1, and assume it has an $L^{\infty}$ density $m_{0}(x)$ with respect to the (one-dimensional) Lebesgue measure (this happens for example when $V(x)=x^{2}$, the corresponding equilibrium measure being the semi-circle law, cf. Example 2 in Chapter 2). We may now view $\mu_{0}$ as a singular measure on $\mathbb{R}^{2}$ by setting

$$
d \mu_{0}(x, y)=m_{0}(x) \delta_{\mathbb{R}}
$$

where $\delta_{\mathbb{R}}$ is the measure of length on the real axis. More precisely, we define $\delta_{\mathbb{R}}$ by its action against smooth test functions $\varphi \in C_{c}^{0}\left(\mathbb{R}^{2}\right)$ by

$$
\left\langle\delta_{\mathbb{R}}, \varphi\right\rangle:=\int_{R} \varphi(x, 0) d x
$$

which makes $\delta_{\mathbb{R}}$ a Radon measure on $\mathbb{R}^{2}$, supported on the real axis. Given $x_{1}, \ldots, x_{n} \in \mathbb{R}$, let us also identify them with the points $\left(x_{1}, 0\right), \ldots,\left(x_{n}, 0\right)$ on the real axis of $\mathbb{R}^{2}$. We may then define the potential $h_{n}$ and the truncated potential $h_{n, \eta}$ on $\mathbb{R}^{2}$ by

$$
h_{n}=g *\left(\sum_{i=1}^{n} \delta_{\left(x_{i}, 0\right)}-n m_{0} \delta_{\mathbb{R}}\right) \quad h_{n, \eta}=g *\left(\sum_{i=1}^{n} \delta_{\left(x_{i}, 0\right)}^{(\eta)}-n m_{0} \delta_{\mathbb{R}}\right) .
$$

with $g(x)=-\log |x|$ in $\mathbb{R}^{2}$, which is nothing else than the harmonic extension to $\mathbb{R}^{2}$, away from the real axis, of the potential $h_{n}$ defined in dimension 1 in (3.5). This closely related to the Stieltjes transform, a commonly used object in Random Matrix Theory.

Viewed as a function in $\mathbb{R}^{2}, h_{n}$ solves

$$
-\Delta h_{n}=c_{2}\left(\sum_{i=1}^{n} \delta_{\left(x_{i}, 0\right)}-n m_{0} \delta_{\mathbb{R}}\right) \quad \text { in } \mathbb{R}^{2}
$$

which is now a local equation, in contrast with (3.7). We then observe that, letting $\nu_{n}=\sum_{i=1}^{n} \delta_{\left(x_{i}, 0\right)}$, we may also write

$$
H_{n}\left(x_{1}, \ldots, x_{n}\right)=\iint_{\triangle^{c} \subset \mathbb{R}^{2} \times \mathbb{R}^{2}} g(x-y) d \nu_{n}(x) d \nu_{n}(y)+\int_{\mathbb{R}^{2}} V d \nu_{n}
$$

where $g$ is always $-\log |x|$, and $V$ is arbitrarily extended to $\mathbb{R}^{2}$. This is thus formally the same as in dimension 2, so returning to the setting of Section 3.1 an viewing $\nu_{n}$ and $\mu_{0}$ as measures in $\mathbb{R}^{2}$ thanks to (3.27), we may carry on with the proof of the splitting formula as in the case $d=2$. We need to use the result of Remark 3.2, which applies because precisely $\mu_{0}$ is a singular measure but absolutely continuous and with bounded density with respect to the Hausdorff measure on the real axis. The proof then goes through with no other change and yields the same first splitting formula

$$
H_{n}\left(x_{1}, \ldots, x_{n}\right)=n^{2} I\left(\mu_{0}\right)+2 n \sum_{i=1}^{n} \zeta\left(x_{i}\right)+\frac{1}{c_{2}}\left(\lim _{\eta \rightarrow 0} \int_{\mathbb{R}^{2}}\left|\nabla h_{n, \eta}^{\prime}\right|^{2}-n c_{2} g(\eta)\right) .
$$

Continuing on with the blow-up procedure, the natural change of scale is then

$$
x^{\prime}=n x \quad \mu_{0}^{\prime}\left(x^{\prime}\right)=m_{0}\left(x^{\prime} n^{-1}\right) \delta_{\mathbb{R}} \quad h_{n, \eta}^{\prime}\left(x^{\prime}\right)=g *\left(\sum_{i=1}^{n} \delta_{\left(x_{i}^{\prime}, 0\right)}^{(\eta)}-\mu_{0}^{\prime}\right),
$$

and thus in the computation analogous to (3.24) we obtain the term $g\left(\eta^{\prime} n^{-1}\right)=$ $\log n+g\left(\eta^{\prime}\right)$ which yields the formula for the change of scales

$$
\lim _{\eta \rightarrow 0}\left(\int_{\mathbb{R}^{2}}\left|\nabla h_{n, \eta}\right|^{2}-n c_{2} g(\eta)\right)=\lim _{\eta \rightarrow 0}\left(\int_{\mathbb{R}^{2}}\left|\nabla h_{n, \eta}^{\prime}\right|^{2}-n c_{2} g(\eta)\right)-c_{2} n \log n .
$$

We conclude with the following splitting formula for $d=1$ :

**Proposition 3.4**. Let $d=1$ and $V$ be such that a unique equilibrium measure $\mu_{0}$ minimizing $I$ exists, and $\mu_{0}$ has an $L^{\infty}$ density. Then, for any $n \geq 1$ and any configuration of distinct points $x_{1}, \ldots, x_{n} \in \mathbb{R}$, the following identity holds :

$$
H_{n}\left(x_{1}, \ldots, x_{n}\right)=n^{2} I\left(\mu_{0}\right)+2 n \sum_{i=1}^{n} \zeta\left(x_{i}\right)-n \log n+\frac{1}{c_{2}} \mathcal{H}_{n}\left(x_{1}^{\prime}, \ldots, x_{n}^{\prime}\right),
$$

with $\zeta$ as in (2.36), $x_{i}^{\prime}=n x_{i}$, and

$$
\mathcal{H}_{n}\left(x_{1}^{\prime}, \ldots, x_{n}^{\prime}\right)=\lim _{\eta \rightarrow 0}\left(\int_{\mathbb{R}^{2}}\left|\nabla h_{n, \eta}^{\prime}\right|^{2}-n c_{2} g(\eta)\right)
$$

defined via (3.30). There remains again to understand the term $\mathcal{H}_{n}$, as before, except for the particularity that $h_{n}^{\prime}$ solves :

$$
-\Delta h_{n}^{\prime}=c_{2}\left(\sum_{i=1}^{n} \delta_{\left(x_{i}^{\prime}, 0\right)}-\mu_{0}^{\prime} \delta_{\mathbb{R}}\right)
$$

with the extra $\delta_{\mathbb{R}}$ term. In the rest of these notes, we will not expand much on the one-dimensional case. The main point is that with the above transformations, it can almost be treated like the two-dimensional case. The interested reader can refer to \[SS8\], and \[PS\] where we showed that this dimension extension approach can also be used to generalize all our study to the case of Riesz interaction potentials $g(x)=|x|^{-s}$ with $d-2 \leq s<d$, via the Caffarelli-Silvestre extension formula for fractional Laplacians.

### 3.4 Almost monotonicity of the truncation procedure

In this section, we return to the Coulomb case with $d \geq 2$ and we prove that applying the $\eta$ truncation to the energy is essentially decreasing in $\eta$. This is natural since one may expect that smearing out the charges further and further should decrease their total interaction energy. All the results can easily be adapted to the one-dimensional logarithmic case, cf. PS.

**Lemma 3.5** ( \[PS\]). Assume that $\mu_{0}$ is a measure with a bounded density. For any $n$, any $x_{1}, \ldots, x_{n} \in \mathbb{R}^{d}$, and any $1>\eta>\alpha>0$ we have

$$
-C n\left\|\mu_{0}\right\|_{L^{\infty} \eta} \leq\left(\int_{\mathbb{R}^{d}}\left|\nabla h_{n, \alpha}^{\prime}\right|^{2}-n c_{d} g(\alpha)\right)-\left(\int_{\mathbb{R}^{d}}\left|\nabla h_{n, \eta}^{\prime}\right|^{2}-n c_{d} g(\eta)\right)
$$

where $C$ depends only on $d$. Moreover, equality holds if $\min _{i \neq j}\left|x_{i}^{\prime}-x_{j}^{\prime}\right| \geq 2 \eta$.

> [!proof]- Proof
> We first let $f_{\alpha, \eta}:=f_{\alpha}-f_{\eta}$ and note that $f_{\alpha, \eta}$ vanishes outside $B(0, \eta)$, $f_{\alpha, \eta} \leq 0$ and it solves (cf. (3.10))
>
> $$
> -\Delta f_{\alpha, \eta}=c_{d}\left(\delta_{0}^{(\eta)}-\delta_{0}^{(\alpha)}\right) .
> $$
>
> In view of (3.11), we have $\nabla h_{n, \eta}^{\prime}=\nabla h_{n, \alpha}^{\prime}+\sum_{i=1}^{n} \nabla f_{\alpha, \eta}\left(x-x_{i}\right)$ and hence
>
> $$
> \begin{array}{r}
> \int_{\mathbb{R}^{d}}\left|\nabla h_{n, \eta}^{\prime}\right|^{2}=\int_{\mathbb{R}^{d}}\left|\nabla h_{n, \alpha}^{\prime}\right|^{2}+\sum_{i, j} \int_{\mathbb{R}^{d}} \nabla f_{\alpha, \eta}\left(x-x_{i}\right) \cdot \nabla f_{\alpha, \eta}\left(x-x_{j}\right) \\
> +2 \sum_{i=1}^{n} \int_{\mathbb{R}^{d}} \nabla f_{\alpha, \eta}\left(x-x_{i}\right) \cdot \nabla h_{n, \alpha}^{\prime} .
> \end{array}
> $$
>
> We first examine
>
> $$
> \begin{aligned}
> & \sum_{i, j} \int_{\mathbb{R}^{d}} \nabla f_{\alpha, \eta}\left(x-x_{i}\right) \cdot \nabla f_{\alpha, \eta}\left(x-x_{j}\right) \\
> & =-\sum_{i, j} \int_{\mathbb{R}^{d}} f_{\alpha, \eta}\left(x-x_{i}\right) \Delta f_{\alpha, \eta}\left(x-x_{j}\right)=c_{d} \sum_{i, j} \int_{\mathbb{R}^{d}} f_{\alpha, \eta}\left(x-x_{i}\right)\left(\delta_{x_{j}}^{(\eta)}-\delta_{x_{j}}^{(\alpha)}\right) .
> \end{aligned}
> $$
>
> Next,
>
> $$
> \begin{aligned}
> 2 \sum_{i=1}^{n} \int_{\mathbb{R}^{d}} \nabla f_{\alpha, \eta}\left(x-x_{i}\right) \cdot \nabla h_{n, \alpha}^{\prime} & =-2 \sum_{i=1}^{n} \int_{\mathbb{R}^{d}} f_{\alpha, \eta}\left(x-x_{i}\right) \Delta h_{n, \alpha}^{\prime} \\
> = & 2 c_{d} \sum_{i=1}^{n} \int_{\mathbb{R}^{d}} f_{\alpha, \eta}\left(x-x_{i}\right)\left(\sum_{j=1}^{n} \delta_{x_{j}}^{(\alpha)}-\mu_{0}^{\prime}\right) .
> \end{aligned}
> $$
>
> These last two equations add up to give a right-hand side equal to
>
> $$
> c_{d} \sum_{i \neq j} \int_{\mathbb{R}^{d}} f_{\alpha, \eta}\left(x-x_{i}\right)\left(\delta_{x_{j}}^{(\alpha)}+\delta_{x_{j}}^{(\eta)}\right)-2 c_{d} \sum_{i=1}^{n} \int f_{\alpha, \eta}\left(x-x_{i}\right) \mu_{0}^{\prime}+n c_{d} \int_{\mathbb{R}^{d}} f_{\alpha, \eta}\left(\delta_{0}^{(\alpha)}+\delta_{0}^{(\eta)}\right) .
> $$
>
> We then note that $\int f_{\alpha, \eta}\left(\delta_{0}^{(\alpha)}+\delta_{0}^{(\eta)}\right)=-\int f_{\eta} \delta_{0}^{(\alpha)}=-(g(\alpha)-g(\eta))$ by definition of $f_{\eta}$ and the fact that $\delta_{0}^{(\alpha)}$ is a measure supported on $\partial B(0, \alpha)$ and of mass 1. Secondly, we bound $\int_{\mathbb{R}^{d}} f_{\alpha, \eta}\left(x-x_{i}\right) \mu_{0}^{\prime}$ by
>
> $$
> \left\|\mu_{0}\right\|_{L^{\infty}} \int_{\mathbb{R}^{d}}\left|f_{\eta}\right| \leq C\left\|\mu_{0}\right\|_{L^{\infty}} \max \left(\eta^{2}, \eta^{2}|\log \eta|\right)
> $$
>
> according to the cases, as seen in (3.17). Thirdly, we observe that the first term in (3.36) is nonpositive and vanishes if $\min _{i \neq j}\left|x_{i}^{\prime}-x_{j}^{\prime}\right| \geq 2 \eta$, and we conclude that
>
> $$
> \begin{aligned}
> -C n\left\|\mu_{0}\right\|_{L^{\infty}} \max & \left(\eta^{2}, \eta^{2}|\log \eta|\right) \\
> & \leq\left(\int_{\mathbb{R}^{d}}\left|\nabla h_{n, \alpha}^{\prime}\right|^{2}-n c_{d} g(\alpha)\right)-\left(\int_{\mathbb{R}^{d}}\left|\nabla h_{n, \eta}^{\prime}\right|^{2}-n c_{d} g(\eta)\right)
> \end{aligned}
> $$
>
> with equality if $\min _{i \neq j}\left|x_{i}^{\prime}-x_{j}^{\prime}\right| \geq 2 \eta$. Combining all the elements finishes the proof, noting that in all cases we have $\max \left(\eta^{2}, \eta^{2}|\log \eta|\right) \leq \eta$. $\square$



This lemma proves in another way that the limit defining (3.26) exists and provides an immediate lower bound for $\mathcal{H}_{n}$ : taking the limit $\alpha \rightarrow 0$ in the result, we obtain that for any $0<\eta<1$, and any $x_{1}, \ldots, x_{n}$, it holds that

$$
\mathcal{H}_{n}\left(x_{1}^{\prime}, \ldots, x_{n}^{\prime}\right) \geq \int_{\mathbb{R}^{d}}\left|\nabla h_{n, \eta}^{\prime}\right|^{2}-n c_{d} g(\eta)-C n \eta\left\|\mu_{0}\right\|_{L^{\infty}}
$$

where $C$ depends only on the dimension.

### 3.5 The splitting lower bound

Combining (3.37) with the splitting formula in Proposition 3.3, we obtain the following

**Proposition 3.6** (Splitting lower bound RouSe, PS ). Assume the equilibrium measure $\mu_{0}$ exists and has a bounded density. For every $n \geq 1$, and for all configurations of points $x_{1}, \ldots, x_{n}$ in $\mathbb{R}^{d}$, the following inequality holds for all $1>\eta>0$ :

$$
\begin{aligned}
H_{n}\left(x_{1}, \ldots, x_{n}\right) \geq & n^{2} I\left(\mu_{0}\right)+2 n \sum_{i=1}^{n} \zeta\left(x_{i}\right)-\left(\frac{n}{2} \log n\right) \mathbf{1}_{d=2} \\
& \quad+\frac{n^{2-2 / d}}{c_{d}}\left(\frac{1}{n} \int_{\mathbb{R}^{d}}\left|\nabla h_{n, \eta}^{\prime}\right|^{2}-c_{d} g(\eta)-C \eta\left\|\mu_{0}\right\|_{L^{\infty}}\right),
\end{aligned}
$$

where $h_{n, \eta}^{\prime}$ is as in (3.22) and $C>0$ depends only on the dimension. Moreover, there is equality if $\min _{i \neq j}\left|x_{i}^{\prime}-x_{j}^{\prime}\right| \geq 2 \eta$.

In \[RouSe\] we gave a different proof of this result which was based on Newton’s theorem and similar to that of Onsager’s lemma \[Ons\], a tool which has been much used in the proof of stability of matter in quantum mechanics (see LieOx, LieSei1 and references therein). The proof we have presented here, from \[PS\], is somewhat easier and also works in the more general case of Riesz interactions.

### 3.6 Consequences

The result of Proposition 3.6, for fixed $n$ and $\eta$, already yields some easy consequences, such as a lower bound for $H_{n}$. Indeed, taking say $\eta=1 / 2$, and using the fact that $\int\left|\nabla h_{n, \eta}^{\prime}\right|^{2} \geq 0$, we get as a corollary

**Corollary 3.7** (An easy lower bound for $H_{n}$ ). Under the same assumptions, we have

$$
H_{n}\left(x_{1}, \ldots, x_{n}\right) \geq n^{2} I\left(\mu_{0}\right)+2 n \sum_{i=1}^{n} \zeta\left(x_{i}\right)-\left(\frac{n}{2} \log n\right) \mathbf{1}_{d=2}-C\left\|\mu_{0}\right\|_{L^{\infty}} n^{2-2 / d}
$$

where the constant $C$ depends only on the dimension. Another way of stating this is that $\mathcal{H}_{n}\left(x_{1}^{\prime}, \ldots, x_{n}^{\prime}\right) \geq-C n$ and we see that the next order term in the expansion of $H_{n}$ can indeed be expected to be of order $n^{2-2 / d}$ - at least it is bounded below by it.

For illustration, let us show how this lower bound easily translates into an upper bound for the partition function $Z_{n, \beta}$ (defined in (2.59)) in the case with temperature.

**Corollary 3.8** (An easy upper bound for the partition function). Assume that $V$ is continuous, such that $\mu_{0}$ exists, and satisfies (A4) (see (2.62) in Section 2.3). Assume that $\mu_{0}$ has an $L^{\infty}$ density. Then for all $\beta>0$, and for $n$ large enough, we have

$$
\log Z_{n, \beta} \leq-\frac{\beta}{2} n^{2} I\left(\mu_{0}\right)+\left(\frac{\beta}{4} n \log n\right) \mathbf{1}_{d=2}+C \beta n^{2-2 / d}+C n
$$

where $C$ depends only on $\mu_{0}$ and the dimension. To prove this, let us state a lemma that we will use repeatedly and that exploits assumption (A4).

**Lemma 3.9**. Assume that $V$ is continuous, such that $\mu_{0}$ exists, and satisfies (A4). For any $\lambda>0$ we have

$$
\lim _{n \rightarrow+\infty}\left(\int_{\left(\mathbb{R}^{d}\right)^{n}} e^{-\lambda \beta n \sum_{i=1}^{n} \zeta\left(x_{i}\right)} d x_{1} \ldots d x_{n}\right)^{1 / n}=|\omega|
$$

where $\omega=\{\zeta=0\}$, uniformly in $\beta \in\left[\beta_{0},+\infty\right), \beta_{0}>0$.

> [!proof]- Proof
> First, by separation of variables, we have
>
> $$
> \left(\int_{\left(\mathbb{R}^{d}\right)^{n}} e^{-\lambda \beta n \sum_{i=1}^{n} \zeta\left(x_{i}\right)} d x_{1} \ldots d x_{n}\right)^{1 / n}=\int_{\mathbb{R}^{d}} e^{-\lambda \beta n \zeta(x)} d x
> $$
>
> Second, we recall that know that since $\mu_{0}$ is a compactly supported probability measure, $h^{\mu_{0}}$ must asymptotically behave like $g(x)$ as $|x| \rightarrow \infty$, thus $\zeta=h^{\mu_{0}}+\frac{V}{2}-c$ grows like $g(x)+\frac{1}{2} V-c$. The assumption (A4) thus ensures that there exists some $\alpha>0$ such that $\int e^{-\alpha \zeta(x)} d x<+\infty$ and hence for $\lambda>0, \beta>0$, and $n$ large enough, $\int e^{-\lambda \beta n \zeta(x)} d x<+\infty$. Moreover, by definition of $\omega$ (cf. (2.57)),
>
> $$
> e^{-\lambda \beta n \zeta} \rightarrow \mathbf{1}_{\omega} \quad \text { as } n \rightarrow+\infty
> $$
>
> pointwise, and $\omega$ has finite measure in view of the growth of $h^{\mu_{0}}$ and thus of $\zeta$. Moreover these functions are dominated by $e^{-\alpha \zeta}$ for $n$ large enough, which is integrable, so the dominated convergence theorem applies and allows to conclude. $\square$



> [!proof]- Proof of the corollary
> By definition (2.59) we have
>
> $$
> \log Z_{n, \beta}=\log \int e^{-\frac{\beta}{2} H_{n}\left(x_{1}, \ldots, x_{n}\right)} d x_{1} \ldots d x_{n}
> $$
>
> and inserting (3.39), we are led to
>
> $$
> \begin{aligned}
> \log Z_{n, \beta} \leq-\frac{\beta}{2} n^{2} I\left(\mu_{0}\right)+\left(\frac{\beta}{4} n \log n\right) \mathbf{1}_{d=2} & +C \beta n^{2-2 / d} \\
> & +\log \left(\int e^{-n \beta \sum_{i=1}^{n} \zeta\left(x_{i}\right)} d x_{1} \ldots d x_{n}\right) .
> \end{aligned}
> $$
>
> Using Lemma 3.9 to handle the last term, we deduce that
>
> $$
> \log Z_{n, \beta} \leq-\frac{\beta}{2} n^{2} I\left(\mu_{0}\right)+\left(\frac{\beta}{4} n \log n\right) \mathbf{1}_{d=2}+C \beta n^{2-2 / d}+n\left(\log |\omega|+o_{n}(1)\right)
> $$
>
> which gives the conclusion. $\square$



### 3.7 Control of the potential and charge fluctuations

In this section, we show that $\mathcal{H}_{n}$ has good coercivity properties. We note that $\mathcal{H}_{n}\left(x_{1}^{\prime}, \ldots, x_{n}^{\prime}\right)$ can itself be controlled via Proposition 3.3 if a suitable upper bound for $H_{n}$ is known. More precisely, we will see that the method of truncation, even at a fixed scale $\eta$ (which does not need to go to zero), allows to obtain in a simple way some control on $\nabla h_{n}^{\prime}$ itself and also on the point discrepancies.

**Lemma 3.10** (Control of the potential via truncation). Assume $\mu_{0}$ is a measure with an $L^{\infty}$ density. For any $n$, any $x_{1}, \ldots, x_{n} \in \mathbb{R}^{d}$, any $1 \leq q<\frac{d}{d-1}$, any $0<\eta<1$ and any $R>0$ and $K_{R}=[-R, R]^{d}$, denoting $\nu_{n}^{\prime}=\sum_{i=1}^{n} \delta_{x_{i}^{\prime}}$, and letting $h_{n, \eta}^{\prime}, h_{n}^{\prime}$ be as in (3.5), (3.22), we have

$$
\left\|\nabla h_{n}^{\prime}\right\|_{L^{q}\left(K_{R}\right)} \leq\left|K_{R}\right|^{1 / q-1 / 2}\left\|\nabla h_{n, \eta}^{\prime}\right\|_{L^{2}\left(K_{R}\right)}+C_{q, \eta} \nu_{n}^{\prime}\left(K_{R+\eta}\right)
$$

where $C_{q, \eta}$ depends only on $q, \eta$ and $d$ and satisfies $C_{q, \eta} \rightarrow 0$ when $\eta \rightarrow 0$ at fixed $q$.

**Remark 3.11**. The reason for the condition $q<\frac{d}{d-1}$ is that near each $x_{i}^{\prime}, h_{n}^{\prime}$ has a singularity in $g\left(x-x_{i}^{\prime}\right)$, hence $\nabla h_{n}^{\prime}$ blows up like $\left|x-x_{i}^{\prime}\right|^{1-d}$ and this is in $L^{q}$ if and only if $q<\frac{d}{d-1}$. In other words, while $\nabla h_{n, \eta}^{\prime}$ belongs to $L^{2}, \nabla h_{n}^{\prime}$ belongs at best to such $L^{q}$ spaces.

> [!proof]- Proof
> By (3.22), we have
>
> $$
> \nabla h_{n}^{\prime}=\nabla h_{n, \eta}^{\prime}-\sum_{i=1}^{n} \nabla f_{\eta}\left(x-x_{i}\right)
> $$
>
> and thus
>
> $$
> \left\|\nabla h_{n}^{\prime}\right\|_{L^{q}\left(K_{R}\right)} \leq\left\|\nabla h_{n, \eta}^{\prime}\right\|_{L^{q}\left(K_{R}\right)}+\nu_{n}^{\prime}\left(K_{R+\eta}\right)\left\|\nabla f_{\eta}\right\|_{L^{q}\left(\mathbb{R}^{d}\right)}
> $$
>
> where we used that if $x \in K_{R}$ and $\eta<1$, then $f_{\eta}\left(x-x_{i}\right)=0$ if $x_{i} \in\left(K_{R+\eta}\right)^{c}$. A simple application of Hölder’s inequality then yields
>
> $$
> \left\|\nabla h_{n, \eta}^{\prime}\right\|_{L^{q}\left(K_{R}\right)} \leq\left|K_{R}\right|^{1 / q-1 / 2}\left\|\nabla h_{n, \eta}^{\prime}\right\|_{L^{2}\left(K_{R}\right)}
> $$
>
> and concludes the proof of the inequality, with $C_{q, \eta}:=\left\|\nabla f_{\eta}\right\|_{L^{q}\left(\mathbb{R}^{d}\right)}$. $\square$



Since

$$
-\Delta h_{n, \eta}^{\prime}=c_{d}\left(\sum_{i=1}^{n} \delta_{x_{i}^{\prime}}^{(\eta)}-\mu_{0}^{\prime}\right),
$$

controlling $\nabla h_{n, \eta}^{\prime}$ in $L^{2}$ for some $\eta$ (as we do via Proposition 3.6) gives a control on $\sum_{i} \delta_{x_{i}^{\prime}}^{(\eta)}$ (more precisely it gives a control on $\left\|\sum_{i} \delta_{x_{i}^{\prime}}^{(\eta)}-\mu_{0}^{\prime}\right\|$ in the Sobolev space $H_{\text {loc }}^{-1}$ ), which suffices, say, to control the number of points in a given region, since controlling the Dirac masses or the smeared out Dirac masses is not much different. These controls in weak spaces of the fluctuations $\sum_{i} \delta_{x_{i}^{\prime}}-\mu_{0}^{\prime}$, also called discrepancies in numbers of points, can in fact be improved, again via the smeared out charges at fixed scale $\eta$, and we have the following result :

**Lemma 3.12** (Controlling charge fluctuations or discrepancies, RouSe). Assume $\mu_{0}$ is a measure with an $L^{\infty}$ density. For any $n$, for any $x_{1}, \ldots, x_{n} \in \mathbb{R}^{d}$, let $\nu_{n}^{\prime}=\sum_{i=1}^{n} \delta_{x_{i}^{\prime}}$ and

$$
D\left(x^{\prime}, R\right):=\nu_{n}^{\prime}\left(B\left(x^{\prime}, R\right)\right)-\int_{B\left(x^{\prime}, R\right)} d \mu_{0}^{\prime}
$$

be the point discrepancy. Then, $h_{n, \eta}^{\prime}$ being given by (3.22), for any $0<\eta<1$, $R>2$ and $x^{\prime} \in \mathbb{R}^{d}$, we have

$$
\int_{B\left(x^{\prime}, 2 R\right)}\left|\nabla h_{n, \eta}^{\prime}\right|^{2} \geq C \frac{D\left(x^{\prime}, R\right)^{2}}{R^{d-2}} \min \left(1, \frac{D\left(x^{\prime}, R\right)}{R^{d}}\right),
$$

where $C$ is a constant depending only on $d$ and $\left\|\mu_{0}\right\|_{L^{\infty}}$.

> [!proof]- Proof
> The proof relies on a Cauchy-Schwarz inequality argument which is the basis of the Ginzburg-Landau ball construction that we will see in Chapter 8. We first consider the case that $D:=D\left(x^{\prime}, R\right)>0$. We first note that if
>
> $$
> R+\eta \leq t \leq T:=\min \left(2 R,\left((R+\eta)^{d}+\frac{D}{2 C}\right)^{\frac{1}{d}}\right)
> $$
>
> with $C$ well-chosen, we have
>
> $$
> \begin{aligned}
> -\int_{\partial B\left(x^{\prime}, t\right)} \frac{\partial h_{n, \eta}^{\prime}}{\partial \nu} & =-\int_{B\left(x^{\prime}, t\right)} \Delta h_{n, \eta}^{\prime}=c_{d} \int_{B\left(x^{\prime}, t\right)}\left(\sum_{i=1}^{n} \delta_{x_{i}^{\prime}}^{(\eta)}-\mu_{0}^{\prime}(x)\right) \\
> & \geq c_{d}\left(D-\int_{B\left(x^{\prime}, t\right) \backslash B\left(x^{\prime}, R\right)} \mu_{0}^{\prime}(x) d x\right) \geq c_{d} D-C\left(t^{d}-R^{d}\right) \\
> & \geq \frac{c_{d}}{2} D,
> \end{aligned}
> $$
>
> with $C$ depends on $d$ and $\left\|\mu_{0}\right\|_{L^{\infty}}$, if we choose the same $C$ in (3.44). By the Cauchy-Schwarz inequality, the previous estimate, and explicit integration, there holds
>
> $$
> \begin{aligned}
> \int_{B\left(x^{\prime}, 2 R\right)}\left|E_{\eta}\right|^{2} & \geq \int_{R+\eta}^{T} \frac{1}{\left|\partial B\left(x^{\prime}, t\right)\right|}\left(\int_{\partial B\left(x^{\prime}, t\right)} \frac{\partial h_{n, \eta}^{\prime}}{\partial \nu}\right)^{2} d t \\
> & =C D^{2} \int_{R+\eta}^{T} t^{-(d-1)} d t=C D^{2}(g(R+\eta)-g(T))
> \end{aligned}
> $$
>
> Inserting the definition of $T$ and rearranging terms, one easily checks that we obtain (3.43). There remains to treat the case where $D \leq 0$. This time, we let
>
> $$
> T \leq t \leq R-\eta, \quad T:=\left((R-\eta)^{d}-\frac{D}{2 C}\right)^{\frac{1}{d}}
> $$
>
> and if $C$ is well-chosen we have
>
> $$
> \begin{aligned}
> -\int_{\partial B\left(x^{\prime}, t\right)} \frac{\partial h_{n, \eta}^{\prime}}{\partial \nu} & =-\int_{B\left(x^{\prime}, t\right)} \Delta h_{n, \eta}^{\prime}=c_{d} \int_{B\left(x^{\prime}, t\right)}\left(\sum_{i=1}^{n} \delta_{x_{i}^{\prime}}^{(\eta)}-\mu_{0}^{\prime}(x)\right) \\
> & \leq c_{d}\left(D-\int_{B\left(x^{\prime}, R\right) \backslash B\left(x^{\prime}, t\right)} \mu_{0}^{\prime}(x) d x\right) \leq \frac{c_{d}}{2} D,
> \end{aligned}
> $$
>
> and the rest of the proof is analogous, integrating from $T$ to $R-\eta$. $\square$



The discrepancy in the number of points measures how regular a point distribution is, and, together with its variance, is a very important quantity from the point of view of the analysis of point processes, see e.g. TS. Also in approximation theory, the discrepancy is exactly the measure of the accuracy (or error) in the approximation, see \[Gra, BrGr\].

## 4 Definition(s) and properties of the renormalized energy

In the previous chapter, we have seen a splitting of the Hamiltonian (Proposition 3.3) where a lower order term in the form of a function $\mathcal{H}_{n}$, the "precursor to the renormalized energy", appears. We have worked so far at fixed $n$. The ultimate goal is to find the asymptotic limit of this lower order term as $n \rightarrow+\infty$ : a limiting object will appear which we call the renormalized energy. This energy is the total Coulomb interaction energy of an infinite configuration of points in the whole space in a constant neutralizing background. Such a system in called in physics a jellium. This chapter is devoted to the definition(s) of this limiting object itself and the study of some of its properties, before we proceed in the next chapter with deriving it as the $n \rightarrow+\infty$ limit. Thus this chapter can be read independently from the rest.

### 4.1 Motivation and definitions

The goal of this chapter is to define a total Coulomb interaction for an infinite system of discrete point "charges" in a constant neutralizing background of fixed density $m>0$, related to a potential $h$ that solves (in the sense of distributions)

$$
-\Delta h=c_{d}\left(\sum_{p \in \Lambda} N_{p} \delta_{p}-m\right) \quad \text { in } \mathbb{R}^{d}, \quad \text { for } d \geq 2
$$

where $\Lambda$ is a discrete set of points in $\mathbb{R}^{d}$, and $N_{p}$ are positive integers (the multiplicities of the points), respectively

$$
-\Delta h=c_{d}\left(\sum_{p \in \Lambda} N_{p} \delta_{p}-m \delta_{\mathbb{R}}\right) \quad \text { in } \mathbb{R}^{2}, \text { for } d=1
$$

with $\delta_{\mathbb{R}}$ defined in (3.28). Again, such a system is often called a (classical) jellium in physics. The jellium model was first introduced by \[Wi1\] in the quantum case, and can be viewed as a toy model for matter : the points charges are then atoms, which interact (via electrostatic forces) with a cloud of electrons of density $m$.

The reason why we need to consider such systems is that in the previous chapter we dealt with functions $h_{n}^{\prime}$ that solved a linear equation of the type :

$$
-\Delta h_{n}^{\prime}=c_{d}\left(\sum_{i=1}^{n} \delta_{x_{i}^{\prime}}-\mu_{0}^{\prime}\right) \quad \text { for } \quad d \geq 2,
$$

in which it is easy, at least formally, to pass to the limit $n \rightarrow \infty$. Previously, we had chosen to center the blow-up at, say, the origin 0 (respectively (3.31) for $d=1$ ). We note that, in that case, the density $\mu_{0}^{\prime}\left(x^{\prime}\right)$ equals by definition $\mu_{0}\left(x^{\prime} n^{-1 / d}\right)$, so that, at least if $\mu_{0}$ is sufficiently regular, $\mu_{0}^{\prime}\left(x^{\prime}\right) \rightarrow \mu_{0}(0)$ pointwise as $n \rightarrow+\infty$, i.e. $\mu_{0}^{\prime}$ converges to a constant. It is constant because $\mu_{0}$ varies much slower than the scale of the configuration of discrete points. If we had chosen to blow up around a different point, say $x_{0}$, then we would obtain instead the constant $\mu_{0}\left(x_{0}\right)$ as the limit. This constant is the local density of the neutralizing background charge. As $n \rightarrow+\infty$, the number of points becomes infinite and they fill up the whole space, so that if we blow-up around an origin which lies in the support of $\mu_{0}$ (the droplet $\Sigma$ ), we obtain as a (at least formal) limit as $n \rightarrow+\infty$ of (4.3) an equation of the form (4.1) (resp. (4.2) for $d=1$ ). Figure 4.1 illustrates this blow up procedure around a point $x_{0}$ in $\Sigma$, the support of $\mu_{0}$. The final goal is to derive $\mathcal{W}$ as the governing interaction for the limiting infinite point configurations.

![Figure 1](<https://cdn.mathpix.com/cropped/2dc3ac62-ec3d-49f7-8ef7-ddd579cb3e1e-062.jpg?height=1062&width=1046&top_left_y=1141&top_left_x=618>)

Figure 4.1. An arbitrary blown-up configuration

We may observe that although we do have controls on quantities

$$
\int\left|\nabla h_{n, \eta}^{\prime}\right|^{2}
$$

which in turn give controls on the gradient $\nabla h_{n, \eta}^{\prime}$ and $\nabla h_{n}^{\prime}$ (as seen in Lemma 3.10), we do not fully control $h_{n}^{\prime}$ itself, and thus we will not know its limit $h$ itself. Also note that (4.1) determines $h$ from the data of the points only up to a harmonic function.

Since we will work a lot with the gradient of $h$, it is sometimes convenient to denote it by $E$, standing for "electric field." Indeed, $\nabla h$ physically corresponds to the electric field generated by the charge distribution $\sum_{p} N_{p} \delta_{p}-m$. The equation (4.1) can then be rewritten with left-hand side $-\operatorname{div} E$, since $\operatorname{div} \nabla=\Delta$.

We will give two definitions of the renormalized energy. They rely on the two different ways of subtracting off the self-interaction energy of each charge, that we have already encountered. One definition, à la Bethuel-Brezis-Hélein \[BBH\], was first introduced in \[SS6\] for the study of vortices in the Ginzburg-Landau model and was only originally written down in dimensions 1 and 2. The other one was later introduced in \[RouSe\], it relies on the method of smearing out the charges (or truncating the potential) and works in any dimension $d \geq 2$. It was extended to Riesz interaction kernels $|x|^{-s}$ with $d-2 \leq s<d$ and to the $d=1$ logarithmic case in \[PS\].

In the sequel, $K_{R}$ will denote the $d$-dimensional cubes $[-R, R]^{d}$.

**Definition 4.1** (Admissible electric fields). Let $m$ be a positive number. If $d \geq 2$, we let $\overline{\mathcal{A}}_{m}$ be the set of gradient vector-fields $E=\nabla h$ that belong to $L_{\text {loc }}^{q}\left(\mathbb{R}^{d}, \mathbb{R}^{d}\right)$ for all $q<\frac{d}{d-1},{ }^{1}$ and such that

$$
-\operatorname{div} E=c_{d}\left(\sum_{p \in \Lambda} N_{p} \delta_{p}-m\right) \quad \text { in } \quad \mathbb{R}^{d}
$$

for some discrete set $\Lambda \in \mathbb{R}^{d}$, and $N_{p}$ positive integers; resp. if $d=1$, the set of gradient vector-fields $E=\nabla h \in L_{\text {loc }}^{q}\left(\mathbb{R}^{2}, \mathbb{R}^{2}\right)$ for all $q<2$ such that

$$
-\operatorname{div} E=c_{d}\left(\sum_{p \in \Lambda} N_{p} \delta_{p}-m \delta_{\mathbb{R}}\right) \quad \text { in } \quad \mathbb{R}^{2} .
$$

We also let $\mathcal{A}_{m}$ be the set of gradient vector-fields satisfying the same conditions but with all coefficients $N_{p} \equiv 1$ (i.e. there are no multiple points).

**Definition 4.2** (Renormalized energy by smearing out the charges \[RouSe\]). Let $d \geq 2$. For any $E \in \overline{\mathcal{A}}_{m}$, and any $\eta>0$ we define

$$
E_{\eta}=E-\sum_{p \in \Lambda} N_{p} \nabla f_{\eta}(\cdot-p)
$$

> [!note]- Source note
> ${ }^{1}$ this is simply the best integrability of the gradient of the Coulomb kernel, as seen in Remark 3.11

where $\Lambda$ and $N_{p}$ are associated to $E$ via (4.4), and $f_{\eta}$ is as in (3.9) ; and we let

$$
\mathcal{W}_{\eta}(E)=\limsup _{R \rightarrow+\infty} f_{K_{R}}\left|E_{\eta}\right|^{2}-m c_{d} g(\eta) .
$$

We then define the renormalized energy $\mathcal{W}$ by

$$
\mathcal{W}(E):=\lim _{\eta \rightarrow 0} \mathcal{W}_{\eta}(E) .
$$

We will see below in Proposition 4.6 that this limit exists. We note that one may equivalently define $h_{\eta}$ to be the truncated version of the electrostatic potential, that is

$$
\nabla h_{\eta}=\nabla h-\sum_{p \in \Lambda} N_{p} \nabla f_{\eta}(\cdot-p)
$$

which solves

$$
-\Delta h_{\eta}=c_{d}\left(\sum_{p \in \Lambda} N_{p} \delta_{p}^{(\eta)}-m\right),
$$

and then $E_{\eta}=\nabla h_{\eta}$.

**Definition 4.3** (Renormalized energy by cutting out holes \[SS6, SS8\]). Let $d \geq 2$. For any element $E$ of $\mathcal{A}_{m}$, we define the renormalized energy $W$ by

$$
W(E)=\limsup _{R \rightarrow+\infty} \frac{W\left(E, \chi_{R}\right)}{\left|K_{R}\right|}
$$

where

$$
W\left(E, \chi_{R}\right):=\lim _{\eta \rightarrow 0} \int_{\mathbb{R}^{d} \backslash \cup_{p \in \Lambda} B(p, \eta)} \chi_{R}|E|^{2}-c_{d} g(\eta) \sum_{p \in \Lambda} \chi_{R}(p)
$$

and $\left\{\chi_{R}\right\}_{R>0}$ is any family of cutoff functions on $\mathbb{R}^{2}$ such that

$$
\chi_{R} \equiv 1 \text { on } K_{R-1}, \chi_{R} \equiv 0 \text { in } K_{R}^{c} \text { and }\left\|\nabla \chi_{R}\right\|_{\infty} \text { is uniformly bounded. }
$$

For $d=1$, we define $W(E)$ in the same way, except $K_{R}=[-R, R],\left\{\chi_{R}\right\}$ is a family of functions depending only on the first coordinate in $\mathbb{R}^{2}$, such that $\chi_{R} \equiv 1$ in $K_{R-1} \times \mathbb{R}$ and $\chi_{R} \equiv 0$ on $\left(K_{R} \times \mathbb{R}\right)^{c}$, and

$$
W\left(E, \chi_{R}\right)=\lim _{\eta \rightarrow 0} \int_{\mathbb{R}^{2} \backslash \cup_{p \in \Lambda} B(p, \eta)} \chi_{R}|E|^{2}+2 \pi \log \eta \sum_{p \in \Lambda} \chi_{R}(p)
$$

We wrote down here an equivalent for dimension $d \geq 3$ of the $W$ defined in SS6 in dimension 2. It sufficed to replace $2 \pi$ by $c_{d}$ and $\log \eta$ by $-g(\eta)$. However, the good properties we need for this energy, such as the fact that it is bounded below and its minimum is achieved, have not been written down anywhere. It is likely that the methods we present here for showing this for $\mathcal{W}$ extend to $W$ at least up to dimension 2. However, it is not completely clear that we would be able to derive $W$ from the Coulomb gas Hamiltonian $H_{n}$ in dimension $d \geq 3$.

### 4.2 First properties

Let us now make a few remarks on the definitions and the comparison between them.

- -  Both definitions correspond to computing an average energy per unit volume in the limit of a large box size. It is necessary to do so because the system is infinite and otherwise would have an infinite energy.

- -  It is not a priori clear how to define a total Coulomb interaction of such a "jellium system", first because of the infinite size of the system as we just saw, second because of the lack of local charge neutrality of the system. The definitions we presented avoid having to go through computing the sum of pairwise interaction between particles (it would not even be clear how to sum them), but instead replace it with (renormalized variants of) the extensive quantity $\int|\nabla h|^{2}$ (see (3.8) and the comments following it).

- -  In the definition of $W$, the need for the cut-off functions $\chi_{R}$ is due to the fact that if $\partial K_{R}$ intersects some ball $B(p, \eta)$, then the value of $W$ oscillates wildly between $+\infty$ and $-\infty$. Cutting off by a $C^{1}$ function removes the contribution of the points near the boundary, which is generally negliglible compared to the total volume anyway.

- -  The two definitions correspond to two different ways of "renormalizing" i.e. subtracting off the infinite contribution of the Dirac masses to the energy, but more importantly they correspond to reversing the order of the limits $\eta \rightarrow 0$ and $R \rightarrow+\infty$. As a result the values of $\mathcal{W}$ and $W$ may differ. This is already seen in the fact that $\mathcal{W}$ accepts multiple points (i.e. $N_{p}>1$ ), while $W$ is (formally) infinite for multiple points. Indeed, let us suppose that $N_{p} \geq 2$ for some point $p \in \Lambda$ at distance at least $2 r_{0}$ from its neighbors. Then

  

$$
\int_{B\left(p, r_{0}\right)}\left|E_{\eta}\right|^{2} \approx \int_{B\left(0, r_{0}\right)}\left|N_{p} \nabla g_{\eta}\right|^{2} \approx N_{p}^{2} c_{d} g(\eta) .
$$

  A few such multiple points add in $\mathcal{W}$ an extra contribution of $\left(N_{p}^{2}-N_{p}\right) c_{d} g(\eta)$, which disappears as $R \rightarrow+\infty$ when dividing by $\left|K_{R}\right|$. On the other hand, in the second definition,

  

$$
\int_{B\left(p, r_{0}\right) \backslash B(p, \eta)}|E|^{2} \approx N_{p}^{2} c_{d} g(\eta)
$$

  which gives an extra contribution to $\mathcal{W}$ of order $\left(N_{p}^{2}-N_{p}\right) c_{d} g(\eta)$ and this term diverges to $+\infty$ as $\eta$ tends to 0 .

- -  However, as we will see below, $W$ and $\mathcal{W}$ agree for configurations of points which are "well-separated" i.e. for which all the points are simple and separated by a fixed minimum distance, because in that case the order of the limits can be reversed. We will see below that when dealing with minimizers of these energies, we can reduce to such well-separated configurations.

<!-- -->

- -  The functions $W$ and $\mathcal{W}$ are functions of $\nabla h$ and not only of the points (recall that $h$ may vary by addition of a harmonic function), however one can make them functions of the points only by setting, if $\nu=\sum_{p \in \Lambda} N_{p} \delta_{p}$,

  

$$
\mathbb{W}(\nu)=\inf \left\{\mathcal{W}(E),-\operatorname{div} E=c_{d}(\nu-m)\right\}
$$

  and the same for $W$, that is taking the infimum of $\mathcal{W}(E)$ on the set of gradient vector-fields $E$ that are compatible with $\nu$. Fortunately, these are still measurable as functions of the points, thanks to a measurable selection theorem. For more details, we refer to \[SS7, Sec. 6.6\].

We next gather some properties of $W$ and $\mathcal{W}$ whose proofs can be found in SS6, \[RouSe\] respectively.

**Proposition 4.4** (Properties of $W$ and $\mathcal{W}$ ).

- 1.  For $d=1,2$, the value of $W$ does not depend on the choice of the family $\left\{\chi_{R}\right\}_{R>0}$ as long as it satisfies (4.12).

- 2.  Both $W$ and $\mathcal{W}$ are Borel-measurable on $\mathcal{A}_{m}$ (resp. $\overline{\mathcal{A}}_{m}$ ) (and over $L_{\text {loc }}^{q}$ when extending the functions by $+\infty$ outside their domains of definition).

- 3.  Scaling property : if $E$ belongs to $\mathcal{A}_{m}$ (resp. $\overline{\mathcal{A}}_{m}$ ), then

  

$$
\widehat{E}:=m^{1 / d-1} E\left(\frac{\cdot}{m^{1 / d}}\right) \in \mathcal{A}_{1} \text {, resp. } \overline{\mathcal{A}}_{1} .
$$

  Moreover, we have, if $d \geq 3$,

  

$$
\left\{\begin{array}{l}
\mathcal{W}(E)=m^{2-2 / d} \mathcal{W}(\hat{E}) \\
\mathcal{W}_{\eta}(E)=m^{2-2 / d} \mathcal{W}_{\eta m^{1 / d}}(\hat{E})
\end{array}\right.
$$

  and if $d=1,2$,

  

$$
\left\{\begin{array}{l}
W(E)=m W(\hat{E})-\frac{2 \pi}{d} m \log m \\
\mathcal{W}(E)=m \mathcal{W}(\hat{E})-\frac{2 \pi}{d} m \log m \\
\mathcal{W}_{\eta}(E)=m \mathcal{W}_{\eta m^{1 / d}}(\hat{E})-\frac{2 \pi}{d} m \log m
\end{array}\right.
$$

  One may thus reduce to studying $W$ and $\mathcal{W}$ on $\mathcal{A}_{1}$, resp. $\overline{\mathcal{A}}_{1}$.

- 4.  $\min _{\overline{\mathcal{A}}_{1}} \mathcal{W}$ is finite and achieved for any $d \geq 2$, and $\min _{\mathcal{A}_{1}} W$ is finite and achieved for $d=1,2$. Moreover, for $d=2$ the values of these two minima coincide.

- 5.  The minimum of $\mathcal{W}$ on $\overline{\mathcal{A}}_{1}$, resp. of $W$ on $\mathcal{A}_{1}$ for $d=1,2$, coincides with the limit as $N \rightarrow+\infty$ of the minima of $\mathcal{W}$ on vector-fields that are $(N \mathbb{Z})^{d}$ -periodic (i.e. that live on the torus $\mathbb{T}_{N}=\mathbb{R}^{d} /(N \mathbb{Z})^{d}$ ).

It can be expected that in order to balance charges, the constant $m$, which is the density of the neutralizing background, is also the density of points associated to an $E \in \overline{\mathcal{A}}_{m}$. This is in fact true on average for configurations with finite energy. Let us show it in the case of $\mathcal{W}$ which is easier.

**Lemma 4.5**. Let $E \in \overline{\mathcal{A}}_{m}$ be such that $\mathcal{W}(E)<+\infty$. Then, letting

$$
\nu=-\operatorname{div} E+m=\sum_{p \in \Lambda} N_{p} \delta_{p},
$$

we have

$$
\lim _{R \rightarrow+\infty} \frac{\nu\left(K_{R}\right)}{\left|K_{R}\right|}=m .
$$

> [!proof]- Proof
> First we show that
>
> $$
> \left\{\begin{array}{l}
> \nu\left(K_{R-2}\right) \leq m\left|K_{R}\right|+C R^{\frac{d-1}{2}}\left\|E_{\eta}\right\|_{L^{2}\left(K_{R}\right)} \\
> \nu\left(K_{R+1}\right) \geq m\left|K_{R-1}\right|-C R^{\frac{d-1}{2}}\left\|E_{\eta}\right\|_{L^{2}\left(K_{R}\right)} .
> \end{array}\right.
> $$
>
> Indeed, by a mean value argument, we may find $t \in[R-1, R]$ such that
>
> $$
> \int_{\partial K_{t}}\left|E_{\eta}\right|^{2} \leq \int_{K_{R}}\left|E_{\eta}\right|^{2} .
> $$
>
> Let us next integrate (4.9) over $K_{t}$ and use Green’s formula to find
>
> $$
> \int_{K_{t}} \sum_{p \in \Lambda} N_{p} \delta_{p}^{(\eta)}-m\left|K_{t}\right|=-\int_{\partial K_{t}} E_{\eta} \cdot \nu,
> $$
>
> where $\nu$ denotes the outer unit normal. Using the Cauchy-Schwarz inequality and (4.17), we deduce that
>
> $$
> \left|\int_{K_{t}} \sum_{p \in \Lambda} N_{p} \delta_{p}^{(\eta)}-m\right| K_{t}| | \leq C R^{\frac{d-1}{2}}\left\|E_{\eta}\right\|_{L^{2}\left(K_{R}\right)}
> $$
>
> Since $\eta \leq 1$, by definition of $\nu$ and since the $\delta_{p}^{(\eta)}$ ’s are supported on the $\partial B(p, \eta)$ ’s, we have $\nu\left(K_{R-2}\right) \leq \int_{K_{t}} \sum_{p \in \Lambda} N_{p} \delta_{p}^{(\eta)} \leq \nu\left(K_{R+1}\right)$. The claim (4.16) follows.
>
> Since $\mathcal{W}(E)<+\infty$ then, by definition of $\mathcal{W}$, we have $\mathcal{W}_{\eta}(E)<+\infty$ for some $\eta<1$ (this is all we really use) and it follows that $\int_{K_{R}}\left|E_{\eta}\right|^{2} \leq C_{\eta} R^{d}$ for any $R>1$. Inserting this into (4.16), dividing by $\left|K_{R}\right|$ and letting $R \rightarrow \infty$, we easily get the result. $\square$



### 4.3 Almost monotonicity of $\mathcal{W}_{\eta}$ and lower bound for $\mathcal{W}$

In this section, we prove the analogue of Lemma 3.5 but at the level of the limiting object. By the scaling formula (4.14)-(4.15), it suffices to prove it over the class $\overline{\mathcal{A}}_{1}$.

**Proposition 4.6**. Let $E \in \overline{\mathcal{A}}_{1}$. For any $1>\eta>\alpha>0$ such that $\mathcal{W}_{\alpha}(E)<+\infty$ we have

$$
\mathcal{W}_{\eta}(E) \leq \mathcal{W}_{\alpha}(E)+C \eta
$$

where $C$ depends only on $d$; and thus $\lim _{\eta \rightarrow 0} \mathcal{W}_{\eta}(E)=\mathcal{W}(E)$ always exists. Moreover, $\mathcal{W}_{\eta}$ is bounded below on $\overline{\mathcal{A}}_{1}$ by a constant depending only on $d$.

> [!proof]- Proof
> Let $E \in \overline{\mathcal{A}}_{1}$ and let $E_{\eta}$ be associated via (4.5). Assume $1>\eta>\alpha>0$. Let $K_{R}=[-R / 2, R / 2]^{d}$. Let $\chi_{R}$ denote a smooth cutoff function equal to 1 in $K_{R-3}$ and vanishing outside $K_{R-2}$, with $\left|\nabla \chi_{R}\right| \leq 1$. As in the proof of Lemma 3.5 we note that
>
> $$
> E_{\eta}=E_{\alpha}+\sum_{p \in \Lambda} N_{p} \nabla f_{\alpha, \eta}(x-p)
> $$
>
> and insert to expand
>
> $$
> \begin{aligned}
> & \int_{\mathbb{R}^{d}} \chi_{R}\left|E_{\eta}\right|^{2}-\int \chi_{R}\left|E_{\alpha}\right|^{2} \\
> = & \sum_{p, q \in \Lambda} N_{p} N_{q} \int_{\mathbb{R}^{d}} \chi_{R} \nabla f_{\alpha, \eta}(x-p) \cdot \nabla f_{\alpha, \eta}(x-q)+2 \sum_{p \in \Lambda} N_{p} \int_{\mathbb{R}^{d}} \chi_{R} \nabla f_{\alpha, \eta}(x-p) \cdot E_{\alpha} .
> \end{aligned}
> $$
>
> Using an integration by parts, we may write
>
> $$
> \int_{\mathbb{R}^{d}} \chi_{R}\left|E_{\eta}\right|^{2}-\int_{\mathbb{R}^{d}} \chi_{R}\left|E_{\alpha}\right|^{2} \leq \text { Error }+ \text { Main },
> $$
>
> where
>
> $$
> \begin{aligned}
> \operatorname{Main}:=-\sum_{p, q \in \Lambda} N_{p} N_{q} \int_{\mathbb{R}^{d}} \chi_{R} f_{\alpha, \eta}(x-p) & \Delta f_{\alpha, \eta}(x-q) \\
> & -2 \sum_{p \in \Lambda} N_{p} \int_{\mathbb{R}^{d}} \chi_{R} f_{\alpha, \eta}(x-p) \operatorname{div} E_{\alpha} .
> \end{aligned}
> $$
>
> and
>
> $$
> \begin{aligned}
> \text { Error }:=C \sum_{p, q \in K_{R-1} \backslash K_{R-4}} N_{p} N_{q} \int_{\mathbb{R}^{d}} & \left|f_{\alpha, \eta}(x-p)\right|\left|\nabla f_{\alpha, \eta}(x-q)\right| \\
> & +\sum_{p \in K_{R-1} \backslash K_{R-4}} N_{p} \int_{\mathbb{R}^{d}}\left|f_{\alpha, \eta}(x-p)\right|\left|E_{\alpha}\right| .
> \end{aligned}
> $$
>
> We will work on controlling Error just below, and for now, using the fact that $f_{\alpha, \eta}$ is supported in $B(0, \eta)$, we may write similarly as in the proof of Lemma 3.5:
>
> $$
> \begin{aligned}
> \text { Main } & =c_{d} \sum_{p, q \Lambda} N_{p} N_{q} \int \chi_{R} f_{\alpha, \eta}(x-p)\left(\delta_{q}^{(\eta)}-\delta_{q}^{(\alpha)}\right) \\
> & +2 c_{d} \sum_{p, q \in \Lambda} N_{p} N_{q} \int \chi_{R} f_{\alpha, \eta}(x-p) \delta_{q}^{(\alpha)}-2 c_{d} \sum_{p \in \Lambda} \int \chi_{R} f_{\alpha, \eta}(x-p) \\
> & \quad \leq c_{d} \sum_{p, q \in \Lambda} N_{p} N_{q} \int \chi_{R} f_{\alpha, \eta}(x-p)\left(\delta_{q}^{(\eta)}+\delta_{q}^{(\alpha)}\right)+C \eta \sum_{p \in K_{R-2} \cap \Lambda} N_{p}
> \end{aligned}
> $$
>
> where we have used that $\int\left|f_{\alpha, \eta}\right| \leq C \eta$ in view of (3.17). Since $f_{\alpha, \eta} \leq 0$ it follows that
>
> $$
> \text { Main } \leq C \eta \sum_{p \in K_{R-2} \cap \Lambda} N_{p} .
> $$
>
> Next, to control Error, we partition $K_{R-1} \backslash K_{R-4}$ into disjoint cubes $\mathcal{C}_{j}$ of sidelength centered at points $y_{j}$ and we denote by $\mathcal{N}_{j}=\sum_{p \in \Lambda \cap \mathcal{C}_{j}} N_{p}$. By Lemma 3.12, we have that $\mathcal{N}_{j}^{2} \leq C+C e_{j}$ where
>
> $$
> e_{j}:=\int_{B_{2}\left(y_{j}\right)}\left|E_{\alpha}\right|^{2} .
> $$
>
> Using that the overlap of the $B_{2}\left(y_{j}\right)$ is bounded, we may write
>
> $$
> \sum_{j} \mathcal{N}_{j}^{2} \leq C R^{d-1}+\sum_{j} e_{j} \leq C R^{d-1}+\int_{K_{R} \backslash K_{R-5}}\left|E_{\alpha}\right|^{2} .
> $$
>
> We then may deduce, by separating the contributions in each $\mathcal{C}_{j}$ and using the Cauchy-Schwarz inequality and $\int\left|f_{\alpha, \eta}\right|^{2} \leq C \eta^{d} g^{2}(\alpha)$, that
>
> $$
> \begin{aligned}
> & \text { Error } \leq C \eta^{d} g^{2}(\alpha) \sum_{j} \mathcal{N}_{j}^{2}+C \sum_{j} \eta^{d / 2} g(\alpha) \mathcal{N}_{j} e_{j}^{1 / 2} \leq C \eta^{d} g^{2}(\alpha)\left(\sum_{j} \mathcal{N}_{j}^{2}+\sum_{j} e_{j}\right) \\
> & \leq C \eta^{d} g^{2}(\alpha)\left(R^{d-1}+\int_{K_{R} \backslash K_{R-5}}\left|E_{\alpha}\right|^{2}\right) .
> \end{aligned}
> $$
>
> Returning to (4.21) and (4.22) we have found that
>
> $$
> \begin{gathered}
> \left(\int \chi_{R}\left|E_{\alpha}\right|^{2}-c_{d} \sum_{p \in \Lambda \cap K_{R-4}} N_{p} g(\alpha)\right)-\left(\int \chi_{R}\left|E_{\eta}\right|^{2}-c_{d} \sum_{p \in \Lambda \cap K_{R-4}} N_{p} g(\eta)\right) \geq \\
> -C \eta \sum_{p \in \Lambda \cap K_{R-4}} N_{p}-C \eta^{d} g^{2}(\alpha)\left(R^{d-1}+\int_{K_{R} \backslash K_{R-5}}\left|E_{\alpha}\right|^{2}\right)
> \end{gathered}
> $$
>
> where $C$ depends only on $d$. In view of Lemma 4.5 we have that
>
> $$
> \lim _{R \rightarrow \infty} \frac{1}{R^{d}} \sum_{p \in \Lambda \cap K_{R}} N_{p}=m \quad \lim _{R \rightarrow \infty} \frac{1}{R^{d}} \sum_{p \in \Lambda \cap\left(K_{R} \backslash K_{R-5}\right)} N_{p}=0 .
> $$
>
> In addition, since $\mathcal{W}_{\alpha}(E)<\infty$ and by definition of $\mathcal{W}_{\alpha}$, we must have
>
> $$
> \lim _{R \rightarrow \infty} \frac{1}{R^{d}} \int_{K_{R} \backslash K_{R-5}}\left|E_{\alpha}\right|^{2}=0
> $$
>
> Dividing (4.24) by $R^{d}$ and letting $R \rightarrow+\infty$, we deduce the desired result
>
> $$
> \mathcal{W}_{\alpha}(E)-\mathcal{W}_{\eta}(E) \geq-C \eta .
> $$
>
> It then immediately follows that $\mathcal{W}_{\eta}$ has a limit (finite or infinite) as $\eta \rightarrow 0$, and that $\mathcal{W}_{\eta}(E)$ is bounded below by, say, $\mathcal{W}_{1 / 2}(E)-C m$, which in view of its definition is obviously bounded below by $-c_{d}-C$. $\square$



We deduce the following :

**Corollary 4.7**. $\mathcal{W}$ is bounded below on $\overline{\mathcal{A}}_{m}$ by a constant depending only on $m$ and $d$.

This property, in addition to its intrinsic interest, will turn out to be crucial for us in the next chapter when deriving rigorously $\mathcal{W}$ from the Coulomb gas Hamiltonian, in the limit $n \rightarrow \infty$.

The almost monotonicity property of $\mathcal{W}_{\eta}$ has allowed for a rather simple proof of the boundedness from below of $\mathcal{W}$. This is a place where the analysis differs a lot from that developed for $W$ in SS6: there, it is also proved that $W$ is bounded below, in dimension $d=2$ (it also works for $d=1$ ) but by a different method relying on a "ball construction", à la Jerrard \[Je\] and Sandier Sa\], which only worked in dimensions 1 and 2. The reason why the methods cannot be interchanged is that the order of the limits in the definitions of $W$ and $\mathcal{W}$ are reversed.

### 4.4 Well separated and periodic configurations

In this section, we are going to see how to compute explicitly the renormalized energies for periodic configurations of points. We first remark the equivalence of the two ways of computing the renormalized energy for configurations of points which are well-separated.

**Lemma 4.8** (The energy of well-separated configurations). Let $d \geq 2$. Assume that $h$ solves a relation of the form

$$
-\Delta h=c_{d}\left(\sum_{p \in \Lambda} \delta_{p}-\mu(x)\right) \text { in an open set } \Omega \subset \mathbb{R}^{d}
$$

in the sense of distributions, for some discrete set $\Lambda$, and $\mu \in L^{\infty}(\Omega)$. Assume that the points are well-separated in the sense that for some $r_{0}>0$,

$$
\min \left(\min _{p \neq p^{\prime} \in \Lambda \cap \Omega}\left|p-p^{\prime}\right|, \min _{p \in \Lambda \cap \Omega} \operatorname{dist}(p, \partial \Omega)\right) \geq 2 r_{0}>0 .
$$

Then, letting $h_{\eta}=h+\sum_{p \in \Lambda} f_{\eta}(\cdot-p)$, we have

$$
\begin{aligned}
& \int_{\Omega}\left|\nabla h_{\eta}\right|^{2}-\#(\Lambda \cap \Omega) c_{d} g(\eta) \\
& \quad=\int_{\Omega \backslash \cup_{p \in \Lambda} B(p, \eta)}|\nabla h|^{2}-\#(\Lambda \cap \Omega) c_{d} g(\eta)+\#(\Lambda \cap \Omega) o_{\eta}(1)\|\mu\|_{L^{\infty}(\Omega)},
\end{aligned}
$$

where $o_{\eta}(1) \rightarrow 0$ as $\eta \rightarrow 0$ is a function that depends only on the dimension.

**Remark 4.9**. The result is in fact true with appropriate modification for $\mu$ as in Remark 3.2.

> [!proof]- Proof
> This is quite similar to the proof of Lemma 3.1 or Lemma 3.5. Since $h_{\eta}$ is defined by (4.8), the $B\left(p, r_{0}\right)$ are disjoint and included in $\Omega$, and $f_{\eta}$ is identically 0 outside of $B(0, \eta)$ we may write for any $\eta<r_{0}$, and any $0<\alpha<\eta$,
>
> $$
> \begin{aligned}
> & \int_{\Omega \backslash \cup_{p \in \Lambda} B(p, \alpha)}\left|\nabla h_{\eta}\right|^{2}=\int_{\Omega \backslash \cup_{p \in \Lambda} B(p, \alpha)}|\nabla h|^{2}+\#(\Lambda \cap \Omega) \int_{B(0, \eta) \backslash B(0, \alpha)}\left|\nabla f_{\eta}\right|^{2} \\
> &- 2 \sum_{p \in \Lambda} \int_{B(p, \eta) \backslash B(p, \alpha)} \nabla f_{\eta}(x-p) \cdot \nabla h .
> \end{aligned}
> $$
>
> First we note that since $f_{\eta}=g(\alpha)-g(\eta)$ on $\partial B(0, \alpha)$ and $f_{\eta}=0$ on $\partial B(0, \eta)$, using Green’s formula and (3.10), $\nu$ denoting the outwards pointing unit normal to $\partial B(0, \alpha)$, we have
>
> $$
> \int_{B(0, \eta) \backslash B(0, \alpha)}\left|\nabla f_{\eta}\right|^{2}=-\int_{\partial B(0, \alpha)}(g(\alpha)-g(\eta)) \frac{\partial f_{\eta}}{\partial \nu}=c_{d}(g(\alpha)-g(\eta)) .
> $$
>
> Next, using Green’s formula and (4.25) we have
>
> $$
> \begin{aligned}
> \int_{B(p, \eta) \backslash B(p, \alpha)} & \nabla f_{\eta}(x-p) \cdot \nabla h \\
> & =-c_{d} \int_{B(p, \eta) \backslash B(p, \alpha)} f_{\eta}(x-p) \mu(x) d x-(g(\alpha)-g(\eta)) \int_{\partial B(p, \alpha)} \frac{\partial h}{\partial \nu} .
> \end{aligned}
> $$
>
> For the first term in the right-hand side we write as in (3.17)
>
> $$
> \left|\int_{B(p, \eta) \backslash B(p, \alpha)} f_{\eta}(x-p) \mu(x) d x\right| \leq\|\mu\|_{L^{\infty} o_{\eta}}(1),
> $$
>
> where $o_{\eta}(1)$ depends only on $d$. For the second term, by (4.25) and Green’s theorem again, we have
>
> $$
> -\int_{\partial B(p, \alpha)} \frac{\partial h}{\partial \nu}=c_{d}+O\left(\|\mu\|_{L^{\infty}} \alpha^{d}\right) .
> $$
>
> Inserting these two facts we deduce
>
> $$
> \int_{B(p, \eta) \backslash B(p, \alpha)} \nabla f_{\eta}(x-p) \cdot \nabla h=c_{d}(g(\alpha)-g(\eta))+O\left(\|\mu\|_{L^{\infty}} \alpha^{d} g(\alpha)\right)+\|\mu\|_{L^{\infty} o_{\eta}}(1) .
> $$
>
> Combining this with (4.28) and (4.29), we find
>
> $$
> \begin{aligned}
> & \int_{\Omega \backslash \cup_{p \in \Lambda} B(p, \alpha)}\left|\nabla h_{\eta}\right|^{2}=\int_{\Omega \backslash \cup_{p \in \Lambda} B(p, \alpha)}|\nabla h|^{2} \\
> & \quad+\#(\Lambda \cap \Omega)\left(c_{d} g(\eta)-c_{d} g(\alpha)+o_{\alpha}(1)+\|\mu\|_{L^{\infty} o_{\eta}}(1)+\|\mu\|_{L^{\infty}} O\left(\alpha^{d} g(\alpha)\right)\right) .
> \end{aligned}
> $$
>
> Letting $\alpha \rightarrow 0$, in view of the definition of $W$ in (4.11), we obtain the result. $\square$



**Corollary 4.10** ( $W$ and $\mathcal{W}$ coincide in 2D for well-separated points). Assume $d=2$, and let $E \in \mathcal{A}_{1}$ be such that $\mathcal{W}(E)<+\infty$ and the associated set of points satisfies $\min _{p \neq p^{\prime} \in \Lambda}\left|p-p^{\prime}\right| \geq 2 r_{0}>0$ for some $r_{0}>0$. Then $\mathcal{W}(E)=W(E)$.

For the proof, see RouSe, Prop. 3.3\]. It is very likely that this can be extended at least to dimension $d=3$.

We now turn to periodic configurations, and show that, for them, $W$ or $\mathcal{W}$ can be computed and expressed as a sum of pairwise Coulomb-like interactions between the points. By periodic configuration, we mean a configuration on the fundamental cell of a torus, repeated periodically, which can be viewed as a configuration of $N$ points on a torus (cf. Fig. 4.2).

**Proposition 4.11**. Let $a_{1}, \ldots, a_{N}$ be $N$ points in a torus $\mathbb{T}$ of volume $N$ in $\mathbb{R}^{d}$, $d \geq 2$.

- 1.  If there is a multiple point, then for any $E$ compatible with the points (i.e. such that $-\operatorname{div} E=c_{d}\left(\sum_{i=1} \delta_{a_{i}}-1\right)$, we have $\mathcal{W}(E)=+\infty$.

- 2.  If all points are distinct, letting $H$ be the periodic solution to

  

$$
-\Delta H=c_{d}\left(\sum_{i=1}^{N} \delta_{a_{i}}-1\right), \quad \int_{\mathbb{T}} H=0
$$

![Figure 1](<https://cdn.mathpix.com/cropped/2dc3ac62-ec3d-49f7-8ef7-ddd579cb3e1e-073.jpg?height=506&width=869&top_left_y=424&top_left_x=527>)

Figure 4.2. Periodic configurations

then any other periodic $E$ compatible with the points satisfies

$$
\mathcal{W}(E) \geq \mathcal{W}(\nabla H) .
$$

Moreover,

$$
\mathcal{W}(\nabla H)=\frac{c_{d}^{2}}{N} \sum_{i \neq j} G\left(a_{i}-a_{j}\right)+c_{d}^{2} \lim _{x \rightarrow 0}\left(G-\frac{g}{c_{d}}\right)
$$

where $G$, the Green function of the torus, solves

$$
-\Delta G=\delta_{0}-\frac{1}{|\mathbb{T}|} \text { over } \mathbb{T}, \quad \int_{\mathbb{T}} G=0 .
$$

- 3.  If $d=2$, the same results hold true with $W$ instead of $\mathcal{W}$.

- 4.  If $d=1$ and $g(x)=-\log |x|$, the same results hold true with $W, c_{d}=2 \pi$ and $H$ the solution on $\mathbb{R} /(N \mathbb{Z}) \times \mathbb{R}$ with zero-mean on the real axis of

  

$$
\begin{gathered}
-\Delta H=2 \pi\left(\sum_{i=1}^{N} \delta_{a_{i}}-\delta_{\mathbb{R}}\right), \\
G(x)=-\frac{1}{2 \pi} \sum_{i \neq j} \log \left|2 \sin \frac{\pi x}{N}\right|,
\end{gathered}
$$

  - i.e. we have

    

$$
W(\nabla H)=-\frac{2 \pi}{N} \sum_{i \neq j} \log \left|2 \sin \frac{\pi\left(a_{i}-a_{j}\right)}{N}\right|-2 \pi \log \frac{2 \pi}{N} .
$$

> [!proof]- Proof
> We start with the first assertion : let $N_{i}$ be the multiplicity of $a_{i}$. We have $\sum_{i} N_{i}=N$. On the torus, for any $E$ compatible with the points, we have the basic lower bound
>
> $$
> \int_{\mathbb{T}}\left|E_{\eta}\right|^{2} \geq c_{d} \sum_{i} N_{i}^{2} g(\eta)-C N .
> $$
>
> This can be proven with calculations similar to the proof of Lemma 4.8, but we give instead one relying on a similar argument to the proof of Lemma 3.12. Letting $r>0$ be the minimal distance from $a_{i}$ to the other points, we may write, using the Cauchy-Schwarz inequality and Stokes’s theorem
>
> $$
> \begin{aligned}
> \int_{B\left(a_{i}, r\right)}\left|E_{\eta}\right|^{2} & \geq \int_{\eta}^{r}\left(\frac{1}{|\partial B(0, t)|}\left(\int_{\partial B\left(a_{i}, t\right)} E_{\eta} \cdot \nu\right)^{2}\right) d t \\
> & =\frac{1}{|\partial B(0,1)|} \int_{\eta}^{r} \frac{1}{t^{d-1}}\left(c_{d}\left(N_{i}-|B(0,1)| t^{d}\right)\right)^{2} d t
> \end{aligned}
> $$
>
> where we used the relation $-\operatorname{div} E_{\eta}=c_{d}\left(\sum_{i=1}^{n} \delta_{a_{i}}^{(\eta)}-1\right)$. Using then (2.4) and integrating explicitly, we obtain
>
> $$
> \int_{B\left(a_{i}, r\right)}\left|E_{\eta}\right|^{2} \geq \frac{d-2}{c_{d}} c_{d}^{2} \frac{g(\eta)-g(r)}{d-2}\left(N_{i}^{2}-C N_{i}\right)
> $$
>
> where $C$ depends on $d$ and $r$, and this implies (4.36). Meanwhile, by periodicity, we have that
>
> $$
> \mathcal{W}(E)=\liminf _{\eta \rightarrow 0}\left(\frac{1}{|\mathbb{T}|} \int_{\mathbb{T}}\left|E_{\eta}\right|^{2}-c_{d} g(\eta)\right) .
> $$
>
> Since the volume $|\mathbb{T}|=N$, it follows that
>
> $$
> \mathcal{W}(E) \geq \frac{1}{N}\left(\sum_{i} N_{i}^{2}-N\right) c_{d} g(\eta)-C
> $$
>
> and the limit as $\eta \rightarrow 0$ of this quantity is $+\infty$ unless $\sum_{i} N_{i}^{2}=N$, which imposes that all the multiplicities $N_{i}$ be equal to 1. The same goes for $W$ (for which we already know that multiple points give infinite value).
>
> Let us now prove the second assertion. Assume now that $E_{1}$ and $E_{2}$ are two admissible periodic gradient vector-fields, with $E_{1}=\nabla h_{1}$ and $E_{2}=\nabla h_{2}$. Since $\Delta\left(h_{1}-h_{2}\right)=0, E_{1}$ and $E_{2}$ differ by the gradient of a harmonic function, but they are also periodic so this difference must in fact be a constant vector $\vec{c}$, and the same for $\left(E_{1}\right)_{\eta}$ and $\left(E_{2}\right)_{\eta}$. We can then compute
>
> $$
> \int_{\mathbb{T}}\left|\left(E_{1}\right)_{\eta}\right|^{2}-\int_{\mathbb{T}}\left|\left(E_{2}\right)_{\eta}\right|^{2}=\int_{\mathbb{T}}|\vec{c}|^{2}+2 \vec{c} \cdot \int_{\mathbb{T}}\left(E_{2}\right)_{\eta} .
> $$
>
> If $E_{2}=\nabla H$ for some $H$ periodic, then $\int_{\mathbb{T}}\left(E_{2}\right)_{\eta}=\int_{\mathbb{T}} \nabla H_{\eta}=0$, hence we deduce (4.31).
>
> Let us now turn to the proof of (4.32). Let $H$ be the periodic solution with mean zero. It is easy to see that $H(x)=c_{d} \sum_{i=1}^{N} G\left(x-a_{i}\right)$ with $G$ the Green function defined in the proposition, and thus $H_{\eta}(x)=c_{d} \sum_{i=1}^{N} G\left(x-a_{i}\right)-\sum_{i=1}^{n} f_{\eta}\left(x-a_{i}\right)$. Also $G=\frac{1}{c_{d}} g+\phi$ with $\phi$ a continuous function. Inserting all this and using Green’s formula, we find
>
> $$
> \begin{aligned}
> \int_{\mathbb{T}}\left|\nabla H_{\eta}\right|^{2} & =-\int_{\mathbb{T}} H_{\eta} \Delta H_{\eta} \\
> & =c_{d} \int_{\mathbb{T}}\left(c_{d} \sum_{i=1}^{N} G\left(x-a_{i}\right)-\sum_{i=1}^{N} f_{\eta}\left(x-a_{i}\right)\right)\left(\sum_{j=1}^{N} \delta_{a_{j}}^{(\eta)}-\frac{1}{N}\right) \\
> & =N c_{d}\left(g(\eta)+c_{d} \phi(0)\right)+c_{d}^{2} \sum_{i \neq j} G\left(a_{i}-a_{j}\right)+c_{d} \int_{B(0, \eta)} f_{\eta}+o(1)
> \end{aligned}
> $$
>
> as $\eta \rightarrow 0$, where we have used that $f_{\eta}$ vanishes on $\partial B(0, \eta)$ where $\delta_{0}^{(\eta)}$ is supported, and that $\int_{\mathbb{T}} G=0$. Using (3.17), letting $\eta \rightarrow 0$ and dividing by $N$ gives (4.32).
>
> For the third assertion, if all the points are simple and the configuration is periodic, it follows that the points are well-separated, i.e. satisfy the assumptions of Lemma 4.8. Thus we know that
>
> $$
> \int_{\mathbb{T}}\left|E_{\eta}\right|^{2}-N c_{d} g(\eta)=\lim _{\eta \rightarrow 0} \int_{\mathbb{T} \backslash \cup_{i=1}^{N} B\left(a_{i}, \eta\right)}|E|^{2}-N c_{d} g(\eta)+o_{\eta}(1)
> $$
>
> and this immediately proves the identity
>
> $$
> \mathcal{W}(E)=\frac{1}{|\mathbb{T}|}\left(\lim _{\eta \rightarrow 0} \int_{\mathbb{T} \backslash \cup_{i=1}^{N} B\left(a_{i}, \eta\right)}|E|^{2}-N c_{d} g(\eta)\right)=W\left(E, \mathbf{1}_{\mathbb{T}}\right),
> $$
>
> with the notation of (4.11). At this point, one can also check that in dimension $d=2$, the right hand side is also equal to $W(E)$ in this setting (this requires a little more care to show that the effect of the cut-off function is negligible, see \[SS6\] for details). This implies the results of the third item.
>
> The proof of item 4 is very similar, we refer to SS6, SS8 for details. In the case of dimension 1, the suitable Green function $G$ can be explicitly solved by Fourier series, and one finds the formula (4.34). $\square$



In dimension $d \geq 2$, equation (4.33) can also be solved somewhat explicitly. For a torus $\mathbb{T}=\mathbb{R}^{d} /\left(\mathbb{Z} \vec{u}_{1}+\cdots+\mathbb{Z} \vec{u}_{d}\right)$ of volume $N$, corresponding to the lattice $\Lambda=\mathbb{Z} \vec{u}_{1}+\ldots \mathbb{Z} \vec{u}_{d}$ in $\mathbb{R}^{d}$, one may first express $G$ solving

$$
-\Delta G=\delta_{0}-\frac{1}{|\mathbb{T}|}=\delta_{0}-\frac{1}{N}, \quad \int_{\mathbb{T}} G=0
$$

as a Fourier series :

$$
G=\sum_{\vec{k} \in \Lambda^{*}} c_{\vec{k}} e^{2 i \pi \vec{k} \cdot \vec{x}},
$$

where $\Lambda^{*}$ is the dual lattice of $\Lambda$, that is

$$
\Lambda^{*}=\left\{\vec{q} \in \mathbb{R}^{d}, \vec{q} \cdot \vec{p} \in \mathbb{Z} \text { for all } \vec{p} \in \Lambda\right\} \text {. }
$$

Plugging this into (4.41), one sees that the coefficients $c_{\vec{k}}$ must satisfy the relations

$$
-(2 i \pi)^{2}|\vec{k}|^{2} c_{\vec{k}}=1-\delta_{\vec{k}, 0}
$$

where $\delta_{\vec{k}, 0}$ is 0 unless $\vec{k}=0$, and $c_{0}=\int_{\mathbb{T}} G=0$ by assumption. This is easily solved by $c_{\vec{k}}=\frac{1}{4 \pi^{2}|\vec{k}|^{2}}$ for $\vec{k} \neq 0$, hence the formula

$$
G(\vec{x})=\sum_{\vec{k} \in \Lambda^{*} \backslash\{0\}} \frac{e^{2 i \pi \vec{k} \cdot \vec{x}}}{4 \pi^{2}|\vec{k}|^{2}} .
$$

Such a series is called an Eisenstein series, cf. Lan for reference and formulas on Eisenstein series.

### 4.5 Partial results on the minimization of $W$ and $\mathcal{W}$, and the crystallization conjecture

We have seen in item 5 of Proposition 4.4 that the minima of $\mathcal{W}$ and $W$ can be achieved as limits of the minima over periodic configurations (with respect to larger and larger tori). On the other hand, Proposition 4.11 provides a more explicit expression for periodic configurations. In dimension $d=1$ (and in that case only) we know how to use this expression (4.35) to identify the minimum over periodic configurations : a convexity argument (for which we refer to SS8, Prop. 2.3\]) shows that the minimum is achieved when the points are equally spaced, in other words for the lattice or crystalline distribution $\mathbb{Z}$ (called "clock distribution" in the context of orthogonal polynomials, cf. \[Sim\]). Combining with the result of item 5 of Proposition 4.4 allows to identify $\min _{\mathcal{A}_{1}} W$ :

**Theorem 4.1** (The regular lattice is the minimizer in 1D \[SS8\]). If $d=1$, we have

$$
\min _{\mathcal{A}_{1}} W=-2 \pi \log (2 \pi)
$$

and this minimum is achieved by gradients of periodic potentials $h$ associated to the lattice (or clock) distribution $\Lambda=\mathbb{Z}$.

Of course, the minimum over any $\mathcal{A}_{m}$ is deduced from this by scaling (cf. (4.15)). There is no uniqueness of minimizers, however a uniqueness result can be proven when viewing $W$ as a function of stationary point processes, cf. Leb.

In higher dimension, determining the value of $\min W$ or $\min \mathcal{W}$ is an open question, even though it would suffice to be able to minimize in the class of periodic configurations with larger and larger period, using the formula (4.32). The only question that we can answer so far is that of the minimization over the restricted class of pure lattice configurations, in dimension $d=2$ only, i.e. vector fields which are gradient of functions that are periodic with respect to a lattice $\mathbb{Z} \vec{u}+\mathbb{Z} \vec{v}$ with $\operatorname{det}(\vec{u}, \vec{v})=1$, corresponding to configurations of points that can be identified with $\mathbb{Z} \vec{u}+\mathbb{Z} \vec{v}$. In this case, we have :

**Theorem 4.2** (The triangular lattice is the minimizer over lattices in 2D). The minimum of $W$, or equivalently $\mathcal{W}$, over this class of vector fields is achieved uniquely by the one corresponding to the triangular "Abrikosov" lattice.

Here the triangular lattice means $\mathbb{Z}+\mathbb{Z} e^{i \pi / 3}$, properly scaled, i.e. what is called the Abrikosov lattice in the context of superconductivity, cf. Chap. 1.

When restricted to lattices, $W$ corresponds to a "height" of the associated flat torus (in Arakelov geometry). With that point of view, the result was already known since \[OSP\], a fact we had not been aware of. The same result was also obtained in \[CO\] for a similar energy. We next give a sketch of the proof from \[SS6\], which is not very difficult thanks to the fact that it reduces (as OSP does) to the same question for a certain modular function, which was solved by number theorists in the 50’s and 60’s.

> [!proof]- Proof of Theorem 4
> 2. Proposition 4.11, more specifically (4.32), provides an explicit formula for the renormalized energy of such periodic configurations. Using (4.43) to express $G$, and denoting by $H_{\Lambda}$ the periodic solution associated with (4.30), we find that
>
> $$
> \mathcal{W}\left(\nabla H_{\Lambda}\right)=\lim _{x \rightarrow 0}\left(\sum_{\vec{k} \in \Lambda^{*} \backslash\{0\}} \frac{e^{2 i \pi \vec{k} \cdot \vec{x}}}{4 \pi^{2}|\vec{k}|^{2}}+2 \pi \log x\right) .
> $$
>
> By using either the "first Kronecker limit formula" (cf. \[Lan\]) or a direct computation, one shows that in fact
>
> $$
> \mathcal{W}\left(\nabla H_{\Lambda}\right)=C_{1}+C_{2} \lim _{x \rightarrow 0, x>0}\left(\sum_{\vec{k} \in \Lambda^{*} \backslash\{0\}} \frac{1}{|\vec{k}|^{2+x}}-\int_{\mathbb{R}^{2}} \frac{d y}{1+|y|^{2+x}}\right),
> $$
>
> where $C_{1}$ and $C_{2}>0$ are constants. The series $\sum_{\vec{k} \in \Lambda^{*} \backslash\{0\}} \frac{1}{|\vec{k}|^{2+x}}$ that appears is now the "Epstein Zeta function" of the dual lattice $\Lambda^{*}$. The first Kronecker limit formula allows to pass from one modular function, the Eisenstein series, to another, the Epstein Zeta function. Note that both formulas (4.44) and (4.45), when $x \rightarrow 0$, correspond to two different ways of regularizing the divergent series $\sum_{p \in \Lambda^{*} \backslash\{0\}} \frac{1}{|p|^{2}}$, and they are in fact explicitly related.
>
> The question of minimizing $\mathcal{W}$ among lattices is then reduced to minimizing the Epstein Zeta function
>
> $$
> \Lambda \mapsto \zeta_{\Lambda}(x):=\sum_{\vec{k} \in \Lambda\{0\} 0} \frac{1}{|k|^{2+x}}
> $$
>
> as $x \rightarrow 0$. But results from Cas, Ran, Enno1, Enno2, Dia, Mont assert that
>
> $$
> \zeta_{\Lambda}(x) \geq \zeta_{\Lambda_{\text {triang }}}(x), \forall x>0
> $$
>
> and the equality holds if and only if $\Lambda=\Lambda_{\text {triang }}$ (the triangular lattice). Because that lattice is self-dual, it follows that it is the unique minimizer. $\square$



One may ask whether this triangular lattice does achieve the global minimum of $W$ and $\mathcal{W}$. The fact that the Abrikosov lattice is observed in superconductors, combined with the fact - which we will see later - that $W$ can be derived as the limiting minimization problem of Ginzburg-Landau, justify to conjecture this :

**Conjecture 4.1**. In dimension $d=2$, the value of $\min _{\mathcal{A}_{1}} W=\min _{\overline{\mathcal{A}}_{1}} \mathcal{W}$ is equal to the value at the vector field associated to the triangular lattice of volume 1.

It was recently proven in Bet that this conjecture is equivalent to a conjecture of Brauchart-Hardin-Saff \[BHS\] on the next order term in the asymptotic expansion of the minimal logarithmic energy on the sphere (an important problem in approximation theory, also related to Smale’s "7th problem for the 21st century"), which is obtained by formal analytic continuation, hence by very different arguments. This thus reinforces the plausibility of this conjecture.

In dimension $d \geq 3$ the computation of the renormalized energy restricted to the class of lattices holds but the meaning of (4.45) is not clear. The minimization of the Epstein Zeta function over lattices is then an open question (except in dimensions 8 and 24). In dimension 3, both the FCC (face centered cubic) and BCC (boundary centered cubic) lattices (cf. Fig. 4.3) could play the role of the triangular lattice, but it is only conjectured that FCC is a local minimizer (cf. SaSt\]), and so by duality BCC can be expected to minimize $\mathcal{W}$.

Similarly, one may conjecture that, at least (and probably only) in low dimensions, the minimum of $\mathcal{W}$ is achieved by some particular lattice.

Proving the conjecture belongs to the wider class of crystallization problems. A typical question of this sort is, given a potential $V$ in any dimension, to determine the point positions that minimize

$$
\sum_{i \neq j} V\left(x_{i}-x_{j}\right)
$$

(with some kind of boundary condition), or rather

$$
\lim _{R \rightarrow \infty} \frac{1}{\left|B_{R}\right|} \sum_{i \neq j, x_{i}, x_{j} \in B_{R}} V\left(x_{i}-x_{j}\right),
$$

![Figure 1](<https://cdn.mathpix.com/cropped/2dc3ac62-ec3d-49f7-8ef7-ddd579cb3e1e-079.jpg?height=375&width=845&top_left_y=423&top_left_x=538>)

Figure 4.3. BCC and FCC lattices

and to determine whether the minimizing configurations are perfect lattices. Such questions are fundamental in order to understand the crystalline structure of matter. They also arise in the arrangement of Fekete points \[SK\] and the "Cohn-Kumar conjecture" \[CoKu\]. One should immediately stress that there are very few positive results in that direction in the literature (in fact it is very rare to have a proof that the solution to any minimization problem is periodic). Some exceptions include the two-dimensional sphere packing problem, for which Radin \[Ra\] showed that the minimizer is the triangular lattice, and an extension of this by Theil Th for a class of very short range Lennard-Jones potentials. The techniques used there do not apply to Coulomb interactions, which are much longer range. Let us mention another recent positive result. The question of minimization of $\mathcal{W}$ can also be very informally rephrased as that of finding

$$
\min "\left\|\sum_{p} \delta_{p}-1\right\|_{\left(H^{1}\right)^{*}} "
$$

where the quantity is put between brackets to recall that $\delta_{p}$ does not really belong to the dual of the Sobolev space $H^{1}$ but rather has to be computed in the renormalized way that defines $\mathcal{W}$. A closely related problem is to find

$$
\min \left\|\sum_{p} \delta_{p}-1\right\|_{\mathrm{Lip}^{*}},
$$

and it turns out to be much easier. It is shown by Bourne-Peletier-Theil in BPT with a relatively short proof that again the triangular lattice achieves the minimum.

We finish by referring to some extra results. With Rota Nodari, in \[RNSe\], we showed the equivalence between several ways of phrasing the minimization of $W$ in dimension 2 over a finite size box : minimization with prescribed boundary trace and minimization among periodic configurations. In all cases, we were able to prove, in the spirit of \[ACO\], that the energy density and the points were uniformly distributed at any scale \>\> 1, in good agreement with (but of course much weaker than!) the conjecture of periodicity of the minimizers.

Even though the minimization of $\mathcal{W}$ is only conjectural, it is natural to view it as (or expect it to be) a quantitative "measure of disorder" of a configuration of points in the plane. In this spirit, with Borodin \[BSe\], we used $W$ (or rather a variant of it) in dimensions 1 and 2 to quantify and compute explicitly the disorder of some classic random point processes in the plane and on the real line.

## 5 Deriving $\mathcal{W}$ as the large $n$ limit : lower bound via a general abstract method

Our goal in this chapter is to pass to the limit $n \rightarrow \infty$ in the results obtained in Chapter 3, starting from Proposition 3.6, in order to extract $\mathcal{W}$ as a limiting energy. The main task is to obtain a lower bound in the limit $n \rightarrow \infty$, which is expressed in terms of an average of $\mathcal{W}$ with respect to a suitable measure that encodes all the possible blow-up profiles. This is accomplished via a general method which can be formulated abstractly, and which we start by presenting.

### 5.1 Lower bound for 2-scales energies

In this section we present the abstract framework which serves to prove lower bounds on energies containing two scales (one much smaller than the other). The question is to deduce from a $\Gamma$-convergence (as defined in section 2.1) result at a certain scale a statement at a larger scale. The framework can thus be seen as a type of $\Gamma$-convergence result for 2-scale energies. The lower bound is expressed in terms of a probability measure, which can be seen as a Young measure on profiles (i.e. limits of the configuration functions viewed in the small scale). The method is similar in spirit to that of Alberti-Müller AlMu, where they introduce what they call "Young measures on micropatterns," but differs a bit, in particular in the fact that it is based on the use of Wiener’s multiparameter ergodic theorem, following a suggestion of S. R. S. Varadhan.

Let us first give a rough idea of the type of situation we wish to consider. Let us assume we want to bound from below an energy which is the average over large (as $\varepsilon \rightarrow 0$ ) domains $\Omega_{\varepsilon}$ of some nonnegative energy density $e_{\varepsilon}(u)$, defined on a space of functions $X$ (functions over $\mathbb{R}^{n}$ ), $f_{\Omega_{\varepsilon}} e_{\varepsilon}(u(x)) d x$, and we know the $\Gamma$-liminf behavior of $e_{\varepsilon}(u)$ on small (i.e. here, bounded) scales - here the two scales are the finite scale 1 and the large scale corresponding to the diameter of the large domain $\Omega_{\varepsilon}$. By this we mean that we know how to obtain bounds from below independent of $\varepsilon$, say for example we can prove that

$$
\liminf _{\varepsilon \rightarrow 0} \int_{B_{R}} e_{\varepsilon}(u) d x \geq \int_{B_{R}} e(u) d x .
$$

However we cannot always directly apply such a knowledge to obtain a lower bound on the average over large domains : A natural idea is to cut the domain $\Omega_{\varepsilon}$ into boxes of fixed size $R$, to obtain lower bounds on each box (say of the type (5.1)) and add them together. By doing so, we may lose some information on the behavior of the function on the boundary of the boxes, which would be necessary to obtain a nontrivial lower bound. Moreover, we only get a lower bound by a number (related to the minimal value that the lower bound can take, say e.g. $\left.\min _{u} \int_{B_{R}} e(u) d x\right)$, while we would prefer instead a lower bound which is still a function depending on the $u$ ’s, i.e. on limits of the configuration $u_{\varepsilon}$. This is achieved by using the multiparameter ergodic theorem, as we shall now describe.

Let us turn to more precise statements. Let $\Omega$ be a compact set of positive measure in $\mathbb{R}^{d}$, satisfying

$$
\lim _{\varepsilon \rightarrow 0} \frac{|(\Omega+\varepsilon x) \Delta \Omega|}{|\Omega|}=0
$$

(where △ denotes the symmetric difference between sets). For each $\varepsilon$, let $f_{\varepsilon}(x, u)$ be a functional depending on $x$, defined on a space of functions on $\mathbb{R}^{d}$, assumed to be a Polish space, and denoted $X$. We require $f_{\varepsilon}$ to be measurable functions on $\Omega \times X$. Let us emphasize that $u$ lives on the blown-up sets $\frac{1}{\varepsilon} \Omega$, i.e. on the large scale, whereas $x \in \Omega$ lives on the small scale.

**Example 5.1**. The function given by

$$
f_{\varepsilon}(x, u)=\int p(x) e_{\varepsilon}(u) \chi(y) d y
$$

where $\chi$ is a cut-off function supported in $B(0,1), e_{\varepsilon}$ is the energy density, and $p$ is a function on $\Omega$. The function $p$ can be interpreted as a weight depending on $x$, if $p$ is constant then the functionals $f_{\varepsilon}(x, \cdot)$ do not depend on $x$.

We denote by $\theta_{\lambda}$ the action of $\mathbb{R}^{d}$ on the space $X$ by translations, i.e. $\theta_{\lambda} u=$ $u(\lambda+\cdot)$ (it could be a more general action, but for the applications we have in mind, the action of translations is really what we need), and we require that $(\lambda, u) \mapsto \theta_{\lambda} u$ is continuous with respect to each variable. We also define the following groups of transformations on $\mathbb{R}^{d} \times X$ :

$$
T_{\lambda}^{\varepsilon}(x, u)=\left(x+\varepsilon \lambda, \theta_{\lambda} u\right), \quad T_{\lambda}(x, u)=\left(x, \theta_{\lambda} u\right) .
$$

We assume we are looking at a global energy of the form

$$
F_{\varepsilon}(u)=\int_{\Omega} f_{\varepsilon}\left(x, \theta_{\frac{x}{\varepsilon}} u\right) d x
$$

**Example 5.2**. If the local functional $f_{\varepsilon}(x, u)$ is given by

$$
f_{\varepsilon}(x, u)=\int_{y \in \mathbb{R}^{d}} e_{\varepsilon}(u) \chi(y) d y
$$

where $\chi(y)$ is a cut-off function of integral 1 supported in say $B(0,1)$, and $e_{\varepsilon}$ is the local energy density (this is the simpler case of Example 5.1 where $f_{\varepsilon}(x, u)$ does not depend on $x$ ), then, with the previous definition, $F_{\varepsilon}$ is equal to

$$
\begin{aligned}
F_{\varepsilon}(u) & =f_{x \in \Omega}\left[\int_{y \in \mathbb{R}^{d}} \chi(y) e_{\varepsilon}\left(u\left(\frac{x}{\varepsilon}+y\right)\right) d y\right] d x \\
& =\frac{\varepsilon^{d}}{|\Omega|} \int_{y \in \mathbb{R}^{d}} \int_{\frac{1}{\varepsilon} \Omega+y} \chi(y) e_{\varepsilon}(u(z)) d y d z \\
& \approx \frac{\varepsilon^{d}}{|\Omega|} \int_{\frac{1}{\varepsilon} \Omega}\left[\int_{y} \chi(y) d y\right] e_{\varepsilon}(u(z)) d z=\int_{\frac{1}{\varepsilon} \Omega} e_{\varepsilon}(u(z)) d z .
\end{aligned}
$$

The first equality is simply a change of variables $z=\frac{x}{\varepsilon}+y$. Between the second and the third line, we note that the sets $\frac{1}{\varepsilon} \Omega+y$ over which we integrate are almost constant : $\frac{1}{\varepsilon} \Omega$ is of size $\frac{1}{\varepsilon} \gg 1$ and we translate it by a small $y \in B(0,1)$. Therefore, an application of Fubini’s theorem and the use of (5.2) allow us to exchange the integration over $y \in \mathbb{R}^{d}$ and the one over $z \in \frac{1}{\varepsilon} \Omega+y \approx \frac{1}{\varepsilon} \Omega$. Writing $f_{\frac{1}{\varepsilon} \Omega} e_{\varepsilon}(u(z)) d z$ in this fashion can be seen as a way to use a smooth partition of unity.

We will make the following assumptions :

- (i)  (bound from below) The functionals $f_{\varepsilon}$ are bounded below by a constant independent of $\varepsilon$ (for convenience we suppose, up to adding a constant, that $f_{\varepsilon} \geq 0$ ).

- (ii)  (coercivity and $\Gamma$-liminf) There exists a nonnegative measurable function $f$ on $\Omega \times X$, such that the following holds : if the quantities

  

$$
\int_{K_{R}} f_{\varepsilon}\left(T_{\lambda}^{\varepsilon}\left(x_{\varepsilon}, u_{\varepsilon}\right)\right) d \lambda
$$

  are bounded (when $\varepsilon \rightarrow 0$ ) for any $R$, then $\left(x_{\varepsilon}, u_{\varepsilon}\right)$ has a convergent subsequence, converging to some $(x, u)$ and

  

$$
\liminf _{\varepsilon \rightarrow 0} f_{\varepsilon}\left(x_{\varepsilon}, u_{\varepsilon}\right) \geq f(x, u) .
$$

The next step is to define what we announced as "Young measures on profiles." For $u$ in $X$, we let $P_{\varepsilon}$ be the probability measure on $\Omega \times X$ obtained by pushing forward the normalized Lebesgue measure on $\Omega$ by the map

$$
\left\{\begin{aligned}
\Omega & \rightarrow \Omega \times X \\
x & \mapsto\left(x, \theta_{\frac{x}{\varepsilon}} u\right) .
\end{aligned}\right.
$$

It is equivalent to define $P_{\varepsilon}$ as the probability measure such that for any $\Phi \in$ $C^{0}(\Omega \times X)$ :

$$
\int \Phi(x, v) d P_{\varepsilon}(x, v)=\int_{\Omega} \Phi\left(x, \theta_{\frac{x}{\varepsilon}} u\right) d x .
$$

We are thus considering the probability measures on the translates of the blow-ups of a given function $u$ with the average obtained by centering the blow-up uniformly over the points of $\Omega$. Formally one can write :

$$
P_{\varepsilon}=\int_{\Omega} \delta_{\left(x, \theta_{\frac{x}{\varepsilon}} u\right)} d x
$$

One can also be more precise by viewing $u \mapsto P_{\varepsilon}$ as an embedding

$$
\left\{\begin{aligned}
\phi_{\varepsilon}: & X \rightarrow \mathcal{P}(\Omega \times X) \\
& u \mapsto f_{\Omega} \delta\left(x, \theta_{\frac{x}{\varepsilon}} u\right) d x
\end{aligned}\right.
$$

where $\mathcal{P}(S)$ denotes the space of Borel probability measures on $S$. Note that the first variable $x$ is just there to keep the memory of the blow-up center. The first marginal of $P_{\varepsilon}$ is always equal to the normalized Lebesgue measure on $\Omega$, regardless of the function $u$. Also, the probability here is that of an analyst : the embedding $\phi_{\varepsilon}$ is completely deterministic.

If $P_{\varepsilon}=\phi_{\varepsilon}\left(u_{\varepsilon}\right)$ for a sequence of functions $u_{\varepsilon}$ has a limit as $\varepsilon \rightarrow 0$, that limit can be seen as a Young measure, but encoding the whole blown-up profiles $u=\lim _{\varepsilon \rightarrow 0} \theta_{\frac{x}{\varepsilon}} u_{\varepsilon}$ rather than only the limiting values of $u_{\varepsilon}$ at $x$, as is the case with the usual definition of Young measures (for which we refer to \[Eva\]). For example, if the functions $u$ represent distributions of points, and if these form a lattice packed at scale $\varepsilon$, the result is the average over a fundamental domain of the lattice "seen" from every possible origin. In a more general situation, $P$ encodes the respective weights of the possible point patterns that emerge locally. One could imagine for example in dimension 2 a probability with weigth $p$ on triangular lattice configurations and weight $1-p$ on square lattice configurations.

By definition of $P_{\varepsilon}$, we can rewrite the global energy $F_{\varepsilon}$ as the integral of the local energy $f_{\varepsilon}$ with respect to $P_{\varepsilon}$ :

$$
F_{\varepsilon}\left(u_{\varepsilon}\right)=f_{\Omega} f_{\varepsilon}\left(x, \theta_{\frac{x}{\varepsilon}} u_{\varepsilon}\right) d x=\int_{\Omega \times X} f_{\varepsilon}(x, v) d P_{\varepsilon}(x, v)
$$

Now, if we are able to find a limit $P$ to the probability measures $P_{\varepsilon}$ as $\varepsilon \rightarrow 0$, we may hope to write

$$
\liminf _{\varepsilon \rightarrow 0} \int f_{\varepsilon} d P_{\varepsilon} \geq \int f d P
$$

where $f$ is given by assumption (ii). This will indeed hold and is reminiscent of Fatou’s lemma (indeed the sequence $\left\{f_{\varepsilon}\right\}$ is, by assumption, bounded below). The last step is to combine this with the multiparameter ergodic theorem of Wiener (see \[Bec\]), whose statement we recall :

**Theorem 5.1** (Multiparameter ergodic theorem). Let $X$ be a Polish (complete separable metric) space with a continuous d-parameter group $\Theta_{\lambda}$ acting on it. Assume $P$ is a $\Theta$-invariant probability measure on $X$. Then for all $f \in L^{1}(P)$, we have

$$
\int f(u) d P(u)=\int f^{*}(u) d P(u)
$$

where

$$
f^{*}(u):=\lim _{R \rightarrow+\infty} \int_{K_{R}} f\left(\theta_{\lambda} u\right) d \lambda \quad \text { P-a.e. }
$$

We may replace the cubic domains $K_{R}$ by any family of reasonable shapes, such as balls, etc (more precisely a Vitali family, see \[Bec\] for the conditions).

Let us now give the statement of the abstract result. It originally appeared in SS6 in the case where the energy density does not depend on the blow-up center $x$, and was then generalized in SS7.

**Theorem 5.2** (Lower bound for two-scale energies SS7\]). Assume $\Omega, X,\left\{\theta_{\lambda}\right\},\left\{f_{\varepsilon}\right\}_{\varepsilon}$, $f,\left\{F_{\varepsilon}\right\}_{\varepsilon}$ are as above and satisfy assumptions (i)-(ii). Assume $\left\{u_{\varepsilon}\right\}_{\varepsilon}$, a family of elements of $X$, is such that $\left\{F_{\varepsilon}\left(u_{\varepsilon}\right)\right\}_{\varepsilon}$ is bounded, and let $P_{\varepsilon}=\phi_{\varepsilon}\left(u_{\varepsilon}\right)$. Then one may extract a subsequence $\left\{P_{\varepsilon}\right\}_{\varepsilon}$ such that

- 1.  $\left\{P_{\varepsilon}\right\}_{\varepsilon}$ converges weakly in the sense of probabilities, to some probability measure $P \in \mathcal{P}(\Omega \times X)$, whose first marginal is the normalized Lebesgue measure on $\Omega$.

- 2.  The limit $P$ is $T_{\lambda}$-invariant.

- 3.  For $P$-almost every point $(x, u)$, there is some $x_{\varepsilon}$ such that $\left(x_{\varepsilon}, \theta_{\frac{x_{\varepsilon}}{\varepsilon}} u_{\varepsilon}\right) \rightarrow$ $(x, u)$. (Thus $P$ is indeed an average over possible local limits.)

- 4.  The following lim inf holds :

  

$$
\liminf _{\varepsilon \rightarrow 0} F_{\varepsilon}\left(u_{\varepsilon}\right) \geq \int f(x, u) d P(x, u)=\int f^{*}(x, u) d P(x, u)
$$

  with

  

$$
f^{*}(x, u):=\lim _{R \rightarrow+\infty} f_{K_{R}} f\left(T_{\lambda}(x, u)\right) d \lambda=\lim _{R \rightarrow+\infty} f_{K_{R}} f\left(x, \theta_{\lambda} u\right) d \lambda .
$$

We now indicate the ingredients of the proof (details can be found in \[SS6 SS7\]).

> [!proof]- Proof
> 1. The main point is to show that $\left\{P_{\varepsilon}\right\}_{\varepsilon}$ is tight, i.e. for any $\eta>0$ there exists a compact set $K_{\eta}$ such that $P_{\varepsilon}\left(K_{\eta}\right) \geq 1-\eta$ for small $\varepsilon$. This comes as a consequence of the assumption that $\left\{F_{\varepsilon}\left(u_{\varepsilon}\right)\right\}_{\varepsilon}$ is bounded and the coercivity assumption (ii) on the functionals. The fact that the first marginal is the normalized Lebesgue measure is obvious since it is true for each $P_{\varepsilon}$ and thus remains true in the limit. 2. The invariance by $T_{\lambda}$ is a straightforward consequence of the definition of $P_{\varepsilon}$. Consider a test-function $\Phi \in C^{0}(\Omega \times X)$ and $\lambda \in \mathbb{R}^{d}$. On the one hand :
>
> $$
> \lim _{\varepsilon \rightarrow 0} f_{\Omega} \Phi\left(x, \theta_{\frac{x}{\varepsilon}+\lambda} u_{\varepsilon}\right) d x=\lim _{\varepsilon \rightarrow 0} f_{\Omega} \Phi\left(x, \theta_{\frac{x}{\varepsilon}} u_{\varepsilon}\right) d x
> $$
>
> because $\frac{x}{\varepsilon}+\lambda \approx \frac{x}{\varepsilon}$ for any $\lambda$ fixed when $\varepsilon$ goes to zero (this uses the assumption (5.2)). But on the other hand, for any $\lambda$, we have by definition of $P_{\varepsilon}$,
>
> $$
> \lim _{\varepsilon \rightarrow 0} f_{\Omega} \Phi\left(x, \theta_{\frac{x}{\varepsilon}+\lambda} u_{\varepsilon}\right) d x=\lim _{\varepsilon \rightarrow 0} \int \Phi\left(x, \theta_{\lambda} u\right) d P_{\varepsilon}(x, u)=\int \Phi\left(x, \theta_{\lambda} u\right) d P(x, u)
> $$
>
> We deduce that we must have, for all continuous $\Phi$,
>
> $$
> \int \Phi\left(x, \theta_{\lambda} u\right) d P=\int \Phi(x, u) d P
> $$
>
> which exactly means that $P$ is $T_{\lambda}$-invariant. 3. This is a rather direct consequence of the definition of $P_{\varepsilon}$. 4. This is a result that uses the fine topological information provided by assumptions (ii), and combines it with the weak convergence of $P_{\varepsilon}$ to $P$, assumption (i) and Fatou’s lemma, cf. SS6, Lemma 2.2\]. $\square$



As desired, this result provides a lower bound on functionals of the type $F_{\varepsilon}\left(u_{\varepsilon}\right)$, which is expressed in terms of the probability $P$, i.e. in terms of the limits of $u_{\varepsilon}$. As a corollary, it implies the weaker result of lower bound of $F_{\varepsilon}$ by a number :

$$
\liminf _{\varepsilon \rightarrow 0} F_{\varepsilon}\left(u_{\varepsilon}\right) \geq \int \inf _{u} f^{*}(x, u) d P(x, u)=\int_{\Omega} \inf _{u} f^{*}(x, u) d x .
$$

The minimization of the function $f^{*}$ is similar to a "cell problem" in homogenization (cf. e.g. BraDef\]).

Once this result is proved, it remains to show, if possible, that such a lower bound is sharp, which requires constructing a family $\left\{u_{\varepsilon}\right\}$ such that

$$
\left.\limsup _{\varepsilon \rightarrow 0} F_{\varepsilon}\left(u_{\varepsilon}\right) \leq f_{\Omega} \inf f^{*}(x, \cdot)\right) d x .
$$

This certainly requires at least that the $\Gamma$-liminf relation in assumption (i) be also a $\Gamma$-limsup, i.e. that there exist recovery sequences. This really depends on the specifics of the local functionals. If (5.10) can be shown, then, just as in Proposition 2.6, comparing (5.9) and (5.10) implies that if $u_{\varepsilon}$ minimize $F_{\varepsilon}$ for every $\varepsilon$ and $\min F_{\varepsilon}$ is bounded, then letting $P$ be as in Theorem 5.2, we must have

$$
P-a . e .(x, u), u \text { minimizes the local functional } f^{*}(x, \cdot) \text {. }
$$

We will next see how to apply this abstract result in the context of the Coulomb gas Hamiltonian. It has also been used for vortices in Ginzburg-Landau in \[SS6\], as we will see in Chapter 10, and droplets in the Ohta-Kawasaki model \[GMS2\]. In all these cases, we were able to conclude because the corresponding upper bound (5.10) turned out to be provable.

### 5.2 Next order lower bound for the Coulomb gas Hamiltonian

### 5.2.1 Assumptions

To conclude with our final results in Chapter 6 we will make additional assumptions on $V$ which we already state :

- 1.  the strongest ones made in Chapter 2 i.e. that $V$ is continuous, finite-valued and satisfies (A3)-(A4). This in particular guarantees that the equilibrium measure $\mu_{0}$ exists and has compact support.

<!-- -->

- 2.  (A5) The support $\Sigma$ of the equilibrium measure has a $C^{1}$ boundary.

- 3.  (A6) The equilibrium measure $\mu_{0}$ has an $L^{\infty}$ density which is bounded below of class $C^{1}$ on its support :

  

$$
\mu_{0}(x)=m_{0}(x) \mathbf{1}_{\Sigma}(x) d x
$$

  where $\Sigma$ is the support of $\mu_{0}$ and $m_{0} \in C^{1}(\Sigma) \cap L^{\infty}\left(\mathbb{R}^{d}\right)$ is its density, which satisfies

  

$$
0<\underline{m} \leq m_{0} \leq \bar{m} .
$$

Again, by abuse of notation, we will confuse $m_{0}(x)$ and $\mu_{0}(x)$. If $V$ is smooth enough, these assumptions are sufficiently generic. They are nonempty: an easy example is the case when $V$ is a multiple of $|x|^{2}$ and $\mu_{0}$ is a multiple of the characteristic function of a ball (see Example 2 in Chapter 2) - in fact any $V$ positive quadratic works as well. Recall also that from Proposition 2.22 when $V$ is $C^{2} \mu_{0}$ is a measure with density $m_{0}=\left(\frac{1}{2} \Delta V \mathbf{1}_{\omega}\right) \in L^{\infty}$, thus if $\Delta V$ is bounded below by a positive constant, (5.12) is satisfied. If in addition $V$ is $C^{3}$ on $\Sigma$, then $\mu_{0}$ is $C^{1}$ in $\Sigma$ and (A6) is fully satisfied. This strong assumption is assumed mostly for convenience, to simplify our upper bound construction. For the lower bound, the assumption that $\mu_{0} \in C^{0}(\Sigma)$ (and probably even less) suffices. Note that when (A6) holds, by continuity of $\Delta V, \Sigma$ and the coincidence set $\omega$ must coincide.

The assumption (A5) can be investigated in light of the regularity theory for the obstacle problem, for which $C^{1}$ regularity of the boundary of the coincidence set is generic in some sense in dimension 2 Sc, Mon , or is true if the coincidence set if convex. Note also that a result KN Isa shows that if the boundary of the coincidence set is $C^{1}$, it is in fact analytic. Again, weaker conditions should suffice.

### 5.2.2 Lower bound

As already mentioned, we now return to Proposition 3.6, in order to extract $\mathcal{W}$ as a limiting lower bound, using the abstract framework of Section 5.1.

In view of the results of Proposition 3.3, in order to bound from below $H_{n}$ at the next order, it suffices to bound from below $\mathcal{H}_{n}$ and by monotonicity in $\eta$ to bound from below $\frac{1}{n} \int_{\mathbb{R}^{d}}\left|\nabla h_{n, \eta}^{\prime}\right|^{2}$, where $h_{n, \eta}^{\prime}$ is given by (3.22). This will be done according to the scheme of Section 5.1. We first consider $\eta$ as fixed and let $n \rightarrow \infty$, and later let $\eta \rightarrow 0$. The setup to use the abstract framework is to take $\Omega=\Sigma$, $X=L_{\text {loc }}^{q}\left(\mathbb{R}^{d}, \mathbb{R}^{d}\right)$ for some $q<\frac{d}{d-1}$, and $\varepsilon=n^{-1 / d}$. Assumption (A5) ensures in particular that the condition (5.2) is satisfied.

We wish to obtain lower bounds for sequences of configurations $\left(x_{1}, \ldots, x_{n}\right)$. In all that follows, the configuration depends implicitly on $n$, i.e. we mean $\left(x_{1, n}, \ldots, x_{n, n}\right)$ but drop the second index in the notation. The main lower bound result that we obtain with the method outlined above is :

**Theorem 5.3** (Lower bound at next order for the Coulomb gas Hamiltonian). Assume that $V$ is continuous and such that the equilibrium measure $\mu_{0}$ exists and satisfies (A5)-(A 6). For any $x_{1}, \ldots, x_{n} \in \mathbb{R}^{d}$, let $h_{n}^{\prime}=g *\left(\sum_{i=1}^{n} \delta_{x_{i}^{\prime}}-\mu_{0}^{\prime}\right)$ as in (3.30). Let $P_{n} \in \mathcal{P}(\Sigma \times X)$ be the push-forward of the normalized Lebesgue measure on $\Sigma$ by

$$
x \mapsto\left(x, \nabla h_{n}^{\prime}\left(n^{1 / d} x+\cdot\right)\right) .
$$

Assume $\mathcal{H}_{n}\left(x_{1}^{\prime}, \ldots, x_{n}^{\prime}\right) \leq C n$ for some constant $C$ independent of $n$, where $\mathcal{H}_{n}$ is as in (3.26). Then, up to extraction of a subsequence, $P_{n}$ converges weakly in the sense of probabilities to a probability measure $P \in \mathcal{P}(\Sigma \times X)$ such that

- (i)  $P$ is translation-invariant, and its first marginal is the normalized Lebesgue measure on $\Sigma$.

- (ii)  For P-almost every $(x, E), E$ belongs to the class $\overline{\mathcal{A}}_{\mu_{0}(x)}$.

- (iii)  We have the following $\Gamma-\liminf$ inequality :

  

$$
\liminf _{n \rightarrow+\infty} \frac{1}{n} \mathcal{H}_{n}\left(x_{1}^{\prime}, \ldots, x_{n}^{\prime}\right) \geq \widetilde{\mathcal{W}}(P),
$$

  where $\widetilde{\mathcal{W}}$ is defined over the set of probability measures $P \in \mathcal{P}(\Sigma \times X)$ satisfying (i) and (ii) by

  

$$
\widetilde{\mathcal{W}}(P):=\frac{|\Sigma|}{c_{d}} \int \mathcal{W}(E) d P(x, E) .
$$

This result was proven in this form in RouSe. The same also holds with $\mathcal{W}$ replaced by $W$ in dimension $d=2$, as was previously proven in SS7, and also in dimension $d=1$ in SS8.

One may guess the value of the minimum of $\widetilde{W}$ on its domain of definition: by property (i) on $P$, we have

$$
\min \widetilde{\mathcal{W}} \geq \frac{|\Sigma|}{c_{d}} \int\left(\min _{\overline{\mathcal{A}}_{\mu_{0}(x)}} \mathcal{W}\right) d P(x, E)=\frac{1}{c_{d}} \int_{\Sigma}\left(\min _{\overline{\mathcal{A}}_{\mu_{0}(x)}} \mathcal{W}\right) d x,
$$

and by the scaling relations (4.14) and (4.15), we thus get

$$
\begin{aligned}
\min \widetilde{\mathcal{W}} \geq \xi_{d}:=\frac{1}{c_{d}} & \int_{\Sigma} \min _{\overline{\mathcal{A}}_{\mu_{0}(x)}} \mathcal{W} d x \\
= & \begin{cases}\frac{1}{c_{d}}\left(\int_{\Sigma} \mu_{0}^{2-2 / d}(x) d x\right) \min _{\overline{\mathcal{A}}_{1}} \mathcal{W} & \text { for } d \geq 3 \\
\frac{1}{2 \pi} \min _{\overline{\mathcal{A}}_{1}} \mathcal{W}-\frac{1}{2} \int_{\Sigma} \mu_{0}(x) \log \mu_{0}(x) d x & \text { for } d=2 .\end{cases}
\end{aligned}
$$

It turns out, as we will see below, that these inequalities are equalities. In view of the splitting formula in Proposition 3.3, and dropping the term $\sum_{i} \zeta\left(x_{i}\right)$ which is always nonnegative, Theorem 5.3 has the following

**Corollary 5.3**. We have

$$
\liminf _{n \rightarrow+\infty} n^{2 / d-2}\left(\min H_{n}-n^{2} I\left(\mu_{0}\right)+\left(\frac{n}{2} \log n\right) \mathbf{1}_{d=2}\right) \geq \xi_{d},
$$

where $\xi_{d}$ is as in (5.16).

Proof of the theorem. As announced, we apply the abstract framework of Section 5.1 for fixed $\eta$. We will need the following notation : given a gradient vector field $E=\nabla h$ satisfying a relation of the form

$$
-\operatorname{div} E=c_{d}\left(\sum_{p \in \Lambda} N_{p} \delta_{p}-\mu(x)\right) \text { in } \mathbb{R}^{d},
$$

whether an element of $\overline{\mathcal{A}}_{m}$, or the gradient of a potential defined by (3.5), we define $E_{\eta}$ to be as in (4.5), and we denote by $\Phi_{\eta}$ the map $E \mapsto E_{\eta}$, which to a vector field corresponding to singular charges assigns the vector field corresponding to smeared out charges.

Let us define $P_{n, \eta}$ as the push-forward of the normalized Lebesgue measure on $\Sigma$ by the map

$$
x \mapsto\left(x, \nabla h_{n, \eta}^{\prime}\left(n^{1 / d} x+\cdot\right)\right) .
$$

In other terms, $P_{n, \eta}$ is the push-forward of $P_{n}$ by $\Phi_{\eta}$. Then, we take $\chi$ to be a nonnegative cut-off function supported in $B(0,1)$ and of integral 1 , and set

$$
f_{n}(x, E)=\left\{\begin{array}{cl}
\int \chi(y)|E|^{2}(y) d y & \text { if } E=\nabla h_{n, \eta}^{\prime}\left(n^{1 / d} x+\cdot\right) \\
+\infty & \text { otherwise } .
\end{array}\right.
$$

This gives the "local" energy at the small scale. The definition ensures that we only consider a class of vector fields that are of the interesting form.

We then let $F_{n}(E)$ be given, as in Theorem 5.2, by

$$
F_{n}(E)=f_{\Sigma} f_{n}\left(x, \theta_{n^{1 / d} x} E\right) d x
$$

and we may observe that by Fubini’s theorem and a change of variables,

$$
\begin{aligned}
\left.F_{n}(E)=\frac{1}{|\Sigma|} \int_{\mathbb{R}^{d}} \int_{\Sigma} \chi(y) \right\rvert\, \nabla h_{n, \eta}^{\prime}\left(n^{1 / d} x\right. & +y)\left.\right|^{2} d x d y \\
& \leq \frac{1}{n|\Sigma|} \int_{\mathbb{R}^{d}} \int_{\mathbb{R}^{d}}\left|\nabla h_{n, \eta}^{\prime}(z)\right|^{2} \chi(y) d y d z
\end{aligned}
$$

Since $\int \chi=1$, it follows that

$$
\frac{1}{n} \int_{\mathbb{R}^{d}}\left|\nabla h_{n, \eta}^{\prime}\right|^{2} \geq|\Sigma| F_{n}(E)
$$

so in order to bound from below $\frac{1}{n} \int_{\mathbb{R}^{d}}\left|\nabla h_{n, \eta}^{\prime}\right|^{2}$ as desired, it does suffice to bound from below $F_{n}$, which will be done via Theorem 5.2.

To do so, we have to check the three assumptions (i)-(ii) stated in Section 5.1. First, it is true that the energies $f_{n}$ are nonnegative, this gives the condition (i). To check condition (ii), we use the following lemma

**Lemma 5.4** (Weak compactness of local electric fields). Let $h_{n, \eta}^{\prime}$ be as above, and let $\nu_{n}^{\prime}=\sum_{i=1}^{n} \delta_{x_{i}^{\prime}}$. Assume that for every $R>1$ and for some $\eta \in(0,1)$, we have

$$
\sup _{n} \int_{K_{R}}\left|\nabla h_{n, \eta}^{\prime}\left(n^{1 / d} \underline{x_{n}}+\cdot\right)\right|^{2} \leq C_{\eta, R},
$$

and $\underline{x_{n}} \rightarrow x \in \mathbb{R}^{d}$ as $n \rightarrow \infty$ (a sequence of blow-up centers). Then $\left\{\nu_{n}^{\prime}\left(n^{1 / d} \underline{x_{n}}+\right.\right.$ $\cdot)\}_{n}$ is locally bounded and up to extraction converges weakly as $n \rightarrow \infty$ in the sense of measures to

$$
\nu=\sum_{p \in \Lambda} N_{p} \delta_{p}
$$

where $\Lambda$ is a discrete set of $\mathbb{R}^{d}$ and $N_{p} \in \mathbb{N}^{*}$. In addition, there exists $E \in$ $L_{\mathrm{loc}}^{q}\left(\mathbb{R}^{d}, \mathbb{R}^{d}\right), q<\frac{d}{d-1}, E_{\eta} \in L_{\mathrm{loc}}^{2}\left(\mathbb{R}^{d}, \mathbb{R}^{d}\right)$, with $E_{\eta}=\Phi_{\eta}(E)$, such that, up to extraction, as $n \rightarrow \infty$,

$$
\begin{gathered}
\nabla h_{n}^{\prime}\left(n^{1 / d} \underline{x_{n}}+\cdot\right) \rightharpoonup E \text { weakly in } L_{\mathrm{loc}}^{q}\left(\mathbb{R}^{d}, \mathbb{R}^{d}\right) \text { for } q<\frac{d}{d-1} \\
\nabla h_{n, \eta}^{\prime}\left(n^{1 / d} \underline{x_{n}}+\cdot\right) \rightharpoonup E_{\eta} \text { weakly in } L_{\mathrm{loc}}^{2}\left(\mathbb{R}^{d}, \mathbb{R}^{d}\right) .
\end{gathered}
$$

Moreover $E$ is the gradient of a function $h$, and if $x \notin \partial \Sigma$, we have

$$
-\Delta h=c_{d}\left(\nu-\mu_{0}(x)\right) \quad \text { in } \mathbb{R}^{d}
$$

hence $E \in \overline{\mathcal{A}}_{\mu_{0}(x)}$.

> [!proof]- Proof
> First, from (5.19) and (3.30), exactly as in the proof of (4.19) we have that for some $t \in(R-1, R)$, for every $n$,
>
> $$
> \left|\int_{K_{t}} \sum_{i} \delta_{x_{i}^{\prime}}^{(\eta)}\left(n^{1 / d} \underline{x_{n}}+x^{\prime}\right)-\int_{K_{t}} \mu_{0}\left(\underline{x_{n}}+n^{-1 / d} x^{\prime}\right) d x^{\prime}\right| \leq C_{\eta, R},
> $$
>
> for some constant depending only on $\eta$ and $R$. It follows that, letting $\underline{\nu_{n}^{\prime}}:=$ $\nu_{n}^{\prime}\left(n^{1 / d} \underline{x_{n}}+\cdot\right)$, we have
>
> $$
> \underline{\nu_{n}^{\prime}}\left(K_{R-1}\right) \leq C_{d}\left\|\mu_{0}\right\|_{L^{\infty}} R^{d}+C_{\eta, R} .
> $$
>
> This establishes that $\left\{\underline{\nu_{n}^{\prime}}\right\}$ is locally bounded independently of $n$. In view of the form of $\underline{\nu_{n}^{\prime}}$, its limit can only be of the form $\nu=\sum_{p \in \Lambda} N_{p} \delta_{p}$, where $N_{p}$ are positive integers and $\Lambda$ is a discrete set in $\mathbb{R}^{d}$.
>
> Up to a further extraction we also have (5.21) by (5.19) and weak compactness of $\nabla h_{n, \eta}^{\prime}$ in $L_{\text {loc }}^{2}$. The compactness and convergence (5.20) follow from Lemma 3.10 The weak local convergences of both $\nu_{n}^{\prime}$ and $\nabla h_{n}^{\prime}\left(n^{1 / d} \underline{x_{n}}+\cdot\right)$ together with the continuity of $\mu_{0}$ away from $\partial \Sigma$ (cf. $(\mathbf{A} \overline{\mathbf{6}})$ ), imply after passing to the limit in
>
> $$
> -\Delta h_{n}^{\prime}\left(n^{1 / d} \underline{x_{n}}+\cdot\right)=c_{d}\left(\underline{\nu_{n}^{\prime}}-\mu_{0}\left(\underline{x_{n}}+n^{-1 / d} \cdot\right)\right)
> $$
>
> (which is obtained by centering (3.21) around $\underline{x_{n}}$ ) that $E$ must be a gradient and that (5.22) holds. Finally $E_{\eta}=\Phi_{\eta}(E)$ because one may check that $\Phi_{\eta}$ commutes with the weak convergence in $L_{\text {loc }}^{q}\left(\mathbb{R}^{d}, \mathbb{R}^{d}\right)$ for the $\nabla h_{n}^{\prime}\left(n^{1 / d} \underline{x_{n}}+\cdot\right)$ described above. $\square$



To check condition (ii), let us thus assume that

$$
\forall R>0, \quad \limsup _{n \rightarrow+\infty} \int_{K_{R}} f_{n}\left(T_{\lambda}^{n}\left(\underline{x_{n}}, Y_{n}\right)\right) d \lambda<\infty, \quad \underline{x_{n}} \in \Sigma .
$$

By definition of $f_{n}$, this condition is equivalent to

$$
\forall R>0, \forall n \geq n_{0}, Y_{n}=\nabla h_{n, \eta}^{\prime}\left(n^{1 / d} \underline{x_{n}}+\cdot\right) \text { and } \limsup _{n \rightarrow+\infty} \int \chi * \mathbf{1}_{K_{R}}\left|Y_{n}\right|^{2}<+\infty, \underline{x_{n}} \in \Sigma .
$$

This implies the assumption of Lemma 5.4. We may also assume, up to extraction of a subsequence that $\underline{x_{n}} \rightarrow x \in \Sigma$ (since $\Sigma$ is compact). Applying Lemma 5.4, we have $Y_{n} \rightharpoonup Y$ weakly in $L_{\text {loc }}^{2}\left(\mathbb{R}^{d}, \mathbb{R}^{d}\right)$, and all the other results of the lemma. This weak convergence implies in particular that

$$
\begin{aligned}
& \liminf _{n \rightarrow+\infty} f_{n}\left(\underline{x_{n}}, Y_{n}\right) \geq f(x, Y) \\
& \quad:= \begin{cases}\int \chi(y)|Y|^{2}(y) d y & \text { if } x \in \Sigma \backslash \partial \Sigma \text { and } Y=\Phi_{\eta}(E) \text { for some } E \in \overline{\mathcal{A}}_{\mu_{0}(x)} \\
0 & \text { if } x \in \partial \Sigma \\
+\infty & \text { otherwise. }\end{cases}
\end{aligned}
$$

This completes the proof that condition (ii) holds.

**Theorem 5.2** then yields the convergence (up to extraction) of $P_{n, \eta}$ to some $P_{\eta}$, and, in view of (5.18),

$$
\liminf _{n \rightarrow+\infty} \frac{1}{n} \int_{\mathbb{R}^{d}}\left|\nabla h_{n, \eta}^{\prime}\right|^{2} \geq \liminf _{n \rightarrow+\infty}|\Sigma| F_{n}(E) \geq|\Sigma| \int f^{*}(x, Y) d P_{\eta}(x, Y)
$$

where

$$
f^{*}(x, Y)=\lim _{R \rightarrow+\infty} \int_{K_{R}} f\left(x, \theta_{\lambda} Y\right) d \lambda
$$

By definition of $f$ and since $\partial \Sigma$ is of Lebesgue measure 0 by (A5), for $P_{\eta}$-a.e. $(x, Y)$, we must have $Y=\Phi_{\eta}(E)$ with some $E \in \overline{\mathcal{A}}_{\mu_{0}(x)}$. Pushing forward by $\Phi_{\eta}^{-1}$, we get the convergence of $P_{n}$ to $P$ satisfying the first two stated properties. Moreover, applying Fubini’s theorem, we may write,

$$
f^{*}(x, Y)=\lim _{R \rightarrow+\infty} f_{K_{R}} \chi * \mathbf{1}_{K_{R}}|Y|^{2} \geq \lim _{R \rightarrow+\infty} f_{K_{R}}|Y|^{2}
$$

where we used that $\chi * \mathbf{1}_{K_{R}} \geq \mathbf{1}_{K_{R-1}}$. By definition of the push-forward, it follows from (5.23) that

$$
\liminf _{n \rightarrow+\infty} \frac{1}{n} \int_{\mathbb{R}^{d}}\left|\nabla h_{n, \eta}^{\prime}\right|^{2} \geq|\Sigma| \int\left(\lim _{R \rightarrow+\infty} f_{K_{R}}\left|\Phi_{\eta}(E)\right|^{2}\right) d P(x, E) .
$$

Using that $\int \mu_{0}=1$, the fact that the first marginal of $P$ is the normalized Lebesgue measure, that $P$-a.e., $E \in \overline{\mathcal{A}}_{\mu_{0}(x)}$, and the definition of $\mathcal{W}_{\eta}$ (Definition 4.2), we deduce that

$$
\begin{aligned}
& \liminf _{n \rightarrow+\infty} \frac{1}{n} \int_{\mathbb{R}^{d}}\left|\nabla h_{n, \eta}^{\prime}\right|^{2}-c_{d} g(\eta) \\
& \geq|\Sigma| \int\left(\lim _{R \rightarrow+\infty} f_{K_{R}}\left|\Phi_{\eta}(E)\right|^{2}-c_{d} g(\eta) \mu_{0}(x)\right) d P(x, E) \\
& =|\Sigma| \int \mathcal{W}_{\eta}(E) d P(x, E)
\end{aligned}
$$

Inserting into (3.37), we find that

$$
\liminf _{n \rightarrow \infty} \frac{1}{n} \mathcal{H}_{n}\left(x_{1}^{\prime}, \ldots, x_{n}^{\prime}\right) \geq|\Sigma| \int \mathcal{W}_{\eta}(E) d P(x, E)-C \eta\left\|\mu_{0}\right\|_{L^{\infty}} .
$$

Since $\mathcal{W}_{\eta}$ is bounded below as seen in Corollary 4.7 (and the constant remains bounded when $\mu_{0}$ does in view of (4.14)-(4.15)), we may apply Fatou’s lemma and take the $\liminf _{\eta \rightarrow 0}$ on both sides, and we obtain, by definition of $\mathcal{W}$, that

$$
\liminf _{n \rightarrow \infty} \frac{1}{n} \mathcal{H}_{n}\left(x_{1}^{\prime}, \ldots, x_{n}^{\prime}\right) \geq|\Sigma| \int \mathcal{W}(E) d P(x, E)
$$

$\square$

**Remark 5.5**. Note that for this lower bound, we do not really need the full strength of (A5)-(A6): it suffices that $\mu_{0}$ be continuous on its support, that $\partial \Sigma$ has zero measure, and that $\Sigma$ satisfies (5.2).

## 6 Deriving $\mathcal{W}$ as the large $n$ limit: screening, upper bound, and consequences

In this chapter, we obtain our final results on the Coulomb gas. First, we describe how to obtain the upper bound that optimally matches the lower bound obtained in Chapter 5. This upper bound relies on an important construction, which we call the "screening" of a point configuration. Once the upper and lower bounds match, it follows that the prefactor governing the $n^{2-2 / d}$ order term in $H_{n}$ is indeed $\widetilde{\mathcal{W}}$, defined from $\mathcal{W}$ as in (5.14). As a consequence we obtain an asymptotic expansion of $\min H_{n}$ up to order $n^{2-2 / d}$, with prefactor $\min \widetilde{\mathcal{W}}$, and the fact that minimizers of $H_{n}$ have to converge to minimizers of $\widetilde{\mathcal{W}}$. We also derive consequences on the statistical mechanics, with an expansion up to order $n^{2-2 / d}$ of $\log Z_{n}^{\beta}$, which becomes sharp as the inverse temperature $\beta \rightarrow \infty$, and some large deviations type results, which show that the Gibbs measure concentrates on minimizers of $\widetilde{\mathcal{W}}$ as $\beta \rightarrow \infty$.

### 6.1 Separation of points and screening

In order to construct test configurations which will almost achieve equality in the lower bound of Theorem 5.3, we need to start from a minimizer of $\mathcal{W}$, and be able to truncate it in a finite box, so as to then copy and paste such finite configurations. The tool to be able to do this is the screening result. To screen a (possibly infinite) configuration means to modify it near the boundary of a cube $K_{R}$ to make the normal component of the electric field vanish on $\partial K_{R}$, still keeping the points well-separated all the way to the boundary of the cube. This modification needs to add only a negligible energy cost. The vanishing normal component will in particular impose the total number of points in the cube, but it also makes the configurations "boundary compatible" with each other, which will allow to copy and paste them together, e.g. to periodize them. Physically, "screening" roughly means here that a particle sitting outside of $K_{R}$ does not "feel" any electric field coming from $K_{R}$.

The method we originally used consists in first reducing to configurations with points that are simple and "well-separated" in the sense seen previously, which simplifies the screening construction. This uses an unpublished result of E. Lieb Lie2\] which states roughly that

**Theorem 6.1** (Lieb). Points minimizing the Coulomb interaction energy must be well-separated.

A more precise statement and a proof in the setting with confining potential can be found in dimension $d=2$ in \[RNSe, Theorem 4\]. This was readapted to the setting of smeared out charges in \[RouSe\] and gives the following

**Proposition 6.1** (Reducing to well-separated points). Let $\Lambda$ be a discrete subset of $K_{R}$ and let $h$ satisfy

$$
-\Delta h=c_{d}\left(\sum_{p \in \Lambda} N_{p} \delta_{p}^{(\eta)}-1\right) \quad \text { in } K_{R} .
$$

Denote $\Lambda_{R}=\Lambda \cap K_{R-1}$. There exist three positive constants $\eta_{0}, r_{0}, C$ such that if $\eta<\eta_{0}, R$ is large enough and one of the following conditions does not hold :

$$
\begin{gathered}
\forall p \in \Lambda_{R}, \quad N_{p}=1 \\
\forall p \in \Lambda_{R}, \operatorname{dist}\left(p, \Lambda_{R} \backslash\{p\}\right) \geq 2 r_{0},
\end{gathered}
$$

then there exists $\tilde{\Lambda}$, a discrete subset of $K_{R}$ and an associated potential $\tilde{h}$ satisfying

$$
-\Delta \tilde{h}=c_{d}\left(\sum_{p \in \tilde{\Lambda}} N_{p} \delta_{p}^{(\eta)}-1\right) \quad \text { in } K_{R}
$$

such that

$$
\int_{K_{R}}|\nabla \tilde{h}|^{2} \leq \int_{K_{R}}|\nabla h|^{2}-C .
$$

Another way of phrasing the proposition is that if a configuration has points that are too close to one another, we can always replace it by one that has a smaller energy, thus we can always take a minimizing sequence for

$$
F_{\eta, R}:=\inf \left\{\int_{K_{R}}|\nabla h|^{2},-\Delta h=c_{d}\left(\sum N_{p} \delta_{p}^{(\eta)}-1\right) \text { in } K_{R}\right\} .
$$

with points that are simple and well-separated (at least in $K_{R-1}$ ). Note that in the proposition, the configuration of points $\Lambda$ may depend on $\eta$.

We may now state the screening result.

**Proposition 6.2** (Screening). There exists $\eta_{0}>0$ such that the following holds for all $\eta<\eta_{0}$. Let $h_{\eta}$ satisfy (6.1)-(6.2)-(6.3) and

$$
\int_{K_{R}}\left|\nabla h_{\eta}\right|^{2} \leq C_{\eta} R^{d} .
$$

Then there exists $\hat{\Lambda}$ a configuration of points and $\nabla \hat{h}$ an associated gradient vector field (both possibly also depending on $\eta$ ) defined in $K_{R}$ and satisfying

$$
\begin{cases}-\Delta \hat{h}=c_{d}\left(\sum_{p \in \hat{\Lambda}} \delta_{p}-1\right) & \text { in } K_{R} \\ \frac{\partial \hat{h}}{\partial \nu}=0 & \text { on } \partial K_{R}\end{cases}
$$

such that for any $p \in \hat{\Lambda}$

$$
\min \left(\operatorname{dist}(p, \hat{\Lambda} \backslash\{p\}), \operatorname{dist}\left(p, \partial K_{R}\right)\right) \geq \frac{r_{0}}{10}
$$

with $r_{0}$ as in (6.3), and

$$
\int_{K_{R}}\left|\nabla \hat{h}_{\eta}\right|^{2} \leq \int_{K_{R}}\left|\nabla h_{\eta}\right|^{2}+o\left(R^{d}\right)
$$

as $R \rightarrow \infty$, where the $o$ depends only on $\eta$.

**Remark 6.3**. The vanishing of the normal derivative $\frac{\partial \hat{h}}{\partial \nu}$ on $\partial K_{R}$ implies, by Green’s theorem, that $\#\left(\hat{\Lambda} \cap K_{R}\right)=\left|K_{R}\right|$ exactly.

**Remark 6.4**. In \[PS\] we prove that arbitrary configurations with bounded energy can be screened, not only those whose points are well-separated. The separation makes the construction easier however, and is also needed to finish the proof of the upper bound energy.

Let us start by giving the idea of the proof of Proposition 6.2. For details, cf. RouSe.

> [!proof]- Proof
> Step 1. It consists in selecting, by a mean value argument, a "good boundary" $\partial K_{t}$ (cf. Fig 6.1) at distance $L$ with $1 \ll L \ll R$ (as $R \rightarrow \infty$ ) from $\partial K_{R}$, and such that
>
> $$
> \left\{\begin{array}{cl}
> \int_{\partial K_{t}}\left|\nabla h_{\eta}\right|^{2} & \leq \frac{C_{\eta} R^{d}}{L}=o\left(R^{d}\right) \\
> \int_{K_{t+1} \backslash K_{t-1}}\left|\nabla h_{\eta}\right|^{2} & \leq \frac{C_{\eta} R^{d}}{L}=o\left(R^{d}\right) .
> \end{array}\right.
> $$
>
> Step 2. Taking $\eta<r_{0} / 4$ so that the balls $B(p, \eta)$ are disjoint, we can modify the boundary $\partial K_{t}$ into $\partial \Gamma$ (cf. Fig 6.1) so that $\partial \Gamma$ intersects no ball $B(p, \eta)$ and still satisfies
>
> $$
> \int_{\partial \Gamma}\left|\nabla h_{\eta}\right|^{2} \leq o\left(R^{d}\right) .
> $$
>
> We do not move the points whose associated smeared charges intersect $\partial K_{t}$. Instead, we isolate them in small cubes and leave unchanged all the points lying in $\Gamma$, defined as the union of $K_{t}$ with these small cubes.
>
> Step 3. We build a new configuration of points and potential in $K_{R} \backslash \Gamma$, to replace the previous one. To do so, we partition this region into hyperrectangles $\mathcal{K}_{i}$, each centered at some point $x_{i}$, on each of which we solve
>
> $$
> \left\{\begin{array}{c}
> -\Delta u_{i}=c_{d}\left(\delta_{x_{i}}-1\right) \text { in } \mathcal{K}_{i} \\
> \text { the normal derivatives } \frac{\partial u_{i}}{\partial \nu} \text { are compatible }
> \end{array}\right.
> $$
>
> so that the normal derivatives "connect" nicely, meaning that they agree (with suitable orientation) on any two adjacent hyperrectangles, as well as on the boundary
>
> ![Figure 1](<https://cdn.mathpix.com/cropped/2dc3ac62-ec3d-49f7-8ef7-ddd579cb3e1e-096.jpg?height=798&width=703&top_left_y=423&top_left_x=789>)
>
> Figure 6.1. The screening construction
>
> of $\Gamma$. The new set $\hat{\Lambda}$ is defined as $\cup_{i}\left\{x_{i}\right\} \cup\left(\Lambda \cap K_{R-1}\right)$. One checks that the hyperrectangles have sidelengths which are bounded below in such a way that the new set $\hat{\Lambda}$ satisfies (6.8)
>
> Step 4. We define a global vector field and estimate its energy. First of all, to $\nabla h_{\eta}$ given in the statement of the proposition corresponds a $\nabla h$ via (4.8). Since $\Lambda$ may possibly depend on $\eta$, so does $\nabla h$, but this is not important. Defining then $E$ to be $\nabla u_{i}$ on each $\mathcal{K}_{i}$, and $E=\nabla h$ in $\Gamma$, thanks to the compatibility condition we may check that $E$ satisfies
>
> $$
> -\operatorname{div} E=c_{d}\left(\sum_{p \in \hat{\Lambda}} \delta_{p}-1\right) \text { in } K_{R} .
> $$
>
> Indeed, one may check that the divergence of $E$ (or any vector field) in the sense of distributions on each interface is given by the jump in normal derivative (here constructed to be zero) while the divergence on each cell $\mathcal{K}_{i}$ is given by (6.12).
>
> By elliptic estimates, and using (6.11), one can evaluate $\int\left|\nabla u_{i}\right|^{2}$ and we claim that such a construction can be achieved with
>
> $$
> \int_{K_{R} \backslash \Gamma}\left|E_{\eta}\right|^{2} \leq \sum_{i} \int_{\mathcal{K}_{i}}\left|\nabla u_{i, \eta}\right|^{2} \leq o\left(R^{d}\right),
> $$
>
> with $E_{\eta}=E+\sum_{p \in \hat{\Lambda}} \nabla f_{\eta}(\cdot-p)$, i.e. the modification in the boundary layer $K_{R} \backslash \Gamma$ can be made with a negligible energy, so that
>
> $$
> \int_{K_{R}}\left|E_{\eta}\right|^{2} \leq \int_{K_{R}}\left|\nabla h_{\eta}\right|^{2}+o\left(R^{d}\right) .
> $$
>
> We would like to define $\nabla \hat{h}$ as $E$ in $K_{R}$, but the problem is that $E$ is not a gradient. To remedy this, we use a kind of Hodge (or Helmoltz if $d \leq 3$ ) decomposition, which consists in adding a vector field to $E$ to make it a gradient, without changing its divergence, while not deteriorating the energy estimate (6.14). Let us now show this more precisely.
>
> The Hodge decomposition tells us that we may find a vector field $X$ defined over $K_{R}$, such that $\operatorname{div} X=0$ in $K_{R}$, the normal component $X \cdot \nu=0$ on $\partial K_{R}$ and $E+X$ is the gradient of a function, which we call $\hat{h}$, hence so is $E_{\eta}+X=\nabla \hat{h}_{\eta}$. An easy computation then yields
>
> $$
> \int_{K_{R}}\left|E_{\eta}\right|^{2}=\int_{K_{R}}\left|E_{\eta}+X\right|^{2}+\int_{K_{R}}|X|^{2}-2 \int_{K_{R}}\left(E_{\eta}+X\right) \cdot X
> $$
>
> But we can apply Green’s theorem on the right-most term and find
>
> $$
> \int_{K_{R}}\left(E_{\eta}+X\right) \cdot X=0
> $$
>
> since we saw that $E_{\eta}+X$ is a gradient and by assumption $\operatorname{div} X=0$ and $X \cdot \nu=0$. We conclude that
>
> $$
> \int_{K_{R}}\left|E_{\eta}\right|^{2} \geq \int_{K_{R}}\left|E_{\eta}+X\right|^{2}=\int_{K_{R}}\left|\nabla \hat{h}_{\eta}\right|^{2}
> $$
>
> which combined with (6.14), proves that $\hat{h}$ satisfies all the desired properties (cf. (6.13)). $\square$



**Corollary 6.5**. Given $\eta<1$, for any $R$ large enough and such that $\left|K_{R}\right| \in \mathbb{N}$, there exists an $\bar{h}$ satisfying (6.7)-(6.8), such that

$$
\limsup _{R \rightarrow+\infty} f_{K_{R}}\left|\nabla \bar{h}_{\eta}\right|^{2}-c_{d} g(\eta) \leq \inf _{\overline{\mathcal{A}}_{1}} \mathcal{W}_{\eta} .
$$

> [!proof]- Proof
> In view of Propositions 6.1 and 6.2, for each given $R$, we may choose a $\nabla \bar{h}$ approximating $F_{\eta, R}$ (cf. (6.5)) and associated to simple well-separated points (separated by $r_{0}$ which may depend only on $d$ ) and with $\frac{\partial \bar{h}}{\partial \nu}=0$ on $\partial K_{R}$, which implies by Remark 6.3 that $\#\left(\Lambda \cap K_{R}\right)=\left|K_{R}\right|$. Then, letting $R \rightarrow \infty$, we have
>
> $$
> \limsup _{R \rightarrow+\infty} f_{K_{R}}\left|\nabla \bar{h}_{\eta}\right|^{2}-c_{d} g(\eta) \leq \limsup _{R \rightarrow+\infty} \frac{F_{\eta, R}}{\left|K_{R}\right|}-c_{d} g(\eta) .
> $$
>
> Then (6.16) follows as a consequence of the definitions of $\mathcal{W}_{\eta}$ and $F_{\eta, R}$. $\square$



Note that taking the $\bar{h}$ given by this corollary and periodizing it after reflection allows to show that $\inf _{\overline{\mathcal{A}}_{1}} \mathcal{W}_{\eta}$ has a minimizing sequence made of periodic vector fields.

Let us now give a sketch of the proof of Proposition 6.1, whose argument is based on \[Lie2\].

> [!proof]- Proof
> We treat the case of simple points, the case of multiple points can be ruled out in the same way as a limiting case of simple points.
>
> Let $\Lambda$ be the set of points, and let us look a particular point of $\Lambda$, which we can assume, up to translation, to be the origin. For simplicity of the presentation, we will neglect the boundary effects and do as if the configuration lived in the whole space $\mathbb{R}^{d}$. We wish to show that if $\Lambda \backslash\{0\}$ contains a point $x$ very close to 0 , then the point $x$ can be moved away from 0 to a point $y$ while decreasing the energy.
>
> The first step is to show that for a minimizer, each point is at the minimum of the potential generated by the rest. Let $U$ be the potential generated by all the points of $\Lambda$ except $x$ (in particular $U$ is regular in a neighborhood of $x$ ) and by the background distribution (which here is constant, but weaker assumptions would suffice). Suppose that we modify the configuration by moving $x$ to $y$, and let $\bar{h}$ be the perturbation induced on the electrostatic potential, i.e.
>
> $$
> \begin{cases}-\Delta \bar{h}=c_{d}\left(\delta_{y}^{(\eta)}-\delta_{x}^{(\eta)}\right) & \text { in } K_{R} \\ \bar{h}=0 & \text { on } \partial K_{R} .\end{cases}
> $$
>
> We want to estimate the energy of the perturbed configuration. Writing $g_{\eta}=$ $\min (g, g(\eta))$, we have $\bar{h}=g_{\eta}(\cdot-y)-g_{\eta}(\cdot-x)$, and $h=U+g_{\eta}(\cdot-x)$. Several integrations by parts allow to see that
>
> $$
> \begin{aligned}
> & \int_{K_{R}}|\nabla(h+\bar{h})|^{2}-\int_{K_{R}}|\nabla h|^{2}=\int_{K_{R}}|\nabla \bar{h}|^{2}+2 c_{d} \int_{K_{R}}\left(\delta_{y}^{(\eta)}-\delta_{x}^{(\eta)}\right) h \\
> & =c_{d} \int\left(\delta_{y}^{(\eta)}-\delta_{x}^{(\eta)}\right)\left(g_{\eta}(\cdot-y)-g_{\eta}(\cdot-x)\right)+2 c_{d} \int\left(\delta_{y}^{(\eta)}-\delta_{x}^{(\eta)}\right)\left(U+g_{\eta}(\cdot-x)\right) \\
> & \quad \simeq 2 c_{d} \int U\left(\delta_{y}^{(\eta)}-\delta_{x}^{(\eta)}\right) \quad \text { as } \eta \rightarrow 0
> \end{aligned}
> $$
>
> where we have used that $g_{\eta}=g(\eta)$ on $\partial B(0, \eta)$. Thus, if the configuration minimizes the energy, then both sides must always be nonnegative hence $x$ must be at a local (even global) minimum of $U$. This is true, at least formally for $\eta=0$, but can be adapted to smeared out charges with errors that become negligible as $\eta$ gets small. On the other hand, the potential $U$ may be decomposed as
>
> $$
> U=U^{e x t}+U^{i n t}
> $$
>
> where
>
> $$
> U^{i n t}=c_{d} \Delta^{-1}\left(\delta_{0}^{(\eta)}-\mathbf{1}_{B\left(0,2 r_{0}\right)}\right)
> $$
>
> is the potential created by the singular charge at 0 and by the background distribution in the ball, and
>
> $$
> U^{e x t}=c_{d} \Delta^{-1}\left(\sum_{p \in \Lambda \backslash\{x, 0\}} \delta_{p}^{(\eta)}-\mathbf{1}_{B\left(0,2 r_{0}\right)^{c}}\right)
> $$
>
> is the potential generated by all the other charges, without $x$ (and the background distribution). We may then observe that $U^{\text {ext }}$ is super-harmonic in the ball $B\left(0,2 r_{0}\right)$ and thus achieves its minimum at some point $\bar{x}$ that belongs to the boundary $\partial B\left(0,2 r_{0}\right)$. Moreover, $U^{\text {int }}$ is radial and explicitly computable, and if $r_{0}$ is small enough one can check that $U^{\text {int }}(r)$ is decreasing and thus $U^{\text {int }}$ achieves its minimum over $B\left(0,2 r_{0}\right)$ on the boundary $\partial B\left(0,2 r_{0}\right)$. But then if $x \in B\left(0,2 r_{0}\right)$ and $x \neq 0, x$ can be moved to $y=\bar{x}$, this decreases $U$, hence in view of (6.17), this decreases the energy (how much it can be decreased can be better estimated, and this quantitative version of the argument allows to adapt the proof to the case of a bounded set and with $\eta$ nonzero). This shows the desired result: if 0 and $x$ (hence two arbitrary points in the configuration) are not separated by a distance $2 r_{0}$ depending only on $d$, then the energy can be decreased. $\square$



### 6.2 Upper bound and consequences for ground states

As already mentioned, the lower bound of Theorem 5.3 needs to be complemented by a corresponding upper bound, proving that the lower bound was sharp. As in $\Gamma$-convergence, this is accomplished by an explicit construction.

The following proposition states the result we can obtain. It shows that we can find some configuration of points for which the lower bound of Corollary 5.3 is sharp. Because we have in view the statistical mechanics problem as well, it will be useful to show that this is true not only for that configuration, but for a "thick enough" neighborhood of it.

**Proposition 6.6** (Upper bound at next order). For any $\varepsilon>0$ there exists $r_{1}>0$ and for any $n$ a set $A_{n} \subset\left(\mathbb{R}^{d}\right)^{n}$ such that

$$
\left|A_{n}\right| \geq n!\left(\pi\left(r_{1}\right)^{d} / n\right)^{n}
$$

and for any $\left(y_{1}, \ldots, y_{n}\right) \in A_{n}$ we have

$$
\limsup _{n \rightarrow \infty} n^{2 / d-2}\left(H_{n}\left(y_{1}, \ldots, y_{n}\right)-n^{2} I\left(\mu_{0}\right)+\left(\frac{n}{2} \log n\right) \mathbf{1}_{d=2}\right) \leq \xi_{d}+\varepsilon,
$$

where $\xi_{d}$ is defined by (5.16).

> [!proof]- Proof
> We sketch the main steps of the construction, which relies on pasting together vector fields obtained via the screening construction of Proposition 6.2, more precisely those given by Corollary 6.5. That corollary was stated for hypercubes but it applies to hyperrectangles as well.
>
> Step 1. We fix some large $R$ and, thanks to assumption (A5) (cf. Section 5.2.1), partition $\Sigma^{\prime}$ (the blown-up of the set $\Sigma$ ) into hyperrectangles $K_{i}$ of sidelengths in $[R, 2 R]$ and such that $\int_{K_{i}} \mu_{0}^{\prime} \in \mathbb{N}$. This is not very difficult to do, cf. SS7, Lemma 7.5\], it leaves however a (layer) region $\Sigma_{\text {bound }}^{\prime}$ near the boundary of $\Sigma^{\prime}$ which cannot exactly be partitioned into hyperrectangles. We let $m_{i}=f_{K_{i}} \mu_{0}^{\prime}$.
>
> Step 2. We paste in each $K_{i}$, copy of the $\bar{h}$ given by Corollary 6.5, translated and rescaled by a factor $m_{i}^{1 / d}$, so that we have a solution to
>
> $$
> \begin{cases}-\Delta \bar{h}_{i}=c_{d}\left(\sum_{p} \delta_{p}-m_{i}\right) & \text { in } K_{i} \\ \frac{\partial \bar{h}_{i}}{\partial \nu}=0 & \text { on } \partial K_{i},\end{cases}
> $$
>
> and
>
> $$
> f_{K_{i}}\left|\nabla\left(\bar{h}_{i}\right)_{\eta}\right|^{2}-m_{i} c_{d} g(\eta) \leq \min _{\overline{\mathcal{A}}_{m_{i}}} \mathcal{W}+o_{R}(1) .
> $$
>
> Note that the rescaling factor does not degenerate by assumption (A6) (cf. Section 5.2.1), that the total number of points in $K_{i}$ is $m_{i}\left|K_{i}\right|=\int_{K_{i}} \mu_{0}^{\prime}$, and that the points are separated by a distance depending only on $\bar{m}$ in assumption (A6), as provided by Corollary 6.5. Step 3. Since $m_{i}$ is not the desired weight $\mu_{0}^{\prime}$, we correct $\bar{h}_{i}$ by adding a solution to
>
> $$
> \begin{cases}-\Delta u_{i}=c_{d}\left(m_{i}-\mu_{0}^{\prime}\right) & \text { in } K_{i} \\ \frac{\partial u_{i}}{\partial \nu}=0 & \text { on } \partial K_{i} .\end{cases}
> $$
>
> Thanks to assumption (A6), we know that $\mu_{0}^{\prime}$ varies slowly (more precisely $\left|\nabla \mu_{0}^{\prime}\right| \leq$ $C n^{-1 / d}$ at the scale considered), so $\left\|m_{i}-\mu_{0}^{\prime}\right\|_{L^{\infty}\left(K_{i}\right)}$ is small, which allows to prove by elliptic regularity estimates that $u_{i}$ is small in a strong sense. We note that this is the point where we use the $C^{1}$ regularity of $\mu_{0}$ on its support, but that it could easily be replaced by a weaker statement showing slow variation (such as a Hölder continuity assumption). We then let $E_{i}=\nabla \bar{h}_{i}+\nabla u_{i}$ in each $K_{i}$.
>
> Step 4. We complete the construction by defining a vector field of the right form in the region $\Sigma_{\text {bound }}^{\prime}$ near the boundary of $\Sigma^{\prime}$. Because that region has a negligible volume, it is not important to use an approximate minimizer of $\mathcal{W}$, it suffices to construct some vector field $E_{\text {bound }}$ associated to well-separated points, and satisfying
>
> $$
> \begin{cases}-\operatorname{div} E_{\mathrm{bound}}=c_{d}\left(\sum_{p \in \Lambda_{\mathrm{bound}}} \delta_{p}-\mu_{0}^{\prime}\right) & \text { in } \Sigma_{\mathrm{bound}}^{\prime} \\ E_{\mathrm{bound}} \cdot \nu=0 & \text { on } \partial \Sigma_{\mathrm{bound}}^{\prime} .\end{cases}
> $$
>
> and
>
> $$
> \int_{\Sigma_{\text {bound }}^{\prime}}\left|E_{\text {bound }, \eta}\right|^{2}-\# \Lambda_{\text {bound }} c_{d} g(\eta) \leq o(n) .
> $$
>
> Step 5. We paste together the vector fields $E_{i}$ and $E_{\text {bound }}$ defined in all the regions that make up $\Sigma^{\prime}$, extend them by 0 outside $\Sigma^{\prime}$, and call the result $E$. Because the normal components of these vector fields are continuous across the interfaces between the regions, $E$ globally satisfies a relation of the form
>
> $$
> -\operatorname{div} E=c_{d}\left(\sum_{p \in \Lambda_{n}} \delta_{p}-\mu_{0}^{\prime}\right) \quad \text { in } \mathbb{R}^{d},
> $$
>
> for a collection of points $\Lambda_{n}$ in $\Sigma^{\prime}$ which are simple and well separated, and for which we can check that $\# \Lambda_{n}=n$ (since $\int_{\Sigma^{\prime}} \mu_{0}^{\prime}=n \int \mu_{0}=n$ ). The vector field $E$ is no longer a gradient, however we can keep the points of $\Lambda_{n}$ and define $h_{n, \eta}^{\prime}$ associated to them via (3.30). Computing exactly as in Step 4 of the proof of Proposition 6.2. shows that
>
> $$
> \int_{\mathbb{R}^{d}}\left|\nabla h_{n, \eta}^{\prime}\right|^{2} \leq \int_{\mathbb{R}^{d}}\left|E_{\eta}\right|^{2}
> $$
>
> where $E_{\eta}$ is as in (4.5) and in view of the above ( $\nabla u_{i}$ is negligible), we may write
>
> $$
> \int_{\mathbb{R}^{d}}\left|\nabla h_{n, \eta}^{\prime}\right|^{2} \leq \int_{\mathbb{R}^{d}}\left|E_{\eta}\right|^{2} \leq \sum_{i} \int_{K_{i}}\left|\nabla\left(\bar{h}_{i}\right)_{\eta}\right|^{2}+\int_{\Sigma_{\text {bound }}^{\prime}}\left|E_{\text {bound }, \eta}\right|^{2}+\text { negligible terms. }
> $$
>
> Step 6. We estimate the energy of the constructed configuration. Adding the contributions given by (6.20), (6.21), and inserting into (6.22), we obtain that for $R$ and $\eta$ given, we have a configuration of points $\left\{x_{1}^{\prime}, \ldots, x_{n}^{\prime}\right\}=\Lambda_{n}$ (and a corresponding blown-down configuration $\left(x_{1}, \ldots, x_{n}\right)$ ) for which
>
> $$
> \int_{\mathbb{R}^{d}}\left|\nabla h_{n, \eta}^{\prime}\right|^{2}-n c_{d} g(\eta) \leq \sum_{i}\left|K_{i}\right| \min _{\overline{\mathcal{A}}_{m_{i}}} \mathcal{W}+n o_{R}(1) .
> $$
>
> Using a Riemann sum argument and the continuity of $m \mapsto \min _{\overline{\mathcal{A}}_{m}} \mathcal{W}$ which follows from (4.14)-(4.15), we conclude that
>
> $$
> \int_{\mathbb{R}^{d}}\left|\nabla h_{n, \eta}^{\prime}\right|^{2}-n c_{d} g(\eta) \leq \int_{\Sigma^{\prime}}\left(\min _{\overline{\mathcal{A}}_{\mu_{0}^{\prime}}(x)} \mathcal{W}_{\eta}\right) d x+o_{R}(n) .
> $$
>
> Since the points are well-separated, as soon as $\eta$ is small enough, we are in the case of equality of Proposition 3.6, which means that we may write (using also that $\zeta\left(x_{i}\right)=0$ by Definition 2.18 since all the $x_{i}$ ’s are in $\Sigma$ )
>
> $$
> \begin{aligned}
> H_{n}\left(x_{1}, \ldots, x_{n}\right) \leq n^{2} I\left(\mu_{0}\right)-\left(\frac{n}{2} \log n\right) & \mathbf{1}_{d=2} \\
> & +\frac{n^{2-2 / d}}{c_{d}}\left(\frac{1}{n} \int_{\Sigma^{\prime}} \min _{\mu_{\mu_{0}^{\prime}(x)}} \mathcal{W}_{\eta} d x+o_{R}(1)\right) .
> \end{aligned}
> $$
>
> Taking $R$ large enough and $\eta$ small enough, and using the fact that $\min _{\overline{\mathcal{A}}_{m}} \mathcal{W}_{\eta} \rightarrow$ $\min _{\overline{\mathcal{A}}_{m}} \mathcal{W}$ as $\eta \rightarrow 0$, and by definition of $\xi_{d}$, we can find $\left(x_{1}, \ldots, x_{n}\right)$ so that (6.19) holds, i.e. so that we have the desired right-hand side up to an error $\varepsilon$.
>
> Step 7. The statement about the volume of the set $A_{n}$ follows by noting that if $y_{i} \in B\left(x_{i}, r_{1} n^{-1 / d}\right)$ for $r_{1}$ small enough (depending on $r_{0}$ ) then $y_{1}, \ldots, y_{n}$ are also well separated and we may perform the same analysis for $H_{n}\left(y_{1}, \ldots, y_{n}\right)$, except with an additional error depending only on $r_{1}$ and going to 0 when $r_{1} \rightarrow 0$, so which can be made $<\varepsilon$ by taking $r_{1}$ small enough. It is in addition clear that the set of such $y_{i}$ ’s has volume $n!\left(r_{1}^{d} / n\right)^{n}$ in configuration space: the $r_{1}^{d} / n$ term is the volume of the ball $B\left(x_{i}, r_{1} n^{-1 / d}\right)$, it is raised to the power $n$ because there are $n$ points in the configuration, and multiplied by $n!$ because permuting $y_{1}, \ldots, y_{n}$ does not change the energy. $\square$



**Remark 6.7**. If we view these results as a $\Gamma$-convergence at next order of $H_{n}$, then Theorem 5.3 provides the $\Gamma$-liminf relation, but Proposition 6.6 only provides the $\Gamma$-limsup relation at the level of minimizers, which is enough to conclude about these, but does not provide a full $\Gamma$-convergence result. To get one, we would need to construct recovery sequences for all probabilities $P$ satisfying the first two properties of Theorem 5.3. This is technically more complicated, because such $P$ ’s need to be approximated by a single sequence, and it was accomplished in SS7\] for $W$ in dimension 2. In the setting of $\mathcal{W}$, we are limited by the fact that our screening procedure is written only for configurations with well-separated points.

Comparing with the lower bound result of Theorem 5.3, we immediately obtain the following result on the minimum and minimizers of the Coulomb gas Hamiltonian.

**Theorem 6.2** (Ground state energy expansion and microscopic behavior of minimizers). Assume $V$ is continuous and such that the equilibrium measure exists and satisfies (A5)-(A6) (cf. Section 5.2.1). As $n \rightarrow \infty$ we have

$$
\min H_{n}=n^{2} I\left(\mu_{0}\right)-\left(\frac{n}{2} \log n\right) \mathbf{1}_{d=2}+n^{2-2 / d} \xi_{d}+o\left(n^{2-2 / d}\right),
$$

where $\xi_{d}$ is as in (5.16), and it holds that $\xi_{d}=\min \widetilde{\mathcal{W}}$. In addition, if $\left(x_{1}, \ldots, x_{n}\right) \in$ $\left(\mathbb{R}^{d}\right)^{n}$ minimize $H_{n},{ }^{1}$ etting $h_{n}^{\prime}$ be associated via (3.21) and $P_{n}$ and $P$ be as in Theorem 5.3, then $P$ minimizes $\widetilde{\mathcal{W}}$ and for $P$-a.e. $(x, E), E$ minimizes $\mathcal{W}$ over $\overline{\mathcal{A}}_{\mu_{0}(x)}$.

This result was obtained in \[RouSe\] for $d \geq 2$ and previously for $d=2$ in SS7\] with $W$ instead of $\mathcal{W}$, which gives another proof that in that case $\min _{\mathcal{A}_{1}} W=$ $\min _{\overline{\mathcal{A}}_{1}} \mathcal{W}$ (we have seen other ways of justifying this in Corollary 4.10). In SS8 the corresponding result for $d=1$ is obtained:

$$
\min H_{n}=n^{2} I\left(\mu_{0}\right)-n \log n+n\left(\frac{1}{2 \pi} \min _{\mathcal{A}_{1}} W-\int \mu_{0}(x) \log \mu_{0}(x) d x\right)+o(n)
$$

> [!note]- Source note
> ${ }^{1}$ again, the configuration depends implicitly on $n$

and we recall that in that case the value of the minimum of $W$ is known, cf. Theorem 4.1.

These expansions of the minimal energy are to be compared to Theorem 2.2 : we have obtained as announced a next order expansion of the minimal energy, in terms of the unknown (except in 1D) constants $\min W$, $\min \mathcal{W}$, and we have seen that - modulo the logarithmic terms in dimensions 1 and 2 - this next order term lives at the order $n^{2-2 / d}$, something which was not immediate. Moreover, with the statement "for $P$-a.e. $(x, E), E$ minimizes $\mathcal{W}$ over $\overline{\mathcal{A}}_{\mu_{0}(x)}$," we have obtained a characterization of the minimizers at the microscopic level : after blow-up around a point $x \in \Sigma$ chosen uniformly, one sees a jellium of points with density (or "background") $\mu_{0}(x)$ (note that this is the only way - through the equilibrium measure - that the result depends on the potential $V$ ), which has to almost everywhere be a minimizer of $\mathcal{W}$. This reduces the study of the minimizers of $H_{n}$ to the minimization of $\mathcal{W}$. If one believes that minimizers of $\mathcal{W}$ are lattices, as one is led to believe in dimension 2 (recall in dimension 2 the Abrikosov triangular lattice is the unique best one), then one expects that minimizers of $H_{n}$ microscopically look "almost-everywhere" like such lattices.

In \[RNSe\] we showed that in dimension 2, for true minimizers (and not just configurations whose energy is asymptotically minimal) the "almost-everywhere" part of the statement can be replaced by "everywhere". We also showed as in the proof of Proposition 6.1 that for minimizers, points are separated by a distance $c n^{-1 / d}$ with $c>0$ depending only on the dimension and $\left\|\mu_{0}\right\|_{L^{\infty}}$, and that the discrepancies of the numbers of points (cf. Lemma 3.12) are $O\left(R^{d-1}\right)$ (this can be compared to \[AOC\]). Those results should be adaptable to general dimensions.

### 6.3 Consequences on the statistical mechanics

Now that we have completed the expansion at next order of the Hamiltonian $H_{n}$, we may, just as in Section 2.6, apply it to obtain information on the thermal states and the partition function, by simply inserting this expansion into (2.58). In this context, the result of Theorem 6.2 on ground states can be viewed as a zero temperature (or $\beta=\infty$ ) result.

**Theorem 6.3** (Next order asymptotic expansion of the partition function). Assume $V$ is continuous and such that $\mu_{0}$ exists and satisfies (A4)-(A6) (cf. (2.62) and Section 5.2.1). Assume $\bar{\beta}:=\limsup _{n \rightarrow+\infty} \beta n^{1-2 / d}>0$. Then there exists $C_{\bar{\beta}}$ (depending on $V$ and $d$ ) such that $\lim _{\bar{\beta} \rightarrow+\infty} C_{\bar{\beta}}=0$ and

$$
\left|\log Z_{n, \beta}+\frac{\beta}{2}\left(n^{2} I\left(\mu_{0}\right)-\left(\frac{n}{2} \log n\right) \mathbf{1}_{d=2}+n^{2-2 / d} \xi_{d}\right)\right| \leq C_{\bar{\beta}} \bar{\beta} n,
$$

where $\xi_{d}$ is as in (5.16).

In SS8\] one finds the analogous result in dimension 1: there exists $C_{\beta}$ with $\lim _{\beta \rightarrow+\infty} C_{\beta}=0$ such that

$$
\left|\log Z_{n, \beta}+\frac{\beta}{2}\left(n^{2} I\left(\mu_{0}\right)-n \log n+n \xi_{1}\right)\right| \leq C_{\beta} \beta n,
$$

with $\xi_{1}=\frac{1}{2 \pi} \min _{\mathcal{A}_{1}} W-\int_{\mathbb{R}} \mu_{0} \log \mu_{0}$. These results should be compared to the expansion stated in Theorem 2.3 : again, we obtain here an expansion to next order. The expansion gets more precise as $\bar{\beta} \rightarrow+\infty$ i.e. $\beta \gg n^{2 / d-1}$ (and then one essentially recovers the minimal energy as in Theorem 6.2). However it already identifies the conjectured crystallization regime as $\beta \gg n^{2 / d-1}$, and complements the result of Corollary 3.8 by a lower bound of similar form. Except in dimension 1, where as already mentioned, $Z_{n, \beta}$ is exactly known via Selberg integrals (at least for $V$ quadratic), these results improve on the known results.

We conclude with a result of large deviations type, which improves on Theorem 2.3 by bounding the probability of rare microscopic events.

**Theorem 6.4** (Rare events at the microscopic scale). Assume $V$ is continuous and satisfies (A3)-(A6). Let $i_{n}$ be the map which to any $x_{1}, \ldots, x_{n} \in \mathbb{R}^{d}$ associates $P_{n} \in \mathcal{P}(\Sigma \times X)$ as in Theorem 5.3. For any $n>0$ let $A_{n} \subset\left(\mathbb{R}^{d}\right)^{n}$ and

$$
A_{\infty}=\left\{P \in \mathcal{P}(\Sigma \times X) \mid \exists\left(x_{1}, \ldots, x_{n}\right) \in A_{n}, i_{n}\left(x_{1}, \ldots, x_{n}\right) \rightharpoonup P \text { up to a subsequence }\right\} .
$$

Let $\bar{\beta}>0$ be as in Theorem 6.3, $\xi_{d}$ be as in (5.16), and $\widetilde{\mathcal{W}}$ as in (5.14). There exists $C_{\bar{\beta}}$ such that $\lim _{\bar{\beta} \rightarrow+\infty} C_{\bar{\beta}}=0$, and

$$
\limsup _{n \rightarrow \infty} \frac{\log \mathbb{P}_{n}^{\beta}\left(A_{n}\right)}{n^{2-2 / d}} \leq-\frac{\beta}{2}\left(\inf _{P \in A_{\infty}} \widetilde{\mathcal{W}}-\xi_{d}-C_{\bar{\beta}}\right) .
$$

Here $A_{\infty}$ is the set of accumulation points of the $P_{n}$ ’s associated to configurations in $A_{n}$. Another way of phrasing this result is that in the limit $n \rightarrow \infty$

$$
\widetilde{\mathcal{W}}(P) \leq \xi_{d}+C_{\bar{\beta}}=\min \widetilde{\mathcal{W}}+C_{\bar{\beta}}
$$

except with exponentially decaying probability. This means that we have a threshhold phenomenon: the Gibbs measure concentrates on configurations whose $\widetilde{\mathcal{W}}$ is below the minimum plus $C_{\bar{\beta}}$. The threshhold tends to 0 as $\beta \gg n^{2 / d-1}$ and, in that regime, the Gibbs measure concentrates on minimizers of $\widetilde{\mathcal{W}}$, a weak crystallization statement. This indicates that even at nonzero temperature, configurations have some order (if one believes of seeing $\mathcal{W}$ as a measure of disorder, cf. the end of Section 4.5), in the sense that their $\widetilde{\mathcal{W}}$ cannot be too large.

> [!proof]- Proof of Theorems 6
> 2 and 6.4. The proof is a direct consequence of the definition of $\mathbb{P}_{n}^{\beta}$ and Theorem 5.3, following the same method as in Theorem 2.3. We start by obtaining a lower bound for $Z_{n, \beta}$ from Proposition 6.6: let $\varepsilon>0$ be given. By definition of $Z_{n, \beta}$, we may write
>
> $$
> Z_{n, \beta}=\int_{\left(\mathbb{R}^{d}\right)^{n}} e^{-\frac{\beta}{2} H_{n}\left(x_{1}, \ldots, x_{n}\right)} d x_{1} \ldots d x_{n} \geq \int_{A_{n}} e^{-\frac{\beta}{2} H_{n}\left(x_{1}, \ldots, x_{n}\right)} d x_{1} \ldots d x_{n}
> $$
>
> where $A_{n}$ is the set given by Proposition 6.6. Taking the logarithm and inserting (6.19), we obtain
>
> $$
> \log Z_{n, \beta} \geq \log \left|A_{n}\right|-\frac{\beta}{2}\left(n^{2} I\left(\mu_{0}\right)+\left(\frac{n}{2} \log n\right) \mathbf{1}_{d=2}+n^{2-2 / d}\left(\xi_{d}+\varepsilon\right)\right) .
> $$
>
> But $\log \left|A_{n}\right| \geq \log \left(n!\pi\left(r_{1}\right)^{d} / n\right)^{n} \geq-C_{\varepsilon} n-C$ using Stirling’s formula, where $C_{\varepsilon}$ depends on $r_{1}$, itself depending on $\varepsilon$. Inserting, we obtain the lower bound corresponding to (6.25).
>
> Conversely, let $A_{n}$ be an arbitrary set in $\left(\mathbb{R}^{d}\right)^{n}$. Assume $\left(x_{1}, \ldots, x_{n}\right)$ minimizes (or almost minimizes) $H_{n}$ over $A_{n}$, then Theorem 5.3 gives us that
>
> $$
> \begin{aligned}
> H_{n}\left(x_{1}, \ldots, x_{n}\right) & -2 n \sum_{i=1}^{n} \zeta\left(x_{i}\right)+\left(\frac{n}{2} \log n\right) \mathbf{1}_{d=2} \\
> & \geq n^{2-2 / d}\left(\widetilde{\mathcal{W}}(P)+o_{n}(1)\right) \geq n^{2-2 / d}\left(\inf _{P \in A_{\infty}} \widetilde{\mathcal{W}}(P)+o_{n}(1)\right)
> \end{aligned}
> $$
>
> It follows that, inserting this estimate into (2.58), we obtain an upper bound on the probability of $A_{n}$ by writing
>
> $$
> \begin{aligned}
> \log \mathbb{P}_{n}^{\beta}\left(A_{n}\right) \leq & -\log Z_{n, \beta} \\
> -\frac{\beta}{2}\left(-\left(\frac{n}{2} \log n\right) \mathbf{1}_{d=2}+n^{2-2 / d}\right. & \left.\left(\inf _{P \in A_{\infty}} \widetilde{\mathcal{W}}(P)+o_{n}(1)\right)\right) \\
> & +\log \int_{\left(\mathbb{R}^{d}\right)^{n}} e^{-\beta n \sum_{i=1}^{n} \zeta\left(x_{i}\right)} d x_{1} \ldots d x_{n}
> \end{aligned}
> $$
>
> Inserting the lower bound on $\log Z_{n, \beta}$ obtained above, and the result of Lemma 3.9 (since our assumptions ensure that $\beta n \rightarrow \infty$ as $n \rightarrow \infty$ ) we find
>
> $$
> \begin{aligned}
> \log \mathbb{P}_{n}^{\beta}\left(A_{n}\right) \leq-\log Z_{n, \beta}-\frac{\beta}{2} n^{2-2 / d}\left(-\xi_{d}+\inf _{P \in A_{\infty}} \widetilde{\mathcal{W}}(P)\right. & \left.+o_{n}(1)\right) \\
> & +n\left(|\omega|+o_{n}(1)\right) .
> \end{aligned}
> $$
>
> Taking in particular $A_{n}=\left(\mathbb{R}^{d}\right)^{n}$, we have $\mathbb{P}_{n}^{\beta}\left(A_{n}\right)=1$, and we can check that
>
> $$
> A_{\infty} \subset\left\{P \mid E \in \overline{\mathcal{A}}_{\mu_{0}(x)} P \text {-.a.e, and the first marginal of } P\right. \text { is the normalized }
> $$
>
> Lebesgue measure on $\Sigma\}$ by Theorem 5.3. It follows as previously that
>
> $$
> \inf _{P \in A_{\infty}} \widetilde{\mathcal{W}}(P)=\frac{1}{c_{d}} \int \min _{\overline{\mathcal{A}}_{\mu_{0}(x)}} \mathcal{W} d x=\xi_{d}
> $$
>
> by the change of scales formula. Inserting into (6.27), we deduce the upper bound for $\log Z_{n, \beta}$ stated in (6.25). This completes the proof of (6.25) and of Theorem 6.2. Using then again (6.27) for a general $A_{n}$, and plugging in (6.25), we obtain the result of Theorem 6.4. $\square$



The analogues of Theorems 6.2, 6.3 and 6.4 are obtained in PS for the more general case of Riesz interaction kernels $g(x)=|x|^{-s}$ with $d-2 \leq s<d$.

In LS we are able to go further and obtain, for the Riesz as well as the Coulomb interaction kernel, a complete next order Large Deviations Principle on the limiting objects $P$, with rate function

$$
\widetilde{\mathcal{W}}(P)+\frac{1}{\bar{\beta}} \operatorname{Ent}(P)
$$

where $\operatorname{Ent}(P)$ is a specific relative entropy with respect to the Poisson process. This implies the existence of an exact asymptotic expansion of $\log Z_{n, \beta}$ up to order $n$, hence of a thermodynamic limit, as well as several other results.

## 7 The Ginzburg-Landau functional: presentation and heuristics

In this chapter, we present some nonrigorous heuristics on the Ginzburg-Landau model that allow to see how and when vortices are expected to form in minimizers. A detailed presentation of the functional and of the related physics was already given in \[SS4, Chap. 2\], so we will try here to focus more on the new additions compared to that reference. We also refer to the classic book of \[DeG\].

### 7.1 The functional

Let us start by recalling the expression of the Ginzburg-Landau functional that was introduced in (1.1) in Chapter 1:

$$
G_{\varepsilon}(u, A)=\frac{1}{2} \int_{\Omega}|(\nabla-i A) u|^{2}+\left|\operatorname{curl} A-h_{\mathrm{ex}}\right|^{2}+\frac{\left(1-|u|^{2}\right)^{2}}{2 \varepsilon^{2}},
$$

and the Ginzburg-Landau equations

$$
\text { (GL) }\left\{\begin{array}{cc}
-\nabla_{A}^{2} u=\frac{1}{\varepsilon^{2}} u\left(1-|u|^{2}\right) & \text { in } \Omega \\
-\nabla^{\perp} h=\left\langle i u, \nabla_{A} u\right\rangle & \text { in } \Omega
\end{array}\right.
$$

with boundary conditions

$$
\left\{\begin{array}{cc}
\nabla_{A} u \cdot \nu=0 & \text { on } \partial \Omega \\
h=h_{\mathrm{ex}} & \text { on } \partial \Omega .
\end{array}\right.
$$

The precise meaning of the quantities appearing here was given in Chapter 1. It is an important fact that this is a $\mathbb{U}(1)$ gauge theory, i.e. all the physically meaningful quantities, such as the energy and the equations (GL) are invariant under the gauge-transformations

$$
\left\{\begin{array}{l}
u \mapsto u e^{i \Phi} \\
A \mapsto A+\nabla \Phi
\end{array}\right.
$$

where $\Phi$ is any smooth real-valued function. One may easily check that, in addition to the energy, gauge-invariant quantities include $|u|^{2}$ which represents the density of superconducting electrons, the magnetic field $h=\nabla \times A$, and the superconducting current $j:=\left\langle i u, \nabla_{A} u\right\rangle$. For more general gauge theories in theoretical physics, in particular non-Abelian ones, we refer to JaTau, MS.

### 7.2 Types of states, critical fields

### 7.2.1 Types of solutions and phase transitions

Three types of solutions (or states) to (GL) can be found:

- 1.  the normal solution : $\left(u \equiv 0, \operatorname{curl} A \equiv h_{\mathrm{ex}}\right)$. This is a true solution to $(G L)$ and its energy is very easily computed: it is $\frac{|\Omega|}{4 \varepsilon^{2}}$.

- 2.  the Meissner solution (or superconducting solution) : $(u \equiv 1, A \equiv 0)$, and all its gauge-transforms. This is a true solution if $h_{\mathrm{ex}}=0$, and a solution close to this one (i.e. with $|u| \simeq 1$ everywhere) persists if $h_{\mathrm{ex}}$ is not too large. Its energy is approximately $G_{\varepsilon}(1,0)=\frac{h_{\mathrm{ex}}{ }^{2}}{2}|\Omega|$. By comparing these energies, we see that the Meissner solution is more favorable when $h_{\mathrm{ex}}$ is small, while the normal solution is more favorable when $h_{\mathrm{ex}}$ is large enough, more precisely when $h_{\mathrm{ex}}>\frac{1}{\varepsilon \sqrt{2}}$.

- 3.  the vortex solutions: there is another state, with vortices, called the mixed state where normal and superconducting phases co-exist, and which is more favorable for intermediate values of $h_{\mathrm{ex}}$.

The physics gives us the following more precise results. There are three main critical values of $h_{\mathrm{ex}}$ or critical fields $H_{c_{1}}, H_{c_{2}}$, and $H_{c_{3}}$, for which phase-transitions occur.

- -  For $h_{\mathrm{ex}}<H_{c_{1}}$ there are no vortices and the energy minimizer is the superconducting state $(u \equiv 1, A \equiv 0)$. (This is a true solution if $h_{\mathrm{ex}}=0$, and a solution close to this one (i.e. with $|u| \simeq 1$ everywhere) persists if $h_{\mathrm{ex}}$ is not too large.) It is said that the superconductor "expels" the applied magnetic field, this is the "Meissner effect", and the corresponding solution is called the Meissner solution.

- -  For $h_{\mathrm{ex}}=H_{c_{1}}$, which is of the order of $|\log \varepsilon|$ as $\varepsilon \rightarrow 0$, the first vortice(s) appear.

- -  For $H_{c_{1}}<h_{\mathrm{ex}}<H_{c_{2}}$ the superconductor is in the "mixed phase" i.e. there are vortices, surrounded by superconducting phase where $|u| \simeq 1$. The higher $h_{\mathrm{ex}}>H_{c_{1}}$, the more vortices there are. The vortices repel each other so they tend to arrange in triangular Abrikosov lattices in order to minimize their repulsion.

- -  For $h_{\mathrm{ex}}=H_{c_{2}} \sim \frac{1}{\varepsilon^{2}}$, the vortices are so densely packed that they overlap each other, and a second phase transition occurs, after which $|u| \sim 0$ inside the sample, i.e. all superconductivity in the bulk of the sample is lost.

- -  For $H_{c_{2}}<h_{\mathrm{ex}}<H_{c_{3}}$ superconductivity persists only near the boundary, this is called surface superconductivity. More details and the mathematical study of this transition are found in \[FH1\] and references therein.

- -  For $h_{\mathrm{ex}}>H_{c_{3}}=O\left(\frac{1}{\varepsilon^{2}}\right)$ (defined in decreasing fields), the sample is completely in the normal phase, corresponding to the "normal" solution $u \equiv$ $0, h \equiv h_{\mathrm{ex}}$ of (GL). See \[GP\] for a proof.

The picture below represents the phase diagram for two-dimensional superconductors which is found in physics textbooks.

![Figure 1](<https://cdn.mathpix.com/cropped/2dc3ac62-ec3d-49f7-8ef7-ddd579cb3e1e-109.jpg?height=637&width=669&top_left_y=425&top_left_x=614>)

Figure 7.1. Phase diagram in $\mathbb{R}^{2}$

### 7.2.2 Vortex solutions

We have already mentioned in Chapter 1 that vortices are isolated zeroes of the order parameter $u$, and that they come with an integer topological degree.

When $\varepsilon$ is small, the potential term in (7.1) implies that any discrepancy between $|u|$ and 1 is strongly penalized, and a scaling argument hints that $|u|$ is different from 1 only in regions of characteristic size $\varepsilon$. A typical vortex centered at a point $x_{0}$ "looks like" $u=\rho e^{i \varphi}$ with $\rho\left(x_{0}\right)=0$ and $\rho(x)=f\left(\frac{\left|x-x_{0}\right|}{\varepsilon}\right)$ where $f(0)=0$ and $f$ tends to 1 as $r \rightarrow+\infty$, i.e. its characteristic core size is $\varepsilon$, and

$$
\frac{1}{2 \pi} \int_{\partial B\left(x_{0}, R \varepsilon\right)} \frac{\partial \varphi}{\partial \tau}=d \in \mathbb{Z}
$$

is its degree (note that the phase $\varphi$ can only be understood as a "multi-valued function"). For example $\varphi=d \theta$ where $\theta$ is the polar angle centered at $x_{0}$ yields a vortex of degree $d$.

True radial solutions in $\mathbb{R}^{2}$ of the Ginzburg-Landau equations of degree $d$, of the form

$$
u_{d}(r, \theta)=f_{d}(r) e^{i d \theta}, \quad A_{d}(r, \theta)=g_{d}(r)(-\sin \theta, \cos \theta)
$$

have been shown to exist \[Plo1, Plo2, BC\]. In \[GS\], it was shown that they are stable for $\varepsilon<1 / \sqrt{2}$ and $|d| \leq 1$ and for $\varepsilon \geq 1 / \sqrt{2}$, unstable otherwise.

Let us compute the approximate energy of the rescaled version of such a solution, in a bounded size domain (say $B_{R}$ ) : letting $\widetilde{u_{d}}(r, \theta)=u_{d}\left(\frac{r}{\varepsilon}, \theta\right)$ and

$$
\begin{aligned}
& \widetilde{A_{d}}(r, \theta)=\frac{1}{\varepsilon} A_{d}\left(\frac{r}{\varepsilon}, \theta\right), \\
&=\frac{1}{2} \int_{B_{R}}\left|\nabla_{\widetilde{A_{d}}} \widetilde{u_{d}}\right|^{2}=\frac{1}{2} \int_{B_{R / \varepsilon}}\left|\nabla_{A_{d}} u_{d}\right|^{2} \\
&=\frac{1}{2} \int_{B_{R / \varepsilon}}\left|\nabla f_{d}\right|^{2}+f_{d}^{2}\left|\nabla(d \theta)-A_{d}\right|^{2} \\
& \approx \frac{1}{2} \int_{B_{R / \varepsilon}}\left|\nabla f_{d}\right|^{2}+\frac{1}{2} \int_{0}^{R / \varepsilon} f_{d}^{2}\left(\frac{d}{r}\right)^{2} 2 \pi r d r d \theta \\
&=\pi d^{2} \int_{1}^{R / \varepsilon} \frac{d r}{r}=\pi d^{2} \log \frac{R}{\varepsilon},
\end{aligned}
$$

as $\varepsilon \rightarrow 0$. Here we have used the fact that $f_{d}$ is expected to have a cut-off effect in balls of lensgthscale $\varepsilon$ near the vortex center (here the origin). The error in the above estimate is in fact $O(1)$ as $\varepsilon \rightarrow 0$. We thus see that with such an ansatz, in a solution with vortices, each of them "costs" at leading order an energy $\pi d^{2}|\log \varepsilon|$, with $d$ its degree.

In a bounded domain, there are indeed solutions with several such vortices glued together, for example arranged along a triangular lattice (their existence is proved at least as a bifurcation from the normal solution, see \[Chap2, Alm\].

### 7.2.3 Related models: superfluids and rotating Bose-Einstein condensates

For comparison, it is interesting to mention the energy functional corresponding to the Gross-Pitaevskii model (in the so-called Thomas-Fermi regime) of superfluids such as Bose-Einstein condensates, in rotation with velocity vector $\Omega$, and in a confining potential $V$ (cf. Fe\] for general reference and LieSei2 for the derivation from quantum mechanics)

$$
\operatorname{GP}(u)=\int_{\mathbb{R}^{2}}|\nabla u|^{2}-(\Omega \times x) \cdot\langle i u, \nabla u\rangle+V(x)|u|^{2}+G|u|^{4}
$$

which, after completing the squares can equivalently be written as

$$
\operatorname{GP}(u)=\int_{\mathbb{R}^{2}}|\nabla u-i \Omega \times x u|^{2}+\left(V(x)-\Omega^{2}\right)|u|^{2}+G|u|^{4}
$$

or

$$
\operatorname{GP}_{\varepsilon}(u)=\int_{\mathbb{R}^{2}}|\nabla u-i \Omega \times x u|^{2}+\frac{\left(V_{\mathrm{eff}}(x)-|u|^{2}\right)^{2}}{2 \varepsilon^{2}}
$$

for some effective potential $V_{\text {eff }}$. The well-known analogy with the Ginzburg-Landau model is readily visible: the role of $A$ is replaced by that of the angular momentum vector-field $\Omega \times x$, and that of $h_{\mathrm{ex}}$ by $\Omega$. The effective potential $V_{\text {eff }}$ (which depends on $V, \Omega$, and $G$ ) does not create significant differences from the constant 1 when $\varepsilon$ is small compared to other characteristic constants. The limit $\varepsilon \rightarrow 0$ is called in this context the Thomas-Fermi regime. As a result of this strong analogy, the techniques developed for Ginzburg-Landau adapt well to treat such functionals, cf. the review article \[CPRY\] and references therein. The analogy functions well for rotation angles which are not too large, i.e. for the equivalent of the regime of $h_{\mathrm{ex}}$ (much) smaller than the second critical field $H_{c_{2}}$, but significantly breaks down after that, i.e. the physics is very different for very high rotation (but the mathematical tools are still useful).

### 7.3 Heuristics

### 7.3.1 Rough heuristics

Let us examine the competition between all the (nonnegative) terms appearing in (7.1). We will write $u$ in trigonometric form as $u=\rho e^{i \varphi}$, with again $\varphi$ a "multivalued" function. For a configuration with vortices, we have the formal relation

$$
\nabla \times \nabla \varphi=2 \pi \sum_{i} d_{i} \delta_{a_{i}}
$$

where the $a_{i}$ ’s are the vortex centers, and the $d_{i} \in \mathbb{Z}$ their degrees. This relation is true in the sense of distributions. To check it, it suffices to test against a smooth function and use (7.2) (note also that $\nabla \times \nabla=0$ for true functions).

As we have seen, the term $\int \frac{\left(1-|u|^{2}\right)^{2}}{2 \varepsilon^{2}}$ prefers Meissner states $\rho \simeq 1$, or states with vortices of lengthscale scale $\varepsilon$, while it disfavors the normal state $\rho=0$. By explicit computation, the quantity $\left|\nabla_{A} u\right|^{2}$ is in trigonometric form

$$
\left|\nabla_{A} u\right|^{2}=|\nabla \rho|^{2}+\rho^{2}|\nabla \varphi-A|^{2} .
$$

The term $\int_{\Omega}\left|\nabla_{A} u\right|^{2}$ thus favors $\rho$ to be constant and

$$
\nabla \varphi \approx A .
$$

The term $\int\left|\nabla \times A-h_{\mathrm{ex}}\right|^{2}$ "prefers" the induced field $h=\nabla \times A$ to "align" with the applied field $h_{\mathrm{ex}}$ :

$$
\nabla \times A \approx h_{\mathrm{ex}}
$$

Taking the curl of (7.8) and combining with (7.6) and (7.9) leads to the formal relation

$$
2 \pi \sum_{i} d_{i} \delta_{a_{i}} \approx h_{\mathrm{ex}}
$$

which indicates at least heuristically that when $h_{\mathrm{ex}}$ is not small, there should be vortices (otherwise the left-hand side would vanish). The question of understanding what (7.10) exactly means and in what sense, and what configurations of points $a_{i}$ satisfy this assertion, is the core of the matter of our study. Based on what we have seen in previous chapters, we can expect that the configuration of vortex points $a_{i}$ (with degrees $d_{i}=1$ ) which best approximates the uniform distribution of density $h_{\mathrm{ex}}$ in (7.10), is the triangular Abrikosov lattice of density $h_{\mathrm{ex}}$. We will see that this becomes true only when $h_{\mathrm{ex}}$ is large enough, because as seen above, it costs a fixed amount $\pi d^{2}|\log \varepsilon|$ in the term $\int|\nabla \varphi|^{2}$ to create one vortex. This way, the size of $A$, which is of order $h_{\mathrm{ex}}$ by (7.9), has to become significantly larger than $|\log \varepsilon|$ for this heuristics to be completely correct. Below this threshold, boundary effects are also important, as we shall see, and the true optimal distribution of the vortices is a constant distribution in a subdomain of $\Omega$, analogous to the equilibrium measure for Coulomb gases. We will next give more precise heuristics related to these facts, and give a complete proof in Chapter 9.

### 7.3.2 The vorticity measure and the London equation

The precise meaning to give to relations of the form (7.6) and (7.10) is given via the vorticity measure (or vorticity) of a configuration, defined by

$$
\mu(u, A)=\operatorname{curl}\left\langle i u, \nabla_{A} u\right\rangle+h
$$

which is a gauge-invariant quantity. It was first introduced in this form in \[SS2\], and is the gauge-invariant analogue of the Jacobian determinant of $u$ seen as a map from $\mathbb{R}^{2}$ to $\mathbb{R}^{2}$ in the outlook popularized by Jerrard and Soner JSo, itself previously viewed in \[BBH\] as the Hopf differential of the map $u$. It is also the analogue of the vorticity of a fluid. Note that in trigonometric representation we have

$$
\mu(u, A)=\operatorname{curl}(j+A)=\operatorname{curl}\left(\rho^{2}(\nabla \varphi-A)+A\right) \approx \operatorname{curl} \nabla \varphi
$$

at least when $\rho$ is close to 1 , as is expected in the limit $\varepsilon \rightarrow 0$. This is why, in view of (7.6), we may write the heuristic relation

$$
\mu(u, A) \approx 2 \pi \sum_{i} d_{i} \delta_{a_{i}} .
$$

This relation holds in the asymptotics of $\varepsilon \rightarrow 0$, and its proper meaning will be given in the next chapter. Suffice it for now to say that it is more correct to replace the sum of Dirac masses in the right-hand side of (7.12) by Diracs smeared out at the scale $\varepsilon$ - characteristic lengthscale of the vortices - that we denoted $\delta_{a_{i}}^{(\varepsilon)}$, as alluded to in (1.3), and as done for the Coulomb gas.

Turning again to the functional (7.1), one may observe that for a fixed $u$, the energy $G_{\varepsilon}$ is a positive quadratic function of $A$, thus always has a unique critical point in terms of $A$, and that critical point is a minimum. We may thus always consider that without loss of generality, $G_{\varepsilon}$ has been minimized with respect to $A$, this decreases the energy and does not affect the zeroes of $u$, i.e. the vortices and their degrees, which are the objects we wish to understand. This way, we may assume that the Euler-Lagrange equation associated with this minimization, which is the second relation in (GL), is satisfied, together with its boundary condition:

$$
\begin{cases}-\nabla^{\perp} h=j=\left\langle i u, \nabla_{A} u\right\rangle & \text { in } \Omega \\ h=h_{\mathrm{ex}} & \text { on } \partial \Omega .\end{cases}
$$

Taking the curl of this equation, one obtains $-\Delta h=\operatorname{curl} j$, which we can rewrite, by definition of $\mu$, as

$$
\begin{cases}-\Delta h+h=\mu(u, A) & \text { in } \Omega \\ h=h_{\mathrm{ex}} & \text { on } \partial \Omega .\end{cases}
$$

This is exactly the rigorous version of the London equation (1.3), which directly relates the vorticity $\mu$ and the induced magnetic field $h$. Another way of writing it is that

$$
h(x)=h_{\mathrm{ex}}+\int_{\Omega} G_{\Omega}(x, y)\left(\mu(u, A)-h_{\mathrm{ex}}\right)(y) d y
$$

where $G_{\Omega}$ is a Green-type function (or more correctly a Yukawa potential) of the domain with Dirichlet boundary condition, solution to

$$
\begin{cases}-\Delta G_{\Omega}(\cdot, y)+G_{\Omega}(\cdot, y)=\delta_{y} & \text { in } \Omega \\ G_{\Omega}(\cdot, y)=0 & \text { on } \partial \Omega .\end{cases}
$$

This shows that $h$ can be mathematically seen as the potential generated by the vorticity distribution $\mu(u, A)$ via $G_{\Omega}$. This kernel depends on the domain, but its leading contribution is the Coulomb kernel in dimension $2,-\frac{1}{2 \pi} \log |x|$, hence the origin of the analogy with the 2D Coulomb gas, as explained in Chapter 1.

Note that when the vorticity vanishes, the London equation reduces to

$$
\begin{cases}-\Delta h+h=0 & \text { in } \Omega \\ h=h_{\mathrm{ex}} & \text { on } \partial \Omega,\end{cases}
$$

hence (up to dividing by $h_{\mathrm{ex}}$ ) we can expect a particular role to be played by the function $h_{0}$, solution of

$$
\begin{cases}-\Delta h_{0}+h_{0}=0 & \text { in } \Omega \\ h_{0}=1 & \text { on } \partial \Omega,\end{cases}
$$

which depends only on the domain $\Omega$ and exhibits exponential decay away from $\partial \Omega$. The situation expected when there are no vortices is to have $h \approx h_{\mathrm{ex}} h_{0}$, which physically corresponds to the Meissner effect, for which it is said that the applied magnetic field is expelled by the superconducting sample and only penetrates in it in a layer localized near the boundary (in our normalization, this layer has characteristic lengthscale 1, but physically, it is the so-called penetration depth).

### 7.3.3 Approximation to the energy and formal derivation of the first critical field

We may now justify (1.2), which we recall here :

$$
G_{\varepsilon}(u, A) \approx \frac{1}{2} \int_{\Omega}|\nabla h|^{2}+\left|h-h_{\mathrm{ex}}\right|^{2}
$$

with $h=\nabla \times A$ solving (7.14). Taking the norm of (7.13) we may compute that in trigonometric form $|\nabla h|^{2}=|j|^{2}=\rho^{4}|\nabla \varphi-A|^{2}$. Comparing with (7.7) we thus have

$$
\int_{\Omega}\left|\nabla_{A} u\right|^{2}=\int_{\Omega}|\nabla \rho|^{2}+\frac{|\nabla h|^{2}}{\rho^{2}} .
$$

But for any solution of (GL), it holds that $|u| \leq 1$ (this can be checked using the maximum principle on the equation satisfied by $|u|$ ). We may thus bound from below

$$
\int_{\Omega}\left|\nabla_{A} u\right|^{2} \geq \int_{\Omega}|\nabla h|^{2}
$$

and we expect almost equality in view of the heuristic relation $\rho \approx 1$. The difference will turn out to be indeed negligible as $\varepsilon \rightarrow 0$ as a by-product of our analysis, based on comparing ansatz-free lower bounds and upper bounds obtained by explicit constructions.

Once (7.19) is established, deriving the first critical field can be done formally: at the point where the first vortices appear, we can expect that the induced magnetic field is well approximated to leading order by the magnetic field generated in the situation with no vortices, i.e. $h_{\mathrm{ex}} h_{0}$. One may then expand around that function by setting $h=h_{\mathrm{ex}} h_{0}+h_{1, \varepsilon}$ where $h_{1, \varepsilon}$ is seen as a correction term, insert this into (7.19) and expand in terms of this splitting. This yields

$$
\begin{gathered}
G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right) \approx \frac{h_{\mathrm{ex}}^{2}}{2} \int_{\Omega}\left|\nabla h_{0}\right|^{2}+\left|h_{0}-1\right|^{2}+\frac{1}{2} \int_{\Omega}\left|\nabla h_{1, \varepsilon}\right|^{2}+\left|h_{1, \varepsilon}\right|^{2} \\
+h_{\mathrm{ex}} \int_{\Omega}\left(-\Delta h_{1, \varepsilon}+h_{1, \varepsilon}\right)\left(h_{0}-1\right) \\
=\frac{h_{\mathrm{ex}}^{2}}{2} \int_{\Omega}\left|\nabla h_{0}\right|^{2}+\left|h_{0}-1\right|^{2}+\frac{1}{2} \int_{\Omega}\left|\nabla h_{1, \varepsilon}\right|^{2}+\left|h_{1, \varepsilon}\right|^{2} \\
+h_{\mathrm{ex}} \int_{\Omega}\left(h_{0}-1\right) \mu\left(u_{\varepsilon}, A_{\varepsilon}\right),
\end{gathered}
$$

where for the cross-term we have used an integration by parts, and (7.14) with (7.18). With the approximate relation (7.12) and estimating $\frac{1}{2} \int_{\Omega}\left|\nabla h_{1, \varepsilon}\right|^{2}+h_{1, \varepsilon}^{2}$ as the cost to create a vortex, i.e. $\pi \sum_{i} d_{i}^{2}|\log \varepsilon|$ by the heuristic of Section 7.2.2, we are led to

$$
G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right) \approx \frac{h_{\mathrm{ex}}^{2}}{2} \int_{\Omega}\left|\nabla h_{0}\right|^{2}+\left|h_{0}-1\right|^{2}+\pi \sum_{i} d_{i}^{2}|\log \varepsilon|+2 \pi h_{\mathrm{ex}} \sum_{i} d_{i}\left(h_{0}-1\right)\left(a_{i}\right) .
$$

The energy of a configuration with vortices thus becomes smaller than that of the vortex-free Meissner solution if we can have

$$
\pi \sum_{i} d_{i}^{2}|\log \varepsilon|+2 \pi h_{\mathrm{ex}} \sum_{i} d_{i}\left(h_{0}-1\right)\left(a_{i}\right) \leq 0 .
$$

Noting that $h_{0}-1 \leq 0$ in $\Omega$ by the maximum principle applied to the equation (7.18), a quick examination shows that this can be first achieved when

$$
h_{\mathrm{ex}} \geq \frac{|\log \varepsilon|}{2 \max _{\Omega}\left|h_{0}-1\right|}
$$

and with vortices that have degrees $d_{i}=+1$, located at the point(s) where $h_{0}-1$ achieves its minimum (or equivalently $\left|h_{0}-1\right|$ achieves its maximum). This gives the leading order value of the first critical field

$$
H_{c_{1}} \sim \frac{1}{2 \max _{\Omega}\left|h_{0}-1\right|}|\log \varepsilon| \quad \text { as } \varepsilon \rightarrow 0 .
$$

This heuristic is in fact correct, it first appeared (in a slightly different but equivalent form) in \[BR2\], it was then justified rigorously in \[Se1\]. A proof of the most precise result can be found in \[SS4, Chap. 12\].

This expansion of $H_{c_{1}}$ confirmed and made more precise the expansion known to physicists, e.g. in \[DeG\], by giving the exact prefactor in terms of the domain $\Omega$, and locating the points of nucleation of the first vortices. As soon as there is more than one vortex accumulating near one of the optimal point(s), the Coulomb repulsion between vortices starts to kick in, and slightly delays the onset of more vortices. Again for details we refer to \[SS4\].

We will see in Chapter 9 how to derive more information about the number and optimal distribution of vortices above $H_{c_{1}}$.

## 8 Main mathematical tools for Ginzburg-Landau

Mathematicians started to get interested in the Ginzburg-Landau model mostly in the 90’s, with Berger-Chen, Chapman, Rubinstein, Schatzman, Du, Gunzburger, Baumann, Phillips, cf. e.g. to the review papers \[Chap1, DGP\]. Then, Bethuel-Brezis-Hélein \[BBH\] were the first to introduce tools to systematically study vortices, their exact profile and their asymptotic energy (with important input from Hervé-Hervé \[HH\] and Mironescu \[Mi\]). They did it in the simplified context of the two-dimensional Ginzburg-Landau equation not containing the magnetic gauge (set $A \equiv 0, h_{\mathrm{ex}} \equiv 0$ in (GL)), and under an a priori bound $C|\log \varepsilon|$ on the energy, which allows only for a fixed number of vortices as $\varepsilon \rightarrow 0$. The analysis of that model was completed by many works, including the precise study of solutions by Comte-Mironescu \[CM1\], CM2\], and the monograph of Pacard-Rivière \[PaRi\].

The analysis of the simplified model was adapted to the model with gauge but with a different boundary condition and still the same a priori bound, by Bethuel and Rivière \[BR1,BR2\], still in dimension 2. The three-dimensional (more physical) versions were first studied in Rivière \[Ri\], and later in LR, JSo, BBO, BJOS, among others. For a (slightly outdated) review, we refer to SS4, Chap. 14\].

An important challenge after these works was to be able to treat the case where the a priori bound is released and the number of vortices blows up as $\varepsilon \rightarrow 0$, as really happens in the full model with magnetic field. There are two main related technical tools that have been widely used and applied in such a situation. The first is the "vortex balls construction" method introduced independently by Jerrard Je and Sandier Sa, which allows to get completely general lower bounds for the energy of a configuration in terms of its vortices (regardless of their number and degrees). The second is the so-called "Jacobian estimate" which gives a quantitative estimate and meaning for (7.12), i.e. relates the vorticity of an arbitrary configuration, as defined in (7.11) (or the Jacobian in the gauge-independent version) to its underlying vortices.

### 8.1 The ball construction method

As mentioned, the ball construction method was first introduced in two slightly different variants in \[Sa\] and Je\], and it was reworked and improved over the years e.g. SS8, SS4, SS5, JSp, and extended to higher dimensions JSo, Sa2. It would be too long here to prove the best-to-date results, but we will give an idea of the method and a statement of results. The main question in the end, for what we need here, was to obtain estimates on the energy that allow for only an error of a constant per vortex.

### 8.1.1 A sketch of the method

The method consists in starting by understanding lower bounds for unit-valued complex functions in the plane.

A lower bound on an annulus Assume that $u$ is a (complex-valued) function mapping an annulus (say centered at the origin) to the unit circle, in other words $|u|=1$ in $B_{R} \backslash B_{r}$. If $u$ is sufficiently regular (say, continuous, for more refined assumptions, see BN1, BN2 and references therein), we can define its degree as the integer

$$
d=\operatorname{deg}\left(u, \partial B_{t}\right):=\frac{1}{2 \pi} \int_{\partial B_{t}}\left\langle i u, \frac{\partial u}{\partial \tau}\right\rangle=\frac{1}{2 \pi} \int_{\partial B_{t}} \frac{\partial \varphi}{\partial \tau},
$$

which is constant over $t \in[r, R]$ and where we have written $u=e^{i \varphi}$ for $\varphi$ some real-valued lifting of $u$ (for questions of existence and regularity of a lifting see BM and references therein). We may then write

$$
\begin{aligned}
\int_{B_{R} \backslash B_{r}}|\nabla u|^{2} & =\int_{B_{R} \backslash B_{r}}|\nabla \varphi|^{2} \geq \int_{r}^{R} \int_{\partial B_{t}}\left|\frac{\partial \varphi}{\partial \tau}\right|^{2} d t \\
& \geq \int_{r}^{R}\left(\int_{\partial B_{t}} \frac{\partial \varphi}{\partial \tau}\right)^{2} \frac{d t}{2 \pi t}
\end{aligned}
$$

where the second relation follows by an application of Cauchy-Schwarz’s inequality (note the similarity with the proof of Lemma 3.12). We then recognize the degree $d$ and may write

$$
\int_{B_{R} \backslash B_{r}}|\nabla u|^{2} \geq \int_{r}^{R} \frac{4 \pi^{2} d^{2}}{2 \pi t} d t=2 \pi d^{2} \log \frac{R}{r},
$$

and there is equality if and only if $\frac{\partial \varphi}{\partial \tau}$ is constant on each circle $\partial B_{t}$, which amounts in the end to $u$ being of the form $e^{i\left(\theta+\theta_{0}\right)}$ in polar coordinates centered at the center of the annulus. The lower bound (8.3) is general and is the building block for the theory. It does show how a vortex of degree $d$ induces a logarithmic cost, as in (7.3).

In a Ginzburg-Landau configuration with vortices, we will not have $|u|=1$ everywhere, but we can expect that $|u| \approx 1$ except in small regions of scale $\varepsilon$ around the vortex cores. We can expect to be able to localize the "bad regions" where $|u|$ is far from 1, which must contain all the vortices, in balls of size $C \varepsilon$. We may then center around each such ball an annulus of inner radius $C \varepsilon$ and outer radius $R$ (the largest possible so that it does not intersect any other vortex), and then the estimate (8.3) yields on such an annulus a lower bound by $\pi d^{2} \log \frac{R}{C \varepsilon} \sim \pi d^{2} \log \frac{1}{\varepsilon}$ at leading order as $\varepsilon \rightarrow 0$. If we can build such annuli that are disjoint, then we may add the lower bounds obtained this way and obtain a global lower bound of the form

$$
\int|\nabla u|^{2} \geq \pi \sum_{i} d_{i}^{2}(|\log \varepsilon|+O(1)) \quad \text { as } \varepsilon \rightarrow 0
$$

where $d_{i}$ are the degrees of the vortices. Two questions remain: first to find an algorithm to build such disjoint annuli in some optimal way, and second to handle the fact that we do not really have $|u|=1$ outside of small balls, but rather $|u| \approx 1$, with a control via the energy term $\int_{\Omega} \frac{\left(1-|u|^{2}\right)^{2}}{2 \varepsilon^{2}}$. These questions are answered in a slightly different way by both the methods of Je and Sa ; we now give the main elements.

Construction of initial balls To initiate the ball construction, one does need some weak upper bound on the energy, of the form

$$
G_{\varepsilon}(u, A) \leq C \varepsilon^{\alpha-1}, \quad \alpha \in(0,1)
$$

which implies

$$
\int_{\Omega}|\nabla \rho|^{2}+\frac{\left(1-\rho^{2}\right)^{2}}{2 \varepsilon^{2}} \leq C \varepsilon^{\alpha-1}
$$

with $\rho=|u|$. This control implies, for $0<\delta<1$, a control of the total perimeter of the bad set $\{\rho \leq 1-\delta\}$ via the co-area formula (cf. \[EvGar\]), this is the argument used by Sandier: by Cauchy-Schwarz, we have

$$
\int_{\Omega}|\nabla \rho|\left(1-\rho^{2}\right) \leq C \varepsilon^{\alpha}
$$

and the left-hand side is equal to

$$
\int_{0}^{+\infty}\left(1-t^{2}\right) \mathcal{H}^{1}(\{|\rho(x)|=t\}) d t
$$

where $\mathcal{H}^{1}$ denotes the one-dimensional Hausdorff measure. The upper bound thus allows to find many level sets $\{\rho \leq 1-\delta\}$, with $\delta$ as small as a power of $\varepsilon$, whose perimeter is small. A compact set of small perimeter can then be covered by disjoint closed balls $B_{i}$ of radii $r_{i}$, with $\sum_{i} r_{i}$ controlled by that perimeter.

In Jerrard’s construction, the initial balls are obtained differently. The use of the co-area formula is replaced by the following lemma, based on elementary arguments:

**Lemma 8.1** (Lower bound on circles \[Je\], Lemma 2.3). Letting $\rho$ be a real-valued function defined over $B(x, r) \subset \mathbb{R}^{2}$ with $r \geq \frac{1}{2} \varepsilon$, if $m=\min _{\partial B(x, r)} \rho(x)$, we have

$$
\int_{\partial B(x, r)}|\nabla \rho|^{2}+\frac{\left(1-\rho^{2}\right)}{2 \varepsilon^{2}} \geq c_{0} \frac{(1-m)^{2}}{\varepsilon}
$$

for some universal constant $c_{0}>0$.

This is another way of quantifying the cost of $|u|$ being away from 1. Then Jerrard only covers, again by disjoint closed balls of radii $r_{i}$, the connected components of the set $\left\{\rho \leq \frac{1}{2}\right\}$ on the boundary of which $u$ has nonzero degree, and is able to do it in such a way that the radius $r_{i}$ of each ball $B_{i}$ is bounded above by $\varepsilon$ times the energy that the ball contains.

Ball construction method Consider a collection of (disjoint closed) initial balls $\mathcal{B}_{0}=\left\{B_{i}\right\}$ of radii $r_{i}$, and let us assume to fix ideas that $|u|=\rho=1$ outside of these balls. If we have disjoint annuli centered around these same balls, of inner radii $r_{i}$ and outer radii $R_{i}$, then we may add the lower bounds given by (8.3) to obtain

$$
\frac{1}{2} \int_{\Omega}|\nabla u|^{2} \geq \pi \sum_{i} d_{i}^{2} \log \frac{R_{i}}{r_{i}},
$$

where $d_{i}$ is the degree of $u$ on each annulus. We then see that these lower bounds combine nicely if all the ratios $\frac{R_{i}}{r_{i}}$ are equal, because then

$$
\log \frac{R_{i}}{r_{i}}=\log \frac{\sum_{i} R_{i}}{\sum_{i} r_{i}}=\log s
$$

where $s$ is the common ratio $R_{i} / r_{i}$, in other words the common conformal factor of the annuli. Let us underline that this is the point where the construction is purely two-dimensional: in higher dimensions the energy $\int|\nabla u|^{2}$ is not conformally invariant and the estimates on annuli would not involve logarithms and not combine well.

In order to apply this reasoning, the annuli need to all be disjoint. The idea of the ball construction method is to build such disjoint annuli by continuously growing jointly all the initial balls, keeping their centers fixed, and multiplying their radii by the same factor $s \geq 1$, until $s$ is large enough (typically of order $1 / \varepsilon)$. This way the previous reasoning applies, and at least for $s$ close enough to 1, the balls (hence the annuli) remain disjoint.

At some point during the growth process, two (or more) balls can become tangent to each other. The method then is to merge them into a ball that contains them both and has a radius equal to the sum of the radii of the merged ball. In other words, if $B_{1}=B\left(a_{1}, r_{1}\right)$ and $B_{2}=B\left(a_{2}, r_{2}\right)$ are tangent, we merge them into $B^{\prime}=B\left(\frac{a_{1} r_{1}+a_{2} r_{2}}{r_{1}+r_{2}}, r_{1}+r_{2}\right)$. (The resulting ball can then intersect other balls, in which case one proceeds to another merging, etc, until all the balls are disjoint). The merging process preserves the total sum of the radii, and as for the degrees we have

$$
\operatorname{deg}\left(u, \partial B^{\prime}\right)=\operatorname{deg}\left(u, \partial B_{1}\right)+\operatorname{deg}\left(u, \partial B_{2}\right) .
$$

Thus the only problem is that the $d_{i}^{2}$ do not add up nicely during merging. The price to pay is to give up on obtaining a lower bound with a $\sum_{i} d_{i}^{2}$ factor, but rather to keep a lower bound by the smaller factor $\sum_{i}\left|d_{i}\right|$ (here we use that the $d_{i}$ ’s are all integers). Such factors do add up nicely through merging since we have (8.5) during a merging, thus $|d|=\left|d_{1}+d_{2}\right| \leq\left|d_{1}\right|+\left|d_{2}\right|$.

The fact that we need to abandon the hope of lower bounds by $\sum_{i} d_{i}^{2}$ is completely natural, due to possible cancellations of singularities (or vortices) of $u$. If $u$ has a vortex of degree +1, and a nearby vortex of degree -1 at distance $r$, once the associated balls have been merged, the total degree is 0, and one does not expect any substantial energy to lie in the annuli surrounding the merged balls.

After mergings, the old collection is replaced by the new collection (with merged balls) which is still made of disjoint balls, and the growth process is resumed, until some next intersection and merging happens, etc. The construction can then be stopped at any value of the parameter $s$, depending on the desired final total radius of the balls, and the desired final lower bound.

Using this method and combining it with (8.3), one arrives at the following result, where for any ball $B, r(B)$ will denote its radius. Also if $\mathcal{B}$ is a collection of balls, $\lambda \mathcal{B}$ is the collection of balls with same centers, and radii multiplied by $\lambda$.

**Proposition 8.2** (Ball construction). Let $\mathcal{B}_{0}$ be a collection of disjoint closed balls in the plane. Assume $u: \Omega \backslash \cup_{B \in \mathcal{B}_{0}} \rightarrow \mathbb{S}^{1}$. For any $s \geq 1$ there exists a family of balls $\mathcal{B}(s)$ such that the following holds.

- -  $\mathcal{B}(1)=\mathcal{B}_{0}$.

- -  For any $s_{1} \leq s_{2}$ we have

  

$$
\cup_{B \in \mathcal{B}\left(s_{1}\right)} B \subset \cup_{B \in \mathcal{B}\left(s_{2}\right)} B .
$$

- -  There exists a finite set $T$ (the set of merging "times") such that if $\left[s_{1}, s_{2}\right] \subset$ $[1,+\infty) \backslash T$, we have $\mathcal{B}\left(s_{2}\right)=\frac{s_{2}}{s_{1}} \mathcal{B}\left(s_{1}\right)$.

- - 

  

$$
\sum_{B \in \mathcal{B}(s)} r(B)=s \sum_{B \in \mathcal{B}_{0}} r(B) .
$$

- -  For any $B \in \mathcal{B}(s)$ such that $B \subset \Omega$, denoting $d_{B}=\operatorname{deg}(u, \partial B)$ we have

  

$$
\frac{1}{2} \int_{B}|\nabla u|^{2} \geq \pi\left|d_{B}\right| \log s=\pi\left|d_{B}\right| \log \frac{\sum_{B \in \mathcal{B}(s)} r(B)}{\sum_{B \in \mathcal{B}_{0}} r(B)} .
$$

This is the building block estimate. As mentioned, one needs to control the initial total radius by some small factor; typically, one can expect it to be $n \varepsilon$ where $n$ is the number of initial balls. Then one may choose the parameter $s$ according to the needs, so that the final sum of the radii be not too large, but still large enough for the factor in the right-hand side to be at leading order $\pi|d| \log \frac{1}{n \varepsilon}$. For example, a good choice may be $\sum_{B \in \mathcal{B}(s)} r(B)=1 /|\log \varepsilon|$, which is a $o(1)$ quantity (guaranteeing small balls) but such that $\log \left(\sum_{B} r(B)\right)^{-1}=\log |\log \varepsilon|$ is negligible compared to $|\log \varepsilon|$.

Dealing with non unit-valued functions The main technical difficulty that remains is to handle the fact that $|u|$ is not really equal to 1 outside of small "initial balls." One then needs to use the fact that outside of the initial balls $u$ does not vanish and one may write

$$
\int|\nabla u|^{2}=\int \rho^{2}\left|\nabla\left(\frac{u}{\rho}\right)\right|^{2}+|\nabla \rho|^{2}+\frac{\left(1-\rho^{2}\right)^{2}}{2 \varepsilon^{2}},
$$

use a bound from below for $\rho$, and then bounds from below for unit vector fields to bound from below $\int\left|\nabla\left(\frac{u}{\rho}\right)\right|^{2}$.

In Sandier’s construction, this is handled by combining the result of Proposition 8.2 with a co-area argument as outlined above, but in a rather sophisticated manner since the argument has to be applied to all sub-level sets at once. For details, we refer to \[SS4, Chap. 4\].

In Jerrard’s construction, this is handled by combining (8.6) with the result of Lemma 8.1 and (8.3) to obtain

$$
\int_{\partial B_{r}}|\nabla u|^{2}+\frac{\left(1-|u|^{2}\right)^{2}}{2 \varepsilon^{2}} \geq m^{2} \frac{2 \pi d^{2}}{r}+c_{0} \frac{(1-m)^{2}}{\varepsilon},
$$

with $m=\min _{\partial B_{r}}|u|$. Optimizing over $m$ yields

$$
\frac{1}{2} \int_{\partial B_{r}}|\nabla u|^{2}+\frac{\left(1-|u|^{2}\right)^{2}}{2 \varepsilon^{2}} \geq \lambda_{\varepsilon}\left(\frac{r}{|d|}\right)
$$

with $\lambda_{\varepsilon}(s)$ that behaves like $\min \left(\frac{c}{\varepsilon}, \frac{\pi}{s}\right)$, and whose antiderivative $\Lambda_{\varepsilon}$ satisfies $\Lambda_{\varepsilon}(s) \geq$ $\pi \log \frac{s}{\varepsilon}-C$. The balls are grown and merged (in the same way as explained before) in such a way that it’s not the factor of sum of radii which is constant, but rather the parameter $s=r(B) /\left|d_{B}\right|$, to preserve $r \geq s|d|$. One checks that the estimate

$$
\frac{1}{2} \int_{B}|\nabla u|^{2}+\frac{\left(1-|u|^{2}\right)^{2}}{2 \varepsilon^{2}} \geq r(B) \frac{\Lambda_{\varepsilon}(s)}{s} \geq \pi|d|\left(\log \frac{s}{\varepsilon}-C\right)
$$

is true initially and is preserved through the growth and merging process, yielding the desired estimate at the end of the growth process. For more details, we refer to \[Je\].

In all cases, the presence of the gauge $A$ does not change substantially the situation, the method consists in controlling the error that it creates via the term $\int\left|\operatorname{curl} A-h_{\mathrm{ex}}\right|^{2}$.

### 8.1.2 A final statement

To give a more precise idea, let us now finish with the statements of a result on the complete Ginzburg-Landau functional. If one is interested in the Ginzburg-Landau functional without magnetic gauge, then it suffices to set $A \equiv 0$ in the following result.

It is borrowed from \[SS4, Theorem 4.1\]. A similar result (slightly stronger in some sense, slightly weaker in some other) and following Jerrard’s construction Je, can be found in \[SS5, Proposition 5.2\]. We let $F_{\varepsilon}$ denote the Ginzburg-Landau energy with $h_{\mathrm{ex}}$ set to 0.

**Theorem 8.1** (Ball construction lower bound). For any $\alpha \in(0,1)$, there exists $\varepsilon_{0}(\alpha)$ such that for any $\varepsilon<\varepsilon_{0}$, if ( $u, A$ ) is such that $\int_{\Omega}|\nabla| u| |^{2}+\frac{\left(1-|u|^{2}\right)^{2}}{2 \varepsilon^{2}} \leq \varepsilon^{\alpha-1}$, the following holds.

For any $1>r>\varepsilon^{\alpha / 2}$, there exists a finite collection of disjoint closed balls $\mathcal{B}=\left\{B_{i}\right\}$ such that

- -  $\sum_{B \in \mathcal{B}} r(B)=r$

- - 

  

$$
\left\{x \in \Omega|\operatorname{dist}(x, \partial \Omega)>\varepsilon, \| u(x)|-1 \mid \geq \varepsilon^{\alpha / 4}\right\} \subset \cup_{i} B_{i} .
$$

- -  Writing $d_{i}=\operatorname{deg}\left(u, \partial B_{i}\right)$ if $B_{i} \subset\{x \in \Omega \mid \operatorname{dist}(x, \partial \Omega)>\varepsilon\}, d_{i}=0$ otherwise, and $D=\sum_{i}\left|d_{i}\right|$, we have

  

$$
\frac{1}{2} \int_{\cup_{i} B_{i}}\left|\nabla_{A} u\right|^{2}+|\operatorname{curl} A|^{2}+\frac{\left(1-|u|^{2}\right)^{2}}{2 \varepsilon^{2}} \geq \pi D\left(\log \frac{r}{D \varepsilon}-C\right)
$$

  where $C$ is a universal constant.

- -  If in addition $F_{\varepsilon}(u, A) \leq \varepsilon^{\alpha-1}$ then

  

$$
D \leq C \frac{F_{\varepsilon}(u, A)}{\alpha|\log \varepsilon|} .
$$

In practice the last item already gives a rough lower bound on the energy $F_{\varepsilon}$ (without optimal constants) which can serve to provide a first control on $D$, which can then be inserted into the main result (8.7). Compared to the heuristic lower bound of $\pi \sum_{i} d_{i}^{2}|\log \varepsilon|$, this lower bound

- -  loses $d_{i}^{2}$ and replaces it by $\left|d_{i}\right|$ : as explained this is normal due to possible cancellations between vortices happening at small scales.

- -  introduces an error $-D \log D$ : this is also normal due to the possibility of many vortices accumulating near a point, or near the boundary (think of the case of $n$ vortices of degree 1 regularly placed at small distance from the the boundary of the domain).

- -  introduces an error $-C D$ where $C$ is an unknown constant. When one knows that the number of vortices is bounded, the analysis derived from \[BBH\] allows to identify the constant order term in the energy of a vortex. It is (at least in the case of degree $\pm 1$ vortices), a constant that they denote $\gamma$, and which depends on the explicit optimal profile of the modulus of $u$ for a radial vortex (identified in \[HH, Mi\]). One thus usually proceeds in two steps: first control the number of vortices via ball construction lower bounds which give the correct leading order energy, then if one can show that the number of vortices is locally bounded, recover this constant order term $\gamma$.

<!-- -->

- -  In order to accomplish this program, one may need (we needed) to localize the above lower bound over finite size balls in a (possible large) domain, and eliminate the $-D \log D$ error. We have seen that the energy carried by vortices is not only located at the vortex centers, it is spread over relatively large annuli surrounding them. In case of vortices accumulating near a point, the ball construction (because it stops at finite total radius) is missing some energy $\pi D^{2} \log \frac{R}{r}$ (as given by (8.3)) which is lying in even larger annular regions. Although $\log \frac{R}{r}$ is then of order 1, such an energy suffices to compensate $-D \log D$ thanks to the power 2 in $D^{2}$ which beats $-D \log D$ when $D$ gets large. The method to do this and combine it with the ball construction, itself properly localized, is quite technical in its details, and is the object of \[SS5\], to which we refer the interested reader.

### 8.2 The "Jacobian estimate"

Let us now turn to the "Jacobian estimate," which allows to give a rigorous meaning to (7.12), in terms of the result of a ball construction. Estimates of the same nature already appeared in \[BR1, Se1, SS2\], the estimate was optimized and its name popularized by the work of Jerrard and Soner JSo. Let us state it in the version presented in \[SS4, Chap. 6\]

The case without gauge $A$ is again contained in what follows by taking $A \equiv 0$.

**Theorem 8.2** (Jacobian estimate). Let $u: \Omega \rightarrow \mathbb{C}$ and $A: \Omega \rightarrow \mathbb{R}^{2}$ be $C^{1}$. Let $\mathcal{B}$ be a collection of disjoint closed balls with centers $a_{i}$ and radii $r_{i}$ such that

$$
\left\{x \in \Omega, \operatorname{dist}(x, \partial \Omega)>\varepsilon,||u|-1| \geq \frac{1}{2}\right\} \subset \cup_{B \in \mathcal{B}} B .
$$

Then, letting $d_{i}=\operatorname{deg}\left(u, \partial B\left(a_{i}, r_{i}\right)\right)$ if $B\left(a_{i}, r_{i}\right) \subset\{x \in \Omega \operatorname{dist}(x, \partial \Omega)>\varepsilon\}$ and 0 otherwise, defining $\mu(u, A)$ by (7.11), if $\varepsilon$ and $r$ are less than 1, we have for $C>0$ some universal constant

$$
\left\|\mu(u, A)-2 \pi \sum_{i} d_{i} \delta_{a_{i}}\right\|_{\left(C_{0}^{0,1}(\Omega)\right)^{*}} \leq C \max \left(\varepsilon, \sum_{i} r_{i}\right)\left(1+F_{\varepsilon}(u, A)\right) .
$$

Moreover $\|\mu(u, A)\|_{\left(C^{0}(\Omega)\right)^{*}} \leq C F_{\varepsilon}(u, A)$. The spaces $\left(C^{0}\right)^{*}$ and $\left(C^{0,1}\right)^{*}$ here are the space of bounded Radon measures and the dual of Lipschitz functions, respectively. For estimates in the dual of Hölder spaces, see the statement in \[SS4\]. Note that this result is naturally meant to work with a collection of disjoint balls obtained by a ball-construction. The total radius chosen to end the construction has to be taken small enough if one wants the estimate to be precise - this is of course in competition with the lower bound estimate which improves as the total radius gets larger. So we see why $\sum_{i} r_{i}$ has to be optimized according to the needs. Note that it’s the centers of the final balls in the construction (that may depend on the final total radius chosen $r$ ) which play the role of approximate vortex centers. More precise estimates can be obtained, but with points $a_{i}$ that do not correspond to centers of balls obtained in a ball construction, this was done in JSp.

The proof is easy enough that we can give its main argument.

> [!proof]- Proof
> We set $\mu=\mu(u, A)$. First, let us consider the function $\chi$ on $[0,+\infty]$ defined by $\chi(t)=2 t$ if $t \leq 1 / 2, \chi(t)=1$ if $t \in\left[\frac{1}{2}, \frac{3}{2}\right], \chi(t)=t$ if $t \geq 2$, and $\chi$ is continuous and piecewise affine. It satisfies
>
> $$
> \left|\chi(t)^{2}-t^{2}\right| \leq 3 t|1-t| .
> $$
>
> We may then set $\tilde{u}=\chi(|u|) \frac{u}{|u|}$. By assumption on the balls, we have $|\tilde{u}|=1$ outside of $\cup_{B \in \mathcal{B}} B$. We then define $\tilde{\mu}=\operatorname{curl}\left\langle i \tilde{u}, \nabla_{A} \tilde{u}\right\rangle+\operatorname{curl} A$ and check two facts :
>
> $$
> \begin{gathered}
> \|\mu-\tilde{\mu}\|_{C^{0,1}(\Omega)^{*}} \leq C \varepsilon F_{\varepsilon}(u, A), \\
> \tilde{\mu}=0 \quad \text { outside } \cup_{B \in \mathcal{B}} B .
> \end{gathered}
> $$
>
> For the first fact, it suffices to use an integration by parts: let $\zeta$ be a smooth test-function vanishing on $\partial \Omega$. By definition of $\tilde{u}$ we have
>
> $$
> \begin{aligned}
> & \left|\int_{\Omega} \zeta(\mu-\tilde{\mu})\right|=\left|\int_{\Omega} \nabla^{\perp} \zeta \cdot\left(\left\langle i u, \nabla_{A} u\right\rangle-\left\langle i \tilde{u}, \nabla_{A} \tilde{u}\right\rangle\right)\right| \\
> & \quad \leq\|\nabla \zeta\|_{L^{\infty}(\Omega)} \int_{\Omega} \frac{\|\left. u\right|^{2}-|\tilde{u}|^{2} \mid}{|u|}\left|\nabla_{A} u\right| \leq 3\|\nabla \zeta\|_{L^{\infty}(\Omega)} \int_{\Omega}\left|1-\left|u \|\left|\nabla_{A} u\right|\right.\right.
> \end{aligned}
> $$
>
> where we used the formal relation $\left\langle i u, \nabla_{A} u\right\rangle=\rho^{2}(\nabla \varphi-A)$ and $\left|\nabla_{A} u\right| \geq \rho|\nabla \varphi-A|$ together with (8.9). It then suffices to apply Cauchy-Schwarz to control the righthand side of (8.12) by $\varepsilon F_{\varepsilon}(u, A)$ and conclude (8.10). (8.11) is a consequence of the simple observation that wherever $|u|=1$, we have $\operatorname{curl}\left\langle i u, \nabla_{A} u\right\rangle+\operatorname{curl} A=$ $\operatorname{curl} \nabla \varphi=0$. We thus know that $\tilde{\mu}$ is supported in the (disjoint) balls only, and thus we may write, for any smooth test-function $\zeta$ vanishing on $\partial \Omega$,
>
> $$
> \begin{aligned}
> \int_{\Omega} \zeta \tilde{\mu}= & \sum_{i} \int_{B\left(a_{i}, r_{i}\right)} \zeta \tilde{\mu} \\
> & =\sum_{i} \zeta\left(a_{i}\right) \int_{B\left(a_{i}, r_{i}\right)} \operatorname{curl}\left(\left\langle i \tilde{u}, \nabla_{A} \tilde{u}\right\rangle+A\right)+\sum_{i} \int_{B\left(a_{i}, r_{i}\right)}\left(\zeta-\zeta\left(a_{i}\right)\right) \tilde{\mu} .
> \end{aligned}
> $$
>
> The first term of the right-hand side of this relation can be handled by Stokes’ theorem, and recalling that $|\tilde{u}|=1$ on the boundary of each ball and the definition of the degree, we find
>
> $$
> \sum_{i} \zeta\left(a_{i}\right) \int_{B\left(a_{i}, r_{i}\right)} \operatorname{curl}\left(\left\langle i \tilde{u}, \nabla_{A} \tilde{u}\right\rangle+A\right)=2 \pi \sum_{i} d_{i} \zeta\left(a_{i}\right)
> $$
>
> (for the balls that are $\varepsilon$-close to $\partial \Omega$ we need to replace $a_{i}$ by the nearest point on the boundary). The second term can be bounded above thanks to the Lipschitz continuity of $\zeta$ by
>
> $$
> \|\zeta\|_{C^{0,1}(\Omega)} \sum_{i} r_{i} \int_{B\left(a_{i}, r_{i}\right)}|\tilde{\mu}| .
> $$
>
> Noting that $\tilde{\mu}=2\left(\partial_{x} \tilde{u}-i A_{x} \tilde{u}\right) \times\left(\partial_{x} \tilde{u}-i A_{y} \tilde{u}\right)+\operatorname{curl} A$ (this is the same as using the formal relation $\left.\operatorname{curl}\langle i \tilde{u}, \nabla \tilde{u}\rangle=\operatorname{curl}\left(\tilde{\rho}^{2}(\nabla \varphi-A)\right)=\nabla^{\perp} \tilde{\rho}^{2} \cdot \nabla \varphi\right)$, we can bound $|\tilde{\mu}|$ by $\left|\nabla_{A} \tilde{u}\right|^{2}+|h|$, and in view of the definition of $\chi$ we are led to the control of the second term by $\|\zeta\|_{C^{0,1}(\Omega)}\left(\sum_{i} r_{i}+\varepsilon\right)\left(1+F_{\varepsilon}(u, A)\right)$ (a little discussion is again needed for the balls that are very close to the boundary). Combining this with (8.10) and (8.13), we obtain the result. $\square$



## 9 The leading order behavior for Ginzburg-Landau

In this chapter, thanks to the tools presented in the previous chapter, we carry out the same program as in Chapter 2 i.e. the program of obtaining a mean-field limit or leading order behavior of minimizers (or ground states) of the Ginzburg-Landau functional (without temperature). The content of this chapter is essentially that of \[SS2\] or \[SS4, Chap. 7\], but we will try here to highlight the analogy with the Coulomb gas.

### 9.1 The $\Gamma$-convergence result

In what follows, the space $H^{-1}(\Omega)$ denotes the dual of the Sobolev space $H_{0}^{1}(\Omega)$, and $\mathcal{M}(\Omega)$ denotes the space of bounded Radon measures over $\Omega$, i.e. $C^{0}(\Omega)^{*}$. For a measure $\mu$ in $\mathcal{M}(\Omega),|\mu|(\Omega)$ denotes its total variation.

We admit the fact (see e.g. SS4, Sec 7.3.1\] or \[GMS1, Lemma 3.2\]) that if $\mu \in H^{-1}(\Omega)$ then $U^{\mu}(x)=\int G_{\Omega}(x, y) d \mu(y)$, with $G_{\Omega}$ given by (7.16) makes sense and we have

$$
\int_{\Omega}\left|\nabla U_{\mu}\right|^{2}+\left|U_{\mu}\right|^{2}=\iint_{\Omega \times \Omega} G_{\Omega}(x, y) d \mu(x) d \mu(y) .
$$

**Theorem 9.1** ( $\Gamma$-convergence of the Ginzburg-Landau functional \[SS2\], \[SS4\], Chap. 7). Assume

$$
\lim _{\varepsilon \rightarrow 0} \frac{h_{\mathrm{ex}}}{|\log \varepsilon|}=\lambda>0 .
$$

Then, as $\varepsilon \rightarrow 0$, the functional $\frac{G_{\varepsilon}}{h_{\mathrm{ex}}} \Gamma$-converges as $\varepsilon \rightarrow 0$, for the sense of the convergence of $\frac{\mu\left(u_{\varepsilon}, A_{\varepsilon}\right)}{h_{\mathrm{ex}}}$ to $\mu$ in $\mathcal{M}(\Omega)$, to the functional

$$
E_{\lambda}(\mu)=\frac{1}{2 \lambda}|\mu|(\Omega)+\frac{1}{2} \int_{\Omega}\left|\nabla h_{\mu}\right|^{2}+\left|h_{\mu}-1\right|^{2}
$$

defined over $\mathcal{M}(\Omega) \cap H^{-1}(\Omega)$, where $h_{\mu}$ is the potential generated by $\mu$ as follows :

$$
\begin{cases}-\Delta h_{\mu}+h_{\mu}=\mu & \text { in } \Omega \\ h_{\mu}=1 & \text { on } \partial \Omega .\end{cases}
$$

**Remark 9.1**. 1. Note that here we use a sense of convergence of $(u, A)$ that is the convergence of a nonlinear function of $(u, A)$, as in Remark 2.5 in Chapter 2. This is otherwise the counterpart of Proposition 2.8 for Ginzburg-Landau.

- 2.  We could obtain convergence in a stronger sense for $\mu\left(u_{\varepsilon}, A_{\varepsilon}\right) / h_{\mathrm{ex}}$, we refer to \[SS4, Chap. 7\].

- 3.  We can in fact obtain the same result when $\lambda=\infty$, provided $h_{\mathrm{ex}} \ll \frac{1}{\varepsilon^{2}}$ as $\varepsilon \rightarrow 0$. This is done in SS4, Chap. 8\].

### 9.2 The proof of $\Gamma$-convergence

As in every proof of $\Gamma$-convergence, we need to prove a lower bound and an upper bound through the construction of a recovery sequence.

### 9.2.1 Lower bound

We in fact prove the stronger result of $\Gamma$-liminf + compactness (cf. Remark 2.2 in Chapter 2) i.e. that if $\frac{1}{h_{\mathrm{ex}}{ }^{2}} G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right)$ is bounded, then $\mu\left(u_{\varepsilon}, A_{\varepsilon}\right) / h_{\mathrm{ex}}$ has a convergent subsequence and the $\Gamma$-liminf relation holds. The lower bound relies on the estimates given by the ball construction method, and some lower semicontinuity arguments. Compared to the situation of the Coulomb gas, we do not have to worry about removing the diagonal terms, these are naturally smoothed out (at the scale $\varepsilon$ ) in the Ginzburg-Landau functional, but in turn we have to estimate these terms, corresponding to the self-interaction - or cost - of each vortex, and we do so via the ball construction method. Also we do not have an energy in the form of a sum of pairwise interactions but rather in integral form, as an integral of the potential generated by the charges, equivalent to (3.8). Note also that the fact that the vortex degrees do not have fixed sign would create difficulties in using the same method as in the proof of Proposition 2.8.

Let us start from an arbitrary family of configurations $\left(u_{\varepsilon}, A_{\varepsilon}\right)$, assuming $\frac{G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right)}{h_{\mathrm{ex}}{ }^{2}} \leq C$ for some $C$ independent of $\varepsilon$. Since we assume $h_{\mathrm{ex}} \sim \lambda|\log \varepsilon|$ with $\lambda>0$, this also implies that $h_{\mathrm{ex}} \leq C|\log \varepsilon|$ and thus $G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right) \leq C|\log \varepsilon|^{2}$. We may then apply Theorem 8.1 with $\alpha=\frac{1}{2}$ and final radius $r=|\log \varepsilon|^{-10}$. It yields a collection of balls $\left\{B_{i}\right\}$ covering $\Omega_{\varepsilon}:=\{x \in \Omega, \operatorname{dist}(x, \partial \Omega)>\varepsilon\}$, outside of which we have $\left|\left|u_{\varepsilon}\right|-1\right| \leq \varepsilon^{1 / 4}$, with ${ }^{1} C F_{\varepsilon}(u, A) \geq D|\log \varepsilon|$, and

$$
\int_{\cup_{i} B_{i}}\left|\nabla_{A_{\varepsilon}} u_{\varepsilon}\right|^{2}+\left|h_{\varepsilon}\right|^{2}+\frac{\left(1-\left|u_{\varepsilon}\right|^{2}\right)^{2}}{2 \varepsilon^{2}} \geq \pi \sum_{i}\left|d_{i}\right|\left(\log \frac{1}{\sum_{i}\left|d_{i}\right| \varepsilon}-C \log |\log \varepsilon|\right) .
$$

One immediately checks that the bound $D|\log \varepsilon| \leq C F_{\varepsilon}(u, A)$, the bounds on $G_{\varepsilon}$ and on $h_{\mathrm{ex}}$ yield $D \leq C|\log \varepsilon|$ for some constant $C$ (depending only on $\lambda$ ). Plugging this into (9.5), we get

$$
\int_{\cup_{i} B_{i}}\left|\nabla_{A_{\varepsilon}} u_{\varepsilon}\right|^{2}+\left|h_{\varepsilon}-h_{\mathrm{ex}}\right|^{2}+\frac{\left(1-\left|u_{\varepsilon}\right|^{2}\right)^{2}}{2 \varepsilon^{2}} \geq \pi \sum_{i}\left|d_{i}\right|(|\log \varepsilon|-C \log |\log \varepsilon|) .
$$

> [!note]- Source note
> ${ }^{1}$ recall that $F_{\varepsilon}$ is the Ginzburg-Landau functional $G_{\varepsilon}$ with $h_{\mathrm{ex}}$ set to 0

It also implies that, defining $\nu_{\varepsilon}=2 \pi \sum_{i} d_{i} \delta_{a_{i}}$ (the discrete approximate Jacobian), we have that $\frac{\nu_{\varepsilon}}{h_{\mathrm{ex}}}$ is bounded in the sense of measures (since (9.2) holds). Thus, up to extraction, we can assume that $\frac{\nu_{\varepsilon}}{h_{\mathrm{ex}}} \rightarrow \mu$ for some bounded Radon measure $\mu \in \mathcal{M}(\Omega)$, and we have

$$
\liminf _{\varepsilon \rightarrow 0} \frac{2 \pi \sum_{i}\left|d_{i}\right|}{h_{\mathrm{ex}}} \geq|\mu|(\Omega) .
$$

In addition, with the Jacobian estimate Theorem 8.2, by choice of the final radius $r=|\log \varepsilon|^{-10}$, we find that $\frac{1}{h_{\mathrm{ex}}}\left(\mu\left(u_{\varepsilon}, A_{\varepsilon}\right)-\nu_{\varepsilon}\right) \rightarrow 0$ in $\left(C^{0,1}(\Omega)\right)^{*}$ and thus we also have

$$
\frac{\mu\left(u_{\varepsilon}, A_{\varepsilon}\right)}{h_{\mathrm{ex}}} \rightarrow \mu \text { in }\left(C^{0,1}(\Omega)\right)^{*} \text {. }
$$

Next, since we are looking for a lower bound for $G_{\varepsilon}(u, A)$ we can assume without loss of generality that $G_{\varepsilon}(u, \cdot)$ has been minimized with respect to $A$, which ensures, as explained in Chapter 7, that the second Ginzburg-Landau equation (7.13) is satisfied, hence also the London equation (7.14). Dividing (7.14) by $h_{\mathrm{ex}}$ and using (9.8), we find that $\frac{h_{\varepsilon}}{h_{\mathrm{ex}}}$ (where $h_{\varepsilon}=\operatorname{curl} A_{\varepsilon}$ ) converges (say in the sense of distributions) to some $h_{\mu}$ which is related to $\mu$ via (9.4).

We recall that (7.13) implies that $\left|u_{\varepsilon}\right|^{2}\left|\nabla_{A_{\varepsilon}} u_{\varepsilon}\right|^{2} \geq\left|\nabla h_{\varepsilon}\right|^{2}$. Since $\left|u_{\varepsilon}\right|=1$ outside of the balls modulo an error $\varepsilon^{1 / 4}$, we may bound from below $\int_{\Omega \backslash \cup_{i} B_{i}}\left|\nabla_{A_{\varepsilon}} u_{\varepsilon}\right|^{2}$ by $\int_{\Omega \backslash \cup_{i} B_{i}}\left|\nabla h_{\varepsilon}\right|^{2}+o(1)$, and thus with (9.6) we are led to

$$
G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right) \geq \pi \sum_{i}\left|d_{i}\right|(|\log \varepsilon|-C \log |\log \varepsilon|)+\int_{\Omega \backslash \cup_{i} B_{i}}\left|\nabla h_{\varepsilon}\right|^{2}+\left|h_{\varepsilon}-h_{\mathrm{ex}}\right|^{2} .
$$

The last step is to divide by $h_{\mathrm{ex}}{ }^{2}$ and pass to the liminf. For the second term, we observe that since $\sum_{i} r_{i} \rightarrow 0$ as $\varepsilon$, we may extract a sequence $\left\{\varepsilon_{n}\right\}_{n}$ such that $\mathcal{A}_{N}:=\cup_{n \geq N}\left(\cup_{i} B_{i}\right)$ satisfies $\left|\mathcal{A}_{N}\right| \rightarrow 0$ as $N \rightarrow \infty$. In other words, there exists an arbitrarily small set which contains all the balls for all $\varepsilon$ ’s along the subsequence. We may then write

$$
\begin{aligned}
C \geq \liminf _{n \rightarrow \infty} \frac{G_{\varepsilon_{n}}\left(u_{\varepsilon_{n}}, A_{\varepsilon_{n}}\right)}{h_{\mathrm{ex}} 2} \geq \liminf _{\varepsilon \rightarrow 0} & \frac{|\log \varepsilon|}{h_{\mathrm{ex}}} \liminf _{\varepsilon \rightarrow 0} \frac{\pi \sum_{i}\left|d_{i}\right|}{h_{\mathrm{ex}}} \\
& +\frac{1}{2} \liminf _{n \rightarrow \infty} \int_{\Omega \backslash \mathcal{A}_{N}}\left|\nabla \frac{h_{\varepsilon}}{h_{\mathrm{ex}}}\right|^{2}+\left|\frac{h_{\varepsilon}}{h_{\mathrm{ex}}}-1\right|^{2} .
\end{aligned}
$$

Using (9.2), (9.7), the weak convergence of $h_{\varepsilon} / h_{\mathrm{ex}}$ to $h_{\mu}$, and weak lower semicontinuity (up to a further extraction), we deduce that for every $N$,

$$
\liminf _{n \rightarrow \infty} \frac{G_{\varepsilon_{n}}\left(u_{\varepsilon_{n}}, A_{\varepsilon_{n}}\right)}{h_{\mathrm{ex}}{ }^{2}} \geq \frac{1}{2 \lambda}|\mu|(\Omega)+\frac{1}{2} \int_{\Omega \backslash \mathcal{A}_{N}}\left|\nabla h_{\mu}\right|^{2}+\left|h_{\mu}-1\right|^{2} .
$$

Letting then $N \rightarrow \infty$, since $\left|\mathcal{A}_{N}\right| \rightarrow 0$ we deduce that $h_{\mu} \in L^{2}(\Omega)$ and the lower bound $\liminf _{\varepsilon \rightarrow 0} \frac{G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right)}{h_{\mathrm{e} \mathrm{x}^{2}}} \geq E_{\lambda}(\mu)$ holds along that subsequence. This proves the $\Gamma$-liminf relation (together with the compactness).

### 9.2.2 Upper bound

We prove the $\Gamma$-limsup inequality via the construction of a recovery sequence when $\mu$ is a nonnegative measure (the general case is not much different, see \[SS4, Chap. 7\] for details). We first split $G_{\Omega}(x, y)$ (defined by (7.16)) as $G_{\Omega}(x, y)=$ $\frac{1}{2 \pi}\left(-\log |x-y|+S_{\Omega}(x, y)\right)$ with $S_{\Omega} \in C^{1}(\Omega \times \Omega)$. Step 1. Determining the vortex locations Since $\mu$ is a positive measure of finite mass in $\Omega$, we may apply the $\Gamma$-limsup part of Proposition 2.8 to the probability measure $\frac{\mu}{|\mu|(\Omega)}$, with potential $V=0$ and with

$$
n=\left[\frac{1}{2 \pi} h_{\mathrm{ex}}|\mu|(\Omega)\right],
$$

with \[•\] the integer part. This yields the existence of points $a_{i}$ (depending on $n$ hence on $\varepsilon$ ), such that

$$
\nu_{\varepsilon}:=\frac{\sum_{i} \delta_{a_{i}}}{\left[\frac{1}{2 \pi} h_{\mathrm{ex}}|\mu|(\Omega)\right]} \rightarrow \frac{\mu}{|\mu|(\Omega)}
$$

and

$$
\limsup _{n \rightarrow \infty} \iint_{\mathbb{R}^{2} \backslash \triangle}-\log |x-y| d \nu_{\varepsilon}(x) d \nu_{\varepsilon}(y) \leq \frac{1}{|\mu|(\Omega)^{2}} \iint-\log |x-y| d \mu(x) d \mu(y)
$$

Moreover, examining the proof in Proposition 2.8, we see that the points $a_{i}$ are separated by a distance $C n^{-1 / 2} \geq c h_{\mathrm{ex}}{ }^{-1 / 2} \gg \varepsilon$, we may also check that the points can be assumed to all lie in $\Omega$, and that the same results hold when replacing $\nu_{\varepsilon}$ by $\frac{\frac{1}{2 \pi} \sum_{i} \mu_{i}}{\left.\frac{1}{2 \pi} h_{\mathrm{ex}}|\mu|(\Omega)\right]}$ where $\mu_{i}$ is the uniform measure of mass $2 \pi$ supported in $\partial B\left(a_{i}, \varepsilon\right)$ (note the $\mu_{i}$ ’s have disjoint support by the previous observation). In other words, we have

$$
\frac{\mu_{\varepsilon}}{h_{\mathrm{ex}}}:=\frac{\sum_{i} \mu_{i}}{h_{\mathrm{ex}}} \rightarrow \mu
$$

in the weak sense of measures, and

$$
\limsup _{\varepsilon \rightarrow 0} \sum_{i \neq j} \frac{1}{h_{\mathrm{ex}}{ }^{2}} \iint-\log |x-y| d \mu_{i}(x) d \mu_{j}(y) \leq \iint-\log |x-y| d \mu(x) d \mu(y)
$$

Since (9.12) holds, by weak convergence and regularity of $S_{\Omega}$ we also have

$$
\limsup _{\varepsilon \rightarrow 0} \frac{1}{h_{\mathrm{ex}}{ }^{2}} \iint S_{\Omega}(x, y) d \mu_{\varepsilon}(x) d \mu_{\varepsilon}(y) \leq \iint S_{\Omega}(x, y) d \mu(x) d \mu(y) .
$$

We can also easily estimate the contributions of diagonal terms, by definition of $\mu_{i}$ :

$$
\begin{aligned}
\sum_{i=1}^{n} \iint-\log |x-y| d \mu_{i}(x) d \mu_{i}(y)=-n \int_{[0,2 \pi]^{2}} \log \mid \varepsilon e^{i \theta} & -\varepsilon e^{i \phi} \mid d \theta d \phi \\
& =4 \pi^{2} n|\log \varepsilon|+C
\end{aligned}
$$

Combining (9.2), (9.9), (9.13)-(9.15) and the splitting of $G_{\Omega}$ we obtain

$$
\begin{aligned}
\frac{1}{h_{\mathrm{ex}}{ }^{2}} \iint_{\Omega \times \Omega} G_{\Omega}(x, y) d \mu_{\varepsilon} & (x) d \mu_{\varepsilon}(y) \\
& \leq \iint_{\Omega \times \Omega} G_{\Omega}(x, y) d \mu(x) d \mu(y)+\frac{|\mu|(\Omega)}{\lambda}+o(1) .
\end{aligned}
$$

Step 2. Constructing the configuration. In this step we sort of reverse-engineer the configuration $\left(u_{\varepsilon}, A_{\varepsilon}\right)$ from the vortices we have constructed. First we let $h_{\varepsilon}$ be the solution of

$$
\begin{cases}-\Delta h_{\varepsilon}+h_{\varepsilon}=\mu_{\varepsilon} & \text { in } \Omega \\ h_{\varepsilon}=h_{\mathrm{ex}} & \text { on } \partial \Omega .\end{cases}
$$

Then, we let $A_{\varepsilon}$ be any vector field such that $\operatorname{curl} A_{\varepsilon}=h_{\varepsilon}$ in $\Omega$ and define $u_{\varepsilon}=$ $\rho_{\varepsilon} e^{i \varphi_{\varepsilon}}$ as follows. We let

$$
\rho_{\varepsilon}(x)= \begin{cases}0 & \text { in } \cup_{i=1}^{n} B\left(a_{i}, \varepsilon\right) \\ \frac{\left|x-a_{i}\right|}{\varepsilon}-1 & \text { in } B\left(a_{i}, 2 \varepsilon\right) \backslash B\left(a_{i}, \varepsilon\right) \\ 1 & \text { otherwise. }\end{cases}
$$

For any $x \in \Omega \backslash \cup_{i=1}^{n} B\left(a_{i}, \varepsilon\right)$, we let

$$
\varphi_{\varepsilon}(x)=\oint_{\left(x_{0}, x\right)}\left(A_{\varepsilon}-\nabla^{\perp} h_{\varepsilon}\right) \cdot \tau d \ell
$$

where $x_{0}$ is any reference point in $\Omega \backslash \cup_{i} B\left(a_{i}, \varepsilon\right)$, and $\left(x_{0}, x\right)$ is any curve joining $x_{0}$ to $x$ in $\Omega \backslash \cup_{i} B\left(a_{i}, \varepsilon\right)$. From (9.17) we see that this definition does not depend modulo $2 \pi$ on the curve chosen to join $x_{0}$ to $x$, thus $e^{i \varphi}$ is well-defined in $\left(\cup_{i} B\left(a_{i}, \varepsilon\right)\right)^{c}$. Indeed, if $\gamma=\partial U$ is a closed curve in $\left(\cup_{i} B\left(a_{i}, \varepsilon\right)\right)^{c}$, using Stokes’ theorem and curl $A_{\varepsilon}=h_{\varepsilon}$, we find

$$
\oint_{\gamma}\left(A_{\varepsilon}-\nabla^{\perp} h_{\varepsilon}\right) \cdot \tau d \ell=\int_{U}\left(-\Delta h_{\varepsilon}+h_{\varepsilon}\right)=\int_{U} \sum_{i} \mu_{i} \in 2 \pi \mathbb{N} .
$$

The (multi-valued) function $\varphi_{\varepsilon}$ satisfies

$$
-\nabla^{\perp} h_{\varepsilon}=\nabla \varphi_{\varepsilon}-A_{\varepsilon} \quad \text { in } \Omega \backslash \cup_{i} B\left(a_{i}, \varepsilon\right) .
$$

Finally, we may define $u_{\varepsilon}=\rho_{\varepsilon} e^{i \varphi_{\varepsilon}}$ and we notice that the fact that $\varphi_{\varepsilon}$ is not defined on $\cup_{i} B\left(a_{i}, \varepsilon\right)$ is not important since $\rho_{\varepsilon}$ is zero there.

Step 3. Computing the energy of the test-configuration. To finish it suffices to evaluate $G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right)$. First we notice that by construction

$$
\int_{\Omega}|\nabla| u_{\varepsilon}| |^{2}+\frac{\left(1-\left|u_{\varepsilon}\right|^{2}\right)^{2}}{2 \varepsilon^{2}} \leq C n \leq o\left(h_{\mathrm{ex}}^{2}\right)
$$

by (9.9). Using that $\left|\nabla_{A_{\varepsilon}} u_{\varepsilon}\right|^{2}=|\nabla| u_{\varepsilon}| |^{2}+\left|u_{\varepsilon}\right|^{2}\left|\nabla \varphi_{\varepsilon}-A_{\varepsilon}\right|^{2}$ and that $\left|u_{\varepsilon}\right|=0$ in $\cup_{i} B\left(a_{i}, \varepsilon\right)$ and $\left|u_{\varepsilon}\right| \leq 1$ everywhere and (9.19), we deduce that

$$
\int_{\Omega}\left|\nabla_{A_{\varepsilon}} u_{\varepsilon}\right|^{2}+\frac{\left(1-\left|u_{\varepsilon}\right|^{2}\right)^{2}}{2 \varepsilon^{2}} \leq \int_{\left(\cup_{i} B\left(a_{i}, \varepsilon\right)\right)^{c}}\left|\nabla \varphi_{\varepsilon}-A_{\varepsilon}\right|^{2}+O(n) \leq \int_{\Omega}\left|\nabla h_{\varepsilon}\right|^{2}+o\left(h_{\mathrm{ex}}^{2}\right) .
$$

It follows that for this configuration we have the inequality corresponding to (1.2) i.e.

$$
G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right) \leq \frac{1}{2} \int_{\Omega}\left|\nabla h_{\varepsilon}\right|^{2}+\left|h_{\varepsilon}-h_{\mathrm{ex}}\right|^{2}+o\left(h_{\mathrm{ex}}^{2}\right) .
$$

In view of (9.17), we have $h_{\varepsilon}(x)=h_{\mathrm{ex}}+\int_{\Omega} G_{\Omega}(x, y)\left(\mu_{\varepsilon}(y)-h_{\mathrm{ex}}\right) d y$ and using (9.1), we have that

$$
\int_{\Omega}\left|\nabla h_{\varepsilon}\right|^{2}+\left|h_{\varepsilon}-h_{\mathrm{ex}}\right|^{2}=\iint_{\Omega \times \Omega} G_{\Omega}(x, y) d\left(\mu_{\varepsilon}(x)-h_{\mathrm{ex}}\right)(x) d\left(\mu_{\varepsilon}(y)-h_{\mathrm{ex}}\right)(y),
$$

as in (1.4). Evaluating this integral is now a direct consequence of (9.16) and (9.12) and leads us to

$$
\begin{array}{r}
\limsup _{\varepsilon \rightarrow 0} \frac{G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right)}{h_{\mathrm{ex}}{ }^{2}} \leq \frac{1}{2} \iint_{\Omega \times \Omega} G_{\Omega}(x, y) d(\mu-1)(x) d(\mu(y)-1)(y)+\frac{1}{2 \lambda}|\mu|(\Omega) \\
=\frac{1}{2} \int_{\Omega}\left|\nabla h_{\mu}\right|^{2}+\left|h_{\mu}-1\right|^{2}+\frac{1}{2 \lambda}|\mu|(\Omega)=E_{\lambda}(\mu) .
\end{array}
$$

Indeed, there is no problem in passing to the limit in terms of the form

$$
\iint_{\Omega \times \Omega} G_{\Omega}(x, y) d x d \frac{\mu_{\varepsilon}}{h_{\mathrm{ex}}}(y)
$$

since one may check that the function $\int_{\Omega} G_{\Omega}(x, y) d x$ is a continuous function of $y$. This concludes the proof of the $\Gamma$-limsup, provided we check that we do have $\frac{\mu\left(u_{\varepsilon}, A_{\varepsilon}\right)}{h_{\mathrm{ex}}} \rightharpoonup \mu$. But this can be checked from $\mu\left(u_{\varepsilon}, A_{\varepsilon}\right)=\operatorname{curl}\left(\left|u_{\varepsilon}\right|^{2}\left(\nabla \varphi_{\varepsilon}-A_{\varepsilon}\right)\right)+$ $h_{\varepsilon}=\operatorname{curl}\left(\left|u_{\varepsilon}\right|^{2} \nabla^{\perp} h_{\varepsilon}\right)+h_{\varepsilon}$, (9.17), (9.18) and (9.12).

### 9.3 Minimization of the mean-field limit and connection to the obstacle problem

Once the $\Gamma$-convergence result is obtained, it immediately implies the leading-order behavior from Proposition 2.6 and Remark 2.7: we have

**Corollary 9.2** (Limit of Ginzburg-Landau minimizers). Assume (9.2). Let $\left(u_{\varepsilon}, A_{\varepsilon}\right)$ minimize $G_{\varepsilon}$, then as $\varepsilon \rightarrow 0$ we have

$$
\frac{\mu\left(u_{\varepsilon}, A_{\varepsilon}\right)}{h_{\mathrm{ex}}} \rightharpoonup \mu_{\lambda}
$$

where $\mu_{\lambda}$ is the unique minimizer of $E_{\lambda}$.

The fact that $E_{\lambda}$ has a unique minimizer is a consequence of its obvious convexity in $\mu$. This result is indeed a mean-field limit, since it describes the limit of the (suitably normalized) vorticity for which (7.12) holds. Since $h_{\mathrm{ex}} \rightarrow+\infty$ as $\varepsilon \rightarrow 0$, the number of vortices is expected to blow-up like $h_{\mathrm{ex}}$ too, and they arrange themselves according to the distribution $\mu_{\lambda}$, which plays the role of the equilibrium measure $\mu_{0}$ for the Coulomb gas in the Ginzburg-Landau context, cf. Figure 9.1

The limiting energy $E_{\lambda}(\mu)$ is of similar nature as the mean-field limit Hamiltonian $I$ in Chapter 2. This is more readily visible if one rewrites $E_{\lambda}$ as

$$
E_{\lambda}(\mu)=\frac{1}{2 \lambda}|\mu|(\Omega)+\iint_{\Omega \times \Omega} G_{\Omega}(x, y) d(\mu-1)(x) d(\mu-1)(y) .
$$

Compared to $I$ in (2.7), the confining potential is replaced by the fact of working in a bounded domain with a Green-Dirichlet function, and the constraint that $\mu$ be a probability is replaced by the penalization term in $|\mu|(\Omega)$, which behaves like a Lagrange multiplier term.

We may now identify the minimizer of $E_{\lambda}$ with the solution of an obstacle problem, just like for the minimization of $I$. The correspondence here is in some sense even easier due to the fact that we are in a bounded domain.

**Proposition 9.3** (Identification of the optimal density). The minimizer $\mu_{\lambda}$ of $E_{\lambda}$ is uniquely characterized by the fact that the associated potential $h_{\mu_{\lambda}}$ given by (9.4) is the solution of the following obstacle problem :

$$
\min _{\substack{h \geq 1-\frac{1}{2 \lambda} \\ h-1 \in H_{0}^{1}(\Omega)}} \int_{\Omega}|\nabla h|^{2}+h^{2} .
$$

The function $h_{\mu_{\lambda}}$ is in turn characterized by the variational inequality $\forall v \geq 1-\frac{1}{2 \lambda}, v-1 \in H_{0}^{1}(\Omega)$, we have $\int_{\Omega} \nabla h_{\mu_{\lambda}} \cdot \nabla\left(v-h_{\mu_{\lambda}}\right)+h_{\mu_{\lambda}}\left(v-h_{\mu_{\lambda}}\right) \geq 0$ or by the relations

$$
\begin{cases}h_{\mu_{\lambda}} \geq 1-\frac{1}{2 \lambda} & \text { in } \Omega \\ h_{\mu_{\lambda}}=1-\frac{1}{2 \lambda} & \text { q.e. in the support of } \mu_{\lambda} \\ h_{\mu_{\lambda}}=1 & \text { on } \partial \Omega .\end{cases}
$$

The constant function $1-\frac{1}{2 \lambda}$ thus plays the role of the obstacle. We will write

$$
\omega_{\lambda}:=\left\{h_{\mu_{\lambda}}=1-\frac{1}{2 \lambda}\right\}
$$

for the coincidence set. From the above characterizations we deduce that $\mu_{\lambda}$ is a nonnegative measure, and that

$$
\mu_{\lambda}=-\Delta h_{\mu_{\lambda}}+h_{\mu_{\lambda}}=\left(1-\frac{1}{2 \lambda}\right) \mathbf{1}_{\omega_{\lambda}} .
$$

Thus, in this Ginzburg-Landau context, the optimal measure always has a density, and that density is always constant on its support, cf. Fig. 9.1.

![Figure 1](<https://cdn.mathpix.com/cropped/2dc3ac62-ec3d-49f7-8ef7-ddd579cb3e1e-133.jpg?height=323&width=635&top_left_y=649&top_left_x=634>)

Figure 9.1. The optimal measure for Ginzburg-Landau

> [!proof]- Proof of the proposition
> To give an alternate proof to that of Chapter 2, we may obtain this by convex duality. It suffices to observe that the minimization of $E_{\lambda}$ viewed as the following function of $h_{\mu}-1$ :
>
> $$
> \frac{1}{2 \lambda} \int_{\Omega}|-\Delta h+h+1|+\frac{1}{2} \int_{\Omega}|\nabla h|^{2}+h^{2}
> $$
>
> is dual in the sense of convex duality to the minimization problem
>
> $$
> \min _{\substack{|h| \leq \frac{1}{2 \lambda} \\ h \in H_{0}^{1}(\Omega)}} \frac{1}{2} \int_{\Omega}|\nabla h|^{2}+h^{2}+2 h
> $$
>
> in the sense that they have the same minimizer (and minimum). For a proof of this fact, cf. SS4, Chap. 7\]. One can then check that by the maximum principle the solution $h$ satisfies $h \leq 0$, so the upper constraint $h \leq \frac{1}{2 \lambda}$ is not active, and thus $h+1$ solves (9.21). The alternate way is to start from (9.20) and make variations on $\mu$ as in the proof of Theorem 2.1. This leads to the equations (9.22), and one can then check that they uniquely characterize the solution to (9.21).
>
> The regularity theory is exactly as in Proposition 2.22: since the obstacle is constant hence smooth, $h_{\mu_{\lambda}}$ is $C^{1,1}$ by Frehse’s regularity theorem, and we can deduce that (9.24) holds. $\square$



The solution of (9.21) when the constraint of being above the obstacle is omitted, is obviously the function $h_{0}$ solution to (7.18). It then follows that $h_{0}$ is also the solution of the problem (9.21), if and only if $h_{0}$ lies above the obstacle i.e. $h_{0} \geq 1-\frac{1}{2 \lambda}$, equivalent to $\lambda \geq 1 /\left(2 \min \left(h_{0}-1\right)\right)$. Whether this condition is satisfied depends on the value of $\lambda$, which we recall is $\lim _{\varepsilon \rightarrow 0} \frac{h_{\mathrm{ex}}}{|\log \varepsilon|}$, i.e. encodes the intensity of the applied magnetic field.

We deduce the following result on the description of $\mu_{\lambda}$ as the external magnetic field is increased.

**Proposition 9.4**. • $\omega_{\lambda}$ is increasing with respect to $\lambda$ and $\cup_{\lambda>0} \omega_{\lambda}=\Omega$.

- -  For $\lambda \leq \lambda_{\Omega}:=\frac{1}{2 \max \left|h_{0}-1\right|}$ we have $\omega_{\lambda}=\varnothing, \mu_{\lambda}=0$ and $h_{\mu_{\lambda}}=h_{0}$.

- -  For $\lambda>\lambda_{\Omega}:=\frac{1}{2 \max \left|h_{0}-1\right|}$ we have $\mu_{\lambda} \neq 0$, and (9.24) holds.

This way we recover in a weaker sense the value of the first critical field for which vorticity first appears:

$$
H_{c_{1}} \sim \lambda_{\Omega}|\log \varepsilon|
$$

i.e. we give a first rigorous justification of (7.20). We can also deduce from the proposition that the onset of $\omega_{\lambda}$ is located near the point(s) of minimum of $h_{0}$, i.e. that the vorticity first appears there, as formally derived in Chapter 7.

### 9.4 The intermediate regime near $H_{c_{1}}$

Understanding what happens more precisely near $H_{c_{1}}$ (exact number and locations of the vortices as $h_{\mathrm{ex}} \sim H_{c_{1}}$ ) requires a finer analysis than this leading order one: one needs to make more precise expansions around $h_{\mathrm{ex}} h_{0}$ as in Section 7.4.2. This is done in \[SS4, Chap. 9, Chap. 12\]. It is found that the vortices appear one by one near the point(s) of minimum of $h_{0}$ in $\Omega$, with new vortices appearing each time $h_{\mathrm{ex}}$ is incremented by an order $\log |\log \varepsilon|$, as long as $h_{\mathrm{ex}} \sim \frac{|\log \varepsilon|}{2 \max \left|h_{0}-1\right|}$ i.e. $\lambda=1 /\left(2 \max \left|h_{0}-1\right|\right)$. The locations of the vortices tend to minimize exactly a Coulomb gas type of interaction: if their number $n$ remains bounded as $\varepsilon \rightarrow 0$, their location (suitably blown-up near the point(s) of minimum of $h_{0}$ ) minimize

$$
-\sum_{i \neq j \in[1, n]} \log \left|x_{i}-x_{j}\right|+n \sum_{i=1}^{n} Q\left(x_{i}\right)
$$

while if their number becomes unbounded, their density (again after suitable scaling) tends to minimize among probability measures

$$
I(\mu)=\iint-\log |x-y| d \mu(x) d \mu(y)+\int_{\mathbb{R}^{2}} Q(x) d \mu(x)
$$

with $Q$ a nonnegative quadratic function equal to the Hessian of $h_{0}$ at the point of minimum of $h_{0}$. Once $\lambda>1 /\left(2 \max \left|h_{0}-1\right|\right)$ the optimal description is the one just given in Propositions 9.3, 9.4.

In other words, in the critical regime near $H_{c_{1}}$, the interaction of vortices is precisely that of a 2D Coulomb gas with quadratic confining potential $Q$. One remembers from Chapter 2 that the equilibrium measures associated to quadratic potentials $V$ are always of constant density, just like what happens for $\mu_{\lambda}$.

## 10 The splitting and the next order behavior for Ginzburg-Landau

In this chapter we sketch the method that allows us to derive the renormalized energy $W$ from the minimization of Ginzburg-Landau, at the next order, beyond the mean-field limit that we just saw in Chapter 9. This is, in a simplified form, the content of the paper \[SS6\].

### 10.1 Splitting

In order to extract the next order energy, it is very important to have an exact splitting of the Ginzburg-Landau functional which "algebraically" decouples the orders. We saw in the previous chapter that the magnetic field $h_{\varepsilon}$ satisfies $\frac{h_{\varepsilon}}{h_{\mathrm{ex}}} \rightarrow$ $h_{\mu_{\lambda}}$ in some weak sense, with $\mu_{\lambda}$ the "mean-field" limit, i.e. the minimizer of $E_{\lambda}$. Since $h_{\varepsilon}$ plays the role of the potential $h_{n}$ for the Coulomb gas, the splitting for the Coulomb gas Hamiltonian in Chapter 3 can then give us a hint : to split $h_{\varepsilon}$ as $h_{\mathrm{ex}} h_{\mu_{\lambda}}+h_{1}$ where $h_{1}$ is a remainder. This rough idea is correct, however there are two difficulties: first (1.2) is only an approximate relation, and not an identity, so we really need to work starting from the configurations $(u, A)$ themselves. Secondly the approximation $h \sim h_{\mathrm{ex}} h_{\mu_{\lambda}}$ is correct at leading order, but a correction needs to be introduced in order to extract the right next order.

The fact is that we need to know the number of vortices (or their total degree) more precisely than through $h_{\mathrm{ex}} \mu_{\lambda} . \mu_{\lambda}$ was found by minimizing the limiting energy $E_{\lambda}$, which was itself derived by bounding below the cost of the self-interaction of each vortex via the ball construction lower bound, which gives a cost $\sim \pi|d||\log \varepsilon|$ per vortex, resulting after taking the limit $\varepsilon \rightarrow 0$ in the term $\lambda|\mu|(\Omega)$ in $E_{\lambda}$. But one needs to be more precise: we will restrict ourselves to the situation where $\lambda>\lambda_{\Omega}$ (cf. (9.25)), i.e. the limiting measure $\mu_{\lambda}$ and the coincidence set $\omega_{\lambda}$ are nontrivial. The number of expected vortices in that regime is thus proportional to $h_{\mathrm{ex}}$. Since vortices are uniformly distributed in $\omega_{\lambda}$, their mutual distances are of order $1 / \sqrt{h_{\mathrm{ex}}}$. We can thus think of each vortex as being alone in a box of size $C / \sqrt{h_{\mathrm{ex}}}$, and remembering that its core size is always $\varepsilon$, a lower bound of the type (8.3) leads us to expecting a cost $\pi|d| \log \frac{C}{\varepsilon \sqrt{h_{\mathrm{ex}}}}$ per vortex. In other words, there should be a correction of order $\log h_{\mathrm{ex}} \sim \log |\log \varepsilon|$ per vortex, which has not been accounted for in $E_{\lambda}$ (and did not matter at the leading order level). This heuristically justifies introducing this correction in the self-interaction cost, by minimizing instead of $E_{\lambda}$ the following problem:

$$
\frac{1}{2} \log \frac{1}{\varepsilon \sqrt{h_{\mathrm{ex}}}} \int_{\Omega}|\mu|+\frac{1}{2} \int_{\Omega}|\nabla h|^{2}+\left|h-h_{\mathrm{ex}}\right|^{2}
$$

where $\mu$ and $h$ are related via

$$
\begin{cases}-\Delta h+h=\mu & \text { in } \Omega \\ h=h_{\mathrm{ex}} & \text { on } \partial \Omega .\end{cases}
$$

This is a problem of the same form as the minimization of $E_{\lambda}$ (to see it, just divide everything by $h_{\mathrm{ex}}{ }^{2}$ ), except that the parameter $\lambda$ is replaced by the correction $\frac{h_{\mathrm{ex}}}{\log \frac{1}{\varepsilon \sqrt{h_{\mathrm{ex}}}}}$, which is equivalent to $\lambda$ as $\varepsilon \rightarrow 0$ (but here we define this energy for each fixed $\varepsilon$ ). As a result, the same proof as Proposition 9.3 applies, and asserts that the minimization problem (10.1) is equivalent to the obstacle problem

$$
\min _{\substack{h \geq h_{\mathrm{ex}-1}-\frac{1}{2} \log \frac{1}{\varepsilon \sqrt{h_{\mathrm{ex}}}} \\ h-h_{\mathrm{ex}} \in H_{0}^{1}(\Omega)}} \int_{\Omega}|\nabla h|^{2}+h^{2} .
$$

We will denote the solution by $h_{0, \varepsilon}$ and the associated measure

$$
\mu_{0, \varepsilon}=-\Delta h_{0, \varepsilon}+h_{0, \varepsilon} .
$$

It is clear that $\frac{\mu_{0, \varepsilon}}{h_{\mathrm{ex}}} \rightarrow \mu_{\lambda}$ and $\frac{h_{0, \varepsilon}}{h_{\mathrm{ex}}} \rightarrow h_{\mu_{\lambda}}$ as $\varepsilon \rightarrow 0$, however these objects are a little more precise, and as explained above, they are the ones with respect to which we should do the splitting.

We will also denote by $\omega_{0, \varepsilon}=\left\{x, h_{0, \varepsilon}(x)=h_{\mathrm{ex}}-\frac{1}{2} \log \frac{1}{\varepsilon \sqrt{h_{\mathrm{ex}}}}\right\}$ the corresponding coincidence set, and note that

$$
\mu_{0, \varepsilon}=\left(h_{\mathrm{ex}}-\frac{1}{2} \log \frac{1}{\varepsilon \sqrt{h_{\mathrm{ex}}}}\right) \mathbf{1}_{\omega_{0, \varepsilon}},
$$

and recall that $\mu_{0, \varepsilon} \geq 0$.

**Proposition 10.1** (Splitting formula for Ginzburg-Landau SS6). Let $(u, A)$ be an arbitrary configuration and for any $\varepsilon$ and $h_{\mathrm{ex}}$, set

$$
A_{1, \varepsilon}=A-\nabla^{\perp} h_{0, \varepsilon},
$$

where $h_{0, \varepsilon}$ is the solution of (10.3). Then we have

$$
G_{\varepsilon}(u, A)=G_{\varepsilon}^{0}+G_{\varepsilon}^{1}\left(u, A_{1, \varepsilon}\right)-\frac{1}{2} \int_{\Omega}\left(1-|u|^{2}\right)\left|\nabla h_{0, \varepsilon}\right|^{2}
$$

where

$$
G_{\varepsilon}^{0}=\frac{1}{2} \log \frac{1}{\varepsilon \sqrt{h_{\mathrm{ex}}}} \int_{\Omega} \mu_{0, \varepsilon}+\frac{1}{2} \int_{\Omega}\left|\nabla h_{0, \varepsilon}\right|^{2}+\left|h_{0, \varepsilon}-h_{\mathrm{ex}}\right|^{2}
$$

and

$$
G_{\varepsilon}^{1}(u, A)=\frac{1}{2} \int_{\Omega}\left|\nabla_{A} u\right|^{2}+\left|\operatorname{curl} A-\mu_{0, \varepsilon}\right|^{2}+\frac{\left(1-|u|^{2}\right)^{2}}{2 \varepsilon^{2}}+\int_{\Omega}\left(h_{0, \varepsilon}-h_{\mathrm{ex}}\right) \mu(u, A) .
$$

> [!proof]- Proof of the splitting formula
> First, in view of the definition of $A_{1, \varepsilon}$ and (10.4), we may write
>
> $$
> \left|\nabla_{A} u\right|^{2}=\left|\nabla_{A_{1, \varepsilon}} u\right|^{2}+|u|^{2}\left|\nabla h_{0, \varepsilon}\right|^{2}-2 \nabla^{\perp} h_{0, \varepsilon} \cdot\left\langle i u, \nabla_{A_{1, \varepsilon}} u\right\rangle,
> $$
>
> and
>
> $$
> \operatorname{curl} A=\operatorname{curl} A_{1, \varepsilon}+\Delta h_{0, \varepsilon}=\operatorname{curl} A_{1, \varepsilon}+h_{0, \varepsilon}-\mu_{0, \varepsilon} .
> $$
>
> Inserting into the expression of $G_{\varepsilon}$ and expanding the squares, we find
>
> $$
> \begin{aligned}
> & G_{\varepsilon}(u, A)=\frac{1}{2} \int_{\Omega}|u|^{2}\left|\nabla h_{0, \varepsilon}\right|^{2}+\left|h_{0, \varepsilon}-h_{\mathrm{ex}}\right|^{2} \\
> & \quad+\int_{\Omega}-\nabla^{\perp} h_{0, \varepsilon} \cdot\left\langle i u, \nabla_{A_{1, \varepsilon}} u\right\rangle+\left(\operatorname{curl} A_{1, \varepsilon}-\mu_{0, \varepsilon}\right)\left(h_{0, \varepsilon}-h_{\mathrm{ex}}\right) \\
> & \quad+\frac{1}{2} \int_{\Omega}\left|\nabla_{A_{1, \varepsilon}} u\right|^{2}+\left|\operatorname{curl} A_{1, \varepsilon}-\mu_{0, \varepsilon}\right|^{2}+\frac{\left(1-|u|^{2}\right)^{2}}{2 \varepsilon^{2}} \\
> & =\frac{1}{2} \int_{\Omega}\left|\nabla h_{0, \varepsilon}\right|^{2}+\left|h_{0, \varepsilon}-h_{\mathrm{ex}}\right|^{2}+\int_{\Omega}\left(h_{0, \varepsilon}-h_{\mathrm{ex}}\right)\left(\operatorname{curl}\left\langle i u, \nabla_{A_{1, \varepsilon}} u\right\rangle+\operatorname{curl} A_{1, \varepsilon}-\mu_{0, \varepsilon}\right) \\
> & \quad+\frac{1}{2} \int_{\Omega}\left(|u|^{2}-1\right)\left|\nabla h_{0, \varepsilon}\right|^{2}
> \end{aligned}
> $$
>
> where we have used an integration by parts and the fact that $h_{0, \varepsilon}=h_{\mathrm{ex}}$ on $\partial \Omega$. We next observe that
>
> $$
> \int_{\Omega}\left(h_{0, \varepsilon}-h_{\mathrm{ex}}\right) \mu_{0, \varepsilon}=-\frac{1}{2} \log \frac{1}{\varepsilon \sqrt{h_{\mathrm{ex}}}} \int_{\Omega} \mu_{0, \varepsilon}
> $$
>
> since that is the value of $h_{0, \varepsilon}-h_{\mathrm{ex}}$ on the support of $\mu_{0, \varepsilon}$, and
>
> $$
> \operatorname{curl}\left\langle i u, \nabla_{A_{1, \varepsilon}} u\right\rangle+\operatorname{curl} A_{1, \varepsilon}=\mu\left(u, A_{1, \varepsilon}\right) .
> $$
>
> Inserting into the above, we obtain the result. $\square$



As desired, we have obtained an exact splitting formula for the Ginzburg-Landau energy. The first term $G_{\varepsilon}^{0}$ is a constant independent of $(u, A)$ and easily seen to be asymptotically equivalent to $h_{\mathrm{ex}}{ }^{2} E_{\lambda}\left(\mu_{\lambda}\right)$, i.e. to the leading order of the energy. The last term is generally $o(1)$ because thanks to the potential term in the energy we may control $\int_{\Omega}\left(1-|u|^{2}\right)$ by $\varepsilon \sqrt{G_{\varepsilon}(u, A)}$ via Cauchy-Schwarz. The middle term $G_{\varepsilon}^{1}$ is the interesting one : it is the difference between an energy functional which is very similar to Ginzburg-Landau, except with external field replaced by the non constant function $\mu_{0, \varepsilon}$ ), and a term which, thanks to the Jacobian estimate (Theorem 8.2) can be evaluated by

$$
\int_{\Omega}\left(h_{0, \varepsilon}-h_{\mathrm{ex}}\right) \mu(u, A) \simeq 2 \pi \sum_{i} d_{i}\left(h_{0, \varepsilon}-h_{\mathrm{ex}}\right)\left(a_{i}\right)
$$

(indeed, one may easily check that $\mu\left(u, A_{1, \varepsilon}\right) \simeq \mu(u, A)$ ). In this term, all vortices with positive degree bring a negative contribution, since $h_{0, \varepsilon} \leq h_{\mathrm{ex}}$ in $\Omega$ by the maximum principle. In other words they will allow to gain energy, while negative degree vortices will not and hence will not be favorable. Moreover, $h_{0, \varepsilon}-h_{\mathrm{ex}}$ is minimal and equal to $-\frac{1}{2} \log \frac{1}{\varepsilon \sqrt{h_{\mathrm{ex}}}}$ in the coincidence set $\omega_{0, \varepsilon}$, hence it will be most favorable to have vortices there. Setting

$$
\zeta_{\varepsilon}(x)=h_{0, \varepsilon}-h_{\mathrm{ex}}+\frac{1}{2} \log \frac{1}{\varepsilon \sqrt{h_{\mathrm{ex}}}}
$$

we have $\zeta_{\varepsilon} \geq 0$ in $\Omega,\left\{\zeta_{\varepsilon}=0\right\}=\omega_{0, \varepsilon}$ and we may thus rewrite the splitting formula formally as

$$
\begin{aligned}
& G_{\varepsilon}(u, A) \simeq G_{\varepsilon}^{0}+2 \pi \sum_{i} d_{i} \zeta_{\varepsilon}\left(a_{i}\right) \\
& \quad+\frac{1}{2} \int_{\Omega}\left|\nabla_{A_{1, \varepsilon}} u\right|^{2}+\left|\operatorname{curl} A_{1, \varepsilon}-\mu_{0, \varepsilon}\right|^{2}+\frac{\left(1-|u|^{2}\right)^{2}}{2 \varepsilon^{2}}-\pi n \log \frac{1}{\varepsilon \sqrt{h_{\mathrm{ex}}}}+o(1),
\end{aligned}
$$

with $n=\sum_{i} d_{i}$ is the number of vortices (assumed positive), and rigorously as

$$
G_{\varepsilon}(u, A)=G_{\varepsilon}^{0}+\int_{\Omega} \zeta_{\varepsilon} \mu\left(u, A_{1, \varepsilon}\right)+\mathcal{F}_{\varepsilon}\left(u, A_{1, \varepsilon}\right)+o(1)
$$

where

$$
\begin{aligned}
\mathcal{F}_{\varepsilon}\left(u, A_{1, \varepsilon}\right):=\frac{1}{2} \int_{\Omega}\left|\nabla_{A_{1, \varepsilon}} u\right|^{2}+\mid \operatorname{curl} A_{1, \varepsilon} & -\left.\mu_{0, \varepsilon}\right|^{2}+\frac{\left(1-|u|^{2}\right)^{2}}{2 \varepsilon^{2}} \\
& -\frac{1}{2} \log \frac{1}{\varepsilon \sqrt{h_{\mathrm{ex}}}} \int_{\Omega} \mu\left(u, A_{1, \varepsilon}\right) .
\end{aligned}
$$

This is of the same form as the splitting of the Coulomb gas Hamiltonian $H_{n}$ in Proposition 3.3. The role of $n^{2} I\left(\mu_{0}\right)$ is played by $G_{\varepsilon}^{0} \sim h_{\mathrm{ex}}{ }^{2} E_{\lambda}\left(\mu_{\lambda}\right), \zeta_{\varepsilon}$ plays the same role of a confining potential as $\zeta$, confining the points to the support of the optimal measure ( $\mu_{0, \varepsilon}$ for Ginzburg-Landau, the equilibrium measure for the Coulomb gas), and plays no role otherwise. The remaining term $\mathcal{F}_{\varepsilon}$ behaves as the precursor to the renormalized energy $W\left(\nabla h_{n}, \mathbf{1}_{\mathbb{R}^{2}}\right)$, although this is more delicate to see : the term $\frac{1}{2} \int_{\Omega}\left|\nabla_{A_{1, \varepsilon}} u\right|^{2}+\left|\operatorname{curl} A_{1, \varepsilon}-\mu_{0, \varepsilon}\right|^{2}+\frac{\left(1-|u|^{2}\right)^{2}}{2 \varepsilon^{2}}$ behaves like a Ginzburg-Landau energy, hence it will include the interaction between vortices, plus the cost of each vortex, which can be estimated via a ball-construction method, while the term $-\pi n \log \frac{1}{\varepsilon \sqrt{h_{\mathrm{ex}}}}$ in effect subtracts off the cost of each vortex, i.e. "renormalizes" the Ginzburg-Landau energy.

All of the analysis from that point consists in showing rigorously that this is true, and that the term $\mathcal{F}_{\varepsilon}$ will effectively converge to the (average of the) renormalized energy $W$. This will be more technical than for the Coulomb gas, because for instance we have to truly get rid of the possibility of (too many) negative vortices. Also we will need to have very precise ball construction lower bounds for the cost of each vortex, to show that the compensation $-\pi n \log \frac{1}{\varepsilon \sqrt{h_{\mathrm{ex}}}}$, which includes the correction in $\log |\log \varepsilon|$ that we inserted, is the right one.

**Remark 10.2**. In \[SS6\] the computations are made more complicated by the fact that we also treat the case of $h_{\mathrm{ex}}$ possibly very close to $H_{c_{1}}$, which requires more precise estimates, themselves requiring the mass of the measure which respect to which one splits to be quantized.

### 10.2 Deriving $W$ from Ginzburg-Landau

### 10.2.1 Rescaling and notation

In view of the splitting formula (10.5), and the fact that the last term is very small, in order to study $G_{\varepsilon}$, it suffices to study $G_{\varepsilon}^{1}\left(u, A_{1, \varepsilon}\right)$. We may introduce $h_{1, \varepsilon}=\operatorname{curl} A-h_{0, \varepsilon}$. In view of the fact (which we may assume) that for $(u, A)$ the second Ginzburg-Landau equation (7.13), hence the London equation (7.14) is satisfied, we check that (by definition of $A_{1, \varepsilon}$ and $h_{0, \varepsilon}$ ), the function $h_{1, \varepsilon}$ satisfies

$$
\begin{cases}-\Delta h_{1, \varepsilon}+h_{1, \varepsilon}=\mu(u, A)-\mu_{0, \varepsilon} & \text { in } \Omega \\ h_{1, \varepsilon}=0 & \text { on } \partial \Omega .\end{cases}
$$

Thus $h_{1, \varepsilon}$ is the analogue in the Ginzburg-Landau context of the potential $h_{n}$ defined in (3.5).

As in the case of the Coulomb gas, the next step is to blow up at the scale of the inter-vortex distance, here of order $1 / \sqrt{h_{\mathrm{ex}}}$. Figure 10.1 illustrates how we blow up around a center point belonging to the coincidence set of the obstacle problem, i.e. the support of $\mu_{\lambda}$ (or $\mu_{0, \varepsilon}$ ), and wish to to find a triangular lattice distribution of vortices after blow-up in the limit $\varepsilon \rightarrow 0$.

We thus define

$$
\begin{gathered}
x^{\prime}=\sqrt{h_{\mathrm{ex}}} x, \varepsilon^{\prime}=\sqrt{h_{\mathrm{ex}}} \varepsilon, u^{\prime}\left(x^{\prime}\right)=u(x), \\
A^{\prime}\left(x^{\prime}\right)=\sqrt{h_{\mathrm{ex}}} A_{1, \varepsilon}\left(\frac{x^{\prime}}{\sqrt{h_{\mathrm{ex}}}}\right), h^{\prime}\left(x^{\prime}\right)=h_{1, \varepsilon}\left(\frac{x^{\prime}}{\sqrt{h_{\mathrm{ex}}}}\right), \mu^{\prime}\left(x^{\prime}\right)=\mu(u, A)\left(\frac{x^{\prime}}{\sqrt{h_{\mathrm{ex}}}}\right) \\
\Omega^{\prime}=\sqrt{h_{\mathrm{ex}}} \Omega, \omega_{0, \varepsilon}^{\prime}=\sqrt{h_{\mathrm{ex}}} \omega_{0, \varepsilon}, \mu_{0, \varepsilon}^{\prime}=\left(1-\frac{1}{2 h_{\mathrm{ex}}} \log \frac{1}{\varepsilon \sqrt{h_{\mathrm{ex}}}}\right) \mathbf{1}_{\omega_{0, \varepsilon}^{\prime}} .
\end{gathered}
$$

We note that the density of $\mu_{0, \varepsilon}^{\prime}$ tends to $m_{\lambda}:=1-\frac{1}{2 \lambda}$ as $\varepsilon \rightarrow 0$. Rescaling the equation (10.11) yields

$$
-\Delta h^{\prime}+\frac{1}{h_{\mathrm{ex}}} h^{\prime}=\mu^{\prime}-\mu_{0, \varepsilon}^{\prime}
$$

and thus if one centers the blow-up in a point of $\omega_{0, \varepsilon}$ we will have in the limit $\varepsilon \rightarrow 0$

$$
-\Delta h=2 \pi \sum_{p} \delta_{p}-m_{\lambda} \quad \text { in } \mathbb{R}^{2}
$$

for some points $p \in \mathbb{R}^{2}$ (which we will prove appear with single-multiplicity), i.e, $\nabla h$ belongs to the admissible class $\mathcal{A}_{m_{\lambda} / 2 \pi}$ defined in Chapter 4, for which we can define $W(\nabla h)$.

![Figure 1](<https://cdn.mathpix.com/cropped/2dc3ac62-ec3d-49f7-8ef7-ddd579cb3e1e-141.jpg?height=743&width=1338&top_left_y=426&top_left_x=348>)

Figure 10.1. Blow up to the Abrikosov lattice

Inserting this change of scales into the energy $\mathcal{F}_{\varepsilon}$, we find

$$
\mathcal{F}_{\varepsilon}\left(u, A_{1, \varepsilon}\right)=\frac{1}{2} \int_{\Omega_{\varepsilon}^{\prime}}\left|\nabla_{A^{\prime}} u^{\prime}\right|^{2}+h_{\mathrm{ex}}\left|\operatorname{curl} A^{\prime}-\mu_{0, \varepsilon}^{\prime}\right|^{2}+\frac{\left(1-\left|u^{\prime}\right|^{2}\right)^{2}}{2\left(\varepsilon^{\prime}\right)^{2}}-\frac{1}{2} \log \frac{1}{\varepsilon^{\prime}} \int_{\Omega_{\varepsilon}^{\prime}} \mu\left(u^{\prime}, A^{\prime}\right) .
$$

As always, the main result will be obtained by proving first a lower bound, and second a matching upper bound via an explicit construction.

### 10.2.2 Lower bound

It is to be obtained by the abstract method presented in Section 5.1, applied on the large sets $\omega_{0, \varepsilon}^{\prime}$, with the "local" energy being naturally

$$
f_{\varepsilon}(u, A)=\int_{\mathbb{R}^{2}} \chi\left[\frac{1}{2}\left|\nabla_{A} u\right|^{2}+\frac{h_{\mathrm{ex}}}{2}\left|\operatorname{curl} A-\mu_{0, \varepsilon}^{\prime}\right|^{2}+\frac{\left(1-|u|^{2}\right)^{2}}{4\left(\varepsilon^{\prime}\right)^{2}}-\frac{1}{2}\left|\log \varepsilon^{\prime}\right| \mu(u, A)\right],
$$

with $\chi$ some smooth nonnegative cutoff function supported in $B(0,1)$ and of integral 1. Note that this local energy does not depend on a centering point, it is translation-invariant, so we may apply the method of Section 5.1 dropping the dependence in the centering point $x$. The energy outside of the coincidence set $\omega_{0, \varepsilon}$ will simply be discarded, it is indeed negligible for minimizers.

In order to apply the abstract framework of Section 5.1, a first step is to show that if

$$
\forall R>0, \quad \int_{K_{R}} f_{\varepsilon}\left(\theta_{\lambda}\left(u_{\varepsilon}, A_{\varepsilon}\right)\right) d \lambda \leq C_{R}
$$

then $\left(u_{\varepsilon}, A_{\varepsilon}\right)$ has a subsequence converging to some $(u, A)$ with

$$
\liminf _{\varepsilon \rightarrow 0} f_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right) \geq f(u, A) .
$$

We also recall that (10.13) is equivalent to

$$
\int_{\mathbb{R}^{2}} \chi * \mathbf{1}_{K_{R}}\left[\frac{1}{2}\left|\nabla_{A} u\right|^{2}+\frac{h_{\mathrm{ex}}}{2}\left|\operatorname{curl} A-\mu_{0, \varepsilon}^{\prime}\right|^{2}+\frac{\left(1-|u|^{2}\right)^{2}}{4\left(\varepsilon^{\prime}\right)^{2}}-\frac{1}{2}\left|\log \varepsilon^{\prime}\right| \mu(u, A)\right] \leq C_{R} .
$$

One of the important steps of the proof is to show that the energy density $f_{\varepsilon}$ controls the number of vortices, so that an upper bound of the form (10.13) implies that the total degree of vortices in $K_{R-1}$ is bounded by a constant (depending on $C_{R}$ ). Such a bound then easily implies that

$$
\int_{K_{R-1}} \frac{1}{2}\left|\nabla_{A} u\right|^{2}+\frac{h_{\mathrm{ex}}}{2}\left|\operatorname{curl} A-\mu_{0, \varepsilon}^{\prime}\right|^{2}+\frac{\left(1-|u|^{2}\right)^{2}}{4\left(\varepsilon^{\prime}\right)^{2}} \leq C_{R}\left|\log \varepsilon^{\prime}\right| .
$$

As explained in Chapter 8, such an upper bound, which controls the number of vortices independently of $\varepsilon^{\prime}$ makes our life much easier, since it puts us in the framework of \[BBH, BR2\], for which we can compute sharp and precise lower bounds (up to $o(1)$ ) for the Ginzburg-Landau energy. It also completely rules out the possibility of vortices with degrees different from +1. This type of analysis leads to the following lower bound: if (10.13) holds with $C_{R}$ replaced by $C R^{2}$ and the second Ginzburg-Landau equation (7.13) holds, then up to extraction of a subsequence, we have that $h^{\prime}$ converges to some $h \in \mathcal{A}_{m_{\lambda} / 2 \pi}$ and

$$
\liminf _{\varepsilon \rightarrow 0} f_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right) \geq W(\nabla h, \chi)+\frac{\gamma}{2 \pi} m_{\lambda},
$$

where $\gamma$ is the constant from \[BBH Mi\], and $W$ is the precursor to the renormalized energy as in (4.11). The heuristic for this is quite natural: once the vortices, at points $p$, have been shown to be of degree 1 and in bounded number, we split the positive part of the energy as

$$
\begin{aligned}
\int_{\mathbb{R}^{2}} \chi\left[\frac{1}{2}\left|\nabla_{A} u\right|^{2}\right. & \left.+\frac{h_{\mathrm{ex}}}{2}\left|\operatorname{curl} A-\mu_{0, \varepsilon}^{\prime}\right|^{2}+\frac{\left(1-|u|^{2}\right)^{2}}{4\left(\varepsilon^{\prime}\right)^{2}}\right] \\
& \geq \int_{\mathbb{R}^{2} \backslash \cup_{p} B(p, \eta)} \frac{1}{2} \chi\left|\nabla_{A} u\right|^{2}+\int_{\cup_{p} B(p, \eta) \backslash B\left(p, M \varepsilon^{\prime}\right)} \frac{1}{2} \chi\left|\nabla_{A} u\right|^{2} \\
& \quad+\int_{\cup_{p} B\left(p, M \varepsilon^{\prime}\right)} \chi\left[\frac{1}{2}\left|\nabla_{A} u\right|^{2}+\frac{h_{\mathrm{ex}}}{2}\left|\operatorname{curl} A-\mu_{0, \varepsilon}^{\prime}\right|^{2}+\frac{\left(1-|u|^{2}\right)^{2}}{4\left(\varepsilon^{\prime}\right)^{2}}\right] .
\end{aligned}
$$

Outside the $B(p, M \varepsilon)$ with $M$ large, we expect that $|u| \simeq 1$ (which allowed us to discard some positive terms expected to be negligible). Then from the second

Ginzburg-Landau equation, as seen in Chapter 7, we have $\left|\nabla_{A} u\right| \approx|\nabla h|$. In the annuli $B(p, \eta) \backslash B(p, M \varepsilon)$, the energy is then expected to be bounded from below as in (8.3), which yields $\pi \log \frac{\eta}{M \varepsilon^{\prime}}$ per vortex. In the "vortex cores" $B(p, M \varepsilon)$ all the energy terms will matter, and the energy depends on the optimal radial profile for the Ginzburg-Landau energy, as given in \[HH, Mi\], which gives a contribution $\gamma$ per vortex, in addition to the cost $\pi \log M$. Combining all these terms, and multiplying by the number of vortices, which is expected to be $m_{\lambda} / 2 \pi$ per unit volume, we formally get

$$
\begin{aligned}
f_{\varepsilon}(u, A) \geq \int_{\mathbb{R}^{2} \backslash \cup_{p} B(p, \eta)} \chi|\nabla h|^{2} & +\frac{\gamma}{2 \pi} m_{\lambda}+\sum_{p} \chi(p)\left(\pi \log \frac{\eta}{\varepsilon^{\prime}}-\pi \log \frac{1}{\varepsilon^{\prime}}\right) \\
& =\int_{\mathbb{R}^{2} \backslash \cup_{p} B(p, \eta)} \chi|\nabla h|^{2}+\sum_{p} \chi(p) \pi \log \eta+\frac{\gamma}{2 \pi} m_{\lambda}
\end{aligned}
$$

which, modulo taking the limit $\eta \rightarrow 0$, is exactly the stated result. We may then define $f(h)=W(\nabla h, \chi)+\frac{\gamma}{2 \pi} m_{\lambda}$, condition (ii) of Section 5.1 is then satisfied, and it is also straightforward that $f^{*}$ defined as in Theorem 5.1 satisfies

$$
\begin{array}{rl}
f^{*}(h)=\lim _{R \rightarrow \infty} \int_{K_{R}} & f(h(\lambda+\cdot)) d \lambda \\
& =\lim _{R \rightarrow \infty} \int_{K_{R}} W\left(\nabla h, \chi * \mathbf{1}_{K_{R}}\right)+\frac{\gamma}{2 \pi} m_{\lambda}=W(\nabla h)+\frac{\gamma}{2 \pi} m_{\lambda}
\end{array}
$$

where $W$ is now the full renormalized energy as in Definition 4.3. This allows us to use the abstract framework of Section 5.1 except there is one major assumption which is not satisfied: namely the assumption (i) that $f_{\varepsilon}$ must be bounded below by a constant independent of $\varepsilon$. However this assumption can easily seen not to be true! What is true is only that $f_{\varepsilon}$ is bounded below on average, but not pointwise. This causes one of the most serious and technical difficulties in the proof.

We point out that this problem does not occur in the truncation approach to Coulomb gases where one takes the $R \rightarrow \infty$ limit before the $\eta \rightarrow 0$ limit, which is one of the main advantages of that approach. By contrast, it occurs in the approach of renormalizing by first "cutting out holes" and letting $\eta \rightarrow 0$. In the Ginzburg-Landau setting, we see no analogue of the truncation method that could remedy this, in particular due to the fact that the signs of vortices can a priori be arbitrary, which makes the monotonocity of the truncation break down. Instead, we rely on the ball construction lower bounds to remedy this (and this is a completely two-dimensional remedy, as is the ball construction). The lower bound stated in Theorem 8.1 do not suffice, rather we need the "improved lower bounds" that we introduced in SS5\] and which are roughly explained at the end of Section 8.1.2. Thanks to these lower bounds, which are sharp up to a constant error per vortex, we are able to show that even though the energy density associated to $f_{\varepsilon}$ is not bounded below pointwise, the negative part of $f_{\varepsilon}$ (corresponding to the subtracted vortex costs) can be "displaced" into the positive part of $f_{\varepsilon}$ in order to replace $f_{\varepsilon}$ by an equivalent energy density $g_{\varepsilon}$ which is pointwise bounded below, without making too much error, in the sense that $\left\|f_{\varepsilon}-g_{\varepsilon}\right\|_{\text {Lip }^{*}}$ is well controlled. We call this "mass displacement." For that we have to look for energy that compensates the negative $-\pi\left|\log \varepsilon^{\prime}\right|$, and this energy is found in balls surrounded the vortices, as well as in annuli (as described at the end of Section 8.1.2) that can be up to distance $O(1)$ away. This is done in \[SS5\], and at the same time it is shown that $g_{\varepsilon}$ (hence $f_{\varepsilon}$ ) controls the number of vortices, a crucial fact whose need we mentioned above.

### 10.2.3 Upper bound

The upper bound, at least the one needed to construct a recovery sequence for minimizers, can be obtained with the same ideas as for the Coulomb gas in the proof of Proposition 6.6. There, we considered the support of the equilibrium measure and partitioned it into rectangles on which we pasted the "screened" minimizers obtained in Proposition 6.2, rescaled to have the proper density. In the Ginzburg-Landau context, this is easier since $\mu_{0, \varepsilon}^{\prime}$ the analogue of the blown-up equilibrium measure, has a uniform density on its support. What we thus need to do is assume that this support $\omega_{0, \varepsilon}^{\prime}$ is nice enough (has $C^{1}$ boundary), which we can show is ensured for example by the strong requirement that $\Omega$ be convex (we could certainly remove that condition and replace it by the assumption that $\omega_{0, \varepsilon}$ has no cusps), and then partition it (up to a small boundary layer) into squares of size $R \times R$. In each square we need to paste a solution of

$$
\begin{cases}-\Delta h=2 \pi \sum_{p \in \Lambda} \delta_{p}-m_{\lambda} & \text { in } K_{R} \\ \frac{\partial h}{\partial \nu}=0 & \text { on } \partial K_{R}\end{cases}
$$

with

$$
\limsup _{R \rightarrow \infty} \frac{W\left(\nabla h, \mathbf{1}_{K_{R}}\right)}{\left|K_{R}\right|} \leq \min _{\mathcal{A}_{m_{\lambda} / 2 \pi}} W .
$$

This is a screened minimizer of $W$ over $\mathcal{A}_{m_{\lambda} / 2 \pi}$. The fact that such an $h$ can be found is proven in \[SS6\] and follows the same outline as the proof of Proposition 6.2 in the case of $\mathcal{W}$, except that we do not need to first reduce to configurations with well-separated points (the screening can be accomplished for essentially generic configurations). It is however complicated by the lack of lower bound on the energy density associated to $W(\cdot, \chi)$, which requires to go through another "mass displacement" to transform the energy density into one that is bounded below, just as we did for $f_{\varepsilon}$ above. Once these screened minimizers are pasted to almost cover $\omega_{0, \varepsilon}^{\prime}$, we obtain a resulting set of points (the vortices) and an associated vector field $\nabla h$, which we extend by 0 outside $\omega_{0, \varepsilon}$, and to which we add $\nabla h_{0, \varepsilon}$. After projecting this vector field onto gradients (which can only decrease its energy, as seen in Step 5 of the proof of Proposition 6.6) and blowing down, this defines the test induced magnetic field $h_{\varepsilon}$. Then there remains to build a corresponding $(u, A)$, which can be done as in the proof of the upper bound for Theorem 9.1. Because we now need the energy to be optimal at next order, we need to be more precise near the vortex cores, and plug in exactly the optimal radial profiles for vortices which give the energy $\gamma$ per point.

### 10.2.4 A statement of main result

Modulo the technical difficulties mentioned above, for which we refer to SS5, SS6, we can state the main result which holds in the setting we chose to describe. The result can be written in complete $\Gamma$-convergence form. However for simplicity, we only state it as the analogue of Theorem 5.3, together with the consequences for minimizers as in Theorem 6.2.

**Theorem 10.1** (Next order behavior of the Ginzburg-Landau functional \[SS6\]). Assume $\Omega$ is convex and (9.2) holds. Let $\left(u_{\varepsilon}, A_{\varepsilon}\right)$ be such that $G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right) \leq$ $G_{\varepsilon}^{0}+C h_{\mathrm{ex}}$, and let $P_{\varepsilon}$ be the push-forward of the normalized Lebesgue measure on $\omega_{0, \varepsilon}$ by

$$
x \mapsto \frac{1}{\sqrt{h_{\mathrm{ex}}}} \nabla h_{\varepsilon}\left(x+\frac{\cdot}{\sqrt{h_{\mathrm{ex}}}}\right)
$$

where $h_{\varepsilon}$ is implicitly extended by 0 outside the domain $\Omega$. Then, up to extraction of a subsequence, we have $P_{\varepsilon} \rightarrow P$ in the weak sense of probabilities, where $P$ is some probability measure concentrated on $\mathcal{A}_{m_{\lambda} / 2 \pi}$ and

$$
G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right) \geq G_{\varepsilon}^{0}+h_{\mathrm{ex}}\left|\omega_{0, \varepsilon}\right|\left(\int W(\nabla h) d P(\nabla h)+\frac{m_{\lambda} \gamma}{2 \pi}\right)+o\left(h_{\mathrm{ex}}\right) .
$$

If in addition $\left(u_{\varepsilon}, A_{\varepsilon}\right)$ minimizes $G_{\varepsilon}$ then $P$-a.e $\nabla h$ minimizes $W$ over $\mathcal{A}_{m_{\lambda} / 2 \pi}$ and

$$
G_{\varepsilon}\left(u_{\varepsilon}, A_{\varepsilon}\right)=G_{\varepsilon}^{0}+h_{\mathrm{ex}}\left|\omega_{0, \varepsilon}\right|\left(\min _{\mathcal{A}_{m_{\lambda} / 2 \pi}} W+\frac{m_{\lambda} \gamma}{2 \pi}\right)+o\left(h_{\mathrm{ex}}\right) .
$$

As announced, this provides a next order expansion of the Ginzburg-Landau energy, in a similar fashion as what we have seen for Coulomb gases with an error $o\left(h_{\mathrm{ex}}\right)$ which is also $o(1)$ per vortex. Moreover, it connects the question of minimizing Ginzburg-Landau to that of minimizing $W$. If Conjecture 1 (the conjecture that the triangular lattice minimizes $W$ ) was proven, then it would rigorously justify why the Abrikosov lattice appears in experiments on superconductors. The result here says that almost all the blown up configurations ressemble minimizers of $W$ as $\varepsilon \rightarrow 0$. Using the method of \[RNSe\] (cf. end of Section 6.2) it should be possible to obtain a stronger result for all blow ups, i.e. a result of equidistribution of energy.

The assumption (9.2) has been made here for simplicity of presentation, the result in \[SS6\] is more general and works as long as the number of vortices diverges to infinity which happens as soon as $h_{\mathrm{ex}}-H_{c_{1}} \gg \log |\log \varepsilon|$, and as long as $h_{\mathrm{ex}} \ll \frac{1}{\varepsilon^{2}}$.

## Bibliography

\[Abri\] A. Abrikosov, On the magnetic properties of superconductors of the second type. Soviet Phys. JETP 5 (1957), 1174-1182. \[AB\] L. Almeida, F. Bethuel, Topological methods for the Ginzburg-Landau Equations. J. Math. Pures Appl. (9) 77 (1998), no. 1, 1-49. \[AdHed\] D. R. Adams, L. I. Hedberg, Function Spaces and Potential Theory, Springer, 1999. \[AizMa\] M. Aizenman, P. Martin, Structure of Gibbs States of one Dimensional Coulomb Systems, Commun. Math. Phys. 78, 99-116 (1980). \[ABF\] G. Akemann, J. Baik, P. Di Francesco, The Oxford Handbook of Random Matrix Theory, Oxford University Press, 2011. \[AJ\] A. Alastuey, B. Jancovici, On the classical two-dimensional one-component Coulomb plasma. J. Physique 42 (1981), no. 1, 1-12. \[ACO\] G. Alberti, R. Choksi, F. Otto, Uniform Energy Distribution for an Isoperimetric Problem With Long-range Interactions. Journal Amer. Math. Soc. 22, no 2 (2009), 569-605. \[AlMu\] G. Alberti, S. Müller, A new approach to variational problems with multiple scales. Comm. Pure Appl. Math. 54, no. 7 (2001), 761-825. $[\mathrm{Alm}]$ Almog, Y. On the bifurcation and stability of periodic solutions of the Ginzburg-Landau equations in the plane. SIAM J. Appl. Math. 61 (2000), no. 1, 149-171. \[AHM\] Y. Ameur, H. Hedenmalm, N. Makarov, Fluctuations of eigenvalues of random normal matrices, Duke Math. J. 159 (2011), no. 1, 31-81. \[AHM2\] Y. Ameur, H. Hedenmalm, N. Makarov, Random normal matrices and Ward identities, to appear in Annals Proba. \[AOC\] Y. Ameur, J. Ortega-Cerdà, Beurling-Landau densities of weighted Fekete sets and correlation kernel estimates, J. Funct. Anal. 263 (2012), no. 7, 1825-1861. \[AGZ\] G. W. Anderson, A. Guionnet, O. Zeitouni, An introduction to random matrices. Cambridge University Press, 2010. \[ASZ\] S. N. Armstrong, S. Serfaty, O. Zeitouni, Remarks on a constrained optimization problem for the Ginibre ensemble, Potential Anal. 41, no 3, (2014), 945-958. \[Ba\] Z. D. Bai, Circular law. Ann. Probab. 25 (1997), no. 1, 494-529. \[BJOS\] S. Baldo, R. Jerrard, G. Orlandi, H.M. Soner, Vortex Density Models for Super-conductivity and Superfluidity. Comm. Math. Phys. 318 (2013), no. 1, 131-171 \[BCS\] J. Bardeen, L. Cooper, J. R. Schrieffer, Theory of superconductivity. Phys. Rev. (2) 108 (1957), 1175-1204. \[Bec\] M. E. Becker, Multiparameter groups of measure-preserving transformations: a simple proof of Wiener’s ergodic theorem. Ann Probab. 9, No 3 (1981), 504-509. \[BFG\] F. Bekerman, A. Figalli, A. Guionnet, Transport maps for $\beta$-matrix models and universality, arXiv:1311.2315. (2013) \[BG\] G. Ben Arous, A. Guionnet, Large deviations for Wigner’s law and Voiculescu’s non-commutative entropy, Probab. Theory Related Fields 108 (1997), no. 4, 517-542. \[BZ\] G. Ben Arous, O. Zeitouni, Large deviations from the circular law. ESAIM Probab. Statist. 2 (1998), 123-134. \[BC\] Berger, M. S.; Chen, Y. Y. Symmetric vortices for the nonlinear Ginzburg-Landau of superconductivity, and the nonlinear desingularization phenomenon. J. Funct. Anal. 82 (1989), no. 2, 259-295. \[Ber\] R. J. Berman, Determinantal point processes and fermions on complex manifolds: large deviations and bosonization, arXiv:0812.4224. \[BBN\] R. J. Berman, S. Boucksom, D. W. Nyström, Fekete points and convergence towards equilibrium measures on complex manifolds, Acta Mathematica, 207, no 1, 1-27 (2001). \[Bet\] L. Bétermin, Renormalized Energy and Asymptotic Expansion of Optimal Logarithmic Energy on the Sphere, arXiv:1404.4485. \[BBH\] F. Bethuel, H. Brezis, F. Hélein, Ginzburg-Landau Vortices, Birkhäuser, 1994. \[BBO\] F. Bethuel, H. Brezis, G. Orlandi, Asymptotics for the Ginzburg-Landau equation in arbitrary dimensions. J. Funct. Anal. 186 (2001), no. 2, 432-520. \[BR1\] F. Bethuel, T. Rivière, Vortices for a variational problem related to superconductivity. Ann. Inst. H. Poincaré Anal. Non Linéaire 12 (1995), no. 3, 243-303. \[BR2\] F. Bethuel, T. Rivière, Vorticité dans les modèles de Ginzburg-Landau pour la supraconductivité, Séminaire sur les équations aux Dérivées Partielles, 1993-1994, Exp. No. XVI, École Polytech., Palaiseau, 1994. \[Bor\] A. Borodin, Determinantal point processes, in Oxford Handbook of Random Matrix Theory, G. Akemann, J. Baik, and P. Di Francesco, eds. Oxford, 2011. \[BSe\] A. Borodin, S. Serfaty, Renormalized Energy Concentration in Random Matrices, Comm. Math. Phys. 320, No 1, (2013), 199-244. \[BSi\] A. Borodin, C. D. Sinclair, The Ginibre ensemble of real random matrices and its scaling limits. Comm. Math. Phys. 291 (2009), no. 1, 177-224. \[BoGui\] G. Borot, A. Guionnet, Asymptotic expansion of $\beta$ matrix models in the one-cut regime. Comm. Math. Phys. 317, No. 2, (2013), 447-483. \[BG2\] G. Borot, A. Guionnet, Asymptotic expansion of $\beta$ matrix models in the multi-cut regime. Comm. Math. Phys. 317 (2013), no. 2, 447ñ483. \[BEY1\] P. Bourgade, L. Erdös, H.-T. Yau, Universality of general $\beta$-ensembles, Duke Math. J. 163, no. 6, (2014) 1127-1190. \[BEY2\] P. Bourgade, L. Erdös, H. T. Yau, Bulk Universality of General $\beta$-ensembles with non-convex potential. J. Math. Phys. 53 (2012), no. 9, 095221. \[BYY\] P. Bourgade, H. T. Yau, J. Yin, Local Circular Law for Random Matrices, to appear in Prob. Theor. Rel. Fields 159 (2014), no. 3-4, 545-595. \[BPT\] D. Bourne, M. Peletier, F. Theil, Optimality of the triangular lattice for a particle system with Wasserstein interaction, Comm. Math. Phys. 329 (2014), no. 1, 117-140. \[Braides1\] A. Braides, $\Gamma$-convergence for beginners, Oxford University Press, 2002. \[Braides2\] A. Braides, A handbook of $\Gamma$-convergence, Handbook of Differential Equations. Stationary Partial Differential Equations, Volume 3 (M. Chipot and P. Quittner, eds.), Elsevier, 2006. \[Braides3\] A. Braides, Local minimization, variational evolution and $\Gamma$-convergence. Lecture Notes in Mathematics 2094, Springer, 2014. \[BraDef\] A. Braides, A. Defranceschi, Homogenization of multiple integrals, Oxford Univ. Press, 1998. \[BHS\] J. S. Brauchart, D. P. Hardin, E. B. Saff, The next order term for optimal Riesz and logarithmic energy asymptotics on the sphere. Recent advances in orthogonal polynomials, special functions, and their applications, 31-61, Contemp. Math., 578, Amer. Math. Soc., Providence, RI, 2012. \[BraLie\] H. J. Brascamp, E. H. Lieb, In: Functional integration and its applications, Clarendon Press, 1975. \[BrGr\] J. S. Brauchart, P. J. Grabner, Distributing many points on spheres: minimal energy and designs, arXiv:1407.8282. \[Bre\] H. Brezis, Problèmes unilatéraux. Jour. Math. Pures Appl. (9) 51 (1972), 1-168. \[BM\] H. Brezis, P. Mironescu, Lifting in Sobolev spaces. J. Anal. Math. 80, (2000), 37-86. \[BN1\] H. Brezis, L. Nirenberg, Degree theory and BMO. I: Compact manifolds without boundaries. Selecta Math. (N.S) 1 (1995), no. 2, 197-263. \[BN2\] H. Brezis, L. Nirenberg, Degree theory and BMO. II. Compact manifolds with boundaries. With an appendix by the authors and Petru Mironescu. Selecta Math. (N.S.) 2 (1996), no. 3, 309-368. \[BrSer\] H. Brezis, S. Serfaty, A variational formulation for the two-sided obstacle problem with measure data. Commun. Contemp. Math. 4 (2002), no. 2, 357-374. \[BST\] S. G. Brush, H.L. Sahlin, E. Teller, Monte-Carlo study of a one-component plasma, J. Chem. Phys. 45, (1966), 2102-2118. \[Caff\] L. Caffarelli, The obstacle problem revisited. J. Fourier Anal. Appl. 4 (1998), no. 4-5, 383-402. \[CaffKin\] L. Caffarelli, D. Kinderlehrer, Potential methods in variational inequalities. J. Anal. Math. 37, (1980), 285-295. \[CSS\] L. Caffarelli, S. Salsa, L. Silvestre, Regularity estimates for the solution and the free boundary of the obstacle problem for the fractional Laplacian. Inventiones Mathematicae. 171, Number 2 (2008) \[CaffSi\] L. Caffarelli, L. Silvestre, An extension problem related to the fractional Laplacian. Comm. PDE 32, No. 8, (2007), 1245-1260. \[CLMP\] E. Caglioti, P. L. Lions, C. Marchioro, M. Pulvirenti, A Special Class of Stationary Flows for Two-Dimensional Euler Equations: A Statistical Mechanics Description. Comm. Math. Phys. 143, 501-525 (1992). \[Cas\] J. W. S. Cassels, On a problem of Rankin about the Epstein zeta-function. Proc. Glasgow Math. Assoc. 4 (1959), 73-80. \[CGZ\] D. Chafaï, N. Gozlan, P-A. Zitt, First order global asymptotics for for confined particles with singular pair repulsion. Ann. Appl. Probab. 24 (2014), no. 6, 2371-2413. \[Chap1\] S. J. Chapman, A hierarchy of models for type-II superconductors. SIAM Rev. 42 (2000), no. 4, 555-598. \[Chap2\] S. J. Chapman, Nucleation of superconductivity in decreasing fields. Eur. J. Appl. Math. 5 (1994), part 1, 449-468; part 2, 468-494. \[CO\] X. Chen, Y. Oshita, An application of the modular function in nonlocal variational problems. Arch. Rat. Mech. Anal. 186 (2007) 109-132. \[Cho\] G. Choquet, Diamètre transfini et comparaison de diverses capacités, Technical report, Faculté des Sciences de Paris, (1958). \[CoKu\] H. Cohn, A. Kumar, Universally optimal distribution of points on spheres. J. Amer. Math. Soc. 20 (2007), no. 1, 99-148. \[CM1\] M. Comte, P. Mironescu, The behavior of a Ginzburg-Landau minimizer near its zeroes, Calc. Var. Partial Differential Equations 4 (1996), no. 4, 323-340. \[CM2\] M. Comte, P. Mironescu, Minimizing properties of arbitrary solutions to the Ginzburg-Landau equation. Proc. Roy. Soc. Edinburgh Sect. A 129 (1999), no. 6, 1157-1169. \[CPRY\] M. Correggi, F. Pinsker, N. Rougerie, J. Yngvason, Vortex phases of rotating superfluids, Journal of Physics: Conference Series 414, (2013), 012034. \[DalM\] G. Dal Maso, An introduction to $\Gamma$-convergence, Progress in Nonlinear Differential Equations and their Applications, 8. Birkhäuser, 1993. \[DeG\] P. G. DeGennes, Superconductivity of metal and alloys. Benjamin, New York and Amsterdam, 1966. \[D\] P. Deift, Orthogonal Polynomials and Random Matrices: A Riemann-Hilbert Approach. Courant Lecture Notes in Mathematics, AMS, 1999. \[DG\] P. Deift, D. Gioev, Random matrix theory: invariant ensembles and universality. Courant Lecture Notes in Mathematics, AMS, 2009. \[DZ\] A. Dembo, O. Zeitouni, Large deviations techniques and applications, Springer-Verlag, 2010. \[DenH\] F. Den Hollander, Large deviations. Fields Institute Monographs, 14. AMS, 2000. \[DS\] J. D. Deuschel, D. W. Stroock, Large Deviations, AMS, 2001. \[Dia\] P. H. Diananda, Notes on two lemmas concerning the Epstein zeta-function. Proc. Glasgow Math. Assoc. 6, (1964), 202-204. \[DGIL\] P. Di Francesco, M. Gaudin, C. Itzykson, F. Lesage, Laughlin’s wave functions, Coulomb gases and expansions of the discriminant. Internat. J. Modern Phys. A 9 (1994), no. 24,4257-4351. \[Doob\] J. L. Doob, Classical potential theory and its probabilistic counterpart. Classics in Mathematics, Springer-Verlag, 2001. \[DGP\] Q. Du, M. Gunzburger, J. S. Peterson, Analysis and approximation of the Ginzburg-Landau model of superconductivity. SIAM Rev. 34 (1992), no. 1, 54-81. \[DE\] I. Dumitriu, A. Edelman, Matrix models for beta ensembles, J. Math. Phys. 43 (2002), 5830-5847. \[Dy\] F. Dyson, Statistical theory of the energy levels of a complex system. Part I, J. Math. Phys. 3, 140-156 (1962); Part II, ibid. 157-185; Part III, ibid. 166-175 \[Enno1\] V. Ennola, A remark about the Epstein zeta function. Proc Glasg Math Assoc. 6, (1964), 198-201. \[Enno2\] V. Ennola, On a problem about the Epstein zeta-function. Proc. Cambridge Philos. Soc. 60, 855-875, (1964). \[Eva\] L.C. Evans, Weak convergence methods for nonlinear partial differential equations. Regional conference series in mathematics. AMS, 1990. \[EvGar\] L. C. Evans, R. Gariepy, Measure theory and fine properties of functions, CRC Press, 1992. \[EPRSY\] L. Erdös, S. Péché, J. A. Ramirez, B. Schlein, H.T. Yau, Bulk universality for Wigner matrices, Comm. Pure Appl. Math. 63, 895-925. \[ESY\] L. Erdös, B. Schlein, H.T. Yau, Semicircle law on short scales and delocalization of eigenvectors for Wigner random matrices. Ann. Probab. 37 (2009), no. 3, 815-852. \[Fe\] A. L. Fetter, Rotating trapped Bose-Einstein condensates, Rev. Modern Phys. 81, (2009), 647-691. \[Fo\] P. J. Forrester, Log-gases and random matrices. London Mathematical Society Monographs Series, 34. Princeton University Press, 2010. \[FH1\] S. Fournais, B. Helffer, On the third critical field in Ginzburg-Landau theory. Comm. Math. Phys. 266, 153-196 (2006). \[FH2\] S. Fournais, B. Helffer, Spectral Methods in Surface Superconductivity, Progress in Nonlinear Differential Equations, Birkhäuser, 2010. \[FHSS\] R. Frank, C. Hainzl, R. Seiringer, J. P. Solovej, Microscopic derivation of Ginzburg-Landau theory. J. Amer. Math. Soc. 25, No. 3, (2012), 667-713. \[Fre\] J. Frehse, On the regularity of the solution of a second order variational inequality. Boll. Un. Mat. Ital. (4) 6 (1972), 312-315. \[Fri\] A. Friedman, Variational principles and free-boundary problems, 2nd ed., Krieger, Malabar, FL, 1988. \[Fro\] O. Frostman, Potentiel d’équilibre et capacité des ensembles avec quelques applications à la théorie des fonctions. Meddelanden Mat. Sem. Univ. Lund 3, 115 s (1935). \[Gin\] J. Ginibre, Statistical ensembles of complex, quaternion, and real matrices. J. Math. Phys. 6 (1965), 440-449. \[GL\] V. L. Ginzburg, L. D. Landau, Collected papers of L.D.Landau. Edited by D. Ter. Haar, Pergamon Press, Oxford 1965. \[GP\] T. Giorgi, D. Phillips, The breakdown of superconductivity due to strong fields for the Ginzburg-Landau model. SIAM J. Math. Anal. 30 (1999), no. 2, 341-359. \[Gi\] V. L. Girko, Circle law. Theory Probab. Appl. 29 (1984), 694-706. \[Gir\] S. Girvin, Introduction to the fractional quantum Hall effect, Séminaire Poincaré 2, 54-74 (2004). \[GMS1\] D. Goldman, C. Muratov, S. Serfaty, The Gamma-limit of the two-dimensional Ohta-Kawasaki energy. I. Droplet density, Arch. Rat. Mech. Anal. 210 (2013), no. 2, 581-613. \[GMS2\] D. Goldman, C. Muratov, S. Serfaty, The Gamma-limit of the two-dimensional Ohta-Kawasaki energy. II. Droplet arrangement via the renormalized energy, Arch. Rat. Mech. Anal. 212 (2014), no. 2, 445-501. \[Gra\] P. J. Grabner, Point sets of minimal energy. In Applications of Algebra and Number Theory (Lectures on the Occasion of Harald Niederreiter’s 70th Birthday)(edited by G. Larcher, F. Pillichshammer, A. Winterhof, and C. Xing). Cambridge University Press (2014), to appear. \[GueSha\] S. Gueron, I. Shafrir, On a Discrete Variational Problem Involving Interacting Particles. SIAM J. Appl. Math. 60 (2000), no. 1, 1-17. \[GS\] S. Gustafson, I.M. Sigal, The Stability of Magnetic Vortices. Comm. Math. Phys. 212 (2000), 257-275. \[HS\] Z. C. Han, I. Shafrir, Lower bounds for the energy of $S^{1}$-valued maps in perforated domains. J. Anal. Math. 66, (1995), 295-305. \[HMD\] J. P. Hansen, R. McDonald, Theory of Simple Liquids, Academic Press, 2013. \[Ha\] A. Hardy, A Note on Large Deviations for 2D Coulomb Gas with Weakly Confining Potential, Electron. Commun. Probab. 17 (2012), no. 19. \[HenMa\] H. Hedenmalm, N. Makarov, Coulomb gas ensembles and Laplacian growth, Proc. London Math Soc. 106 (2013), 859-907. \[HH\] R. M. Hervé, M. Hervé, Étude qualitative des solutions réelles d’une équation différentielle liée à l’équation de Ginzburg-Landau. Ann. Inst. H. Poincaré Anal. Non Linéaire 11 (1994), no. 4, 427-440. \[HKPV\] J. B. Hough, M. Krishnapur, Y. Peres, B. Virág, Zeros of Gaussian analytic functions and determinantal point processes, University Lecture Series, 51. AMS, 2009. \[Huan\] K. Huang, Statistical Mechanics, Wiley, 1987. \[Isa\] V. Isakov, Inverse theorems on the smoothness of potentials, Diff. Eq. 11, (1976), 50-57. \[JaTau\] A. Jaffe, C. Taubes, Vortices and monopoles. Progress in Physics, 2. Birkhäuser, Boston, 1980. \[Ja\] B. Jancovici, Classical Coulomb systems: screening and correlations revisited. J. Statist. Phys. 80 (1995), no. 1-2, 445-459. \[JLM\] B. Jancovici, J. Lebowitz, G. Manificat, Large charge fluctuations in classical Coulomb systems. J. Statist. Phys. 72 (1993), no. 3-4, 773-7. \[Je\] R. L. Jerrard, Lower bounds for generalized Ginzburg-Landau functionals. SIAM J. Math. Anal. 30 (1999), no. 4, 721-746. \[JSo\] R. L. Jerrard, H. M. Soner, The Jacobian and the Ginzburg-Landau energy. Calc. Var. Partial Differential Equations 14 (2002), no. 2, 151-191. \[JSt\] R. L. Jerrard, P. Sternberg, Critical points via $\Gamma$-convergence: general theory and applications. J. Eur. Math. Soc. 11, No. 4, (2009), 705-753. \[JSp\] R. L. Jerrard, D. Spirn, Refined Jacobian estimates for Ginzburg-Landau functionals. Indiana Univ. Math. J. 56, No. 1, (2007), 135-186. \[Jo\] K. Johansson, On fluctuations of eigenvalues of random Hermitian matrices, Duke Math. J. 91 (1998), no. 1, 151-204.

- [Ki] M. K. Kiessling, Statistical mechanics of classical particles with logarithmic interactions. Comm. Pure Appl. Math. 46 (1993), no. 1, 27-56.

- [KN] D. Kinderlehrer, L. Nirenberg, Regularity in free boundary problems, Ann. Sc. Norm. Sup. Pisa 4, (1977), 373-391.

- [KS] D. Kinderlehrer, G. Stampacchia, An introduction to variational inequalities and their applications, Classics in Applied Mathematics, SIAM, 2000.

- [Ko] W. König, Orthogonal polynomial ensembles in probability theory, Probab. Surv. 2 (2005), 385-447.

- [Krish] M. Krishnapur, Overcrowding estimates for zeroes of planar and hyperbolic Gaussian analytic functions. J. Stat. Phys. 124 (2006), no. 6, 1399-1423.

- [Ku] H. Kunz, The One-Dimensional Classical Electron Gas, Ann. Phys. 85, 303-335 (1974).

- [La] H. J. Landau, Necessary density conditions for sampling and interpolation of certain entire functions, Acta Math. 117, (1967) 37-52.

- [Lan] S. Lang, Elliptic functions, Graduate Texts in Mathematics, 112. Springer, 1987.

- [Leb] T. Leblé, A Uniqueness Result for Minimizers of the 1D Log-gas Renormalized Energy, arXiv:1408.2283.

- [LS] T. Leblé, S. Serfaty, Large Deviations Principle for Empirical Fields of Log and Riesz gases, in preparation.

- [Le1] A. Lenard, Exact statistical mechanics of a one-dimensional system with Coulomb forces. J. Math. Phys. 2, 1961, 682-693.

- [Le2] A. Lenard, Exact statistical mechanics of a one-dimensional system with Coulomb forces. III. Statistics of the electric field, J. Math. Phys. 4, (1963), 533-543.

- [LevOrC] N. Lev, J. Ortega-Cerdà, Equidistribution Estimates for Fekete Points on Complex Manifolds. arXiv:1210.8059.

- [LNSS] M. Lewin, P.T. Nam, S. Serfaty, J.P. Solovej, Bogoliubov spectrum of interacting Bose gases, to appear in Comm. Pure Appl. Math.

- [LiLo] E.H. Lieb, M. Loss, Analysis, Graduate Studies in Mathematics 14, AMS, Providence, 1997.

- [Lie2] E.H. Lieb, private communication.

- [LN] E. H. Lieb, H. Narnhofer, The thermodynamic limit for jellium. J. Statist. Phys. 12 (1975), 291-310.

- [LieOx] E. H. Lieb, S. Oxford, Improved lower bound on the indirect Coulomb energy, Int. J. Quant. Chem. 19, (1981), 427-439.

- [LieSei1] E. H. Lieb, R. Seiringer, The stability of matter in quantum mechanics, Cambridge University Press, Cambridge, 2010.

- [LieSei2] E. H. Lieb, R. Seiringer, Derivation of the Gross-Pitaevskii equation for rotating Bose gases, Comm. Math. Phys 264 (2006), 505-537.

- [LR] F. H. Lin, T. Rivière, Complex Ginzburg-Landau equations in high dimensions and codimension two area minimizing currents. J. Eur. Math. Soc. 1 (1999), no. 3, 237-311.

\[MS\] Manton, N.; Sutcliffe, P. Topological solitons. Cambridge monographs on mathematical physics. Cambridge University Press, 2004. \[Mar\] M. Mariani, A Gamma-convergence approach to large deviations, arXiv:1204.0640. \[Me\] M. L. Mehta, Random matrices. Third edition. Elsevier/Academic Press, 2004. \[Mi\] P. Mironescu, Les minimiseurs locaux pour l’équation de Ginzburg-Landau sont à symétrie radiale. C. R. Acad. Sci. Paris, Ser. I 323 (1996), no 6, 593-598. \[Mon\] R. Monneau, A brief overview on the obstacle problem. European Congress of Mathematics, 303-312, Progr. Math., 202, Birkhäuser, Basel, 2001 \[Mont\] H. L. Montgomery, Minimal Theta functions. Glasgow Math J. 30, (1988), No. 1, 75-85, (1988). \[NSV\] F. Nazarov, M. Sodin, A. Volberg, The Jancovici-Lebowitz-Manificat law for large fluctuations of random complex zeroes. Comm. Math. Phys. 284 (2008), no. 3, 833-865. \[Ons\] L. Onsager, Electrostatic interaction of molecules, J. Phys. Chem. 43, 189-196 (1939). \[OSP\] B. Osgood, R. Philipps, P. Sarnak, Extremal of determinants of Laplacians, J. Func. Anal. 80, 148-211, (1988). \[PaRi\] F. Pacard, T. Rivière, Linear and nonlinear aspects of vortices. Progress in Nonlinear Partial Differential Equations and Their Applications, vol. 39. Birkhäuser Boston, Boston, 2000. \[PenSm\] O. Penrose, E.R. Smith, Thermodynamic Limit for Classical Systems with Coulomb Interactions in a Constant External Field, Comm. Math. Phys. 26, 53-77 (1972). \[PS\] M. Petrache, S. Serfaty, Next Order Asymptotics and Renormalized Energy for Riesz Interactions, arXiv:1409.7543. \[PeHi\] D. Petz, F. Hiai, Logarithmic energy as an entropy functional, Advances in differential equations and mathematical physics, 205-221, Contemp. Math., 217, Amer. Math. Soc., Providence, RI, 1998. \[Plo1\] B. Plohr, The existence, regularity, and behaviour at infinity of isotropic solutions of classical gauge field theories. Doctoral Dissertation, Princeton University, 1980. \[Plo2\] Plohr, B. The Behavior at Infinity of Isotropic Vortices and Monopoles B. Plohr, J. Math. Phys., 22 (1981), 2184-2190. \[Ra\] C. Radin, The ground state for soft disks. J. Statist. Phys., 26 (1981), 365-373. \[Ran\] R. A. Rankin, A minimum problem for the Epstein zeta function,. Proc. Glasgow Math. Assoc, 1 (1953), 149-158. \[Rid\] B. Rider, Deviations from the circular law, Probab. Theory Related Fields 130 (2004), no. 3, 337-367. \[Ri\] T. Rivière, Line vortices in the U(1)-Higgs model. ESAIM Contr. Optim. Calc. Var. 1 (1995/1996), 77-167. \[RNSe\] S. Rota Nodari, S. Serfaty, Renormalized energy equidistribution and local charge balance in 2D Coulomb systems, to appear in Inter. Math. Research Notices. \[RouSe\] N. Rougerie, S. Serfaty, Higher Dimensional Coulomb Gases and Renormalized Energy Functionals, to appear in Comm. Pure Appl. Math. \[RSY1\] N. Rougerie, S. Serfaty, J. Yngvason, Quantum Hall states of bosons in rotating anharmonic traps, Physical Review A, 87, 023618 (2013). \[RSY2\] N. Rougerie, S. Serfaty, J. Yngvason, Quantum Hall phases and plasma analogy in rotating trapped Bose gases, J. Stat. Phys. 154 (2014), no. 1-2, 2-50. \[SK\] E. Saff, A. Kuijlaars, Distributing many points on a sphere. Math. Intelligencer 19 (1997), no. 1, 5-11. \[SaTo\] E. Saff, V. Totik, Logarithmic potentials with external fields, Springer-Verlag, 1997. \[SST\] D. Saint-James, G. Sarma, E. J. Thomas, Type-II superconductivity. Pergamon Press, Oxford, 1969. \[Sak\] M. Sakai, Quadrature domains, Lecture Notes in Mathematics Vol. 934, Springer-Verlag, 1982. \[Sa\] E. Sandier, Lower bounds for the energy of unit vector fields and applications. J. Funct. Anal. 152 (1998), No. 2, 379-403. \[Sa2\] E. Sandier, Ginzburg-Landau minimizers from $\mathbb{R}^{N+1}$ to $\mathbb{R}^{N}$ and minimal connections. Indiana Univ. Math. J. 50 (2001), no. 4, 1807-1844. \[SS1\] E. Sandier, S. Serfaty, Global Minimizers for the Ginzburg-Landau Functional below the First critical Magnetic Field. Annales Inst. H. Poincaré, Anal. non linéaire 17, (2000), No 1, 119-145. \[SS2\] E. Sandier, S. Serfaty, A rigorous derivation of a free-boundary problem arising in superconductivity. Ann. Sci. École Norm. Sup. (4) 33 (2000), no. 4, 561-592. \[SS3\] E. Sandier, S. Serfaty, Gamma-convergence of gradient flows with applications to Ginzburg-Landau, Comm. Pure Appl. Math, 57 (2004), 1627-1672. \[SS4\] E. Sandier, S. Serfaty, Vortices in the Magnetic Ginzburg-Landau Model, Birkhäuser, 2007. \[SS5\] E. Sandier, S. Serfaty, Improved Lower Bounds for Ginzburg-Landau Energies via Mass Displacement, Analysis & PDE 4-5 (2011), 757-795. \[SS6\] E. Sandier, S. Serfaty, From the Ginzburg-Landau model to vortex lattice problems, Comm. Math. Phys. 313 (2012), 635-743. \[SS7\] E. Sandier, S. Serfaty, 2D Coulomb Gases and the Renormalized Energy, to appear in Annals of Proba. \[SS8\] E. Sandier, S. Serfaty, 1D Log Gases and the Renormalized Energy: Crystallization at Vanishing Temperature, to appear in Proba. Theor. Rel. Fields. \[SM\] R. Sari, D. Merlini, On the $\nu$-dimensional one-component classical plasma: the thermodynamic limit problem revisited. J. Statist. Phys. 14 (1976), no. 2, 91-100. \[SaSt\] P. Sarnak, A. Strömbergsson, Minima of Epstein’s zeta function and heights of flat tori, Invent. Math. 165, no. 1, 115-151 (2006). \[Sc\] D. G. Schaeffer, A stability theorem for the Obstacle Problem, Adv. in Math. 16 (1975), 34-47. \[Shch1\] M. Shcherbina, Orthogonal and symplectic matrix models: universality and other properties, Comm. Math. Phys. 307, (2011), no. 3, 761-790. \[Shch2\] M. Shcherbina, Fluctuations of linear eigenvalue statistics of $\beta$ matrix models in the multi-cut regime. J. Stat. Phys. 151 (2013), no. 6, 1004-1034. \[Shch3\] M. Shcherbina, Change of variables as a method to study general $\beta$-models: bulk universality, arXiv:1310.7835. \[Se1\] S. Serfaty, Local Minimizers for the Ginzburg-Landau Energy near Critical Magnetic Field, part I, Comm. Contemp. Math., 1 , No. 2, (1999), 213-254. \[SeTi\] S. Serfaty, I. Tice, Lorentz Space Estimates for the Coulombian Renormalized Energy, Commun. Contemp. Math. 14 (2012), no. 4, 1250027. \[Sim\] B. Simon, The Christoffel-Darboux kernel, in "Perspectives in PDE, Harmonic Analysis and Applications," a volume in honor of V.G. Maz’ya’s 70th birthday, Proc. Symp. Pure Math. 79 (2008), 295-335. \[Sti\] S.M. Stishov, Does the phase transition exist in the one-component plasma model? Jour. Exp. Theor. Phys. Lett. 67, No. 1, (1998), 90-94. \[Th\] F. Theil, A proof of crystallization in two dimensions. Comm. Math. Phys. 262 (2006), No. 1, 209-236. \[Ti\] M. Tinkham, Introduction to superconductivity. Second edition. McGraw-Hill, New York, 1996. \[TS\] S. Torquato, F. H. Stillinger, Local density fluctuations, hyperuniformity, and order metrics, Phys. Rev. E 68, (2003), 041113. \[VV\] B. Valkó, B. Virág, Continuum limits of random matrices and the Brownian carousel. Invent. Math. 177 (2009), no. 3, 463-508. \[Wi1\] E. Wigner, On the interaction of electrons in metals, Phys. Rev. 46, 1002 (1934). \[Wi\] E. Wigner, Characteristic vectors of bordered matrices with infinite dimensions, Ann. Math. 62, (1955), 548-564.
