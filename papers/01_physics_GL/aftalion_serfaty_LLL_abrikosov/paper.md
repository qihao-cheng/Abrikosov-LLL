---
title: "Lowest Landau level approach in superconductivity for the Abrikosov lattice close to Hc₂"
author: ["Amandine Aftalion", "Sylvia Serfaty"]
---

Amandine Aftalion\* and Sylvia Serfaty ${ }^{\dagger}$

[原版 PDF](source.pdf) · [全部论文](../../../library.md)

Lowest Landau level approach in superconductivity for the Abrikosov lattice close to $H_{c_{2}}$

> [!abstract] Abstract
> We study the Ginzburg-Landau energy for a superconductor submitted to an applied magnetic field $h_{\mathrm{ex}}$ just below the "second critical field" $H_{c_{2}}$. When the Ginzburg-Landau parameter $\varepsilon$ is small, we show that the mean energy per unit volume can be approximated by a reduced energy on a torus. Moreover, we expand this reduced energy in terms of $H_{c_{2}}-h_{\mathrm{ex}}$ : when this quantity gets small, the problem amounts to a minimization problem on a finite-dimensional space, equivalent to the "lowest Landau level" in other approaches. This connects the Ginzburg-Landau energy to the "Abrikosov problem" of locating vortices optimally on a lattice.

February 12, 2007

## 1 Introduction

A superconducting material subject to an external magnetic field of intensity $h_{\mathrm{ex}}$ is described by its wave-function $u$, a complex-valued order parameter, and its potential-vector $A$ so that $h:=\operatorname{curl} A$ is the induced magnetic field in the sample; $|u|^{2}$ measures the local density of superconducting electrons in the material. The response of the material varies according to the value of the external field $h_{\mathrm{ex}}$ and the value of the Ginzburg-Landau parameter $\varepsilon$ (inverse of the usual Ginzburg-Landau parameter $\kappa$ ), which is taken to be small to model extreme type II superconductors. The state of the superconductor can be studied through the minimization of the Ginzburg-Landau energy

$$
J_{\Omega}(u, A)=\frac{1}{2} \int_{\Omega}\left|\nabla_{A} u\right|^{2}+\left|\operatorname{curl} A-h_{\mathrm{ex}}\right|^{2}+\frac{\left(1-|u|^{2}\right)^{2}}{2 \varepsilon^{2}} .
$$

> [!note]- Source note
> \*Université Pierre et Marie Curie-Paris 6, CNRS-UMR 7598, Laboratoire Jacques-Louis Lions, 175 rue du Chevaleret, Paris, F-75013, France. email: aftalion@ann.jussieu.fr ${ }^{\dagger}$ Courant Institute of Mathematical Sciences, 251 Mercer st, New York NY 10012, USA. email: serfaty@cims.nyu.edu. Supported by NSF CAREER grant \# DMS0239121 and a Sloan Foundation fellowship

Here $\nabla_{A}=\nabla-i A$ is the covariant gradient and $\Omega$ is a two-dimensional bounded and simply-connected domain, representing the cross-section of the material. We refer to the book \[SS1\] for mathematical results that have been obtained, and to \[SST, T\] for physics reference. See also \[AD\].

In this paper, we are interested in the regime where the intensity of the applied magnetic field $h_{\mathrm{ex}}$ is of order $1 / \varepsilon^{2}$, thus we set

$$
h_{\mathrm{ex}}=\frac{b}{\varepsilon^{2}} .
$$

For fixed $b$, if $\varepsilon$ is sufficiently small, it is known that $A$ is such that $\operatorname{curl} A$ is very close to $h_{\mathrm{ex}}$ (see e.g. Fournais-Helffer \[FH2\]). The behaviour of $u$, on the contrary, is strongly dependent on $b$ : when $b$ is too large $\left(b>b_{0} \simeq 1.695\right)$, the only critical point of the energy is the normal solution $u=0$, and $A$ is such that $\operatorname{curl} A=h_{\mathrm{ex}}$ (see \[GP\]). The behaviour of $u$ is analyzed by considering the linearized problem around the normal solution $u=0$, $\operatorname{curl} A=h_{\mathrm{ex}}$. Two eigenvalues emerge: the value of $b_{0}$ corresponds to an eigenvalue problem for a half-space, studied by many authors, see e.g. \[LP1, LP2, HM\], while $b=1$ is the eigenvalue for the full space $\mathbb{R}^{2}$. The value $b=1$, that is $h_{\mathrm{ex}}=1 / \varepsilon^{2}$ is also called the second critical field $H_{c_{2}}$, while $b_{0} / \varepsilon^{2}$ is the third critical field $H_{c_{3}}$.

For $b \in\left(1, b_{0}\right)$, the minimizer is such that $|u|$ is very small, except on a thin boundary layer close to the surface of the sample, referred to as surface superconductivity, see \[P1, Al2, HP, FH1\]. It is this boundary layer which is blown up and approximated by a half-space problem. The formal computations of Abrikosov \[Abr\] indicate a bifurcation at $b=1$. As soon as $b<1$, superconductivity is no longer present only on the surface of the sample but also in the bulk. For $b$ close to 1 (but smaller), it is expected that the modulus of the minimizer is small but nonzero and vanishes at isolated points, called vortices, located on a triangular lattice, referred to as the Abrikosov lattice. The rigorous proof of the optimal location of the vortices is an open problem, related to the minimization of a reduced energy. This is also called the Abrikosov problem. It is our aim in this paper to derive properties on the minimal energy and relate it, for $b$ close to 1, to the Abrikosov problem of minimizing an energy on a torus.

The situation for vortices is quite different from the smaller field case $h_{\mathrm{ex}} \ll 1 / \varepsilon^{2}$, or $b \rightarrow 0$ (refer to \[SS1\] for this regime) where vortices are local perturbations of the wave function, while in this paper, their size $\varepsilon$ is comparable to the interdistance between them. In particular the term in $\int\left(1-|u|^{2}\right)^{2}$ is no longer negligible.

Let us first be more precise about the space of minimization. The energy $J_{\Omega}$ admits the gauge invariance $J_{\Omega}(u, A)=J_{\Omega}\left(u e^{i \Phi}, A+\nabla \Phi\right)$ for any smooth function $\Phi$, and the physically relevant quantities, such as the modulus of the wave function or the current are gauge-invariant, see e.g. \[SS1\]. It is possible by a gauge change to restrict the minimization of the energy to the space

$$
\mathcal{H}=\left\{(u, A) \text { s.t. } u \in H^{1}(\Omega), A \in H^{1}(\Omega)\right\} .
$$

The problem of minimizing $J_{\Omega}$ for $b$ close to 1 has already been studied \[Al1, SS2\]. In \[SS2\], it is proved that the energy is uniformly distributed in the sample, leading to the definition of a function $f(b)$ :

Theorem 1 (\[SS2\]). Let $0 \leq b \leq 1$. There exists a continuous increasing function $f$ from $[0,1]$ to $\left[0, \frac{1}{4}\right]$, such that, as $\varepsilon \rightarrow 0$, for $(u, A)$ any minimizer of $J_{\Omega}$ in $\mathcal{H}$, for all $1 \geq R_{\varepsilon} \gg \varepsilon$, and all balls $B_{R_{\varepsilon}}$ of radius $R_{\varepsilon}$ included in $\Omega$, we have

$$
\lim _{\varepsilon \rightarrow 0} \frac{\varepsilon^{2} J_{B_{R_{\varepsilon}}}(u, A)}{\left|B_{R_{\varepsilon}}\right|}=\lim _{\varepsilon \rightarrow 0} \frac{\varepsilon^{2} \min _{\mathcal{H}} J_{B_{R_{\varepsilon}}}}{\left|B_{R_{\varepsilon}}\right|}=f(b)
$$

where \|.\| denotes the two-dimensional Lebesgue measure of a set. Moreover, there exists a positive constant $\alpha$ such that

$$
\alpha(1-b)^{2} \leq 1-4 f(b) \leq(1-b)^{2} .
$$

Thus, in (1.3), the mean energy of the minimizer in each ball $B_{R_{\varepsilon}}$ is very close to the minimal energy on the ball, provided that $R_{\varepsilon}$ is much larger than $\varepsilon$, that is there should be a large number of vortices in the ball $B_{R_{\varepsilon}}$. The value of this minimal energy is independent of the ball, hence the equidistribution of the energy. The lower bound for $1-4 f(b)$ is obtained by constructing a test-function which is periodic with respect to some square lattice. Estimates on the convergence of the average of the $L^{2}$ and $L^{4}$ norms of $u$, establishing that they decrease like $\sqrt{1-b}$ as $b \rightarrow 1$, thus showing an average decrease of bulk-superconductivity, are also proved in \[SS2\].

In this paper, we want to better characterize $f(b)$ in the limit when $b$ tends to 1, and relate it to a minimization problem on a torus. This relies on the study of the energy on a reduced space, which is the first eigenspace for a magnetic operator, also called lowest Landau level (LLL). This functional space is comprised of holomorphic functions multiplied by a particular Gaussian. The lowest Landau level was used in \[AB, ABN\] to analyze the vortex lattice in Bose-Einstein condensates. Our goal here is to show that a similar framework applies to the Ginzburg-Landau energy. Because our problem is posed on a torus, the space is finite dimensional, and the dimension is related to the number of zeroes, while in the case of BEC, the LLL is of infinite dimension. The results that we show are related to those obtained by Almog in \[Al1\] for rectangles. We hope to provide here a short and simple presentation of these results and to bridge between the works of \[Al1\] and \[ABN\].

