---
title: "Vortex distribution in the Lowest Landau Level"
author: ["Amandine Aftalion", "Xavier Blanc", "Francis Nier"]
---

Amandine Aftalion · Xavier Blanc · Francis Nier

[原版 PDF](source.pdf) · [全部论文](../../../library.md)

> [!abstract] Abstract
> We study the vortex distribution of the wave functions minimizing the Gross Pitaevskii energy for a fast rotating condensate in the Lowest Landau Level (LLL): we prove that the minimizer cannot have a finite number of zeroes thus the lattice is infinite, but not uniform. This uses the explicit expression of the projector onto the LLL. We also show that any slow varying envelope function can be approximated in the LLL by distorting the lattice. This is used in particular to approximate the inverted parabola and understand the role of "invisible" vortices: the distortion of the lattice is very small in the Thomas Fermi region but quite large outside, where the "invisible" vortices lie.

(Dated: November 7, 2018)

PACS numbers: 03.75.Hh, 05.30.Jp, 67.40.Db, 74.25.Qt

The fast rotating regime for a Bose Einstein condensate in a harmonic trap, observed experimentally in \[1, 2, 3\], displays analogies with type II superconductors behaviors and Quantum Hall Physics. However, some different features have emerged and are of interest, in particular due to the existence of a potential trapping the atoms.

A quantum fluid described by a macroscopic wave function rotates through the nucleation of quantized vortices \[4\]. For a condensate confined in a harmonic potential with cylindrical symmetry around the rotation axis, a limiting regime occurs when the rotational frequency $\Omega$ approaches the transverse trapping frequency: the centrifugal force nearly balances the trapping force so that the size of the condensate increases and the number of vortices diverges. The visible vortices arrange themselves in a triangular Abrikosov lattice. The system is strongly confined along the axis of rotation, and it is customary to restrict to a two dimensional analysis in the $x-y$ plane. We will call $z=x+i y$. The hamiltonian is similar to that for a charged particle in a magnetic field: for rotational angular velocities just below the transverse trap frequency, the wave function of the condensate can be described using only components in the Lowest Landau Level (LLL):

$$
\Psi(z)=\Phi_{0} \prod_{i=1}^{N}\left(z-z_{i}\right) e^{-|z|^{2} / 2}
$$

where $\Phi_{0}$ is a normalization factor and the $z_{i}$ are the location of the vortices. In rescaled units, the reduced energy in the LLL is \[5, 6, 7\]

$$
\mathcal{E}_{L L L}(\Psi)=\int\left[(1-\Omega)|z|^{2}|\Psi|^{2}+\frac{G}{2}|\Psi|^{4}\right] d^{2} r
$$

under $\int d^{2} r|\Psi|^{2}=1$, where $\Omega$ is the rotational velocity, the transverse trap frequency is scaled to 1 , and $G \bmod -$ els the interaction term: $G=N g /(d \sqrt{2 \pi})$, where $g$ is the two body interaction strength and $d$ is the characteristic size of the harmonic oscillator in the direction of the rotation.

In the absence of a confining potential, the problem is reduced to the one studied by Abrikosov \[8\] for a type II superconductor and the minimizer is a wave function with a uniform triangular lattice \[9\]; its modulus vanishes once in each cell and is periodic over the lattice. The presence of the confining potential is at the origin of a slow varying density profile, which can be described as the mean of the modulus of the wave function on many cells. Ho \[5\] predicted that for a uniform lattice, the smoothed density profile is a gaussian. Various contributions \[6, 7, 10\] then pointed out that the energy can be lowered if this smoothed density distribution is an inverted parabola rather then a gaussian. This type of density profile can be achieved either by taking wave functions with a uniform lattice but with components outside the LLL \[6\] or by remaining in the LLL and distorting the lattice. The study of the distortion has been the focus of recent papers \[7, 10, 11\] and raises the issue of the optimal vortex distribution. In the LLL description, there are two kinds of vortices : the "visible vortices", which lie in the region where the wave function is significant (for instance inside the Thomas Fermi region in the case of the inverted parabola), and the "invisible vortices" which are in the region where the modulus of the wave function is small. The visible vortices form a regular triangular lattice, while the invisible ones seem to have a strong distorted shape, whose distribution is essential to recreate the inverted parabola profile inside the LLL approximation. These latter are not within reach of experimental evidence, but can be computed numerically \[7, 11\]. An important theoretical question is the distribution of these invisible vortices, their number, or an estimate of how many of them are necessary to approximate the inverted parabola properly inside the LLL.

