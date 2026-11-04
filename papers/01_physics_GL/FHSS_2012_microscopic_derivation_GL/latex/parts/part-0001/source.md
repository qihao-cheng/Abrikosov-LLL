\title{
MICROSCOPIC DERIVATION OF GINZBURG-LANDAU THEORY
}

\author{
RUPERT L. FRANK, CHRISTIAN HAINZL, ROBERT SEIRINGER, AND JAN PHILIP SOLOVEJ
}

\begin{abstract}
We give the first rigorous derivation of the celebrated Ginzburg-Landau (GL) theory, starting from the microscopic Bardeen-Cooper-Schrieffer (BCS) model. Close to the critical temperature, GL arises as an effective theory on the macroscopic scale. The relevant scaling limit is semiclassical in nature, and semiclassical analysis, with minimal regularity assumptions, plays an important part in our proof.
\end{abstract}

\section*{1. Introduction and Main Results}
1.1. Introduction. In 1950 Ginzburg and Landau [7] introduced a model of superconductivity that has been extremely successful and is widely used in physics, even beyond the theory of superconductivity. It has a rich mathematical structure that has been studied in great detail, and has inspired the development of many interesting new concepts. Ginzburg and Landau arrived at their model in a phenomenological way, describing the macroscopic properties of a superconductor, without the need to understand the microscopic mechanism.

In 1957 Bardeen, Cooper and Schrieffer [2] formulated the first microscopic explanation of superconductivity starting from a many-body Hamiltonian. In a major breakthrough they realized that this phenomenon can be described by a pairing mechanism. Below a critical temperature, a superconducting paired state forms due to an instability of the normal state in the presence of an attraction between the particles. In the case of a metal, an effective attraction between the electrons arises through an interaction with phonons, the quantized vibrations of the underlying lattice formed by atoms.

A connection between the two approaches, the phenomenological GL theory and the microscopic BCS theory, was established in 1959 when Gorkov [8] explained how, close to the critical temperature, the GL theory arises from the BCS model. A simplified version of his explanation was later given by de Gennes in his textbook [6]. The purpose of this paper is to give the first fully rigorous mathematical derivation of GL theory from the BCS model. In our approach it is not necessary to restrict attention to the particular interaction considered in the original BCS model, indeed we allow for a large class of attractions among the particles. In particular, we allow for local two-body interactions, in contrast to the simpler (non-local rank one) interaction considered by BCS. Such local interactions are relevant for the description of cold gases of fermionic atoms, which are of great current interest. These atoms are electrically neutral and the corresponding pairing mechanism is relevant for superfluidity rather than superconductivity.

\footnotetext{
Date: February 19, 2011.
}

The BCS model is a considerable simplification of the full many-body problem. In the latter a state is described by a complicated wave function of a macroscopic number of variables. In the BCS model, all the information about the system is contained in quantities depending on only two variables; the reduced one-particle density matrix \(\gamma\), i.e., a positive trace class operator on the one-particle space, and the Cooper pair (two particle) wave function \(\alpha\), which is non-zero only below the critical temperature. The GL model is yet much simpler, as it describes the system by a single function \(\psi\) of one variable only, which satisfies a non-linear second order PDE, the GL equation. This function \(\psi\) only describes macroscopic variations in the system, whereas the BCS states \(\gamma\) and \(\alpha\) exhibit both microscopic and macroscopic details. Hence GL theory represents a significant simplification as to the more complicated BCS theory. The relation of these three theories is analogous to atomic physics where quantum mechanics, Hartree-Fock theory and Thomas-Fermi theory are models of the same type of increasing simplicity. In contrast to the atomic case, where the Hartree-Fock approximation is mathematically well understood, it remains an open problem to rigorously establish the relation of the BCS model to the full many-body quantum-mechanical description.

The BCS theory may be thought of as a variational theory, which utilizes a special class of trial states known as quasi-free states. This point of view was emphasized by Leggett [15]. The mathematical aspects of this theory in the translation invariant case were studied in [5, 9, 11, 12, 13]. In this paper we study the non-translation invariant case, where weak external fields are present that vary only on the macroscopic scale. We show that close to the critical temperature \(T_{c}\), where \(\alpha\) is small, the macroscopic variations of \(\alpha\) are correctly described by the GL theory. More precisely, we assume that the microscopic scale of the system is of order \(h \ll 1\) relative to the macroscopic scale. Variations of the system on the macroscopic scale cause a relative change of the energy of order \(h^{2}\), hence the external fields should change the energy to the same order. This change is correctly described by the GL theory to leading order in \(h\) if \(\left(T_{c}-T\right) / T_{c}\) is of the order \(h^{2}\), with \(T\) the actual temperature. We also prove that the GL wave function \(\psi\) correctly describes the macroscopic behavior of the BCS state. The BCS Cooper pair wave function in this parameter regime equals
\[
\alpha(x, y)=\frac{1}{2}(\psi(h x)+\psi(h y)) \alpha_{0}(x-y)
\]
to leading order in \(h\), where \(\alpha_{0}\) is the unperturbed translation invariant pair function. Equivalently, \(\frac{1}{2}(\psi(h x)+\psi(h y))\) could be replaced by \(\psi(h(x+y) / 2)\) to leading order. In particular, \(\psi\) describes the center-of-mass motion of the BCS state. The role of \(h\) as a semiclassical parameter can be understood as follows. If one rescales the arguments to macroscopic variables and thinks of \(\alpha(\bar{x} / h, \bar{y} / h)\) as the integral kernel of an operator, it is the quantization of the semiclassical symbol \(\psi(\bar{x}) \widehat{\alpha}_{0}(p)\). It would, in fact, be the Weyl quantization if we had used the alternative center-of-mass representation. For technical reasons we found it more convenient to work with the representation (1.1).

Our approach is motivated by the work of de Gennes [6]. While de Gennes studied the emergence of the GL equation from the BCS equations, it is important for our rigorous analysis to utilize that these equations are Euler-Lagrange equations for variational problems. We give precise bounds on the lowest energy of the BCS functional and the connection of the corresponding minimizer with the GL minimizer. The exact statement of our result is given in Subsection 1.4.
1.2. The BCS Functional. We consider a macroscopic sample of a fermionic system, in \(d\) spatial dimensions, where \(1 \leq d \leq 3\). Let \(\mu \in \mathbb{R}\) denote the chemical potential and \(T>0\) the temperature of the sample. The fermions interact through a local two-body potential \(V\). In addition, they are subject to external electric and/or magnetic fields. Neutral atoms would not couple to these fields, of course, but there can be other forces, e.g., arising from rotation, with a similar mathematical description. In BCS theory the state of the system can be conveniently described in terms of a 2 × 2 operator valued matrix
\[
\Gamma=\left(\begin{array}{cc}
\gamma & \alpha \\
\bar{\alpha} & 1-\bar{\gamma}
\end{array}\right)
\]
satisfying \(0 \leq \Gamma \leq 1\) as an operator on \(L^{2}\left(\mathbb{R}^{d}\right) \oplus L^{2}\left(\mathbb{R}^{d}\right) \cong L^{2}\left(\mathbb{R}^{d}\right) \otimes \mathbb{C}^{2}\). The bar denotes complex conjugation, i.e., \(\bar{\alpha}\) has the integral kernel \(\overline{\alpha(x, y)}\). In particular, \(\Gamma\) is hermitian, implying that \(\gamma\) is hermitian and \(\alpha\) is symmetric, i.e., \(\gamma(x, y)=\overline{\gamma(y, x)}\) and \(\alpha(x, y)=\alpha(y, x)\). There are no spin variables in \(\Gamma\). The full, spin dependent Cooper pair wave function is the product of \(\alpha\) with an antisymmetric spin singlet. This is why \(\alpha\) itself is symmetric so that we obtain the antisymmetric fermionic character of the full, spin-dependent, pair wave function.

The general form of the BCS functional for the free energy of such a system is, in suitable units,
\[
\operatorname{Tr}\left[\left((-i \nabla+A(x))^{2}-\mu+W(x)\right) \gamma\right]-T S(\Gamma)+\int V(x-y)|\alpha(x, y)|^{2} d x d y .
\]
Here, \(A\) is the magnetic vector potential, and \(W\) is the external electric potential. The entropy equals
\[
S(\Gamma)=-\operatorname{Tr}[\Gamma \ln \Gamma],
\]
where the trace is now both over \(\mathbb{C}^{2}\) and \(L^{2}\left(\mathbb{R}^{3}\right)\). The BCS state of the system is a minimizer of this functional over all admissible states \(\Gamma\).

As explained in detail in [9, Appendix A], the BCS functional can be heuristically derived from the full many-body Hamiltonian via two steps of simplification. First, one considers only quasi-free states, and second one neglects the resulting direct and exchange term in the interaction energy. The latter terms are considered unimportant in the physically relevant parameter regimes [16].

We are interested in the effect of weak and slowly varying external fields, as already explained in the previous subsection. More precisely, \(A(x)\) should be replaced by \(h A(h x)\) and \(W(x)\) by \(h^{2} W(h x)\). In order to avoid having to introduce boundary conditions, we assume that the system is infinite and periodic with period \(h^{-1}\), in all \(d\) directions. In particular, \(A\) and \(W\) should be periodic. We also assume that the state \(\Gamma\) is periodic. The aim then is to calculate the free energy per unit volume.

We find it convenient to do a rescaling and use macroscopic variables instead of the microscopic ones. The rescaled BCS functional has the form
\[
\begin{aligned}
\mathcal{F}^{\mathrm{BCS}}(\Gamma):= & \operatorname{Tr}\left[\left((-i h \nabla+h A(x))^{2}-\mu+h^{2} W(x)\right) \gamma\right]-T S(\Gamma) \\
& +\int_{\mathcal{C} \times \mathbb{R}^{d}} V\left(h^{-1}(x-y)\right)|\alpha(x, y)|^{2} d x d y
\end{aligned}
\]
where \(\mathcal{C}\) denotes the unit cube \([0,1]^{d}\), and \(\operatorname{Tr}\) stands for the trace per unit volume. More precisely, if \(B\) is a periodic operator (i.e., it commutes with translations by 1 in the \(d\) coordinate directions), then \(\operatorname{Tr} B\) equals, by definition the (usual) trace of
\(\chi B\), with \(\chi\) the characteristic function of \(\mathcal{C}\). The location of the cube is obviously of no importance. It is not difficult to see that the trace per unit volume has the usual properties like cyclicity, and standard inequalities like Hölder's inequality hold. This is discussed in more detail in Section 3.

We make the following assumptions on the functions \(A, W\) and \(V\) appearing in (1.4).

Assumption 1. We assume both \(W\) and \(A\) to be periodic with period 1. We further assume that \(\widehat{W}(p)\) and \(|\widehat{A}(p)|(1+|p|)\) are summable, with \(\widehat{W}(p)\) and \(\widehat{A}(p)\) denoting the Fourier coefficients of \(W\) and \(A\), respectively. In particular, \(W\) is bounded and continuous and \(A\) is in \(C^{1}\left(\mathbb{R}^{d}\right)\).

The interaction potential \(V\) is assumed to be real-valued and reflection-symmetric, i.e., \(V(x)=V(-x)\), with \(V \in L^{p}\left(\mathbb{R}^{d}\right)\), where \(p=1\) for \(d=1, p>1\) for \(d=2\) and \(p=3 / 2\) for \(d=3\).

Our results presumably hold under slightly weaker regularity assumptions on \(W\) and \(A\). For the sake of transparency we shall not aim for the weakest possible conditions, but rather try to keep the proofs to a reasonable length.

The \(L^{p}\) assumption on \(V\) is the natural one to guarantee relative form-boundedness with respect to the Laplacian. A slower decay at infinity could possibly be accommodated. Our method also works for non-local potentials, which appear naturally in the theory of superconductivity. For simplicity, we are not aiming for the most general setting and work with Assumption 1 from now on.

