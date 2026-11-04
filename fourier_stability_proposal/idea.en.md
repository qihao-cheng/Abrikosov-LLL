---
title: "Research idea: Fourier stability of the linear programming bound for triangular-lattice energy (powder diffraction rings)"
---

> This note develops the research idea itself, including its mathematical formulation, proposed proofs, technical obstacles, physical consequences, and numerical experiments. For the status of the project, a guide to its files, and outstanding tasks, see the [project README](../README.md).
>
> Status labels: **[Verified]** means checked against the original source or by computation. **[Conjectural]** means plausible but unchecked. **[To prove]** identifies a statement that still needs a proof.
>
> Last updated November 3, 2026.

---

## 1. The idea in brief

OpenAI manuscript ① uses a Fourier certificate $f_\alpha$ to prove that the triangular lattice $A$ minimizes energy for every completely monotone potential. The energy identity in the proof is **exact**. It expresses the excess above the minimum as **the sum of two nonnegative slack terms**, one in real space (the pair distribution) and the other in $k$-space (the structure factor). Thus, **if the energy is close to its minimum, pair distances concentrate near lattice shells and the radial structure factor concentrates near reciprocal-lattice shells**. The physical signature of the latter is a set of **powder diffraction (Debye–Scherrer) rings**. We want to turn this observation into a quantitative theorem and extend it to physical models such as Ginzburg–Landau (GL) vortices and Yukawa systems.

## 2. Notation and known results

- Let $b=\sqrt3/2$. The triangular lattice $A=b^{-1/2}\{m(1,0)+n(1/2,b):m,n\in\mathbb Z\}$ has covolume one. Its reciprocal lattice $A^*$ is a $90^\circ$ rotation of $A$, so the two lattices have the same set of vector lengths. **[Verified, manuscript ①]**
- The shell coordinate is $s(x)=b|x|^2$. On lattice points it takes precisely the values $\{m^2+mn+n^2:m,n\in\mathbb Z\}=\{0,1,3,4,7,9,12,13,\dots\}$. **[Verified]**
- The Gaussian kernel is $k_\alpha(x)=e^{-\pi\alpha|x|^2}$.
- **Certificate** (Theorem 1.2 of manuscript ①). For each $\alpha>0$, there is a radial Schwartz function $f_\alpha$ satisfying
  $$f_\alpha\le k_\alpha,\qquad \widehat f_\alpha\ge0,\qquad f_\alpha=k_\alpha\ \text{on }A\setminus\{0\},\qquad \widehat f_\alpha=0\ \text{on }A^*\setminus\{0\}.$$
- The configuration $C\subset\mathbb R^2$ is locally finite and has density one as measured in disks centered at the origin. Write $C_R=C\cap B_R$, $N_R=\#C_R$, and $M_R(\xi)=\sum_{x\in C_R}e^{2\pi i x\cdot\xi}$.
- **Two empirical measures**, with their physical counterparts in parentheses, are
  $$\nu_R=\frac1{N_R}\sum_{x\neq y\in C_R}\delta_{x-y}
  \quad(\approx\rho\,g(r)\,\mathrm d^2r,\ \text{pair distribution}),\qquad
  \sigma_R(\mathrm d\xi)=\frac1{N_R}|M_R(\xi)|^2\,\mathrm d\xi
  \quad(\approx S(\xi)\,\mathrm d\xi,\ \text{structure factor}).$$
- The lower energy is $E_\alpha(C)=\liminf_R\frac1{N_R}\sum_{x\ne y\in C_R}k_\alpha(x-y)$. For the lattice, Poisson summation gives $E_\alpha(A)=\widehat f_\alpha(0)-f_\alpha(0)$.

## 3. The energy identity and the slack inequality

**Finite-window identity.** Fourier inversion suffices. The diagonal terms contribute $N_Rf(0)$.

$$\frac1{N_R}\sum_{x\ne y\in C_R}k_\alpha(x-y)=\int(k_\alpha-f_\alpha)\,\mathrm d\nu_R+\int\widehat f_\alpha\,\mathrm d\sigma_R-f_\alpha(0).$$

Split the $k$-space integral at $|\xi|=\varepsilon$ and use the density lemma from §2 of manuscript ①, which gives $\liminf_R\sigma_R(B_\varepsilon)\ge1$. Write $\omega_\alpha(\varepsilon)=\widehat f_\alpha(0)-\min_{|\xi|\le\varepsilon}\widehat f_\alpha=O(\varepsilon^2)$.