Our main result is to prove that in order to minimize the energy in the LLL, there is a need for an infinite number of vortices. The main tool that we use is an explicit expression of the projector onto the LLL. This projector also allows us to approximate any slow varying density profile by LLL wave functions.

Projection onto the LLL and infinite number of zeroes We define a small parameter $\varepsilon=\sqrt{1-\Omega}$ and make the change of variables $\psi(z)=\sqrt{\varepsilon} \Psi(\sqrt{\varepsilon} z)$, so that the condensate is of size of order 1 and the lattice spacing is expected to be of order $\sqrt{\varepsilon}$. The energy gets rescaled as $\mathcal{E}_{L L L}(\Psi)=\varepsilon E_{L L L}(\psi)$ where

$$
E_{L L L}(\psi)=\int\left[|z|^{2}|\psi|^{2}+\frac{G}{2}|\psi|^{4}\right] d^{2} r .
$$

Moreover, $\psi$ belongs to the LLL so that $f(z)=$ $\psi(z) e^{|z|^{2} / 2 \varepsilon}$ is a holomorphic function and thus belongs to the so called Fock-Bargman space

$$
\mathcal{F}=\left\{f \text { is holomorphic }, \int|f|^{2} e^{-|z|^{2} / \varepsilon} d^{2} r<\infty\right\} .
$$

Let us point out that such a function $f$ is not only determined by its zeroes and normalization factor as in (1), but also by a globally defined phase, which is a holomorphic function. The space $\mathcal{F}$ is a Hilbert space endowed with the scalar product $\langle f, g\rangle=\int f(z) g(z) e^{-|z|^{2} / \varepsilon} d^{2} r$. The point of considering this space is that the projection of a general function $g(z, \bar{z})$ onto $\mathcal{F}$ is explicit, and called the Szego projector \[12, 13\] :

$$
\Pi(g)=\frac{1}{\pi \varepsilon} \int e^{\frac{z \overline{z^{\prime}}}{\varepsilon}} e^{-\frac{\left|z^{\prime}\right|^{2}}{\varepsilon}} g\left(z^{\prime}, \overline{z^{\prime}}\right) d^{2} r^{\prime} .
$$

If $g$ is a holomorphic function, then an integration by part yields $\Pi(g)=g$.

If one considers the minimization of $E_{L L L}(\psi)$ without the holomorphic constraint on $f$, then the minimization process yields that $|z|^{2}+G|\psi|^{2}-\mu=0$, where $\mu$ is the chemical potential due to the constraint $\int|\psi|^{2}=1$, so that $|\psi|$ is the inverted parabola

$$
|\psi|^{2}(z)=\frac{2}{\pi R^{2}}\left(1-\frac{|z|^{2}}{R^{2}}\right) 1_{\{|z| \leq R\}}, R=\sqrt{\mu}=\left(\frac{2 G}{\pi}\right)^{1 / 4} .
$$

The restriction to the LLL prevents from achieving this specific inverted parabola since $\psi e^{|z|^{2} / 2 \varepsilon}$ cannot be a holomorphic function. The advantage of the explicit formulation of the projector $\Pi$ is that it allows us to derive an equation satisfied by $\psi$ or rather $f$ when minimizing the energy in the LLL. A proper distribution of zeroes can approximate an inverted parabola profile but is going to modify the radius $R$ by a coefficient $b^{1 / 4}$ coming from the contribution of the vortex lattice to the energy.