In order to present our result, we rescale the functions $u$ and $A$, around some origin in $\Omega$, as follows:

$$
\begin{aligned}
u & \rightarrow u\left(\frac{\varepsilon x}{\sqrt{b}}\right) \\
A & \rightarrow \frac{\varepsilon}{\sqrt{b}} A\left(\frac{\varepsilon x}{\sqrt{b}}\right)
\end{aligned}
$$

and the energy $J_{\Omega}$ turns into $G_{\Omega \sqrt{b} / \varepsilon}$ where, for any domain $\mathcal{D}$, we denote

$$
G_{\mathcal{D}}(u, A)=\frac{1}{2} \int_{\mathcal{D}}\left|\nabla_{A} u\right|^{2}+\frac{b}{\varepsilon^{2}}|\operatorname{curl} A-1|^{2}+\frac{\left(1-|u|^{2}\right)^{2}}{2 b} .
$$

Theorem 1 from \[SS2\] implies that if ( $u, A$ ) is a minimizer of $G_{\Omega \sqrt{b} / \varepsilon}$, then for any $R_{\varepsilon}$ with $1 / \varepsilon \geq R_{\varepsilon} \gg 1$, as $\varepsilon$ tends to 0 , we have

$$
\frac{f(b)}{b}=\lim _{\varepsilon \rightarrow 0, R_{\varepsilon} \rightarrow \infty} \frac{G_{B_{R_{\varepsilon}}}(u, A)}{\left|B_{R_{\varepsilon}}\right|}=\lim _{\varepsilon \rightarrow 0, R_{\varepsilon} \rightarrow \infty} \frac{\min _{\mathcal{H}} G_{B_{R_{\varepsilon}}}}{\left|B_{R_{\varepsilon}}\right|} .
$$

We now want to reduce the Ginzburg-Landau energy to a periodic setting, in a sense that we will make precise below. As pointed out in \[SS2\], in the relation (1.8), balls can be replaced without loss of generality by squares, or other shapes like parallelograms. In what follows, instead of considering balls, we will consider parallelograms, that is unit cells for periodic problems: for $R \in \mathbb{R}_{+}^{*}$, and $\tau=\tau_{1}+i \tau_{2} \in \mathbb{C} \backslash \mathbb{R}$, we set $K_{\tau, R}$ to denote the unit parallelogram of the lattice

$$
\mathcal{L}_{\tau, R}=R(\mathbb{Z} \oplus \tau \mathbb{Z}) .
$$

We will consider $\tau$ as fixed, and let $R \rightarrow \infty$ in order to study large tori with fixed "shape". Our main result is going to reduce the calculation of $f(b)$, as $b$ tends to 1 , given by (1.8), to a minimization problem for $(u, A)$ where $u$ lies in a finite-dimensional subspace of "periodic" functions and $A=A_{0}$ is given by

$$
A_{0}=\frac{1}{2}(-y, x) \text { in } K_{\tau, R} .
$$

For that purpose, we define the energy $\mathcal{G}_{\tau, R}(u)=G_{K_{\tau, R}}\left(u, A_{0}\right)$, that is

$$
\mathcal{G}_{\tau, R}(u)=\frac{1}{2} \int_{K_{\tau, R}}\left|\nabla_{A_{0}} u\right|^{2}+\frac{\left(1-|u|^{2}\right)^{2}}{2 b} .
$$

Let us point out that $\mathcal{G}_{\tau, R}(u)$ no longer depends on $\varepsilon$, except through the fact that $R$ needs to be less than $1 / \varepsilon$. The next step is to set a framework for "periodic" boundary conditions, in the sense that the gauge-invariant quantities are periodic, namely $|u|$ and $\left|\nabla_{A_{0}} u\right|$ should be periodic, but not $u$ itself. More precisely, $u$ and $\nabla_{A_{0}} u$ taken at the point $(z+n R+m R \tau)$ for two integers $n$ and $m$, have to be gauge equivalent to $u$ and $\nabla_{A_{0}} u$ \[BGT\]. This yields the definition of the following space for $u$ (we will alternatively use complex coordinates and coordinates in $\mathbb{R}^{2}$ ) :

$$
E_{\tau, R}=\left\{u \in H^{1}\left(K_{\tau, R}, \mathbb{C}\right), \text { s.t. } u(z+R)=e^{\frac{i \pi N y}{R \tau_{2}}} u(z), u(z+R \tau)=e^{\frac{i \pi N}{R \tau_{2}}\left(\tau_{1} y-\tau_{2} x\right)} u(z)\right\}
$$

together with the quantization condition: $\left|K_{\tau, R}\right| /(2 \pi)$ is an integer, that is there exists $N \in \mathbb{N}^{*}$, such that

$$
R^{2} \tau_{2}=2 \pi N .
$$

This procedure is performed on the full Ginzburg-Landau energy in \[BGT, Du, Ay\] and we refer to \[NV\] and the references therein for the quantification of the torus. In fact, $A_{0}$ itself can be extended by periodicity (see \[BGT\]), but we do not enter into the details here. One may also check that $u \in E_{\tau, R}$ implies that the total degree of zeroes of $u$ in the torus is equal to $N$, also proportional to the flux of the magnetic field.

Our main result is the following.

**Theorem 2**. For every $\tau \in \mathbb{C} \backslash \mathbb{R}$, let $K_{\tau, R}$ denote the unit parallelogram of the lattice $\mathcal{L}_{\tau, R}=R(\mathbb{Z} \oplus \tau \mathbb{Z})$ and $G_{K_{\tau, R}}$ the Ginzburg-Landau energy (1.7) in this domain. Let $f(b)$ be the function defined in Theorem 1. Then, for all $b \in(0,1)$, for all $\tau \in \mathbb{C} \backslash \mathbb{R}$, we have

$$
f(b)=\lim _{\varepsilon \rightarrow 0, R \rightarrow \infty, R<1 / \varepsilon} b \frac{\min _{\mathcal{H}} G_{K_{\tau, R}}}{\left|K_{\tau, R}\right|}=\lim _{R \rightarrow \infty,\left|K_{\tau, R}\right| /(2 \pi) \in \mathbb{N}} b \frac{\min _{E_{\tau, R}} \mathcal{G}_{\tau, R}}{\left|K_{\tau, R}\right|}
$$

where $\mathcal{G}_{\tau, R}$ is defined in (1.10) and $E_{\tau, R}$ in (1.11). Moreover, we have the following expansion for $f(b)$ as $b$ approaches 1:

$$
\lim _{b \rightarrow 1} \frac{4 f(b)-1}{(1-b)^{2}}=\lim _{R \rightarrow \infty} \min _{v \in L_{\tau, R}} F_{\tau, R}(v) \quad \forall \tau \in \mathbb{C} \backslash \mathbb{R}
$$

where

$$
F_{\tau, R}(v)=\frac{1}{\left|K_{\tau, R}\right|} \int_{K_{\tau, R}}|v|^{4}-2|v|^{2}
$$

and $L_{\tau, R}$ is a finite-dimensional subspace of $E_{\tau, R}$ defined by functions such that $\mathcal{D}_{A_{0}} v:=$ $\left(\partial_{1}+i \partial_{2}+\frac{1}{2}(x+i y)\right) v=0$.

In (1.13), the first equality is a consequence of the definition of $f(b)$ and follows from (1.8), while the second equality is a reduction to an energy which no longer depends on $\varepsilon$. The information provided by (1.13) allows us to reduce the minimization to a subspace of $E_{\tau, R}$ and thus obtain in (1.14), a more precise expansion of $f(b)$ as $b \rightarrow 1$ than the one of (1.4). Let us emphasize that the limit on the r.h.s of (1.14) is thus independent of $\tau$.

The space $L_{\tau, R}$ can be viewed as the finite dimensional analogue of the "lowest Landau level" in \[ABN\]. It corresponds to the eigenspace for the smallest eigenvalue of the Schrödinger operator with magnetic field $-\nabla_{A_{0}}^{2}$, as we will see later. The functions in this space are explicit: they can be described using the Jacobi Theta function and are completely determined by their $N$ zeroes on each lattice cell, $N$ being defined by the quantization condition (1.12). The dimension of $L_{\tau, R}$ is also the integer $N$.

Let us give some ideas about the proof of our theorem. The first step consists in reducing the minimization of $G_{K_{\tau, R}}$ over $\mathcal{H}$, to a minimization for $u \in E_{\tau, R}$, and $A=A_{0}$. This reduction uses estimates on $A$ for a minimizer and tricks introduced in \[SS2\]. This proves (1.13). The error is unfortunately like $O(R)$, which does not allow to carry out estimates on how close the minimizers of these two problems are.

The second step consists in studying the minimization of $\mathcal{G}_{\tau, R}$ when $u \in E_{\tau, R}$ : we will show that if $u \in E_{\tau, R}$, we have the crucial relation (see Corollary 3.1)