We note that a periodic magnetic field \(B\), satisfying Maxwell's equation \(\nabla \cdot B=0\), can be described via a periodic vector potential \(A\) as \(B=\nabla \wedge A\) if certain flux conditions are satisfied. For \(d=2, B\) has to have zero average, while for \(d=3\) the flux through the boundaries of the unit cell has to vanish. This follows from the fact that the relevant de Rham cohomology (closed two-forms modulo exact ones) equals \(\mathbb{R}^{n(n-1) / 2}\) for the \(n\)-dimensional torus.
1.2.1. The Translation-Invariant Case. In the translation invariant case, where \(W=A=0\), it makes sense to restrict \(\mathcal{F}^{\text {BCS }}\) to translation invariant states \(\Gamma\). This is the case studied in detail in [9] \({ }^{1}\) In particular, it was shown in [9] that there is a critical temperature \(T_{c} \geq 0\) such that for \(T \geq T_{c}\), the BCS functional \(\mathcal{F}^{\text {BCS }}\) is minimized for \(\alpha=0\) and \(\gamma=\left(1+\exp \left(\left(-h^{2} \nabla^{2}-\mu\right) / T\right)\right)^{-1}\), i.e., \(\gamma\) is the one-particle density matrix of a free Fermi gas. The critical temperature \(T_{c}\) is determined by the unique value of \(T\) such that the operator
\[
K_{T}+V(x)
\]
on \(L_{\text {sym }}^{2}\left(\mathbb{R}^{d}\right)\), the reflection-symmetric square-integrable functions, has zero as its lowest eigenvalue \({ }^{2}\) Here, \(K_{T}\) denotes the operator
\[
K_{T}=\frac{-\nabla^{2}-\mu}{\tanh \left(\frac{-\nabla^{2}-\mu}{2 T}\right)} .
\]

\footnotetext{
\({ }^{1}\) The results in [9] are worked out in three dimensions, but analogous results are easily seen to hold in one and two dimensions.
\({ }^{2}\) In [9] the symmetry constraint on \(\alpha\) was not explicitly enforced. The results hold equally if one works only in the subspace of reflection symmetric functions in \(L^{2}\left(\mathbb{R}^{d}\right)\), however.
}

Note that \(K_{T}\) is monotone increasing in \(T\) and \(K_{T} \geq 2 T\). (If \(K_{0}+V=\left|-\nabla^{2}-\mu\right|+\) \(V \geq 0\), then \(T_{c}=0\).) In particular, the essential spectrum of \(K_{T}+V\) is \([2 T, \infty)\), and hence an eigenvalue at 0 is necessarily isolated.

In the following, we shall assume that \(T_{c}>0\) and that the ground state of (1.5) at \(T=T_{c}\) is non-degenerate. We emphasize that \(T_{c}\) is independent of \(h\).

Assumption 2. The potential \(V\) is such that \(T_{c}>0\) and that \(K_{T_{c}}+V\) has a non-degenerate ground state eigenvalue 0.

According to [11] this assumption is satisfied if \(\widehat{V} \leq 0\) (and not identically zero), for instance. In the case that \(V\) is invariant under rotations, the non-degeneracy assumption means that the minimizing function has angular momentum zero. We denote the eigenfunction of \(K_{T_{c}}+V\) corresponding to eigenvalue zero by \(\alpha_{0}\).
1.3. The GL Functional. Let \(\psi \in H_{\text {per }}^{1}\left(\mathbb{R}^{d}\right)\), the periodic functions in \(H_{\text {loc }}^{1}\left(\mathbb{R}^{d}\right)\). For \(\mathbb{B}_{1}\) a positive \(d \times d\) matrix, \(B_{2} \in \mathbb{R}\) and \(B_{3}>0\), the GL functional is defined as
\[
\begin{aligned}
\mathcal{E}^{\mathrm{GL}}(\psi)=\int_{\mathcal{C}} & {\left[(\overline{(-i \nabla+2 A(x)) \psi}) \cdot \mathbb{B}_{1}((-i \nabla+2 A(x)) \psi)\right.} \\
& \left.+B_{2} W(x)|\psi(x)|^{2}+B_{3}\left|1-|\psi(x)|^{2}\right|^{2}\right] d x
\end{aligned}
\]
Note the coefficient 2 in front of the vector potential \(A\). It is due to the fact that \(\psi\) describes pairs of particles, and the charge of a pair is twice the particle charge. The relevant coefficients \(\mathbb{B}_{1}, B_{2}\) and \(B_{3}\) will be calculated below from the BCS theory, see Eqs. (1.19)-(1.21). In the rotation invariant case (i.e., for radial potentials \(V\) ), the matrix \(\mathbb{B}_{1}\) is a multiple of the identity matrix.

The ground state energy of the GL functional will be denoted by
\[
E^{\mathrm{GL}}=\inf \left\{\mathcal{E}(\psi): \psi \in H_{\mathrm{per}}^{1}\left(\mathbb{R}^{d}\right)\right\} .
\]
It is not difficult to show that under our assumptions on \(A\) and \(W\), there exists a corresponding minimizer, which satisfies a second order differential equation known as the GL equation. The mathematical aspects of the GL functional have been studied extensively in the literature; see [4, 21] and references therein.
1.4. Main Results. Recall the definition of the BCS functional \(\mathcal{F}^{\text {BCS }}\) in (1.4). Recall also that admissible states \(\Gamma\) are of the form (1.2), are periodic with period 1 and with \(0 \leq \gamma \leq 1\). We define the energy \(F^{\mathrm{BCS}}(T, \mu)\) as the difference between the infimum of \(\mathcal{F}^{\text {BCS }}\) over all admissible \(\Gamma\) and the free energy of the normal state
\[
\Gamma_{0}:=\left(\begin{array}{cc}
\gamma_{0} & 0 \\
0 & 1-\bar{\gamma}_{0}
\end{array}\right)
\]
where \(\gamma_{0}=\left(1+e^{\left.\left((-i h \nabla+h A(x))^{2}+h^{2} W(x)-\mu\right) / T\right)^{-1}}\right.\). I.e.,
\[
F^{\mathrm{BCS}}(T, \mu)=\inf _{\Gamma} \mathcal{F}^{\mathrm{BCS}}(\Gamma)-\mathcal{F}^{\mathrm{BCS}}\left(\Gamma_{0}\right) .
\]
Note that \(\Gamma_{0}\) is the minimizer of the BCS functional in the absence of interactions, i.e, when \(V=0\). We have
\[
\mathcal{F}^{\mathrm{BCS}}\left(\Gamma_{0}\right)=-T \operatorname{Tr} \ln \left(1+\exp \left(-\left((-i h \nabla+h A(x))^{2}-\mu+h^{2} W(x)\right) / T\right)\right),
\]
which is \(O\left(h^{-d}\right)\) for small \(h\). The system is said to be in a superconducting (or superfluid, depending on the physical interpretation) state if \(F^{\mathrm{BCS}}<0\).

