Proposition B. 1 (Normalized cubic approximation). Let \(0 \leq s<2\), and fix \(1<p<2\) for \(s=0\), or \(1<p<\min (2,2 / s, 3 /(s+1))\) for \(s>0\). Let \(\mathcal{A}_{1}\) be the compatible gradient fields in this fixed \(L_{\mathrm{loc}}^{p}\) class, with simple locally finite configurations and unit background. Then the limit
\[
\mathcal{W}(E)=\lim _{\eta \downarrow 0}\left[\limsup _{R \rightarrow \infty} R^{-2} Q_{\eta}(E, R)-\kappa g(\eta)\right]
\]
exists in \(\mathbb{R} \cup\{+\infty\}\) and is bounded below uniformly over \(\mathcal{A}_{1}\). Its infimum \(m\) is finite. There are integers \(R_{j} \rightarrow \infty\) and simple configurations \(\mathcal{C}_{j}\), periodic under \(2 R_{j} \mathbb{Z}^{2}\), with \(4 R_{j}^{2}\) points per period cell, whose canonical periodic values satisfy
\[
V\left(\mathcal{C}_{j}\right) \longrightarrow m .
\]
The approximating fields may therefore be chosen to be canonical periodic gradients in the same fixed-p class.

The proof has three inputs: cutoff control, a stationary minimizing law, and a screening construction. The following lemmas establish them before we reflect and project the screened fields to prove the proposition.

A cutoff-energy estimate alone does not control the renormalized energy: removing the cutoff can expose arbitrarily close pairs. We first obtain a stationary law supported on minimizing fields whose expected close-pair defect tends to zero with the cutoff. We then screen one realization without creating new close pairs, and reflect it to obtain a periodic configuration. The periodic defect identity below converts its cutoff bound into a bound for the renormalized energy.

The screening fields need not be gradients. At that stage we preserve the divergence equation, obtain zero exterior normal flux, and bound the cutoff energy. After reflection, projection onto the canonical periodic gradient preserves the charges and decreases that energy. For cutoff estimates and compactness we temporarily allow integer multiplicities; the stationary-law lemma will rule out collisions before using the infimum over simple configurations. Let \(B_{\eta}\) be the ball of radius \(\eta\) centered at zero in \(\mathbb{R}^{2+k}\). The positive unit sphere measure is
\[
d \delta_{0}^{(\eta)}=\kappa^{-1}\left[-g^{\prime}(\eta)\right] w d \sigma_{\partial B_{\eta}}, \quad L f_{\eta}=\kappa\left(\delta_{0}-\delta_{0}^{(\eta)}\right)
\]
The measure \(\delta_{p}^{(\eta)}\) is its translate to \((p, 0)\). The sign is fixed by the decreasing kernel. Write \(\nu=\sum_{p} N_{p} \delta_{p}, \nu_{\eta}=\sum_{p} N_{p} \delta_{p}^{(\eta)}\), and \(N_{B}=\nu(B)\). Fix the geometric constants
\[
a_{0}=\frac{1}{4} \sqrt{\frac{2}{3}}, \quad a_{1}=4 \sqrt{2}, \quad \eta_{0}=\min \left\{\frac{1}{8}, \frac{a_{0}}{16}\right\} .
\]
These constants are independent of the cutoffs, the realization, \(\varepsilon\), and \(R\). Indeed, the planar subdivision in Petrache and Serfaty [26, Lemma 6.3] gives sidelengths in \(\left[\frac{1}{4} \widetilde{m}^{-1 / 2}, 4 \widetilde{m}^{-1 / 2}\right]\); for \(\widetilde{m} \in[1 / 2,3 / 2]\) this interval is contained in \(\left[a_{0}, a_{1}\right]\). Fix once and for all a dyadic auxiliary cutoff \(\eta^{\prime} \in\left(0, \eta_{0}\right)\) for the local count estimates, and include it among the cutoffs controlled by the stationary law. The cutoffs used for stationary approximation will run through dyadic values \(0<\eta<\eta^{\prime}\).

\section*{B. 1 Cutoff control and spatial density}

Lemma B. 2 (Cutoff control). For compatible gradients in the prescribed fixed- \(p\) class, allowing integer multiplicities, the cutoff limit \(\mathcal{W}(E)\) exists in \(\mathbb{R} \cup\{+\infty\}\). There is a constant \(C_{s}\) independent of the field such that
\[
-C_{s} \leq \mathcal{W}_{\eta}(E) \leq \mathcal{W}(E)+2 \kappa F_{\eta} \quad\left(0<\eta<\eta_{0}\right) .
\]
If \(Q_{\eta}(E, R)=O\left(R^{2}\right)\) at one fixed cutoff, \(Q_{\rho}(E, R)=O\left(R^{2}\right)\) holds at every fixed cutoff \(\rho\) and \(\nu\left(K_{R}\right) / R^{2} \rightarrow 1\). In particular, the infimum \(m\) in Proposition \(B .1\) is a finite real number.

Proof. Testing the smeared field equation against a nonnegative smooth function equal to one near all spheres centered in a fixed unit cell gives
\[
N_{B}^{2} \leq C_{B, \eta}\left(1+\int_{B^{\prime} \times[-h, h]^{k}} w\left|E_{\eta}\right|^{2}\right) .
\]
Here \(B^{\prime}\) and \(h\) are fixed enlargements. These enlargements have bounded overlap over a unit-cell tiling. Also
\[
\int w\left|\nabla\left(f_{\alpha}-f_{\eta}\right)\right|^{2}=\kappa[g(\alpha)-g(\eta)], \quad 0<\alpha<\eta .
\]
Consequently, if \(Q_{\alpha}(E, R)=O\left(R^{2}\right)\) at one fixed cutoff, then \(Q_{\eta}(E, R)=O\left(R^{2}\right)\) at every fixed cutoff: apply (B.1) to the finite-range difference \(\sum_{p} N_{p} \nabla\left(f_{\alpha}-f_{\eta}\right)(\cdot-p)\).

The smeared Gauss equation also gives \(\nu\left(K_{R}\right) / R^{2} \rightarrow 1\) whenever one cutoff has volume-order energy. For completeness, choose a lateral boundary at distance at most one from \(\partial K_{R}\) with squared flux energy \(O\left(R^{2}\right)\). For \(k=1\), choose height \(L \in[1, \sqrt{R}]\) with top and bottom squared energy \(O\left(R^{3 / 2}\right)\). Weighted Cauchy-Schwarz bounds the total flux by
\[
C L^{(\gamma+1) / 2} R^{3 / 2}+C L^{\gamma / 2} R^{7 / 4}=o\left(R^{2}\right),
\]
since \(-1<\gamma<1\) (for negative \(\gamma\), use \(L^{\gamma / 2} \leq 1\) ). The smeared count lies between the counts in squares whose sidelengths differ from \(R\) by a fixed constant. Applying these inequalities at the correspondingly shifted radii proves full-radius density convergence. In the logarithmic case only the lateral term is needed. This is the argument of Petrache and Serfaty [26, Lemma 2.1], with the actual flux in the weak equation.

Put \(S=\sum_{p} N_{p}\left(f_{\alpha}-f_{\eta}\right)(\cdot-p) \leq 0\). For a horizontal cutoff \(\chi\), integration by parts gives
\[
\begin{aligned}
\int \chi w\left(\left|E_{\eta}\right|^{2}-\left|E_{\alpha}\right|^{2}\right)= & \kappa \int \chi S\left(\nu_{\eta}+\nu_{\alpha}-2 \delta_{\mathbb{R}^{2}}\right) \\
& -\int S w\left(E_{\alpha}+E_{\eta}\right) \cdot \nabla \chi .
\end{aligned}
\]
Distinct-charge terms are nonpositive. An interior self term is \(-\kappa[g(\alpha)-g(\eta)] N_{p}^{2}\), bounded above by the same expression with \(N_{p}\) in place of \(N_{p}^{2}\). The background contributes at most \(2 \kappa F_{\eta}\) per particle. The commutator and transition terms are bounded by the sum of the two energies and the counts in a fixed-width shell, using (B.1).

To remove that shell, choose \(r_{j}\) realizing the \(\eta\)-limsup. Averaging both fixed-cutoff shell energies over \(t \in\left[r_{j}+b_{0}, r_{j}+\sqrt{r_{j}}\right]\), where \(b_{0}\) exceeds twice the shell width, gives a radius \(t_{j}\) at which their sum is \(O\left(r_{j}^{3 / 2}\right)=o\left(r_{j}^{2}\right)\). Since \(t_{j} / r_{j} \rightarrow 1\) and \(Q_{\eta}\) is nonnegative and increasing,
\[
\frac{Q_{\eta}\left(E, t_{j}\right)}{t_{j}^{2}} \geq \frac{r_{j}^{2}}{t_{j}^{2}} \frac{Q_{\eta}\left(E, r_{j}\right)}{r_{j}^{2}} .
\]
Thus these radii still realize the \(\eta\)-limsup. Only an upper limsup bound is needed for \(Q_{\alpha}\left(E, t_{j}\right) / t_{j}^{2}\). The count shell is \(o\left(t_{j}^{2}\right)\) by the density conclusion. Hence
\[
\mathcal{W}_{\eta}(E) \leq \mathcal{W}_{\alpha}(E)+2 \kappa F_{\eta}, \quad 0<\alpha<\eta<\eta_{0} .
\]
These selected radii suffice for the upper-limit comparison. Comparing with one fixed cutoff proves a uniform lower bound; then (B.2) proves existence of the full cutoff limit and
\[
-C_{s} \leq \mathcal{W}_{\eta}(E) \leq \mathcal{W}(E)+2 \kappa F_{\eta} .
\]
If every cutoff has infinite energy, the conclusion is immediate. These arguments also hold with integer multiplicities. A canonical unit-lattice field has finite renormalized value, so \(-\infty<m<\infty\). \(\square\)

\section*{B. 2 A minimizing stationary law and its close-pair defect}

The cutoff estimate does not exclude rare clusters. We now use translation averages to obtain a stationary law for which their contribution can be measured exactly. Fix the unit square \(Q=[-1 / 2,1 / 2)^{2}\) and a decreasing dyadic sequence \(\eta_{\ell} \downarrow 0\) beginning with \(\eta_{1}=\eta^{\prime}\). For distinct locations define the nonnegative kernel
\[
q_{\eta}(p-q)=f_{\eta}(p-q, 0)+\int f_{\eta}(X-(p, 0)) d \delta_{q}^{(\eta)}(X) .
\]