$$
b \frac{\mathcal{G}_{\tau, R}(u)}{\left|K_{\tau, R}\right|}=\frac{1}{4}+\frac{b}{2\left|K_{\tau, R}\right|} \int_{K_{\tau, R}}\left|\mathcal{D}_{A_{0}} u\right|^{2}+\frac{(1-b)^{2}}{4} F_{\tau, R}\left(\frac{u}{\sqrt{1-b}}\right),
$$

where $F_{\tau, R}$ is defined in (1.15) and $\mathcal{D}_{A_{0}} u$ is defined at the end of Theorem 2. When $b$ tends to 1 , the last two terms are of different order and this forces, for an energy minimizer, $\mathcal{D}_{A_{0}} u$ to tend to 0. This leads us to analyze in details the space of functions $u$ such that $\mathcal{D}_{A_{0}} u=0$. It is the first eigenspace for $-\nabla_{A_{0}}^{2}$ in $E_{\tau, R}$, which we called $L_{\tau, R}$. Thus, we may project orthogonally a minimizer $u$ of $\mathcal{G}_{\tau, R}$ onto this first eigenspace $L_{\tau, R}$ and prove that its projection $u_{\Pi}$ is an almost minimizer of the energy $F_{\tau, R}$ restricted to $L_{\tau, R}$. We also get that $u-u_{\Pi}$ is small in the following sense:

**Proposition 1.1**. Let $u$ be a minimizer of $\mathcal{G}_{\tau, R}$ in $E_{\tau, R}$ and let $v=u / \sqrt{1-b}$. Let $v_{\Pi}$ be the $L^{2}$ orthogonal projection of $v$ onto $L_{\tau, R}$ and $w=v-v_{\Pi}$. Then for $\beta<1$, there exists a constant $C_{\beta, \tau}$ such that, for $R$ large,

$$
\begin{gathered}
\|v\|_{C^{0, \beta}\left(K_{\tau, R}\right)} \leq C_{\beta, \tau} R \\
\|w\|_{C^{0, \beta}\left(K_{\tau, R}\right)} \leq C_{\beta, \tau} R \sqrt{1-b} .
\end{gathered}
$$

Moreover,

$$
F_{\tau, R}\left(v_{\Pi}\right)=\min _{L_{\tau, R}} F_{\tau, R}+O\left(\left|K_{\tau, R}\right| \sqrt{1-b}\right) .
$$

If $R$ is large, but $b$ is sufficiently close to 1 , the last term in the estimate is a small error. The proof of this proposition relies on estimates of Lu and Pan \[LP2\], also proved in \[AB\], which are analogues of elliptic estimates applied to the operator $-\nabla_{A_{0}}^{2}$.

Let us finish with a discussion on related works in the literature. Almog \[Al1\] studies a similar problem, but instead of considering general tori, he works on rectangles only (that is $\tau=l i$ for some $l$ and the domain is $K_{l i, R}$ ), with some conditions on their size related to the way $b \rightarrow 1$. Here, we work on all tori shapes, we do not have restrictions on the rate of convergence of $b \rightarrow 1$. His proof is two-fold: on the one hand, he proves that if $u$ is a minimizer of $G_{\mathcal{D}}$, for an arbitrary domain $\mathcal{D}$, then its $L^{\infty}$ norm is small in terms of $b-1$. It is this estimate which allows him to truncate $u$ on the boundary of subrectangles to 0, so that the truncated function becomes an element of $E_{l i, R}$ and the energy he considers is $G_{K_{l i, R}}$. His constraints on the size of the rectangles provide an estimate on how close the initial minimizer is to that on $E_{l i, R}$. The core of his results is an equivalent of Proposition 1.1, that is the projections onto the lowest Landau level, that relies on rather technical computations instead of elliptic estimates as we do. But essentially the results are similar in nature. The price that we pay for our lack of constraints is that we do not have an estimate on the closeness of $u$ to the minimizer of $F_{\tau, R}$.

The minimization of $F_{\tau, R}$ over $L_{\tau, R}$ is another formulation of the Abrikosov problem: it is expected that, as $R$ tends to infinity, the zeroes of the minimizer are almost located on a triangular lattice whose unit cell has volume $2 \pi$. The main difficult open question is to prove this statement. It would be already satisfactory (but difficult) to prove that if $\tau=j=e^{2 i \pi / 3}$ (that is the large torus is already triangular), then the minimum of $F_{j, R}$ on $L_{j, R}$ is such that its zeroes are exactly on a triangular lattice of volume $2 \pi$. In other words, we expect the modulus of the solution to be periodic with respect to the small lattice $\mathcal{L}_{j, r_{0}}$ with $r_{0}^{2} \sqrt{3}=4 \pi$, additionally to the initial one. F. Nier \[Ni\] was able to prove recently that this solution with zeroes on a triangular lattice provides a local minimum of the energy $F_{j, R}$. The other fact which was previously known is that if the zeroes of $u$ are already assumed to be on a lattice of shape $\tau$ then the one minimizing $F_{\tau, R}$ is the triangular one, as proved in \[NV, ABN\].

The work in \[ABN\] deals with rotating Bose-Einstein condensates, described by the Gross-Pitaevskii energy, when the rotational velocity $\Omega$ tends to the transverse trapping velocity that is set to 1. This is the equivalent of the limit $b \rightarrow 1$, with the role of the applied magnetic field played by the rotational velocity. When $\Omega$ tends to 1 , the minimizer of the Gross-Pitaevskii energy can be restricted to the lowest Landau level, that is the first eigenspace for $-\nabla_{A_{0}}^{2}$ in $\mathbb{R}^{2}$ (instead of a bounded domain) as done in \[AB\]. The proof relies on the projection onto the LLL and elliptic estimates, as we do here for Proposition 1.1. The difference between our energy and the one for condensates is that the latter is posed in the whole space $\mathbb{R}^{2}$ but a trapping potential makes the problem compact: the mean value of $|u|^{2}$ on several cells of vortices, instead of being almost constant, is close, on a large scale, to an inverted parabola. In particular, there is no invariance of the mean energy per unit volume in the domain, but on the contrary dependence on it. Nevertheless, at the limit $b=1$ or $\Omega=1$, the two limiting problems, for condensates and superconductors, given by the minimization of $F_{\tau, R}$ should be the same, though the proof is still open in the case of condensates \[Aft, ABN\].

The paper is organized as follows: first we prove (1.13) in Section 2, then we study the operator $\mathcal{D}_{A_{0}}$, its eigenspace and its spectrum in Section 3, and finally, in Section 4, we prove Proposition 1.1 and the rest of Theorem 2.

## Open problems

- -  The first main open problem is the one mentioned above, which consists in showing that, as $R$ tends infinity, the minimizer of $F_{\tau, R}$ in $L_{\tau, R}$ has zeroes that form an almost triangular lattice, and an exact triangular lattice when the torus is already triangular, i.e. $\tau=j$.

- -  Does the fact that $F_{\tau, R}\left(v_{\Pi}\right) \sim \min F_{\tau, R}$ imply that $v_{\Pi}$ is close in some sense to the set of minimizers of $F_{\tau, R}$ in $L_{\tau, R}$ ? In what norm is there convergence? In particular do the zeroes of $v_{\Pi}$ converge?

- -  Link more precisely the minimizers of $G_{K_{\tau, R}}$ to the the minimizers restricted to $E_{\tau, R}$, as done in \[Al1\] but with sharper estimates valid in a wider regime.

- -  This would probably require some better $L^{\infty}$ estimates on minimizers $u$ of $G_{\Omega}$ : do estimates of the sort $|u(x)| \leq C_{\delta} \sqrt{1-b}$ when dist $\left(x, \partial G_{\Omega}\right) \geq \delta$ hold?

- -  Can anything else be said when $b$ is fixed and does not tend to 1 and can $f(b)$ then be better characterized? In particular, can we estimate the number of Landau levels filled according to the distance of $b$ to 1?

## 2 Reduction to a torus

In this section $b$ is fixed in (0, 1). We are going to prove the following:

**Proposition 2.1**. Let us recall that $A_{0}$ is given by (1.9), i.e. a vector field such that $\operatorname{div} A_{0} \equiv 0$ and $\operatorname{curl} A_{0} \equiv 1$. The function $f(b)$ defined in Theorem 1 has the property (1.13).

This way, studying $f(b)$ reduces to minimizing this simpler energy $\mathcal{G}$ on large tori (of any shape). We first show intermediate lemmas. The first one recalls some useful a priori estimates (see \[FH2\] Proposition 4.4):

**Lemma 2.1**. Let $\mathcal{D}$ be a bounded domain, $(u, A)$ be a minimizer of $G_{\mathcal{D}}$, then $|u| \leq 1$ and there exists a constant $C$ independent of $\varepsilon$ and $b$ such that

$$
\|\operatorname{curl} A-1\|_{C^{1}(\mathcal{D})} \leq \frac{C \varepsilon}{\sqrt{b}}, \quad\left\|\nabla_{A} u\right\|_{L^{\infty}(\mathcal{D})} \leq \frac{C}{\sqrt{b}} .
$$

Following exactly the method of \[SS2\], Lemma 3.1, we can show the following result:

**Lemma 2.2**. Let $f(b)$ be given by Theorem 1, and $(u, A)$ a minimizer of $G_{\Omega \frac{\sqrt{b}}{\varepsilon}}$. Then for all $R$ such that $1 \ll R<1 / \varepsilon$, and $K_{\tau, R} \subset \Omega \frac{\sqrt{b}}{\varepsilon}$,

$$
\frac{G_{K_{\tau, R}}(u, A)}{\left|K_{\tau, R}\right|}=\frac{\min _{\mathcal{H}} G_{K_{\tau, R}}(u, A)}{\left|K_{\tau, R}\right|}+o(1)=\frac{f(b)}{b}+o(1) \quad \text { as } \varepsilon \rightarrow 0,
$$

so that $(u, A)$ is an "almost minimizer" of $G_{K_{\tau, R}}$. Moreover, as $\varepsilon \rightarrow 0$,

$$
\begin{gathered}
\frac{1}{\left|K_{\tau, R}\right|} \int_{K_{\tau, R}}|u|^{4} \longrightarrow 1-4 f(b) \\
\frac{1-4 f(b)}{1-b}-o(1) \leq \frac{1}{\left|K_{\tau, R}\right|} \int_{K_{\tau, R}}|u|^{2} \leq \sqrt{1-4 f(b)}+o(1) .
\end{gathered}
$$

This amounts to writing the result of Theorem 1, but in parallelograms instead of balls. The results corresponding to (2.1) and (2.2) are also proved in \[SS2\].

In the proof of Proposition 2.1, we can thus restrict, in a first step, to a minimizer of $G_{K_{\tau, R}}$. We next reduce to the case $A=A_{0}$.

**Lemma 2.3**. Let $(v, B)$ be a minimizer of $G_{K_{\tau, R}}$, then $(v, B)$ is gauge-equivalent to some $(u, A)$ such that

$$
\left\|A-A_{0}\right\|_{L^{\infty}\left(K_{\tau, R}\right)} \leq C_{\tau} \frac{\varepsilon R}{\sqrt{b}}
$$

where $C_{\tau}$ is a constant depending only on $\tau$.

> [!proof]- Proof
> Let us solve
>
> $$
> \begin{cases}\Delta \phi=-\operatorname{div} B & \text { in } K_{\tau, R} \\ \frac{\partial \phi}{\partial \nu}=A_{0} \cdot \nu-B \cdot \nu & \text { on } \partial K_{\tau, R} .\end{cases}
> $$
>
> Then we take $A=B+\nabla \phi$. This way, $A$ satisfies $\operatorname{div} A=0=\operatorname{div} A_{0}$ and $\left(A-A_{0}\right) \cdot \nu=0$ on $\partial \Omega$. Thus we may write $A-A_{0}=\nabla^{\perp} \xi$ with $\xi=0$ on $\partial K_{\tau, R}$. Moreover,
>
> $$
> \Delta \xi=\operatorname{curl} A-\operatorname{curl} A_{0}=\operatorname{curl} B-1
> $$
>
> In view of Lemma 2.1, we have $\|\Delta \xi\|_{L^{\infty}\left(K_{\tau, R}\right)} \leq \frac{C \varepsilon}{\sqrt{b}}$. By elliptic regularity, we deduce
>
> $$
> \|\nabla \xi\|_{L^{\infty}\left(K_{\tau, R}\right)} \leq \frac{C_{\tau} R \varepsilon}{\sqrt{b}}
> $$
>
> and the result follows. $\square$



Thus, by a gauge-transformation, we may reduce to such a $(u, A)$ and are going to prove that its energy is close to $G_{K_{\tau, R}}\left(u, A_{0}\right)=\mathcal{G}_{\tau, R}(u)$, which no longer depends on $\varepsilon$.

**Lemma 2.4**. We have

$$
f(b)=\lim _{R \rightarrow \infty} b \frac{\min _{H^{1}} \mathcal{G}_{\tau, R}}{\left|K_{\tau, R}\right|} .
$$

> [!proof]- Proof
> In view of Lemma 2.3, we have
>
> $$
> \int_{K_{\tau, R}}\left|\nabla_{A} u\right|^{2}=\int_{K_{\tau, R}}\left|\nabla_{A_{0}} u\right|^{2}+O\left(\varepsilon^{2} R^{4} / b\right)
> $$
>
> If follows that
>
> $$
> G_{K_{\tau, R}}(u, A) \geq \frac{1}{2} \int_{K_{\tau, R}}\left|\nabla_{A} u\right|^{2}+\frac{\left(1-|u|^{2}\right)^{2}}{2 b}=G_{K_{\tau, R}}\left(u, A_{0}\right)+O\left(\varepsilon^{2} R^{4} / b\right) .
> $$
>
> Therefore, by minimality of $(u, A), \min _{\mathcal{H}} G_{K_{\tau, R}} \geq \min _{H^{1}} G_{K_{\tau, R}}\left(., A_{0}\right)+O\left(\varepsilon^{2} R^{4} / b\right)$. Also $\min G_{K_{\tau, R}} \leq \min G_{K_{\tau, R}}\left(., A_{0}\right)$. We deduce that
>
> $$
> \min _{\mathcal{H}} G_{K_{\tau, R}}=\min _{H^{1}} \mathcal{G}_{\tau, R}+O\left(\varepsilon^{2} R^{4} / b\right)
> $$
>
> and that $(u, A)$ is an almost minimizer of $\mathcal{G}_{\tau, R}$ in that sense. In view of Lemma 2.2, we deduce that
>
> $$
> f(b)=\lim _{\varepsilon \rightarrow 0,1 \ll R \ll 1 / \varepsilon} b \frac{\min _{H^{1}} \mathcal{G}_{\tau, R}}{\left|K_{\tau, R}\right|} .
> $$
>
> But since $\mathcal{G}_{\tau, R}$ does not depend on $\varepsilon$, we may suppress the constraints on $R$ and just replace them with $R \rightarrow \infty$. $\square$



> [!proof]- Proof of Proposition 2
> 1. Let us consider $\chi$ a cut-off function which is identically equal to 1 in $K_{\tau, R-2}$, to 0 in $K_{\tau, R} \backslash K_{\tau, R-1}$ and such that $|\nabla \chi| \leq C$. A similar proof to that of \[SS2\], Lemma 3.1, allows to check that
>
> $$
> \mathcal{G}_{\tau, R}(u)=G_{K_{\tau, R}}\left(u, A_{0}\right)=G_{K_{\tau, R}}\left(\chi u, A_{0}\right)+O(R)=\mathcal{G}_{\tau, R}(\chi u)+O(R) .
> $$
>
> It follows that
>
> $$
> \frac{\min _{H^{1}\left(K_{\tau, R}\right)} \mathcal{G}_{\tau, R}}{\left|K_{\tau, R}\right|} \sim \frac{\min _{H_{0}^{1}\left(K_{\tau, R}\right)} \mathcal{G}_{\tau, R}}{\left|K_{\tau, R}\right|} \quad \text { as } R \rightarrow \infty .
> $$
>
> But $H_{0}^{1}$ can be viewed as a subspace of $E_{\tau, R}$ (conditions (1.11) are satisfied) thus
>
> $$
> \frac{\min _{H_{0}^{1}\left(K_{\tau, R}\right)} \mathcal{G}_{\tau, R}}{\left|K_{\tau, R}\right|} \geq \frac{\min _{E_{\tau, R}} \mathcal{G}_{\tau, R}}{\left|K_{\tau, R}\right|} \geq \frac{\min _{H^{1}\left(K_{\tau, R}\right)} \mathcal{G}_{\tau, R}}{\left|K_{\tau, R}\right|}
> $$
>
> and from (2.4) and (2.3), it follows that Proposition 2.1 holds. $\square$



## 3 The operator $\mathcal{D}_{A_{0}}$ and its first eigenspace

We now study the operator $-\nabla_{A_{0}}^{2}$ over the space $E_{\tau, R}$. For the sake of completeness, we include the proof of results which are known in other contexts. We will need the Theta function, naturally associated with the lattice $\mathbb{Z} \oplus \tau \mathbb{Z}$, defined by

$$
\Theta_{\tau}(v)=\frac{1}{i} \sum_{n=-\infty}^{+\infty}(-1)^{n} e^{i \pi \tau(n+1 / 2)^{2}} e^{(2 n+1) \pi i v}, \quad v \in \mathbb{C}
$$

We refer the reader to \[Cha\] for details. The Theta function vanishes exactly on the lattice $\mathbb{Z} \oplus \tau \mathbb{Z}$ and satisfies

$$
\Theta_{\tau}(v)=-\Theta_{\tau}(-v), \quad \Theta_{\tau}(v+1)=-\Theta_{\tau}(v), \quad \Theta_{\tau}(v+\tau)=-e^{-i \pi \tau} e^{-2 \pi i v} \Theta_{\tau}(v) .
$$

**Proposition 3.1**. The operator $-\nabla_{A_{0}}^{2}$ is self-adjoint positive over the subspace $E_{\tau, R}$. Its lowest eigenvalue is equal to 1, and the associated eigenspace, called $L_{\tau, R}$, has complex dimension $N=\frac{\left|K_{\tau, R}\right|}{2 \pi}$ and is described by the functions