THEOREM 1. As above, let \(T_{c}>0\) denote the critical temperature in the translation invariant case, and assume Assumptions 1 and 2. Let \(D>0\). For appropriate coefficients \(\mathbb{B}_{1}, B_{2}\) and \(B_{3}\) (given in (1.19)-(1.21) below), we have, as \(h \rightarrow 0\),
\[
F^{\mathrm{BCS}}\left(T_{c}\left(1-h^{2} D\right), \mu\right)=h^{4-d}\left(E^{\mathrm{GL}}-B_{3}+e\right),
\]
with e satisfying the bounds
\[
\text { const } h \geq e \geq-e_{\mathrm{L}}:=- \text { const } \times\left\{\begin{array}{cl}
h^{1 / 3} & \text { for } d=1 \\
h^{1 / 3}[\ln (1 / h)]^{1 / 6} & \text { for } d=2 \\
h^{1 / 5} & \text { for } d=3 .
\end{array}\right.
\]

Moreover, if \(\Gamma\) is an approximate minimizer of \(\mathcal{F}^{\text {BCS }}\) at \(T=T_{c}\left(1-h^{2} D\right)\), in the sense that
\[
\mathcal{F}^{\mathrm{BCS}}(\Gamma) \leq \mathcal{F}^{\mathrm{BCS}}\left(\Gamma_{0}\right)+h^{4-d}\left(E^{\mathrm{GL}}-B_{3}+\epsilon\right)
\]
for some small \(\epsilon>0\), then the corresponding \(\alpha\) can be decomposed as
\[
\alpha=\frac{h}{2}\left(\psi(x) \widehat{\alpha}_{0}(-i h \nabla)+\widehat{\alpha}_{0}(-i h \nabla) \psi(x)\right)+\sigma
\]
with \(\mathcal{E}^{\mathrm{GL}}(\psi) \leq E^{\mathrm{GL}}+\epsilon+e_{\mathrm{L}}, \alpha_{0}\) the (appropriately normalized; see (1.18)) zeroenergy ground state of (1.5) at \(T=T_{c}\), and
\[
\int_{\mathcal{C} \times \mathbb{R}^{d}}|\sigma(x, y)|^{2} d x d y \leq \mathrm{const} \frac{h^{4-d}}{e_{\mathrm{L}}^{2}} .
\]

To appreciate the bound (1.16), note that the square of the \(L^{2}\left(\mathcal{C} \times \mathbb{R}^{d}\right)\) norm of the first term on the right side of (1.15) is of the order \(h^{2-d}\), and hence is much larger than the one of \(\sigma\) for small \(h\). Theorem 1 thus justifies the claim made in the Introduction in (1.1).

For smooth enough \(A\) and \(W\), one could also expand \(\mathcal{F}^{\text {BCS }}\left(\Gamma_{0}\right)\) in (1.11) to order \(h^{4-d}\) and thus obtain the total energy \(\inf _{\Gamma} \mathcal{F}^{\text {BCS }}(\Gamma)\) to this order. Our approach bounds directly the difference (1.10), however, and hence it is not necessary to compute \(\mathcal{F}^{\text {BCS }}\left(\Gamma_{0}\right)\) in detail, and to make the corresponding additional regularity assumptions on \(A\) and \(W\).

Our proof shows that the coefficients \(\mathbb{B}_{1}, B_{2}\) and \(B_{3}\) in the GL functional are given as follows. Recall that \(\alpha_{0}\) denotes the unique ground state of \(K_{T_{c}}+V\). It satisfies \(\alpha_{0}(x)=\alpha_{0}(-x)\), and we can take it to be real. Let \(t\) denote the Fourier transform of \(2 K_{T_{c}} \alpha_{0}=-2 V \alpha_{0}\), i.e.,
\[
t(p)=-2(2 \pi)^{-d / 2} \int_{\mathbb{R}^{d}} V(x) \alpha_{0}(x) e^{-i p \cdot x} d x
\]
We normalize it, i.e., choose the normalization of \(\alpha_{0}\), such that
\[
\int_{\mathbb{R}^{d}} t(q)^{4} \frac{g_{1}\left(\beta_{c}\left(q^{2}-\mu\right)\right)}{q^{2}-\mu} d q=\frac{D}{\beta_{c}} \int_{\mathbb{R}^{d}} t(q)^{2} \cosh ^{-2}\left(\frac{\beta_{c}}{2}\left(q^{2}-\mu\right)\right) d q,
\]
where \(\beta_{c}=1 / T_{c}, D=\left(1-T / T_{c}\right) / h^{2}\) as above, and \(g_{1}\) denotes the function
\[
g_{1}(z)=\frac{e^{2 z}-2 z e^{z}-1}{z^{2}\left(1+e^{z}\right)^{2}} .
\]
Note that \(g_{1}(z) / z>0\). Define also
\[
g_{2}(z)=\frac{2 e^{z}\left(e^{z}-1\right)}{z\left(e^{z}+1\right)^{3}}
\]
(compare with (2.6)-(2.9)). Then \(\mathbb{B}_{1}\) is the matrix with components
\[
\left(\mathbb{B}_{1}\right)_{i j}=\frac{\beta_{c}^{2}}{16} \int_{\mathbb{R}^{d}} t(q)^{2}\left(\delta_{i j} g_{1}\left(\beta_{c}\left(q^{2}-\mu\right)\right)+2 \beta_{c} q_{i} q_{j} g_{2}\left(\beta_{c}\left(q^{2}-\mu\right)\right)\right) \frac{d q}{(2 \pi)^{d}} .
\]
Note that in case \(V\) is radial, also \(\alpha_{0}\) and \(t\) are radial and thus \(B_{1}\) is proportional to the identity matrix. Moreover, \(B_{2}\) and \(B_{3}\) are given by
\[
B_{2}=\frac{\beta_{c}^{2}}{4} \int_{\mathbb{R}^{d}} t(q)^{2} g_{1}\left(\beta_{c}\left(q^{2}-\mu\right)\right) \frac{d q}{(2 \pi)^{d}}
\]
and
\[
B_{3}=\frac{\beta_{c}^{2}}{16} \int_{\mathbb{R}^{d}} t(q)^{4} \frac{g_{1}\left(\beta_{c}\left(q^{2}-\mu\right)\right)}{q^{2}-\mu} \frac{d q}{(2 \pi)^{d}},
\]
respectively. Alternatively, \(B_{3}\) could be written using the normalization (1.18). In particular, \(B_{3} /\left|B_{2}\right|\) and \(B_{3} /\left\|\mathbb{B}_{1}\right\|\) are proportional to \(D\), and hence proportional to the difference of the temperature to the critical one.

Note that \(B_{3}>0\) since \(g_{1}(z) / z>0\) for all \(z \in \mathbb{R}\). The coefficient \(B_{2}\) can, in principle, have either sign if \(\mu>0\), however. It has the same sign as the derivative of \(T_{c}\) with respect to \(\mu\). This is not surprising. The external potential plays the role of a local variation in the chemical potential. If increasing \(\mu\) increases \(T_{c}\), the pairing mechanism should be enhanced at negative values of \(W\) and the density of Cooper pairs should be largest there. If increasing \(\mu\) decreases \(T_{c}\), however, the situation is reversed.

To see that the matrix \(\mathbb{B}_{1}\) is positive, we calculate
\[
\begin{aligned}
& 2 \operatorname{Re}\left\langle\alpha_{0}\right| x_{i}\left(K_{T_{c}}+V\right) x_{j}\left|\alpha_{0}\right\rangle=\left\langle\alpha_{0}\right|\left[x_{i},\left[K_{T_{c}}, x_{j}\right]\right]\left|\alpha_{0}\right\rangle \\
& =8(2 \pi)^{d} \mathbb{B}_{1, i j}-2 \beta_{c}^{3} \int_{\mathbb{R}^{d}} t(q)^{2} q_{i} q_{j} \frac{g_{1}\left(\beta_{c}\left(q^{2}-\mu\right)\right)}{\sinh \left(\beta_{c}\left(p^{2}-\mu\right)\right.} d q .
\end{aligned}
\]
The last term on the right side defines a negative matrix, while the left side defines a positive matrix, since \(K_{T_{c}}+V \geq 0\). Hence \(\mathbb{B}_{1}\) is positive.
1.5. Outline of the paper. The structure of the remainder of this paper is as follows. In Section 2 we shall state our main semiclassical estimates. These are a crucial input to obtain the bounds in Theorem 1. The leading terms in our semiclassical expansion can, in principle, be obtained from well-known formulas in semiclassical analysis, but the standard techniques do not apply directly because we are forced to work with rather minimal regularity assumptions. We shall formulate the main results in separate theorems; see Theorems 2 and 3 below. Their proofs, which are rather lengthy, will be given in Sections 8 and 9, respectively. Some technicalities are deferred to the appendix.

Section 3 explains various inequalities for the trace per unit volume which will be used throughout the proofs. Properties of \(\alpha_{0}\), the ground state of (1.5) at \(T=T_{c}\), are derived in Section 4. It is shown that \(t\), defined in (1.17) above, is smooth and has a suitable decay at infinity. The results imply, in particular, that the coefficients (1.19)-(1.21) are well-defined and finite.

An upper bound on \(F^{\text {BCS }}\) will be derived in Section 5, using the variational principle. An important input will be the semiclassical estimates of Theorems 2 and 3.

Sections 6 and 7 contain the lower bound. In the first part, the structure of an approximate minimizer is investigated, which leads to a definition of the order
parameter \(\psi\). This structure is then a crucial input to the second part, where also the semiclassical estimates of Section 2 enter.

Throughout the proofs, \(C\) will denote various different constants. We will sometimes be sloppy and use \(C\) also for expressions that depend only on some fixed, \(h\)-independent, quantities like \(\mu, T_{c}\) or \(\|W\|_{\infty}\), for instance.

\section*{2. Semiclassical Estimates}

One of the key ingredients in the proof of Theorem 1 is semiclassical analysis. Choose a periodic function \(\psi \in H_{\text {loc }}^{2}\left(\mathbb{R}^{d}\right)\) and a sufficiently nice function \(t\) and let \(\Delta\) be the operator
\[
\Delta=-\frac{h}{2}(\psi(x) t(-i h \nabla)+t(-i h \nabla) \psi(x)) .
\]
It has the integral kernel
\[
\Delta(x, y)=-\frac{h^{1-d}}{2(2 \pi)^{d / 2}}(\psi(x)+\psi(y)) \widehat{t}\left(h^{-1}(y-x)\right) .
\]
Our convention for the Fourier transform is that \(\widehat{f}(p)=(2 \pi)^{-d / 2} \int_{\mathbb{R}^{d}} f(x) e^{-i p \cdot x} d x\). We shall assume that
\[
\partial^{\gamma} t \in L^{2 p /(p-1)}\left(\mathbb{R}^{d}\right)
\]
(with \(p\) defined in Assumption 1) and that
\[
\int_{\mathbb{R}^{d}} \frac{\left|\partial^{\gamma} t(q)\right|^{2}}{1+q^{2}} d q<\infty
\]
for all \(\gamma \in\{0,1 \ldots, 4\}^{d}\). For simplicity, we also assume that \(t\) is reflection-symmetric and real-valued. For the function \(t\) in (1.17), these assumptions are satisfied, as will be shown in Section 4.

Let \(H_{\Delta}\) be the operator
\[
H_{\Delta}=\left(\begin{array}{cc}
(-i h \nabla+h A(x))^{2}-\mu+h^{2} W(x) & \Delta \\
\bar{\Delta} & -(i h \nabla+h A(x))^{2}+\mu-h^{2} W(x)
\end{array}\right)
\]
on \(L^{2}\left(\mathbb{R}^{d}\right) \otimes \mathbb{C}^{2}\), with \(A\) and \(W\) satisfying Assumption 1. In the following, we will investigate the trace per unit volume of functions of \(H_{\Delta}\). Specifically, we are interested in the effect of the off-diagonal term \(\Delta\) in \(H_{\Delta}\), in the semiclassical regime of small \(h\).

THEOREM 2. Let
\[
f(z)=-\ln \left(1+e^{-z}\right),
\]
and define
\[
\begin{gathered}
g_{0}(z)=\frac{f^{\prime}(-z)-f^{\prime}(z)}{z}=\frac{\tanh \left(\frac{1}{2} z\right)}{z}, \\
g_{1}(z)=-g_{0}^{\prime}(z)=\frac{f^{\prime}(-z)-f^{\prime}(z)}{z^{2}}+\frac{f^{\prime \prime}(-z)+f^{\prime \prime}(z)}{z}=\frac{e^{2 z}-2 z e^{z}-1}{z^{2}\left(1+e^{z}\right)^{2}}
\end{gathered}
\]
and
\[
g_{2}(z)=g_{1}^{\prime}(z)+\frac{2}{z} g_{1}(z)=\frac{f^{\prime \prime \prime}(z)-f^{\prime \prime \prime}(-z)}{z}=\frac{2 e^{z}\left(e^{z}-1\right)}{z\left(e^{z}+1\right)^{3}} .
\]

Then, for any \(\beta>0\), the diagonal entries of the 2 × 2 matrix-valued operator \(f\left(\beta H_{\Delta}\right)-f\left(\beta H_{0}\right)\) are locally trace class, and the sum of their traces per unit volume equals
\[
\begin{aligned}
\frac{h^{d}}{\beta} \operatorname{Tr}\left[f\left(\beta H_{\Delta}\right)-f\left(\beta H_{0}\right)\right]= & h^{2} E_{1}+h^{4} E_{2}+O\left(h^{5}\right)\left(\|\psi\|_{H^{1}(\mathcal{C})}^{4}+\|\psi\|_{H^{1}(\mathcal{C})}^{2}\right) \\
& +O\left(h^{6}\right)\left(\|\psi\|_{H^{1}(\mathcal{C})}^{6}+\|\psi\|_{H^{2}(\mathcal{C})}^{2}\right)
\end{aligned}
\]
where
\[
E_{1}=-\frac{\beta}{2}\|\psi\|_{2}^{2} \int_{\mathbb{R}^{d}} t(q)^{2} g_{0}\left(\beta\left(q^{2}-\mu\right)\right) \frac{d q}{(2 \pi)^{d}}
\]
and
\[
\begin{aligned}
E_{2}= & -\frac{\beta}{8} \sum_{j, k=1}^{d}\left\langle\partial_{j} \psi \mid \partial_{k} \psi\right\rangle \int_{\mathbb{R}^{d}} t(q)\left[\partial_{j} \partial_{k} t\right](q) g_{0}\left(\beta\left(q^{2}-\mu\right)\right) \frac{d q}{(2 \pi)^{d}} \\
& +\frac{\beta^{2}}{8} \sum_{j, k=1}^{d}\left\langle\left(\partial_{j}+2 i A_{j}\right) \psi \mid\left(\partial_{k}+2 i A_{k}\right) \psi\right\rangle \\
& \quad \times \int_{\mathbb{R}^{d}} t(q)^{2}\left(\delta_{j k} g_{1}\left(\beta\left(q^{2}-\mu\right)\right)+2 \beta q_{j} q_{k} g_{2}\left(\beta\left(q^{2}-\mu\right)\right)\right) \frac{d q}{(2 \pi)^{d}} \\
& +\frac{\beta^{2}}{2}\langle\psi| W|\psi\rangle \int_{\mathbb{R}^{d}} t(q)^{2} g_{1}\left(\beta\left(q^{2}-\mu\right)\right) \frac{d q}{(2 \pi)^{d}} \\
& +\frac{\beta^{2}}{8}\|\psi\|_{4}^{4} \int_{\mathbb{R}^{d}} t(q)^{4} \frac{g_{1}\left(\beta\left(q^{2}-\mu\right)\right)}{q^{2}-\mu} \frac{d q}{(2 \pi)^{d}}
\end{aligned}
\]
The error terms in (2.10) of order \(h^{5}\) and \(h^{6}\) are bounded uniformly in \(\beta\) for \(\beta\) in compact intervals in \((0, \infty)\). They depend on \(t\) only via bounds on the expressions (2.3) and (2.4).

Here, we use the short-hand notation \(\|\psi\|_{p}\) for the norm on \(L^{p}(\mathcal{C})\). Likewise, \(\langle\cdot \mid \cdot\rangle\) denotes the inner product on \(L^{2}(\mathcal{C})\).

In general, the operator \(f\left(\beta H_{\Delta}\right)-f\left(\beta H_{0}\right)\) will not be trace class under our assumptions on \(t\) and \(\psi\). Hence the trace in (2.10) has to be suitably understood as the sum of the traces of the diagonal entries. This issue is further discussed in Section 5.

The expressions \(E_{1}\) and \(E_{2}\) are the first two non-vanishing terms in a semiclassical expansion of the left side of (2.10). They can be obtained, in principle, from well-known formulas in semiclassical analysis [14, 20]. The standard techniques are not directly applicable in our case, however. This has to do, on the one hand, with our rather minimal regularity assumptions on \(W, A, \psi\) and \(t\) and, on the other hand, with the fact that we are working with the trace per unit volume of an infinite, periodic system.

The proof of Theorem 2 will be given in Section 8. As the proof shows, the theorem holds for a larger class of functions \(f\), satisfying appropriate smoothness and decay assumptions.

Our second semiclassical estimate concerns the upper off-diagonal term of
\[
\Gamma_{\Delta}=\frac{1}{1+e^{\beta H_{\Delta}}},
\]
which we shall denote by \(\alpha_{\Delta}\). We shall be interested in its \(H^{1}\) norm. In general, we define the \(H^{1}\) norm of a periodic operator \(O\) by
\[
\|O\|_{H^{1}}^{2}=\operatorname{Tr}\left[O^{\dagger}\left(1-h^{2} \nabla^{2}\right) O\right] .
\]
In other words, \(\|O\|_{H^{1}}^{2}=\|O\|_{2}^{2}+h^{2}\|\nabla O\|_{2}^{2}\). Note that this definition is not symmetric, i.e., \(\|O\|_{H^{1}} \neq\left\|O^{\dagger}\right\|_{H^{1}}\) in general.

Given \(t\) as above, let us define the function
\[
\varphi(p)=\frac{\beta}{2} g_{0}\left(\beta\left(p^{2}-\mu\right)\right) t(p) .
\]
THEOREM 3. With \(\alpha_{\Delta}\) denoting the upper off-diagonal entry of \(\Gamma_{\Delta}\) in (2.13), we have
\[
\left\|\alpha_{\Delta}-\frac{h}{2}(\psi(x) \varphi(-i h \nabla)+\varphi(-i h \nabla) \psi(x))\right\|_{H^{1}} \leq C h^{3-d / 2}\|\psi\|_{H^{2}(\mathcal{C})} .
\]

The proof of this theorem will be given in Section 9.

\section*{3. Preliminaries}

In this section we collect a few useful facts about the trace per unit volume. In particular, we recall the general form of Hölder's inequality and Klein's inequality, both of which will be used several times in the proofs below.

Let \(A\) and \(B\) be bounded periodic operators on either \(L^{2}\left(\mathbb{R}^{d}\right)\) or \(L^{2}\left(\mathbb{R}^{d} ; \mathbb{C}^{2}\right)\), i.e., operators that commute with translations by a unit length in any of the \(d\) coordinate directions. The trace per unit volume of \(A\) is simply defined as the trace of \(\chi A \chi\), where \(\chi\) is the characteristic functions of a unit cube, i.e., the projection onto functions supported in this cube. Obviously, the location of the cube is irrelevant. For \(p \geq 1\) we also denote the \(p\)-norm of \(A\) by
\[
\|A\|_{p}=\left(\operatorname{Tr}\left(A^{\dagger} A\right)^{p / 2}\right)^{1 / p} .
\]
Here and in the remainder of this paper, Tr denotes the trace per unit volume. We also use the notation \(\|A\|_{\infty}\) for the standard operator norm.

For any \(1 \leq p \leq \infty\), the triangle inequality
\[
\|A+B\|_{p} \leq\|A\|_{p}+\|B\|_{p}
\]
holds. For \(1 / r+1 / s=1 / p, 1 \leq r, s, p \leq \infty\), we have the general Hölder inequality
\[
\|A B\|_{p} \leq\|A\|_{r}\|B\|_{s} .
\]
Moreover, if \(f: \mathbb{R} \times \mathbb{R} \rightarrow \mathbb{R}_{+}\)is a non-negative function of the form \(f(x, y)=\) \(\sum_{i} g_{i}(x) h_{i}(y)\), then Klein's inequality
\[
\operatorname{Tr} f(A, B):=\sum_{i} \operatorname{Tr} g_{i}(A) h_{i}(B) \geq 0
\]
holds for self-adjoint \(A\) and \(B\).
Inequalities (3.2)-(3.4) are well-known in the case of standard traces, see 22 and [23]. They extend to the periodic case via the Floquet decomposition [19, Sect. XIII.16]. Specifically,
\[
A \cong \int_{[0,2 \pi]^{d}}^{\oplus} A^{\xi} \frac{d \xi}{(2 \pi)^{d}}
\]
with \(A^{\xi}\) operating on \(L^{2}(\mathcal{C})\), and \(\cong\) denotes unitary equivalence. The trace per unit volume equals
\[
\operatorname{Tr} A=\int_{[0,2 \pi]^{d}} \operatorname{Tr}_{L^{2}(\mathcal{C})} A^{\xi} \frac{d \xi}{(2 \pi)^{d}}
\]
The inequalities (3.2)-(3.4) then easily follow from the standard ones using that
\[
(A B)^{\xi}=A^{\xi} B^{\xi}
\]
and that \(g(A)^{\xi}=g\left(A^{\xi}\right)\) for appropriate functions \(g\) and self-adjoint \(A\).
One also checks that
\[
|\operatorname{Tr} A| \leq\|A\|_{1} .
\]
By induction, if follows from (3.3) that
\[
\left|\operatorname{Tr} A_{1} A_{2} \cdots A_{n}\right| \leq\left\|A_{1} A_{2} \cdots A_{n}\right\|_{1} \leq \prod_{i=1}^{n}\left\|A_{i}\right\|_{p_{i}},
\]
where \(1 \leq p_{i} \leq \infty\) and \(\sum_{i} p_{i}^{-1}=1\).
Note that while the local trace norms introduced here share many properties with the usual Schatten norms, they are not monotone decreasing in \(p\). For instance, if \(A^{\xi}\) is a rank one operator (whose norm is not independent of \(\xi\) ) then the norm \(\|A\|_{p}\) is actually increasing in \(p\). In particular, the finiteness of the \(p\)-norm does not, in general, imply finiteness of the \(q\)-norm for \(q>p\).

In the proofs below we need one more inequality that generalizes an inequality by Lieb and Thirring to the case of the trace per unit volume (see, e.g., [18, Sect. 4.5]. If \(A\) and \(B\) are periodic operators and \(p \geq 2\), then
\[
\|A B\|_{p}^{p}=\operatorname{Tr}|A B|^{p}=\operatorname{Tr}\left(\left|B^{\dagger} \| A\right|^{2}\left|B^{\dagger}\right|\right)^{p / 2} \leq \operatorname{Tr}\left|B^{\dagger}\right|^{p / 2}|A|^{p}\left|B^{\dagger}\right|^{p / 2} .
\]
Again, the proof follows from the standard one using the Floquet decomposition. In the special case that \(A\) is a multiplication by a periodic function \(a(x)\) and \(B\) is multiplication in Fourier space, i.e., \(B=b(-i \nabla)\), (3.10) reads
\[
\|a(x) b(-i \nabla)\|_{p} \leq(2 \pi)^{-d / p}\|a\|_{L^{p}(\mathcal{C})}\|b\|_{L^{p}\left(\mathbb{R}^{d}\right)} .
\]

\section*{4. Properties of \(\alpha_{0}\)}

Recall the definition of \(K_{T}\) in (1.6), and recall that \(\alpha_{0}\) denotes the eigenfunction of \(K_{T_{c}}+V\) corresponding to the eigenvalue zero, which we assume to be simple. We assume that \(T_{c}>0\), and that \(V \in L^{p}\left(\mathbb{R}^{d}\right)\), with \(p=1\) for \(d=1, p>1\) for \(d=2\) and \(p=3 / 2\) for \(d=3\). There is no parameter \(h\) in the definition of \(K_{T}\); in other words, \(h=1\) in this section.

Proposition 1.
\[
e^{\kappa|x|} \sqrt{|V|} \alpha_{0} \in L^{2}\left(\mathbb{R}^{d}\right)
\]
for any \(\kappa<\kappa_{c}:=\operatorname{Im} \sqrt{\mu+i \pi T_{c}}\).
In three dimensions, this proposition also holds for \(\kappa=\kappa_{c}\), in fact.
The key to prove Proposition 1 is to estimate the integral kernel of \(K_{T}^{-1}\). It turns out to have the same behavior as the one for \(\left(-\nabla^{2}+\kappa_{c}^{2}\right)^{-1}\), both at the origin and at infinity. Hence we find it convenient to state our bound in terms of \(G(x-y ; \lambda)\), the Green's function of \(-\nabla^{2}-\lambda\) for \(\lambda \in \mathbb{C} \backslash \mathbb{R}_{+}\). Note that \(G(x, \lambda)>0\) for \(\lambda<0\).

Lemma 1. For some constant \(C_{\mu / T}\) depending on \(\mu / T\), the integral kernel of \(K_{T}^{-1}\) satisfies
\[
\left|K_{T}^{-1}(x-y)\right| \leq C_{\mu / T} G\left(x-y ;-(\operatorname{Im} \sqrt{\mu+i \pi T})^{2}\right) .
\]
Proof. We start with the series representation
\[
\frac{\tanh z}{z}=\sum_{n=1}^{\infty} \frac{2}{\left(n-\frac{1}{2}\right)^{2} \pi^{2}+z^{2}}
\]
which implies that
\[
K_{T}^{-1}=\sum_{n=1}^{\infty} \frac{4 T}{\left(n-\frac{1}{2}\right)^{2}(2 \pi T)^{2}+\left(-\nabla^{2}-\mu\right)^{2}} .
\]
We can rewrite this as
\[
K_{T}^{-1}=\frac{2}{\pi} \sum_{n=1}^{\infty} \frac{1}{n-\frac{1}{2}} \operatorname{Im} \frac{1}{-\nabla^{2}-\mu-i\left(n-\frac{1}{2}\right) 2 \pi T}
\]
Hence
\[
K_{T}^{-1}(x-y)=\frac{2}{\pi} \sum_{n=1}^{\infty} \frac{1}{n-\frac{1}{2}} \operatorname{Im} G\left(x-y ; \mu+i\left(n-\frac{1}{2}\right) 2 \pi T\right) .
\]
The result now follows easily using the explicit behavior of the Green's function \(G\) at 0 and at infinity. \(\square\)

Lemma 2. Let \(L\) be an integral operator with integral kernel bounded as
\[
|L(x, y)| \leq A e^{-\kappa|x-y|} G(x-y ;-e)
\]
for \(\kappa>0\) and \(e>0\) (or \(e \geq 0\) in \(d=3\) ). Then there is a finite constant \(C_{p, d}\) such that for any \(U_{1}, U_{2} \in L^{2 p}\left(\mathbb{R}^{d}\right)\)
\[
\left\|e^{\kappa|x|} U_{1} L U_{2} e^{-\kappa|x|}\right\| \leq A C_{p, d} e^{d /(2 p)-1}\left\|U_{1}\right\|_{2 p}\left\|U_{2}\right\|_{2 p}
\]
where \(p \geq 1\) in \(d=1, p>1\) in \(d=2\) and \(p \geq 3 / 2\) in \(d=3\).
Proof. For \(\psi \in L^{2}\left(\mathbb{R}^{d}\right)\),
\[
\begin{aligned}
& \left\|e^{\kappa|x|} U_{1} L U_{2} e^{-\kappa|x|} \psi\right\|_{2}^{2} \\
& \leq \int_{\mathbb{R}^{3 d}}|\psi(y)| e^{-\kappa|y|}\left|U_{2}(y)\right||L(x, y)|\left|U_{1}(x)\right|^{2} e^{2 \kappa|x|} \\
& \quad \times\left|L\left(x, y^{\prime}\right)\right|\left|U_{2}\left(y^{\prime}\right)\right| e^{-\kappa\left|y^{\prime}\right|}\left|\psi\left(y^{\prime}\right)\right| d y d y^{\prime} d x \\
& \leq A^{2} \int_{\mathbb{R}^{3 d}}|\psi(y)|\left|U_{2}(y)\right| G(x-y ;-e)\left|U_{1}(x)\right|^{2} G\left(x-y^{\prime} ;-e\right)\left|U_{2}\left(y^{\prime}\right)\right|\left|\psi\left(y^{\prime}\right)\right| d y d y^{\prime} d x \\
& =A^{2}\left\|| U _ { 1 } | ( - \nabla ^ { 2 } + e ) ^ { - 1 } \left|U_{2}\|\psi \mid\|_{2}^{2}\right.\right.
\end{aligned}
\]
where we used the triangle inequality \(2|x|-|y|-\left|y^{\prime}\right| \leq|x-y|+\left|x-y^{\prime}\right|\). The result now follows from the fact that the operator norm of \(\left|U_{1}\right|\left(-\nabla^{2}+e\right)^{-1}\left|U_{2}\right|\) is bounded by a constant times \(e^{d /(2 p)-1}\left\|U_{1}\right\|_{2 p}\left\|U_{2}\right\|_{2 p}\), as can be seen by an application of the Hausdorff-Young inequality (for \(e>0\) ) or the Hardy-Littlewood-Sobolev inequality (for \(e=0\) and \(d=3\) ) and Hölder's inequality. \(\square\)

Proof of Proposition 1. The function \(\phi=\sqrt{|V|} \alpha_{0}\) is in \(L^{2}\left(\mathbb{R}^{d}\right)\) (because of the relative form-boundedness of \(V\) ) and satisfies
\[
\phi=-\sqrt{|V|} \frac{1}{K_{T_{c}}} \sqrt{V} \phi,
\]
where \(\sqrt{V}:=V / \sqrt{|V|}\). For given \(R>0\), we decompose \(\phi=\phi_{1}+\phi_{2}\), where \(\phi_{2}=\phi \chi_{\{|x|>R\}}\). Introducing \(U_{1}=-\chi_{\{|x|>R\}} \sqrt{|V|}\) and \(U_{2}=\chi_{\{|x|>R\}} \sqrt{V}\), we have
\[
\phi_{2}=U_{1} \frac{1}{K_{T_{c}}} U_{2} \phi_{2}+f
\]
where
\[
f=U_{1} \frac{1}{K_{T_{c}}} \sqrt{V} \phi_{1} .
\]

We shall now use that the Green's function of the Laplacian has the property
\[
G\left(x-y ;-\kappa^{2}\right) \leq C_{\epsilon / \kappa} e^{-(\kappa-e)|x-y|} G\left(x-y ;-e^{2}\right)
\]
for \(0<e \leq \kappa\). In combination with Lemma 1 and Lemma 2, this implies that for \(\kappa<\kappa_{c}\), the operator
\[
e^{\kappa|x|} U_{1} \frac{1}{K_{T_{c}}} \sqrt{V} e^{-\kappa|x|}
\]
is bounded. Since \(e^{\kappa|x|}\left|\phi_{1}\right| \leq e^{\kappa R}\left|\phi_{1}\right|\), we conclude that \(e^{\kappa|x|} f \in L^{2}\left(\mathbb{R}^{d}\right)\). Similarly, we observe that
\[
\left\|e^{\kappa|x|} U_{1} \frac{1}{K_{T_{c}}} U_{2} e^{-\kappa|x|}\right\| \leq C\left\|V \chi_{\{|x|>R\}}\right\|_{p},
\]
with \(p\) as in Assumption 1. The latter expression is less than one for \(R\) large enough. Hence
\[
e^{\kappa|x|} \phi_{2}=\left(1-e^{\kappa|x|} U_{1} \frac{1}{K_{T_{c}}} U_{2} e^{-\kappa|x|}\right)^{-1} e^{\kappa|x|} f
\]
is an element of \(L^{2}\left(\mathbb{R}^{d}\right)\). Since obviously also \(e^{\kappa|x|} \phi_{1} \in L^{2}\left(\mathbb{R}^{d}\right)\), this concludes the proof. \(\square\)

We shall use the result of Proposition 1 in the following way. Recall that \(t\) was defined in (1.17) as twice the Fourier transform of \(K_{T_{c}} \alpha_{0}=-V \alpha_{0}\). The following proposition collects all the regularity properties of \(t\) and \(\alpha_{0}\) that we shall need below.

Proposition 2. The function \(t\) in (1.17), together with all its derivatives, is a function in \(L^{q}\left(\mathbb{R}^{d}\right)\), with \(q=2 p /(p-1)\), i.e., \(q=\infty\) for \(d=1,2<q<\infty\) for \(d=2\) and \(q=6\) for \(d=3\). We also have that
\[
\int_{\mathbb{R}^{d}} \frac{\left|\partial^{\gamma} t(p)\right|^{2}}{1+p^{2}} d p=4\left\langle x^{\gamma} \sqrt{|V|} \alpha_{0}\right| \sqrt{V} \frac{1}{1-\nabla^{2}} \sqrt{V}\left|x^{\gamma} \sqrt{|V|} \alpha_{0}\right\rangle<\infty
\]
and that \(\int_{\mathbb{R}^{d}}\left(\left|x^{\gamma} \nabla \alpha_{0}(x)\right|^{2}+\left|x^{\gamma} \alpha_{0}(x)\right|^{2}\right) d x<\infty\) for all \(\gamma \in \mathbb{N}_{0}^{d}\).
Proof. The \(L^{q}\) property follows easily from the Hausdorff-Young [17, Thm. 5.7] and Hölder inequality,
\[
\left\|\partial^{\gamma} t\right\|_{2 p /(p-1)} \leq 2\left\|x^{\gamma} V \alpha_{0}\right\|_{2 p /(p+1)} \leq 2\|V\|_{p}^{1 / 2}\left\|x^{\gamma} \sqrt{|V|} \alpha_{0}\right\|_{2},
\]
using Proposition 1 and our assumption that \(V \in L^{p}\).

The boundedness of (4.17) follows again from Proposition 1 and the fact that the operator on the right side is bounded by our assumption on \(V\). Finally, the last statement follows easily from (4.17) writing the integral in Fourier space and using that \(\widehat{\alpha}_{0}(p)=t(p) /\left(2 K_{T_{c}}(p)\right)\), where \(K_{T_{c}}(p)\) denotes the function obtained by replacing \(-\nabla^{2}\) by \(p^{2}\) in (1.6). \(\square\)

For \(d=3\), one could even drop the 1 in \(1-\nabla^{2}\) and \(1+p^{2}\) in (4.17); boundedness of the operator follows from the Hardy-Littlewood-Sobolev inequality.

\section*{5. Proof of Theorem 1: Upper Bound}

In this section, we shall prove the upper bound in Theorem 1 i.e., we shall show that \(e \leq C h\) with \(e\) defined in (1.12). We shall denote \(\beta=1 / T\) and \(\beta_{c}=1 / T_{c}\). Recall that \(\beta_{c} / \beta=1-h^{2} D\) with \(D>0\).

By definition, \(F^{\mathrm{BCS}}(T, \mu) \leq \mathcal{F}^{\mathrm{BCS}}(\Gamma)-\mathcal{F}^{\mathrm{BCS}}\left(\Gamma_{0}\right)\) for any admissible state \(\Gamma\). As a trial state, we use
\[
\Gamma_{\Delta}=\left(\begin{array}{cc}
\gamma_{\Delta} & \alpha_{\Delta} \\
\bar{\alpha}_{\Delta} & 1-\bar{\gamma}_{\Delta}
\end{array}\right)=\frac{1}{1+e^{\beta H_{\Delta}}}
\]
where \(H_{\Delta}\) is given in (2.5) with \(\Delta\) as in (2.1). Note that \(\Gamma_{0}\), defined in (1.9), indeed corresponds to setting \(\Delta=0\) in (5.1). For \(t\), we choose (1.17), which is reflection symmetric and can be taken to be real. We normalize it such that (1.18) holds. The integral kernel of \(\Delta\) is then given by
\[
\Delta(x, y)=\frac{h^{1-d}}{(2 \pi)^{d / 2}}(\psi(x)+\psi(y)) V\left(h^{-1}(x-y)\right) \alpha_{0}\left(h^{-1}(x-y)\right) .
\]

Note that \(H_{\Delta}\) is unitarily equivalent to \(-\bar{H}_{\Delta}\),
\[
U H_{\Delta} U^{\dagger}=-\bar{H}_{\Delta} \quad \text { with } \quad U=\left(\begin{array}{cc}
0 & 1 \\
-1 & 0
\end{array}\right) .
\]
Hence also \(U \Gamma_{\Delta} U^{\dagger}=1-\bar{\Gamma}_{\Delta}\) and, in particular,
\[
S\left(\Gamma_{\Delta}\right)=-\frac{1}{2} \operatorname{Tr}\left[\Gamma_{\Delta} \ln \Gamma_{\Delta}+\left(1-\Gamma_{\Delta}\right) \ln \left(1-\Gamma_{\Delta}\right)\right] .
\]
A simple calculation shows that
\[
\begin{aligned}
& \Gamma_{\Delta} \ln \Gamma_{\Delta}+\left(1-\Gamma_{\Delta}\right) \ln \left(1-\Gamma_{\Delta}\right)-\Gamma_{0} \ln \Gamma_{0}-\left(1-\Gamma_{0}\right) \ln \left(1-\Gamma_{0}\right) \\
& =-\beta H_{\Delta} \Gamma_{\Delta}+\beta H_{0} \Gamma_{0}-\ln \left(1+e^{-\beta H_{\Delta}}\right)+\ln \left(1+e^{-\beta H_{0}}\right) .
\end{aligned}
\]
Moreover,
\[
H_{\Delta} \Gamma_{\Delta}-H_{0} \Gamma_{0}=\left(\begin{array}{cc}
k\left(\gamma_{\Delta}-\gamma_{0}\right)+\Delta \bar{\alpha}_{\Delta} & k \alpha_{\Delta}+\Delta\left(1-\bar{\gamma}_{\Delta}\right) \\
\bar{\Delta} \gamma_{\Delta}+\bar{k} \bar{\alpha}_{\Delta} & \bar{k}\left(\bar{\gamma}_{\Delta}-\bar{\gamma}_{0}\right)+\bar{\Delta} \alpha_{\Delta}
\end{array}\right)
\]
where \(k\) denotes the left upper entry of \(H_{\Delta}\) (and \(H_{0}\) ). From (1.4) and (5.4)-(5.6) we conclude that
\[
\begin{aligned}
& \mathcal{F}^{\mathrm{BCS}}\left(\Gamma_{\Delta}\right)-\mathcal{F}^{\mathrm{BCS}}\left(\Gamma_{0}\right) \\
&=-\frac{1}{2 \beta} \operatorname{Tr}\left[\ln \left(1+e^{-\beta H_{\Delta}}\right)-\ln \left(1+e^{-\beta H_{0}}\right)\right] \\
&-h^{2-2 d} \int_{\mathcal{C} \times \mathbb{R}^{d}} V\left(\frac{x-y}{h}\right)\left|\frac{1}{2}(\psi(x)+\psi(y)) \alpha_{0}\left(\frac{x-y}{h}\right)\right|^{2} \frac{d x d y}{(2 \pi)^{d}} \\
&+\int_{\mathcal{C} \times \mathbb{R}^{d}} V\left(\frac{x-y}{h}\right)\left|\frac{h^{1-d}}{2(2 \pi)^{d / 2}}(\psi(x)+\psi(y)) \alpha_{0}\left(\frac{x-y}{h}\right)-\alpha_{\Delta}(x, y)\right|^{2} d x d y
\end{aligned}
\]
where the Tr in the first term on the right side has to be understood as the sum of the traces per unit volume of the diagonal entries of the \(2 \times 2\) matrix-valued operator. In general, the operator \(\ln \left(1+e^{-\beta H_{\Delta}}\right)-\ln \left(1+e^{-\beta H_{0}}\right)\) is not trace class if \(\Delta\) is not, as can be seen from (5.5)-(5.6). In the evaluation of \(\mathcal{F}^{\mathrm{BCS}}\left(\Gamma_{\Delta}\right)-\mathcal{F}^{\mathrm{BCS}}\left(\Gamma_{0}\right)\) only the diagonal terms of (5.6) enter, however.

The first term on the right side of (5.7) was calculated in Theorem 2 above. Since \(\beta=\beta_{c}+O\left(h^{2}\right)\), we can replace \(\beta\) by \(\beta_{c}\) in all the terms of order \(h^{4}\), yielding an error of order \(h^{6}\). For the term of order \(h^{2}\), we obtain
\[
\begin{aligned}
& h^{2} \beta \int_{\mathbb{R}^{d}} t(q)^{2} g_{0}\left(\beta\left(q^{2}-\mu\right)\right) d q \\
& =h^{2} \beta_{c} \int_{\mathbb{R}^{d}} t(q)^{2} g_{0}\left(\beta_{c}\left(q^{2}-\mu\right)\right) d q \\
& \quad+h^{4} \beta_{c} D \int_{\mathbb{R}^{d}} t(q)^{2}\left(g_{0}\left(\beta_{c}\left(q^{2}-\mu\right)\right)-\beta_{c}\left(q^{2}-\mu\right) g_{1}\left(\beta_{c}\left(q^{2}-\mu\right)\right)\right) d q+O\left(h^{6}\right)
\end{aligned}
\]
where \(D=\left(T_{c}-T\right) /\left(h^{2} T_{c}\right)\). The term in the last line of order \(h^{4}\) equals
\[
\frac{h^{4} \beta_{c}}{2} D \int_{\mathbb{R}^{d}} t(q)^{2} \cosh ^{-2}\left(\frac{1}{2} \beta_{c}\left(q^{2}-\mu\right)\right) d q=\frac{h^{4} \beta_{c}^{2}}{2} \int_{\mathbb{R}^{d}} t(q)^{4} \frac{g_{1}\left(\beta_{c}\left(q^{2}-\mu\right)\right)}{q^{2}-\mu} d q
\]
according to our normalization (1.18).
The second term on the right side of (5.7) can be rewritten as
\[
\begin{aligned}
& -h^{2(1-d)} \int_{\mathbb{R}^{d} \times \mathcal{C}} V\left(h^{-1}(x-y)\right)\left|\frac{1}{2}(\psi(x)+\psi(y)) \alpha_{0}\left(h^{-1}(x-y)\right)\right|^{2} d x d y \\
& =-h^{2-d} \sum_{p \in(2 \pi \mathbb{Z})^{d}}|\widehat{\psi}(p)|^{2} \int_{\mathbb{R}^{d}} V(x)\left|\alpha_{0}(x)\right|^{2} \cos ^{2}\left(\frac{h}{2} p \cdot x\right) d x \\
& =\frac{h^{2-d} \beta_{c}}{16} \sum_{p}|\widehat{\psi}(p)|^{2} \int_{\mathbb{R}^{d}} t(q) g_{0}\left(\beta_{c}\left(q^{2}-\mu\right)\right)(2 t(q)+t(q-h p)+t(q+h p)) d q .
\end{aligned}
\]
By writing
\[
\begin{aligned}
& 2 t(q)+t(q-h p)+t(q+h p) \\
& =4 t(q)+h^{2}\left[(p \cdot \nabla)^{2} t\right](q)+\frac{h^{4}}{6} \int_{-1}^{1}\left[(p \cdot \nabla)^{4} t\right](q+s h p)(1-|s|)^{3} d s
\end{aligned}
\]
we observe that (5.10) equals
\[
\begin{aligned}
& \frac{h^{2-d} \beta_{c}}{4}\|\psi\|_{2}^{2} \int_{\mathbb{R}^{d}} t(q)^{2} g_{0}\left(\beta_{c}\left(q^{2}-\mu\right)\right) d q \\
& +\frac{h^{4-d} \beta_{c}}{16} \sum_{i, j=1}^{d}\left\langle\partial_{i} \psi \mid \partial_{j} \psi\right\rangle \int_{\mathbb{R}^{d}} t(q)\left[\partial_{i} \partial_{j} t\right](q) g_{0}\left(\beta_{c}\left(q^{2}-\mu\right)\right) d q+O\left(h^{6-d}\right),
\end{aligned}
\]
where the error term is bounded by
\[
C h^{6-d}\|\psi\|_{H^{2}}^{2} \int_{\mathbb{R}^{d}}\left|V(x) \| \alpha_{0}(x)\right|^{2}|x|^{4} d x
\]
The latter integral was shown to be finite in Proposition 1.
If \(V \leq 0\), the last term in (5.7) can be dropped for an upper bound, but we do not need to make this assumption. Since \(V\) is relatively bounded with respect to the Laplacian, we can bound the term by an appropriate \(H^{1}\) norm. Recall the definition of the \(H^{1}\) norm of a periodic operator in (2.14). For general periodic operators \(O\), we have the bound
\[
\begin{aligned}
& \left.\left|\int_{\mathcal{C} \times \mathbb{R}^{d}} V\left(h^{-1}(x-y)\right)\right| O(x, y)\right|^{2} d x d y \mid \\
& \leq\left\|\left(1-h^{2} \nabla^{2}\right)^{-1 / 2} V\left(h^{-1}(\cdot-y)\right)\left(1-h^{2} \nabla^{2}\right)^{-1 / 2}\right\|\|O\|_{H^{1}}^{2} \\
& =\left\|\left(1-\nabla^{2}\right)^{-1 / 2} V(\cdot)\left(1-\nabla^{2}\right)^{-1 / 2}\right\|\|O\|_{H^{1}}^{2} .
\end{aligned}
\]
The operator in question can be written as
\[
O=\alpha_{\Delta}-\frac{h}{2}\left(\psi(x) \widehat{\alpha}_{0}(-i h \nabla)+\widehat{\alpha}_{0}(-i h \nabla) \psi(x)\right) .
\]
Recall the definition of \(\varphi\) in (2.15). It equals \(\widehat{\alpha}_{0}\) for \(\beta=\beta_{c}\). Hence
\[
\begin{aligned}
O= & \alpha_{\Delta}-\frac{h}{2}(\psi(x) \varphi(-i h \nabla)+\varphi(-i h \nabla) \psi(x)) \\
& +\frac{h}{4}(\psi(x) \eta(-i h \nabla)+\eta(-i h \nabla) \psi(x)),
\end{aligned}
\]
with
\[
\eta(q)=\left(\beta g_{0}\left(\beta\left(q^{2}-\mu\right)\right)-\beta_{c} g_{0}\left(\beta_{c}\left(q^{2}-\mu\right)\right)\right) t(q) .
\]
For the term in the first line of (5.16), we can apply Theorem 3 to bound its \(H^{1}\) norm by \(C h^{3-d / 2}\|\psi\|_{H^{2}}\). The \(H^{1}\) norm of the term in the second line of (5.16) can be bounded by
\[
C h^{1-d / 2}\|\psi\|_{H^{1}}\left(\int_{\mathbb{R}^{d}}|\eta(q)|^{2}\left(1+q^{2}\right) d q\right)^{1 / 2} .
\]
It is easy to see that \(|\eta(q)| \leq C\left(\beta-\beta_{c}\right)|t(q)| /\left(1+q^{2}\right)\), hence (5.18) is bounded by \(C h^{3-d / 2}\|\psi\|_{H^{1}}\).

For \(\psi\), we shall take a minimizer of the GL functional (1.7). Under our Assumption 2 on \(W\) and \(A\), it is easily seen to be in \(H^{2}\). For this choice of \(\psi\), we thus have
\[
F^{\mathrm{BCS}}\left(T_{c}\left(1-h^{2} D\right), \mu\right) \leq \mathcal{F}^{\mathrm{BCS}}\left(\Gamma_{\Delta}\right)-F^{\mathrm{BCS}}\left(\Gamma_{0}\right) \leq h^{4-d}\left(E^{\mathrm{GL}}-B_{3}+C h\right)
\]
for small \(h\). This completes the proof of the upper bound.

\section*{6. Proof of Theorem 1: Lower Bound, Part A}

Our proof of the lower bound on \(F^{\text {BCS }}(T, \mu)\) in Theorem 1 consists of two main parts. The goal of this first part is to show the following. Let again \(\Gamma_{0}\) denote the normal state defined in (1.9), which is the minimizer of \(\mathcal{F}^{\text {BCS }}\) in the non-interacting case \(V=0\). We claim that for any state \(\Gamma\) satisfying \(\mathcal{F}^{\mathrm{BCS}}(\Gamma) \leq \mathcal{F}^{\mathrm{BCS}}\left(\Gamma_{0}\right)\), we can decompose its off-diagonal part \(\alpha\) as
\[
\alpha=\frac{h}{2}\left(\psi(x) \widehat{\alpha}_{0}(-i h \nabla)+\widehat{\alpha}_{0}(-i h \nabla) \psi(x)\right)+\xi
\]
for some periodic function \(\psi\) with \(H^{1}(\mathcal{C})\) norm bounded independent of \(h\), and with \(\|\xi\|_{H^{1}} \leq O\left(h^{2-d / 2}\right)\), where we use again the definition (2.14) for the \(H^{1}\) norm of a periodic operator. This latter bound has to be compared with the \(H^{1}\) norm of the first part of (6.1), which is \(O\left(h^{1-d / 2}\right)\) (for fixed \(\psi \neq 0\).)

The remainder of this section contains the proof of (6.1). It is divided into three steps.
6.1. Step 1. We claim that for any state \(\Gamma\) of the form (1.2) satisfying \(\mathcal{F}^{\mathrm{BCS}}(\Gamma) \leq\) \(\mathcal{F}^{\mathrm{BCS}}\left(\Gamma_{0}\right)\), we have that
\[
\frac{4 T}{5} \operatorname{Tr}(\alpha \bar{\alpha})^{2}+\int_{\mathcal{C}}\langle\alpha(\cdot, y)| K_{T}^{A, W}+V\left(h^{-1}(\cdot-y)\right)|\alpha(\cdot, y)\rangle d y \leq 0
\]
Here, \(K_{T}^{A, W}\) denotes the operator
\[
K_{T}^{A, W}=\frac{(-i h \nabla+h A(x))^{2}-\mu+h^{2} W(x)}{\tanh \left(\frac{\beta}{2}\left((-i h \nabla+h A(x))^{2}-\mu+h^{2} W(x)\right)\right)},
\]
with \(\beta=1 / T\). In (6.2), it acts on the \(x\) variable of \(\alpha(x, y)\), and \(\langle\cdot \mid \cdot\rangle\) denotes the standard inner product on \(L^{2}\left(\mathbb{R}^{d}\right)\). Note that \(K_{T}^{0,0}\) differs from the operator \(K_{T}\) defined in (1.6) by a scaling by \(h\). For \(T=T_{c}\), the ground state of \(K_{T_{c}}^{0,0}+V\left(h^{-1}(\cdot-\right.\) \(y\) ) equals \(h^{-d / 2} \alpha_{0}\left(h^{-1}(x-y)\right)\) (up to an \(h\)-independent normalization).

Using that \((-i h \nabla+h A(x))^{2}-\mu+h^{2} W(x)=T \ln \left(\left(1-\gamma_{0}\right) / \gamma_{0}\right)\), we may write, for any state \(\Gamma\),
\[
\mathcal{F}^{\mathrm{BCS}}(\Gamma)-\mathcal{F}^{\mathrm{BCS}}\left(\Gamma_{0}\right)=\frac{1}{2} T \mathcal{H}\left(\Gamma, \Gamma_{0}\right)+\int_{\mathcal{C} \times \mathbb{R}^{d}} V\left(h^{-1}(x-y)\right)|\alpha(x, y)|^{2} d x d y,
\]
where \(\mathcal{H}\) denotes the relative entropy
\[
\mathcal{H}\left(\Gamma, \Gamma_{0}\right)=\operatorname{Tr}\left[\Gamma\left(\ln \Gamma-\ln \Gamma_{0}\right)+(1-\Gamma)\left(\ln (1-\Gamma)-\ln \left(1-\Gamma_{0}\right)\right)\right] .
\]
We have the following lower bound.
Lemma 3. For any \(0 \leq \Gamma \leq 1\) and any \(\Gamma_{0}\) of the form \(\Gamma_{0}=\left(1+e^{H}\right)^{-1}\),
\[
\mathcal{H}\left(\Gamma, \Gamma_{0}\right) \geq \operatorname{Tr}\left[\frac{H}{\tanh (H / 2)}\left(\Gamma-\Gamma_{0}\right)^{2}\right]+\frac{4}{3} \operatorname{Tr}\left[\Gamma(1-\Gamma)-\Gamma_{0}\left(1-\Gamma_{0}\right)\right]^{2} .
\]

A similar bound as (6.6), without the last positive term, was used in [10].
Proof. It is elementary (but tedious) to show that for real numbers \(0<x, y<1\),
\[
x \ln \frac{x}{y}+(1-x) \ln \frac{1-x}{1-y} \geq \frac{\ln \frac{1-y}{y}}{1-2 y}(x-y)^{2}+\frac{4}{3}(x(1-x)-y(1-y))^{2} .
\]
The result then follows from Klein's inequality (3.4). \(\square\)

Note that for our \(\Gamma_{0}, H\) equals \(\beta H_{0}\), which is diagonal as an operator-valued 2 × 2 matrix. Hence also \(H_{0} / \tanh \left(\beta H_{0} / 2\right)\) is diagonal. Its diagonal entries are \(\beta K_{T}^{A, W}\) and \(\beta \bar{K}_{T}^{A, W}\), respectively, where \(K_{T}^{A, W}\) is given in (6.3) above. Hence
\[
\operatorname{Tr}\left[\frac{H_{0}}{\tanh \left(\frac{\beta}{2} H_{0}\right)}\left(\Gamma-\Gamma_{0}\right)^{2}\right]=2 \operatorname{Tr}\left[K_{T}^{A, W}\left(\gamma-\gamma_{0}\right)^{2}\right]+2 \operatorname{Tr}\left[K_{T}^{A, W} \alpha \bar{\alpha}\right] .
\]
Since \(x / \tanh (x / 2) \geq 2\), we can replace \(K_{T}^{A, W}\) by \(2 T\) for a lower bound. We shall use this in the first term on the right side of (6.8).

For the last term in (6.6), we use
\[
\operatorname{Tr}\left[\Gamma(1-\Gamma)-\Gamma_{0}\left(1-\Gamma_{0}\right)\right]^{2} \geq 2 \operatorname{Tr}\left[\gamma(1-\gamma)-\gamma_{0}\left(1-\gamma_{0}\right)-\alpha \bar{\alpha}\right]^{2} .
\]
We claim that
\[
2 \operatorname{Tr}\left(\gamma-\gamma_{0}\right)^{2}+\frac{4}{3} \operatorname{Tr}\left[\gamma(1-\gamma)-\gamma_{0}\left(1-\gamma_{0}\right)-\alpha \bar{\alpha}\right]^{2} \geq \frac{4}{5} \operatorname{Tr}(\alpha \bar{\alpha})^{2} .
\]
This follows easily from the triangle inequality
\[
\|\alpha \bar{\alpha}\|_{2} \leq\left\|\gamma(1-\gamma)-\gamma_{0}\left(1-\gamma_{0}\right)-\alpha \bar{\alpha}\right\|_{2}+\left\|\gamma(1-\gamma)-\gamma_{0}\left(1-\gamma_{0}\right)\right\|_{2}
\]
together with the fact that
\[
\left\|\gamma(1-\gamma)-\gamma_{0}\left(1-\gamma_{0}\right)\right\|_{2} \leq\left\|\gamma-\gamma_{0}\right\|_{2},
\]
which can be seen using Klein's inequality (3.4), for instance.
This completes the proof of (6.2).
6.2. Step 2. Recall that \(K_{T_{c}}^{0,0}+V\left(h^{-1}(\cdot)\right)\) is non-negative and has a non-degenerate isolated eigenvalue zero. Hence it will be convenient to replace \(K_{T}^{A, W}\) by \(K_{T_{c}}^{0,0}\) in (6.2). The following lemma quantifies the effect of such a replacement.

Lemma 4. For \(T=T_{c}-O\left(h^{2}\right)\) and \(h\) small enough,
\[
K_{T}^{A, W}+V\left(h^{-1}(\cdot-y)\right) \geq \frac{1}{8}\left(K_{T_{c}}^{0,0}+V\left(h^{-1}(\cdot-y)\right)\right)-C h^{2}
\]
for a constant \(C>0\) depending only on \(\|W\|_{\infty},\|A\|_{C^{1}}\) and \(h^{-2}\left(T-T_{c}\right)\).
The proof shows that the prefactor 1/8 can be replaced by any number less than one, at the expense of an increase in the constant \(C\).

Proof. We start by noting that [1, (4.3.91)]
\[
\frac{x}{\tanh (x / 2)}=2+\frac{1}{2} \sum_{k=1}^{\infty} \frac{x^{2}}{x^{2} / 4+k^{2} \pi^{2}}=2+\sum_{k=1}^{\infty}\left(2-\frac{2 k^{2} \pi^{2}}{x^{2} / 4+k^{2} \pi^{2}}\right) .
\]
In particular, this function is operator monotone as a function of \(x^{2}\). Let \(\widetilde{p}=\) \(-i h \nabla+h A(y)\) and \(\widetilde{A}(x)=A(x)-A(y)\). Since the ground state of the operator \(K_{T_{c}}^{0,0}+V\left(h^{-1}(\cdot-y)\right)\) is localized within a distance \(O(h)\) of \(y, \widetilde{A}(x)\) is, as far as the ground state is concerned, effectively a perturbation of order \(h\) since \(A\) is assumed
to be Lipschitz continuous. Using Schwarz's inequality,
\[
\begin{aligned}
& {\left[(\tilde{p}+h \widetilde{A}(x))^{2}-\mu+h^{2} W(x)\right]^{2}} \\
& \geq(1-\epsilon)\left[\widetilde{p}^{2}+h \widetilde{p} \cdot \widetilde{A}(x)+h \widetilde{A}(x) \cdot \widetilde{p}-\mu\right]^{2}-\frac{h^{4}}{\epsilon}\left\|W+\widetilde{A}^{2}\right\|_{\infty}^{2} \\
& \geq(1-\epsilon)^{2}\left[\widetilde{p}^{2}-\mu\right]^{2}-\frac{h^{4}}{\epsilon}\left\|W+\widetilde{A}^{2}\right\|_{\infty}^{2}-\frac{h^{2}}{\epsilon}[\widetilde{p} \cdot \widetilde{A}(x)+\widetilde{A}(x) \cdot \widetilde{p}]^{2} .
\end{aligned}
\]
We write the right side as \(\beta^{-2}(R-Q)\), where
\[
Q=\frac{h^{2} \beta^{2}}{\epsilon}[\widetilde{p} \cdot \widetilde{A}(x)+\widetilde{A}(x) \cdot \widetilde{p}]^{2}
\]
and
\[
R=\beta^{2}(1-\epsilon)^{2}\left[\widetilde{p}^{2}-\mu\right]^{2}-\frac{h^{4} \beta^{2}}{\epsilon}\left\|W+\widetilde{A}^{2}\right\|_{\infty}^{2} .
\]

As long as \(R-Q+4 \pi^{2}>0\), we can use the operator monotonicity of (6.14) to obtain a lower bound. This condition is certainly satisfied for small enough values of \(\epsilon, h^{2} / \epsilon\) and \(h^{4} / \epsilon\). Hence we can use the resolvent identity to conclude that
\[
\begin{aligned}
\beta K_{T}^{A, W} \geq & 2+\frac{1}{2} \sum_{k=1}^{\infty} \frac{R}{k^{2} \pi^{2}+R / 4} \\
& -\frac{1}{2} \sum_{k=1}^{\infty} \frac{k^{2} \pi^{2}}{k^{2} \pi^{2}+R / 4} Q \frac{1}{k^{2} \pi^{2}+R / 4} \\
& -\frac{1}{8} \sum_{k=1}^{\infty} \frac{k^{2} \pi^{2}}{k^{2} \pi^{2}+R / 4} Q \frac{1}{k^{2} \pi^{2}+(R-Q) / 4} Q \frac{1}{k^{2} \pi^{2}+R / 4} .
\end{aligned}
\]
Since also \(R-Q>Q-4 \pi^{2}\) for \(\epsilon, h^{2} / \epsilon\) and \(h^{4} / \epsilon\) small enough, we can bound
\[
Q \frac{1}{k^{2} \pi^{2}+(R-Q) / 4} Q \leq 4 Q
\]
for all \(k \geq 1\). We thus obtain the lower bound
\[
K_{T}^{A, W} \geq \frac{1}{\beta}\left(2+\frac{1}{2} \sum_{k=1}^{\infty} \frac{R}{k^{2} \pi^{2}+R / 4}\right)-\frac{1}{\beta} \sum_{k=1}^{\infty} \frac{k^{2} \pi^{2}}{k^{2} \pi^{2}+R / 4} Q \frac{1}{k^{2} \pi^{2}+R / 4} .
\]

We start with deriving a lower bound on the first term on the right side of (6.20), and defer the discussion of the second term to (6.28) et seq. For \(h^{4} / \epsilon\) small enough, the first term on the right side of (6.20) is bounded from below by
\[
(1-\epsilon)^{2} \beta K_{T}^{A_{y}, 0}-\frac{h^{4}}{\epsilon} \beta^{2}\left\|W+\widetilde{A}^{2}\right\|_{\infty}^{2} \frac{\pi^{2}}{12} \frac{1}{\pi^{2}-h^{4} \epsilon^{-1} \beta^{2}\left\|W+\widetilde{A}^{2}\right\|_{\infty}^{2}},
\]
where we denote by \(A_{y}\) the constant vector potential \(A(y)\). Moreover, it is elementary to show that
\[
K_{T}^{A_{y}, 0} \geq K_{T_{c}}^{A_{y}, 0}-2\left(T_{c}-T\right)
\]
for \(T \leq T_{c}\). We further have
\[
\begin{aligned}
(1-2 \epsilon) K_{T_{c}}^{A_{y}, 0}+V\left(h^{-1}(\cdot-y)\right)= & (1-3 \epsilon)\left(K_{T_{c}}^{A_{y}, 0}+V\left(h^{-1}(\cdot-y)\right)\right) \\
& +\epsilon\left(K_{T_{c}}^{A_{y}, 0}+3 V\left(h^{-1}(\cdot-y)\right)\right) \\
\geq & (1-3 \epsilon)\left(K_{T_{c}}^{A_{y}, 0}+V\left(h^{-1}(\cdot-y)\right)\right)-C \epsilon,
\end{aligned}
\]
where \(-C\) is the ground state energy of \(K_{T_{c}}^{A_{y}, 0}+3 V\), which is bounded by our assumptions on \(V\). It is also independent of \(A_{y}\) since \(A_{y}\) may be replaced by zero by a unitary (gauge) transformation.

We now want to get rid of the constant vector potential \(A(y)\) in \(K_{T_{c}}^{A_{y}, 0}\) on the right side of (6.23). We claim that
\[
K_{T_{c}}^{A_{y}, 0}+V\left(h^{-1}(\cdot-y)\right) \geq \frac{1}{2}\left(K_{T_{c}}^{0,0}+V\left(h^{-1}(\cdot-y)\right)\right)-C h^{2} A(y)^{2} .
\]
This follows from the fact that
\[
K_{T_{c}}^{A_{y}, 0} \geq \frac{1}{2} K_{T_{c}}^{0,0}+\frac{1}{2} K_{T_{c}}^{2 A_{y}, 0}-C h^{2} A(y)^{2}
\]
(since the function \(p \mapsto\left(p^{2}-\mu\right) / \tanh \left[\frac{\beta}{2}\left(p^{2}-\mu\right)\right]\) has a bounded Hessian) and
\[
K_{T_{c}}^{2 A_{y}, 0}+V\left(h^{-1}(\cdot-y)\right) \geq 0
\]
by the definition of \(T_{c}\).
For \(3 \epsilon \leq \frac{1}{2}\) and \(T_{c}-T=O\left(h^{2}\right)\), we conclude that
\[
\begin{aligned}
K_{T}^{A, W}+V\left(h^{-1}(\cdot-y)\right) \geq & \frac{1}{4}\left(K_{T_{c}}^{0,0}+V\left(h^{-1}(\cdot-y)\right)\right) \\
& -C\left(h^{2}+\epsilon+h^{4} \epsilon^{-1}\right)-E
\end{aligned}
\]
where \(E\) denotes the last term in (6.20). Let \(P\) denote the projection onto the ground state of \(K_{T_{c}}^{0,0}+V\left(h^{-1}(\cdot-y)\right)\), given by the function \(\alpha_{0}\left(h^{-1}(\cdot-y)\right)\). Let also \(P^{c}=1-P\). Since \(E\) is positive, it follows from Schwarz's inequality that
\[
E \leq 2 P E P+2 P^{c} E P^{c} .
\]
From the assumption on \(A \in C^{1}\) it follows easily that \(0 \leq Q \leq C h^{2} \epsilon^{-1}\left(1+\widetilde{p}^{2}\right)\). This immediately implies that \(E \leq C h^{2} \epsilon^{-1}\left(1+\widetilde{p}^{2}\right) \leq C h^{2} \epsilon^{-1}\left(1-h^{2} \nabla^{2}\right)\) (since \(A\) is bounded). We shall choose \(\epsilon=O\left(h^{2}\right)\), with \(h^{2} / \epsilon\) small enough to ensure that
\[
\frac{1}{8}\left(K_{T_{c}}^{0,0}+V\left(h^{-1}(\cdot-y)\right)\right)-2 P^{c} E P^{c} \geq 0 .
\]
That this can be done follows from the above bound on \(E\) and the fact that \(K_{T_{c}}^{0,0}+\) \(V\left(h^{-1}(\cdot-y) \geq \nu P^{c}\left(1-h^{2} \nabla^{2}\right) P^{c}\right.\) for some \(\nu>0\).

It remains to show that \(P E P \leq O\left(h^{2}\right)\). Since \(P\) has rank one, we can write
\[
P E P=C h^{-d}\left\langle\alpha _ { 0 } \left( h^{-1}(\cdot-y)|E| \alpha_{0}\left(h^{-1}(\cdot-y)\right\rangle P\right.\right.
\]
for some \(h\)-independent constant \(C\) determined by the normalization of \(\alpha_{0}\). We have
\[
\begin{aligned}
Q & =\frac{h^{2} \beta^{2}}{\epsilon}(2 \widetilde{p} \cdot \widetilde{A}(x)+i h \operatorname{div} A(x))(2 \widetilde{A}(x) \cdot \widetilde{p}-i h \operatorname{div} A(x)) \\
& \leq \frac{h^{2} \beta^{2}}{\epsilon}\left(8 \widetilde{p} \cdot \widetilde{A}(x) \widetilde{A}(x) \cdot \widetilde{p}+2 h^{2}(\operatorname{div} A(x))^{2}\right) .
\end{aligned}
\]
Note that the last term is bounded by our assumption \(A \in C^{1}\). From the Lipschitz continuity of \(A\) it follows that \(|\widetilde{A}(x)| \leq C|x-y|\), and hence
\[
\widetilde{p} \cdot \widetilde{A}(x) \widetilde{A}(x) \cdot \widetilde{p} \leq C^{2} \widetilde{p} \cdot|x-y|^{2} \widetilde{p} .
\]
We thus have \(P E P \leq C h^{2} P \sum_{k} k^{2} \lambda_{k}\) where
\[
\begin{aligned}
\lambda_{k}= & \frac{h^{2} \beta}{\epsilon} \sum_{i=1}^{d} \int_{\mathbb{R}^{d}}\left|\nabla_{p} \frac{p_{i}+h A_{i}(y)}{k^{2} \pi^{2}+\frac{1}{4} \beta^{2}(1-\epsilon)^{2}\left[\left(p+h A_{y}\right)^{2}-\mu\right]^{2}-\delta} \widehat{\alpha}_{0}(p)\right|^{2} d p \\
& +\frac{h^{2} \beta}{\epsilon}\|\operatorname{div} A\|_{\infty}^{2} \frac{1}{\left(k^{2} \pi^{2}-\delta\right)^{2}}
\end{aligned}
\]
with \(\delta=O\left(h^{2}\right)\) denoting \(\delta=\frac{1}{4} h^{4} \beta \epsilon^{-1}\|W+\widetilde{A}\|_{\infty}^{2}\). For small enough \(h\), we can thus bound
\[
\lambda_{k} \leq C \frac{h^{2}}{\epsilon k^{4}} \int_{\mathbb{R}^{d}}\left(1+|x|^{2}\right)\left(\left|\nabla \alpha_{0}(x)\right|^{2}+\left|\alpha_{0}(x)\right|^{2}\right) d x .
\]
The latter integral is finite, as proved in Proposition 2 in Section 4. Hence \(\sum_{k} k^{2} \lambda_{k}\) is bounded, uniformly in \(h\) for small \(h\). This completes the proof. \(\square\)
6.3. Step 3. In combination with Lemma 4 we conclude from (6.2) that for \(T=\) \(T_{c}-O\left(h^{2}\right)\),
\[
\frac{4 T}{5} \operatorname{Tr}[\alpha \bar{\alpha}]^{2}+\frac{1}{8} \int_{\mathcal{C}}\langle\alpha(\cdot, y)| K_{T_{c}}^{0,0}+V\left(h^{-1}(\cdot-y)\right)|\alpha(\cdot, y)\rangle d y \leq C h^{2}\|\alpha\|_{2}^{2}
\]
for any state \(\Gamma\) with \(\mathcal{F}^{\mathrm{BCS}}(\Gamma) \leq \mathcal{F}^{\mathrm{BCS}}\left(\Gamma_{0}\right)\). We shall now show that this inequality implies (6.1).

Recall that the operator \(K_{T_{c}}^{0,0}+V\left(h^{-1}(\cdot-y)\right)\) on \(L^{2}\left(\mathbb{R}^{d}\right)\) has a unique ground state, proportional to \(\alpha_{0}\left(h^{-1}(x-y)\right)\), with ground state energy zero, and a gap above. Normalize \(\alpha_{0}\) as in (1.18), and let
\[
\psi(y)=(2 \pi)^{d / 2}\left(h \int_{\mathbb{R}^{d}}\left|\alpha_{0}(x)\right|^{2} d x\right)^{-1} \int_{\mathbb{R}^{d}} \alpha_{0}\left(h^{-1}(x-y)\right) \alpha(x, y) d x .
\]
Note that \(\psi\) is a periodic function. If we write
\[
\alpha(x, y)=\psi(y) \frac{h^{1-d}}{(2 \pi)^{d / 2}} \alpha_{0}\left(h^{-1}(x-y)\right)+\xi_{0}(x, y)
\]
the gap in the spectrum of \(K_{T_{c}}^{0,0}+V\left(h^{-1}(\cdot-y)\right)\) above zero, together with (6.35), yields \(\left\|\xi_{0}\right\|_{2} \leq O(h)\|\alpha\|_{2}\). We can also symmetrize and write
\[
\alpha(x, y)=\frac{1}{2}(\psi(x)+\psi(y)) \frac{h^{1-d}}{(2 \pi)^{d / 2}} \alpha_{0}\left(h^{-1}(x-y)\right)+\xi(x, y),
\]
again with \(\|\xi\|_{2} \leq O(h)\|\alpha\|_{2}\). In order to complete the proof of (6.1), we need to show that \(\|\psi\|_{H^{1}}\) is bounded independently of \(h\), and that the \(H^{1}\) norm of \(\xi\) is bounded by \(O\left(h^{2-d / 2}\right)\).

An application of Schwarz's inequality yields
\[
\int_{\mathcal{C}}|\psi(x)|^{2} d x \leq(2 \pi)^{d} h^{d-2} \frac{\|\alpha\|_{2}^{2}}{\int_{\mathbb{R}^{d}}\left|\alpha_{0}(x)\right|^{2} d x}
\]
Moreover,
\[
\|\alpha\|_{2}^{2} \leq \frac{h^{2-d}}{(2 \pi)^{d}} \int_{\mathcal{C}}|\psi(x)|^{2} d x \int_{\mathbb{R}^{d}}\left|\alpha_{0}(x)\right|^{2} d x+\left\|\xi_{0}\right\|_{2}^{2}
\]
Since \(\left\|\xi_{0}\right\|_{2} \leq O(h)\|\alpha\|_{2}\), we see that
\[
\|\alpha\|_{2}^{2} \leq\left(1+O\left(h^{2}\right)\right) \frac{h^{2-d}}{(2 \pi)^{d}} \int_{\mathcal{C}}|\psi(x)|^{2} d x \int_{\mathbb{R}^{d}}\left|\alpha_{0}(x)\right|^{2} d x
\]

Again by using Schwarz's inequality,
\[
\int_{\mathcal{C}}|\nabla \psi(x)|^{2} d x \leq(2 \pi)^{d} h^{d-2} \frac{\int_{\mathbb{R}^{d} \times \mathcal{C}}\left|\left(\nabla_{x}+\nabla_{y}\right) \alpha(x, y)\right|^{2} d x d y}{\int\left|\alpha_{0}(x)\right|^{2} d x} .
\]
In order to bound the latter expression, we use the following lemma.
Lemma 5. For some constant \(C>0\),
\[
\begin{aligned}
& h^{2} \int_{\mathbb{R}^{d} \times \mathcal{C}}\left|\left(\nabla_{x}+\nabla_{y}\right) \alpha(x, y)\right|^{2} d x d y \\
& \leq C \int_{\mathcal{C}}\langle\alpha(\cdot, y)| K_{T_{c}}^{0,0}+V\left(h^{-1}(\cdot-y)\right)|\alpha(\cdot, y)\rangle d y
\end{aligned}
\]
for all periodic and symmetric \(\alpha\) (i.e., \(\alpha(x, y)=\alpha(y, x)\) ).
Proof. By expanding \(\alpha(x, y)\) in a Fourier series
\[
\alpha(x, y)=\sum_{p \in(2 \pi \mathbb{Z})^{d}} e^{i p \cdot(x+y) / 2} \widetilde{\alpha}_{p}(x-y)
\]
and using that \(\widetilde{\alpha}_{p}(x)=\widetilde{\alpha}_{p}(-x)\) for all \(p \in(2 \pi \mathbb{Z})^{d}\) we see that (6.43) is equivalent to
\[
K_{T_{c}}^{\frac{1}{2} p, 0}+K_{T_{c}}^{-\frac{1}{2} p, 0}+2 V(x / h) \geq \frac{2}{C} h^{2} p^{2}
\]
for all \(p \in(2 \pi \mathbb{Z})^{d}\). This inequality holds for all \(p \in \mathbb{R}^{d}\), in fact, for an appropriate choice of \(C>0\), as we shall now show.

Since \(K_{T_{c}}^{\frac{1}{2} p, 0} \geq C\left(1+h^{2}(-i \nabla+p / 2)^{2}\right)\), it suffices to consider the case of \(h p\) small. Let \(\kappa\) denote the gap in the spectrum of \(K_{T_{c}}^{0,0}+V\left(h^{-1} \cdot\right)\) above zero, and \(\varphi_{0}^{h}(x):=h^{-d / 2} \varphi_{0}(x / h)\) its normalized ground state. (Note that \(\varphi_{0}\) is normalized to one, and hence equals a constant times \(\alpha_{0}\).) Then
\[
\begin{aligned}
& K_{T_{c}}^{\frac{1}{2} p, 0}+K_{T_{c}}^{-\frac{1}{2} p, 0}+2 V(x / h) \\
& \geq \kappa\left[e^{i x \cdot p / 2}\left(1-\left|\varphi_{0}^{h}\right\rangle\left\langle\varphi_{0}^{h}\right|\right) e^{-i x \cdot p / 2}+e^{-i x \cdot p / 2}\left(1-\left|\varphi_{0}^{h}\right\rangle\left\langle\varphi_{0}^{h}\right|\right) e^{i x \cdot p / 2}\right] \\
& \geq \kappa\left[1-\left.\left|\int_{\mathbb{R}^{d}}\right| \varphi_{0}(x)\right|^{2} e^{-i h x \cdot p} d x \mid\right],
\end{aligned}
\]
where the last expression is simply the lowest eigenvalue of the operator on the previous line. Since \(\varphi_{0}\) is reflection symmetric,
\[
\int_{\mathbb{R}^{d}}\left|\varphi_{0}(x)\right|^{2} e^{-i h x \cdot p} d x=\int_{\mathbb{R}^{d}}\left|\varphi_{0}(x)\right|^{2} \cos (h x \cdot p) d x=1-O\left(h^{2} p^{2}\right)
\]
for small \(h p\), since \(\int_{\mathbb{R}^{d}}|x|^{2}\left|\varphi_{0}(x)\right|^{2} d x\) is finite by Proposition 2. \(\square\)

By combining (6.43) with (6.41), (6.42) and (6.35) we see that \(\|\nabla \psi\|_{2}\) is bounded by a constant times \(\|\psi\|_{2}\). To conclude the uniform upper bound on the \(H^{1}\) norm of \(\psi\), it thus suffices to give a bound on the \(L^{2}\) norm. To do this, we have to utilize the first term on the left side of Eq. (6.35).

Recall that \(\alpha\) can be decomposed as \(\alpha=h \alpha_{0} \psi+\xi_{0}\), as in (6.37), where \(\alpha_{0}\) is short for the operator \(\widehat{\alpha}_{0}(-i h \nabla)\). The following lemma gives a lower bound on \(\left(\operatorname{Tr}(\alpha \bar{\alpha})^{2}\right)^{1 / 4}\), the 4-norm of \(\alpha\).