**Slack inequality [To prove, but it should follow directly].** Let $\delta=E_\alpha(C)-E_\alpha(A)\ge0$ and choose a sequence $R_j\to\infty$ along which the liminf defining $E_\alpha(C)$ is attained. Then

$$\limsup_j\Big[\underbrace{\int(k_\alpha-f_\alpha)\,\mathrm d\nu_{R_j}}_{\text{real-space slack}}+\underbrace{\int_{|\xi|>\varepsilon}\widehat f_\alpha\,\mathrm d\sigma_{R_j}}_{k\text{-space slack}}\Big]\le\delta+\omega_\alpha(\varepsilon).$$

Both integrands are nonnegative, so **$\delta$ controls each term**. Manuscript ① uses nonnegativity alone to prove optimality. We want to use the fact that near-optimal energy forces the slack to be small.

**Extension to general completely monotone potentials $g$.** Bernstein's theorem gives $g(t)=\int e^{-\pi\alpha t}\,\mathrm d\mu(\alpha)$. Fatou's lemma then gives $E_g(C)-E_g(A)\ge\int\big(E_\alpha(C)-E_\alpha(A)\big)\mathrm d\mu(\alpha)$. Thus near-optimality for $g$ implies near-optimality for most $\alpha$ with respect to $\mu$. **[Conjectural. The sequence realizing the liminf may depend on $\alpha$, and this must be addressed.]**

## 4. Target theorems

### Theorem A. A quantitative bound for powder diffraction rings **[To prove]**

We first need two lemmas about the certificate.

- **Lemma P (strict positivity).** Both $\widehat f_\alpha>0$ and $k_\alpha-f_\alpha>0$ hold everywhere off the nodal shells, that is, wherever $s\notin N\cup\{0\}$. Section 5 defines $N$.
- **Lemma Q (quantitative nondegeneracy at the zeros, a two-dimensional energy analogue of BRR Lemma 2.2).** For $s\le S$,
  $$\widehat f_\alpha(\xi)\ \ge\ c_\alpha(S)\,\operatorname{dist}(s(\xi),N)^2,\qquad (k_\alpha-f_\alpha)(x)\ \ge\ c'_\alpha(S)\,\operatorname{dist}(s(x),N)^2.$$

The proposed conclusion is that if $E_\alpha(C)\le E_\alpha(A)+\delta$, then

$$\limsup_j\int_{\varepsilon<|\xi|,\ s(\xi)\le S}\operatorname{dist}(s(\xi),N)^2\,\mathrm d\sigma_{R_j}\ \le\ \frac{\delta+\omega_\alpha(\varepsilon)}{c_\alpha(S)},$$

with an analogous bound for $\nu$ in real space. Informally, in the range $s\le S$, diffraction intensity concentrates on rings of width $O(\sqrt\delta)$ and pair distances concentrate on shells of width $O(\sqrt\delta)$.

**Assessment.** Theorem A follows almost immediately once Lemmas P and Q are available. **Three steps require substantial work.** We need to extract explicit constants for Lemma Q from the numerical certificate, using interval arithmetic or the manuscript's bounds on Bernstein coefficients. We must deal with spurious shells (§5) and extend the result to Theorems B and C. Theorem A alone may be too slight for a strong paper. We may need to combine it with B or C.

### Theorem B. Local triangular order, in the spirit of the BRR window theorem **[To prove]**

For small $\delta$, consider windows on a scale $R_\delta\to\infty$. Except for a fraction $o(1)$ of the points, the neighborhood of each point is within Hausdorff distance $O(\delta^\beta)$ of a patch of a rotated triangular lattice.

The proposed proof follows BRR §§3–4.

1. Use the bound on $\nu$ to show that few short-range pairs ($s<40$) have a distance far from an allowed shell.
2. Discard the few bad points. The remaining nearest-neighbor distances should all have $s$ close to a value in $\{1,3,4,7,\dots\}$.
3. Deduce local closeness to the triangular lattice by an elementary rigidity argument in the plane, where the geometry is much simpler than for $E_8$.

The Gaussian potential is bounded, so points can overlap. We therefore need a separate argument to rule out very close pairs. The region near $s=0$ lies outside $N$, and $k-f$ is strictly positive there, so close pairs incur a penalty.