$$
u(z)=\lambda e^{-|z|^{2} / 4} e^{z^{2} / 4-i \pi N z / R} \prod_{k=1}^{N} \Theta_{\tau}\left(\frac{z-z_{k}}{R}\right)
$$

where $\lambda$ is any complex number, $z_{k}$ are $N$ points in $K_{\tau, R}$, satisfying the constraint

$$
\sum_{k=1}^{N} z_{k}=R N \frac{1+\tau}{2} \quad \bmod \mathcal{L}_{\tau, R} .
$$

The second eigenvalue of $-\nabla_{A_{0}}^{2}$ is greater than 3 . Let us point out that this space is the finite dimensional equivalent of the lowest Landau level as used e.g. in \[GJ, ABN\].

**Corollary 3.1**. Let $u \in E_{\tau, R}$ and let $\mathcal{D}_{A_{0}}=\partial_{1}+i \partial_{2}+\frac{1}{2}(x+i y)$, then

$$
\begin{aligned}
\mathcal{G}_{\tau, R}(u)=G_{K_{\tau, R}}\left(u, A_{0}\right) & =\frac{1}{2} \int_{K_{\tau, R}}|u|^{2}+\left|\mathcal{D}_{A_{0}} u\right|^{2}+\frac{\left(1-|u|^{2}\right)^{2}}{2 b} \\
& =\frac{1}{2} \int_{K_{\tau, R}}\left|\mathcal{D}_{A_{0}} u\right|^{2}+\frac{\left|K_{\tau, R}\right|}{b}\left(\frac{1}{4}+\frac{(1-b)^{2}}{4} F_{\tau, R}\left(\frac{u}{\sqrt{1-b}}\right)\right)
\end{aligned}
$$

If additionally $u \in L_{\tau, R}$, then $\mathcal{D}_{A_{0}} u=0$ and

$$
\begin{aligned}
\mathcal{G}_{\tau, R}(u)=\frac{1}{2} \int_{K_{\tau, R}}|u|^{2}+\frac{\left(1-|u|^{2}\right)^{2}}{2 b} & =\frac{\left|K_{\tau, R}\right|}{4 b}+\frac{1}{4 b} \int_{K_{\tau, R}}|u|^{4}-2(1-b)|u|^{2} . \\
& =\frac{\left|K_{\tau, R}\right|}{4 b}\left(1+(1-b)^{2} F_{\tau, R}\left(\frac{u}{\sqrt{1-b}}\right)\right) .
\end{aligned}
$$

> [!proof]- Proof of Proposition 3
> 1. We introduce the operator
>
> $$
> \mathcal{D}_{A_{0}}=\partial_{1}+i \partial_{2}+\frac{1}{2}(x+i y)=2 \partial_{\bar{z}}+\frac{z}{2}
> $$
>
> in complex coordinates notation, where $\partial_{\bar{z}}=\frac{1}{2}\left(\partial_{x}+i \partial_{y}\right)$. This operator corresponds to the creation operator in second quantification and is naturally associated with $-\nabla_{A_{0}}^{2}$ as we will see below, cf. \[GJ\]. In \[SS2\], it was introduced for a general field $A$ following the Bogomolnyi trick for self-duality.
>
> The adjoint of $\mathcal{D}_{A_{0}}$ with respect to the scalar product in $L^{2}$ is $\mathcal{D}_{A_{0}}^{*}=-2 \partial_{z}+\frac{1}{2} \bar{z}$. Straightforward computations yield
>
> $$
> \begin{aligned}
> & \mathcal{D}_{A_{0}} \mathcal{D}_{A_{0}}^{*}=-4 \partial_{z \bar{z}}-z \partial_{z}+\bar{z} \partial_{\bar{z}}+\frac{1}{4}|z|^{2}+1, \\
> & \mathcal{D}_{A_{0}}^{*} \mathcal{D}_{A_{0}}=-4 \partial_{z \bar{z}}-z \partial_{z}+\bar{z} \partial_{\bar{z}}+\frac{1}{4}|z|^{2}-1,
> \end{aligned}
> $$
>
> hence we deduce the canonical relations:
>
> $$
> \begin{gathered}
> \mathcal{D}_{A_{0}} \mathcal{D}_{A_{0}}^{*}+\mathcal{D}_{A_{0}}^{*} \mathcal{D}_{A_{0}}=-2 \Delta+\frac{1}{2}|z|^{2}-2\left(i y \partial_{y}+i x \partial_{y}\right)=-2 \nabla_{A_{0}}^{2} \\
> \mathcal{D}_{A_{0}} \mathcal{D}_{A_{0}}^{*}-\mathcal{D}_{A_{0}}^{*} \mathcal{D}_{A_{0}}=2 I .
> \end{gathered}
> $$
>
> In particular, $-\nabla_{A_{0}}^{2}=\mathcal{D}_{A_{0}}^{*} \mathcal{D}_{A_{0}}+I$. One may check that the periodicity conditions (1.11) ensure that $\nabla_{A_{0}} u$ is really periodic with respect to $\mathcal{L}_{\tau, R}$. Thus the previous relation implies (after an integration by parts which yields no boundary term)
>
> $$
> \int_{K_{\tau, R}}\left|\nabla_{A_{0}} u\right|^{2}=\int_{K_{\tau, R}}\left|\mathcal{D}_{A_{0}} u\right|^{2}+|u|^{2} .
> $$
>
> Therefore, the lowest eigenvalue of $-\nabla_{A_{0}}^{2}$ in $E_{\tau, R}$, characterized via the Rayleigh quotient
>
> $$
> \min _{u \in E_{\tau, R}} \frac{\int_{K_{\tau, R}}\left|\nabla_{A_{0}} u\right|^{2}}{\int_{K_{\tau, R}}|u|^{2}}
> $$
>
> is equal to 1 and the eigenspace $L_{\tau, R}$ identifies with the solutions of $\mathcal{D}_{A_{0}} u=0$ in $E_{\tau, R}$. In particular, returning to the form (3.6), we see that it is made up of functions $u=f(z) e^{-|z|^{2} / 4}$ with $f$ holomorphic. We can be more specific about the structure of $f$ as we will see below.
>
> Let us now consider $u \in L_{\tau, R}^{\perp}=\left(\operatorname{Ker} \mathcal{D}_{A_{0}}\right)^{\perp}$ (where the orthogonal is taken for the $L^{2}$ scalar product on $E_{\tau, R}$ ). Clearly $u$ belongs to the closure of the range of $\mathcal{D}_{A_{0}}^{*}$. We may thus assume $u=\mathcal{D}_{A_{0}}^{*} v$. In (3.9), we replace $\mathcal{D}_{A_{0}} u$ by $\mathcal{D}_{A_{0}} \mathcal{D}_{A_{0}}^{*} v$ and use (3.8) to find
>
> $$
> \begin{aligned}
> \left\langle-\nabla_{A_{0}}^{2} u, u\right\rangle=\langle(I & \left.\left.+\mathcal{D}_{A_{0}}^{*} \mathcal{D}_{A_{0}}\right) u, u\right\rangle=\|u\|^{2}+\left\langle 2 v+\mathcal{D}_{A_{0}}^{*} \mathcal{D}_{A_{0}} v, \mathcal{D}_{A_{0}} u\right\rangle \\
> & \quad=\|u\|^{2}+2\left\langle\mathcal{D}_{A_{0}}^{*} v, u\right\rangle+\left\langle\mathcal{D}_{A_{0}}^{*} \mathcal{D}_{A_{0}} v, \mathcal{D}_{A_{0}} \mathcal{D}_{A_{0}}^{*} v\right\rangle=3\|u\|^{2}+\left\|\mathcal{D}_{A_{0}}^{*} \mathcal{D}_{A_{0}} v\right\|^{2} .
> \end{aligned}
> $$
>
> We conclude that, for $u \in L_{\tau, R}^{\perp}$,
>
> $$
> \left\langle-\nabla_{A_{0}}^{2} u, u\right\rangle \geq 3\|u\|^{2},
> $$
>
> and this proves the last assertion of the proposition. Let us now characterize better the eigenspace $L_{\tau, R}$. We have seen that it is made up of functions $u=f(z) e^{-|z|^{2} / 4}$ with $f$ holomorphic, satisfying the periodicity condition (1.11), which implies in particular that $|u|$ is periodic. Since $f$ is holomorphic, it has a finite number of zeroes in $K_{\tau, R}$. Let us call $N_{0}$ this number and call $z_{k}$ the zeroes. We are going to prove that (3.3) holds. This is a consequence of Hadamard’s factorization theorem. The proof is similar to that in \[ABN\]. Since $f$ and the function $\prod_{k=1}^{N_{0}} \Theta_{\tau}\left(\frac{z-z_{k}}{R}\right)$ have the same zeroes, their quotient is an analytic function which does not vanish in $K_{\tau, R}$. Hence one can find an analytic function $\phi$ such that
>
> $$
> f(z)=e^{\phi(z)} \prod_{k=1}^{N_{0}} \Theta_{\tau}\left(\frac{z-z_{k}}{R}\right) .
> $$
>
> The $\mathcal{L}_{\tau, R}$-periodicity of $|u(z)|=e^{-\frac{|z|^{2}}{4}}|f(z)|$ implies the upper bound
>
> $$
> \forall z \in \mathbb{C}, e^{\mathbb{R} e(\phi(z))-\frac{|z|^{2}}{4}}\left|\prod_{k=1}^{N_{0}} \Theta_{\tau}\left(\frac{z-z_{k}}{R}\right)\right| \leq C_{1} .
> $$
>
> Therefore, when the periodicity cell $Q$ is chosen such that $\mathcal{L}_{\tau, R} \cap \partial Q=\varnothing$, there exists a constant $C>0$ such that $\forall z \in \partial Q+\mathcal{L}_{\tau, R}, \quad \mathbb{R e}(\phi(z)) \leq C|z|^{2}+\ln \left(C C_{1}\right)$. Since $\mathbb{R e}(\phi(z))$ is a harmonic function, the maximum principle yields $\forall z \in \mathbb{C}, \quad \mathbb{R e}(\phi(z)) \leq C^{\prime}\left(|z|^{2}+1\right)$ for some constant $C^{\prime}>0$. The Hadamard factorization theorem, see \[Boa\], then implies that $\phi$ is a harmonic polynomial of degree 2, that is there exists $(\delta, \eta, \beta) \in \mathbb{C}^{3}$ such that
>
> $$
> f(z)=e^{\delta+\eta z+\beta z^{2}} \prod_{k=1}^{N_{0}} \Theta_{\tau}\left(\frac{z-z_{k}}{R}\right) .
> $$
>
> Conditions (1.11) and the properties on Theta (3.2) imply that
>
> $$
> \begin{aligned}
> & e^{\eta R+\beta R^{2}-R^{2} / 4} e^{2 \beta R z-R x / 2}(-1)^{N_{0}}=e^{\frac{i \pi N y}{R \tau_{2}}} \\
> & (-1)^{N_{0}} e^{\eta R \tau+R^{2} \tau^{2} / 4-R^{2}|\tau|^{2} / 4+R \tau z / 2-R x \tau_{1} / 2-R y \tau_{2}-i \pi \tau N_{0}-2 i \pi N_{0} z / R+2 i \pi \sum_{k} z_{k} / R}=e^{\frac{i \pi N}{R \tau_{2}}\left(\tau_{1} y-\tau_{2} x\right)}
> \end{aligned}
> $$
>
> The first equality yields
>
> $$
> \beta=\frac{1}{4}, \quad R^{2} \tau_{2}=2 \pi N, \quad \eta=-i\left(\frac{\pi N}{R}+\frac{2 k \pi}{R}\right)
> $$
>
> for some integer $k$, while it follows from the second one that
>
> $$
> N_{0}=N, \quad \eta=-i \frac{\pi N}{R},
> $$
>
> and
>
> $$
> \sum_{k=1}^{N} z_{k}=R N \frac{1+\tau}{2} \bmod \mathcal{L}_{\tau, R} .
> $$
>
> This yields (3.3). $\square$



