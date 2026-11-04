Let us now describe the Cohn-Kumar conjecture.
Definition 11.15. We say that \(p\) is a completely monotone function of the squared distance when \(p(r)=g\left(r^{2}\right)\) with \(g\) a smooth completely monotone function on \(\mathbb{R}_{+}\)i.e. satisfying \((-1)^{k} g^{(k)}(r) \geq 0\) for all \(r \geq 0\) for every integer \(k \geq 0\).

This includes for instance Gaussians.
Let \(\Lambda_{0}\) denote the triangular lattice \(A_{2}\) in dimension 2, the \(\mathrm{E}_{8}\) lattice in dimension 8 and the Leech lattice in dimension 24, dilated so that their fundamental cell has volume 1. We do not give here the precise definitions of the \(\mathrm{E}_{8}\) and Leech lattices, but suffice to say that these are Bravais lattices which means that they have the form \(\sum_{i=1}^{d} u_{i} \mathbb{Z}\) for some vectors \(u_{i} \in \mathbb{R}^{\mathrm{d}}\), and that the triangular lattice in dimension 2 is the one spanned by two vectors of same norm forming an angle \(\pi / 3\), it is exactly what is called the Abrikosov lattice in the context of superconductivity, cf. Chapter 1.

Conjecture 11.1 (Cohn-Kumar [CK07]). In dimension \(\mathrm{d}=2,8\), resp. 24, the lattice \(\Lambda_{0}\) is universally minimizing in the sense that it minimizes \(E_{p}\) among all possible point configurations of density 1 for all \(p\) 's that are completely monotone functions of the squared distance.

The conjecture is not true without the complete monotonicity assumption, as shown for instance in [BP19]. It was proven in dimension 8 and 24 in [CKM \({ }^{+}\)22] but remains open in dimension 2. In [PS20] it was shown that that conjecture implies the result on the minimum of \(\mathbb{W}\).

Theorem 11.1 ( [PS20]). If the Cohn-Kumar conjecture holds, then \(\Lambda_{0}\) achieves the minimum of \(\mathbb{W}\), for \(\mathrm{d}=2,8,24\).

This implication relies on the reduction to the periodic case for large tori of Proposition 11.13 and the following representation formula: for \(\Lambda\) a given lattice of covolume 1 and \(n\) an integer
\[
G_{n \Lambda}(x)=\frac{1}{\Gamma\left(\frac{\mathrm{~d}-s}{2}\right)} \int_{0}^{\infty}\left(\sum_{v \in n \Lambda} \Psi_{t}(x-v)-\frac{1}{N}\right) t^{\frac{\mathrm{d}-s}{2}-1} d t
\]
where \(\Psi_{t}(x)\) is the standard heat kernel \((4 \pi t)^{-\frac{\mathrm{d}}{2}} e^{-|x|^{2} /(4 t)}\), and \(G_{n \Lambda}\) is the periodic fractional Green function on the torus of volume \(n\). This way, \(G_{n \Lambda}\) is written as a superposition of heat kernels, which are completely monotonic functions of the square distance, to which the Cohn-Kumar conjecture applies.

In other dimensions, there does not always exist a universally minimizing lattice, i.e. minimizers are expected to depend on the interaction. This is for instance the case for Riesz interactions in three dimensions, see [BL15] and [Lew22]. Identifying the minimizer remains an open question, even though it would suffice to be able to minimize in the class of periodic configurations with larger and larger period, using the formula (11.3.2). Common wisdom is that in sufficiently large dimension, minimizers should not be lattices. Indeed, counterexamples made with superpositions of two different lattices can be built, see [CS99].

In [RNS15], we showed the equivalence between several ways of phrasing the minimization of \(\mathbb{W}\) in dimension 2 over a finite size box : minimization with prescribed boundary trace and minimization among periodic configurations. In all cases, we were able to prove, in the spirit of [ACO09], that the energy density and the points were uniformly distributed at any scale >> 1, in good agreement with (but of course much weaker than!) the conjecture of periodicity of the minimizers. This was generalized to higher dimensional Coulomb cases in [PRN18]. The Riesz case is harder and a conditional result is given in the same paper.

One question that is answered is that of the minimization over the restricted class of pure lattice configurations, in dimension \(\mathrm{d}=2\) only, this means over vector fields which are gradient of functions that are periodic with respect to a lattice \(\mathbb{Z} \vec{u}+\mathbb{Z} \vec{v}\) with \(\operatorname{det}(\vec{u}, \vec{v})=1\), corresponding to configurations of points that can be identified with \(\mathbb{Z} \vec{u}+\mathbb{Z} \vec{v}\).

Theorem 11.2 (The triangular lattice is the minimizer over lattices in 2D). The minimum of \(\mathcal{W}\) over this class of vector fields is achieved uniquely by the one corresponding to the triangular (Abrikosov) lattice \(A_{2}\).

When restricted to lattices, \(\mathbb{W}\) corresponds to a "height" of the associated flat torus in Arakelov geometry. With that point of view, the result was already known since [OPS88]. The same result was also obtained in [CO07] for a similar energy.

We next give a sketch of the proof of Theorem 11.2 from [SS12], which is not very difficult thanks to the fact that it reduces (as [OPS88] does) to the same question for a certain modular function, which was solved by number theorists in the 50's and 60's.

Proof of Theorem 11.2. Proposition 11.11, more specifically (11.3.2), provides an explicit formula for the renormalized energy of such periodic configurations. Denoting by \(H_{\Lambda}\) the periodic solution associated with (11.3.1), and expressing \(G\) as a Fourier series, we find that
\[
\mathcal{W}\left(\nabla H_{\Lambda}, 1\right)=\lim _{x \rightarrow 0}\left(\sum_{\vec{k} \in \Lambda^{*} \backslash\{0\}} \frac{e^{2 i \pi \vec{k} \cdot \vec{x}}}{4 \pi^{2}|\vec{k}|^{2}}+2 \pi \log x\right) .
\]
By using either the first Kronecker limit formula (cf. [Lan87]) or a direct computation, one shows that in fact
\[
\mathcal{W}\left(\nabla H_{\Lambda}, 1\right)=C_{1}+C_{2} \lim _{x \rightarrow 0, x>0}\left(\sum_{\vec{k} \in \Lambda^{*} \backslash\{0\}} \frac{1}{|\vec{k}|^{2+x}}-\int_{\mathbb{R}^{2}} \frac{d y}{1+|y|^{2+x}}\right),
\]
where \(C_{1}\) and \(C_{2}>0\) are constants. The series \(\sum_{\vec{k} \in \Lambda^{*} \backslash\{0\}} \frac{1}{|\vec{k}|^{2+x}}\) that appears is now the Epstein Zeta function of the dual lattice \(\Lambda^{*}\). The first Kronecker limit formula allows to pass from one modular function, the Eisenstein series, to another, the Epstein Zeta function. Note that both formulas (11.5.3) and (11.5.4), when \(x \rightarrow 0\), correspond to two different ways of regularizing the divergent series \(\sum_{p \in \Lambda^{*} \backslash\{0\}} \frac{1}{|p|^{2}}\), and they are in fact explicitly related.

The question of minimizing \(\mathcal{W}\) among lattices is then reduced to minimizing the Epstein Zeta function
\[
\Lambda \mapsto \zeta_{\Lambda}(x):=\sum_{\vec{k} \in \Lambda \backslash\{0\} 0} \frac{1}{|k|^{2+x}}
\]
as \(x \rightarrow 0\). But results from [Cas59, Ran53, Enn64a, Enn64b, Dia64, Mon88] assert that
\[
\zeta_{\Lambda}(x) \geq \zeta_{A_{2}}(x), \forall x>0
\]
and the equality holds if and only if \(\Lambda=A_{2}\) (the triangular lattice). Because that lattice is self-dual, it follows that it is the unique minimizer. \(\square\)

