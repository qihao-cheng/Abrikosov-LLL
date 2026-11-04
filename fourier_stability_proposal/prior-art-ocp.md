# Low-temperature planar jellium: what does an energy deficit imply?

**Gate B, 3 November 2026.** Keep the trapped, finite-temperature problem as a longer-term direction. A homogeneous triangular torus admits a uniform estimate, and a stationary minimizer of the microscopic free energy admits an analogous Palm estimate. The key comparison is a slightly randomized lattice of finite specific entropy. Under manuscripts ①/②/④ in the conditional [W interface](W-stability.md), this gives a finite-distance orientational observable. A prescribed bulk point and jointly varying observation and temperature scales require additional localization.

## Literature and observables

| Source | Result relevant here | Scope |
|---|---|---|
| [Leblé–Serfaty, *Large deviation principle for empirical fields of log and Riesz gases*, Thm. 1, (1.8), §4.4, Lemmas 3.8–3.9](https://arxiv.org/abs/1502.02970) | The microscopic tagged empirical field satisfies an LDP at speed $N$ for fixed $\beta$, under their assumptions on the trap. The rate is specific entropy plus $\beta/2$ times stationary electric energy, with density rescaling. Stationary electric energy is lower semicontinuous and is minimized over compatible stationary field laws. | The tag averages over space. A local law at one microscopic observation point and a temperature-dependent window require separate arguments. |
| [Armstrong–Serfaty, *Local laws and rigidity for Coulomb gases at any temperature*, Thms. 1–3, Cor. 1.2, Remark 8.1](https://arxiv.org/abs/1906.09848) | Their local LDP centers at a bulk point $x_0$ and averages over an enlarged box of side $\ell_N$ with $\rho_\beta\ll\ell_N\ll\sqrt N$, under the stated positivity, Hölder and distance-from-boundary assumptions. At fixed $\beta$ the speed is $\ell_N^2$ with the free-energy rate. At $\beta_N\to\infty$ the speed is $\beta_N\ell_N^2$ with rate one half of the stationary energy gap. | Cor. 1.2 identifies limits as minimizing laws after density rescaling. An LDP tests fixed open/closed sets in the weak topology. It gives no error for shrinking sets or unbounded Palm observables. |
| [Leblé, *Local microscopic behavior*](https://arxiv.org/abs/1510.01506); [Bauerschmidt–Bourgade–Nikula–Yau, *Local density*](https://arxiv.org/abs/1510.02074); [their quasi-free approximation and CLT](https://arxiv.org/abs/1609.08582) | Mesoscopic empirical fields, local density and fluctuations of smooth linear statistics. | A uniform one-point density or fluctuations of a linear statistic cannot locate the six nearest neighbors. |
| [Ameur–Romero, Thms. 1.1–1.2](https://arxiv.org/abs/2010.10179); [Thoma, *Overcrowding and separation estimates*](https://arxiv.org/abs/2210.05902) | Under suitable traps and $\beta_N\gtrsim\log N$, there is high-probability uniform separation and equidistribution. Thoma controls overcrowding, gaps and collisions in dimensions $\ge2$. | The separation scale supplied there is not the critical triangular spacing up to vanishing relative error. |
| [Lambert–Leblé–Zeitouni, maximum of the potential](https://arxiv.org/abs/2303.09912); [Lambert, high-temperature Poisson statistics](https://arxiv.org/abs/1912.10261) | Field maxima at positive temperature, and Poisson limits under mean-field/high-temperature scaling. | These address different observables and temperature regimes. |
| [Richthammer, 2D Gibbsian symmetries](https://arxiv.org/abs/math/0603140); [Leblé, translation invariance for bulk limit points of the 2DOCP](https://arxiv.org/abs/2410.04958); [Gaál, near-lattice hard-disk model](https://arxiv.org/abs/1911.02167) | Translation invariance holds specifically for bulk limits of the logarithmic OCP at fixed positive temperature. Long-range orientational order is known in a constrained near-lattice hard-core model. | These concern different symmetries or interactions. A translation-invariant law can have locally oriented samples, as a randomly translated lattice illustrates. |
| [*Melting of the two-dimensional solid phase in the Gaussian core model*](https://doi.org/10.1103/PhysRevB.109.064101); [Leblé, local optimality of the hexagonal lattice](https://arxiv.org/abs/2511.03353) | The first uses a physical approximation to study melting. The second concerns energy under small lattice displacements. | Neither establishes the unconstrained statistical mechanical window estimate below. |

**Search record.** On 2026-11-03 we searched arXiv and publisher pages by authors and titles, “large beta 2D one component plasma triangular crystallization”, “Coulomb gas translation invariance Gibbs”, “low temperature Gaussian core orientational order”, and a date-filtered search after 2026-09-22 for “triangular lattice Coulomb plasma renormalized energy crystallization” on arXiv/GitHub. We checked the authors' LDP text, the local full text of Armstrong–Serfaty and sources above. The date-filtered search returned the [energy manuscript itself](https://github.com/openai/math/tree/main/preprints/Universal-optimality-of-the-triangular-lattice-September-23-2026), which does not assert uniqueness or exclusion of defects. No resulting primary source established this particular quantitative particle-rooted estimate for the trapped planar gas. This is a search result, not a claim of priority. A strong methodological precedent is [Leblé's one-dimensional low-temperature crystallization via stationary rigidity](https://arxiv.org/abs/1509.05253).

## Homogeneous canonical tori

**Conditional working proposition.** Assume the hypotheses and manuscript conclusions in the [W interface](W-stability.md). Fix the unit-covolume triangular lattice $A$ with nearest-neighbor spacing $a$, and $T=\mathbb R^2/(kA)$ of area $n=k^2$ for $k\in\mathbb N$. Normalize $G_T$ by $-\Delta G_T=2\pi(\delta_0-1/n)$ and mean zero. In ordered-pair energy units put
$$
e_T(X)=n^{-1}\sum_{i\ne j}G_T(x_i-x_j)+c_T,\qquad
\Delta_T=e_T(X)-e_T(A)\ge0 .
$$
The position-independent self/Robin term $c_T$ cancels. The canonical law has density proportional to $\exp(-\beta n\Delta_T/2)$ relative to the uniform iid labeled reference $U$. In these units the periodic energy excess is $\Delta_{\mathrm{II}}/\kappa_0=\Delta_{\mathrm{SS}}/\pi$ at density one, by the periodic Green formula ($\kappa_0=2\pi$). For $\beta\ge2$, uniformly in $k$, we find
$$
\mathbf E_\beta\Delta_T\le C(1+\log\beta)/\beta,\qquad
\Pr_\beta\!\left(\Delta_T>2(C+\log\beta+v)/\beta\right)\le e^{-nv},\quad v>0.
$$

**Proof.** For $0<r<a/4$, put one point uniformly and independently in the disk of radius $r$ around every lattice site, and randomize the labels. This law $Q_r$ is the reference conditioned on one point in each disk, hence
$$
n^{-1}H(Q_r\mid U)=-n^{-1}\log[n!(\pi r^2/n)^n]\le1-\log(\pi r^2).
$$
For a nonzero difference $z$ of torus sites, $G_T(z+u)-\pi |u|^2/(2n)$ is harmonic in a neighborhood of $B_{2r}(0)$. The difference $U_i-U_j$ of the independent disk displacements is radially symmetric. The mean-value property and $\mathbf E|U_i|^2=r^2/2$ yield the exact expected shift
$$
\mathbf E_{Q_r}\Delta_T
=(n-1)\frac{\pi}{2n}\mathbf E|U_i-U_j|^2
=\tfrac{\pi r^2}{2}(1-1/n).
$$
This calculation uses the periodic Green function and has no conditionally convergent bare Coulomb sum. The variational principle and nonnegativity of relative entropy imply $\beta\mathbf E_\beta\Delta_T/2\le\beta\mathbf E_{Q_r}\Delta_T/2+n^{-1}H(Q_r\mid U)$. Use $r=c\beta^{-1/2}$ for fixed sufficiently small $c$. The same trial bounds $Z'=\mathbf E_Ue^{-\beta n\Delta_T/2}\ge e^{-n(C+\log\beta)}$. Bounding the numerator by the largest Gibbs weight on the event proves the tail inequality.

**Particle-rooted windows.** Write $k_{\rm pair}>0$ for the compact-band pair coefficient in ordered logarithmic units. Let $Q_\beta=2(C+1+\log\beta)/(\beta k_{\rm pair})$. For $Q_\beta$ below the W threshold take its specified half-shell window cut $R_\beta\asymp aQ_\beta^{-1/24}$. With probability at least $1-e^{-n}$, the periodically extended sample has at most $KQ_\beta^{1/12}$ fraction of centers failing the $O(aQ_\beta^{1/12})$ triangular match. Indeed take $v=1$ and use the deterministic window estimate with the *same upper budget* $Q_\beta$ for every sample in the event. The asymptotic fraction in a periodic extension equals its fraction among the $n$ sites. A uniformly selected particle has failure probability $\le KQ_\beta^{1/12}+e^{-n}$. To interpret this patch without wrapping around the torus, also require $R_\beta$ below its injectivity radius. This uniform argument uses the compatible torus and has no trap boundary.

## Thermodynamic minimizing laws

**Conditional stationary bound.** Assume manuscripts ①/②/④ as specified in the W interface. Let $\mathcal E(P)=\widetilde{\mathbb W}(P,1)$ in Leblé–Serfaty's units. It is the specific truncated field energy divided by $\kappa_0=2\pi$, with the divergent self term subtracted and minimization over compatible stationary fields. The relevant transfer is the **volume-first smeared-charge** branch of [W-stability.md](W-stability.md), divided by $\kappa_0$. On periodic gradients it agrees with the preceding Green excess. Sandier–Serfaty's half-gradient puncture-first field uses its own recovery theorem (Cor. 4.5). Agreement of the two removal orders for arbitrary deterministic fields is not used. [LS, §2.7, Lemmas 3.8–3.9](https://math.nyu.edu/~serfaty/LDPcorrection.pdf#page=22) · [Sandier–Serfaty, Cor. 4.5](https://arxiv.org/abs/1011.4617)

For any minimizer $P_\beta$ of $\beta\mathcal E/2+\operatorname{ent}(\cdot\mid\Pi)$ over stationary unit-intensity processes, with $\Pi$ unit Poisson, we obtain
$$
0\le\mathcal E(P_\beta)-\mathcal E(P_A)\le C(1+\log\beta)/\beta .
$$
Here $P_A$ is a uniformly translated triangular lattice. It has infinite specific entropy. Jitter its sites independently as above and randomize the origin. Conditional on the origin, each full Voronoi cell of area one contributes entropy $1-\log(\pi r^2)$ relative to Poisson. Cover a square by full cells, an excess of $O(\mathrm{side})$ cells. Restriction and mixing decrease relative entropy, so division by area yields the same specific entropy bound. To bound the energy, periodically repeat an independent jittered torus sample and average its origin. As $k\to\infty$ at fixed $r$, each bounded window eventually sees distinct independent displacement labels, which yields local weak convergence to stationary iid jitter. Each stationary mixture has energy at most the expected periodic energy by using its compatible canonical gradients. LS Lemma 3.9 then bounds the limiting jitter's energy by $\mathcal E(P_A)+\pi r^2/2$. Optimize the free-energy comparison as on the torus. This bounds the mean specific energy of a minimizing law. It is not a pointwise energy bound on each realization.

Under the volume-first Palm estimate of [W-stability.md](W-stability.md), a thermodynamic minimizing law has a window of radius $R_\beta\asymp aQ_\beta^{-1/24}$, positional error $O(aQ_\beta^{1/12})$ and failure probability $O(Q_\beta^{1/12})$. The root is a typical particle. Define $\psi_6(y)$ as the average of $\exp(6i\arg(z-y))$ over the six nearest neighbors, zero for undefined stars or ties between sixth and seventh. On a good window every center in $B_{R_\beta/2}$ has six closest neighbors within $O(aQ_\beta^{1/12})$ of the same rotated sextet: the gap between the ideal first and second shells is $(\sqrt3-1)a$. This uses the bijective matching of the W theorem to exclude extra sites. All bond vectors then have the same sixth-power direction up to $O(Q_\beta^{1/12})$. On the exceptional event the expression below is bounded below by $-1$. Thus for the Palm law,
$$
\mathbf E_{P_\beta^0}\inf_{y\in C\cap B_{R_\beta/2}}
\operatorname{Re}\big[\psi_6(0)\overline{\psi_6(y)}\big]\ge1-CQ_\beta^{1/12}.
$$
The comparison extends only to this thermal window. It takes no infinite-distance limit at fixed temperature.

## What remains for a trapped gas

For fixed $\beta$ take $N\to\infty$ first. The LS tagged LDP and AS local LDP with its bulk hypotheses identify minimizing subsequential laws for the relevant spatially averaged empirical fields after density normalization. The Palm estimate applies to a typical particle of such a limiting law. At $\beta_N\to\infty$, AS Thm. 3 and Cor. 1.2 together with the W equality case imply that limiting bulk-averaged fields are laws of triangular lattices with possibly random orientations and uniform translations. This is a qualitative fixed-scale conclusion. LDP upper bounds on closed sets and lower bounds on open sets are in the topology of empirical fields specified in the theorem. An unbounded particle count or a family of shrinking tolerances and growing windows needs additional control.

**Minimal missing input for a quantitative trapped theorem.** Prescribe $\beta_N$, a bulk averaging box of enlarged side $\ell_N$, any local density normalization error and $R_\beta\ll\ell_N$. A sufficient input is a probability bound that the local screened energy excess is at most $C(1+\log\beta)/\beta+\mathrm{err}(\ell_N,N,\beta)$, together with a bound on the fraction of particle-rooted windows altered by screening or the observational boundary. Alternatively estimate particle-weighted short-pair counts directly on those scales. An upper bound on absolute local energy and a fixed-set LDP do not supply this uniform excess relative to the crystal. We stop at the homogeneous torus estimate, the thermodynamic Palm result and the qualitative local-LDP implication. These arguments do not establish a KTHNY transition or pin the crystal at a chosen deterministic center.

**Evidence status.** LDPs, screening and local laws are source results. The jitter budget, Palm application and bond statistic are conditional project derivations. No independent non-GPT review or human sign-off is recorded for them.