> [!proof]- Proof of Corollary 3
> 1. Equality (3.4) is a direct consequence of (3.9) while (3.5) follows from the definition of $L_{\tau, R}$. $\square$



## 4 The behavior as $b \rightarrow 1$

The aim of this section is to prove Proposition 1.1.

### 4.1 Upper bound for the energy

**Lemma 4.1**. We have

$$
\min _{L_{\tau, R}} F_{\tau, R} \leq \frac{-1}{2 \pi \gamma(\tau)}
$$

where $\gamma(\tau)$ denotes the Abrikosov parameter of the lattice $\mathcal{L}_{\tau, \nu}$ defined by $\nu^{2}=2 \pi / \tau_{2}$ and

$$
\gamma(\tau)=\min _{L_{\tau, \nu}, \nu^{2} \tau_{2}=2 \pi} \frac{\int_{K_{\tau, \nu}}|v|^{4}}{\left(\int_{K_{\tau, \nu}}|v|^{2}\right)^{2}} .
$$

The computation of $\gamma(\tau)$ has been made in \[ABN\]: it is equal to the Abrikosov parameter and related to a series for Husimi functions for which Voros-Nonenmacher \[NV\] studied the minimizer in terms of $\tau$. It follows from these two papers that $\min _{\tau} \gamma$ is achieved when $\tau=j$, that is for the triangular lattice. An approximate value for $1 / \gamma(j)$ is 0.86.

> [!proof]- Proof
> One specific choice of test function is to fix a lattice with a unit cell having a volume $2 \pi$, that is $\mathcal{L}_{\tau, \nu}=\nu(\mathbb{Z} \oplus \tau \mathbb{Z})$ with $\nu^{2} \tau_{2}=2 \pi$. Then as seen in Proposition 3.1, the corresponding first eigenspace $L_{\tau, \nu}$ is one-dimensional and spanned by $u_{\tau}$, which is multiple of $\Theta_{\tau}((z-(1+\tau) / 2) / \nu)$, as given by (3.3).
>
> Now if $v$ is any function in $L_{\tau, \nu}$, we have $v=\lambda u_{\tau}$ and $F_{\tau, \nu}\left(\lambda u_{\tau}\right)$ is minimal for $\lambda^{2}=$ $\left(\int_{K_{\tau, \nu}}\left|u_{\tau}\right|^{2}\right) /\left(\int_{K_{\tau, \nu}}\left|u_{\tau}\right|^{4}\right)$. This implies in particular that
>
> $$
> F_{\tau, \nu}\left(\lambda u_{\tau}\right)=-\frac{1}{\left|K_{\tau, \nu}\right|} \frac{\left(\int_{K_{\tau, \nu}}\left|u_{\tau}\right|^{2}\right)^{2}}{\int_{K_{\tau, \nu}}\left|u_{\tau}\right|^{4}} .
> $$
>
> Since $\gamma(\tau)$ is invariant when the function $v$ varies in $L_{\tau, \nu}$, we have
>
> $$
> \min _{L_{\tau, \nu}} F_{\tau, \nu}=\frac{-1}{2 \pi \gamma(\tau)} .
> $$
>
> Now if $R^{2} \tau_{2} / 2 \pi$ is an integer, (1.12) is satisfied and a specific test function in $E_{\tau, R}$ can be constructed by simply extending the previous $\lambda u_{\tau}$ by "periodicity" i.e. taking $\lambda u_{\tau}(z+\nu(n+m \tau))$, for $n, m$ integers. The periodicity of $\left|u_{\tau}\right|$ implies that
>
> $$
> F_{\tau, R}\left(\lambda u_{\tau}\right)=F_{\tau, \nu}\left(\lambda u_{\tau}\right)=-\frac{1}{2 \pi \gamma(\tau)},
> $$
>
> hence the result. $\square$



**Remark 4.1**. In order to try to minimize $F_{\tau, R}$, we have taken test-configurations which are periodic with respect to smaller lattices (of the same shape). However, we do not believe that the estimate above is optimal, unless $\tau=j$. The natural conjecture is rather that

$$
\liminf _{R \rightarrow \infty} \min _{L_{\tau, R}} F_{\tau, R}=-\frac{1}{2 \pi \gamma(j)} .
$$

This corresponds to showing that in large tori, the optimal location of vortices is still on a triangular lattice, except for negligible boundary effects. Observe that the inequality

$$
\liminf _{R \rightarrow \infty} \min _{L_{\tau, R}} F_{\tau, R} \leq-\frac{1}{2 \pi \gamma(j)}
$$

is already not so easy to obtain. We now easily deduce

**Proposition 4.1**. For any $\tau$ and any $b \in(0,1)$, we have

$$
\min _{E_{\tau, R}} \frac{\mathcal{G}_{\tau, R}}{\left|K_{\tau, R}\right|} \leq \frac{1}{4 b}\left(1+(1-b)^{2} \min _{L_{\tau, R}} F_{\tau, R}\right) \leq \frac{1}{4 b}\left(1-(1-b)^{2} \frac{1}{2 \pi \gamma(\tau)}\right) .
$$

**Corollary 4.1**. For any $b \in(0,1)$, we have

$$
f(b) \leq \frac{1}{4}+\frac{(1-b)^{2}}{4} \inf _{\tau \in \mathbb{C} \backslash \mathbb{R}} \liminf _{R \rightarrow \infty} \min _{v \in L_{\tau, R}} F_{\tau, R}(v) \leq \frac{1}{4}-\frac{(1-b)^{2}}{4} \frac{1}{2 \pi \gamma(j)} .
$$

> [!proof]- Proof of the proposition
> It suffices to build a test-configuration: let us take $v_{0}$ a minimizer of $F_{\tau, R}$ in $L_{\tau, R}$, and take $u_{0}=v_{0} \sqrt{1-b}$. Since $u_{0} \in L_{\tau, R}$, we use (3.5) and find
>
> $$
> \begin{aligned}
> \mathcal{G}_{\tau, R}\left(u_{0}\right) & =\frac{\left|K_{\tau, R}\right|}{4 b}\left(1+(1-b)^{2} F_{\tau, R}\left(v_{0}\right)\right) \\
> & =\frac{\left|K_{\tau, R}\right|}{4 b}\left(1+(1-b)^{2} \min _{L_{\tau, R}} F_{\tau, R}\right) .
> \end{aligned}
> $$
>
> The second inequality follows from Lemma 4.1. $\square$