**A necessary limitation.** Example 1.8 of BRR shows that near-optimal configurations can be **polycrystalline**. We can hope to prove that a configuration is locally a single crystal while allowing multiple crystal orientations globally. This agrees with the $k$-space picture of intensity spread around rings.

### Theorem C. Physical consequences

- **C1. London vortices and two-dimensional Yukawa systems, without taking a Coulomb limit.**
  - We have $K_0(\sqrt t)=\int_0^\infty e^{-\sqrt t\cosh u}\,\mathrm du$. The function $e^{-a\sqrt t}$ is completely monotone, since it is the composition of a completely monotone function and a Bernstein function. Hence $K_0(\sqrt t)$ is completely monotone as well. The same holds for the Yukawa potential $e^{-\kappa\sqrt t}/\sqrt t$. **[Conjectural. These are standard facts, but the proofs need to be written out.]**
  - Thus the theorem in manuscript ① covers both the London vortex interaction, proportional to $K_0(r/\lambda)$, and the Yukawa interaction found in colloids and dusty plasmas.
  - **Others may already have observed that the triangular lattice minimizes these energies** (the Callens repository lists Yukawa interactions and thin-film vortices under Tier C), but **the stability result is new**. The physical prediction is that the small-angle neutron scattering (SANS) pattern of near-optimal vortex matter must exhibit triangular-lattice diffraction rings, with widths controlled by the excess energy. This prediction could be compared directly with experiment.
- **C2. Coulomb and GL renormalized energy $W$ ($\kappa\to\infty$, near $H_{c1}$).** We would need either to pass stability through the limiting argument of Petrache and Serfaty (2019), or to develop a separate argument using the Voronoi method in manuscript ④. This is a harder problem for the second stage of the project.
- **C3 (conjectural). Long-wavelength fluctuations.** The slack inequality also contains a low-frequency term $\int_{|\xi|\le\varepsilon}\widehat f\,\mathrm d\sigma_R-\widehat f(0)$. Can this show that near-optimal configurations are approximately hyperuniform? The answer is unclear. We need to examine how to handle the forward scattering peak. **[Conjectural]**

## 5. The technical obstacle posed by spurious shells **[Verified]**

- The interpolation nodes in manuscript ① are
  $$N=\{n>0:n\bmod 36\in I\},\qquad I=\{0,1,3,4,7,9,12,13,16,19,21,25,27,28,31\}.$$
  Its interpolation equation (10) requires $f_\alpha$ and $k_\alpha$ to agree in value and derivative at **every** $n\in N$, and requires both the value and the derivative of $\widehat f_\alpha$ to vanish there.