Theorem 1 If $f \in \mathcal{F}$ minimizes

$$
E(f)=\int\left[|z|^{2}|f|^{2} e^{-|z|^{2} / \varepsilon}+\frac{G}{2}|f|^{4} e^{-2|z|^{2} / \varepsilon}\right] d^{2} r
$$

under $\int|f|^{2} e^{-|z|^{2} / \varepsilon} d^{2} r=1$, then $f$ is a solution of the following equation

$$
\Pi\left(\left(|z|^{2}+G|f|^{2} e^{-|z|^{2} / \varepsilon}-\mu\right) f\right)=0
$$

where $\mu$ is the chemical potential coming from the mass constraint.

Note that given the relation between $f$ and $\psi, E(f)$ and $E_{L L L}(\psi)$ are identical. Equation (8) comes from the fact that for any $g$ in $\mathcal{F}$ with $\langle f, g\rangle=0$, if $f$ minimizes $E$, then we have

$$
\int\left[|z|^{2} \bar{g} f e^{-|z|^{2} / \varepsilon}+\frac{G}{2}|f|^{2} \bar{g} f e^{-2|z|^{2} / \varepsilon}\right] d^{2} r=0
$$

and we use the scalar product in $\mathcal{F}$ and the definition of the projector to conclude.

The equation for the minimizer allows us to derive that this minimizer cannot be a polynomial:

Theorem 2 If $f \in \mathcal{F}$ minimizes $E$, then $f$ has an infinite number of zeroes.

We are going to argue by contradiction and assume that $f$ is a polynomial. 1. The proof first requires another formulation of (8). The projector $\Pi$ has many properties \[12, 17\]: in particular, one can check, using an integration by part in the expression of $\Pi$, that $\Pi_{\varepsilon}\left(|z|^{2} f\right)=z \varepsilon \partial_{z} f+\varepsilon f$. As for the middle term in the equation, one can compute that if $f$ is a polynomial, $\Pi_{\varepsilon}\left(e^{-\frac{|z|^{2}}{\varepsilon}}|f|^{2} f\right)=\Pi_{\varepsilon}\left(e^{-\frac{|z|^{2}}{\varepsilon}}|f|^{2}\right) \Pi_{\varepsilon} f$ $=\Pi_{\varepsilon}(\bar{f}(z)) \Pi_{\varepsilon}\left(e^{-\frac{|z|^{2}}{\varepsilon}} f^{2}\right)=\bar{f}\left(\varepsilon \partial_{z}\right) \Pi_{\varepsilon}\left(e^{-\frac{|z|^{2}}{\varepsilon}} f^{2}\right) . \quad \mathrm{A}$ simple change of variable yields $\Pi_{\varepsilon}\left(e^{-\frac{|z|^{2}}{\varepsilon}} f^{2}\right)(z)=$ $(\pi \varepsilon)^{-2} \int e^{-\frac{z \overline{z^{\prime}}-2\left|z^{\prime}\right|^{2}}{\varepsilon}} f^{2}\left(z^{\prime}\right) d^{2} r^{\prime}$ $=\frac{1}{2} \Pi_{\varepsilon}\left(f^{2}\left(\frac{\dot{厶}}{\sqrt{2}}\right)\right)\left(\frac{z}{\sqrt{2}}\right)=\frac{1}{2} f^{2}\left(\frac{z}{2}\right)$. Thus, we find the following simplification of (8):

$$
z \varepsilon \partial_{z} f+\frac{G}{2} \bar{f}\left(\varepsilon \partial_{z}\right)\left[f^{2}(z / 2)\right]-(\mu-\varepsilon) f=0 .
$$