> [!proof]- Proof of the corollary
> In view of the characterisation of $f$ by (1.13), we deduce
>
> $$
> f(b) \leq \frac{1}{4}+\frac{(1-b)^{2}}{4} \liminf _{R \rightarrow \infty} \min _{L_{\tau, R}} F_{\tau, R} .
> $$
>
> Since this is true for every $\tau$, minimizing the right-hand side over $\tau$ and using Lemma 4.1 gives the result (since we know that $\gamma$ is minimized for $\tau=j$ ). $\square$



**Remark 4.2**. In \[SS2\] an upper bound for $f$ of this sort was given by using configurations periodic with respect to square lattices. We see here that this upper bound can be improved by taking triangular lattices, but it is still open whether there is equality above, i.e. whether triangular-periodic configurations are energetically optimal.

### 4.2 Lower bound as $b \rightarrow 1$

**Proposition 4.2**. Let $u$ be a minimizer of $\mathcal{G}_{\tau, R}$ in $E_{\tau, R}$. Then as $R \rightarrow \infty$,

$$
\frac{\mathcal{G}_{\tau, R}(u)}{\left|K_{\tau, R}\right|} \geq \frac{1}{4 b}+\frac{(1-b)^{2}}{4 b}\left(\min _{L_{\tau, R}} F_{\tau, R}+O\left(\left|K_{\tau, R}\right|(1-b)^{\frac{1}{2}}\right)\right) .
$$

The proof consists in projecting the minimizer $u$ onto the space $L_{\tau, R}$ and checking, using elliptic estimates, that $u$ and its projection $u_{\Pi}$ are close. Finally, we prove that $F_{\tau, R}\left(u_{\Pi}\right)$ is close to $\min _{L_{\tau, R}} F_{\tau, R}$. Unfortunately, we are not able to prove that $u_{\Pi}$ is close to a minimizer of $F_{\tau, R}$ (see open problems). The proof is similar to that of \[AB\] for the reduction of the minimization of the Gross-Pitaevskii energy to the lowest Landau level. In \[Al1\], the projection onto the lowest Landau level is also used, but with different elliptic estimates.

Proof. - Step 1: upper bounds. From Proposition 4.1 we have

$$
\frac{1}{\left|K_{\tau, R}\right|} \mathcal{G}_{\tau, R}(u) \leq \frac{1-(1-b)^{2} /(2 \pi \gamma(\tau))}{4 b}
$$

for any $R$ such that $R^{2} \tau_{2} /(2 \pi) \in \mathbb{N}$. Using (3.4), writing $\alpha=\frac{1}{2 \pi \gamma(\tau)}$, and rearranging the terms, we find

$$
\frac{1}{\left|K_{\tau, R}\right|} \int_{K_{\tau, R}}\left|\mathcal{D}_{A_{0}} u\right|^{2}+\frac{\left(|u|^{2}-(1-b)\right)^{2}}{2 b} \leq \frac{(1-\alpha)(1-b)^{2}}{2 b} .
$$

We let $v=u / \sqrt{1-b}$ and deduce that

$$
\begin{gathered}
\frac{1}{\left|K_{\tau, R}\right|} \int_{K_{\tau, R}}\left(1-|v|^{2}\right)^{2} \leq(1-\alpha) \\
\frac{1}{\left|K_{\tau, R}\right|} \int_{K_{\tau, R}}\left|\mathcal{D}_{A_{0}} v\right|^{2} \leq \frac{(1-\alpha)(1-b)}{2 b} .
\end{gathered}
$$

It follows that

$$
\left(\int_{K_{\tau, R}}|v|^{4}\right)^{1 / 2} \leq\left\||v|^{2}-1\right\|_{L^{2}}+\|1\|_{L^{2}} \leq 2\left|K_{\tau, R}\right|^{1 / 2}
$$

and also using the Cauchy-Schwarz inequality, that

$$
\int_{K_{\tau, R}}|v|^{2} \leq 2\left|K_{\tau, R}\right| .
$$

\- Step 2. The function $v$ belongs to $E_{\tau, R}$, we may project it orthogonally (for $L^{2}\left(K_{\tau, R}\right)$ ) onto $L_{\tau, R}$. Let $v_{\Pi}$ denote its projection, and let us write

$$
v=v_{\Pi}+w
$$

Since $w \in L_{\tau, R}^{\perp}$, we have from Proposition 3.1 and (3.9) that

$$
3 \int_{K_{\tau, R}}|w|^{2} \leq \int_{K_{\tau, R}}\left|\nabla_{A_{0}} w\right|^{2}=\int_{K_{\tau, R}}\left|\mathcal{D}_{A_{0}} w\right|^{2}+|w|^{2}
$$

and thus

$$
2 \int_{K_{\tau, R}}|w|^{2} \leq \int_{K_{\tau, R}}\left|\mathcal{D}_{A_{0}} w\right|^{2}
$$

But since $v_{\Pi} \in L_{\tau, R}$ and $w \in L_{\tau, R}^{\perp}$ we have $\mathcal{D}_{A_{0}} v=\mathcal{D}_{A_{0}} w$ and thus, in view of (4.9), we get

$$
\frac{1}{\left|K_{\tau, R}\right|} \int_{K_{\tau, R}}|w|^{2} \leq \frac{(1-\alpha)(1-b)}{4 b} .
$$

\- Step 3: We use the estimates of Lu-Pan \[LP2\], or rather the adaptation proved in \[AB\]: for any $(f, A)$, there exists a constant $C$ such that

$$
\left\|\nabla_{A} f\right\|_{H^{1}\left(B_{r}\right)} \leq C\left(\|\Delta A\|_{\infty},\|\operatorname{curl} A\|_{\infty}\right)\left(\left\|\nabla_{A}^{2} f\right\|_{L^{2}\left(B_{2 r}\right)}+\|f\|_{L^{2}\left(B_{2 r}\right)}\right)
$$

where $C$ is independent of $r$. We deduce the following estimates

**Lemma 4.2**. Let $u$ be a minimizer of $\mathcal{G}_{\tau, R}$ in $E_{\tau, R}, v=u / \sqrt{1-b}$, and let $v_{\Pi}$ its orthogonal projection onto $L_{\tau, R}$ and $w=v-v_{\Pi}$. Then for $\beta<1$ there exists a constant $C_{\beta, \tau}$ such that, for $R$ large enough,

$$
\begin{gathered}
\|v\|_{C^{0, \beta}\left(K_{\tau, R}\right)} \leq C_{\beta, \tau} R \\
\|w\|_{C^{0, \beta}\left(K_{\tau, R}\right)} \leq C_{\beta, \tau} R \sqrt{1-b} .
\end{gathered}
$$