As we have seen, the Cohn-Kumar conjecture implies that this triangular lattice does achieve the global minimum of \(\mathbb{W}\). This was also conjectured in [SS12] on the basis that the triangular lattice is observed in superconductors (it is then called Abrikosov lattice in physics language) combined with the fact that \(\mathbb{W}\) can be derived as the limiting minimization problem of the Ginzburg-Landau functional. It was also proven in [BS18] that this conjecture is equivalent to a conjecture derived by analytic continuation by Brauchart-Hardin-Saff [BHS14] on the next order term in the asymptotic expansion of the minimal logarithmic energy on the sphere (an important problem in approximation theory, also related to Smale's 7th problem for the 21st century), which is obtained by formal analytic continuation, hence by very different arguments. Moreover, the triangular lattice for the 2D Coulomb gas appears in [AJ81]. All this reinforces the plausibility of this conjecture in dimension 2.

In dimension \(\mathrm{d} \geq 3\) the computation of the renormalized energy restricted to the class of lattices holds but the meaning of (11.5.4) is not clear. The minimization of the Epstein Zeta function over lattices is then an open number theoretic question (except in dimensions 8 and 24). In dimension 3, both the FCC (face centered cubic) and BCC (boundary centered cubic) lattices (cf. Fig. 11.2) are expected to play the role of the triangular lattice. It is only conjectured that FCC is a local minimizer in [SS06], and so by duality BCC can be expected to minimize \(\mathbb{W}\) in the Coulomb case. As mentioned above, the Riesz case is different, as described in [BL15] BCC is expected to be the global minimizer when \(\mathrm{s}<3 / 2\), while it is FCC when \(\mathrm{s}>3 / 2\).

\begin{figure}
\includegraphics[alt={},max width=\textwidth]{https://cdn.mathpix.com/cropped/3ed073c3-ea7d-4ae2-ad19-0e6af763acde-239.jpg?height=373&width=847&top_left_y=1501&top_left_x=622}
\captionsetup{labelformat=empty}
\caption{Figure 11.2. BCC and FCC lattices}
\end{figure}

\section*{CHAPTER 12}

\section*{Microscopic characterization of minimizers via the jellium renormalized energy}

The main goal of this chapter is to obtain a next order asymptotic lower bound for the energy \(\mathcal{H}_{N}\). While a lower bound was already derived in Corollary 5.5, we look here for a more precise lower bound by the jellium renormalized energy \(\mathbb{W}\) of the previous chapter, as a way towards showing that \(\mathbb{W}\) is the infinite volume limit of F . The general lower bound valid for all configurations, in the spirit of \(\Gamma\)-convergence, will be expressed in terms of local limits, which are point processes living at the microscale. This lower bound can then be complemented by upper bounds with the help of the screening procedure, thus providing a next order expansion and local limit description of energy minimizers. The main results is roughly that, after blowup of a minimizer, the limit point configuration obtained minimizes W. This recovers results first obtained in [SS15b,SS15a,RS15,PS17]. This connects directly to the crystallization questions of the previous chapter. In particular, in dimensions 1, 8, 24 at least, minimizers should exhibit lattice patterns, and it is also expected to happen in dimension 2.

In the case with temperature, the upper and lower bounds we obtain can be inserted into the Gibbs measure. This will be done in the next chapter, and, when combined with an analysis of entropic effects, it allows to derive a full Large Deviations Principle in terms of local point processes.

\subsection*{12.1. Tagged empirical field}

Given \(X_{N}=\left(x_{1}, \ldots, x_{N}\right)\) in \(\left(\mathbb{R}^{\mathrm{d}}\right)^{N}\), we recall that we define \(X_{N}^{\prime}\) as the finite configuration rescaled by a factor \(N^{1 / \mathrm{d}}, X_{N}^{\prime}=N^{1 / \mathrm{d}}\left(x_{1}, \ldots, x_{N}\right)\).

One observable we wish to describe is the tagged empirical field defined as
\[
\bar{P}_{N}\left[X_{N}\right]:=\frac{1}{|\Sigma|} \int_{\Sigma} \delta_{\left(x, \theta_{N^{1 / \mathrm{d}_{x}}} \cdot X_{N}^{\prime}\right)} d x
\]
where \(\theta_{x}\) denotes the translation by \(-x\). It is a probability measure on \(\Sigma \times \mathcal{X}\), where \(\Sigma\) is the support of the equilibrium measure and \(\mathcal{X}\) is the space of locally finite point configurations as in the previous chapter. For any \(x \in \Sigma\), the term \(\theta_{N^{1 / \mathrm{d}} x} \cdot X_{N}^{\prime}\) is an element of \(\mathcal{X}\) which represents the \(N\)-tuple of particles \(X_{N}\) centered at \(x\) and seen at microscopic scale (or, equivalently, seen at microscopic scale and then centered at \(N^{1 / d} x\) ). In particular any information about this point configuration in a given ball (around the origin) translates to an information about \(X_{N}^{\prime}\) around \(x\). We may thus think of \(\theta_{N^{1 / \mathrm{d}} x} \cdot X_{N}^{\prime}\) as encoding the behavior of \(X_{N}^{\prime}\) around "the tag" \(x\). This terminology is inspired from classical works on random point processes [Geo93, GZ93]. Limits of the tagged point processes \(\bar{P}_{N}\left[X_{N}\right]\) are naturally tagged point processes \(\bar{P} \in \mathcal{P}(\Sigma \times \mathcal{X})\), whose first marginal is the normalized Lebesgue measure on \(\Sigma\). As a consequence we may consider the disintegration measures \({ }^{1}\left\{\bar{P}^{x}\right\}_{x \in \Sigma}\) of \(\bar{P}\). For any

\footnotetext{
\({ }^{1}\) We refer e.g. to [AGS08, Section 5.3] for a definition.
}

\begin{figure}
\includegraphics[alt={},max width=\textwidth]{https://cdn.mathpix.com/cropped/3ed073c3-ea7d-4ae2-ad19-0e6af763acde-242.jpg?height=981&width=978&top_left_y=321&top_left_x=564}
\captionsetup{labelformat=empty}
\caption{Figure 12.1. An arbitrary blown-up configuration}
\end{figure}
\(x \in \Sigma, \bar{P}^{x}\) is a probability measure on \(\mathcal{X}\) and we have, for any \(\Phi \in C^{0}(\Sigma \times \mathcal{X})\)
\[
\mathbb{E}_{\bar{P}}[\Phi]=\frac{1}{|\Sigma|} \int_{\Sigma} \mathbb{E}_{\bar{P}^{x}}[\Phi(x, \cdot)] d x
\]
Finally, the tagged point processes obtained at the limit will naturally be stationary, i.e. translation-invariant in their second entry. We denote by \(\mathcal{P}_{s}(\mathcal{X})\) the set of translation-invariant (or stationary) point processes. We also call stationary a tagged point process such that the disintegration measure \(\bar{P}^{x}\) is stationary for (Lebesgue-)a.e. \(x \in \Sigma\) and we denote by \(\mathcal{P}_{s}(\Sigma \times \mathcal{X})\) the set of stationary tagged point processes.

Finally, for any density \(\mu\) on \(\Sigma\), we denote by \(\mathcal{P}_{s, \mu}(\Sigma \times \mathcal{X})\) the set of stationary tagged point processes such that for almost every \(x \in \Sigma, \bar{P}^{x}\) has intensity \(\mu(x)\).

We can also and will consider local versions of the empirical field. Given \(x_{0}\), we define the "local empirical field" averaged in a cube of microscopic scale size \(R\) around \(x_{0}\) by
\[
P_{N}^{x_{0}, R}\left[X_{N}\right]:=\int_{\square_{R}\left(N^{1 / \mathrm{d}} x_{0}\right)} \delta_{\left.\theta_{x} \cdot X_{N}^{\prime}\right|_{\square_{R^{\left(N^{1 / \mathrm{d}} x_{0}\right)}}}} d x
\]
where \(\left.\right|_{\square_{R}\left(N^{1 / \mathrm{d}} x_{0}\right)}\) denotes the restriction of the configuration to \(\square_{R}\left(N^{1 / \mathrm{d}} x_{0}\right)\), the cube of size \(R\) centered at \(N^{1 / \mathrm{d}} x_{0}\). In other words we look at a spatial average at scale \(R\) of the (deterministic) point process formed by the configuration.

To give a proper meaning to the convergences, we must specify the topology used. First we endow \(\mathcal{X}\) with the topology induced by the topology of weak convergence of Radon measures,
which makes it a metrizable Polish space. This is a convergence against compactly supported continuous functions, which only allows to test local (i.e. compactly supported) properties. We endow \(\mathcal{P}(\mathcal{X})\) and \(\mathcal{P}(\Sigma \times \mathcal{X})\) with the usual topology of weak convergence of probability measures (for the Borel \(\sigma\)-algebra on \(\mathcal{X}\) ). This defines a notion of convergence corresponding to the weak convergence of probability distributions on \(\mathcal{X}\). Another natural topology on \(\mathcal{P}(\mathcal{X})\) is convergence of the finite distributions [DVJ88, Section 11.1] - sometimes also called convergence with respect to vague topology for the counting measure of the point process. These topologies coincide as stated in [DVJ88, Theorem 11.1.VII]. We metrize it with an appropriate distance. For more detail see [LS17].

Remark 12.1. Strictly speaking, elements of \(\mathcal{X}\) are point processes and elements of \(\mathcal{P}(\mathcal{X})\) are laws of point processes. However, in these notes, elements of \(\mathcal{X}\) are called point configurations (as above), a point process is defined as an element of \(\mathcal{P}(\mathcal{X})\), and a tagged point process is a probability measure on \(\Sigma \times \mathcal{X}\).

\subsection*{12.2. Energy lower bound in terms of the empirical field}

The first main result we wish to show is that the renormalized energy \(\mathbb{W}\) of the previous chapter naturally arises as a \(\Gamma\)-liminf (in the terminology of Chapter 3) of the next order energy F of (5.2.9), and can be seen as an infinite volume limit of F. In order to see this concretely, it suffices to use Fubini's theorem to rewrite \(\mathrm{F}\left(X_{N}^{\prime}, \mu^{\prime}\right)\) (where \(\mu^{\prime}\) is again the blown-up of \(\mu\) defined by \(\left.\mu^{\prime}(x)=\mu\left(x N^{-1 / \mathrm{d}}\right)\right)\) as
\[
\mathrm{F}\left(X_{N}^{\prime}, \mu^{\prime}\right) \simeq \frac{1}{R^{\mathrm{d}}} \int_{\mathbb{R}^{\mathrm{d}}} \mathrm{~F}^{\square_{R}(z)}\left(X_{N}^{\prime}, \mu^{\prime}\right) d z
\]
where \(R\) is any large scale (details will be given in the proof below) and \(\mathrm{F}^{\square_{R}}\) is as in (7.1.23). The idea is then to let \(N \rightarrow \infty\) so that \(X_{N}^{\prime}\) converges to an infinite point configuration, while \(\mu^{\prime}\) converges to a uniform neutralizing background \(m\), and then to let \(R \rightarrow \infty\) so as to formally transform \(\lim _{R \rightarrow \infty} \frac{1}{R^{\mathrm{d}}} \digamma^{\square}(z)\left(X_{N}^{\prime}, \mu^{\prime}\right)\) into \(\mathbb{W}(\mathcal{C}, m)\) by definition (11.2.12) and (11.2.14). The way to properly take this double limit and obtain this way a lower bound is to use the empirical field process defined above, show its tightness, and then deduce the result by Fatou's lemma.

In [Ser15, Chap. 5] we describe in more detail how this can be seen as a special case of an abstract method for proving lower bounds on energies which depend on two scales for which \(\Gamma\)-convergence is known at the small scale.

The first main result we will prove is the following. For simplicity, we present the result in the setting of the whole space, but it would work without change when working with the Neumann energy in a set \(U\).

Throughout we will use the notation
\[
\overline{\mathbb{W}}(\bar{P}, \mu):=|\Sigma| \int_{\Sigma}\left(\int \mathbb{W}(\mathcal{C}, \mu(x)) d \bar{P}^{x}(\mathcal{C})\right) d x
\]
for \(\bar{P}\) a tagged empirical point process in \(\mathcal{P}_{s}(\Sigma \times \mathcal{X})\), where \(\bar{P}^{x}\) is the disintegration of \(\bar{P}\).
Proposition 12.2 (Lower bound by the jellium renormalized energy). Let \(\mu\) be a bounded probability density on \(\mathbb{R}^{\mathrm{d}}\) with compact support \(\Sigma\) with \(\partial \Sigma \in C^{1}\) and \(\mu\) continuous in the interior of \(\Sigma\). Assume \(\left\{\mu_{N}\right\}_{N}\) is a uniformly bounded sequence of probability measures on \(\mathbb{R}^{\mathrm{d}}\) converging to \(\mu\) locally uniformly in \(\Sigma\) as \(N \rightarrow \infty\), and let \(\mu_{N}^{\prime}\) be the blown-up densities
\(\mu_{N}^{\prime}(x)=\mu_{N}\left(x N^{-\frac{1}{\mathrm{~d}}}\right)\). Let \(\left\{X_{N}\right\}_{N}\) be a sequence of \(N\)-tuples of points in \(\mathbb{R}^{\mathrm{d}}\), and let \(X_{N}^{\prime}=\) \(N^{1 / \mathrm{d}} X_{N}\) be the blown-up points.
(Global version) Assume that \(N^{-1} \mathrm{~F}\left(X_{N}^{\prime}, \mu_{N}^{\prime}\right)\) is bounded independently of \(N\), where F is as in (5.2.9). Then, up to extraction, the sequence \(\left\{\bar{P}_{N}\left[X_{N}\right]\right\}_{N}\) as in (12.1.1) converges to some \(\bar{P}\) in \(\mathcal{P}_{s, \mu}(\Sigma \times \mathcal{X})\), and we have
\[
\liminf _{N \rightarrow \infty} \frac{1}{N} \mathrm{~F}\left(X_{N}^{\prime}, \mu_{N}^{\prime}\right) \geq \overline{\mathbb{W}}(\bar{P}, \mu) .
\]
(Local version) Let \(\left\{x_{0}^{N}\right\}_{N}\) be a sequence of points converging to \(x_{0}\), a point in the interior of \(\Sigma\). There exists a constant \(M>0\) depending only on \(\mathrm{d}, \mathrm{s}\) and \(\left\|\mu_{N}\right\|_{L^{\infty}}\) such that, if \(1 \ll L \ll N^{1 / \mathrm{d}}\) as \(N \rightarrow \infty\) and if
\[
\frac{1}{L^{\mathrm{d}}} \mathrm{~F}^{\square_{L}\left(N^{1 / \mathrm{d}} x_{0}^{N}\right)}\left(X_{N}^{\prime}, \mu_{N}^{\prime}\right)+M \#\left\{X_{N}^{\prime} \cap \square_{L}\left(N^{1 / \mathrm{d}} x_{0}^{N}\right)\right\}
\]
is bounded independently of \(N\), then, up to extraction, the sequence \(\left\{P_{N}^{x_{0}^{N}}, L_{\left[X_{N}\right]}\right\}_{N}\) as in (12.1.2) converges to some \(P \in \mathcal{P}_{s}(\mathcal{X})\), and we have
\[
\liminf _{N \rightarrow \infty} \frac{1}{L^{\mathrm{d}}} \mathrm{~F}^{\square_{L}\left(N^{1 / \mathrm{d}} x_{0}^{N}\right)}\left(X_{N}^{\prime}, \mu_{N}^{\prime}\right) \geq \int \mathbb{W}\left(\mathcal{C}, \mu\left(x_{0}\right)\right) d P(\mathcal{C}) .
\]

Assuming that min \(\mathbb{W}(\cdot, m)\) is achieved, which we will prove below, the quantity in the right-hand side of (12.2.2) can be further bounded below by
\[
\overline{\mathbb{W}}(\bar{P}, \mu) \geq \int_{\Sigma} \min \mathbb{W}(\cdot, \mu(x)) d x
\]
But this expression can be further transformed by the scaling relation (11.2.18) which yields
\[
\int_{\Sigma} \min \mathbb{W}(\cdot, \mu(x)) d x=\int_{\Sigma} \mu(x)^{1+\frac{\mathrm{s}}{\mathrm{~d}}} \min \mathbb{W}(\cdot, 1)-\mathbf{1}_{\mathrm{s}=0}\left(\frac{1}{2 \mathrm{~d}} \int_{\Sigma} \mu(x) \log \mu(x) d x\right) .
\]
12.2.1. Tagged electric field process and compactness. For the proof, we will use tagged electric field processes, which encode more information than just the configuration, since a configuration can be deduced from its electric field and not the converse.

We define an electric field process as an element of \(\mathcal{P}\) (Elec) (definition of Elec in (11.1)), usually denoted by \(P^{\mathrm{e}}\) (with e like electric). We say that \(P^{\mathrm{e}}\) is stationary when it is invariant under the (push-forward by) translations \(\theta_{x} \cdot E:=E(\cdot-x)\) for any \(x \in \mathbb{R}^{\mathrm{d}} \subset \mathbb{R}^{\mathrm{d}} \times\{0\}^{k}\). We say that \(P^{\mathrm{e}}\) is compatible with \((P, m)\), where \(P\) is a point process, provided \(P^{\mathrm{e}}\) is concentrated on \(\mathrm{Elec}_{m}\) and the push-forward of \(P^{\mathrm{e}}\) by the map \(\operatorname{Conf}_{m}\) coincides with \(P\) (see the notation in Chapter 11).

Finally, we define a tagged electric field process as an element of \(\mathcal{P}(\Sigma \times\) Elec \()\), usually denoted by \(\bar{P}^{\mathrm{e}}\), whose first marginal is the normalized Lebesgue measure on \(\Sigma\). We say that \(\bar{P}^{\mathrm{e}}\) is stationary if for a.e. \(x \in \Sigma\), the disintegration measure \(\bar{P}^{\mathrm{e}, x}\) is stationary (in the previous sense). From the knowledge of a tagged electric field process \(\bar{P}^{\mathrm{e}}\) we naturally deduce that of a tagged point process \(\bar{P}\).

For each configuration \(X_{N}\) in \(\mathbb{R}^{\mathrm{d}}\), we now precisely define the tagged electric field process \(P_{N}^{\mathrm{e}}\left[X_{N}\right]\) (then we will drop the \(X_{N}\) ) by
\[
P_{N}^{\mathrm{e}}\left[X_{N}\right](x, E):=\frac{1}{|\Sigma|} \int_{\Sigma} \delta_{\left(x, \theta_{N^{1 / \mathrm{d}_{x}}} \cdot E_{N}\right)} d x
\]
where \(E_{N}=\nabla u_{N}\) as in (7.1.1) and \(\theta_{y}\) is the action of translation by \(y\).

We will need the following tightness criterion for tagged electric field processes.
Lemma 12.3 (Compactness for sets with bounded electric energy and number of points). Let \(\left\{E^{(n)}\right\}_{n}\) be a sequence of vector fields in \(\mathbb{R}^{\mathrm{d}}\), and let \(\left\{\mathcal{C}^{(n)}\right\}_{n}\) be a sequence of point configurations in \(\mathbb{R}^{\mathrm{d}}\) such that
\[
-\operatorname{div}\left(|y|^{\gamma} E^{(n)}\right)=\mathrm{c}_{\mathrm{d}, \mathrm{~s}}\left(\mathcal{C}_{n}-\mu^{(n)} \delta_{\mathbb{R}^{\mathrm{d}}}\right) \text { in } \mathbb{R}^{\mathrm{d}+\mathrm{k}},
\]
for some \(\mu^{(n)}\) converging pointwise to a constant \(m \geq 0\). Assume that there exists a constant \(C_{R}\) such that
\[
\sup _{n} \int_{\square_{R} \times \mathbb{R}^{k}}|y|^{\gamma}\left|E_{\check{r}}^{(n)}\right|^{2}+\left|\mathcal{C}^{(n)}\left(\square_{R}\right)\right|<C_{R},
\]
where \(\tilde{\mathrm{r}}\) is computed as in (11.2.3) with respect to \(\square_{R}\), the closed centered cube of sidelength \(R\) in \(\mathbb{R}^{\mathrm{d}}\).

Then there exists a vector field \(E\), which is a gradient if the \(E^{(n)}\) 's are gradients, and \(\mathcal{C}\) a configuration in \(\mathbb{R}^{\mathrm{d}}\), satisfying
\[
-\operatorname{div}\left(|y|^{\gamma} E\right)=\mathrm{c}_{\mathrm{d}, \mathrm{~s}}\left(\mathcal{C}-m \delta_{\mathbb{R}^{\mathrm{d}}}\right) \text { in } \mathbb{R}^{\mathrm{d}+\mathrm{k}},
\]
and such that, after extraction, for any compact set \(K \subset \mathbb{R}^{\mathrm{d}}, E^{(n)}\) converges weakly to \(E\) in \(L_{\text {loc }}^{p}(K)\), for \(p<\frac{\mathrm{d}+\mathrm{k}}{\mathrm{s}+1}, \mathcal{C}^{(n)}\) converges to \(\mathcal{C}\) in \(\mathcal{X}(K)\) and for every \(R>0\),
\[
\begin{array}{r}
\liminf _{n \rightarrow \infty}\left(\frac{1}{2 \mathrm{c}_{\mathrm{d}, \mathrm{~s}}} \int_{\square_{R} \times \mathbb{R}^{k}}|y|^{\gamma}\left|E_{\tilde{\mathbf{r}}}^{(n)}\right|^{2}-\frac{1}{2} \sum_{p \in \mathcal{C}^{(n)} \cap \square_{R}} \mathrm{~g}\left(\tilde{\mathrm{r}}_{p}\right)-\sum_{p \in \mathcal{C}^{(n)} \cap \square_{R}} \int_{\mathbb{R}^{\mathrm{d}}} \mathrm{f}_{\tilde{r}_{p}}(x-p) \mu^{(n)}(x) d x\right) \\
\geq \mathcal{F}^{\square}(E, m)
\end{array}
\]
where \(\mathcal{F}^{\square_{R}}\) is defined in (11.2.6).
Moreover, if \(\left\{P^{(n)}\right\}_{n}\) is a sequence of probability measures on \(L_{\text {loc }}^{p}, p<\frac{\mathrm{d}+\mathrm{k}}{\mathrm{s}+1}\), satisfying
\[
\forall R>1, \quad \int\left(\int_{\square_{R} \times \mathbb{R}^{k}}|y|^{\gamma}\left|E_{\breve{\Upsilon}}\right|^{2}+\mathcal{C}\left(\square_{R}\right)\right) d P^{(n)}(E)<C_{R}
\]
with \(C_{R}\) independent of \(n\), then the sequence \(\left\{P^{(n)}\right\}_{n}\) is tight in \(L_{\text {loc }}^{p}\) and any weak limit point \(P\) satisfies that \(P\)-a.e. \(E \in \operatorname{Elec}_{m}\) and is a gradient.

Proof. From (12.2.8), after diagonal extraction we have that for every \(k \in \mathbb{N}, \mathcal{C}^{(n)}\) converges in \(\mathcal{X}\left(\square_{k}\right)\) to some \(\mathcal{C}\), and \(E_{\check{r}}^{(n)}\) converges weakly in \(L_{|y|^{\gamma}}^{2}\left(\square_{k} \times \mathbb{R}^{\mathrm{k}}\right)\) to some vector field \(X\) such that, for every \(R>0\),
\[
\liminf _{n \rightarrow \infty} \int_{\square_{R} \times \mathbb{R}^{k}}|y|^{\gamma}\left|E_{\check{\mathbf{r}}}^{(n)}\right|^{2} \geq \int_{\square_{R}}|y|^{\gamma}|X|^{2} .
\]
On the other hand, the bound on \(\int|y|^{\gamma}\left|E_{\tilde{\mathbf{r}}}^{(n)}\right|^{2}\) and the argument of Proposition 4.23 provide a bound on \(E\) in \(L^{p}\left(\square_{k}\right)\) for \(1 \leq p<\frac{\mathrm{d}+\mathrm{k}}{\mathrm{s}+1}\), hence we may find a weak limit point \(E\) in \(\cap_{k \in \mathbb{N}} L^{p}\left(\square_{k}\right)\) which satisfies (12.2.9) by taking the limit as \(n \rightarrow \infty\) in (12.2.7) in the distributional sense.

In addition, if \(E^{(n)}=\nabla h^{(n)}\) for some \(h^{(n)}\), by taking weak limits we also have that \(E\) is a gradient. Since by definition (11.2.4) we have
\[
E_{\tilde{\mathfrak{r}}}^{(n)}=E^{(n)}-\sum_{p \in \mathcal{C}^{(n)}} \nabla \mathrm{f}_{\tilde{\mathfrak{r}}_{p}}(\cdot-p),
\]
with \(\tilde{\mathrm{r}}\) computed with respect to \(\square_{R}\), taking the weak \(n \rightarrow \infty\) limit and using the continuity of \(\tilde{\mathrm{r}}_{p}\) with respect to the configuration, we must have
\[
X=E-\sum_{p \in \mathcal{C}} \nabla \mathrm{f}_{\tilde{\mathrm{r}}_{p}}(\cdot-p),
\]
and we recognize the right-hand side as equal to \(E_{\widetilde{\mathrm{r}}}\) (relative to \(\square_{R}\) ). From (12.2.12) we thus have for every \(R>0\),
\[
\liminf _{n \rightarrow \infty} \int_{\square_{R} \times \mathbb{R}^{k}}|y|^{\gamma}\left|E_{\check{\mathbf{r}}}^{(n)}\right|^{2} \geq \int_{\square_{R} \times \mathbb{R}^{k}}|y|^{\gamma}\left|E_{\breve{r}}\right|^{2} .
\]
The upper bound of the left-hand side implies that the right-hand side is finite, which we claim implies in the situation \(\mathrm{s} \geq 0\) that \(\mathrm{r}_{p}\) cannot be 0 for any point \(p\) in \(\mathcal{C}\). Indeed, if \(\mathrm{r}_{p}=0\) this means by definition (11.2.2) that the point \(p\) comes with multiplicity \(q \geq 2\), and that \(E_{\mathrm{r}}=E\) in a neighborhood of \(p\) (because then \(\mathrm{f}_{\mathrm{r}_{p}}=0\) ). We would thus have a vector field defined in a ball \(B(p, r)\) for some \(r>0\) satisfying
\[
-\operatorname{div}\left(|y|^{\gamma} E\right)=\mathrm{c}_{\mathrm{d}, \mathrm{~s}}\left(q \delta_{p}-m \delta_{\mathbb{R}^{\mathrm{d}}}\right) \quad \text { in } B(p, r) \times \mathbb{R}^{\mathrm{k}}
\]
and such that \(\int_{B(p, r)}|y|^{\gamma}|E|^{2}<\infty\). We may reason as in (4.4.17)-(4.4.18) that if \(r\) is small enough, by Cauchy-Schwarz and Green's theorem we have
\[
\begin{aligned}
\int_{B(p, r)}|y|^{\gamma}|E|^{2} \geq \int_{0}^{r} \int_{\partial B(p, t)}|y|^{\gamma}|E \cdot \nu|^{2} \geq & \int_{0}^{r}\left(\int_{\partial B(p, t)}|y|^{\gamma} E \cdot \nu\right)^{2} \frac{1}{\int_{\partial B(p, t)}|y|^{\gamma}} d t \\
& \geq c \int_{0}^{r} \frac{1}{t^{\mathrm{d}-1+\mathrm{k}+\gamma}} d t=c \int_{0}^{r} t^{-\mathrm{s}-1} d t
\end{aligned}
\]
by (2.2.4), The right-hand side is always infinite if \(\mathrm{s} \geq 0\), a contradiction.
We now know that if \(\mathrm{s} \geq 0, \tilde{\mathrm{r}}_{p}>0\) for the points of the limiting configuration in \(\square_{R}\), thus the definition of \(\mathcal{F}^{\square}(E, m)\) only involves the first case of (11.2.6). To prove (12.2.10), in view of (12.2.13), it thus remains to check that in the case \(\mathrm{s} \geq 0\) (otherwise these terms do not appear) \(-\frac{1}{2} \sum_{p \in \square_{R}} \mathrm{~g}\left(\tilde{\mathrm{r}}_{p}\right)\) and \(-m \sum_{p \in \square_{R}} \int \mathrm{f}_{\tilde{\mathrm{r}}_{p}}(x-p)\) are lower semi-continuous with respect to the convergence of the configuration, which they are by continuity of the definition of \(\tilde{r}\) and closedness of the cubes.

We now turn to the statement about tightness. For any \(\varepsilon>0\) and integer \(k\), defining
\[
\mathcal{K}_{\varepsilon, k}=\left\{(x, E), \int_{\square_{k} \times \mathbb{R}^{k}}|y|^{\gamma}\left|E_{\breve{\Upsilon}}\right|^{2}+\mathcal{C}\left(\square_{k}\right)<\frac{C 2^{k} C_{k}}{\varepsilon}\right\}
\]
for that same constant \(C\), we have that \(P^{(n)}\left(\mathcal{K}_{\varepsilon, k}^{c}\right)<\varepsilon 2^{-k}\) hence
\[
P^{(n)}\left(\left(\cap_{k} \mathcal{K}_{\varepsilon, k}\right)^{c}\right)=P^{(n)}\left(\cup_{k} \mathcal{K}_{\varepsilon, k}^{c}\right)<\varepsilon .
\]
But \(\cap_{k} \mathcal{K}_{\varepsilon, k}\) is a compact set in \(L_{\text {loc }}^{p}\) by the above results. Thus we conclude that the sequence is tight, and it satisfies the stated properties in view of the above. \(\square\)
12.2.2. Proof of Proposition 12.2. Step 1. Fubini rewriting. For each configuration \(X_{N}\), let \(P_{N}^{\mathrm{e}}\left[X_{N}\right]\) be as in (12.2.6). The idea of the Fubini rewriting can be explained by the following calculation, simplifying F into \(\int_{\mathbb{R}^{\mathrm{d}}}\left|\nabla u_{N}\right|^{2}\) where \(E_{N}=\nabla u_{N}\) : by definition (12.2.6) it holds that for any \(R>0, \square_{R}\) being the closed centered cube of sidelength \(R\),
\[
\int\left(f_{\square_{R}}|E|^{2}\right) d P_{N}^{\mathrm{e}}\left[X_{N}\right](x, E)=\frac{1}{|\Sigma|} \int_{\Sigma}\left(f_{\square_{R}}\left|\nabla u_{N}\left(N^{1 / \mathrm{d}} x+\cdot\right)\right|^{2}\right) d x .
\]
Then, using the change of variables \(z=N^{1 / \mathrm{d}} x+y\) and Fubini's theorem, we may write
\[
\begin{aligned}
\int\left(f_{\square_{R}}|E|^{2}\right) d P_{N}^{\mathrm{e}}\left[X_{N}\right](x, E) & =\frac{1}{R^{\mathrm{d}}|\Sigma|} \int_{\Sigma}\left(\int \mathbf{1}_{\square_{R}}(y)\left|\nabla u_{N}\left(N^{1 / \mathrm{d}} x+y\right)\right|^{2} d y\right) d x \\
& \leq \frac{1}{R^{\mathrm{d}}|\Sigma|} \int\left(\int_{\mathbb{R}^{\mathrm{d}}}\left|\nabla u_{N}\left(N^{1 / \mathrm{d}} x+y\right)\right|^{2} d x\right) \mathbf{1}_{\square_{R}}(y) d y \\
& =\frac{1}{N|\Sigma|} \int_{\mathbb{R}^{\mathrm{d}}}\left|\nabla u_{N}\right|^{2}
\end{aligned}
\]
and the right-hand side is our simplified version of \(\frac{1}{N|\Sigma|} \mathrm{F}\left(X_{N}, \mu_{N}^{\prime}\right)\). Thus to bound from below \(\frac{1}{N} \mathrm{~F}\left(X_{N}, \mu_{N}^{\prime}\right)\) it suffices to take the limit of \(P_{N}^{\mathrm{e}}\left[X_{N}\right]\) and use Fatou's lemma.

Let us now implement this precisely. The main point is that we want to work with positive and coercive quantities, in order to obtain tightness and use Fatou's lemma. To do so, we add to the energy a large constant times the number of points.

For any \(z \in \square_{R}(0)\), using the superadditivity property (4.5.3) (equivalent to (7.1.25) in the general Riesz case) we find that
\[
\mathrm{F}\left(X_{N}^{\prime}, \mu_{N}^{\prime}\right) \geq \sum_{q \in(R \mathbb{Z})^{\mathrm{d}}} \mathrm{~F}^{\square_{R}(z+q)}\left(X_{N}^{\prime}, \mu_{N}^{\prime}\right)
\]
where by definition (4.5.2)
\[
\begin{aligned}
& \mathrm{F}^{\square_{R}(z)}\left(X_{N}^{\prime}, \mu_{N}^{\prime}\right) \\
& =\frac{1}{2 \mathrm{c}_{\mathrm{d}, \mathrm{~s}}} \int_{\square_{R}(z) \times \mathbb{R}^{\mathrm{k}}}|y|^{\gamma}\left|\nabla u_{N, \tilde{\mathrm{r}}}\right|^{2}-\frac{1}{2} \sum_{x_{i}^{\prime} \in \square_{R}(z)} \mathrm{g}\left(\tilde{\mathrm{r}}_{i}\right)-\sum_{x_{i}^{\prime} \in \square_{R}(z)} \int_{\mathbb{R}^{\mathrm{d}}} \mathrm{f}_{\tilde{\mathrm{r}}_{i}}\left(x_{i}^{\prime}-y\right) d \mu_{N}^{\prime}(y)
\end{aligned}
\]
with \(\tilde{\mathrm{r}}\) computed relative to \(\square_{R}(z)\) as in (4.5.1) with \(\lambda=1\) or as in (7.1.26). Thus, after averaging over \(z \in \square_{R}(0)\),
\[
\mathrm{F}\left(X_{N}^{\prime}, \mu_{N}^{\prime}\right) \geq \frac{1}{R^{\mathrm{d}}} \int_{\square_{R}(0)} \sum_{q \in(R \mathbb{Z})^{\mathrm{d}}} \mathrm{~F}^{\square_{R}(z+q)}\left(X_{N}^{\prime}, \mu_{N}^{\prime}\right) d z=\frac{1}{R^{\mathrm{d}}} \int_{\mathbb{R}^{\mathrm{d}}} \mathrm{~F}^{\square_{R}(z)}\left(X_{N}^{\prime}, \mu_{N}^{\prime}\right) d z,
\]
and arguing in the same way, for any \(M>0\),
\[
\mathrm{F}\left(X_{N}^{\prime}, \mu_{N}^{\prime}\right)+M N \geq \frac{1}{R^{\mathrm{d}}} \int_{\mathbb{R}^{\mathrm{d}}} \mathrm{~F}^{\square_{R}(z)}\left(X_{N}^{\prime}, \mu_{N}^{\prime}\right) d z+\frac{M}{R^{\mathrm{d}}} \int_{\mathbb{R}^{\mathrm{d}}} \#\left\{X_{N}^{\prime} \cap \square_{R}(z)\right\} d z
\]
By the local uniform convergence assumption on \(\left\{\mu_{N}^{\prime}\right\}_{N}\) and continuity assumption on \(\mu\), we may write that for \(x_{i}^{\prime} \in \square_{R}(z)\), for \(R\) fixed and as \(N \rightarrow \infty\),
\[
\int \mathrm{f}_{\tilde{\mathrm{r}}_{i}}\left(x_{i}^{\prime}-y\right) d \mu_{N}^{\prime}(y)=\left(\mu\left(z N^{-1 / \mathrm{d}}\right)+o_{N}(1)\right) \int \mathrm{f}_{\widetilde{\mathrm{r}}_{i}}\left(x_{i}^{\prime}-y\right) d y .
\]

Using that \(\int\left|\mathrm{f}_{\tilde{r}_{i}}\left(x_{i}^{\prime}-y\right) d y\right| \leq C \tilde{\mathbf{r}}_{i}^{\mathrm{d}-\mathrm{s}} \leq C\) by (4.1.27), we may thus write
\[
\begin{aligned}
\mathrm{F}^{\square_{R}(z)}\left(X_{N}^{\prime}, \mu_{N}^{\prime}\right)=\frac{1}{2 \mathrm{c}_{\mathrm{d}, \mathrm{~s}}} & \int_{\square_{R}(z) \times \mathbb{R}^{\mathrm{k}}}|y|^{\gamma}\left|\nabla u_{N, \tilde{\mathrm{r}}}\right|^{2}-\frac{1}{2} \sum_{x_{i}^{\prime} \in \square_{R}(z)} \mathrm{g}\left(\tilde{\mathrm{r}}_{i}\right) \\
& \quad-\mu\left(z N^{-1 / \mathrm{d}}\right) \sum_{x_{i}^{\prime} \in \square_{R}(z)} \int \mathrm{f}_{\tilde{\mathrm{r}}_{i}}\left(x_{i}^{\prime}-y\right) d y+o_{N}(1) \mathcal{C}\left(\square_{R}(z)\right) .
\end{aligned}
\]
Let us now define for \(x \in \Sigma, E \in L_{\mathrm{loc}}^{p}, p<\frac{\mathrm{d}+\mathrm{k}}{\mathrm{s}+1}\),
\[
\begin{aligned}
f_{N, R}(x, E):=\chi_{N}(x, E) \frac{1}{R^{\mathrm{d}}}\left(\frac{1}{2 \mathrm{c}_{\mathrm{d}, \mathrm{~s}}} \int_{\square_{R}(0) \times \mathbb{R}^{\mathrm{k}}}|y|^{\gamma}\left|E_{\breve{\Upsilon}}\right|^{2}\right. & -\frac{1}{2} \sum_{p \in \mathcal{C} \cap \square_{R}(0)} \mathrm{g}\left(\tilde{\mathrm{r}}_{p}\right) \\
& \left.\quad-\mu(x) \sum_{p \in \mathcal{C} \cap \square_{R}(0)} \int \mathrm{f}_{\tilde{\mathrm{r}}_{p}}(p-y) d y+M \mathcal{C}\left(\square_{R}\right)\right)
\end{aligned}
\]
and
\[
\begin{aligned}
f_{R}(x, E):=\chi(x, E) \frac{1}{R^{\mathrm{d}}}\left(\frac{1}{2 \mathrm{c}_{\mathrm{d}, \mathrm{~s}}} \int_{\square_{R}(0) \times \mathbb{R}^{\mathrm{k}}}|y|^{\gamma}\left|E_{\breve{\mathrm{r}}}\right|^{2}\right. & -\frac{1}{2} \sum_{p \in \mathcal{C} \cap \square_{R}(0)} \mathrm{g}\left(\tilde{\mathrm{r}}_{p}\right) \\
& \left.\quad-\mu(x) \sum_{p \in \mathcal{C} \cap \square_{R}(0)} \int \mathrm{f}_{\tilde{\mathrm{r}}_{p}}(p-y) d y+M \mathcal{C}\left(\square_{R}\right)\right)
\end{aligned}
\]
where \(\chi_{N}\) and \(\chi\) are defined as
\[
\chi_{N}(x, E):= \begin{cases}1 & \text { if } E=\nabla u_{N}\left(N^{1 / \mathrm{d}} x+\cdot\right) \\ +\infty & \text { otherwise }\end{cases}
\]
and
\[
\chi(x, E):= \begin{cases}1 & \begin{array}{l}
\text { if } E \text { is a gradient and s.t. }-\operatorname{div}\left(|y|^{\gamma} E\right)=\mathrm{c}_{\mathrm{d}, \mathrm{~s}}\left(\sum_{p \in \mathcal{C}} \delta_{p}-\mu(x) \delta_{\mathbb{R}^{\mathrm{d}}}\right) \\
\\
\quad \text { with only simple points in } \square_{R} \text { if } \mathrm{s} \geq 0
\end{array} \\
+\infty \quad \text { otherwise }\end{cases}
\]
and \(\tilde{\mathrm{r}}\) is as in (11.2.3).
Choosing \(M>1+C_{0}+C \sup _{N}\left\|\mu_{N}^{\prime}\right\|_{L^{\infty}}\) with \(C\) depending only on \(\mathrm{d}, \mathrm{s}\) and \(C_{0}\) the constant of (11.2.9), in view of that inequality, there exists a constant \(C>0\) such that
\[
C f_{N, R}(x, E) \geq \frac{1}{R^{\mathrm{d}}}\left(\int_{\square_{R} \times \mathbb{R}^{\mathrm{k}}}|y|^{\gamma}\left|E_{\breve{\mathrm{r}}}\right|^{2}+\mathcal{C}\left(\square_{R}\right)\right) \geq 0 .
\]

In view of (12.2.6), after using Fubini's theorem as in (12.2.15) we may rewrite (12.2.19) and (12.2.20) as
\[
\mathrm{F}\left(X_{N}^{\prime}, \mu_{N}^{\prime}\right)+M N \geq N|\Sigma|\left(1+o_{N}(1)\right) \int f_{N, R}(x, E) d P_{N}^{\mathrm{e}}(x, E) .
\]

Step 2. Tightness and lower bound. The upper bound assumed on \(\mathrm{F}\left(X_{N}^{\prime}, \mu_{N}^{\prime}\right)\) and (12.2.24) imply that \(\int f_{N, R}(x, E) d P_{N}^{\mathrm{e}}(x, E)\) is bounded independently of \(N\). In view of
(12.2.23), it follows that
\[
\int\left(\int_{\square_{R} \times \mathbb{R}^{k}}|y|^{\gamma}\left|E_{\breve{\Upsilon}}\right|^{2}+\mathcal{C}\left(\square_{R}\right)\right) d P_{N}^{\mathrm{e}}(x, E)<C R^{\mathrm{d}}
\]
where \(C\) is a constant independent of \(N\). By the second part of Lemma 12.3, we deduce that, up to extraction, \(P_{N}^{\mathrm{e}} \rightarrow \bar{P}^{\mathrm{e}}\) weakly for some tagged electric field process \(\bar{P}^{\mathrm{e}}\).

In addition the results of Lemma 12.3 and the definition of \(\chi_{N}\) and \(\chi\) ensure that if \(x_{N} \rightarrow x\) and \(E_{N} \rightarrow E\) (weakly in \(L_{\text {loc }}^{p}\) ), we have
\[
\liminf _{N \rightarrow \infty} f_{N, R}\left(x_{N}, E_{N}\right) \geq f_{R}(x, E) .
\]
Combining this with the weak convergence of \(P_{N}^{\mathrm{e}}\) to \(\bar{P}^{\mathrm{e}}\) we deduce that for each \(R \geq 1\), we have
\[
\liminf _{N \rightarrow \infty} \int f_{N, R}(x, E) d P_{N}^{\mathrm{e}}(x, E) \geq \int f_{R}(x, E) d \bar{P}^{\mathrm{e}}(x, E),
\]
in other words, returning to (12.2.24),
\[
\liminf _{N \rightarrow \infty} \frac{1}{N} \mathrm{~F}\left(X_{N}^{\prime}, \mu_{N}^{\prime}\right)+M \geq|\Sigma| \int f_{R}(x, E) d \bar{P}^{\mathrm{e}}(x, E)
\]
Since \(f_{R}(x, E)\) is defined to be \(+\infty\) for \(E \notin \operatorname{Elec}_{\mu(x)}\), we also deduce that \(\bar{P}^{\mathrm{e}}\)-a.e. \((x, E)\), we have \(E \in \operatorname{Elec}_{\mu(x)}\) and \(E\) is a gradient. In the same way, if \(\mathrm{s} \geq 0\), for \(\bar{P}^{\mathrm{e}}\)-a.e. \((x, E)\) the points of \(\operatorname{Conf}_{\mu(x)}(E)\) (see Definition 11.1) are simple.

Step 3. Stationarity and conclusion. To finish, let us justify that \(\bar{P}^{\mathrm{e}}\) is stationary. Observe that for every \(x\), thanks to the assumed regularity of \(\partial \Sigma\), we have
\[
\lim _{\varepsilon \rightarrow 0} \frac{|(\Sigma+\varepsilon x) \triangle \Sigma|}{|\Sigma|}=0
\]
where \(\triangle\) denotes the symmetric difference of sets. Consider a test-function \(\Phi \in C^{0}\left(\Sigma \times L_{\text {loc }}^{p}\right)\) and \(y \in \mathbb{R}^{\mathrm{d}}\). Since \(\bar{P}^{\mathrm{e}}=\lim _{N \rightarrow \infty} P_{N}^{\mathrm{e}}\), we may thus write
\[
\begin{aligned}
& \int \Phi\left(x, \theta_{y} E\right) d \bar{P}^{\mathrm{e}}=\lim _{N \rightarrow \infty} \frac{1}{|\Sigma|} \int_{\Sigma} \Phi\left(x, \theta_{N^{1 / \mathrm{d}} x+y} E_{N}\right) d x \\
= & \lim _{N \rightarrow \infty} \frac{1}{|\Sigma|} \int_{\Sigma} \Phi\left(x, \theta_{N^{1 / \mathrm{d}}\left(x+y N^{-1 / \mathrm{d}}\right)} E_{N}\right) d x=\lim _{N \rightarrow \infty} \int \Phi(x, E) d P_{N}^{\mathrm{e}}=\lim _{N \rightarrow \infty} \int \Phi(x, E) d \bar{P}^{\mathrm{e}},
\end{aligned}
\]
hence \(\bar{P}^{\mathrm{e}}\) is stationary. Pushing forward by the map \(E \mapsto\left(-\frac{1}{\mathrm{c}_{\mathrm{d}, \mathrm{s}}} \operatorname{div}\left(|y|^{\gamma} E\right)+\mu_{N}^{\prime} \delta_{\mathbb{R}^{\mathrm{d}}}\right)\) naturally yields the convergence of \(\bar{P}_{N}\left[X_{N}\right]\), defined in (12.1.1) to some \(\bar{P} \in \mathcal{P}_{s}(\Sigma \times \mathcal{X})\).

By stationarity of \(\bar{P}^{\mathrm{e}}\), we now also have
\[
\int f_{R}(x, E) d \bar{P}^{\mathrm{e}}(x, E)=\int\left(\lim _{R \rightarrow \infty} f_{R}(x, E)\right) d \bar{P}^{\mathrm{e}}(x, E)
\]
Inserting into (12.2.25), we obtain
\[
\liminf _{N \rightarrow \infty} \frac{1}{N} \mathrm{~F}\left(X_{N}^{\prime}, \mu_{N}^{\prime}\right)+M \geq|\Sigma| \int\left(\lim _{R \rightarrow \infty} f_{R}(x, E)\right) d \bar{P}^{\mathrm{e}}(x, E) .
\]
We may then rewrite \(f_{R}\) as \(\chi\left(\frac{1}{R^{\mathrm{d}}} \mathcal{F}^{\square_{R}}(E, \mu(x))+\frac{M}{R^{\mathrm{d}}} \mathcal{C}\left(\square_{R}\right)\right)\) in the notation of (11.2.6). Thus by definition (11.2.12) and Lemma 11.9,
\[
\lim _{R \rightarrow \infty} f_{R}(x, E)=\mathcal{W}(E, \mu(x))+M \mu(x), \quad \bar{P}^{\mathrm{e}}(x, E)-a . e .,
\]
hence we have obtained
\[
\liminf _{N \rightarrow \infty} \frac{1}{N} \mathrm{~F}\left(X_{N}^{\prime}, \mu_{N}^{\prime}\right)+M \geq|\Sigma| \int(\mathcal{W}(E, \mu(x))+M \mu(x)) d \bar{P}^{\mathrm{e}}(x, E)
\]
Since the first marginal of \(\bar{P}^{\mathrm{e}}\) is the normalized Lebesgue measure on \(\Sigma\) and since \(\int \mu(x) d x=\) 1, it follows that
\[
\liminf _{N \rightarrow \infty} \frac{1}{N} \mathrm{~F}\left(X_{N}^{\prime}, \mu_{N}^{\prime}\right) \geq|\Sigma| \int \mathcal{W}(E, \mu(x)) d \bar{P}^{\mathrm{e}}(x, E)
\]
Using the definition (11.2.14) we get the further lower bound
\[
\liminf _{N \rightarrow \infty} \frac{1}{N} \mathrm{~F}\left(X_{N}^{\prime}, \mu^{\prime}\right) \geq|\Sigma| \int \mathbb{W}(\mathcal{C}, \mu(x)) d \bar{P}^{\mathrm{e}}(x, E)
\]
and projecting this onto the tagged point processes \(\bar{P}\), with (12.2.1) we obtain the result (12.2.2).

Step 4. Localized version. We next turn to the localized version of the result. Given the cube \(\square_{L}\left(N^{1 / \mathrm{d}} x_{0}^{N}\right)\) with \(1 \ll L \ll N^{1 / \mathrm{d}}\), let now
\[
P_{N}^{x_{0}^{N}, L, \mathrm{e}}(E):=\int_{\square_{L}\left(N^{1 / \mathrm{d}} x_{0}^{N}\right)} \delta_{\theta_{x} \cdot E_{N}} d x
\]
Instead of (12.2.19) we write that for any \(R<L\), we have
\[
\begin{aligned}
& \mathrm{F}^{\square_{L}\left(N^{1 / \mathrm{d}} x_{0}^{N}\right)}\left(X_{N}^{\prime}, \mu_{N}^{\prime}\right)+M \# I_{\square_{L}\left(N^{1 / \mathrm{d}} x_{0}^{N}\right)} \\
& \quad \geq \frac{1}{R^{\mathrm{d}}} \int_{z \in \square_{L-R}\left(N^{1 / \mathrm{d}} x_{0}^{N}\right)}\left(\mathrm{F}^{\square_{R}(z)}\left(X_{N}^{\prime}, \mu_{N}^{\prime}\right)+M \# I_{\square_{R}(z)}\right) d z .
\end{aligned}
\]
With (12.2.22), we may rewrite this as
\[
\mathrm{F}^{\square}{ }_{L}\left(N^{1 / \mathrm{d}} x_{0}^{N}\right)\left(X_{N}^{\prime}, \mu_{N}^{\prime}\right)+M \# I_{\square_{L}\left(N^{1 / \mathrm{d}} x_{0}^{N}\right)} \geq(L-R)^{\mathrm{d}}\left(1+o_{N}(1)\right) \int f_{R}\left(x_{0}^{N}, E\right) d P_{N}^{x_{0}^{N}, L-R}(E) .
\]
Since we assume that the left-hand side is bounded by \(C L^{\mathrm{d}}\), if \(L \gg R\) the same proof as in Step 2 implies that \(\left\{P_{N}(E)^{x_{0}^{N}, L-R, \mathrm{e}}\right\}_{N}\) is tight, hence has a subsequential limit \(P^{\mathrm{e}}\) which is proven as in Step 3 to be stationary, and
\[
\liminf _{N \rightarrow \infty} \frac{1}{L^{\mathrm{d}}}\left(\mathrm{~F}^{\square_{L}\left(N^{1 / \mathrm{d}} x_{0}^{N}\right)}\left(X_{N}^{\prime}, \mu_{N}^{\prime}\right)+M \# I_{\square_{L}\left(N^{1 / \mathrm{d}} x_{0}^{N}\right)}\right) \geq \int f_{R}\left(x_{0}, E\right) d P^{\mathrm{e}} .
\]
Letting \(N \rightarrow \infty\), then \(R \rightarrow \infty\) with \(R \ll L\), and using (12.2.28), we obtain
\[
\liminf _{N \rightarrow \infty} \frac{1}{L^{\mathrm{d}}}\left(\mathrm{~F}^{\square_{L}\left(N^{1 / \mathrm{d}} x_{0}^{N}\right)}\left(X_{N}^{\prime}, \mu_{N}^{\prime}\right)+M \# I_{\square_{L}\left(N^{1 / \mathrm{d}} x_{0}^{N}\right)}\right) \geq \int \mathcal{W}\left(E, \mu\left(x_{0}\right)\right) d P^{\mathrm{e}}(E)+M \mu\left(x_{0}\right) .
\]
Moreover, we note that when \(R \ll L, P_{N}(E)^{x_{0}^{N}, L-R, \mathrm{e}}\) and \(P_{N}(E)^{x_{0}^{N}, L, \mathrm{e}}\) have the same limit, \(P^{\mathrm{e}}\). Projecting onto point processes we obtain that, \(P\) being the (subsequential) limit of \(P_{N}^{x_{0}^{N}, L}\left[X_{N}\right]\),
\[
\liminf _{N \rightarrow \infty} \frac{1}{L^{\mathrm{d}}}\left(\mathrm{~F}^{\square_{L}\left(N^{1 / \mathrm{d}} x_{0}^{N}\right)}\left(X_{N}^{\prime}, \mu_{N}^{\prime}\right)+M \# I_{\square_{L}\left(N^{1 / \mathrm{d}} x_{0}^{N}\right)}\right) \geq \int \mathbb{W}\left(\mathcal{C}, \mu\left(x_{0}\right)\right) d P(\mathcal{C})+M \mu\left(x_{0}\right) .
\]
As above, in view of Lemma 11.9, we also have \(L^{-\mathrm{d}} \# I_{\square_{L}\left(N^{1 / \mathrm{d}} x_{0}^{N}\right)} \rightarrow \mu\left(x_{0}\right)\) as \(N \rightarrow \infty\) if the left-hand side is finite. We can thus finally conclude that (12.2.3) holds.

\subsection*{12.3. Lower semi-continuity and existence of minimizers for \(\mathbb{W}\)}

With the same proof idea we can now finally give the proof of existence of minimizers of the renormalized energy.

Corollary 12.4 (Existence of minimizers for \(\mathcal{W}\) and \(\mathbb{W}\) ). The functions \(\mathcal{W}(\cdot, 1)\) and \(\mathbb{W}(\cdot, 1)\) admit a minimizer and \(\min _{\text {gradients }} \mathcal{W}(\cdot, 1)=\min \mathbb{W}(\cdot, 1)\).

Proof. The proof is analogous to the previous one: returning to the definitions (11.2.12) and (11.2.14), let \(E^{n}\) be a sequence of gradients in \(L_{\text {loc }}^{p}, p<\frac{\mathrm{d}+\mathrm{k}}{\mathrm{s}+1}\), such that \(\mathcal{W}\left(E^{n}, 1\right) \rightarrow\) \(\inf \mathbb{W}(\cdot, 1)\), let \(\mathcal{C}^{n}\) be the associated configuration, and let \(R_{n} \rightarrow \infty\) be such that
\[
\begin{array}{r}
\lim _{n \rightarrow \infty} \frac{1}{\left(R_{n}\right)^{\mathrm{d}}}\left(\int_{\square_{R_{n}}} \frac{1}{2 \mathrm{c}_{\mathrm{d}}}\left|E_{\breve{\mathrm{r}}}^{n}\right|^{2}-\sum_{p \in \square_{R_{n}}} \mathrm{~g}\left(\tilde{\mathrm{r}}_{p}\right)-\sum_{p \in \square_{R_{n}}} \int \mathrm{f}_{\tilde{\mathrm{r}}_{p}}(x-p) d x\right)+C_{0}\left(\frac{\mathcal{C}^{n}\left(\square_{R_{n}}\right)}{\left(R_{n}\right)^{\mathrm{d}}}-1\right) \\
=\inf \mathbb{W}(\cdot, 1) .
\end{array}
\]
Defining \(P_{n}\) to be
\[
\int_{\square_{R_{n}}} \delta_{\theta_{x} \cdot E^{n}} d x
\]
we obtain, exactly as in the proof above (noting that here it was important to make the definition such that the quantity \(\mathcal{F}^{\square_{R}}\) is superadditive)
\[
\inf _{\text {gradients }} \mathcal{W}(\cdot, 1)=\inf \mathbb{W}(\cdot, 1)=\lim _{n \rightarrow \infty} \mathcal{W}\left(E^{n}, 1\right) \geq \int \mathcal{W}(E, 1) d P^{\mathrm{e}}(E) \geq \int \mathbb{W}(\mathcal{C}, 1) d P(\mathcal{C}),
\]
where \(P^{\mathrm{e}}\) is a stationary limit point (up to extraction) of \(P_{n}\), and \(P\) is its push-forward by \(E \mapsto \mathrm{c}_{\mathrm{d}, \mathrm{s}}\left(-\operatorname{div}\left(|y|^{\gamma} E\right)+\delta_{\mathbb{R}^{\mathrm{d}}}\right)\). Moreover, \(P_{n}\) being supported on gradient vector-fields, \(P\) also is. Thus minimizers must exist, and \(P^{\mathrm{e}}\) must be concentrated on minimizers of \(\mathcal{W}(\cdot, 1)\) over gradients and \(P\) on minimizers of \(\mathbb{W}(\cdot, 1)\). We can prove in the same way the existence of minimizers of \(\mathcal{W}(\cdot, 1)\) without restriction to gradients. \(\square\)

Using again the same proof we obtain the following lemma which will be important for the proof of the Large Deviations Principle in the next chapter.

Lemma 12.5. The maps
\[
P \mapsto \int \mathbb{W}(\mathcal{C}, m) d P(\mathcal{C}), \quad P \mapsto \overline{\mathbb{W}}(\bar{P}, \mu),
\]
are lower semi-continuous on the space \(\mathcal{P}_{s}(\mathcal{X})\), respectively \(\mathcal{P}_{s}(\Sigma \times \mathcal{X})\). In addition, their sub-level sets are compact on these spaces. Thus, they are good rate functions in the sense of Definition 3.8.

Before proving the lemma, we need the following.
Lemma 12.6 (Lifting stationary point processes to electric processes). Let \(m \geq 0\) and \(P \in \mathcal{P}_{s}(\mathcal{X})\) such that \(\int \mathbb{W}(\mathcal{C}, m) d P(\mathcal{C})<\infty\). There exists \(P^{\mathrm{e}}\) a stationary probability measure on \(\mathrm{Elec}_{m}\), concentrated on gradients \({ }^{2}\) such that the push-forward of \(P^{\mathrm{e}}\) by \(\operatorname{Conf}_{m}\) equals \(P\) and such that
\[
\int \mathcal{W}(E, m) d P^{\mathrm{e}}(E)=\int \mathbb{W}(\mathcal{C}, m) d P(\mathcal{C}) .
\]

\footnotetext{
\({ }^{2}\) we recall that a probability measure \(P\) is concentrated on \(S\) if for every \(S^{\prime}, P\left(S^{\prime}\right)=0\) if \(S \cap S^{\prime}=\varnothing\)
}

Proof. Let \(P\) be as in the assumption. For \(P\)-a.e. \(\mathcal{C}\), the energy \(\mathbb{W}(\mathcal{C}, m)\) is finite and according to Lemma 11.8 we may find a gradient electric field \(E \in \operatorname{Elec}(\mathcal{C}, m)\) such that \(\mathcal{W}(E, m)=\mathbb{W}(\mathcal{C}, m)\). Let \(P^{\mathrm{e}}\) be the push-forward of \(P\) by this map \(\mathcal{C} \mapsto E\). It may happen that \(P^{\mathrm{e}}\) is not stationary. In that case we consider a stationarizing sequence, namely a sequence of averages of translations of \(P^{\mathrm{e}}\) over large hypercubes. Each element of this sequence is still compatible with \(P\) (because \(P\) is stationary) and has the correct energy. Any limit point of that sequence is stationary, has the correct energy, and is still compatible with \(P\). □

Proof of Lemma 12.5. We only prove the first result, the second one follows easily from the first using Fatou's lemma and the fact that \(\mathbb{W}\) is bounded below (Remark 11.7). Assume that \(P_{n} \rightarrow P\) in \(\mathcal{P}_{s}(\mathcal{X})\). We may assume without loss of generality that \(\sup _{n} \int \mathbb{W}(\mathcal{C}, m) d P_{n}(\mathcal{C})<C\). By Lemma 12.6, we may lift \(P_{n}\) into \(P_{n}^{\mathrm{e}}\) which is stationary and such that
\[
\int \mathbb{W}(\mathcal{C}, m) d P_{n}(\mathcal{C})=\int \mathcal{W}(E, m) d P_{n}^{\mathrm{e}}(E)=\int \limsup _{R \rightarrow \infty} \frac{\mathcal{F}^{\square_{R}}(E, m)}{R^{\mathrm{d}}} d P_{n}^{\mathrm{e}}(E)
\]
in view of the formula (11.2.22). Since \(P_{n}^{\mathrm{e}}\) is stationary, we may also write that for all \(R>0\),
\[
\int \limsup _{R \rightarrow \infty} \frac{\mathcal{F}^{\square_{R}}(E, m)}{R^{\mathrm{d}}} d P_{n}^{\mathrm{e}}(E)=\frac{1}{R^{\mathrm{d}}} \int \mathcal{F}^{\square_{R}}(E, m) d P_{n}^{\mathrm{e}}(E) .
\]
Since we assumed \(\int \mathbb{W}(\mathcal{C}, m) d P_{n}(\mathcal{C})<C\), in view of (11.2.13), we have
\[
\frac{1}{R^{\mathrm{d}}} \int\left(\int_{\square_{R} \times \mathbb{R}^{\mathrm{k}}}|y|^{\gamma}\left|E_{\breve{\mathrm{r}}}\right|^{2}+\mathcal{C}\left(\square_{R}\right)\right) d P_{n}^{\mathrm{e}}(E)<C^{\prime} .
\]
By Lemma 12.3, we then deduce that \(\left\{P_{n}^{\mathrm{e}}\right\}_{n}\) is tight, and we may assume, up to extraction that \(\left\{P_{n}^{\mathrm{e}}\right\}_{n}\) converges to a limit \(P^{\mathrm{e}}\), which is stationary and concentrated on gradients, hence we obtain the compactness of the sub-level sets. By compatibility, we must have that the push-forward of \(P^{\mathrm{e}}\) by \(\operatorname{Conf}_{m}\) equals \(P\). We may then conclude with the lower semi-continuity of \(\mathcal{F}^{\square_{R}}\) (application of (12.2.10) with \(\mu^{(n)}=m\) ) and using the stationarity of \(P\), that
\[
\begin{aligned}
\liminf _{n \rightarrow \infty} \int \mathbb{W}(\mathcal{C}, m) d P_{n}(\mathcal{C})=\liminf _{n \rightarrow \infty} & \frac{1}{R^{\mathrm{d}}} \int \mathcal{F}^{\square_{R}}(E, m) d P_{n}^{\mathrm{e}}(E) \\
& \geq \frac{1}{R^{\mathrm{d}}} \int \mathcal{F}^{\square_{R}}(E, m) d P^{\mathrm{e}}(E)=\int \mathcal{W}(E, m) d P^{\mathrm{e}}(E)
\end{aligned}
\]
Since \(\int \mathcal{W}(E, m) d P^{\mathrm{e}}(E) \geq \int \mathbb{W}(\mathcal{C}, m) d P(\mathcal{C})\) by definition of \(\mathbb{W}\), the proof of lower semicontinuity is complete. \(\square\)

\subsection*{12.4. Next order asymptotics for the minimal energy}

We may now complete Theorem 8.1 and conclude the next order asymptotics of \(\mathcal{H}_{N}\) at the level of minimizers. First we have

Corollary 12.7. Assume (2.0.1). With the notation of Theorem 8.1, we have
\[
\mathrm{f}_{\mathrm{d}}(\infty)=\min \mathbb{W}(\cdot, 1)=\lim _{R \rightarrow \infty} \frac{\mathrm{E}_{\infty}\left(1, \square_{R}\right)}{R^{\mathrm{d}}} .
\]

We present here the proof for \(\mathrm{s}=\mathrm{d}-2\), which relies on the screening procedure presented in these notes, and remark that (8.2.1) provided a rate \(1 / R\) of convergence of the limit in (12.4.1). In the case \(\mathrm{s} \in(\mathrm{d}-2, \mathrm{~d})\), it suffices to use the Riesz screening procedure of [PS17] instead since we do not need the quantitative convergence provided by (8.2.1).

Proof. One inequality can be obtained by comparing (8.2.6) to (12.2.3) (for instance in the case \(\mu_{N}=\mu=1\) in \(\Sigma\) ). The converse inequality is (11.4.1) combined with Corollary 12.4 and (8.2.1). \(\square\)

We next turn to completing the analysis of minimizers of \(\mathcal{H}_{N}\) or of \(\mathrm{F}\left(X_{N}, \mu\right)\), which in view of the splitting formula (5.1.1) are the same question. The result (12.2.2) of Proposition 12.2 combined with (12.2.4) and (12.2.5) provides a lower bound. This lower bound is sharp because a matching upper bound can be obtained thanks to the screening procedure: this consists in partitioning the support of \(\mu\) into quantized hyperrectangles \(Q_{i}\) of large microscopic size, and pasting in each of them screened minimizers of \(\mathbb{W}\left(\cdot, \mu_{i}\right)\) (as done for showing (11.4.1)) where \(\mu_{i}\) is the average value of \(\mu\) in \(Q_{i}\). One has to separately treat the boundary layer, which cannot be exactly tiled by hyperrectangles, via a rougher bound. In the general Riesz case, it can be done in the same way, using the Riesz screening, see [PS17]. An additional difficulty arising in the Riesz case is that the screening procedure requires a lower bound on the density, here on \(\mu_{V}\), but in Riesz cases, as seen in Remark 2.13 typical equilibrium measures vanish like \(\operatorname{dist}(x, \partial \Sigma)^{1-\frac{\mathrm{d}-\mathrm{s}}{2}}\) as one approaches the boundary of their support. To deal with this, a boundary layer must be removed and treated separately with rougher estimates. We refer to [PS17, Section 7] for details.

The fact that the upper and lower bounds match implies that for minimizers there must be equality in (12.2.2) and also in (12.2.3). This allows to identify the limits of the empirical fields \(\bar{P}\) or \(P\) as minimizers of the corresponding version of \(\mathbb{W}\). We now recount all this in the following.

Theorem 12.1 (The case of minimizers). Assume \(\mathrm{s} \in[\mathrm{d}-2, \mathrm{~d})\). Assume \(V\) satisfies (A1)- (A3) so that the equilibrium measure \(\mu_{V}\) exists and is compactly supported in \(\Sigma\). Assume also that \(\mu_{V}\) is Hölder continuous in \(\Sigma\) and that \(\partial \Sigma\) is \(C^{1}\). In the Coulomb case \(\mathrm{s}=\mathrm{d}-2\), also assume that \(\mu_{V}(x) \geq m>0\) for all \(x \in \Sigma\). We have
\[
\begin{aligned}
& \min \mathcal{H}_{N}=N^{2} \mathcal{E}\left(\mu_{V}\right)-\frac{1}{2 \mathrm{~d}}(N \log N) \mathbf{1}_{\mathrm{s}=0} \\
& \quad+N^{1+\frac{\mathrm{s}}{\mathrm{~d}}} \int_{\Sigma} \mu_{V}(x)^{1+\frac{\mathrm{s}}{\mathrm{~d}}} \min \mathbb{W}(\cdot, 1)-\mathbf{1}_{\mathrm{s}=0}\left(\frac{N}{2 \mathrm{~d}} \int_{\Sigma} \mu_{V}(x) \log \mu_{V}(x)\right)+o\left(N^{1+\frac{\mathrm{s}}{\mathrm{~d}}}\right) .
\end{aligned}
\]
Moreover, if \(X_{N}\) is a minimizer of \(\mathcal{H}_{N}\), then up to extraction, \(\bar{P}_{N}\left[X_{N}\right]\) as defined in (12.1.1) converges to some \(\bar{P} \in \mathcal{P}_{s, \mu_{V}}(\Sigma \times \mathcal{X})\) which is such that for almost every \(x \in \Sigma\), the disintegration \(\bar{P}^{x}\) minimizes \(P \mapsto \int \mathbb{W}\left(\mathcal{C}, \mu_{V}(x)\right) d P(\mathcal{C})\).

We note that in the Coulomb case \(\mathrm{s}=\mathrm{d}-2\) we can obtain a more quantitative estimate of the \(o\left(N^{1+\frac{\mathrm{s}}{\mathrm{d}}}\right)\), as a power of \(N\), see [AS21].

Theorem 12.2 (The case of minimizers, local result). Assume \(\mathrm{s}=\mathrm{d}-2\) and the assumptions of the above theorem. If \(X_{N}\) is a minimizer of \(\mathcal{H}_{N}\), then for \(R \gg 1\) as \(N \rightarrow \infty\), for any \(x_{0}^{N} \rightarrow x_{0} \in \Sigma\) such that \(\operatorname{dist}\left(x_{0}^{N}, \partial \Sigma\right) \geq C N^{-\frac{2}{\mathrm{~d}(\mathrm{~d}+2)}}\), we have that, up to extraction,
\(P_{N}^{x_{0}^{N}, R}\left[X_{N}\right] \rightarrow P\) as \(N \rightarrow \infty\) with \(P\)-a.e. \(\mathcal{C}\) minimizing \(\mathbb{W}\left(\mathcal{C}, \mu_{V}\left(x_{0}\right)\right)\). Moveover,
\[
\lim _{N \rightarrow \infty} \frac{1}{R^{\mathrm{d}}} \mathrm{~F}^{\square_{R}\left(N^{1 / \mathrm{d}} x_{0}^{N}\right)}\left(X_{N}^{\prime}, \mu_{V}^{\prime}\right)=\min \mathbb{W}\left(\cdot, \mu_{V}\left(x_{0}\right)\right) .
\]

Proof of Theorem 12.1 in the Coulomb case. We note that (12.4.2) was already obtained as (9.3.4) in Theorem 9.1 assuming that \(\mu_{V}\) is Lipschitz on its support. The Lipschitz assumption there allowed to obtain a precise rate, but could be relaxed to just Hölder continuous.

Next, combining (5.1.1) and (5.2.8) we have
\[
\mathcal{H}_{N}\left(X_{N}\right)=N^{2} \mathcal{E}\left(\mu_{V}\right)-\left(\frac{N}{2 \mathrm{~d}} \log N\right) \mathbf{1}_{\mathrm{s}=0}+N \sum_{i=1}^{N} \zeta\left(x_{i}\right)+N^{\mathrm{s}} \mathrm{~F}\left(X_{N}^{\prime}, \mu_{V}^{\prime}\right),
\]
and inserting the result of Proposition 12.2 and using that \(\zeta \geq 0\), we are led to
\[
\mathcal{H}_{N}\left(X_{N}\right) \geq N^{2} \mathcal{E}\left(\mu_{V}\right)-\left(\frac{N}{2 \mathrm{~d}} \log N\right) \mathbf{1}_{\mathrm{s}=0}+N^{1+\frac{\mathrm{s}}{\mathrm{~d}}} \overline{\mathbb{W}}\left(\bar{P}, \mu_{V}\right)+o\left(N^{1+\frac{\mathrm{s}}{\mathrm{~d}}}\right)
\]
where \(\bar{P} \in \mathcal{P}_{s}(\Sigma \times \mathcal{X})\) is the limit (up to extraction) of \(\bar{P}_{N}\left[X_{N}\right]\). Combining this with (12.2.4) and (12.2.5) provides the lower bound of (12.4.2). Comparing with the upper bound of (12.4.2) means that there must be equality in (12.4.5). It follows that if \(X_{N}\) minimizes \(\mathcal{H}_{N}\), the limit points \(\bar{P}\) of the empirical field \(\bar{P}_{N}\left[X_{N}\right]\) obtained above must minimize \(\overline{\mathbb{W}}\left(\bar{P}, \mu_{V}\right)\). In particular this implies that for a.e. \(x \in \Sigma, \bar{P}^{x}\) minimizes \(P \mapsto \int \mathbb{W}\left(\mathcal{C}, \mu_{V}(x)\right) d P(\mathcal{C})\). \(\square\)

Proof of Theorem 12.2. By (8.2.2) we already know that the number of points in \(\square_{R}\left(N^{1 / \mathrm{d}} x_{0}^{N}\right)\) is controlled by \(C R^{\mathrm{d}}\). This yields the subsequential convergence of \(P_{N}^{x_{0}^{N}, R}\) to some \(P\), with (12.2.3). Moreover, (12.4.3) is a consequence of (8.2.6) in Theorem 8.1 combined with Corollary 12.7. Thus, there must be equality in (12.2.3), hence \(P\)-a.e. \(\mathcal{C}\) minimizes \(\mathbb{W}\left(\cdot, \mu_{V}\left(x_{0}\right)\right)\). \(\square\)

We have obtained that the limit local processes, after some averaging at a large microscale, minimize \(\mathbb{W}\). In view of the discussion of the previous chapter, and modulo a form of uniqueness of minimizers, we expect these local limits to be lattices when in dimensions 1, 2, 8 and 24.

\section*{CHAPTER 13}

\section*{LDP for empirical fields}

We now turn to the case with temperature and prove as a counterpart of Theorems 12.1 and 12.2 a global and local Large Deviations Principle for the push-forward of the Gibbs measure by the empirical field map, i.e. at the level of (12.1.1) or (12.1.2), in terms of local point processes. This was first obtained in [LS17], but here the presentation is simplified by the new definition of \(\mathbb{W}\) which avoids the use of two extra parameters in [LS17]. We also prove the local version originally found in [AS21]. This will provide a variational interpretation for the free energy per unit volume (or pressure) \(f_{\mathrm{d}}(\beta)\) introduced in Theorem 8.3 and a variational characterization of the sine- \(\beta\) and Ginibre point processes. Let us point out that in the hypersingular case \(\mathrm{s}>\mathrm{d}\), an LDP in terms of local point processes was obtained in [HLSS18]. Because of the divergent nature of the interaction, there is no equilibrium measure and no splitting formula in that case, instead the density effects, governing the behavior of the limiting empirical measure, play at the same order as the microscopic effects governing the local point processes.

While the energetic aspects are similar to the case of minimizers (lower bound via Proposition 12.2 and upper bound by screening), we now have to deal with the entropic effects. For that we need an analogue of the entropy to use in the way Sanov's theorem was used in Chapter 3. The adapted notion of entropy is the specific relative entropy, and the first step will be to show how it appears as a large deviations rate function for the reference measure.

\subsection*{13.1. Specific relative entropy}
13.1.1. Definitions. Let us start by defining the analogue of the entropy at the level of point processes, which is the specific relative entropy with respect to the Poisson point process. It can be found in early papers on empirical fields, for instance [FO88], and we refer to the books [RAS09,FV18] for more detail.

We recall that the Poisson point process with intensity \(m\) is the point process characterized by the fact that for any bounded Borel set \(B\) in \(\mathbb{R}^{\mathrm{d}}\), we have
\[
\mathbb{P}(N(B)=n)=\frac{(m|B|)^{n}}{n!} e^{-m|B|}
\]
where \(N(B)\) denotes the number of points in \(B\). The expectation of the number of points in \(B\) can then be computed to be \(m|B|\), and one also observes that the number of points in two disjoint sets are independent, thus the points "do not interact".

For any \(m \geq 0\), we denote by \(\Pi^{m}\) the (law of the) Poisson point process of intensity \(m\) in \(\mathbb{R}^{\mathrm{d}}\), it is an element of \(\mathcal{P}_{s}(\mathcal{X})\). Let \(P\) be in \(\mathcal{P}_{s}(\mathcal{X})\). We define the specific relative entropy of \(P\) with respect to \(\Pi^{1}\) as
\[
\operatorname{ent}\left[P \mid \Pi^{1}\right]:=\lim _{R \rightarrow \infty} \frac{1}{R^{\mathrm{d}}} \operatorname{ent}\left[P_{\square_{R}} \mid \Pi_{\square_{R}}^{1}\right],
\]
where \(P_{\square_{R}}, \Pi_{\square_{R}}^{1}\) denote the restriction of the respective processes to the hypercube \(\square_{R}\). Here, ent \([\cdot \cdot \cdot]\) denotes the usual relative entropy of two probability measures defined on the same probability space, namely
\[
\operatorname{ent}[\mu \mid \nu]:=\int \log \frac{d \mu}{d \nu} d \mu
\]
if \(\mu\) is absolutely continuous with respect to \(\nu\), and \(+\infty\) otherwise.
Lemma 13.1. The following properties are known:
\begin{itemize}
\item[(1)] If \(P\) is stationary, the limit in (13.1.1) exists.
\item[(2)] The map \(P \mapsto \operatorname{ent}\left[P \mid \Pi^{1}\right]\) is affine and lower semi-continuous on \(\mathcal{P}_{s}(\mathcal{X})\).
\item[(3)] The sub-level sets of \(\operatorname{ent}\left[\cdot \mid \Pi^{1}\right]\) are compact in \(\mathcal{P}_{s}(\mathcal{X})\) (it is a good rate function).
\item[(4)] We have \(\operatorname{ent}\left[P \mid \Pi^{1}\right] \geq 0\) with equality if and only if \(P=\Pi^{1}\).
\item[(5)] We have the following scaling results: \(\sigma_{m}\) being as in (11.2.2),
\end{itemize}
\[
\operatorname{ent}\left[P \mid \Pi^{1}\right]=m \operatorname{ent}\left[\left(\sigma_{m} P\right) \mid \Pi^{1}\right]+m \log m+1-m,
\]
and
\[
\operatorname{ent}\left[P \mid \Pi^{1}\right]=\operatorname{ent}\left[P \mid \Pi^{m}\right]+m \log m+1-m .
\]

Proof. We refer to [RAS09, Chapter 6] or [FV18] for a proof. The first point follows from sub-additivity, the third and fourth ones from usual properties of the relative entropy. The fact that ent \(\left[\cdot \mid \Pi^{1}\right]\) is an affine map, whereas the classical relative entropy is strictly convex, is due to the infinite-volume limit taken in (13.1.1). The scaling result is in [LS17, Lemma 4.4]. \(\square\)

Next, if \(\bar{P}\) is in \(\mathcal{P}_{s}(\Sigma \times \mathcal{X})\) as defined in the previous chapter, given a density \(\mu(x)\) over \(\Sigma\), we define the tagged specific relative entropy as
\[
\overline{\operatorname{ent}}\left[\bar{P} \mid \Pi^{\mu}\right]:=\int_{\Sigma} \operatorname{ent}\left[\bar{P}^{x} \mid \Pi^{\mu(x)}\right] d x
\]
13.1.2. LDP for empirical fields without interaction. The main result we will use is a large deviation principle (recall the terminology from Section 3.2.1) for the tagged empirical field (12.1.1), when the points are distributed according to a reference measure on \(\left(\mathbb{R}^{\mathrm{d}}\right)^{N}\) where there is no interaction. This is a microscopic or "type III" (in the LDP jargon) analogue of Sanov's theorem for the empirical measures.

Proposition 13.2 (Large Deviations for the reference measure). Let \(\left\{\mu_{N}\right\}_{N}\) be a sequence of probability densities on \(\mathbb{R}^{\mathrm{d}}\) converging locally uniformly to \(\mu\) in \(\Sigma\), where \(\partial \Sigma \in C^{1}, \mu\) is continuous and bounded below by a positive constant in \(\Sigma\). Then the push-forward of \(\mu_{N}^{\otimes N}\) by the map \(X_{N} \mapsto \bar{P}_{N}\left[X_{N}\right]\) of (12.1.1) satisfies a LDP at speed \(N\) with good rate function \(\overline{\operatorname{ent}}\left[\bar{P} \mid \Pi^{\mu}\right]\). In particular, for any \(\bar{P} \in \mathcal{P}_{s, \mu}(\Sigma \times \mathcal{X})\), we have
\[
\limsup _{\varepsilon \rightarrow 0} \limsup _{N \rightarrow \infty} \frac{1}{N} \log \mu_{N}^{\otimes N}\left(X_{N}, \bar{P}_{N}\left[X_{N}\right] \in B(\bar{P}, \varepsilon)\right) \leq-\int_{\Sigma} \operatorname{ent}\left[\bar{P}^{x} \mid \Pi^{\mu(x)}\right] d x
\]
and for any \(\bar{P} \in \mathcal{P}_{s}(\Sigma \times \mathcal{X})\) we have
\[
\liminf _{\varepsilon \rightarrow 0} \liminf _{N \rightarrow \infty} \frac{1}{N} \log \mu_{N}^{\otimes N}\left(X_{N}, \bar{P}_{N}\left[X_{N}\right] \in B(\bar{P}, \varepsilon)\right) \geq-\int_{\Sigma} \operatorname{ent}\left[\bar{P}^{x} \mid \Pi^{\mu(x)}\right] d x
\]
where the balls are taken for a distance metrizing the weak topology on \(\mathcal{P}(\Sigma \times \mathcal{X})\).

Early LDPs for empirical fields can be found in [Var88,F8̈8], the specific relative entropy is formalized in [FO88] (for the non-interacting discrete case), [Geo93, Oll88] (for the interacting discrete case) and [GZ93] (for the interacting continuous case). In the light of these results, Proposition 13.2 is not surprising, but there are some technical differences. In our case, the reference measure \(\mu_{N}^{\otimes N}\) is not the restriction of a Poisson point process to a hypercube and is not uniform. Moreover we want to study large deviations for tagged point processes (our tags are not the same as the marks in [GZ93]) which requires an additional argument. These adaptations are largely drawing on ingredients from [LS17]. The main starting point is the following result from [GZ93].

Proposition 13.3 (LDP for Poisson's empirical field, [GZ93]). Let \(\left\{\Lambda_{N}\right\}_{N}\) be a sequence of cubes increasing to \(\mathbb{R}^{\mathrm{d}}\) and let \(R_{N}\) be the push-forward of \(\Pi^{1}\) by the map
\[
\mathcal{C} \mapsto \frac{1}{\left|\Lambda_{N}\right|} \int_{\Lambda_{N}} \delta_{\theta_{x} \cdot \mathcal{C}} d x
\]
where \(\theta_{x}\) denotes the translation by \(x\). Then \(\left\{R_{N}\right\}_{N}\) satisfies a LDP at speed \(\left|\Lambda_{N}\right|\) with rate function \(\operatorname{ent}\left[\cdot \mid \Pi^{1}\right]\).

In [LS17] it is adapted to the case of tagged point processes and the case of more general shapes than cubes. We recall that the \(N\)-point Bernoulli process in \(\Lambda\) is the law of \(N\) points chosen uniformly and independently in \(\Lambda\). In particular the following is proven in [LS17, Lemma 7.8].

Lemma 13.4 (LDP for Bernoulli point processes). Let \(\Lambda\) be a compact set of \(\mathbb{R}^{\mathrm{d}}\) with \(C^{1}\) boundary and nonempty interior and let \(S_{N}\) be the push-forward of the \(N\)-point Bernoulli process in \(N^{\frac{1}{\mathrm{~d}}} \Lambda\) by the map
\[
\mathcal{C} \mapsto \frac{1}{N|\Lambda|} \int_{N^{\frac{1}{\mathrm{~d}}} \Lambda} \delta_{\left(N^{-1 / \mathrm{d}} x, \theta_{x} \cdot \mathcal{C}\right)} d x .
\]
Then \(\left\{S_{N}\right\}_{N}\) satisfies a LDP at speed \(N\) with good rate function \(\bar{P} \mapsto \int_{\Lambda} \operatorname{ent}\left[\bar{P}^{x} \mid \Pi^{|\Lambda|^{-1}}\right] d x\).
In [LS17] the rate function is written as \(\int_{\Lambda} \operatorname{ent}\left[\bar{P}^{x} \mid \Pi^{1}\right] d x+\log |\Lambda|-|\Lambda|+1\). In view of (13.1.3) and viewing it as a process of intensity \(m=|\Lambda|^{-1}\) we can also rewrite it exactly as
\[
\int_{\Lambda} \operatorname{ent}\left[\bar{P}^{x} \mid \Pi^{1}\right] d x+\log |\Lambda|-|\Lambda|+1=\int_{\Lambda} \operatorname{ent}\left[\bar{P}^{x} \mid \Pi^{m}\right] d x
\]

We will use the following slightly more general version.
Lemma 13.5. Let \(\Lambda\) be a compact set of \(\mathbb{R}^{\mathrm{d}}\) with \(C^{1}\) boundary and nonempty interior. Also assume that \(\{n\}_{N}\) is a sequence of integers such that
\[
\lim _{N \rightarrow \infty} \frac{n}{N|\Lambda|}=m .
\]
Let \(S_{N}\) be the push-forward of the \(n\)-point Bernoulli process in \(N^{\frac{1}{\mathrm{~d}}} \Lambda\) by the map
\[
\mathcal{C} \mapsto \frac{1}{N|\Lambda|} \int_{N^{\frac{1}{\mathrm{~d}}} \Lambda} \delta_{\left(N^{-1 / \mathrm{d}} x, \theta_{x} \cdot \mathcal{C}\right)} d x .
\]
Then \(\left\{S_{N}\right\}_{N}\) satisfies a LDP at speed \(N\) with good rate function \(\bar{P} \mapsto \int_{\Lambda} \operatorname{ent}\left[\bar{P}^{x} \mid \Pi^{m}\right] d x\).

Let \(R_{N}\) be the push-forward of the \(n\)-point Bernoulli process in \(N^{\frac{1}{\mathrm{~d}}} \Lambda\) by the map
\[
\mathcal{C} \mapsto \frac{1}{N|\Lambda|} \int_{N^{\frac{1}{\mathrm{~d}}} \Lambda} \delta_{\theta_{x} \cdot \mathcal{C}} d x
\]
Then \(\left\{R_{N}\right\}_{N}\) satisfies a LDP at speed \(N|\Lambda|\) with good rate function \(\operatorname{ent}\left[\cdot \mid \Pi^{m}\right]\).
Before we get to the proof of Proposition 13.2, let us state a lemma that allows to reduce to the uniformly convergent situation.