It vanishes when \(|p-q| \geq 2 \eta\). Anchor each ordered pair at its first point and define the measure
\[
\mu_{\eta}=\kappa \sum_{p \in \mathcal{C}}\left(\sum_{q \in \mathcal{C} \backslash\{p\}} q_{\eta}(p-q)\right) \delta_{p} .
\]

Lemma B. 3 (Stationary minimizers with vanishing defect). There is a horizontally stationary probability law \(P\) on compatible simple gradient fields in the fixed- \(p\) class, supported on \(\mathcal{W}(E)=m\). For the selected dyadic cutoffs, put
\[
a_{\eta}=\mathbb{E}_{P} \mathcal{W}_{\eta}(E), \quad D_{\eta}=\mathbb{E}_{P} \mu_{\eta}(Q) .
\]
Then \(a_{\eta} \rightarrow m\) and \(0 \leq D_{\eta} \leq m-a_{\eta}+2 \kappa F_{\eta} \rightarrow 0\). For each selected \(\eta\), one can choose a realization for which the spatial averages of every selected cutoff energy have finite limits, the density \(d_{\eta}=\lim _{R \rightarrow \infty} R^{-2} \mu_{\eta}\left(K_{R}\right)\) satisfies \(d_{\eta} \leq 2 D_{\eta}\), and, when \(k=1\), for every fixed \(\varepsilon>0\),
\[
\frac{1}{\varepsilon^{4} R^{2}} \int_{K_{R} \times\left\{|y|>\varepsilon^{2} R / 4\right\}} w|E|^{2} \longrightarrow 0 .
\]
Proof. Choose simple fields \(E^{j}\) with \(\mathcal{W}\left(E^{j}\right) \leq m+1 / j\). For each \(j\) choose one radius \(S_{j}\), with \(S_{j} / j \rightarrow \infty\), large enough that the upper limsup estimates for \(E^{j}\) hold simultaneously at \(\eta_{1}, \ldots, \eta_{j}\) on \(K_{S_{j}+2 j}\). This enlargement handles all observation windows contained in the centered exhaustion square \(K_{2 j}\). This is possible because there are only finitely many estimates at each stage. Let \(P_{j}\) be the law of \(\left(E^{j}(\cdot+(x, 0)), \nu_{j}(\cdot+x)\right)\) when \(x\) is uniform in \(K_{S_{j}}\). For the unit square \(Q\) fixed above, Tonelli's theorem and the enlargement by \(2 j\) give the limiting bounds
\[
\limsup _{j} \int \Gamma_{\eta_{\ell}} d P_{j} \leq m+2 \kappa F_{\eta_{\ell}}+\kappa g\left(\eta_{\ell}\right), \quad \Gamma_{\eta}(E)=\int_{Q \times \mathbb{R}^{k}} w\left|E_{\eta}\right|^{2} .
\]
The analogous bounds hold on every fixed base square.
Here are the compactness details. Use \(H_{\text {loc }}^{-r}\) for \(E\), with \(r>(2+k) / 2+1\), together with the vague topology for the positive charge measure. Bounded local \(L^{p}\) sets are relatively compact in the first space. Equation (B.1) bounds second moments of local counts. Weighted Hölder bounds \(E_{\eta}\) in local unweighted \(L^{p}\) when \(p<\min (2,2 / s)\); the singular correction belongs to local \(L^{p}\) when \(p<3 /(s+1)\). For the logarithm both requirements reduce to \(p<2\). Thus Markov's inequality and a countable exhaustion give tightness. Allow multiplicities in the resulting integer point measure.

On sets with bounded local counts, vague convergence identifies every fixed singular correction distributionally (indeed in the permitted local \(L^{p}\) topology). On bounded-energy subsequences, the truncated fields have weak \(L^{2}(w)\) limits, identified by that correction. It is this weighted convergence that passes the smeared divergence equation, since test gradients belong to \(L^{2}(w)\). Adding back the singular correction recovers the unsmeared equation; weighted Cauchy-Schwarz and the locally integrable singular flux give \(w E \in L_{\text {loc }}^{1}\). Distributional curl remains zero and the local \(L^{p}\) bounds persist, so the limit is a gradient in the prescribed class. These statements hold on compact sets of arbitrarily large probability, by a summable allocation of the Markov bounds. They therefore apply to the limiting law, not merely to a deterministic subsequence of configurations.

Weighted quadratic energy is lower semicontinuous in this topology. On a bounded cylinder this follows also from
\[
\int w|F|^{2}=\sup _{\psi \in C_{c}^{\infty}}\left(2\langle F, \psi\rangle-\int w^{-1}|\psi|^{2}\right) .
\]
Take the increasing supremum over cylinder heights for the full extension integral. Consequently a subsequential law \(P\) satisfies (B.4) with \(P\) in place of \(P_{j}\). At this point the limit law is supported
on compatible gradients and has the required energy bounds; it may still have multiple charges. It is horizontally stationary: for a fixed translation \(z\), the total variation discrepancy of an orbit law and its translate is at most \(\left|K_{S_{j}} \triangle\left(K_{S_{j}}+z\right)\right| / S_{j}^{2} \rightarrow 0\).

The \(L^{1}\) pointwise and mean ergodic theorems along tempered Følner sequences [21, Section 1], applied to the centered square sequence in \(\mathbb{Z}^{2}\), apply to each integrable observable \(\Gamma_{\eta_{\ell}}\). The tiled sums of this observable are exactly the raw energies on integer squares; positivity and nested squares extend the limits to every real radius. Each limit is the conditional expectation of its observable on the \(\mathbb{Z}^{2}\)-invariant sigma-algebra. It may depend on the realization; no ergodicity of \(P\) is assumed. Its expectation equals the mean of the observable. Thus, on one event of full probability for all selected cutoffs,
\[
a_{\eta_{\ell}}:=\mathbb{E}_{P} \mathcal{W}_{\eta_{\ell}}=\mathbb{E}_{P} \Gamma_{\eta_{\ell}}-\kappa g\left(\eta_{\ell}\right) \leq m+2 \kappa F_{\eta_{\ell}} .
\]
Fatou and the uniform lower bound give \(\mathbb{E}_{P} \mathcal{W} \leq m\). This does not yet use minimality, because the limit could have multiplicities. It shows that \(\mathcal{W}\) is finite and integrable. Equation (B.3) then gives dominated convergence \(a_{\eta_{\ell}} \rightarrow \mathbb{E}_{P} \mathcal{W}\).

Unit intensity and simplicity. The local count bound gives finite point intensity \(\rho\). In the logarithmic case the expected smeared PDE immediately gives \(\rho=1\) by horizontal stationarity. In the extension case, let \(b_{\eta}(y)=\mathbb{E}_{P}\left(E_{\eta}\right)_{y}\) and let \(\mu_{\eta, y}\) be the vertical probability marginal of one smeared charge. Jensen gives \(\int|y|^{\gamma}\left|b_{\eta}\right|^{2}<\infty\), and the mean PDE is
\[
-\partial_{y}\left(|y|^{\gamma} b_{\eta}\right)=\kappa\left(\rho \mu_{\eta, y}-\delta_{0}\right) .
\]
Outside \([-\eta, \eta]\) the weighted flux is constant on each tail. They must vanish, since \(\int_{1}^{\infty} y^{-\gamma} d y=\infty\). Integrating the equation proves \(\rho=1\).

For cutoffs \(0<\alpha<\eta\) from the selected dyadic sequence, put \(d=\sum_{p}\left(f_{\eta}-f_{\alpha}\right)(\cdot-p)\), counting labeled particles. Then
\[
w\left(\left|E_{\alpha}\right|^{2}-\left|E_{\eta}\right|^{2}\right)=\operatorname{div}\left[w d\left(E_{\alpha}+E_{\eta}\right)\right]+\kappa d\left(\nu_{\alpha}+\nu_{\eta}-2 \delta_{\mathbb{R}^{2}}\right) .
\]
At positive cutoffs the kernels in \(d\) are bounded and have finite range. The second count moment and Cauchy-Schwarz justify all local expected products. Test with a smooth horizontal function of integral one and, if needed, a vertical cutoff equal to one on \(|y| \leq \eta\). Stationarity annihilates the expected horizontal divergence; the vertical cutoff varies outside the support of \(d\). Separating self, distinct-labeled-pair, and background terms gives exactly
\[
D_{\alpha, \eta}=a_{\alpha}-a_{\eta}+2 \kappa\left(F_{\eta}-F_{\alpha}\right), \quad D_{\alpha, \eta} \geq 0 .
\]
Here \(D_{\alpha, \eta}\) is the ordered-pair intensity of the kernel
\[
\kappa \int\left(f_{\eta}-f_{\alpha}\right)(X-(p, 0))\left(d \delta_{q}^{(\alpha)}+d \delta_{q}^{(\eta)}\right)(X), \quad p \neq q \text { as labeled particles. }
\]
A coincident pair contributes \(\kappa[g(\alpha)-g(\eta)]\). If \(c_{\text {coll }}=\mathbb{E}_{P} \sum_{p \in Q} N_{p}\left(N_{p}-1\right)\), then
\[
0 \leq \kappa[g(\alpha)-g(\eta)] c_{\text {coll }} \leq D_{\alpha, \eta} .
\]
The right side stays bounded as \(\alpha \downarrow 0\), whereas \(g(\alpha) \rightarrow \infty\). Hence \(c_{\text {coll }}=0\); stationarity and a countable tiling show simplicity almost surely. Only now do we use \(\mathcal{W} \geq m\), proving \(\mathcal{W}=m\) almost surely and \(a_{\eta_{\ell}} \rightarrow m\).

We have obtained simple minimizing fields. The remaining task is to select one whose close pairs and vertical tail remain controlled during screening.

Vanishing defect and selection of a realization. Fatou in (B.6), with only \(\alpha \downarrow 0\), gives
\[
0 \leq D_{\eta}:=\kappa \mathbb{E}_{P} \sum_{p \in Q} \sum_{q \neq p} q_{\eta}(p-q) \leq m-a_{\eta}+2 \kappa F_{\eta} \longrightarrow 0 .
\]
The measure \(\mu_{\eta}\) thus has finite mean intensity \(D_{\eta}\). The ergodic theorem therefore gives its spatial density
\[
d_{\eta}(E)=\lim _{R \rightarrow \infty} \frac{\mu_{\eta}\left(K_{R}\right)}{R^{2}}, \quad \mathbb{E}_{P} d_{\eta}=D_{\eta}
\]
almost surely. For \(k=1\), apply the same ergodic theorem to the raw energy over each fixed integer height \(|y|>z>1\). These integrable observables decrease to zero, so their spatial densities decrease to zero almost surely. Intersect all the energy, tail, and selected defect events, a countable family of full-measure events. For each selected \(\eta\), choose a realization \((E, \mathcal{C})\) in this intersection with \(d_{\eta} \leq 2 D_{\eta}\); if \(D_{\eta}=0\), choose \(d_{\eta}=0\). This realization may depend on \(\eta\). For every fixed \(\varepsilon>0\), define
\[
e_{\varepsilon, R}:=\frac{1}{\varepsilon^{4} R^{2}} \int_{K_{R} \times\left\{|y|>\frac{1}{4} \varepsilon^{2} R\right\}} w|E|^{2} \longrightarrow 0 .
\]
The coefficient \(\frac{1}{4}\) in this threshold is fixed independently of the cutoffs and the realization. Indeed, compare the moving height with each fixed integer height and then let that fixed height tend to infinity. No uniform rate in \(\varepsilon\) is needed. \(\square\)