> [!proof]- Proof
> For $R$ sufficiently large, $R>2$ and $R \tau_{2}>2$, so that for any $x \in K_{\tau, R}, B(x, 2) \subset M_{R}$, defined by $M_{R}=K_{\tau, R}(1+m R+n R \tau)$, with $m, n \in\{-1,0,1\}$. We use the fact that since $u$ is a minimizer of $G_{K_{\tau, R}}\left(., A_{0}\right), v$ solves the Euler-Lagrange equation
>
> $$
> -\nabla_{A_{0}}^{2} v=\frac{v}{b}\left(1-(1-b)|v|^{2}\right)
> $$
>
> hence estimate (4.14) yields that for any $x \in K_{\tau, R}$,
>
> $$
> \left\|\nabla_{A_{0}} v\right\|_{H^{1}(B(x, 1))} \leq C\|v\|_{L^{2}(B(x, 2))}+C(1-b)\left\|v|v|^{2}\right\|_{L^{2}(B(x, 2))} .
> $$
>
> From (4.17) it is also easily shown (using the maximum principle) that $|u| \leq 1$ hence $|v| \leq 1 / \sqrt{1-b}$. Moreover, since $v \in E_{\tau, R},|v|$ is periodic, hence $\|v\|_{L^{2}\left(M_{R}\right)} \leq 9\|v\|_{L^{2}\left(K_{\tau, R}\right)}$. Using (4.11) we find $\|v\|_{L^{2}(B(x, 2))} \leq C R$. Similarly
>
> $$
> (1-b)\left\|v|v|^{2}\right\|_{L^{2}(B(x, 2))} \leq(1-b)\|v\|_{L^{\infty}}\left\||v|^{2}\right\|_{L^{2}(B(x, 2)} \leq C \sqrt{1-b} R
> $$
>
> by (4.10). Inserting into (4.18), we conclude that $\left\|\nabla_{A_{0} v}\right\|_{H^{1}\left(B_{1}(x)\right)} \leq C R$, where $C$ does not depend on $x$ in $K_{\tau, R}$. The Sobolev embedding yields (4.15).
>
> For the estimate on $w$, we use (4.17) and recall that $-\nabla_{A_{0}}^{2} v_{\Pi}=v_{\Pi}$, hence
>
> $$
> -\nabla_{A_{0}}^{2} w=\frac{v}{b}\left(1-(1-b)|v|^{2}\right)-v_{\Pi}=\frac{1}{b} w+\frac{1}{b} v_{\Pi}(1-b)-\frac{1}{b}(1-b) v|v|^{2} .
> $$
>
> Using (4.14), we find as above for all $x \in K_{\tau, R}$,
>
> $$
> \left\|\nabla_{A_{0}} w\right\|_{H^{1}\left(B_{1}(x)\right)} \leq C\left(\|w\|_{L^{2}\left(K_{\tau, R}\right)}+(1-b)\left\|v_{\Pi}\right\|_{L^{2}\left(K_{\tau, R}\right)}+\sqrt{1-b}\left\||v|^{2}\right\|_{\left.L^{2}\left(K_{\tau, R}\right)\right)} .\right.
> $$
>
> Estimates (4.11)-(4.10)-(4.13) yield $\left\|\nabla_{A_{0}} w\right\|_{H^{1}\left(B_{1}(x)\right)} \leq C R \sqrt{1-b}$, where $C$ does not depend on $x$ in $K_{\tau, R}$. The Sobolev embedding yields (4.16). $\square$



It follows that $\|w\|_{L^{\infty}} \leq C\left|K_{\tau, R}\right|^{\frac{1}{2}} \sqrt{1-b}$ and $\left\|v_{\Pi}\right\|_{L^{\infty}} \leq C\left|K_{\tau, R}\right|^{\frac{1}{2}}$. - Step 4: We estimate $\int_{K_{\tau, R}}|v|^{4}-2|v|^{2}$. By definition of $v_{\Pi}$ and $w$, we have

$$
-2 \int_{K_{\tau, R}}|v|^{2}=-2 \int_{K_{\tau, R}}\left|v_{\Pi}\right|^{2}+|w|^{2} \geq-2 \int_{K_{\tau, R}}\left|v_{\Pi}\right|^{2}-C\left|K_{\tau, R}\right|(1-b)
$$

where the last inequality comes from (4.13). Moreover,

$$
\begin{array}{r}
\int|v|^{4} \geq \int\left|v_{\Pi}\right|^{4}+4\left(v_{\Pi} \cdot w\right)\left(|w|^{2}+\left|v_{\Pi}\right|^{2}\right) \geq \int\left|v_{\Pi}\right|^{4}-2\left(\left\|v_{\Pi}\right\|_{L^{\infty}}^{2}+\|w\|_{L^{\infty}}^{2}\right)\left\|v_{\Pi}\right\|_{L^{2}}\|w\|_{L^{2}} \\
\geq \int\left|v_{\Pi}\right|^{4}-C \sqrt{1-b}\left|K_{\tau, R}\right|^{2} .
\end{array}
$$

We conclude that

$$
\int_{K_{\tau, R}}|v|^{4}-2|v|^{2} \geq \int_{K_{\tau, R}}\left|v_{\Pi}\right|^{4}-2\left|v_{\Pi}\right|^{2}-C\left|K_{\tau, R}\right|^{2} \sqrt{1-b} .
$$

Inserting into (3.4), we find

$$
\left.\frac{b}{\left|K_{\tau, R}\right|} \mathcal{G}_{\tau, R}(u)-\frac{1}{4} \geq \frac{(1-b)^{2}}{4} F_{\tau, R}(v) \geq \frac{(1-b)^{2}}{4} F_{\tau, R}\left(v_{\Pi}\right)+O\left(\left|K_{\tau, R}\right|(1-b)^{5 / 2}\right)\right)
$$

and (4.6) follows. $\square$

We deduce immediately that if $b$ tends to 1 and $R \rightarrow \infty$ in such a way that $\sqrt{1-b}\left|K_{\tau, R}\right| \rightarrow$ 0, then

$$
\limsup _{R \rightarrow \infty, \sqrt{1-b\left|K_{\tau, R}\right| \rightarrow 0}} b \frac{\mathcal{G}_{\tau, R}(u)}{\left|K_{\tau, R}\right|} \geq \frac{1}{4}+\frac{(1-b)^{2}}{4} \min _{L_{\tau, R}} F_{\tau, R}
$$

But by the characterisation (1.13), the left-hand side is equivalent as $b \rightarrow 1$ to $f(b)$ hence we deduce

$$
\liminf _{b \rightarrow 1} \frac{4 f(b)-1}{(1-b)^{2}} \geq \limsup _{R \rightarrow \infty} \min _{L_{\tau, R}} F_{\tau, R} .
$$

Comparing with (4.5), we deduce that the liminf and limsup are equal and the second assertion of Theorem 2 follows. The first assertion is also easily true.

Now if $u$ minimizes $\mathcal{G}_{\tau, R}$, and $v_{\Pi}$ is the projection on $L_{\tau, R}$ as above, comparing (4.3) to (4.19) we deduce also that

$$
F_{\tau, R}\left(v_{\Pi}\right)=\min _{L_{\tau, R}} F_{\tau, R}+O\left(\left|K_{\tau, R}\right| \sqrt{1-b}\right) .
$$

With the content of Lemma 4.2, Proposition 1.1 is proved.

## References

\[Abr\] A. A. Abrikosov, Magnetic properties of group II Superconductors, J. Exptl. Theoret. Phys. (USSR) 32(5), (1957), 1147-1182. \[Aft\] A. Aftalion, Vortices in Bose Einstein condensates, Progress in Nonlinear Differential Equations and Their Applications, Vol. 67, Birkhaüser, (2006). \[AB\] A. Aftalion and X. Blanc, Reduced energy functionals for a three dimensional fast rotating Bose Einstein condensates (2006), to appear in Ann. I.H.P. Analyse non linéaire. \[ABN\] A. Aftalion, X. Blanc and F. Nier, Lowest Landau Level functional and Bargmann spaces for Bose Einstein Condensates, J. Func. Anal, 241, 661-702, (2006). \[AD\] A. Aftalion, Q. Du, The bifurcation diagram for the Ginzburg-Landau system for superconductivity, Physica D 163 (2002) 94-105. \[Al1\] Y. Almog, Abrikosov lattices in finite domains, to appear in Comm. Math. Phys., 262, (2006), No. 3, 677-702. \[Al2\] Y. Almog, Nonlinear surface superconductivity for type-II superconductors in the large domain limit, Arch. Rat. Mech. Anal. 165, (2002), 271-293. \[Ay\] H. Aydi, PhD thesis, Université Paris-XII, 2004. \[BGT\] E. Barany, M. Golubitsky and J. Turski, Bifurcations with local gauge symmetries in the Ginzburg-Landau Equations, Physica D, 56, (1992), 35-56. \[Boa\] R.P. Boas Jr, Entire Functions, Academic Press, New York, (1954). \[Cha\] K. Chandrasekharan, Elliptic Functions, Grundlehren der mathematischen Wissenschaften 281, Springer, (1985). \[Du\] M. Dutour, Bifurcation vers l’état d’Abrikosov et diagramme de phase, PhD thesis, University of Orsay, (1999). \[FH1\] S. Fournais and B. Helffer On the third critical field in Ginzburg-Landau theory, Comm. Math. Phys., 266, (2006), No. 1, 153-196. \[FH2\] S. Fournais and B. Helffer, Optimal Uniform Elliptic Estimates for the Ginzburg-Landau System, preprint, (2006). \[GP\] T. Giorgi and D. Phillips, The breakdown of superconductivity due to strong fields for the Ginzburg-Landau model. SIAM J. Math. Anal, 30, (1999), no. 2, 341-359. \[GJ\] S.M. Girvin and T. Jach, Formalism for the quantum hall effect: Hilbert spaces of analytic functions, Phys. Rev. B, 29, (1984), 5617-5625.

- [HM] B. Helffer and A. Morame, Magnetic bottles in connection with superconductivity, J. Funct. Anal. 185 (2001), no. 2, 604-680.

- [HP] B. Helffer and X. B. Pan, Upper critical field and location of surface nucleation of superconductivity, Ann. Inst. H. Poincaré Anal. Non Linéaire, 20, (2003), no. 1, 145-181.

- [LP1] K. Lu and X. B. Pan, Gauge-invariant eigenvalue problems in $\mathbb{R}^{2}$ and $\mathbb{R}_{+}^{2}$, Trans. AMS, 352, (2000), 1247-1276.

- [LP2] K. Lu and X. B. Pan, Eigenvalue problems of Ginzburg-Landau operator in bounded domains, J. Math. Phys., 40, (1999), 2647-2670.

- [Ni] F. Nier, A propos des fonctions Theta et des réseaux d’Abrikosov, to appear in Séminaire X-EDP 2006-2007.

- [NV] S. Nonnenmacher and A. Voros, Chaotic Eigenfunctions in Phase Space, J. Stat. Phys. 92, (1998), 431-518.

- [P1] X. B. Pan, Surface superconductivity in applied magnetic fields above $H_{c_{2}}$, Comm. Math. Phys., 228 (2), (2002), 327-370.

- [SST] D. Saint-James, G. Sarma and E. Thomas, Type-II Superconductivity, Pergamon Press, Oxford, (1969).

- [SS1] E. Sandier and S. Serfaty, Vortices in the Magnetic Ginzburg-Landau model, Progress in Nonlinear Differential Equations and Their Applications, Vol. 70, Birkhaüser, (2007).

- [SS2] E. Sandier and S. Serfaty, The decrease of bulk-superconductivity close to the second critical field in the Ginzburg-Landau model, SIAM J. Math. Anal, 34, (2003), No. 4, 939-956.

- [T] M. Tinkham, Introduction to Superconductivity, 2d edition, McGraw-Hill, (1996).