2\. Now we assume that $f$ is polynomial of degree $n$ and a solution of (10). We are going to show that there is a contradiction due to the term of highest degree in the equation. Indeed, if $f$ is a polynomial of degree $n$, then $\left(\varepsilon \partial_{z}\right)^{k}\left[f^{2}(z / 2)\right]$ is of degree $2 n-k$. But (10) implies that $\bar{f}\left(\varepsilon \partial_{z}\right)\left[f^{2}(z / 2)\right]$ is of degree $n$, hence $f$ must be equal to $c z^{n}$. This is indeed a solution of (10) if $n \varepsilon+G|c|^{2} \varepsilon^{n}(2 n)!/\left(2^{2 n+1} n!\right)-\mu+\varepsilon=0$. Using that $\int|f|^{2} e^{-|z|^{2} / \varepsilon}=1$, we find that $|c|^{2} \pi \varepsilon^{n+1} n!=1$. The Stirling formula provides the existence of a constant $c_{0}$ such that $n \epsilon+c_{0} G /(2 \pi \epsilon \sqrt{n}) \leq \mu$. For the minimizer, $\mu$ is of the same order as the energy, thus of order 1, so that if $\varepsilon$ is too small, no $n$ can satisfy this last identity hence the minimizer is not a polynomial. A similar argument can be used to check that, if $f$ is more generally a holomorphic function in $\mathcal{F}$, then it cannot have a finite number of zeroes. The detailed proof will be given in \[17\].

Approximation of a slow varying profile by the LLL The Abrikosov solution The Abrikosov problem \[8\] consists in minimizing the ratio $\left.\left.\left.\langle | u\right|^{4}\right\rangle /\left.\langle | u\right|^{2}\right\rangle^{2}$ over periodic functions, where $\langle\cdot\rangle$ denotes the average value over a cell, for functions $u$ obtained as limits of LLL functions. The minimum is achieved for $u=u_{\varepsilon}\left(z, e^{2 i \pi / 3}\right)$ where \[14\]

$$
u_{\varepsilon}(z, \tau)=e^{-|z|^{2} / 2 \varepsilon} f_{\varepsilon}(z, \tau), f_{\varepsilon}(z, \tau)=e^{z^{2} / 2 \varepsilon} \Theta\left(\sqrt{\frac{\tau_{I}}{\pi \varepsilon}} z, \tau\right)
$$

and for any complex number $\tau=\tau_{R}+i \tau_{I}$,

$$
\Theta(v, \tau)=\frac{1}{i} \sum_{n=-\infty}^{+\infty}(-1)^{n} e^{i \pi \tau(n+1 / 2)^{2}} e^{(2 n+1) \pi i v} .
$$

The $\Theta$ function has the following properties

$$
\Theta(v+k+l \tau, \tau)=(-1)^{k+l} e^{-2 i \pi l v} e^{-i \pi l \tau} \Theta(v, \tau)
$$

so that $\left|u_{\varepsilon}(z, \tau)\right|$ is periodic over the lattice $\sqrt{\frac{\pi \varepsilon}{\tau_{I}}} \mathbf{Z} \oplus$ $\sqrt{\frac{\pi \varepsilon}{\tau_{\mathbf{I}}}} \mathbf{Z} \tau$, and vanishes at each point of the lattice. Without loss of generality, one can restrict $\tau$ to vary in $|\tau| \geq 1$, $-1 / 2 \leq \tau_{R}<1 / 2$ : this is equivalent to require that the smallest period for $\Theta$ is 1 and along the $x$ axis (see \[15\]) and any lattice in the plane, can be obtained from one of these by similarity.

For any $\tau, f_{\varepsilon}$ given by (11) is a solution of

$$
\left.\Pi\left(\left|f_{\varepsilon}\right|^{2} e^{-|z|^{2} / \varepsilon} f_{\varepsilon}\right)=\lambda_{\tau} f_{\varepsilon}, \text { with } \lambda_{\tau}=\left.\langle | u_{\varepsilon}\right|^{2}\right\rangle b(\tau),
$$

and

$$
b(\tau)=\frac{\left.\left.\langle | u_{\varepsilon}\right|^{4}\right\rangle}{\left.\left.\langle | u_{\varepsilon}\right|^{2}\right\rangle^{2}}=\sum_{k, l \in \mathbf{Z}} e^{-\pi|k \tau-l|^{2} / \tau_{I}} .
$$

