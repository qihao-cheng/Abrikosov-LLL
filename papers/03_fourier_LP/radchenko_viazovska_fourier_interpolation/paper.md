---
title: "Fourier interpolation on the real line"
author: ["Danylo Radchenko", "Maryna Viazovska"]
---

Danylo Radchenko · Maryna Viazovska

[原版 PDF](source.pdf) · [全部论文](../../../library.md)

> [!abstract] Abstract
> In this paper we construct an explicit interpolation formula for Schwartz functions on the real line. The formula expresses the value of a function at any given point in terms of the values of the function and its Fourier transform on the set $\{0, \pm \sqrt{1}, \pm \sqrt{2}, \pm \sqrt{3}, \ldots\}$. The functions in the interpolating basis are constructed in a closed form as an integral transform of weakly holomorphic modular forms for the theta subgroup of the modular group.

## 1. Introduction

Let $f: \mathbb{R} \rightarrow \mathbb{R}$ be an integrable function and let $\widehat{f}$ be the Fourier transform of $f$ :

$$
\widehat{f}(\xi)=\int_{-\infty}^{\infty} f(x) e^{-2 \pi i \xi x} d x
$$

The classical Whittaker-Shannon interpolation formula (see \[19\], \[15\]) states that if the Fourier transform $\widehat{f}$ is supported in $[-w / 2, w / 2]$, then

$$
f(x)=\sum_{n \in \mathbb{Z}} f(n / w) \operatorname{sinc}(w x-n),
$$

where $\operatorname{sinc}(x)=\sin (\pi x) /(\pi x)$ is the cardinal sine function. In other words, the functions $s_{n}(x)=\operatorname{sinc}(w x-n)$ form an interpolation basis on the set $\frac{1}{w} \mathbb{Z}$ for the space of functions whose Fourier transform is supported in $[-w / 2, w / 2]$ (the so-called Paley-Wiener space $P W_{w}$ ). For a nice overview of history of the Whittaker-Shannon formula, its generalizations and other related results, see \[7\].

Note that it is not possible to apply the Whittaker-Shannon formula directly to functions whose Fourier transform $\widehat{f}$ has unbounded support, say, to $f(x)=\exp \left(-\pi x^{2}\right)$. The main goal of this paper is to prove an interpolation formula that can be applied to arbitrary Schwartz functions on the real line.

**Theorem 1**. There exists a collection of even Schwartz functions $a_{n}: \mathbb{R} \rightarrow \mathbb{R}$ with the property that for any even Schwartz function $f: \mathbb{R} \rightarrow \mathbb{R}$ and any $x \in \mathbb{R}$ we have

$$
f(x)=\sum_{n=0}^{\infty} a_{n}(x) f(\sqrt{n})+\sum_{n=0}^{\infty} \widehat{a}_{n}(x) \widehat{f}(\sqrt{n}),
$$

where the right-hand side converges absolutely. As immediate corollary of Theorem 1, we get the following.

**Corollary 1**. Let $f: \mathbb{R} \rightarrow \mathbb{R}$ be an even Schwartz function that satisfies

$$
f(\sqrt{n})=\widehat{f}(\sqrt{n})=0, \quad n \in \mathbb{Z}_{\geq 0} .
$$

Then $f$ vanishes identically. Denote by $\mathfrak{s}$ the vector space of all rapidly decaying sequences of real numbers, i.e., sequences $\left(x_{n}\right)_{n \geq 0}$ such that for all $k>0$ we have $n^{k} x_{n} \rightarrow 0, n \rightarrow \infty$. If we denote by $\mathcal{S}_{\text {even }}$ the space of even Schwartz functions on $\mathbb{R}$ (see Section 6 for a formal definition), then there is a well-defined map $\Psi: \mathcal{S}_{\text {even }} \rightarrow \mathfrak{s} \oplus \mathfrak{s}$ given by

$$
\Psi(f)=(f(\sqrt{n}))_{n \geq 0} \oplus(\widehat{f}(\sqrt{n}))_{n \geq 0} .
$$

Together with Theorem 1 the following result gives a complete description of what values an even Schwartz function and its Fourier transform can take at $\pm \sqrt{n}$ for $n \geq 0$.

**Theorem 2**. The map $\Psi$ is an isomorphism of the space of even Schwartz functions onto the vector space $\operatorname{ker} L \subset \mathfrak{s} \oplus \mathfrak{s}$, where $L: \mathfrak{s} \oplus \mathfrak{s} \rightarrow \mathbb{R}$ is the linear functional

$$
L\left(\left(x_{n}\right)_{n \geq 0},\left(y_{n}\right)_{n \geq 0}\right)=\sum_{n \in \mathbb{Z}} x_{n^{2}}-\sum_{n \in \mathbb{Z}} y_{n^{2}} .
$$

In the proof of Theorem 1 we will give an explicit construction of the interpolating basis $\left\{a_{n}(x)\right\}_{n \geq 0}$. For instance, the Fourier invariant part of $a_{n}$ will be given by

$$
a_{n}(x)+\widehat{a_{n}}(x)=\int_{-1}^{1} g_{n}(z) e^{i \pi x^{2} z} d z,
$$

where $g_{n}$ is a certain weakly holomorphic modular form of weight $3 / 2$, and the integral is over a semicircle in the upper half-plane. The anti-invariant part $a_{n}(x)-\widehat{a_{n}}(x)$ will be defined by a similar expression. For an explicit example, we define $a_{0}(x)$ by

$$
a_{0}(x)=\frac{1}{4} \int_{-1}^{1} \theta^{3}(z) e^{i \pi x^{2} z} d z
$$

where $\theta(z)$ is the classical theta series

$$
\theta(z)=\sum_{n \in \mathbb{Z}} e^{i \pi n^{2} z} .
$$

The modular transformation property of $g_{n}$ is chosen in such a way that it complements the action of the Fourier transform on Gaussian functions:

$$
\widehat{e_{z}}(\xi)=\frac{1}{\sqrt{-i z}} e_{-1 / z}(\xi),
$$

where $e_{z}(x)=e^{i \pi z x^{2}}$, and the square root is chosen to be positive when $z$ lies on the imaginary axis (this comment also applies whenever expression $(-i z)^{\alpha}$ occurs throughout the paper; note that $z$ belongs to the upper half-plane). For instance, using the identity

$$
\theta\left(-\frac{1}{z}\right)=\sqrt{-i z} \theta(z)
$$

and applying the change of variable $z \mapsto-1 / z$ in the integral that defines $a_{0}(x)$ we see that $\widehat{a_{0}}=a_{0}$. The general definition of $a_{n}$ needs some preparation and will be given in Section 4. The plots of the first three functions are shown in Figure 1.

An analogue of Theorem 1 holds also for odd Schwartz functions, but we postpone its formulation until Section 7. It is possible to combine the two results into a general interpolation theorem, but it is more convenient to work with the two cases separately.

**Remark**. Another way to interpret equation (2) is to think of it as a "deformation" of the classical Poisson summation formula

$$
\sum_{n \in \mathbb{Z}} f(n)=\sum_{n \in \mathbb{Z}} \widehat{f}(n),
$$

which will be a special case of (2) for $x=0$ (more precisely, $-a_{n^{2}}(0)=\widehat{a_{n^{2}}}(0)=1$ for $n \geq 1, a_{0}(0)=\widehat{a_{0}}(0)=1 / 2$, and all other values are zero). Note also that equation (2) gives a continuous family of measures $\mu_{x}$ such that $\mu_{x}$ is a tempered distribution, and