\section*{B. 3 Screening at a fixed cutoff}

We use the rectangular shell construction of Petrache and Serfaty [26, Section 6.2]. The next lemma records the precise input and output needed here; the proof supplies the local field equations and their constants in the present normalization.

Lemma B. 4 (Screening without new close pairs). Fix the auxiliary cutoff \(\eta^{\prime}\) chosen above and \(0<\eta<\eta^{\prime}\). Let \(E\) be a compatible simple gradient field for which
\[
M_{R, \rho}:=R^{-2} Q_{\rho}(E, R)
\]
has a finite limit for \(\rho=\eta, \eta^{\prime}\). If \(k=1\), suppose also that \(e_{\varepsilon, R}\) defined in (B.8) tends to zero for every fixed \(\varepsilon>0\); set \(e_{\varepsilon, R}=0\) if \(k=0\). For every \(0<\varepsilon<1 / 8\) and every sufficiently large integer \(R\), there are exactly \(R^{2}\) distinct points \(\widehat{\Lambda} \subset K_{R}\) and a field \(\widehat{E}\) with zero exterior normal flux satisfying
\[
-\operatorname{div}(w \widehat{E})=\kappa\left(\sum_{p \in \widehat{\Lambda}} \delta_{(p, 0)}-\mathbf{1}_{K_{R}} \delta_{\mathbb{R}^{2}}\right) .
\]
Its truncation has finite weighted energy and obeys
\[
\begin{aligned}
R^{-2} \int_{K_{R} \times \mathbb{R}^{k}} w\left|\widehat{E}_{\eta}\right|^{2} \leq & M_{R, \eta}+C_{s, \eta^{\prime}} \varepsilon(1+g(\eta))\left(1+M_{R, \eta}+M_{R, \eta^{\prime}}\right)+o_{R}(1) \\
& +C_{s} e_{\varepsilon, R} \varepsilon^{1+\min (2 \gamma, 0)}
\end{aligned}
\]
Every pair in \(\widehat{\Lambda}\) at distance below \(2 \eta\) is a retained pair of the original configuration in \(K_{R}\), and every point has distance at least \(a_{0} / 2\) from \(\partial K_{R}\). The field \(\widehat{E}\) need not be a gradient. All constants are independent of \(R\) and the realization; \(R\) is chosen after \(\eta^{\prime}, \eta\), the field, and \(\varepsilon\).

Proof. Keep the field and both cutoffs fixed. We first choose the inner cylinder where its truncated field is retained, then construct the shell and caps. Coarea supplies an inner rectangle \(K_{R}^{\prime}\) whose corresponding faces are at distances between \(\varepsilon R\) and \(2 \varepsilon R\) from the outer boundary, with
\[
\int_{\partial K_{R}^{\prime} \times \mathbb{R}^{k}} w\left|E_{\eta}\right|^{2} \leq C M_{R, \eta} \varepsilon^{-1} R, \quad \int_{\left(\partial K_{R}^{\prime}\right)_{b} \times \mathbb{R}^{k}} w\left|E_{\eta^{\prime}}\right|^{2} \leq C M_{R, \eta^{\prime}} \varepsilon^{-1} R,
\]
where \(b\) is a fixed sufficiently large shell width and \(M_{R, \rho}=R^{-2} Q_{\rho}(E, R)\). For \(k=1\), choose \(\ell \in\left[\frac{1}{2} \varepsilon^{2} R, \varepsilon^{2} R\right]\). Such a height with the required trace bound exists because
\[
\begin{aligned}
\int_{\frac{1}{2} \varepsilon^{2} R}^{\varepsilon^{2} R}\left(\int_{K_{R}^{\prime} \times\{ \pm t\}} w|E|^{2}\right) d t & \leq \int_{K_{R} \times\left\{|y|>\frac{1}{4} \varepsilon^{2} R\right\}} w|E|^{2} \\
& =\varepsilon^{4} R^{2} e_{\varepsilon, R}
\end{aligned}
\]
Dividing by the interval length \(\frac{1}{2} \varepsilon^{2} R\) gives
\[
\int_{K_{R}^{\prime} \times\{ \pm \ell\}} w|E|^{2} \leq 2 \varepsilon^{2} R e_{\varepsilon, R} .
\]
For \(k=0\), retain the choice \(\ell=\varepsilon^{2} R\). In both cases \(R\) is then taken large enough that \(\ell>2 \sqrt{2}\). The fixed-cutoff energy limits bound both \(M\) 's as \(R \rightarrow \infty\).

Let \(D_{0}=K_{R}^{\prime} \times[-\ell, \ell]^{k}, A_{\mathrm{sh}}=\left|K_{R}\right|-\left|K_{R}^{\prime}\right|\), and, when \(k=1\), let \(T_{ \pm}\)be the outward weighted flux of the old field through the top and bottom of \(D_{0}\). The cap constants must be
\[
C^{ \pm}=-\frac{T_{ \pm}}{A_{\mathrm{sh}} \ell^{\gamma}} .
\]
They impose separate compatibility in the disconnected upper and lower caps \(K_{R} \times(\ell, R)\) and \(K_{R} \times(-R,-\ell)\). For \(k=0\) all \(T_{ \pm}, C^{ \pm}\)and cap terms are omitted. Let \(\Lambda_{0}=\left\{p \in \mathcal{C}: \operatorname{dist}\left(p, \partial K_{R}^{\prime}\right) \leq \eta\right\}\) be the retained crossing centers and \(\rho_{0}=\sum_{p \in \Lambda_{0}} N_{p} \delta_{p}^{(\eta)}\) their full smeared measure. The retained old centers are \(\Lambda_{\text {old }}=\left(\mathcal{C} \cap K_{R}^{\prime}\right) \cup \Lambda_{0} ; N_{\text {old }}\) counts all of them, including multiplicity if present. All pieces assembled below are finite-energy components of the truncated field. In particular the new-charge component uses smeared sources; the point singularities are restored only after the pieces have been assembled. On a shell cell \(H_{i}\), denote the old side flux by \(B_{i}=\int_{\left(\partial K_{R}^{\prime} \cap \partial H_{i}\right) \times[-\ell, \ell]^{k}} w E_{\eta} \cdot \nu_{0}\), where \(\nu_{0}\) points outward from \(D_{0}\). The truncated shell field is the sum of five components, constructed below:

\begin{tabular}[t]{|l|l|}
\hline Field & Role in the shell \\
\hline \(E_{\text {cross }}\) & Complete the retained smeared charges across the inner boundary. \\
\hline \(E_{\text {vert }}\) & Match the upper and lower cap data. \\
\hline \(E_{\text {side }}\) & Match the old lateral flux and the ideal background density. \\
\hline \(E_{\text {round }}\) & Correct the density when cell masses are rounded to integers. \\
\hline \(E_{\text {new }}\) & Place new smeared charges against the rounded background. \\
\hline
\end{tabular}
For \(k=0, E_{\text {vert }}=0\) and there are no caps. We use two independent fixed partitions of the shell, so that corner completion and integer charge counts do not require moving its faces.

For the large cells, include the coordinates of every inner and outer face as breakpoints in each coordinate axis. Subdivide each resulting interval into lengths in \([\ell, 2 \ell]\), and remove the product cells inside \(K_{R}^{\prime}\). The remaining rectangles \(H_{i}\) form a connected annular grid. Adjacent rectangles share full edges of length at least \(\ell\), and there are \(O_{\varepsilon}(1)\) rectangles at fixed \(\varepsilon\). All the one-dimensional intervals exceed \(\ell\) for sufficiently large \(R\) and the chosen small \(\varepsilon\).

We spell out the field estimates needed in this construction. First consider a fixed cell \(\Omega=\) \(S \times[-1,1]^{k}\), where \(S\) is a rectangle with sidelengths in \([1,2]\); when \(k=0\), take \(\Omega=S\). Suppose the cell carries a restriction \(\nu\) of smeared charges, of total mass \(Q\). A constant outward normal component \(b_{F}\) on a chosen lateral face \(F\) is compatible with \(L h=\kappa \nu\) precisely when
\[
b_{F} \int_{F} w=-\kappa Q .
\]
Use the representative \(u\) of weighted cell mean zero; compatibility allows this choice because the Neumann functional annihilates constants. The weighted Poincaré and trace estimates on these cells can be seen directly. Apply ordinary Poincaré and trace in the horizontal variables, then integrate against \(|y|^{\gamma}\). In the vertical variable use
\[
|v(y)-v(z)|^{2} \leq\left(\int_{-1}^{1}|t|^{\gamma}\left|v^{\prime}(t)\right|^{2} d t\right)\left(\int_{-1}^{1}|t|^{-\gamma} d t\right) .
\]
Both \(w\) and \(w^{-1}\) are integrable on this interval because \(-1<\gamma<1\). Averaging this inequality proves weighted Poincaré and the trace bound at \(y=0\); horizontal trace gives the lateral-face bound. The constants are uniform over the stated sidelengths.