This expression can be obtained using arguments in \[16\]. The minimal value of $b(\tau) \sim 1.16$ is achieved for $\tau=e^{2 i \pi / 3}$, that is for the triangular lattice \[9\]: in \[9\], it is argued that one can restrict to $\tau_{R}=-1 / 2$, and vary $\tau_{I}$ in $(1 / 2, \sqrt{3} / 2)$. Accepting this restriction, they compute the variations of $b$ which depends on a single parameter and is indeed minimal for the triangular lattice. In \[17\], we prove that this restriction is rigorous using the description of these lattices by varying $\tau$ for $|\tau|=1$ and $\tau_{R} \in(-1 / 2,0)$.

If one compares (14) and (8), one notices that they only differ by the term $\Pi\left(|z|^{2} f\right)=\varepsilon z \partial_{z} f+\varepsilon f$, which is negligible on the lattice size, but plays a role on the shape of the density profile.

The role of the confining potential A natural candidate to approximate any slow varying profile $\alpha(z, \bar{z})$ is to take $\alpha(z, \bar{z}) u_{\varepsilon}(z, \tau)$, where $u_{\varepsilon}$ is the periodic function defined in (11). Of course, such a function is not in the LLL, but can be well approximated in the LLL by $f^{\alpha} e^{-|z|^{2} / 2 \varepsilon}$ where $f^{\alpha}=\Pi\left(\alpha f_{\varepsilon}\right), \Pi$ is the projector onto the LLL (5) and $f_{\varepsilon}$ comes from (11). Estimating the energy of $f^{\alpha}$ yields $\left.\left.E\left(f^{\alpha}\right)-\int\left[\left.|z|^{2}|\alpha|^{2}\langle | u_{\varepsilon}\right|^{2}\right\rangle+\left.\frac{G b(\tau)}{2}|\alpha|^{4}\langle | u_{\varepsilon}\right|^{2}\right\rangle^{2}\right] d^{2} r$ $\sim C \varepsilon^{1 / 4}$. This computation uses calculus on $\Pi$ \[17\], and that $u_{\varepsilon}$ and $\alpha$ do not vary on the same scale, hence the integrals can be decoupled. The contribution of $u_{\varepsilon}$ to the energy is through the coefficient $b(\tau)$, which is minimum for $\tau=e^{2 i \pi / 3}$.

Using pseudo differential calculus, one can show \[17\], when $\varepsilon$ is small, that $f^{\alpha}$ is very close to $\alpha u_{\varepsilon}$ : the error is at most like $\varepsilon^{1 / 4}$ if $\alpha$ is not more singular than an inverted parabola. In particular, when $\alpha$ is an inverted parabola, this implies that in the Thomas Fermi region, the distribution of visible vortices is almost that of the triangular lattice since $\alpha u_{\varepsilon}$ is a good approximation. Outside the support of the inverted parabola, where $f^{\alpha}$ is very small, one can check that the density of distribution of zeroes of $f_{\alpha}$ decreases like $1 /|z|$ for large $|z|$. Contrary to what was explained in \[6, 18\], it is not a small distortion of the lattice which results in large changes in the density distribution, but a very specific and far from uniform distribution of the invisible vortices (outside the Thomas Fermi region) which allows to approximate an inverted parabola.

The special shape of the inverted parabola comes out if one wants to approximate the equation of the minimizer of the energy: for any $\lambda$, we can prove that

$$
\begin{gathered}
\Pi\left(\left(|z|^{2}+G\left|f^{\alpha}\right|^{2} e^{-|z|^{2} / \varepsilon}-\lambda\right) f^{\alpha}\right)+C \varepsilon^{1 / 4} \\
\left.\sim \Pi\left(\left(|z|^{2}+\left.G b(\tau)\langle | u_{\varepsilon}\right|^{2}\right\rangle|\alpha|^{2}-\lambda\right) \alpha f_{\varepsilon}\right)
\end{gathered}
$$