![Figure 1](<https://cdn.mathpix.com/cropped/b2632a13-90be-45c6-bb6f-602645dd0407-03.jpg?height=900&width=1364&top_left_y=243&top_left_x=351>)

Figure 1. Plots of $a_{n}$ and $\widehat{a_{n}}$ for $n=0,1,2$.

both $\mu_{x}$ and $\widehat{\mu_{x}}$ have locally finite support. Such measures are called crystalline measures, for general discussion and some interesting examples see \[11\], \[8\].

Our general approach fits into the framework of Eichler cohomology (see \[6\]; some relevant results can also be found in \[9\] and \[10\]) but for the most part we avoid using its general results and terminology. In our case we prefer to obtain explicit estimates by direct methods, and this also allows us to keep the proofs relatively self-contained.

Let us also remark that functions with properties similar to that of $a_{n}$ have recently been used in \[17\] and \[3\] to solve the sphere packing problem in dimensions 8 and 24. The functions constructed there, motivated by the Cohn-Elkies optimization problem \[2\], were also solutions to a very special case of an interpolation problem closely related to (2) that also involved the values of the first derivative. Similarly, in the Paley-Wiener space, an analogue of (1) for second-order interpolation (i.e., interpolation of values of the function and the values of its first derivative) plays important role in optimization problems of Beurling and Selberg, see \[16\].

The paper is organized as follows. In Section 2 we recall some known facts about modular forms for the theta group $\Gamma_{\theta}$. In Section 3 we compute an explicit basis of a certain space of weakly holomorphic modular forms of weight 3/2 for the group $\Gamma_{\theta}$. Then, in Section 4 we use these modular forms to construct an interpolation basis for the even Schwartz functions and prove some of its properties. In the next section we prove an estimate on the growth of this sequence functions; this is by far the most technical part of the paper. In Section 6 we prove the main result for even functions, and in Section 7 we define the interpolation basis and formulate corresponding statements for the odd functions.

Acknowledgements. The authors would like to thank Max Planck Institute for Mathematics, Bonn for hospitality and support while this paper was being written. The first named author would like to thank The Absus Salam International Centre for Theoretical Physics, Trieste for financial support. The second named author would also like to thank the Berlin Mathematical School for financial support and excellent research environment.

The authors are grateful to Andrew Bakan, Andriy Bondarenko, Emanuel Carneiro, Yves Meyer, Don Zagier, and the anonymous referee for many helpful remarks and comments. The second named author is grateful to Andriy Bondarenko for sharing his conjecture about the existence of the interpolation formula.

## 2. The theta group

In this section we set up notation and collect facts about the theta group and related modular forms. Most of the material from this section can be found, in much greater detail, in \[13\]. For a motivated general introduction to the theory of modular forms, see \[21\].

### 2.1. Upper half-plane and the action of $\operatorname{SL}_{2}(\mathbb{R})$

Denote by $\mathfrak{H}$ the complex upper half-plane $\{z \in \mathbb{C}: \operatorname{Im}(z)>0\}$. The group $\operatorname{SL}_{2}(\mathbb{R})$ of $2 \times 2$ matrices with real coefficients and determinant 1 acts on the upper half-plane on the left by Moebius transformations

$$
\gamma z=\frac{a z+b}{c z+d}, \quad \gamma=\left(\begin{array}{ll}
a & b \\
c & d
\end{array}\right) \in \operatorname{SL}_{2}(\mathbb{R}) .
$$

The kernel of this action coincides with the center $\{ \pm I\}$ of $\operatorname{SL}_{2}(\mathbb{R})$ and thus we can work with the action of $\operatorname{PSL}_{2}(\mathbb{R})=\operatorname{SL}_{2}(\mathbb{R}) /\{ \pm I\}$ instead.

We will use special notation for the following elements of $\mathrm{SL}_{2}(\mathbb{Z})$ (or, by abuse of notation, of $\operatorname{PSL}_{2}(\mathbb{Z})$ ):

$$
I=\left(\begin{array}{ll}
1 & 0 \\
0 & 1
\end{array}\right), \quad T=\left(\begin{array}{ll}
1 & 1 \\
0 & 1
\end{array}\right), \quad S=\left(\begin{array}{cc}
0 & -1 \\
1 & 0
\end{array}\right) .
$$

Recall that $\Gamma(2) \subset \mathrm{SL}_{2}(\mathbb{Z})$ is defined as

$$
\Gamma(2)=\left\{A \in \mathrm{SL}_{2}(\mathbb{Z}) \left\lvert\, A \equiv\left(\begin{array}{ll}
1 & 0 \\
0 & 1
\end{array}\right)(\bmod 2)\right.\right\},
$$

and the theta group $\Gamma_{\theta}$ is the subgroup of $\mathrm{SL}_{2}(\mathbb{Z})$ generated by $S$ and $T^{2}$, or, equivalently,

$$
\Gamma_{\theta}=\left\{A \in \mathrm{SL}_{2}(\mathbb{Z}) \left\lvert\, A \equiv\left(\begin{array}{ll}
1 & 0 \\
0 & 1
\end{array}\right)\right. \text { or }\left(\begin{array}{ll}
0 & 1 \\
1 & 0
\end{array}\right)(\bmod 2)\right\} .
$$

Note the obvious inclusions $\mathrm{SL}_{2}(\mathbb{Z}) \supset \Gamma_{\theta} \supset \Gamma(2)$. The group $\Gamma(2)$ has three cusps 0, 1, and $\infty$, while the group $\Gamma_{\theta}$ has only two cusps: 1 and $\infty$. The standard fundamental domain for the theta group is (see Figure 2)

$$
\mathcal{D}=\{\tau \in \mathfrak{H}:|\tau|>1, \operatorname{Re}(\tau) \in(-1,1)\} .
$$

Finally, we are going to use the " $\theta$-automorphy factor" on the group $\Gamma_{\theta}$, which we define for all $z \in \mathfrak{H}$ and $\gamma \in \Gamma_{\theta}$ by

$$
j_{\theta}(z, \gamma)=\frac{\theta(z)}{\theta(\gamma z)} .
$$

From the definition it immediately follows that $j_{\theta}\left(z, \gamma_{1} \gamma_{2}\right)=j_{\theta}\left(z, \gamma_{2}\right) j_{\theta}\left(\gamma_{2} z, \gamma_{1}\right)$, so $j_{\theta}$ is indeed an automorphy factor on $\Gamma_{\theta}$. We have $j_{\theta}\left(z, T^{2}\right)=1$ and $j_{\theta}(z, S)=(-i z)^{-1 / 2}$, and in general we have $j_{\theta}\left(z,\left(\begin{array}{cc}a & b \\ c & d\end{array}\right)\right)=\zeta \cdot(c z+d)^{-1 / 2}$ for some suitable 8-th root of unity $\zeta$ (an explicit expression for $\zeta$ can be found in \[13, Th. 7.1\]). Using this automorphy factor we define the following slash operator in weight $k / 2$ (that acts on holomorphic functions defined on the upper half-plane $\mathfrak{H}$ )

$$
\left(\left.f\right|_{k / 2} A\right)(z)=j_{\theta}(z, A)^{k} f\left(\frac{a z+b}{c z+d}\right),
$$

![Figure 1](<https://cdn.mathpix.com/cropped/b2632a13-90be-45c6-bb6f-602645dd0407-05.jpg?height=597&width=1396&top_left_y=293&top_left_x=334>)

Figure 2. Fundamental domain for $\Gamma_{\theta}$.

where $A=\left(\begin{array}{cc}a & b \\ c & d\end{array}\right) \in \Gamma_{\theta}$. More generally, for $\varepsilon \in\{-,+\}$ define a slash operator $\left.\right|_{k / 2} ^{\varepsilon}$ by

$$
\left.f\right|_{k / 2} ^{\varepsilon} A=\left.\chi_{\varepsilon}(A) f\right|_{k / 2} A,
$$

where $\chi_{\varepsilon}: \Gamma_{\theta} \rightarrow\{ \pm 1\}$ is the homomorphism defined by $\chi_{\varepsilon}(S)=\varepsilon$ and $\chi_{\varepsilon}\left(T^{2}\right)=1$. The slash operator defines a group action, that is, $f|A B=(f \mid A)| B$. Another fact that we will use is that for all $\left(\begin{array}{cc}a & b \\ c & d\end{array}\right) \in \operatorname{SL}_{2}(\mathbb{R})$ we have

$$
\operatorname{Im}\left(\frac{a \tau+b}{c \tau+d}\right)=\frac{\operatorname{Im}(\tau)}{|c \tau+d|^{2}} .
$$

For any real number $a$ we will denote by $q^{a}$ the analytic function

$$
q^{a}=q^{a}(z)=\exp (2 \pi i a z) .
$$

Any $N$-periodic holomorphic function on $\mathfrak{H}$ admits an expansion in powers of $q^{1 / N}$ (in general as a Laurent series, but in our case such expansions will have only finitely many negative powers). We will be using subscripts to indicate the main variable of $q$, i.e., $q_{\tau}^{a}$ is the same as $q^{a}(\tau)$; by default the variable of $q^{a}$ is $z$.

### 2.2. Modular forms for the group $\Gamma_{\theta}$

We begin by defining the classical Jacobi theta series (the so-called Thetanullwerte):

$$
\begin{aligned}
& \Theta_{2}(z)=\sum_{n \in \mathbb{Z}+\frac{1}{2}} q^{\frac{1}{2} n^{2}}=2 \frac{\eta(2 z)^{2}}{\eta(z)}, \\
& \Theta_{3}(z)=\sum_{n \in \mathbb{Z}} q^{\frac{1}{2} n^{2}}=\frac{\eta(z)^{5}}{\eta(z / 2)^{2} \eta(2 z)^{2}} \quad(=\theta(z)), \\
& \Theta_{4}(z)=\sum_{n \in \mathbb{Z}}(-1)^{n} q^{\frac{1}{2} n^{2}}=\frac{\eta(z / 2)^{2}}{\eta(z)},
\end{aligned}
$$

where $\eta(z)=q^{1 / 24} \prod_{n \geq 1}\left(1-q^{n}\right)$ is the Dedekind eta function. The functions $\Theta_{2}^{4}, \Theta_{3}^{4}$, and $\Theta_{4}^{4}$ generate the ring of holomorphic modular forms on $\Gamma(2)$ and satisfy the Jacobi identity

$$
\Theta_{3}^{4}=\Theta_{2}^{4}+\Theta_{4}^{4} .
$$

The $q$-expansions of these forms at the cusp $i \infty$ are as follows:

$$
\begin{aligned}
\Theta_{2}^{4}(z) & =16 q^{1 / 2}+64 q^{3 / 2}+96 q^{5 / 2}+O\left(q^{3}\right) \\
\Theta_{3}^{4}(z) & =1+8 q^{1 / 2}+24 q+32 q^{3 / 2}+24 q^{2}+48 q^{5 / 2}+O\left(q^{3}\right), \\
\Theta_{4}^{4}(z) & =1-8 q^{1 / 2}+24 q-32 q^{3 / 2}+24 q^{2}-48 q^{5 / 2}+O\left(q^{3}\right) .
\end{aligned}
$$

Under the action of $\mathrm{SL}_{2}(\mathbb{Z})$ the theta functions transform as follows. Under the action of $S$ we have

$$
\begin{aligned}
& (-i z)^{-1 / 2} \Theta_{2}(-1 / z)=\Theta_{4}(z), \\
& (-i z)^{-1 / 2} \Theta_{3}(-1 / z)=\Theta_{3}(z), \\
& (-i z)^{-1 / 2} \Theta_{4}(-1 / z)=\Theta_{2}(z),
\end{aligned}
$$

and under the action of $T$ we have

$$
\begin{aligned}
& \Theta_{2}(z+1)=e^{i \pi / 4} \Theta_{2}(z), \\
& \Theta_{3}(z+1)=\Theta_{4}(z), \\
& \Theta_{4}(z+1)=\Theta_{3}(z)
\end{aligned}
$$

Together with the $q$-series for $\Theta_{2}, \Theta_{3}$, and $\Theta_{4}$, these transformations allow us to compute the $q$-series expansion of any expression in theta functions at any of the three cusps of $\Gamma(2)$.

Using these theta functions we can define the classical modular lambda invariant

$$
\lambda(z)=\frac{\Theta_{2}^{4}(z)}{\Theta_{3}^{4}(z)}=16 q^{1 / 2}-128 q+704 q^{3 / 2}+\ldots,
$$

which is a Hauptmodul for $\Gamma(2)$. In particular, we have

$$
\lambda\left(\frac{a z+b}{c z+d}\right)=\lambda(z), \quad\left(\begin{array}{ll}
a & b \\
c & d
\end{array}\right) \equiv\left(\begin{array}{ll}
1 & 0 \\
0 & 1
\end{array}\right)(\bmod 2),
$$

and any meromorphic function with these transformation properties and with appropriate behavior at the cusps can be expressed as a rational function of $\lambda$. From (10) - (12) we see that under the action of $\mathrm{PSL}_{2}(\mathbb{Z})$ the function $\lambda(z)$ transforms as follows:

$$
\begin{aligned}
\lambda\left(-\frac{1}{z}\right) & =1-\lambda(z), \\
\lambda(z+1) & =\frac{\lambda(z)}{\lambda(z)-1} .
\end{aligned}
$$

Since $\Theta_{3}, \Theta_{2}$, and $\Theta_{4}$ do not vanish in $\mathfrak{H}$ (by the product expression in terms of $\eta(z)$ ), we get the well-known fact that $\lambda(z)$ omits the values 0 and 1.

Using $\lambda(z)$, define a Hauptmodul $J$ for the group $\Gamma_{\theta}$

$$
J(z)=\frac{1}{16} \lambda(z)(1-\lambda(z))=\frac{\Theta_{2}^{4}(z) \Theta_{4}^{4}(z)}{16 \Theta_{3}^{8}(z)}=q^{1 / 2}-24 q+300 q^{3 / 2}+\ldots .
$$

Note that $J(z)=\eta(z / 2)^{24} \eta(2 z)^{24} \eta(z)^{-48}$, hence it does not have zeros in $\mathfrak{H}$. This function satisfies the transformation laws

$$
\begin{aligned}
J\left(-\frac{1}{z}\right) & =J(z), \\
J(z+2) & =J(z),
\end{aligned}
$$

and it maps the fundamental domain $\mathcal{D}$ conformally onto the cut plane $\mathbb{C} \backslash[1 / 64,+\infty)$. Finally, note that $1 / J$ vanishes at the cusp 1 since a simple calculation shows that

$$
\frac{1}{J(1-1 / z)}=-4096 q-98304 q^{2}+O\left(q^{3}\right) .
$$

### 2.3. Asymptotic notation

We freely use the standard big $O$ notation. In addition, we also use Vinogradov’s "\<\<" sign

$$
f \ll_{\varepsilon, \delta, \ldots} g \quad \Leftrightarrow \quad f=O_{\varepsilon, \delta, \ldots}(g) .
$$

Notationally, we prefer to use " $O$ " for sequences and additive remainders, while for most inequalities with implied constants we use "\<\<".

## 3. Weakly holomorphic modular forms on $\Gamma_{\theta}$ of weight $3 / 2$

We begin by constructing a basis for a certain space of weakly holomorphic modular forms of weight $3 / 2$. Namely, let $\left\{g_{n}^{+}(z)\right\}_{n \geq 0}$ and $\left\{g_{n}^{-}(z)\right\}_{n \geq 1}$ be two collections of holomorphic functions on the upper half-plane $\mathfrak{H}$ that satisfy the transformation properties

$$
\begin{aligned}
g_{n}^{\varepsilon}(z+2) & =g_{n}^{\varepsilon}(z), \\
(-i z)^{-3 / 2} g_{n}^{\varepsilon}(-1 / z) & =\varepsilon g_{n}^{\varepsilon}(z),
\end{aligned}
$$

as well as the following behavior at the cusps

$$
\begin{aligned}
& g_{n}^{+}(z)=q^{-n / 2}+O\left(q^{1 / 2}\right), z \rightarrow i \infty, \\
& g_{n}^{-}(z)=q^{-n / 2}+O(1), z \rightarrow i \infty, \\
& g_{n}^{\varepsilon}(1+i / t) \rightarrow 0, t \rightarrow \infty .
\end{aligned}
$$

The reason behind these conditions will be made clear in the next section. We make the following ansatz:

$$
\begin{aligned}
& g_{n}^{+}(z)=\theta^{3}(z) P_{n}^{+}\left(J^{-1}(z)\right), \\
& g_{n}^{-}(z)=\theta^{3}(z)(1-2 \lambda(z)) P_{n}^{-}\left(J^{-1}(z)\right),
\end{aligned}
$$

where $P_{n}^{ \pm} \in \mathbb{Q}[x]$ are monic polynomials of degree $n$ and $P_{n}^{-}(0)=0$. The polynomials $P_{n}^{ \pm}$ are uniquely determined by the first two conditions in (17), since $J^{-1}$ has $q$-expansion starting with $q^{-1 / 2}+24+O\left(q^{1 / 2}\right)$, and thus the coefficients of $P_{n}^{ \pm}$can be found by inverting an upper-triangular matrix. The transformation properties (16) follow from the properties of $J(z)$ and $\lambda(z)$. The first few of these functions are

$$
\begin{aligned}
& g_{0}^{+}=\theta^{3}, \\
& g_{1}^{+}=\theta^{3} \cdot\left(J^{-1}-30\right), \\
& g_{2}^{+}=\theta^{3} \cdot\left(J^{-2}-54 J^{-1}+192\right),
\end{aligned}
$$

$$
\begin{aligned}
& g_{1}^{-}=\theta^{3} \cdot(1-2 \lambda) \cdot\left(J^{-1}\right), \\
& g_{2}^{-}=\theta^{3} \cdot(1-2 \lambda) \cdot\left(J^{-2}-22 J^{-1}\right), \\
& g_{3}^{-}=\theta^{3} \cdot(1-2 \lambda) \cdot\left(J^{-3}-46 J^{-2}+252 J^{-1}\right) .
\end{aligned}
$$

Note that the polynomials $P_{n}^{+}$are the Faber polynomials associated to the function $1 / J$, viewed as a function on the unit disk (see \[4\]). In the next theorem we give closed form expressions for generating functions of $\left\{g_{n}^{ \pm}\right\}$.

**Theorem 3**. The generating functions for $\left\{g_{n}^{+}(z)\right\}_{n \geq 0}$ and $\left\{g_{n}^{-}(z)\right\}_{n \geq 1}$ are given by

$$
\begin{aligned}
& \sum_{n=0}^{\infty} g_{n}^{+}(z) e^{i \pi n \tau}=\frac{\theta(\tau)(1-2 \lambda(\tau)) \theta^{3}(z) J(z)}{J(z)-J(\tau)}=: K_{+}(\tau, z), \\
& \sum_{n=1}^{\infty} g_{n}^{-}(z) e^{i \pi n \tau}=\frac{\theta(\tau) J(\tau) \theta^{3}(z)(1-2 \lambda(z))}{J(z)-J(\tau)}=: K_{-}(\tau, z) .
\end{aligned}
$$

Here $K_{ \pm}(\tau, z)$ is a meromorphic function with poles at $\tau \in \Gamma_{\theta} z$, and the series on the left-hand side converges for all large enough $\operatorname{Im}(\tau)$.

> [!proof]- Proof
> The proof follows the same lines as the proof of Theorem 2 from \[5\]. We only prove the statement for $g_{n}^{+}$, since the case of $g_{n}^{-}$is almost identical. From the $q$-expansion of $J^{-1}$ and the fact that
>
> $$
> \frac{J(z)}{J(z)-J(\tau)}=\sum_{n \geq 0} J^{n}(\tau) J^{-n}(z),
> $$
>
> it is clear that the $g_{n}^{+}$defined by (19) are also of the form $\theta^{3}(z) P_{n}\left(J^{-1}(z)\right)$ for some monic polynomial $P_{n}$ of degree $n$. The only thing that we need to check is that they satisfy
>
> $$
> g_{n}^{+}(z)=q^{-n / 2}+O\left(q^{1 / 2}\right), z \rightarrow i \infty,
> $$
>
> or, equivalently, that $P_{n}=P_{n}^{+}$. By Cauchy’s theorem we know that
>
> $$
> g_{n}^{+}(z)=\frac{1}{2} \int_{\tau_{0}}^{\tau_{0}+2} K_{+}(\tau, z) q_{\tau}^{-n / 2} d \tau=\frac{1}{2 \pi i} \oint_{C} K_{+}(\tau, z) q_{\tau}^{-(n+1) / 2} d\left(q_{\tau}^{1 / 2}\right),
> $$
>
> where $\tau_{0} \in \mathfrak{H}$ has sufficiently large imaginary part and $C$ is a small enough loop around 0 in the $q_{\tau}^{1 / 2}$-plane. Using the identity
>
> $$
> q_{\tau}^{1 / 2} \frac{d J}{d\left(q_{\tau}^{1 / 2}\right)}(\tau)=\frac{J^{\prime}(\tau)}{\pi i}=\theta^{4}(\tau)(1-2 \lambda(\tau)) J(\tau)
> $$
>
> we get that
>
> $$
> K_{+}(\tau, z)=\frac{q_{\tau}^{1 / 2} \frac{d J}{d\left(q_{\tau}^{1 / 2}\right)}(\tau)}{J(z)-J(\tau)} \cdot \frac{\theta^{3}(z) J(z)}{\theta^{3}(\tau) J(\tau)},
> $$
>
> and thus changing the variable of integration we get
>
> $$
> g_{n}^{+}(z)=\frac{1}{2 \pi i} \oint_{\tilde{C}} \frac{\left(q_{\tau}^{1 / 2}(j)\right)^{-n}}{J(z)-j} \cdot \frac{\theta^{3}(z) J(z)}{\theta^{3}(\tau) j} d j .
> $$
>
> (We write $q_{\tau}^{1 / 2}(j)$ to emphasized dependence on $j$. )Now recall that $\theta^{3}(z) P_{n}^{+}\left(J^{-1}(z)\right)=$ $q^{-n / 2}+O\left(q^{1 / 2}\right)$, so that $\left(\theta^{3}(\tau) P_{n}^{+}\left(j^{-1}\right)-q_{\tau}^{-n / 2}(j)\right) / j$ is holomorphic in some small neigh-borhood of 0 in the $j$-plane. Therefore, for some small loop $\tilde{C}$ around zero, we have
>
> $$
> \begin{aligned}
> g_{n}^{+}(z)=\frac{1}{2 \pi i} \oint_{\tilde{C}} \frac{\left(q_{\tau}^{1 / 2}(j)\right)^{-n}}{J(z)-j} \cdot & \frac{\theta^{3}(z) J(z)}{\theta^{3}(\tau) j} d j=\frac{\theta^{3}(z)}{2 \pi i} \oint_{\tilde{C}} \frac{P_{n}^{+}\left(j^{-1}\right)}{j(J(z)-j)} J(z) d j \\
> & =-\frac{\theta^{3}(z)}{2 \pi i} \oint_{\tilde{C}} \frac{P_{n}^{+}\left(j^{-1}\right)}{\left(j^{-1}-J^{-1}(z)\right)} d j^{-1}=\theta^{3}(z) P_{n}^{+}\left(J^{-1}(z)\right) .
> \end{aligned}
> $$
>
> The last sign is changed since the contour for $j^{-1}$ in the last application of Cauchy’s formula has the opposite orientation. $\square$



**Remark**. From (20) it also follows that $K_{\varepsilon}(\tau, z)$ has a simple pole at $z=\tau$ with residue $\frac{1}{i \pi}$ for all $\tau \in \mathfrak{H}$. We also record here the following identities for $K_{\varepsilon}$ :

$$
\begin{aligned}
& K_{\varepsilon}(\tau,-1 / z)=\varepsilon(-i z)^{3 / 2} K_{\varepsilon}(\tau, z), \\
& K_{\varepsilon}(-1 / \tau, z)=-\varepsilon(-i \tau)^{1 / 2} K_{\varepsilon}(\tau, z) .
\end{aligned}
$$

Note that generating functions very similar to (19) have also been used in \[20\] in the computation of traces of singular moduli.

## 4. Interpolation basis for even functions

Let us define a function $b_{m}^{\varepsilon}: \mathbb{R} \rightarrow \mathbb{R}$ by the integral

$$
b_{m}^{\varepsilon}(x)=\frac{1}{2} \int_{-1}^{1} g_{m}^{\varepsilon}(z) e^{i \pi x^{2} z} d z,
$$

where the path of integration is chosen to lie in the upper half-plane and orthogonal to the real line at the endpoints 1 and -1. Since $g_{m}^{\varepsilon}$ has exponential decay at ±1, the above integral converges. Note that $b_{m}^{\varepsilon}$ is defined for $m \geq 0$ if $\varepsilon=+1$ and for $m \geq 1$ if $\varepsilon=-1$; for convenience let us also define $b_{0}^{-}(x)=0$.

Recall that Schwartz functions are $C^{\infty}$-smooth functions that, together with all of their derivatives, decay faster than any inverse power of $x$.

**Proposition 1**. The function $b_{m}^{\varepsilon}: \mathbb{R} \rightarrow \mathbb{R}$ is an even Schwartz function that satisfies

$$
\widehat{b_{m}^{\varepsilon}}(x)=\varepsilon b_{m}^{\varepsilon}(x)
$$

and

$$
b_{m}^{\varepsilon}(\sqrt{n})=\delta_{n, m}, \quad n \geq 1, m \geq 0,
$$

where $\delta_{n, m}$ is the Kronecker delta. In addition, we have $b_{0}^{+}(0)=1$.

> [!proof]- Proof
> Clearly, $b_{m}^{\varepsilon}$ is an even function, since $e_{z}(x)=e^{i \pi x^{2} z}$ is even. That it indeed takes real values for $x \in \mathbb{R}$ can be seen by taking the integral over the semicircle $z=e^{i t}$, $t \in(0, \pi)$, making a change of variables $z \mapsto-\bar{z}$, and noting that $\overline{g_{m}^{\varepsilon}(z)}=g_{m}^{\varepsilon}(-\bar{z})$. Let us prove that $b_{m}^{\varepsilon}$ belongs to the Schwartz class. We will only consider the case " $\varepsilon=+$ ", but the same argument will work also in the case " $\varepsilon=-$ ". Since $g_{n}^{+}(z)=\theta^{3}(z) P_{n}^{+}\left(J^{-1}(z)\right)$, it is enough to prove that for each $n \in \mathbb{N}$ the integral
>
> $$
> \beta_{n}(x)=\frac{1}{2} \int_{-1}^{1} \theta^{3}(z) J^{-n}(z) e^{i \pi x^{2} z} d z
> $$
>
> is a Schwartz function. On the circle arc from -1 to 1 the function $1 / J(z)$ takes real values between 0 and 64, and moreover
>
> $$
> J^{-1}( \pm 1+i / t) \leq C \exp (-2 \pi t), t \rightarrow \infty, \operatorname{Re}(t)>0 .
> $$
>
> By taking the $k$-th derivative of $\beta_{n}(x)$ with respect to $x$ under the integral we obtain
>
> $$
> \beta_{n}^{(k)}(x)=\frac{1}{2} \int_{-1}^{1} \theta^{3}(z) J^{-n}(z) Q_{k}(x, z) e^{i \pi x^{2} z} d z
> $$
>
> where $Q_{k}(x, z)$ are polynomials defined by
>
> $$
> \frac{\partial^{k}}{\partial x^{k}} e^{i \pi x^{2} z}=Q_{k}(x, z) e^{i \pi x^{2} z} .
> $$
>
> Clearly, there exists a constant $C_{k}$ such that
>
> $$
> \left|Q_{k}(x, z)\right| \leq C_{k}\left(1+|x|^{2}\right)^{k}\left(1+|z|^{2}\right)^{k},
> $$
>
> thus we get
>
> $$
> \left|\beta_{n}^{(k)}(x)\right| \leq \pi 2^{k+3} C_{k}\left(1+|x|^{2}\right)^{k} \int_{0}^{1 / 2} J^{-n}\left(e^{i \pi t}\right) e^{-\pi x^{2} \sin (\pi t)} d t
> $$
>
> Here we used a rather crude estimate $\left|\theta\left(e^{i \pi t}\right)\right|<2$ for $t \in(0,1 / 2)$. When $|x|$ is small, we estimate the above integral by $64^{n}$, for all other values of $x$ we estimate the integral by splitting it into two parts (where we take $\delta=(\sqrt{\pi} x)^{-1}$ ):
>
> $$
> \begin{aligned}
> \int_{0}^{1 / 2} J^{-n}\left(e^{i \pi t}\right) e^{-\pi x^{2} \sin (\pi t)} d t & =\int_{0}^{\delta} J^{-n}\left(e^{i \pi t}\right) e^{-\pi x^{2} \sin (\pi t)} d t+\int_{\delta}^{1 / 2} J^{-n}\left(e^{i \pi t}\right) e^{-\pi x^{2} \sin (\pi t)} d t \\
> & \leq C \delta e^{-2 / \delta}+64^{n} e^{-2 \pi \delta x^{2}}=e^{-2 \sqrt{\pi} x}\left(64^{n}+C /(x \sqrt{\pi})\right),
> \end{aligned}
> $$
>
> from which it follows that $\beta_{n}$ is a Schwartz function. To check that $\widehat{b_{m}^{\varepsilon}}=\varepsilon b_{m}^{\varepsilon}$ we will use the fact that $\widehat{e_{z}}=(-i z)^{-1 / 2} e_{-1 / z}$ and the transformation property (16):
>
> $$
> \begin{aligned}
> \widehat{b_{m}^{\varepsilon}}(x) & =\frac{1}{2} \int_{-1}^{1} g_{m}^{\varepsilon}(z)(-i z)^{-1 / 2} e^{i \pi x^{2}(-1 / z)} d z \\
> & =\frac{1}{2} \int_{-1}^{1}-g_{m}^{\varepsilon}(z)(-i z)^{3 / 2} e^{i \pi x^{2}(-1 / z)} d(-1 / z) \\
> & =\frac{1}{2} \int_{1}^{-1} \varepsilon g_{m}^{\varepsilon}(-1 / z) e^{i \pi x^{2}(-1 / z)} d(-1 / z)=\varepsilon b_{m}^{\varepsilon}(x)
> \end{aligned}
> $$
>
> In the above computations we always choose the branch of $(-i z)^{k / 2}$ that takes positive values for $z$ on the imaginary semiaxis. Finally, note that
>
> $$
> b_{m}^{\varepsilon}(\sqrt{n})=\frac{1}{2} \int_{-1}^{1} g_{m}^{\varepsilon}(z) e^{i \pi n z} d z
> $$
>
> is simply the coefficient of $q^{-n / 2}$ in the $q$-expansion of $g_{m}^{\varepsilon}$, so that (17) immediately implies $b_{m}^{\varepsilon}(\sqrt{n})=\delta_{n, m}$ and $b_{0}^{+}(0)=1$. $\square$



**Remark**. Note that (17) also implies that $b_{m}^{+}(0)=\delta_{m, 0}$, and using the explicit formula (19) for the kernel $K_{-}$, we also get

$$
b_{m}^{-}(0)= \begin{cases}-2, & m \geq 1 \text { is a square }, \\ 0, & \text { otherwise } .\end{cases}
$$

Alternatively, this last equation follows from the Poisson summation formula

$$
\sum_{n \in \mathbb{Z}} b_{m}^{-}(n)=\sum_{n \in \mathbb{Z}} \widehat{b_{m}^{-}}(n)=-\sum_{n \in \mathbb{Z}} b_{m}^{-}(n) .
$$

To establish other properties of the sequences $\left\{b_{m}^{\varepsilon}(x)\right\}_{m}$ we will need to work with generating functions. Let $\mathcal{D}$ be the standard fundamental domain for the group $\Gamma_{\theta}$ (as defined in (5)). For a fixed $x$ define a function $F_{\varepsilon}(\tau, x)$ on the set

$$
\{\tau \in \mathfrak{H}: \forall k \in \mathbb{Z},|\tau-2 k|>1\} \supset \mathcal{D}+2 \mathbb{Z}
$$

by

$$
F_{\varepsilon}(\tau, x)=\frac{1}{2} \int_{-1}^{1} K_{\varepsilon}(\tau, z) e^{i \pi x^{2} z} d z,
$$

where the contour is the semicircle in the upper half-plane that passes through -1 and 1. Note that for $\operatorname{Im}(\tau)>1$ we have

$$
F_{\varepsilon}(\tau, x)=\sum_{n=0}^{\infty} b_{n}^{\varepsilon}(x) e^{i \pi n \tau},
$$

and the series converges absolutely. Our next task is to show that $F_{\varepsilon}$ can be analytically continued to $\mathfrak{H}$ (and hence (25) also holds for all $\tau \in \mathfrak{H}$ ).

**Proposition 2**. For any $\varepsilon \in\{+,-\}$ and $x \in \mathbb{R}$ the function $F_{\varepsilon}(\tau, x)$ admits an analytic continuation to $\mathfrak{H}$. Moreover, the analytic continuation satisfies the functional equations

$$
\begin{aligned}
F_{\varepsilon}(\tau, x)-F_{\varepsilon}(\tau+2, x) & =0, \\
F_{\varepsilon}(\tau, x)+\varepsilon(-i \tau)^{-1 / 2} F_{\varepsilon}\left(-\frac{1}{\tau}, x\right) & =e^{i \pi \tau x^{2}}+\varepsilon(-i \tau)^{-1 / 2} e^{i \pi(-1 / \tau) x^{2}} .
\end{aligned}
$$

> [!proof]- Proof
> To prove the theorem, it is enough to show that there exists an analytic continuation to some open set $\Omega$ containing the relative closure of $\mathcal{D}$, on which (26) holds. Indeed, we can then choose a smaller $\Omega$ in such a way that $\Omega \cap \gamma^{-1}(\Omega) \neq \varnothing$ if and only if $\gamma \in\left\{T^{2}, T^{-2}, S, I\right\}$. Since $\cup_{g \in \Gamma_{\theta}} g \Omega=\mathfrak{H}$, we can construct a continuation inductively by repeatedly using (26) to pass to the neighboring sets $g \Omega$ that have not been covered yet. Since $\Gamma_{\theta}$ is generated by $S$ and $T^{2}$, and the only relation is $S^{2}=1$, this process indeed gives a single-valued analytic continuation (the main reason is that there are no cycles of neighboring domains; this is also clear from Figure 2).
>
> The first functional equation in (26) is clearly satisfied, since the integral that defines $F_{\varepsilon}$ automatically defines a 2-periodic function on the open set $\{\tau \in \mathfrak{H}: \forall k \in \mathbb{Z},|\tau-2 k|>1\}$ that contains the vertical $\operatorname{lines} \operatorname{Im}(\tau)= \pm 1$.
>
> Hence, we only need to deal with the second functional equation. We can get an analytic continuation of $F_{\varepsilon}$ to some neighborhood of $\{z \in \mathfrak{H}:|z|=1, z \neq i\}$ by changing the contour of integration in (24). First, we rewrite the integral as
>
> $$
> \begin{aligned}
> 2 F_{\varepsilon}(\tau, x) & =\int_{-1}^{i} K_{\varepsilon}(\tau, z) e^{i \pi x^{2} z} d z+\int_{i}^{1} K_{\varepsilon}(\tau, z) e^{i \pi x^{2} z} d z \\
> & =\int_{-1}^{i} K_{\varepsilon}(\tau, z) e^{i \pi x^{2} z} d z-\int_{-1}^{i} K_{\varepsilon}(\tau,-1 / z) e^{i \pi x^{2}(-1 / z)} z^{-2} d z \\
> & =\int_{-1}^{i} K_{\varepsilon}(\tau, z)\left(e^{i \pi x^{2} z}+\varepsilon(-i z)^{-1 / 2} e^{i \pi x^{2}(-1 / z)}\right) d z,
> \end{aligned}
> $$
>
> where we have used the transformation property (21). Note, that if $\tau$ belongs to $\overline{\mathcal{D}} \cup \overline{S \mathcal{D}}$, then the only poles of $K_{\varepsilon}(\tau, z)$ (as a function of $z$ ) inside $\overline{\mathcal{D}} \cup \overline{S \mathcal{D}}$ are at $z=\tau$ and $z=-1 / \tau$. Let $\gamma_{1}$ be the circle arc from -1 to $i$, and let $\gamma_{2}$ be a simple smooth path from -1 to $i$ that lies inside $\overline{S \mathcal{D}}$ and strictly below $\gamma_{1}$. Denote by $\mathcal{F}$ the region enclosed between $\gamma_{1}$ and $\gamma_{2}$. We will now build a continuation of $F_{\varepsilon}$ to $\mathcal{F}$ and show that it satisfies the functional equation. We define a continuation by the contour integral
>
> $$
> \tilde{F}_{\varepsilon}(\tau, x)=\frac{1}{2} \int_{\gamma_{2}} K_{\varepsilon}(\tau, z)\left(e^{i \pi x^{2} z}+\varepsilon(-i z)^{-1 / 2} e^{i \pi x^{2}(-1 / z)}\right) d z .
> $$
>
> Clearly, $F_{\varepsilon}=\tilde{F}_{\varepsilon}$ for $\tau$ with big enough imaginary part, so $\tilde{F}$ indeed defines an analytic continuation to $\mathcal{F}$. For $\tau \in \mathcal{F}$ we compute
>
> $$
> \begin{aligned}
> \tilde{F}_{\varepsilon}(\tau, x)+\frac{\varepsilon}{\sqrt{-i \tau}} F_{\varepsilon}\left(-\frac{1}{\tau}, x\right) & =\tilde{F}_{\varepsilon}(\tau, x)-\frac{1}{2} \int_{\gamma_{1}} \frac{\varepsilon K_{\varepsilon}(-1 / \tau, z)}{-\sqrt{-i \tau}}\left(e^{i \pi x^{2} z}+\frac{\varepsilon e^{i \pi x^{2}(-1 / z)}}{\sqrt{-i z}}\right) d z \\
> & =\tilde{F}_{\varepsilon}(\tau, x)-\frac{1}{2} \int_{\gamma_{1}} K_{\varepsilon}(\tau, z)\left(e^{i \pi x^{2} z}+\varepsilon(-i z)^{-1 / 2} e^{i \pi x^{2}(-1 / z)}\right) d z \\
> & =\frac{1}{2} \int_{\partial \mathcal{F}} K_{\varepsilon}(\tau, z)\left(e^{i \pi x^{2} z}+\varepsilon(-i z)^{-1 / 2} e^{i \pi x^{2}(-1 / z)}\right) d z \\
> & =i \pi \sum_{w \in \mathcal{F}} \operatorname{Res}_{z=w}\left(K_{\varepsilon}(\tau, z)\left(e^{i \pi x^{2} z}+\varepsilon(-i z)^{-1 / 2} e^{i \pi x^{2}(-1 / z)}\right)\right) \\
> & =e^{i \pi x^{2} \tau}+\varepsilon(-i \tau)^{-1 / 2} e^{i \pi x^{2}(-1 / \tau)},
> \end{aligned}
> $$
>
> ![Figure 1](<https://cdn.mathpix.com/cropped/b2632a13-90be-45c6-bb6f-602645dd0407-12.jpg?height=646&width=899&top_left_y=244&top_left_x=583>)
>
> Figure 3. Fundamental domain for $\Gamma_{\theta}$ and the contour of integration.
>
> which is precisely the functional equation that we needed. Similar computation works for the arc from $i$ to 1 . The only thing that is left is to check that $F_{\varepsilon}$ has no singularity at $\tau=i$. For $\varepsilon=1$ this follows from the second functional equation, while for $\varepsilon=-1$ both $2 \lambda(z)-1$ and $e^{i \pi z r^{2}}+\varepsilon(-i z)^{-1 / 2} e^{i \pi(-1 / z) r^{2}}$ vanish at $z=i$, so that they cancel the double pole at $i$ coming from $J(i)-J(z)$, and hence the integral (27) converges at $\tau=i$. $\square$



As an immediate corollary, we obtain that formula (25) is valid for all $\tau \in \mathfrak{H}$. This already implies that for all $\delta>0$ we have $b_{n}^{\varepsilon}(x)=O\left((1+\delta)^{n}\right)$. In the next section we prove a much stronger estimate.

Note that the only properties of $K_{\varepsilon}$ that were used in the proof are the modularity in $\tau$ and in $z$, as well as the fact that the only poles are at $z \in \Gamma_{\theta} \tau$, and that the residue at $z=\tau$ is equal to $1 /(i \pi)$.

## 5. Growth estimate

The main result of this section is the following.

**Theorem 4**. For any $\varepsilon \in\{+,-\}$ the numbers $b_{n}^{\varepsilon}(x)$ satisfy

$$
\left|b_{n}^{\varepsilon}(x)\right|=O\left(n^{2}\right)
$$

uniformly in $x$. To prove this we will use the following general result that goes back to Hecke (see, for example, \[1, Lemma 2.2, (ii)\]).

**Lemma 1**. If a 2-periodic analytic function $f: \mathfrak{H} \rightarrow \mathbb{C}$ has a Fourier expansion $f(\tau)=$ $\sum_{n \geq 0} a_{n} e^{i \pi n \tau}$ and for some $\alpha>0$ it satisfies

$$
|f(\tau)| \leq C \operatorname{Im}(\tau)^{-\alpha} \text { for } \operatorname{Im}(\tau)<c,
$$

then for all sufficiently large $n$ we have

$$
\left|a_{n}\right| \leq C\left(\frac{e \pi}{\alpha}\right)^{\alpha} n^{\alpha} .
$$

To prove Theorem 4 we will apply this lemma to the generating function $F_{\varepsilon}(\tau, x)$. To simplify notation, we will write $F_{\varepsilon}(\tau)$ instead of $F_{\varepsilon}(\tau, x)$. The estimate of $\left|F_{\varepsilon}(\tau)\right|$ naturally splits into two parts: combinatorial (estimating $F_{\varepsilon}(\tau)-\left(F_{\varepsilon} \mid A\right)(\tau)$ using functional equations) and analytic (estimating $F_{\varepsilon}(\tau)$ using the defining contour integral).

To deal with the first part, we define functions $\phi_{A}(\tau)$ for $A \in \Gamma_{\theta}$ :

$$
\phi_{A}(\tau):=F_{\varepsilon}(\tau)-\left(\left.F_{\varepsilon}\right|_{1 / 2} ^{-\varepsilon} A\right)(\tau) .
$$

From the functional equations (26) for $F_{\varepsilon}$ we have

$$
\begin{aligned}
\phi_{T^{2}}(\tau) & =0 \\
\phi_{S}(\tau) & =e^{i \pi x^{2} \tau}+\varepsilon(-i \tau)^{-1 / 2} e^{i \pi x^{2}(-1 / \tau)} .
\end{aligned}
$$

Moreover, the functions $\phi_{A}$ satisfy the cocycle relation $\phi_{A B}=\phi_{B}+\phi_{A} \mid B$ (where we write $\mid$ for $\left|\left.\right|_{1 / 2} ^{-\varepsilon}\right)$. In other words, the collection $\left\{\phi_{A}\right\}_{A \in \Gamma_{\theta}}$ forms what is usually called a $\Gamma_{\theta}$-cocycle (see, for example, \[10\]).

First, we need the following elementary lemma.

**Lemma 2**. For any $\tau \in \mathfrak{H}$ with $|\tau| \geq 1$ and any sequence of non-zero integers $\left\{n_{j}\right\}_{j \geq 1}$ define a sequence of numbers $\tau_{j} \in \mathfrak{H}$ as follows:

$$
\begin{aligned}
\tau_{0} & =\tau, \\
\tau_{j} & =2 n_{j}-\frac{1}{\tau_{j-1}}, \quad j \geq 1 .
\end{aligned}
$$

Then the sequence $\left\{\operatorname{Im}\left(\tau_{j}\right)\right\}_{j \geq 0}$ is strictly decreasing and $\operatorname{Im}\left(\tau_{j}\right) \leq \frac{1}{2 j-1}$ for all $j \geq 1$.

> [!proof]- Proof
> First, observe that $\left|\tau_{j}\right|>1$ for all $j \geq 1$ (the proof is by induction). The inequality $\operatorname{Im}\left(\tau_{j}\right) \geq \operatorname{Im}\left(\tau_{j+1}\right)$ the follows from $\operatorname{Im}\left(\tau_{j+1}\right)=\operatorname{Im}\left(\tau_{j}\right) /\left|\tau_{j}\right|^{2}<\operatorname{Im}\left(\tau_{j}\right)$.
>
> For $a, b \in \mathbb{R}$ denote by $D(a, b)$ the half-disk with center $(a+b) / 2$ whose boundary semicircle passes through $a$ and $b$. Let $D$ be any such half-disk that does not intersect $D(-1,1)$ and set $D^{\prime}=S D$. Then a simple calculation shows that
>
> $$
> \operatorname{diam}\left(D^{\prime}\right) \leq \frac{\operatorname{diam}(D)}{1+\operatorname{diam}(D)} .
> $$
>
> Note that $\tau_{1} \in \bigcup_{n \neq 0} D(2 n-1,2 n+1)$, so $\tau_{1}$ lies in some half-disk of diameter 2. Denote this half-disk by $D_{1}$, and define $D_{j+1}=2 n_{j}+S D_{j}$. Then $\tau_{j} \in D_{j}$ and no $D_{j}$ intersects $D(-1,1)$. By repeatedly applying the above inequality we get that $D_{j}$ has diameter at most $2 /(2 j-1)$, thus $\operatorname{Im}\left(\tau_{j}\right) \leq 1 /(2 j-1)$. $\square$



The following lemma allows us to estimate values of certain cocycles.

**Lemma 3**. Let $\left\{\psi_{A}\right\}_{A \in \Gamma_{\theta}}$ be a cocycle (with respect to $|:=|_{k / 2}^{-\varepsilon}$ ) such that

$$
\begin{aligned}
\psi_{T^{2}} & =0 \\
\left|\psi_{S}(\tau)\right| & \leq|\tau|^{\alpha}+\operatorname{Im}(\tau)^{-\beta}
\end{aligned}
$$

for some $\alpha, \beta \geq 0$. Let $\tau^{\prime} \in \mathcal{D}, A \in \Gamma_{\theta}$, and $\tau=A \tau^{\prime} \in \mathfrak{H}$ and suppose that $\operatorname{Im}(\tau) \leq 1$. Then

$$
\left|\psi_{A}\left(\tau^{\prime}\right)\right| \leq|\tau|^{\alpha}+\operatorname{Im}(\tau)^{-\alpha-1}+2 \operatorname{Im}(\tau)^{-\beta-1} .
$$

> [!proof]- Proof
> Let us consider the case when
>
> $$
> A=S T^{2 n_{m}} S T^{2 n_{m-1}} S \ldots T^{2 n_{1}} S .
> $$
>
> By applying the cocycle relation repeatedly, we get that
>
> $$
> \psi_{A}=\psi_{S}+\psi_{S}\left|A_{1}+\psi_{S}\right| A_{2}+\cdots+\psi_{S} \mid A_{m},
> $$
>
> where we write $A_{j}=T^{2 n_{j}} S \ldots T^{2 n_{1}} S$. Hence
>
> $$
> \left|\psi_{A}\left(\tau^{\prime}\right)\right| \leq \sum_{j=0}^{m} \frac{\left|\psi_{S}\left(\tau_{j}\right)\right|}{\left|c_{j} \tau^{\prime}+d_{j}\right|^{k}},
> $$
>
> where $A_{j}=\left(\begin{array}{cc}a_{j} & b_{j} \\ c_{j} & d_{j}\end{array}\right)$ and $\tau_{j}$ are defined by
>
> $$
> \left\{\begin{array}{l}
> \tau_{0}=\tau^{\prime}, \\
> \tau_{j}=2 n_{j}-1 / \tau_{j-1} .
> \end{array}\right.
> $$
>
> Under these definitions $\tau_{j}=\frac{a_{j} \tau^{\prime}+b_{j}}{c_{j} \tau^{\prime}+d_{j}}$ and $\tau=-1 / \tau_{m}$. Multiplying both sides of the above inequality by $\operatorname{Im}\left(\tau^{\prime}\right)^{k / 2}$ we get
>
> $$
> \operatorname{Im}\left(\tau^{\prime}\right)^{k / 2}\left|\psi_{A}\left(\tau^{\prime}\right)\right| \leq \sum_{j=0}^{m} \operatorname{Im}\left(\tau_{j}\right)^{k / 2}\left|\psi_{S}\left(\tau_{j}\right)\right|
> $$
>
> Lemma 2 implies that $\operatorname{Im}(\tau)^{-1} \geq 2 m-1$ and $\operatorname{Im}\left(\tau_{j}\right) \geq \operatorname{Im}(\tau)$ for $j=0, \ldots, m$. We also have $\left|\tau_{j}\right| \leq \operatorname{Im}(\tau)^{-1}$ for $j=0, \ldots, m-1$, since $\operatorname{Im}(\tau) \leq \operatorname{Im}\left(\tau_{j+1}\right)=\operatorname{Im}\left(\tau_{j}\right) /\left|\tau_{j}\right|^{2} \leq\left|\tau_{j}\right|^{-1}$. Therefore
>
> $$
> \begin{aligned}
> & \operatorname{Im}\left(\tau^{\prime}\right)^{k / 2}\left|\psi_{A}\left(\tau^{\prime}\right)\right| \leq \sum_{j=0}^{m} \operatorname{Im}\left(\tau_{j}\right)^{k / 2}\left(\left|\tau_{j}\right|^{\alpha}+\operatorname{Im}\left(\tau_{j}\right)^{-\beta}\right) \leq \operatorname{Im}\left(\tau^{\prime}\right)^{k / 2} \sum_{j=0}^{m}\left(\left|\tau_{j}\right|^{\alpha}+\operatorname{Im}\left(\tau_{j}\right)^{-\beta}\right) \\
> & \leq \operatorname{Im}\left(\tau^{\prime}\right)^{k / 2}\left(|\tau|^{\alpha}+m \operatorname{Im}(\tau)^{-\alpha}+(m+1) \operatorname{Im}(\tau)^{-\beta}\right) \\
> & \leq \operatorname{Im}\left(\tau^{\prime}\right)^{k / 2}\left(|\tau|^{\alpha}+\operatorname{Im}(\tau)^{-\alpha-1}+2 \operatorname{Im}(\tau)^{-\beta-1}\right),
> \end{aligned}
> $$
>
> where in the last line we used $m+1 \leq 4 m-2 \leq \operatorname{Im}(\tau)^{-1}$. The proof in the other cases (i.e., when $A$ is of the form $T^{2 n_{k}} S T^{2 n_{k-1}} S \ldots T^{2 n_{1}} S$, $S T^{2 n_{k}} S T^{2 n_{k-1}} S \ldots T^{2 n_{1}}$, or $T^{2 n_{k}} S T^{2 n_{k-1}} S \ldots T^{2 n_{1}}$ ) can be completed using similar estimates. $\square$



Next, we deal with the analytic part of the estimate. For Theorem 1 the case $n=0$ of the lemma below will suffice, but we need the general form for the proof of Theorem 2.

**Lemma 4**. For each $n, k \geq 0$ there exists an absolute constant $C_{n, k}>0$ such that the inequality

$$
\left|x^{k} \frac{d^{n}}{d x^{n}} F_{\varepsilon}(\tau, x)\right| \leq C_{n, k}\left(1+\operatorname{Im}(\tau)^{-(n+k+1) / 2}\right)
$$

holds for all $\tau \in \mathcal{D}$.

> [!proof]- Proof
> Let $\tau$ be any point in $\mathcal{D}$. Since $F_{\varepsilon}(i t)$ is real for all $t>0$, from the Schwarz reflection principle we get that
>
> $$
> F_{\varepsilon}(-\bar{\tau})=\overline{F_{\varepsilon}(\tau)} .
> $$
>
> Using this symmetry we reduce the inequality to the case $\tau \in \mathcal{D}_{1}$, where $\mathcal{D}_{1}=\{\tau \in$ $\mathcal{D}: \operatorname{Re}(\tau) \in(-1,0)\}$. Observe that $\operatorname{Im}(J(\tau))<0$ for all $\tau \in \mathcal{D}_{1}$ and $\operatorname{Im}(J(\tau)) \geq 0$ for all $\tau \in \mathcal{D} \backslash \mathcal{D}_{1}$. Indeed, since $J$ is a Hauptmodul, the map $J: \mathcal{D} \rightarrow \mathbb{C}$ is injective. The identity (30) for $J$ implies that for $\tau \in \mathcal{D}$ the value $J(\tau)$ is real if and only if $\tau$ lies on the imaginary axis. It is easy to see from (14) that $\operatorname{Im}(J(\tau))<0$ for $\tau \in \mathcal{D}_{1}$ and $\operatorname{Im}(\tau) \gg 1$. Hence, this inequality also holds for all $\tau \in \mathcal{D}_{1}$.
>
> Define
>
> $$
> L=\{w \in \mathbb{C} \mid \operatorname{Re}(w)=J(i)=1 / 64, \operatorname{Im}(w)>0\},
> $$
>
> and let $\ell$ be the preimage of $L$ under the map $J: \mathcal{D} \rightarrow \mathbb{C}$ (see Figure 4). Then $\ell$ is a smooth path contained in $\mathcal{D} \backslash \mathcal{D}_{1}$ and goes from $i$ to 1 . We set $\gamma$ to be the path $S \ell \cup \ell$ that goes from -1 to 1. Note that $|z|$ and $|z|^{-1}$ are bounded on $\gamma$ and that $\gamma$ has finite length (this fact will follow from the computations below).
>
> As in the proof of Proposition 1 let $Q_{n}(x, z)$ be a polynomial defined by (23). We have
>
> $$
> x^{k} \frac{d^{n}}{d x^{n}} F_{\varepsilon}(\tau, x)=\frac{1}{2} \int_{-1}^{1} K_{\varepsilon}(\tau, z) x^{k} Q_{n}(x, z) e^{i \pi x^{2} z} d z .
> $$
>
> From (21) we find
>
> $$
> x^{k} \frac{d^{n}}{d x^{n}} F_{\varepsilon}(\tau, x)=\frac{1}{2} \int_{i}^{1} K_{\varepsilon}(\tau, z) x^{k}\left(Q_{n}(x, z) e^{i \pi x^{2} z}+\varepsilon(-i z)^{-1 / 2} Q_{n}(x,-1 / z) e^{i \pi x^{2}(-1 / z)}\right) d z .
> $$
>
> Without loss of generality, we may assume $x \geq 0$. Since $|z|$ is bounded for $z \in \gamma$, any monomial $z^{\alpha} x^{\beta}$ with $0 \leq \beta \leq n$ is majorized by $1+x^{n}$, and thus for all such $z$ we have $\left|x^{k} Q_{n}(x, z)\right| \ll_{n, k, \gamma} 1+x^{n+k}$. Then
>
> $$
> \begin{aligned}
> & \left|x^{k} \frac{d^{n}}{d x^{n}} F_{\varepsilon}(\tau, x)\right| \ll \int_{\ell}\left|K_{\varepsilon}(\tau, z) x^{k}\right|\left|Q_{n}(x, z) e^{i \pi x^{2} z}+\varepsilon(-i z)^{-1 / 2} Q_{n}(x,-1 / z) e^{i \pi x^{2}(-1 / z)}\right||d z| \\
> & \quad \ll \int_{\ell}\left|K_{\varepsilon}(\tau, z)\right|\left(1+x^{k+n}\right)\left(e^{-\pi x^{2} \operatorname{Im}(z)}+|z|^{-1 / 2} e^{-\pi x^{2} \operatorname{Im}(-1 / z)}\right)|d z| .
> \end{aligned}
> $$
>
> Next, we observe that
>
> $$
> \left(1+x^{k+n}\right) e^{-\pi x^{2} \operatorname{Im}(z)} \ll_{k+n} 1+\operatorname{Im}(z)^{\frac{-k-n}{2}} .
> $$
>
> Note, that $1 \leq|z| \ll 1$ for $z \in \ell$. Hence, we get
>
> $$
> \begin{aligned}
> \left|x^{k} \frac{d^{n}}{d x^{n}} F_{\varepsilon}(\tau, x)\right| & \ll \int_{\ell}\left|K_{\varepsilon}(\tau, z)\right|\left(1+\operatorname{Im}(z)^{\frac{-k-n}{2}}+|z|^{-1 / 2} \operatorname{Im}\left(\frac{-1}{z}\right)^{\frac{-k-n}{2}}\right)|d z| \\
> & =\int_{\ell}\left|K_{\varepsilon}(\tau, z)\right|\left(1+\operatorname{Im}(z)^{\frac{-k-n}{2}}+|z|^{k+n-1 / 2} \operatorname{Im}(z)^{\frac{-k-n}{2}}\right)|d z| \\
> & \ll \int_{\ell}\left|K_{\varepsilon}(\tau, z)\right|\left(1+\operatorname{Im}(z)^{\frac{-k-n}{2}}\right)|d z| .
> \end{aligned}
> $$
>
> Without loss of generality, we may also assume that $|\tau-i| \geq 1 / 10$, since we can recover the inequality of the Lemma in the region $|\tau-i|<1 / 10$ by applying the maximum modulus principle together with the functional equation for $F_{\varepsilon}$.
>
> For $\tau$ with $\operatorname{Im}(\tau) \geq 1 / 2$ and $|\tau-i|>1 / 10$ we can estimate $\left|K_{\varepsilon}(\tau, z)\right| \ll|\theta(z)|^{3}$ with a constant independent of $\tau$. Since $\left|\theta^{3}(z)\right|$ behaves like $\operatorname{Im}(z)^{-2} e^{-\pi / \operatorname{Im}(z)}$ as $z$ approaches 1, by splitting the integral into $\{z: \operatorname{Im}(z) \geq 1 / x\}$ and $\{z: \operatorname{Im}(z)<1 / x\}$ we obtain
>
> $$
> \left|F_{\varepsilon}(\tau, x)\right| \ll\left(1+x^{2}\right) e^{-c \pi x},
> $$
>
> which clearly implies the needed inequality. Now let $\operatorname{Im}(\tau)<1 / 2$. To bound $\left|K_{\varepsilon}(\tau, z)\right|$ we use the following estimates
>
> $$
> \begin{aligned}
> |\theta(z)| & \ll|J(z)|^{-1 / 8} \operatorname{Im}(z)^{-1 / 2}, \\
> |1-2 \lambda(z)| & \ll|J(z)|^{1 / 2},
> \end{aligned}
> $$
>
> which hold for all $z \in \mathcal{D}$ near the cusp 1 (such $z$ correspond to large values of $|J(z)|$ ). The first inequality follows from the fact that $\theta^{8}(z) J(z)$ is a holomorphic modular form of weight 4 for $\Gamma_{\theta}$ (the term $\operatorname{Im}(z)^{-1 / 2}$ comes from the modular transformation). To prove the second inequality, simply note that $(1-2 \lambda(z))^{2}=1-64 J(z)$. Thus, we get
>
> $$
> \begin{aligned}
> & \left|K_{+}(\tau, z)\right| \ll \operatorname{Im}(\tau)^{-1 / 2} \frac{|J(\tau)|^{3 / 8}|J(z)|^{5 / 8} \operatorname{Im}(z)^{-3 / 2}}{|J(z)-J(\tau)|}, \\
> & \left|K_{-}(\tau, z)\right| \ll \operatorname{Im}(\tau)^{-1 / 2} \frac{|J(\tau)|^{7 / 8}|J(z)|^{1 / 8} \operatorname{Im}(z)^{-3 / 2}}{|J(z)-J(\tau)|} .
> \end{aligned}
> $$
>
> ![Figure 1](<https://cdn.mathpix.com/cropped/b2632a13-90be-45c6-bb6f-602645dd0407-16.jpg?height=647&width=902&top_left_y=244&top_left_x=583>)
>
> Figure 4. Deforming the contour of integration.
>
> From now on, we make all estimates for $z \in \ell$ with $\operatorname{Im}(z)<1 / 2$, and we define $t>0$ in such a way that $J(z)=1 / 64+i t$. For such $z$ we can use the following simple geometric estimate (recall that $\operatorname{Im}(J(\tau))<0$ )
>
> $$
> |J(\tau)-J(z)| \gg \sqrt{|J(\tau)|^{2}+|J(z)|^{2}} .
> $$
>
> Let $w: \mathbb{C} \backslash\left[0, \frac{1}{64}\right) \rightarrow \mathcal{D}$ be the inverse of $J$ on $\mathcal{D}$, so that $z=w(1 / 64+i t)$. We have $J^{\prime}(\tau)=i \pi f(\tau) J(\tau)$, where $f(\tau)=\theta^{4}(\tau)(1-2 \lambda(\tau))$ is a holomorphic modular form of weight 2 . Since $f$ does not vanish at the cusp 1 , we have that $|f(z)| \gg \operatorname{Im}(z)^{-2}$, and thus
>
> $$
> |d z|=\left|w^{\prime}(1 / 64+i t)\right||d t|=\frac{|d t|}{\left|J^{\prime}\left(w\left(\frac{1}{64}+i t\right)\right)\right|} \ll \frac{|d t|}{|J(z)| \cdot \operatorname{Im}(z)^{-2}} .
> $$
>
> Note that this last estimate readily implies that $\ell$ has finite length. From inequality (32) it follows that it is enough to find a bound for
>
> $$
> \int_{\ell}\left|K_{\varepsilon}(\tau, z)\right| \operatorname{Im}(z)^{-m}|d z| \quad \text { for } m \geq 0 .
> $$
>
> From inequalities (33), (34), (35) we deduce
>
> $$
> \int_{\ell}\left|K_{+}(\tau, z)\right| \operatorname{Im}(z)^{-m}|d z| \ll \int_{0}^{\infty} \frac{|J(\tau)|^{3 / 8} t^{-3 / 8} \operatorname{Im}(z)^{1 / 2-m}}{\operatorname{Im}(\tau)^{1 / 2} \sqrt{t^{2}+|J(\tau)|^{2}}} d t .
> $$
>
> We will also need the estimate $|J(z)| \gg e^{\pi / \operatorname{Im}(z)}$ for $\operatorname{Im}(z)$ small enough. Indeed, this inequality follows from the $q$-expansion (15) of $J(z)$ at the cusp 1. This implies that $\operatorname{Im}(z)^{-m} \ll_{m} \log ^{m}(1+|J(z)|)$. Thus, we have
>
> $$
> \begin{aligned}
> \int_{\ell}\left|K_{+}(\tau, z)\right| \operatorname{Im}(z)^{-m}|d z| & \ll \operatorname{Im}(\tau)^{-1 / 2} \int_{0}^{\infty} \frac{|J(\tau)|^{3 / 8} t^{-3 / 8} \log ^{m}(1+t) d t}{\sqrt{|J(\tau)|^{2}+t^{2}}} \\
> & =\operatorname{Im}(\tau)^{-1 / 2} \int_{0}^{\infty} \frac{t^{-3 / 8} \log ^{m}(1+t|J(\tau)|) d t}{\sqrt{1+t^{2}}}
> \end{aligned}
> $$
>
> By using an obvious inequality $\log (1+a b) \leq \log (1+a)+\log (1+b)$, we estimate the last integral by
>
> $$
> \operatorname{Im}(\tau)^{-1 / 2} \sum_{j=0}^{m}\binom{m}{j} \log ^{j}(1+|J(\tau)|) \int_{0}^{\infty} \frac{t^{-3 / 8} \log ^{m-j}(1+t) d t}{\sqrt{1+t^{2}}} \ll \sum_{j=0}^{m} c_{j, m} \operatorname{Im}(\tau)^{-j-1 / 2},
> $$
>
> where $c_{j, m}=\binom{m}{j} \int_{0}^{\infty}\left(1+t^{2}\right)^{-1 / 2} t^{-3 / 8} \log ^{m-j}(1+t) d t$ are finite constants, and we have used the inequality $\log (1+|J(\tau)|) \ll \operatorname{Im}(\tau)^{-1}$ that follows from (15).
>
> The estimates in the case " $\varepsilon=-$ " are completely analogous, except that we need to change the exponent 3/8 to 7/8. $\square$



We are now ready to prove Theorem 4.

> [!proof]- Proof of Theorem 4
> Let $\tau \in \mathfrak{H}$ be an arbitrary point in the upper half-plane with $\operatorname{Im}(\tau) \leq 1$ that does not lie on the boundary of the fundamental domain $\mathcal{D}$ or any of its translates by elements of $\Gamma_{\theta}$. Let $\tau=\frac{a \tau^{\prime}+b}{c \tau^{\prime}+d}$, where $\tau^{\prime} \in \mathcal{D}$ and $A=\left(\begin{array}{cc}a & b \\ c & d\end{array}\right) \in \Gamma_{\theta}$. By (28) we have
>
> $$
> \chi_{\varepsilon}(A) j_{\theta}\left(\tau^{\prime}, A\right) F_{\varepsilon}\left(\frac{a \tau^{\prime}+b}{c \tau^{\prime}+d}\right)=F_{\varepsilon}\left(\tau^{\prime}\right)-\phi_{A}\left(\tau^{\prime}\right) .
> $$
>
> Combining the results of Lemma 4 and Lemma 3 (which we apply to $\psi_{A}=\phi_{A}$ with $\alpha=0$ and $\beta=1 / 2$ ) we obtain
>
> $$
> \begin{aligned}
> & \left|F_{\varepsilon}(\tau)\right| \leq \frac{\operatorname{Im}\left(\tau^{\prime}\right)^{1 / 4}}{\operatorname{Im}(\tau)^{1 / 4}}\left|F_{\varepsilon}\left(\tau^{\prime}\right)\right|+\frac{\operatorname{Im}\left(\tau^{\prime}\right)^{1 / 4}}{\operatorname{Im}(\tau)^{1 / 4}}\left|\phi_{A}\left(\tau^{\prime}\right)\right| \\
> & \quad \leq C_{0} \frac{\operatorname{Im}\left(\tau^{\prime}\right)^{1 / 4}+\operatorname{Im}\left(\tau^{\prime}\right)^{-1 / 4}}{\operatorname{Im}(\tau)^{1 / 4}}+\operatorname{Im}\left(\tau^{\prime}\right)^{1 / 4}\left(1+\operatorname{Im}(\tau)^{-5 / 4}+2 \operatorname{Im}(\tau)^{-7 / 4}\right)
> \end{aligned}
> $$
>
> (Here $C_{0}$ is the constant from Lemma 4.) If $c=0$, then $\operatorname{Im}\left(\tau^{\prime}\right)=\operatorname{Im}(\tau)$ and thus
>
> $$
> \left|F_{\varepsilon}(\tau)\right| \leq C_{0}\left(1+\operatorname{Im}(\tau)^{-1 / 2}\right)+\operatorname{Im}(\tau)^{1 / 4}+\operatorname{Im}(\tau)^{-1}+2 \operatorname{Im}(\tau)^{-3 / 2} .
> $$
>
> If, on the other hand, $c \neq 0$, then we have $\operatorname{Im}(\tau)<\operatorname{Im}\left(\tau^{\prime}\right)$ and
>
> $$
> \operatorname{Im}(\tau) \operatorname{Im}\left(\tau^{\prime}\right)=\frac{\operatorname{Im}\left(\tau^{\prime}\right)^{2}}{\left|c \tau^{\prime}+d\right|^{2}} \leq 1,
> $$
>
> and we get the estimate
>
> $$
> \left|F_{\varepsilon}(\tau)\right| \leq 2 C_{0} \operatorname{Im}(\tau)^{-1 / 2}+\operatorname{Im}(\tau)^{-1 / 4}+\operatorname{Im}(\tau)^{-3 / 2}+2 \operatorname{Im}(\tau)^{-2} .
> $$
>
> Therefore, an application of Lemma 1 gives
>
> $$
> \left|b_{n}^{\varepsilon}(x)\right| \ll n^{2} .
> $$
>
> $\square$



The exponent "2" in Theorem 4 is not optimal, but for the proof of Theorem 1 any polynomial bound would suffice.

## 6. Proof of the main results

Now that we know that $b_{n}^{\varepsilon}(x)$ have polynomial growth in $n$, the proof of Theorem 1 and Theorem 2 is not hard.

Recall the definition of Schwartz functions:

$$
\mathcal{S}=\left\{f \in C^{\infty}(\mathbb{R}):\|f\|_{\alpha, \beta}<\infty \forall \alpha, \beta \geq 0\right\},
$$

where the seminorms $\|\cdot\|_{\alpha, \beta}$ are defined by

$$
\|f\|_{\alpha, \beta}=\sup _{x \in \mathbb{R}}\left|x^{\alpha} f^{(\beta)}(x)\right| .
$$

Convergence in $\mathcal{S}$ is defined in terms of this family of seminorms, i.e., $f_{n} \rightarrow f$ if and only if $\left\|f_{n}-f\right\|_{\alpha, \beta} \rightarrow 0$ for all $\alpha, \beta \geq 0$.

> [!proof]- Proof of Theorem 1
> Let $\mathcal{S}_{\text {even }}$ be the space of even Schwartz functions. Let us define
>
> $$
> a_{n}(x):=\frac{b_{n}^{+}(x)+b_{n}^{-}(x)}{2} .
> $$
>
> Lemma 1 implies that
>
> $$
> \widehat{a}_{n}(x)=\frac{b_{n}^{+}(x)-b_{n}^{-}(x)}{2} .
> $$
>
> Our aim is to show that (2) holds for all $f \in \mathcal{S}_{\text {even }}$. Theorem 4 implies that the series
>
> $$
> \sum_{n=0}^{\infty} a_{n}(x) f(\sqrt{n})+\sum_{n=0}^{\infty} \widehat{a}_{n}(x) \widehat{f}(\sqrt{n})
> $$
>
> converges absolutely. Moreover, it follows from the definition of $b_{n}^{\varepsilon}$ and the functional equations (26) that for any $\tau \in \mathfrak{H}$ we have
>
> $$
> e_{\tau}(x)=\sum_{n=0}^{\infty} a_{n}(x) e_{\tau}(\sqrt{n})+\sum_{n=0}^{\infty} \widehat{a}_{n}(x) \widehat{e}_{\tau}(\sqrt{n}),
> $$
>
> where $e_{\tau}(x)=e^{i \pi \tau x^{2}}$. For $x \geq 0$ consider the linear functional $\phi_{x}$ on $\mathcal{S}_{\text {even }}$ given by
>
> $$
> \phi_{x}(f):=f(x)-\sum_{n=0}^{\infty} a_{n}(x) f(\sqrt{n})-\sum_{n=0}^{\infty} \widehat{a}_{n}(x) \widehat{f}(\sqrt{n}) .
> $$
>
> It follows from Theorem 4 that $\phi_{x}$ is a tempered distribution, i.e., it is continuous with respect to convergence in $\mathcal{S}_{\text {even }}$. From equation (36) we see that $\phi_{x}$ vanishes on the subspace spanned by $\left\{e_{\tau}\right\}_{\tau \in \mathfrak{H}}$. Our goal is to show that $\phi_{x}$ vanishes on the whole $\mathcal{S}_{\text {even }}$.
>
> Let $\mathcal{C}$ be the space of compactly supported even $C^{\infty}$ functions on $\mathbb{R}$. Recall, that $\mathcal{C}$ dense in $\mathcal{S}_{\text {even }}$ (see \[18, pp. 74-75\]). Therefore, it suffices to show (2) for $f \in \mathcal{C}$. Let $f$ be a function in $\mathcal{C}$. We may assume that
>
> $$
> f(x)=F\left(x^{2}\right) e^{-\pi x^{2}}
> $$
>
> where $F$ is a $C^{\infty}$ function with compact support on $\mathbb{R}$. Consider the one-dimensional Fourier transform of $F$
>
> $$
> \widehat{F}(s):=\int_{-\infty}^{\infty} F(t) e^{-2 \pi i s t} d t
> $$
>
> Note, that $\widehat{F}$ is a Schwartz function. By the Fourier inversion formula we have
>
> $$
> f(x)=F\left(x^{2}\right) e^{-\pi x^{2}}=\int_{-\infty}^{\infty} \widehat{F}(s) e^{2 \pi i s x^{2}-\pi x^{2}} d s=\int_{-\infty}^{\infty} \widehat{F}(s) e_{i+2 s}(x) d s
> $$
>
> Define
>
> $$
> h_{T}:=\int_{-T}^{T} \widehat{F}(s) e_{i+2 s}(x) d s
> $$
>
> It is easy to see that for all seminorms $\|\cdot\|_{\alpha, \beta}$
>
> $$
> \left\|f-h_{T}\right\|_{\alpha, \beta} \rightarrow 0 \quad \text { as } T \rightarrow \infty .
> $$
>
> Therefore, for all $x \geq 0$
>
> $$
> \phi_{x}\left(f-h_{T}\right) \rightarrow 0 \quad \text { as } T \rightarrow \infty .
> $$
>
> On the other hand, we have
>
> $$
> \phi_{x}\left(h_{T}\right)=\int_{-T}^{T} \widehat{F}(s) \phi_{x}\left(e_{i+2 s}\right) d s=0
> $$
>
> This finishes the proof of Theorem 1. $\square$



We are also ready to prove Theorem 2.

> [!proof]- Proof of Theorem 2
> First, we observe that the image of $\Psi$ is contained in the kernel of $L$. Indeed, the Poisson summation formula implies
>
> $$
> \sum_{n \in \mathbb{Z}} f(n)=\sum_{n \in \mathbb{Z}} \widehat{f}(n)
> $$
>
> for all $f \in \mathcal{S}$ as well as $f \in \mathcal{S}_{\text {even }}$. This identity is equivalent to $L \circ \Psi(f)=0$. Next, we construct the function $\Phi: \operatorname{ker} L \rightarrow \mathcal{S}_{\text {even }}$ such that $\Psi \circ \Phi=\mathbb{I}_{\operatorname{ker} L}$. To this end we consider the map
>
> $$
> \Phi: \operatorname{ker} L \rightarrow \mathcal{S}_{\text {even }}, \quad\left(\left(x_{n}\right),\left(y_{n}\right)\right) \mapsto \sum_{n} x_{n} a_{n}(x)+y_{n} \widehat{a}_{n}(x) .
> $$
>
> We need to show that $\Phi$ is well-defined. Since $\mathcal{S}$ is complete with respect to the family of norms $\|\cdot\|_{\alpha, \beta}$ it is enough to prove that for any fixed $\alpha, \beta \geq 0$ the sequences $\left(\left\|a_{n}\right\|_{\alpha, \beta}\right)_{n}$ and $\left(\left\|\widehat{a_{n}}\right\|_{\alpha, \beta}\right)_{n}$ have at most polynomial growth in $n$. Equivalently, it is enough to prove that the sequences $\left(\left\|b_{n}^{\varepsilon}\right\|_{\alpha, \beta}\right)_{n}$ have polynomial growth.
>
> As before, let $Q_{k}(x, z)$ be the polynomial defined by (23). Let $U(\tau, x)$ be the generating function
>
> $$
> U(\tau, x)=x^{\alpha} \frac{d^{\beta}}{d x^{\beta}} F_{\varepsilon}(\tau, x)=x^{\alpha} \sum_{n=0}^{\infty} \frac{d^{\beta}}{d x^{\beta}} b_{n}^{\varepsilon}(x) e^{i \pi n \tau} .
> $$
>
> Then, following the proof of Proposition 2, we see that the generating function $U$ satisfies the functional equation
>
> $$
> U(\tau)-\left(\left.U\right|_{1 / 2} ^{-\varepsilon} A\right)(\tau)=\phi_{A}(\tau),
> $$
>
> where $\phi_{A}$ is the cocycle defined by
>
> $$
> \begin{aligned}
> \phi_{T^{2}}(\tau) & =0 \\
> \phi_{S}(\tau) & =x^{\alpha} Q_{\beta}(x, \tau) e^{i \pi x^{2} \tau}+\varepsilon(-i \tau)^{-1 / 2} x^{\alpha} Q_{\beta}(x,-1 / \tau) e^{i \pi x^{2}(-1 / \tau)} .
> \end{aligned}
> $$
>
> Using the estimates
>
> $$
> \left|x^{k} \tau^{l} e^{i \pi x^{2} \tau}\right| \ll|\tau|^{l} \operatorname{Im}(\tau)^{-k / 2}<\operatorname{Im}(\tau)^{-k}+|\tau|^{2 l}
> $$
>
> and
>
> $$
> \left|x^{k} \tau^{-l} e^{i \pi x^{2}(-1 / \tau)}\right| \ll|\tau|^{k-l} \operatorname{Im}(\tau)^{-k / 2}<\operatorname{Im}(\tau)^{-k}+|\tau|^{2 k-2 l},
> $$
>
> and in case $k<l$ the replacing $|\tau|^{2 k-2 l}$ by $\operatorname{Im}(\tau)^{2 k-2 l}$, we see that Lemma 3 can be applied to $\left\{\phi_{A}\right\}_{A \in \Gamma_{\theta}}$ (for some choice of $\alpha$ and $\beta$ in Lemma 3). Lemma 4 implies that for $\tau \in \mathcal{D}$ we have
>
> $$
> U(\tau, x) \ll 1+\operatorname{Im}(\tau)^{-(\alpha+\beta+1) / 2} .
> $$
>
> Arguing the same way as in the proof of Theorem 4 we obtain that for some $C>0$ and all $\tau \in \mathfrak{H}$ with $\operatorname{Im}(\tau)<1$ we have $|U(\tau, x)| \ll \operatorname{Im}(\tau)^{-C}$, which implies that $\left\|b_{n}^{\varepsilon}\right\|_{\alpha, \beta} \ll n^{C}$. Therefore, the map $\Phi$ is well-defined.
>
> Now Theorem 1 implies that $\Phi \circ \Psi=\mathbb{I}_{\mathcal{S}_{\text {even }}}$ and Proposition 1 implies that $\Psi \circ \Phi=\mathbb{I}_{\text {ker } L}$. This finishes the proof. $\square$



## 7. Interpolation basis for odd functions

The case of odd Schwartz functions is very similar to the even case. The proofs are easy enough to adapt to this case, so we will just give the general outline. The role of the Gaussian $e_{\tau}(x)=e^{i \pi \tau x^{2}}$ is played by the Schwartz function

$$
o_{\tau}(x)=x e^{i \pi \tau x^{2}},
$$

that satisfies

$$
\widehat{o_{\tau}}(\xi)=-i(-i \tau)^{-3 / 2} o_{-1 / \tau}(\xi) .
$$

To construct the interpolation basis for odd Schwartz functions we use the same idea as before: to get an eigenfunction we integrate $o_{\tau}$ over $\tau$ with some "modular weight". More precisely, let $h_{n}^{\varepsilon}: \mathfrak{H} \rightarrow \mathbb{C}$ be holomorphic functions with the following properties:

$$
\begin{aligned}
h_{n}^{\varepsilon}(z+2) & =h_{n}^{\varepsilon}(z), \\
(-i z)^{-1 / 2} h_{n}^{\varepsilon}(-1 / z) & =\varepsilon h_{n}^{\varepsilon}(z), \\
h_{n}^{+}(z) & =q^{-n / 2}+O\left(q^{1 / 2}\right), z \rightarrow i \infty, \\
h_{n}^{-}(z) & =q^{-n / 2}+O(1), z \rightarrow i \infty, \\
h_{n}^{\varepsilon}(1+i / t) & \rightarrow 0, t \rightarrow \infty .
\end{aligned}
$$

Once again, we may assume that they are of the form

$$
\begin{aligned}
& h_{n}^{+}(z)=\theta(z) Q_{n}^{+}\left(J^{-1}(z)\right) \\
& h_{n}^{-}(z)=\theta(z)(1-2 \lambda(z)) Q_{n}^{-}\left(J^{-1}(z)\right),
\end{aligned}
$$

where $Q_{n}^{ \pm} \in \mathbb{Q}[x]$ are monic of degree $n$ and $Q_{n}^{-}$has no constant term. The first few of these functions are

$$
\begin{aligned}
& h_{0}^{+}=\theta, \\
& h_{1}^{+}=\theta \cdot\left(J^{-1}-26\right), \\
& h_{2}^{+}=\theta \cdot\left(J^{-2}-50 J^{-1}+76\right),
\end{aligned}
$$

$$
\begin{aligned}
& h_{1}^{-}=\theta \cdot(1-2 \lambda) \cdot\left(J^{-1}\right), \\
& h_{2}^{-}=\theta \cdot(1-2 \lambda) \cdot\left(J^{-2}-18 J^{-1}\right), \\
& h_{3}^{-}=\theta \cdot(1-2 \lambda) \cdot\left(J^{-3}-42 J^{-2}+168 J^{-1}\right) .
\end{aligned}
$$

By the same arguments as in the even case, we establish generating functions for $h_{n}^{\varepsilon}$, which turn out to be the same, except for switching the roles of $\tau$ and $z$.

**Theorem 5**. The generating functions for $\left\{h_{n}^{+}(z)\right\}_{n \geq 0}$ and $\left\{h_{n}^{-}(z)\right\}_{n \geq 1}$ are given by

$$
\begin{aligned}
& \sum_{n=0}^{\infty} h_{n}^{+}(z) e^{i \pi n \tau}=\frac{\theta^{3}(\tau)(1-2 \lambda(\tau)) \theta(z) J(z)}{J(z)-J(\tau)}=-K_{-}(z, \tau), \\
& \sum_{n=1}^{\infty} h_{n}^{-}(z) e^{i \pi n \tau}=\frac{\theta^{3}(\tau) J(\tau) \theta(z)(1-2 \lambda(z))}{J(z)-J(\tau)}=-K_{+}(z, \tau) .
\end{aligned}
$$

Similarly to the even case, define $d_{m}^{\varepsilon}: \mathbb{R} \rightarrow \mathbb{R}$ by

$$
d_{m}^{\varepsilon}(x)=\frac{1}{2} \int_{-1}^{1} h_{m}^{\varepsilon}(z) x e^{i \pi x^{2} z} d z
$$

**Proposition 3**. The function $d_{m}^{\varepsilon}: \mathbb{R} \rightarrow \mathbb{R}$ is odd, belongs to the Schwartz class, and satisfies

$$
\widehat{d_{m}^{\varepsilon}}(x)=(-i \varepsilon) d_{m}^{\varepsilon}(x)
$$

and

$$
d_{m}^{\varepsilon}(\sqrt{n})=\delta_{n, m} \sqrt{n}, \quad n \geq 1,
$$

where $\delta_{n, m}$ is the Kronecker delta. Moreover,

$$
\lim _{x \rightarrow 0} \frac{d_{m}^{+}(x)}{x}=\delta_{m, 0} .
$$

Furthermore, we have the following estimate on the growth of $d_{n}^{ \pm}(x)$ as a function of $n$.

**Theorem 6**. For any $\varepsilon \in\{+,-\}$ the numbers $d_{n}^{\varepsilon}(x)$ satisfy

$$
d_{n}^{\varepsilon}(x)=O\left(n^{5 / 2}\right)
$$

uniformly in $x$.

The proof of this estimate is also based on estimating the growth for $\operatorname{Im}(\tau) \rightarrow 0$ of the generating function

$$
G_{\varepsilon}(\tau, x)=\sum_{n \geq 0} d_{n}^{\varepsilon}(x) e^{i \pi n \tau}
$$

The functional equations for $G_{\varepsilon}$ are

$$
\begin{aligned}
G_{\varepsilon}(\tau, x)-G_{\varepsilon}(\tau+2, x) & =0 \\
G_{\varepsilon}(\tau, x)+\varepsilon(-i \tau)^{-3 / 2} G_{\varepsilon}\left(-\frac{1}{\tau}, x\right) & =x e^{i \pi \tau x^{2}}+\varepsilon(-i \tau)^{-3 / 2} x e^{i \pi(-1 / \tau) x^{2}} .
\end{aligned}
$$

The difference in exponents of ( $-i \tau$ ) come from the fact that the weight of $K_{\varepsilon}(z, \tau)$ in variable $\tau$ is now 3/2, but with appropriate changes the proof still goes through. Finally, we get the following interpolation theorem for odd Schwartz functions.

**Theorem 7**. For any odd Schwartz function $f: \mathbb{R} \rightarrow \mathbb{R}$ and any $x \in \mathbb{R}$ we have

$$
f(x)=d_{0}^{+}(x) \frac{f^{\prime}(0)+i \widehat{f}^{\prime}(0)}{2}+\sum_{n=1}^{\infty} c_{n}(x) \frac{f(\sqrt{n})}{\sqrt{n}}-\sum_{n=1}^{\infty} \widehat{c_{n}}(x) \frac{\widehat{f}(\sqrt{n})}{\sqrt{n}},
$$

where $c_{n}(x)=\left(d_{n}^{+}(x)+d_{n}^{-}(x)\right) / 2$. As in the even case, the functional equations for $G_{\varepsilon}$ show that (40) holds for $o_{\tau}(x)$, so one only needs to show that $o_{\tau}$ are dense in the space of odd Schwartz functions, which can be done by an approximation argument, similarly to the proof of Theorem 1.

Let us also note that the even interpolation basis $\left\{a_{n}(x)\right\}_{n}$ is defined using the kernel $K(\tau, z):=K_{+}(\tau, z)+K_{-}(\tau, z)$, and the odd interpolation basis $\left\{c_{n}(x)\right\}_{n}$ is defined using the kernel $\widetilde{K}(\tau, z):=-K(z, \tau)$. Thus, even though we have dealt with even and odd interpolation problems separately, there is a nice duality between the two.

**Remark**. As in the even case, using the explicit formula for the kernels, we get

$$
\begin{aligned}
d_{m}^{+\prime}(0) & =\delta_{m, 0} \\
d_{m}^{-\prime}(0) & =-r_{3}(m), \quad m \geq 1,
\end{aligned}
$$

where $r_{3}(m)$ is the number of representations of $m$ as the sum of squares of 3 integers. Taking $x=0$ in (40) we get the following identity

$$
f^{\prime}(0)+\sum_{n=1}^{\infty} \frac{r_{3}(n) f(\sqrt{n})}{\sqrt{n}}=i \widehat{f}^{\prime}(0)+\sum_{n=1}^{\infty} \frac{r_{3}(n) i \widehat{f}(\sqrt{n})}{\sqrt{n}},
$$

valid for arbitrary odd Schwartz functions. As was pointed out to us by Yves Meyer, this formula was previously found by Guinand \[8, p. 265\].

## 8. Open questions and concluding remarks

Let us indicate some further directions and observations related to Theorem 1. Function space. In this paper we have only worked with the space of Schwartz functions, but it is interesting to ask in what generality the interpolation formula (2) holds. The best possible scenario would be a positive answer to the following question.

Question 1. Do the results of Theorems 1 and 7 hold whenever the sum on the right-hand side is well-defined and converges absolutely?

Even to find explicit conditions for when the convergence is absolute, one would need to obtain exact bounds on the growth of $b_{n}^{\varepsilon}(x)$, which appears to be difficult. Let us outline a simple approximation argument that shows that the interpolation formula is true whenever both $f$ and $\widehat{f}$ decay sufficiently fast:

**Proposition 4**. Let $f$ be an even integrable function. If $f(x)$ and $\widehat{f}(x)$ are both bounded by $(1+|x|)^{-13}$, then the summation formula (2) holds.

Proof sketch. Indeed, for every $T>0$ consider the following linear operator $\mathcal{R}_{T}$ that takes values in $\mathcal{S}$ :

$$
\mathcal{R}_{T}(f)(x)=T^{1 / 2} e_{i / T} \cdot\left(e_{i T} * f\right)(x)=T^{1 / 2} e^{-\pi x^{2} / T} \int_{-\infty}^{\infty} f(x-y) e^{-\pi T y^{2}} d y .
$$

The Fourier transform is then given by

$$
\widehat{\mathcal{R}_{T}(f)}(x)=T^{1 / 2} e_{i T} *\left(e_{i / T} \cdot \widehat{f}\right)(x)=T^{1 / 2} \int_{-\infty}^{\infty} f(x-y) e^{-\pi T y^{2}-\pi(x-y)^{2} / T} d y .
$$

Then a routine calculation shows that

$$
\left|\mathcal{R}_{T}(f)(x)-f(x)\right| \ll\left(1-e^{-\pi x^{2} / T}\right)|f(x)|+T^{-1 / 2} \max _{y \in[x-1, x+1]}\left|f^{\prime}(y)\right|,
$$

and similarly

$$
\left|\widehat{\mathcal{R}_{T}(f)}(x)-\widehat{f}(x)\right| \ll\left(1-\frac{e^{-\pi x^{2} T /\left(1+T^{2}\right)}}{\sqrt{1+T^{-2}}}\right)|\widehat{f}(x)|+T^{-1 / 2} \max _{y \in[x-1, x+1]}\left|\widehat{f}^{\prime}(y)\right| .
$$

By summing up these estimates for $x=\sqrt{n}$ over $n \geq 1$ and taking the limit as $T \rightarrow \infty$ we see that the proof will be complete if we can show that $f^{\prime}(x)$ and $\widehat{f^{\prime}}(x)$ decay as $(1+|x|)^{-l}$ for some $l>6$ (since $a_{n}(x)=O\left(n^{2}\right)$ ). We consider only bounding $f^{\prime}(x)$, since one can obtain the other estimate by interchanging $f$ and $\widehat{f}$. It was pointed out to the authors by Emanuel Carneiro that this can be done using the following simple observation: if $g$ is a $C^{2}$-smooth function on $[1, \infty)$ that satisfies $|g(x)| \ll x^{-k}$ and $\left|g^{\prime \prime}(x)\right| \ll 1$ then $\left|g^{\prime}(x)\right| \ll x^{-k / 2}$. Indeed, then by the Fourier inversion formula we have $\left|f^{\prime \prime}(x)\right| \ll 1$, so we can apply the observation to get $\left|f^{\prime}(x)\right| \ll(1+|x|)^{-13 / 2}$, and thus we are done.

To prove the above observation: let $\left|g^{\prime \prime}(x)\right| \leq 1$ and $|g(x)| \leq C x^{-k}$. Then Taylor’s theorem with remainder in the Lagrange form implies that for any $\Delta \geq 0$ we have

$$
\left|g(x+\Delta)-g(x)-g^{\prime}(x) \Delta\right| \leq \frac{\Delta^{2}}{2},
$$

from which we get, taking $\Delta=2 \sqrt{C x^{-k}}$, that

$$
\left|g^{\prime}(x)\right| \leq \frac{\Delta}{2}+\frac{2 C x^{-k}}{\Delta}=2 \sqrt{C} x^{-k / 2},
$$

as required. $\square$

Note that the number "13" in the above proposition can be improved by using more careful estimates.

Relation to the Laplace transform. The basis functions that we have constructed are all of the shape

$$
f(x)=\frac{1}{2} \int_{-1}^{1} g(z) e^{i \pi x^{2} z} d z
$$

for some weakly holomorphic modular form $g$ (in the odd case, $f$ is multiplied by $x$ ). To get an alternative expression for $f$ we can shift the contour of integration to the rectangular line passing through -1, $-1+i T, 1+i T$, and 1. A simple computation then shows that

$$
f(x)=\sin \left(\pi x^{2}\right) \int_{0}^{T} g(1+i t) e^{-\pi x^{2} t} d t+e^{-\pi x^{2} T} \int_{-1}^{1} g(s+i T) e^{i \pi s x^{2}} d s .
$$

If we take $T$ to infinity, then we see that for all $x^{2}$ greater than the order of the pole of $g$ at $i \infty$ we have

$$
f(x)=\sin \left(\pi x^{2}\right) \int_{0}^{\infty} g(1+i t) e^{-\pi x^{2} t} d t
$$

The integral on the right is simply the Laplace transform of $g(1+i t)$ evaluated at $\pi x^{2}$. This can be used to show that all but finitely many real zeros of $b_{m}^{ \pm}(x)$ are of the form $\pm \sqrt{n}$. Combined with the $q$-expansion of $g(1+z)$ at infinity, this also implies that $b_{m}^{ \pm}$extends analytically to an entire function. Alternatively, this also follows directly from the definition (22).

Sine-sinh ratio. The function $d_{0}^{+}(x)$ is quite special. Recall that it is defined by

$$
d_{0}^{+}(x)=\frac{1}{2} \int_{-1}^{1} \theta(z) x e^{i \pi x^{2} z} d z .
$$

Changing the contour of integration as before, we get

$$
d_{0}^{+}(x)=x \sin \left(\pi x^{2}\right) \int_{0}^{\infty} \theta(1+i t) e^{-\pi x^{2} t} d t
$$

Next, integrating the $q$-expansion of $\theta$ termwise and using the identity

$$
\sum_{n \in \mathbb{Z}} \frac{(-1)^{n}}{\pi\left(x^{2}+n^{2}\right)}=\frac{1}{x \sinh (\pi x)}
$$

we find that $d_{0}^{+}(x)$ is, in fact, an elementary function:

$$
d_{0}^{+}(x)=\frac{\sin \left(\pi x^{2}\right)}{\sinh (\pi x)} .
$$

Note that $d_{0}^{+}(x)$ and its Fourier transform $\widehat{d_{0}^{+}}(x)=(-i) d_{0}^{+}(x)$ both vanish at $x= \pm \sqrt{n}$ for all $n \geq 0$. It follows from Theorems 1 and 7 that any Schwartz function with this property is of the form $\alpha d_{0}^{+}$.

It appears that this function was first considered by Ramanujan in \[14\], where he studies a number of integrals involving similar expressions, and, in particular, shows the Fourier invariance of $d_{0}^{+}$(see \[14, eq. 34\]). It is also directly related to the so-called Mordell integral \[12\], which played an important role in Zwegers’s seminal work on mock theta functions \[22\].

## References

\[1\] B. C. Berndt, M. I. Knopp, Hecke’s Theory of Modular Forms and Dirichlet Series, World Scientific (2008). \[2\] H. Cohn, N. Elkies, New upper bounds on sphere packings I, Ann. of Math. (2) 157, no. 2, pp. 689-714 (2003). \[3\] H. Cohn, A. Kumar, S. D. Miller, D. Radchenko, and M. S. Viazovska, The sphere packing problem in dimension 24, Ann. of Math. 185 (3), pp. 1017-1033 (2017). \[4\] J. H. Curtiss, Faber polynomials and the Faber series, Amer. Math. Monthly 78, pp. 577-596 (1971). \[5\] W. Duke, P. Jenkins, On the zeros and coefficients of certain weakly holomorphic modular forms, Pure Appl. Math. Q. 4, pp. 1327-1340 (2008). \[6\] M. Eichler, Eine Verallgemeinerung der Abelschen Integrale, Math. Zeit. 67, pp. 267-298 (1957). \[7\] J. R. Higgins, Five short stories about the cardinal series, Bull. Amer. Math. Soc. 12 (1), pp. 45-89 (1985). \[8\] A. P. Guinand, Concordance and the harmonic analysis of sequences, Acta Math. 101, pp. 235-271 (1959). \[9\] M. I. Knopp, Some new results on the Eichler cohomotogy of automorphic forms, Bull. Am. Math. Soc. 80, pp. 607-632 (1974). \[10\] M. I. Knopp, On the growth of entire automorphic integrals, Result. Math. 8, pp. 146-152 (1985).

- [11] Y. F. Meyer, Measures with locally finite support and spectrum, Proc. Nat. Acad. Sci. 113 (12), pp. 3152-3158 (2016).

- [12] L. J. Mordell, The value of the definite integral $\int_{-\infty}^{\infty} \frac{e^{a t^{2}+b t}}{e^{c t}+d} d t$, Quarterly J. of Math 68, pp. 329-342 (1920).

- [13] D. Mumford, Tata Lectures on Theta: Jacobian theta functions and differential equations, Progress in mathematics, Birkhäuser (1983).

- [14] S. Ramanujan, Some Definite Integrals connected with Gauss’s sums, Mess. Math. 44, pp. 75-85 (1915).

- [15] C. E. Shannon, Communications in the presence of noise, Proc. IRE 37, pp. 10-21 (1949).

- [16] J. D. Vaaler, Some extremal functions in Fourier analysis, Bull. Amer. Math. Soc., 12 (2), pp. 183-216 (1985).

- [17] M. S. Viazovska, The sphere packing problem in dimension 8, Ann. of Math. 185 (3), pp. 991-1015 (2017).

- [18] V. S. Vladimirov, Methods of the theory of generalized functions, Analytical Methods and Special Functions, 6, London (2002).

- [19] E. T. Whittaker, On the functions which are represented by the expansions of the interpolation theory, Proc. Royal Soc. Edinburgh., 35, pp. 181-194 (1915).

- [20] D. Zagier, Traces of singular moduli, in Motives, Polylogarithms and Hodge Theory, Part I. International Press Lecture Series (Eds. F. Bogomolov and L. Katzarkov), pp. 211-244 (2002).

- [21] D. Zagier, Elliptic modular forms and their applications, in The 1-2-3 of Modular Forms (K. Ranestad, ed.), pp. 1-103, Universitext, Springer, Berlin (2008).

- [22] S. Zwegers, Mock Theta Functions, Thesis, Universiteit Utrecht, 2002.

The Abdus Salam International Centre for Theoretical Physics, Str. Costiera 11, 34151 Trieste, Italy E-mail address: danradchenko@gmail.com École Polytechnique Fédérale de Lausanne, 1015 Lausanne, Switzerland E-mail address: viazovska@gmail.com