For the extension, reflect across the coordinate faces of the base rectangle \(S\), which preserves \(w\). If \(k=1\), extend in \(y\) only to \([-3 / 2,3 / 2]\), reflecting each added collar into \(1 / 2<|y|<1\), where the original and reflected weights are comparable. Multiply by a smooth cutoff equal to one on \(\Omega\) and supported in this fixed enlargement. Poincaré controls the term \(u \nabla \chi\) from that multiplication, giving an extension \(T u\) with
\[
\|\nabla T u\|_{L^{2}(w)} \leq C_{\gamma}\|\nabla u\|_{L^{2}(w ; \Omega)} .
\]
When \(k=0\), the same construction uses only the horizontal reflections.
Put \(g_{\eta}=g-f_{\eta}\), the fundamental solution capped at \(g(\eta)\). The retained centers contributing to this cell lie in a fixed enlargement of it. On the support of \(T u\), radial integration of the fundamental solution's flux gives
\[
\int_{\operatorname{supp}(T u)} w\left|\nabla g_{\eta}(X-(p, 0))\right|^{2} d X \leq C_{s}(1+g(\eta)) .
\]
For \(s>0\) the full-space integral is \(\kappa g(\eta)\); for the logarithm the integral over a ball of fixed radius is \(\kappa \log (1 / \eta)+O(1)\). Only this local integral is used. Positivity of the smearing measure then gives
\[
\left|\int_{\Omega} u d \delta_{p}^{(\eta)}\right| \leq \int|T u| d \delta_{p}^{(\eta)}=\kappa^{-1}\left|\int w \nabla g_{\eta}(\cdot-p) \cdot \nabla\right| T u| | \leq C \sqrt{1+g(\eta)}\|\nabla u\|_{L^{2}(w)} .
\]
The Neumann functional annihilates constants. Lax-Milgram therefore gives energy at most \(C N^{2}(1+g(\eta))\) when at most \(N\) labeled charges contribute and the sum of the absolute prescribed face fluxes is at most \(C \kappa N\). The same proof allows several constant face data whose total is \(-\kappa Q\) : apply the trace bound to each face. This proves the local estimate needed from Petrache and Serfaty [26, Lemma 6.6], with the outward flux fixed by \(L h=\kappa \nu\).

For crossing-charge completion, form a separate tensor grid with sidelengths in [1,2], again containing all inner and outer face coordinates. Restrict \(\rho_{0}\) to its exterior cells times \([-1,1]^{k}\). Its exterior support lies within distance \(2 \eta\) of \(\partial K_{R}^{\prime}\). With \(2 \eta<1 / 2\), every such cell either lies in the first layer outside exactly one inner coordinate face, and shares a full face with \(K_{R}^{\prime}\), or is one of the four diagonal corner cells. Route each corner cell to an adjacent first-layer cell through their full shared face. These are trees of uniformly bounded size; cells not receiving a corner contribution are single-cell trees.

All face data in the following construction are constant normal derivatives: a prescribed integrated weighted flux \(F_{0}\) means the value \(F_{0} / \int_{F} w\) on that face. On a leaf, prescribe outward weighted flux \(-\kappa\) times its restricted source mass through the face leading to the root. At a root, prescribe the opposite incoming flux through each child face, and export \(-\kappa\) times the total tree mass through its full inner face. All other face data are zero. More generally the outgoing flux of a tree vertex is \(-\kappa\) times the mass in its subtree. The sum of its outward fluxes is exactly \(-\kappa\) times its own source mass, so the cell problems are compatible. Internal normal fluxes cancel. This gives one global completion field \(E_{\text {cross }}\) with source \(\kappa \rho_{0}\) on the exterior part, and a nonnegative outlet density
\[
j=-E_{\text {cross }} \cdot \nu_{\text {shell }}=\sum_{F \text { outlet }} \mathbf{1}_{F} \frac{\kappa Q_{F}}{\int_{F} w} \quad \text { on the inner shell boundary. }
\]
Here \(Q_{F}\) is the total tree mass and \(\nu_{\text {shell }}=-\nu_{0}\). Figure 3 shows the local corner relay.
The completion field is not cut at the boundaries of the large cells \(H_{i}\); thus no trace on an arbitrary such cut is required. The local count estimate and bounded overlap of the unit trees give
\[
\int w\left|E_{\text {cross }}\right|^{2} \leq C(1+g(\eta)) \sum_{\text {trees }} N_{\text {tree }}^{2}, \quad \int_{\partial K_{R}^{\prime} \times \mathbb{R}^{k}} w j^{2} \leq C \sum_{\text {trees }} N_{\text {tree }}^{2} \leq C\left(1+M_{R, \eta^{\prime}}\right) \varepsilon^{-1} R .
\]
The additive 1 in the count-square bound is required.
The crossing field now completes every retained smeared charge and provides its actual outlet flux on the inner boundary. We next balance that flux against the background, then choose an integer number of new particles.

For each large cell set \(Q_{i}=\int_{\left(\partial K_{R}^{\prime} \cap \partial H_{i}\right) \times[-\ell, \ell]^{k}} w j\), its actual inner-face outlet flux. This need not equal the restricted source mass \(\kappa \rho_{0}\left(H_{i} \times[-\ell, \ell]^{k}\right)\), because the completion field may transport that source across a large-cell boundary. Define the ideal density by
\[
\kappa\left(m_{i}-1\right)\left|H_{i}\right|=B_{i}-\ell^{\gamma}\left(C^{+}+C^{-}\right)\left|H_{i}\right|-Q_{i} .
\]
Since \(\sum_{i} Q_{i}=\kappa \rho_{0}\left(D_{0}^{c}\right)\), Gauss' equation and (B.9) give \(\sum_{i} m_{i}\left|H_{i}\right|=R^{2}-N_{\text {old }}=: N_{\text {new }} \in \mathbb{N}\). At fixed parameters the lateral-flux, cap-flux and outlet bounds make \(\max _{i}\left|m_{i}-1\right| \rightarrow 0\) as \(R \rightarrow \infty\); choose this maximum below 1/4. For example the outlet term divided by \(\left|H_{i}\right|\) is bounded by \(C\left(1+M_{R, \eta^{\prime}}\right) \varepsilon^{-5} R^{-1}\).

Set \(r_{i}=m_{i}\left|H_{i}\right|\). Round the \(r_{i}\) down, and increase the required number of entries by one, obtaining integers \(n_{i}\) with \(\sum_{i} n_{i}=N_{\text {new }}\) and \(\left|n_{i}-r_{i}\right| \leq 1\). Put \(\widetilde{m}_{i}=n_{i} /\left|H_{i}\right|\). For large \(R\) these densities lie in [1/2, 3/2]. To compensate this rounding, write \(\delta_{i}=n_{i}-r_{i}\), whose sum is zero, and choose a rooted spanning tree of the large-cell adjacency graph. On the face from a child cell \(i\) to its parent prescribe outward weighted flux \(-\kappa \sum_{a}\) in the subtree of \(i \delta_{a}\), with opposite flux on the adjacent cell. The total outward flux of cell \(i\) is \(-\kappa \delta_{i}\). There is therefore a compatible Neumann field \(E_{\text {round }, i}\) with source \(\kappa \delta_{i}\left|H_{i}\right|^{-1} \delta_{\mathbb{R}^{2}}\), these face fluxes, and zero flux on all other faces, including the caps. The paired fluxes make the union \(E_{\text {round }}\) a global field. It has no flux through the inner or outer shell boundary. After dilation by \(\ell\), weighted trace and Poincaré on rectangles of bounded aspect ratio give
\[
\int w\left|E_{\text {round }}\right|^{2} \leq \begin{cases}C_{s, \varepsilon} \ell^{-s}, & s>0 \\ C_{\varepsilon}, & s=0 .\end{cases}
\]
Indeed there are \(O_{\varepsilon}(1)\) cells and each tree flux is \(O_{\varepsilon}(1)\); the unit-scale variational problem has bounded energy, and dilation scales it by \(\ell^{-s}\) for Riesz kernels and by one for the logarithm. This is \(o\left(R^{2}\right)\) at fixed parameters. For sufficiently large \(R\), every sidelength of \(H_{i}\) is at least