where $C$ only depends on bounds on $\alpha$. In other words, in the equation for $f^{\alpha}$, one can separate in the term $\left|f^{\alpha}\right|^{2} e^{-|z|^{2} / \varepsilon}$ the contributions due to the lattice and to the profile. The right hand side of (16) is zero if $\alpha$ is the inverted parabola

$$
\alpha(z)=\sqrt{\frac{2}{\left.\left.\pi R_{0}^{2}\langle | u_{\varepsilon}\right|^{2}\right\rangle}\left(1-\frac{|z|^{2}}{R_{0}^{2}}\right)}, R_{0}=\left(\frac{2 G b(\tau)}{\pi}\right)^{1 / 4}
$$

and $\lambda=R_{0}^{2}$, so that $f^{\alpha}$ is almost a solution of (8), up to an error in $\varepsilon^{1 / 4}$.

Variations of the lattice This approach can be used to study the variations in energy due to deformations of the lattice. The triangular lattice, corresponding to $\tau^{1}=e^{2 i \pi / 3}$, is such that the Hessian of $b(\tau)$ is isotropic (  0.68Id). Two lattices close to each other can be described by two close complex numbers $\tau^{1}$ and $\tau^{2}$; the dif- ference in energy between $E\left(f^{\alpha}\left(., \tau^{1}\right)\right)$ and $E\left(f^{\alpha}\left(., \tau^{2}\right)\right)$ is at leading order

$$
\left.\left.\frac{G}{4} \frac{\partial^{2} b}{\partial \tau_{R}^{2}}\left|\tau^{1}-\tau^{2}\right|^{2} \int|\alpha|^{4}\langle | u_{\varepsilon}\right|^{2}\right\rangle^{2} d^{2} r \sim \frac{0.68 G}{3 \pi R_{0}^{2}}\left|\tau^{1}-\tau^{2}\right|^{2}
$$

This computation justifies the approach which consists in decoupling the lattice contribution from the profile contribution in the energy \[18\] but, given the definition of $f^{\alpha}$ using $\Pi$, it relies on strong deformations of the lattice for points far away from the Thomas Fermi region. For a shear deformation for which $u_{i j}$ are the components of the deformation tensor, $\tau^{2}-\tau^{1}=i \sqrt{3} u_{x y}$. The elastic coefficient $C_{2}$ is defined by the fact that the difference in energy should be $4 C_{2} u_{x y}^{2}$. This separation of scales allows to compute $C_{2} \sim 0.68 G /\left(4 \pi R_{0}^{2}\right)$ (see also \[18, 19\]) and relate it in BEC to the same one computed for the Abrikosov solution.

Approximation by polynomials and modes An interesting issue, especially for the computations of modes, is to get an estimate of the degree of the polynomial which could approximate $f^{\alpha}$, since this function has an infinite number of zeroes. We can prove \[17\] that as the degree of the polynomial gets large, the minimum of the energy for the problem restricted to polynomials (and the computation of modes) is a good approximation of the full problem. The convergence rates that we obtain are not satisfactory yet. We believe that a good degree should be $\kappa / \varepsilon$, with $\kappa>R_{0}^{2}$ and $R_{0}$ is the radius of the inverted parabola. Given that the volume of the cell is $\pi \varepsilon, \kappa=R_{0}^{2}$ would correspond to having only the visible vortices. Numerical simulations indicate that a sufficient number of invisible vortices is needed to recreate the inverted parabola profile \[7\]. There are two types of invisible vortices: those close to the boundary of the inverted parabola which contribute to the bulk modes and those sufficiently far away which produce single particle excitations as explained in \[11\]. An open issue is to understand the location of these latter invisible vortices; some simulations suggest that they lie on concentric circles, but then the density of these circles should be very low to match our predicted global vortex density far away which behaves like $1 /|z|$. We have performed numerical simulations with $\Omega=0.999$ and $G=3$ : this fixes the number of visible vortices to 30, and we vary the number of total vortices $N$. One needs at least $N=52$ (that is 22 invisible vortices) to properly approximate the inverted parabola, the energy minimizer and the bulk modes. The distortion of the lattice is small at the edges but large at large distances. For $N$ too small, some modes do not appear (see Figure 1), while for $N$ very large, one expects higher modes that \[11, 20\] interpret as single particle modes.