- $N$ strictly contains the lattice shell indices. The extra nodes verified by computation begin at $s=$ **40, 45, 55, 72, 85, 88, 99, 115, 120, 135, 136, 145, 153, 160, 165, …**.
- Both $k_\alpha-f_\alpha$ and $\widehat f_\alpha$ have double zeros on the spurious shells. The linear programming bound assigns no penalty to pair distances or wave vectors on these shells. All $\alpha$ share the same $N$, so taking mixtures over $\alpha$ cannot remove the extra zeros.
- **The construction itself gives rise to this problem.** The integers represented by $m^2+mn+n^2$ form a nonperiodic set, since primes $p\equiv2\pmod3$ must occur with even exponent. Any periodic superset must introduce spurious nodes. The other construction, modulo 12, in the companion paper cited by manuscript ① also includes spurious nodes such as 40. **[Conjectural, based on Sardari's result that the values and derivatives do not uniquely determine the function.]**
- **Strategies, in order of priority**
  1. **Use local rigidity.** The first spurious shell, $s=40$, is about 6.3 nearest-neighbor spacings from the origin. The local argument in Theorem B uses only the genuine shells at $s<40$ ($1,3,4,7,\dots$). Once local triangular order is known, pairs inside a grain cannot occupy the spurious shells. Only grain boundaries can contribute, and their contribution should be controlled by the fraction of points near those boundaries.
  2. **State explicitly which shells Theorem A controls.** First prove concentration near the shells indexed by $N$. Then use Theorem B to deduce concentration near the genuine shells, with an error controlled by the defect density.
  3. **Check numerically.** Measure how much weight the spurious shells actually carry in polycrystals and in configurations with grain boundaries (see §7).
  4. **A difficult and perhaps unnecessary option** is to construct a certificate without spurious nodes. This would require a nonperiodic interpolation theory.

## 6. Relation to previous work

| Work | Result | Relation to this project |
|---|---|---|
| BRR (2023), arXiv 2303.07908 | Stability of **packings** in dimensions 8 and 24. The lattice, periodic, and bin-packing settings use real-space slack alone. | We study **energy** in **two dimensions**, use the **Fourier-side** structure factor, and must deal with spurious shells. |
| Leblé (2025), arXiv 2511.03353 | The triangular lattice is locally optimal under **small perturbations**. The author explains that the argument does not extend to global optimality. | We seek a global, quantitative conclusion in an averaged sense. |
| G. Fejes Tóth | Classical stability results for planar **circle packings**. | We study an energy problem using linear programming. |
| Callens repository | D3 observes that a lattice with one point removed also attains the minimum, so pointwise uniqueness fails. | This illustrates the need for an averaged formulation in terms of measures. |
| Torquato (stealthy hyperuniformity) | Ground states can be disordered even if $S(k)$ vanishes on a region. | In our problem $\widehat f>0$ **everywhere** off the shells, which should make it possible to deduce crystalline order. |

## 7. Numerical plan

1. **Reproduce the certificate as part of the course deliverable.**
   - In a simplified approach, solve a Cohn–Elkies-type linear program in a Gaussian or Laguerre basis. Impose $f\le k_\alpha$ and $\widehat f\ge0$ on a grid to obtain approximate functions $f_\alpha$ for $\alpha=1,2,4$.
   - Plot $k_\alpha-f_\alpha$ and $\widehat f_\alpha$ against $s$, **inspect the double zeros at the spurious shells visually**, and estimate the constants $c_\alpha(S)$ in Lemma Q.
2. **Simulate near-optimal configurations.**
   - Run low-temperature Monte Carlo or molecular dynamics simulations with annealing in a two-dimensional periodic box, using Gaussian-core, Yukawa, and $K_0$ potentials to generate single crystals, polycrystals, and configurations with defects.
   - Compute $\delta$, the radial structure factor $S(|k|)$, and $g(r)$ for each configuration. **Test the identity numerically** by checking that the two slack terms add up to $\delta$. This would be a strong check on the code.
3. **Measure** how the ring width scales with $\sqrt\delta$, how the weight on spurious shells varies with the fraction of points at grain boundaries, and how the observed constants compare with the theoretical bounds.
4. **Optional machine-learning experiment.** Use differentiable optimization to search for better certificates or for adversarial configurations that minimize the slack and test the sharpness of the theorem.

## 8. Work plan by stage

| Stage | Timing | Work | Deliverable |
|---|---|---|---|
| 0 | By mid-November | Read manuscript ① §§1–2 and BRR §§1–3 closely. Write out a complete proof of the identity in §3 of this note. | First draft of the course notes |
| 1 | By December 15 | Obtain preliminary results for experiments 1 and 2. Combine an exposition of manuscript ①, the slack inequality, and the numerical plots. | **Course deliverable** |
| 2 | January–March 2027 | Prove Lemmas P and Q with explicit constants, Theorem A, and Theorem C1. | Main body of the paper |
| 3 | Thereafter | Develop Theorem B on local rigidity and spurious shells, and Theorem C2 on Coulomb and GL energies. | Complete paper, possibly with a separate physics paper |

## 9. Questions for my adviser

1. Is there an existing framework in convex geometry or the stability literature that combines real-space and Fourier-side slack, perhaps an analogous approach in stability results for the Prékopa–Leindler inequality?
2. Will the local rigidity approach adequately address the spurious shells, or are referees likely to ask for a certificate without spurious nodes?
3. Would Theorems A and C1 alone make a paper, or do we also need Theorem B?
4. Should I contact Böröczky, and if so, when?

## 10. Tasks that could be delegated to other agents

- Transcribe the density lemma and energy identity in full from §2 of manuscript ① (“Energy from Gaussian minorants”). Check rigorously whether the slack inequality in §3 of this note holds and write a LaTeX proof.
- Examine the sign proof in §6 of manuscript ① to see whether it already implies Lemma P (strict positivity) and whether it provides explicit lower bounds that could be used directly for Lemma Q, such as the half-integer bounds of the form $Q_m>.157$ in the text.
- Check whether the construction in manuscript ② (*Universal optimality*) also has spurious nodes.
- Make a literature-monitoring checklist for regular searches of arXiv and GitHub.
- Implement experiment 1 in Python using mpmath.