\begin{figure}
\includegraphics[alt={},max width=\textwidth]{https://cdn.mathpix.com/cropped/6e39b838-2765-4323-b197-c739a39086c3-57.jpg?height=541&width=542&top_left_y=246&top_left_x=790}
\captionsetup{labelformat=empty}
\caption{Figure 3: Auxiliary-cell routing near an inner corner (base-plane view). The corner cell has no full face on \(K_{R}^{\prime}\), so its restricted smeared mass \(Q_{\mathrm{d}}\) is routed to the side root, whose own restricted mass is \(Q_{\mathrm{r}}\). The arrows indicate mass routing. On each outgoing face, the assigned integrated outward flux is \(-\kappa\) times the indicated mass; the internal face fluxes cancel. One retained center and the section of its \(\eta\)-ball are illustrated. These auxiliary cells are independent of the large cells \(H_{i}\) and of the rectangles used for new particles. The completion field \(E_{\text {cross }}\) is added to the other shell fields.}
\end{figure}
\(\ell>2 \sqrt{2} \geq 2 \widetilde{m}_{i}^{-1 / 2}\), and \(\widetilde{m}_{i}\left|H_{i}\right|=n_{i} \in \mathbb{N}\). Thus Petrache and Serfaty [26, Lemma 6.3] partitions \(H_{i}\) into \(n_{i}\) rectangles of area \(1 / \widetilde{m}_{i}\), with every sidelength in
\[
\left[\frac{1}{4} \widetilde{m}_{i}^{-1 / 2}, 4 \widetilde{m}_{i}^{-1 / 2}\right] \subset\left[a_{0}, a_{1}\right] .
\]
In particular, the lower bound \(a_{0}\) fixed at the start applies to every new-charge rectangle, independently of all later choices.

The vertical correction on each shell cell is the gradient of
\[
h_{2}(y)=\frac{\ell^{\gamma}}{1-\gamma} \begin{cases}C^{+} y^{1-\gamma}, & y \geq 0, \\ C^{-}|y|^{1-\gamma}, & y \leq 0 .\end{cases}
\]
It has source \(-\ell^{\gamma}\left(C^{+}+C^{-}\right) \delta_{\mathbb{R}^{2}}\). The side-flux correction has the opposite cap source plus \(\kappa\left(m_{i}-1\right) \delta_{\mathbb{R}^{2}}\) and datum \(-E_{\eta} \cdot \nu_{0}+j\) on the inner side, with zero data elsewhere. Equation (B.10) is exactly its compatibility.

The large-cell estimate used for this correction is as follows. Let \(H\) have sidelengths in \([\ell, 2 \ell]\), set \(\Omega=H \times[-\ell, \ell]\) and \(\Sigma=\partial H \times[-\ell, \ell]\), and let \(-1<\gamma<1\). For a constant \(a\) and \(b \in L^{2}\left(\Sigma,|y|^{\gamma}\right)\) satisfying
\[
a|H|=-\int_{\Sigma}|y|^{\gamma} b,
\]
the weak Neumann problem
\[
-\operatorname{div}\left(|y|^{\gamma} \nabla h\right)=a \delta_{\mathbb{R}^{2}} \quad \text { in } \Omega, \quad \partial_{\nu} h=b \quad \text { on } \Sigma, \quad \partial_{\nu} h=0 \quad \text { on } H \times\{ \pm \ell\}
\]
has a solution modulo constants and obeys
\[
\int_{\Omega}|y|^{\gamma}|\nabla h|^{2} \leq C_{\gamma}\left(a^{2} \ell^{3-\gamma}+\ell \int_{\Sigma}|y|^{\gamma}|b|^{2}\right) \leq C_{\gamma} \ell \int_{\Sigma}|y|^{\gamma}|b|^{2} .
\]

The constants depend only on \(\gamma\) and the stated aspect-ratio bounds. To see the scaling, choose the weighted-mean-zero representative. Weighted Poincaré and the one-dimensional trace inequalities, after dilation by \(\ell\), give
\[
\int_{H}|h(x, 0)|^{2} \leq C_{\gamma} \ell^{1-\gamma} \int_{\Omega}|y|^{\gamma}|\nabla h|^{2}, \quad \int_{\Sigma}|y|^{\gamma}|h|^{2} \leq C_{\gamma} \ell \int_{\Omega}|y|^{\gamma}|\nabla h|^{2} .
\]
Testing the weak equation gives the first inequality in (B.11). Compatibility, \(|H| \asymp \ell^{2}\), and \(\int_{\Sigma}|y|^{\gamma} \asymp \ell^{\gamma+2}\) give \(a^{2} \ell^{3-\gamma} \leq C_{\gamma} \ell \int_{\Sigma}|y|^{\gamma}|b|^{2}\), which proves the second. This is the constant-source case of Petrache and Serfaty [26, Lemma 6.4], with the source coefficient written explicitly. For the logarithm use \(\Omega=H,-\Delta h=a\), and \(\partial_{\nu} h=b\) on \(\partial H\); ordinary Poincaré, trace, and compatibility give the same final bound \(C \ell \int_{\partial H}|b|^{2}\).

For the side field on \(H_{i}\), take
\[
a_{i}=\kappa\left(m_{i}-1\right)+\ell^{\gamma}\left(C^{+}+C^{-}\right), \quad b_{i}=-E_{\eta} \cdot \nu_{0}+j \quad \text { on its inner face },
\]
with \(b_{i}=0\) on its other lateral faces. The cap term is omitted when \(k=0\). The density equation gives \(a_{i}\left|H_{i}\right|=B_{i}-Q_{i}=-\int_{\Sigma_{i}} w b_{i}\) exactly, so the cap contribution to the constant source is included in the compatibility estimate. The inner faces partition the old lateral boundary. Consequently the old-field coarea bound and the outlet bound yield
\[
\begin{aligned}
\int w\left|E_{\text {side }}\right|^{2} & \leq C_{s} \ell \sum_{i} \int_{\Sigma_{i}} w\left|b_{i}\right|^{2} \\
& \leq C_{s} \ell\left(\int_{\partial K_{R}^{\prime} \times[-\ell, \ell]} w\left|E_{\eta}\right|^{2}+\int_{\partial K_{R}^{\prime} \times \mathbb{R}^{k}} w j^{2}\right) \\
& \leq C_{s, \eta^{\prime}}\left(\varepsilon^{2} R\right)\left(\varepsilon^{-1} R\right)\left(M_{R, \eta}+1+M_{R, \eta^{\prime}}\right) \\
& =C_{s, \eta^{\prime}} \varepsilon R^{2}\left(M_{R, \eta}+1+M_{R, \eta^{\prime}}\right) .
\end{aligned}
\]
Here \(\Sigma_{i}=\partial H_{i} \times[-\ell, \ell]^{k}\). This calculation supplies the length factor in the side-field row of the shell-energy estimate. Its constant may depend on the single fixed auxiliary cutoff \(\eta^{\prime}\), but not on \(\eta\), \(\varepsilon, R\), or the realization.

Finally, let \(S \subset H_{i}\) be one of the area- \(1 / \widetilde{m}_{i}\) rectangles, with barycenter \(p\), and work on the fixed cylinder \(\Omega_{S}=S \times(-1,1)^{k}\) (or \(\Omega_{S}=S\) when \(k=0\) ). Take the \(\eta\)-truncation of the neutral Neumann field with source \(\kappa\left(\delta_{(p, 0)}-\widetilde{m}_{i} \mathbf{1}_{S} \delta_{\mathbb{R}^{2}}\right)\) and zero normal component on its entire boundary. The truncated source is \(\kappa\left(\delta_{p}^{(\eta)}-\widetilde{m}_{i} \mathbf{1}_{S} \delta_{\mathbb{R}^{2}}\right)\). Extend this truncated field by zero into \(H_{i} \times[-\ell, \ell]^{k}\) and the shell. The sidelength bounds \(\left[a_{0}, a_{1}\right]\), fixed height, and \(\eta<a_{0} / 16\) keep the charge uniformly away from the cell boundary. To verify its energy, write the point-source potential as \(g(\cdot-(p, 0))+v\). The correction solves
\[
L v=-\kappa \widetilde{m}_{i} \mathbf{1}_{S} \delta_{\mathbb{R}^{2}}, \quad \partial_{\nu} v=-\partial_{\nu} g(\cdot-(p, 0)) \quad \text { on } \partial \Omega_{S} .
\]
The weighted trace and Poincaré estimates give a uniform bound on \(\int_{\Omega_{S}} w|\nabla v|^{2}\); no smoothness across \(y=0\) is needed. Test this compatible weak equation against \(g_{\eta}(\cdot-(p, 0))\). The resulting plane integral is uniformly bounded because \(s<2\), and the boundary terms are uniformly bounded by the clearance from the pole. Hence \(\int_{\Omega_{S}} w \nabla v \cdot \nabla g_{\eta}=O_{s}(1)\). The capped fundamental solution itself has energy \(\kappa g(\eta)+O_{s}(1)\) in \(\Omega_{S}\), so the truncated cell field has the same energy, uniformly over
the allowed rectangles. In addition to the preceding \(o\left(R^{2}\right)\) bound for \(E_{\text {round }}\), the shell fields satisfy
\[
\begin{aligned}
\int w\left|E_{\mathrm{cross}}\right|^{2} & \leq C(1+g(\eta))\left(1+M_{R, \eta^{\prime}}\right) \varepsilon^{-1} R, \\
\int w\left|E_{\mathrm{vert}}\right|^{2} & \leq C e_{\varepsilon, R} \varepsilon^{3} R^{2}, \\
\int w\left|E_{\mathrm{side}}\right|^{2} & \leq C_{s, \eta^{\prime}} \varepsilon\left(M_{R, \eta}+1+M_{R, \eta^{\prime}}\right) R^{2}, \\
\int w\left|E_{\mathrm{new}}\right|^{2} & \leq C(1+g(\eta)) N_{\mathrm{new}},
\end{aligned}
\]
where \(N_{\text {new }}=O\left(\varepsilon R^{2}\right)+o\left(R^{2}\right)\) at fixed parameters. The first bound uses the sum of squared tree counts; the third uses the weighted rectangle trace estimate with height \(\ell\). Write \(\nu_{\text {new }, \eta}=\sum_{p \text { new }} \delta_{p}^{(\eta)}\). The five shell fields have combined source
\[
\kappa \rho_{0}-\ell^{\gamma}\left(C^{+}+C^{-}\right) \delta_{\mathbb{R}^{2}}+\left[\kappa\left(m_{i}-1\right)+\ell^{\gamma}\left(C^{+}+C^{-}\right)\right] \delta_{\mathbb{R}^{2}}+\kappa\left(\widetilde{m}_{i}-m_{i}\right) \delta_{\mathbb{R}^{2}}+\kappa\left(\nu_{\text {new, } \eta}-\widetilde{m}_{i} \delta_{\mathbb{R}^{2}}\right),
\]
which is \(\kappa\left(\rho_{0}+\nu_{\text {new }, \eta}-\delta_{\mathbb{R}^{2}}\right)\). On the inner shell boundary the crossing and side data sum to \(-j+\left(-E_{\eta} \cdot \nu_{0}+j\right)=-E_{\eta} \cdot \nu_{0}\). The rounding field has zero inner data and paired internal data; the completion field remains global across the large-cell boundaries. Thus all interface fluxes cancel. We sum squared energies only in the shell, where a fixed factor of five is harmless. The old field inside \(D_{0}\) is retained exactly, with coefficient one in the energy bound; no global factor multiplying its energy is introduced.

The shell now has the required source and lateral flux. It remains to close the two vertical ends without changing these sources.

The upper and lower weighted harmonic caps are solved separately. On the inner horizontal face of the upper or lower cap, prescribe the outward normal derivative \(-E_{\eta}(x, \pm \ell) \cdot\left( \pm e_{y}\right)\) for \(x \in K_{R}^{\prime}\), and \(-C^{ \pm}\)for \(x \in K_{R} \backslash K_{R}^{\prime}\); here \(e_{y}\) is the positive vertical unit vector. Prescribe zero normal derivative on every other face. By (B.9), the weighted integral of these data is \(-T_{ \pm}-A_{\mathrm{sh}} \ell^{\gamma} C^{ \pm}=0\), so each cap problem is compatible. If \(u\) is adjusted by its ordinary mean on one cap, ordinary trace and Poincaré, followed by weight comparison, give
\[
\int_{K_{R} \times\{\ell\}} w|u|^{2} \leq C R \max \left\{1,(\ell / R)^{\gamma}\right\} \int_{\text {cap }} w|\nabla u|^{2} .
\]
Testing the compatible cap problem yields total cap energy at most
\[
C e_{\varepsilon, R} \varepsilon^{1+\min (2 \gamma, 0)} R^{2} .
\]
The extra factor for \(\gamma<0\) is retained. It vanishes at fixed \(\varepsilon\) by (B.8). There are no cap terms for \(k=0\).

Retain \(E_{\eta}\) in \(D_{0}\), use the sum of the five finite-energy components in the shell, and use the two harmonic cap fields above and below. Extend this assembled field \(\widehat{F}_{\eta}\) by zero past the outer square and the cap heights. It has zero exterior normal flux and source \(\kappa\left(\sum_{p \in \widehat{\Lambda}} \delta_{p}^{(\eta)}-\mathbf{1}_{K_{R}} \delta_{\mathbb{R}^{2}}\right)\), where \(\widehat{\Lambda}\) consists of the retained old and new barycenter charges, exactly \(R^{2}\) points. Now define
\[
\widehat{E}=\widehat{F}_{\eta}+\sum_{p \in \widehat{\Lambda}} \nabla f_{\eta}(\cdot-(p, 0)) .
\]
The singular corrections lie inside the outer square by its clearance. Thus \(\widehat{E}_{\eta}=\widehat{F}_{\eta}\) exactly, and the fundamental-solution identity proves the required unsmeared divergence equation, with zero
exterior normal flux. At fixed cutoffs the preceding bounds give
\[
\begin{aligned}
R^{-2} \int_{K_{R} \times \mathbb{R}^{k}} w\left|\widehat{E}_{\eta}\right|^{2} \leq & M_{R, \eta}+C_{s, \eta^{\prime}} \varepsilon(1+g(\eta))\left(1+M_{R, \eta}+M_{R, \eta^{\prime}}\right)+o_{R}(1) \\
& +C_{s} e_{\varepsilon, R} \varepsilon^{1+\min (2 \gamma, 0)}
\end{aligned}
\]
Here \(R\) is chosen after \(\eta, \eta^{\prime}, \varepsilon\). For example, the count estimate is controlled once \(R \gg\left(1+M_{R, \eta^{\prime}}\right) \varepsilon^{-5}\).
Every new barycenter is at least \(a_{0} / 2\) from each face of its rectangle. Retained old points lie inside \(K_{R}^{\prime}\) or within \(\eta\) of its boundary. Since \(\eta<\eta_{0} \leq a_{0} / 16\) was fixed before the realization was selected, every new-old distance is at least \(a_{0} / 2-\eta>2 \eta\). Choose the integer radius large enough that \(\varepsilon R-\eta \geq a_{0} / 2\); this gives the same clearance at the outer boundary and hence at every reflected seam. New-new distances and all reflection-seam distances exceed \(2 \eta\). Thus every close pair after screening was already an old close pair. \(\square\)

\section*{B. 4 Reflection, projection, and removal of the cutoff}

Proof of Proposition B.1. Lemma B. 2 proves existence and the uniform lower bound of the cutoff limit, as well as finiteness of \(m\). To approximate \(m\), choose a selected dyadic cutoff \(\eta\) and a realization supplied by Lemma B.3. Apply Lemma B. 4 after choosing \(\varepsilon\), and then choose its integer radius \(R\). We now convert that screened field into a canonical periodic gradient and estimate its energy after removing the cutoff.

Reflect the screened square in both coordinate directions and repeat with period \(2 R \mathbb{Z}^{2}\). The reflected vector components have matching zero normal flux, so there are no interface charges. The period cell has \(4 R^{2}\) points and area \(4 R^{2}\). Reflection multiplies both energy and defect by four. The nonnegative defect of the resulting configuration is at most the old anchored defect in \(K_{R}\), divided by \(R^{2}\), and hence tends to at most \(d_{\eta}(E) \leq 2 D_{\eta}\).

Write \(E^{\text {per }}\) for the reflected field, which need not be curl free, and let \(E^{\text {can }}\) be the canonical periodic gradient with exactly its charges and background. At fixed cutoff, \(D=E^{\text {per }}-E^{\text {can }}=E_{\eta}^{\text {per }}-E_{\eta}^{\text {can }}\) belongs to \(L^{2}(w)\) on the full period cylinder and has zero weighted divergence. Test against the canonical truncated potential, with vertical cutoffs tending to infinity; its nonconstant Fourier modes decay vertically and its zero mode has compactly supported derivative. The cross term vanishes, so
\[
\int_{T \times \mathbb{R}^{k}} w\left|E_{\eta}^{\text {per }}\right|^{2}=\int_{T \times \mathbb{R}^{k}} w\left|E_{\eta}^{\text {can }}\right|^{2}+\int_{T \times \mathbb{R}^{k}} w|D|^{2} .
\]
Canonical projection therefore decreases the cutoff energy and leaves the configuration defect unchanged. It also returns to the prescribed admissible class. For \(s>0\), finite truncated \(L^{2}(w)\) energy gives local unweighted \(L^{p}\) by weighted Hölder when \(p<\min (2,2 / s)\), and each of the finitely many local singular corrections belongs to \(L^{p}\) when \(p<3 /(s+1)\). For the logarithm both bounds reduce to \(p<2\). Weighted Cauchy-Schwarz and the locally integrable singular flux give \(w E^{\text {can }} \in L_{\text {loc }}^{1}\). Thus the canonical gradient is a member of \(\mathcal{A}_{1}\) with the exponent fixed at the beginning, even though the intermediate screened field was not required to be a gradient.

For a finite simple periodic configuration, integrate (B.5) over its period cell and let the auxiliary cutoff tend to zero. This gives
\[
V(\mathcal{C})-\mathcal{W}_{\eta}\left(E_{\mathcal{C}}^{\text {can }}\right)=\frac{\kappa}{|T|} \sum_{p \in T} \sum_{q \neq p} q_{\eta}(p-q)-2 \kappa F_{\eta} .
\]
The second sum includes periodic images; the self image at zero is the only omitted particle.

Keep the auxiliary cutoff \(\eta^{\prime}\) fixed at its initial value as \(\eta\) tends to zero. For each selected \(\eta\), take the realization chosen above, and choose \(\varepsilon\) so the middle term of (B.12) is as small as desired; then choose an arbitrarily large integer \(R\) so that all energy and defect limits, the moving-tail estimate, the size conditions, and the seam clearance hold simultaneously. Subtract \(\kappa g(\eta)\), project canonically, and apply (B.13). Equations (B.3) and (B.7) give
\[
V\left(\mathcal{C}_{\eta, R}\right) \leq m+2 \kappa F_{\eta}+o(1)+2 D_{\eta}-2 \kappa F_{\eta}=m+2 D_{\eta}+o(1) .
\]
Let the chosen cutoffs tend to zero, taking the screening thickness and integer radius in that order for each cutoff. The canonical periodic gradients belong to \(\mathcal{A}_{1}\), so their values are also at least \(m\). This proves the asserted cubic minimizing sequence. Every use of the box limit preceded removal of the cutoff; no interchange of the two limits has been made. \(\square\)

\section*{C An alternative rational verification procedure}

This appendix proves a conditional alternative to the exact-array interval verification used in Proposition 3.3. If the rational procedure below passes the stronger tables of Section 3, its roundoff allowances leave the exact quadrature arrays within the proposition's looser bounds. The complete floor-rounded matrix procedure is not executed by the supplied programs; the selected finite certificate uses direct Arb enclosures of the exact arrays.

We use \(\epsilon=10^{-80}\) and the decimal brackets \(p_{*}, b_{*}\) from (A.1) in Appendix A. We first define the rounding and prove its error bounds. The complete listings then specify each finite loop, keeping all arithmetic not explicitly rounded exact.

\section*{C. 1 Componentwise rounding and its error}

For real \(x\), let \(R(x)=\epsilon\lfloor x / \epsilon\rfloor\). Apply \(R\) separately to the real and imaginary components of a complex number and entrywise to a matrix. For complex rational \(w\), define
\[
\begin{array}{cccc}
u=R(w / 4096), & d_{0}=1, & d_{j}=R\left(d_{j-1} u / j\right) & (1 \leq j \leq 60), \\
x_{0}=\sum_{j=0}^{60} d_{j}, & x_{j+1}=R\left(x_{j}^{2}\right) & (0 \leq j<12), & e_{*}(w)=x_{12} .
\end{array}
\]
This uses a degree-60 polynomial with 61 terms followed by twelve squarings. Every quantity is rational. In the floor prescription, \(\pi, b, \sqrt{3}\) are replaced by \(p_{*}, b_{*}, 2 b_{*}\), cosine is evaluated as \(\operatorname{Re} e_{*}(i w)\) at the corresponding rational phase \(w\), and \(B, h\) remain exact.

In addition to the floors internal to \(e_{*}\), the prescription rounds the quadrature points and weights, mass entries, and values of \(z\) and \(\lambda\). It rounds the transformed zeroth moment factor and every higher moment factor after its divided-power update. It also rounds the projected jet entries, the entries of \(Y\), every product in the power and partial-sum updates, and both final positive-node coefficient matrices. The extra coordinates and all other operations are exact rational arithmetic; in particular, the products used to form the Bernstein and tail rows incur no further floors. The listings below fix the order of these operations.

A superscript \# denotes the output of this floor prescription. Its error is measured against the corresponding exact quadrature array of Section 3: for example, \(S_{\mathcal{F} \mathcal{F}}^{\#}\) is compared with \(\widetilde{S}_{\mathcal{F} \mathcal{F}}, S_{\mathcal{F} e}^{\#}\) with \(\widetilde{S}_{\mathcal{F} e}\), and \(Y^{\#}, X_{i}^{\#}\) with \(Y, X_{i}\). The error from quadrature to the exact spectral integrals is a different quantity, already bounded in Lemma 3.1.

Lemma C. 1 (Roundoff bounds for rational verification). The floor prescription below has the following properties.
\begin{itemize}
\item[1.] If \(|w|<1700\) and \(\operatorname{Re} w<7\), then \(\left|e_{*}(w)-e^{w}\right|<10^{-68}\). Every exponential argument in the prescription lies in this domain.
\item[2.] A computed single-column quadrature moment of order at most 42 , scaled by \(y^{a} / a!\) with \(|y| \leq 3 / 2\), differs from the exact quadrature moment by less than \(10^{-48}\). The initial operatornorm errors in \(S_{\mathcal{F} \mathcal{F}}^{\#}, S_{\mathcal{F} e}^{\#}\), and \(Y^{\#}\) are less than \(10^{-44}\).
\item[3.] Suppose that either the exact or the rounded computation satisfies the following envelopes: every pre-update power in the nine steps has norm below 3, each intermediate partial-sum matrix has norm below 34, and every combined pair of corresponding \(X_{1}, X_{2}\) columns has norm below 5.6. Then the combined error in a pair of corresponding columns of \(X_{1}^{\#}, X_{2}^{\#}\) is less than \(10^{-29}\). Every entry of the Bernstein rows \(L_{i, d}^{\#}\) differs from the corresponding entry of \(L_{i, d}\) in (3.8) by less than \(10^{-16}\). Every lower evaluation in (3.11) and every tail expression in (3.12) has error less than \(10^{-6}\).
\end{itemize}
The stagewise envelopes in the last item follow from the stronger power and column tables, whether those tests are established on the exact arrays by intervals or on the rounded arrays by the prescription below.

Proof. We control elementary functions first, then a single moment, then the matrix products, and finally the scalar lower evaluations. This order keeps the error due to the coefficient lists separate from the error in the primitive moments.

Exponential approximation. A componentwise floor changes a complex number by less than \(2 \epsilon\). For \(r=w / 4096\), both \(|r|\) and \(|u|\) are below .416. If \(\delta_{j}\) bounds \(\left|d_{j}-r^{j} / j!\right|\), then
\[
\delta_{0}=0, \quad \delta_{j} \leq \frac{.416}{j} \delta_{j-1}+\frac{2 \epsilon .416^{j-1}}{j!}+2 \epsilon .
\]
The first term propagates the previous error, the second changes \(r\) to \(u\), and the last is the new floor. Summing through \(j=60\) and adding the exponential tail gives
\[
\left|x_{0}-e^{w / 4096}\right| \leq \sum_{j=0}^{60} \delta_{j}+\frac{e^{.416} \cdot 416^{61}}{61!}<1.263 \cdot 10^{-78}<4 \cdot 10^{-78} .
\]
The factorial tail alone is less than \(4 \cdot 10^{-107}\). These are finite rational comparisons after using \(e^{.416}<e<2719 / 1000\).

At squaring step \(j\), the exact value has modulus at most \(e^{7 / 2^{12-j}}\). While the accumulated error is below one, its amplification factor is at most \(2 e^{7 / 2^{12-j}}+1\). Since \(2 e^{a}+1 \leq 3 e^{a}\) for \(a \geq 0\), the product of all twelve factors is at most \(3^{12} e^{7}\). Including all twelve new floors gives
\[
\left(4 \cdot 10^{-78}+24 \epsilon\right) 3^{12} e^{7}<2.472 \cdot 10^{-69}<10^{-68} .
\]
The same bound is below one at every earlier stage, closing the hypothesis used in the amplification estimate.

The arguments used by the prescription have ample room in the stated domain. Density phases have modulus at most \(\pi \cdot 168\) before the rational perturbations. The weight cosines have phase
modulus less than \(2 \pi \cdot 191\). Transformed phases have modulus at most \(\pi(44 / 15) 168<1549\) and nonpositive real part by Lemma 2.5. They remain in the left half-plane after substitution: on the real integration interval, \(\operatorname{Im} z>.187 / \pi\), whereas the perturbation of \(z\) below is less than \(10^{-65}\). The only positive real scalar phases are \(K \leq 6\) in the support at \(m=0\). Every other finite scalar phase is nonpositive with modulus at most 48. Infinite endpoints are evaluated by their limits, not passed to \(e_{*}\). Thus every call satisfies \(|w|<1700\) and \(\operatorname{Re} w<7\).

Primitive masses and moments. The intermediate absolute error allowances are

\begin{tabular}[t]{|l|l|}
\hline quantity & absolute error bound \\
\hline \(\tau_{j v}\) & \(10^{-67}\) \\
\hline \(o_{v}\) & \(10^{-65} / 384\) \\
\hline \(z(t), \lambda(t)\) & \(10^{-65}\) \\
\hline one density value & \(10^{-60}\) \\
\hline one mass column, summed absolute error & \(10^{-59}\) \\
\hline \(F_{0}(t), G_{0}(t)\) & \(10^{-60}\) \\
\hline \(F_{a}(t), G_{a}(t), \quad 0 \leq a \leq 42\) & \(10^{-52}\) \\
\hline \(Q_{n}, D_{n}\) & \(10^{-75}\). \\
\hline
\end{tabular}
The comparison values here use the exact quadrature points and the exact constants \(\pi, b\). We justify each stage rather than infer it from decimal agreement.

For a weight phase, replacing \(\pi\) changes the phase by less than \(382 \epsilon\). Add the \(10^{-68}\) exponential error, and use \(2 \sum_{a=1}^{191}\left(4 a^{2}-1\right)^{-1}<1\). Including the final floor gives the stated bounds for \(\tau\) and \(o\). On the real line, \(|t+i h| \geq h\); the derivative bounds
\[
\left|z^{\prime}(t)\right| \leq B / h^{2}<9, \quad\left|\partial_{t} \lambda(t)\right|<8, \quad\left|\partial_{b} \lambda(t)\right|<4
\]
then give the errors for \(z\) and \(\lambda\). The density phase errors are below \(10^{-63}\) because \(n \leq 168\). Inserting them in the six-term density formulas, using \(\sum_{l>0}\left|P_{l}\right|=10\), gives the density allowance \(10^{-60}\). The weighted density errors sum to at most \(10^{-60}\) because the six positive quadrature rules have total weight one. Weight errors, density errors, the 2311 componentwise mass floors, and atom coefficient errors together contribute less than \(10^{-59}\) to the sum of absolute errors in one mass column.

Each exact mass column has sum of absolute values less than 230. Indeed, the pointwise real-interval density bounds are \(2 \pi^{2} \sum_{l>0} t_{l}\left|P_{l}\right|<106\) for a \(c_{n}\) column and \(20 \pi<63\) for a \(d_{n}\) column; the constant column has atomic variation 25. Positivity and total density weight one from (3.2) make 230 a common bound.

The direct zeroth kernel phase error is below \(10^{-63}\). The transformed zeroth phase error is below \(6 \cdot 10^{-63}\), and multiplication by \(|\lambda|<3\) still leaves error below \(10^{-60}\). The divided-power arguments \(i \pi y t\) and \(i \pi y z\) have modulus below 15 and error below \(10^{-63}\). To see explicitly how these errors enter a higher moment, write either exact factor as \(H_{a}=H_{0} v^{a} / a!\) and its rounded update as \(H_{a}^{\#}=R\left(H_{a-1}^{\#} v^{\#} / a\right)\). Here
\[
\left|H_{0}\right|<3, \quad\left|H_{0}^{\#}-H_{0}\right|<10^{-60}, \quad|v|,\left|v^{\#}\right|<15, \quad\left|v^{\#}-v\right|<10^{-63} .
\]
Changing the initial value costs at most \(e^{15} 10^{-60}\), and changing \(v\) costs at most \(3 e^{15} 10^{-63}\), by the derivative of \(v^{a} / a!\). A floor introduced at step \(j\) is multiplied by \(\left(v^{\#}\right)^{a-j} j!/ a!\). Since \(j!/ a!\leq 1 /(a-j)!\), all the floors together cost at most
\[
2 \epsilon \sum_{j=1}^{a} 15^{a-j} \frac{j!}{a!} \leq 2 \epsilon e^{15} .
\]

Thus for \(0 \leq a \leq 42\) the total factor error is bounded by
\[
\left|H_{a}^{\#}-H_{a}\right|<e^{15}\left(10^{-60}+3 \cdot 10^{-63}+2 \epsilon\right)<10^{-52} .
\]
The last comparison follows already from \(e<3\). Expanding the moment difference against the rounded mass column, whose norm is below \(230+10^{-59}\), also retains the product of the two primitive errors. The total is at most
\[
\left(230+10^{-59}\right) 10^{-52}+3 e^{15} \cdot 10^{-59}<10^{-48} .
\]
Finally, (2.8) and (A.2) give errors below \(10^{-75}\) in \(Q_{n}, D_{n}\). Jet projection uses \(Q_{n}>1.75,\left|D_{n}\right|<2.12\), and 168 output coordinates. Including its floors, the resulting initial operator errors are less than \(10^{-44}\); the same estimate applies to \(Y^{\#}\).

Powers and coefficient columns. A floor on a real matrix with 168 rows contributes at most \(168 \epsilon<10^{-77}\) in operator norm. Let \(e_{r}\) bound the error in \(U\) before step \(r\), and let \(v_{r}\) bound the error in either partial-sum matrix after \(r\) steps, with \(v_{0}=0\). The assumed stagewise envelopes give \(\|U\|<3\) and partial-sum norms below 34. Comparing products and then adding the floor gives
\[
e_{0}<10^{-44}, \quad e_{r+1} \leq 7 e_{r}+10^{-77}, \quad v_{r+1} \leq 5 v_{r}+34 e_{r}+10^{-77} .
\]
More precisely, the square error is at most \(\left(6+e_{r}\right) e_{r}+10^{-77}\), and the partial-sum coefficient of \(v_{r}\) is at most \(4+e_{r}\). Induction gives \(e_{r}<1\) and validates the displayed recurrence. Its finite rational solution yields
\[
\max _{0 \leq r \leq 8} e_{r}<5.765 \cdot 10^{-38}<10^{-36}, \quad v_{9}<6.529 \cdot 10^{-36}<10^{-34} .
\]
If the coarse norms are known for the rounded rather than exact factors, exchange their roles in the product difference. The same two inequalities follow. This is why the argument is not circular and does not require a rounded matrix inverse.

The largest combined column norm of \(E_{1}, E_{2}\) is 3.3505. The formulas for \(Y\) give \(\|Y\|<2\), and the transform bound gives the sharper data estimate \(2+\left(4000+2 \cdot 10^{-27}\right) 3.3505<13405\). Its rational perturbation is less than \(10^{-43}\). Thus, for every column \(j,\left\|\left(g_{1}\right)_{j}\right\|_{1}+\left\|\left(g_{2}\right)_{j}\right\|_{1}<20000\) for both the exact and rounded data. Applying the two sum/difference formulas in (3.6), including the 168 real floors in each of the two final columns, gives the complete bound
\[
40000 v_{9}+72 \cdot 10^{-43}+336 \epsilon<2.612 \cdot 10^{-31}<10^{-29} .
\]
The appended extras are exact. In particular, the term \(336 \epsilon\) is part of the column error even though it is negligible numerically.

Bernstein and lower-evaluation errors. A scaled moment against a unit list column has absolute value at most \(230 \cdot 3 e^{15}\). Also \(|y|^{-\nu} \leq 4\) and \(0 \leq \omega_{d r} \leq 1\). The contribution from the coefficient-list error to one Bernstein row entry is therefore at most
\[
41 \cdot 4 \cdot 230 \cdot 3 e^{15} \cdot 10^{-29}<3.700 \cdot 10^{-18} .
\]
For this decomposition the list difference is evaluated with exact moments; the primitive difference is evaluated against the rounded columns. The primitive moments therefore contribute separately.

The relevant combined column norm is below 6, either directly from the rounded cutoffs or from the exact cutoff 5.6 and the column error. Thus their contribution is at most
\[
41 \cdot 4 \cdot 6 \cdot 10^{-48}<10^{-44} .
\]
The sum of these two contributions is below \(10^{-16}\), as claimed. This explicitly includes the primitive-moment addition.

For completeness, the subsequent minimizations do not amplify that bound to anything close to \(10^{-6}\). The same moment bound with combined column norm 6 shows that each exact Bernstein row entry is below \(10^{14}\) in modulus. If its entry error is \(\delta=10^{-16}\), then for \(x \in\{1 / K, 1 / J\} \subset[0,1]\) the error in \(a_{j}+x b_{j}\) is below \(2 \delta\). A finite endpoint exponential has error below \(10^{-68}\) and modulus at most one; the infinite-endpoint values are exact. Each product in (3.7) consequently has error below \(2 \delta+\left(2 \cdot 10^{14}+2 \delta\right) 10^{-68}\). There are four such products and one unmultiplied term. A minimum is nonexpansive in the maximum norm, so the total row lower-evaluation error is less than \(2 \cdot 10^{-15}\).

Only the target supports at \(m=0\) and \(m=3\) use a rounded exponential. At \(m=0,|K y| \leq 3\), \(1 / K<1\), and \(\sum_{r=0}^{40} 3^{r} / r!<e^{3}<27\), so their total weighted error is below \(27 \cdot 10^{-68}\). At \(m=3\), \(J / 2 \leq 3\) gives error below \(3 \cdot 10^{-68}\). The \(m=1\) support is rational and exact. These additions still leave a bound far below \(10^{-6}\).

For a tail row from \(X_{i}\), the entry error is below \(10^{-29}\) and its entry modulus is below 6. The same is true for the row obtained by summing the low \(d_{n}\) rows, because the combined column norm controls that sum. The preceding five-term argument gives lower-evaluation error below \(2 \cdot 10^{-28}\) for each such row. Taking \(\min (0, \cdot)\) does not increase it. In (3.12) there are one constant row, one summed row, and two rows for each of 46 low nodes, hence 94 terms. Their nonnegative reciprocal factors are at most one since \(s_{0}-n \geq 1.5\). The tail error is therefore below \(94\left(2 \cdot 10^{-28}\right)<2 \cdot 10^{-26}\), in particular below \(10^{-6}\). \(\square\)

\section*{C. 2 The complete floor-rounded finite prescription}

We now specify the alternative rational computation. Every loop has a finite inclusive range. The five shell and two list indices are one-based; quadrature and derivative indices start at zero as indicated. Products are ordinary matrix or row products, without conjugation. An operation not marked \(R\) is exact rational arithmetic. The imaginary unit is i; a list subscript never denotes that unit. The symbols \(P_{l}, Q_{n}, D_{n}\) mean the formulas in (2.6) and (2.8) after the rational substitutions above.

The input order is all \(c_{n}\) for increasing \(n \in \mathcal{F}\), then all \(d_{n}\), then \(c_{0}, d_{0}, C\). The 2311 mass rows are the \(6 \cdot 384\) quadrature points in lexicographic order followed by the seven atoms.

Listing 1: Floor-rounded verification: masses and moment factors
```
eps = 1/10^80
R(x) = eps * floor(x/eps) # separately on complex components
# pstar,bStar are the two printed 80-digit decimal rationals.
# e_star uses the degree-60 Taylor polynomial and 12 squarings above.
F_nodes = [n for n=1..168 if n mod 12 in {0,1,3,4,7,9}]
t_l = l/6 for l=0..6
for v=0..383:
    a0 = (v+1/2)/384
    o[v] = R((1-2*sum(Re(e_star(2*d*i*pstar*a0))/(4*d*d-1)
            for d=1..191))/384)
    for j=1..6:
        tau[j,v] = R((2*j-1+Re(e_star(i*pstar*a0)))/12)
```

```
W = zero complex matrix with 2311 rows and 171 columns
for j=1..6:
    for v=0..383:
        t = tau[j,v]
        for n in F_nodes followed by [0]:
            for l=j..6:
                A[l] = (o[v]/6)*2*pstar*e_star(-i*pstar*t*n)
                        *P[l]*e_star(i*pstar*t_l*n)
            W[(j,v),c(n)] = R(-pstar*sum((t_l-t)*A[l] for l=j..6))
            W[(j,v),d(n)] = R(i*sum(A[l] for l=j..6))
for j=0..6:
        W[atom(j),C] = R((1 if j==0 else 2)*P[j])
function factors(m,y,end_degree):
        points = all tau[j,v], followed by t_0,...,t_6
        for each point t:
                z[t] = R(-B/(t+i*h)-i*h)
                lam[t] = R(i/(bStar*(t+i*h)))
                F[0,t] = e_star(i*pstar*t*m)
                G[0,t] = R(lam[t]*e_star(i*pstar*z[t]*m))
                for a=1..end_degree:
                    F[a,t] = R(F[a-1,t]*i*pstar*t*y/a)
                    G[a,t] = R(G[a-1,t]*i*pstar*z[t]*y/a)
        return F,G
```


These moments are scaled by \(y^{a} / a!\), which explains the division by \(y^{\nu}\) in the later half-gap rows. The floor convention can itself be implemented with integers. Put \(S=10^{80}\). For \(w=w_{r}+i w_{i}\), initialize \(u_{r}=\left\lfloor S w_{r} / 4096\right\rfloor\) and \(u_{i}=\left\lfloor S w_{i} / 4096\right\rfloor\). Represent a rounded complex number by the two integers obtained after multiplication by \(S\). The Taylor update is
\[
\left(d_{r}, d_{i}\right) \longmapsto\left(\left\lfloor\frac{d_{r} u_{r}-d_{i} u_{i}}{S j}\right\rfloor,\left\lfloor\frac{d_{r} u_{i}+d_{i} u_{r}}{S j}\right\rfloor\right),
\]
with both right sides evaluated before replacement. The squaring update is
\[
\left(x_{r}, x_{i}\right) \longmapsto\left(\left\lfloor\frac{x_{r}^{2}-x_{i}^{2}}{S}\right\rfloor,\left\lfloor\frac{2 x_{r} x_{i}}{S}\right\rfloor\right) .
\]
Every floor is toward negative infinity, including for negative numerators. These formulas are exactly (C.1).

Listing 2: Floor-rounded verification: projected matrices and columns
```
Ssharp = zero matrix with 168 rows and 171 columns
Ysharp = zero matrix with 168 rows and 10 columns
for m in F_nodes:
    F,G = factors(m,1,1)
    a = Re(G[0,:] * W)
    d = Re(G[1,:] * W)
    Ssharp[c(m),:] = R(-a/Q_m)
    Ssharp[d(m),:] = R((D_m*a-d)/Q_m)
for j=1..5:
    n = [1,3,4,7,9][j]
    Ysharp[d(n),j] = R(-1/Q_n)
    Ysharp[c(n),j+5] = R(1/Q_n)
    Ysharp[d(n),j+5] = R(-D_n/Q_n)
```

```
E = zero matrix with 6 rows and 10 columns
E[:,1] = [.567,.250,-.0074,0,-.209,.0096]
E[:,6] = [-.976,.408,.0115,1,.938,-.017]
E1 = first three rows of E
E2 = last three rows of E
U = positive-coordinate columns of Ssharp
vp = identity matrix of size 168
vm = identity matrix of size 168
for r=0..8:
    vp = vp + R(vp*U)
    vm = vm + R((-1 if r==0 else 1)*vm*U)
    record the maximum absolute column sums of U,vp,vm
    if r<8: U = R(U*U)
# Compare every recorded value with the power table, row r.
Se = last three columns of Ssharp
g1 = Ysharp + Se*E2
g2 = Se*E1
X[1] = stack(R((vp*(g1+g2)+vm*(g1-g2))/2), E1)
X[2] = stack(R((vp*(g1+g2)-vm*(g1-g2))/2), E2)
# Test every individual and same-column combined absolute column sum
# against the corresponding bound in the column table.
```


The product identities in the proof of Proposition 3.3 give the prescribed 512-term series. At each stage, the entries of vp and vm are integer multiples of \(\epsilon\). Hence \(V+R(V U)=R(V(I+U))\), with the analogous identity for the initial minus sign. The listing and the rounded product update used in (C.4) are therefore the same operation.

Listing 3: Floor-rounded verification: every half-gap and tail inequality
```
nodes5 = [1,3,4,7,9]
endpoints = [2.36,2.65,3.2,4,6,infinity]
sigma = [-1,1]
function low(row,K,J):
    exK = [e_star(-K*(n-1)) for n in nodes5]
    exJ = ([e_star(-J*(n-1)) for n in nodes5]
            if J<infinity else [1,0,0,0,0])
    answers = []
    for x in [1/K, (1/J if J<infinity else 0)]:
        v = row[1..5] + x*row[6..10]
        answers.append(v[1] + sum(min(v[a]*exK[a],v[a]*exJ[a])
                for a=2..5))
    return min(answers)
low_nodes = [0] followed by all n in F_nodes with n<=88
for m in low_nodes:
    # Successor and predecessor are in {0} union the positive nodes.
    ys = [(successor(m)-m)/2]
    if m>0: append (predecessor(m)-m)/2 to ys
    for y in ys:
        nu = (0 if m==0 else 2)
        F,G = factors(m,y,40+nu)
        for fn=1..2:
            for a=0..40:
                l[a] = sigma[fn]/y^nu * Re(
                    F[a+nu,:]*(W*X[fn])
                    +G[a+nu,:]*(W*X[3-fn]))
            for consecutive K,J in endpoints:
```

```
            tc = zero row of length 41
            if m==0:
                tc[r] = e_star(K)/K * (-K*y)^r/r! for r=0..40
            if m==1:
                tc[r] = K*(-K*y)^r/(r+2)! for r=0..40
            if m==3 and J<infinity:
                tc[0] = (J/2)*e_star(-13*J/6)
            for d=0..40:
                lsum = zero row of length 10
                tsum = 0
                w = 1
                for r=0..d:
                    lsum = lsum + w*l[r]
                    if fn==1: tsum = tsum + w*tc[r]
                    if r<d: w = w*(d-r)/(40-r)
                value = low(lsum,K,J) + tsum
                # Strictly compare with the m-group and K row
                # of the half-gap table, for every value.
s0 = 89.5
for consecutive K,J in endpoints:
    for fn=1..2:
        signedX = sigma[fn]*X[fn]
        neg(row) = min(0,low(row,K,J))
        value = low(signedX[C,:],K,J)
        value += neg(sum(signedX[d(n),:] for n in low_nodes))/s0
        for n in low_nodes:
            value += neg(signedX[c(n),:])/(s0-n)^2
            value += n*neg(signedX[d(n),:])/(s0*(s0-n))
        # Strictly compare with the tail column for this K row.
```


The three references to tables in these listings mean, respectively, Tables 1, 2, and 3. Every comparison is strict and rational. There are 37310 half-gap comparisons and ten tail comparisons; a reported extremum is not a substitute for testing each index.

If the floor computation passes all these tests, the roundoff lemma transfers them to the looser exact-array bounds in Proposition 3.3. For example, .00116-10 \({ }^{-6}>.001\) and . \(0022-10^{-6}>.0021\). The column cutoffs 2.20, 5.40 remain below 2.3,5.6 after the column error, and the power errors are much smaller than the gaps from . 0031 to . 004 and from 32.12 + 1.85 to 36.