Conclusion We have shown that for the minimizer of the Gross Pitaevskii energy in the LLL, the lattice of vortices is infinite, but not uniform. Any slow varying profile can be approximated in the LLL by distorting the

![Figure 1](<https://cdn.mathpix.com/cropped/17033534-0a44-404b-930f-2d95fc749d14-4.jpg?height=433&width=634&top_left_y=188&top_left_x=1205>)

FIG. 1: Number of modes $n / n_{\text {tot }}$ having a lower energy than a given energy $e$ for $G=3, \Omega=0.999$

lattice. This is proved using an explicit expression for the projection onto the LLL. Our results also give an insight on the elastic coefficient $C_{2}$ and the approximation of the minimizer and modes by polynomials.

Acknowledgements: We are very indebted to Jean Dalibard and Allan MacDonald for stimulating discussions. Part of them took place at the "Fondation des Treilles" in Tourtour which hosted a very fruitful interdisciplinary maths-physics meeting on these topics. We thank James Anglin, Sandy Fetter and Sandro Stringari for interesting comments.

- [1] J. R. Abo-Shaeer, C. Raman, J. M Vogels, and W. Ketterle, Science 292, 476 (2001); C. Raman, J. R. Abo-Shaeer, J. M. Vogels, K.Xu, and W. Ketterle, Phys. Rev. Lett. 87, 210402 (2001).

- [2] V. Schweikhard, I. Coddington, P. Engels, V. P. Mogendorff, and E. A. Cornell, Phys. Rev. Lett. 92, 040404 (2004).

- [3] I. Coddington, P. C. Haljan, P. Engels, V. Schweikhard, S. Tung, E. A. Cornell, Phys. Rev. A 70, 063607 (2004).

- [4] R. J. Donnelly, Quantized Vortices in Helium II, (Cambridge, 1991), Chaps. 4 and 5.

- [5] T. L. Ho, Phys. Rev. Lett. 87, 060403 (2001).

- [6] G. Watanabe, G. Baym and C. J. Pethick, Phys. Rev. Lett. 93, 190401 (2004).

- [7] A. Aftalion, X. Blanc and J. Dalibard, Phys. Rev. A 71, 023611 (2005).

- [8] A.A. Abrikosov, Zh. Eksp. Teor. Fiz. 32, 1442 (1957) \[Sov. Phys.-JETP 5, 1174 (1957)\].

- [9] W. H. Kleiner, L. M. Roth and S. H. Autler, Phys. Rev. 133, A1226, (1964).

- [10] N. R. Cooper, S. Komineas and N. Read, Phys. Rev. A 70, 033604 (2004) .

- [11] C.B. Hanna, A.J. Sup, and A.H. MacDonald, private communication.

- [12] A. Martinez, Introduction to semiclassical and microlocal analysis New York: Springer-Verlag, 2002.

- [13] G.B. Folland Harmonic analysis in phase space Princeton University Press, 1989.

- [14] V.K. Tkachenko, Sov. Phys. JETP 221282 (1966); 23, 1049 (1966).

\[15\] K.Chandrasekharan Elliptic functions Springer 1985. \[16\] O. Törnkvist, arXiv:hep-ph/9204235 \[17\] A. Aftalion, X. Blanc and F.Nier, in preparation. \[18\] E.B. Sonin, cond-mat/0411641 \[19\] J. Sinova, C. B. Hanna, and A. H. MacDonald, Phys. Rev. Lett. 89, 030403 (2002). \[20\] C.B. Hanna, A.J. Sup, and A.H. MacDonald, private communication.
