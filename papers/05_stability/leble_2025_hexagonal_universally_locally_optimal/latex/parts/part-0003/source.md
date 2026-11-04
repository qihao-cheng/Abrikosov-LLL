A direct computation shows that for fixed \(\alpha, \log \mathrm{F}(\alpha, \cdot)\) is strictly concave in \(\rho\) and thus attains its minimum at the endpoints of the admissible interval defined by the conditions \(\frac{\pi}{\alpha} \rho \geq \hat{\mu}\) and \(\rho \leq \frac{r_{\star}}{\sqrt{3}}\), i.e. at \(\rho=\frac{\hat{\mu} \alpha}{\pi}\) or at \(\rho=\frac{r_{\star}}{\sqrt{3}}\). With our choices of \(\bar{\alpha}=0.552, \hat{\mu}=1.5\), we have on the one hand:
\[
\mathrm{F}\left(\alpha, \frac{r_{\star}}{\sqrt{3}}\right) \geq \mathrm{F}\left(\bar{\alpha}, \frac{r_{\star}}{\sqrt{3}}\right)=\frac{1}{6} e^{\frac{\pi}{\bar{\alpha}} \frac{4}{3 \sqrt{3}}}>3,
\]
and on the other hand:
\[
\mathrm{F}\left(\alpha, \frac{\hat{\mu} \alpha}{\pi}\right)=\left(\frac{1}{2}-\frac{\hat{\mu}^{2} \alpha^{2}}{\pi^{2} r_{\star}^{2}}\right) e^{\sqrt{3} r_{\star} \hat{\mu}-\frac{\hat{\mu}^{2} \alpha}{\pi}} \geq\left(\frac{1}{2}-\frac{\hat{\mu}^{2} \bar{\alpha}^{2}}{\pi^{2} r_{\star}^{2}}\right) e^{\sqrt{3} r_{\star} \hat{\mu}-\frac{\hat{\mu}^{2} \bar{\alpha}}{\pi}}>3 .
\] \(\square\)

\begin{table}
\captionsetup{labelformat=empty}
\caption{Table 1: Table of Notations and Constants}
\begin{tabular}[t]{|l|l|}
\hline \(\mathrm{A}_{2}\) & The hexagonal lattice (of density 1). \\
\hline \(\mathcal{H}\) & Fundamental domain (Voronoi cell) of \(\mathrm{A}_{2}\). \\
\hline \(\widehat{\mathrm{A}}_{2}\) & The reciprocal lattice of \(\mathrm{A}_{2}\). \\
\hline \(\Omega\) & Fundamental domain of \(\widehat{\mathrm{A}}_{2}\) (Pontryagin dual). \\
\hline \(S^{\star}\) & The first shell (6 nearest neighbors) of \(\mathrm{A}_{2}\). \\
\hline \(r_{\star}\) & Minimal distance of \(\mathrm{A}_{2}, \sqrt{2 / \sqrt{3}}\). \\
\hline \(r_{\star \star}\) & The second smallest non-zero distance, \(r_{\star} \sqrt{3}\). \\
\hline c.m.s.d. & Completely monotonic function of square distance. \\
\hline \(\Phi_{\alpha}\) & Gaussian potential, \(r \mapsto e^{-\pi \alpha r^{2}}\). \\
\hline \(\mathrm{G}_{\alpha}(x)\) & Gaussian function on \(\mathbb{R}^{2}, \mathrm{G}_{\alpha}(x)=\Phi_{\alpha}(|x|)\). \\
\hline \(\mathrm{W}_{f}\) & Bernstein measure for a c.m.s.d. function \(f\). \\
\hline \(\mathrm{E}_{f}(\mathrm{X})\) & The \(f\)-energy per point of X. \\
\hline \(\mathrm{E}_{\alpha}(\mathrm{X})\) & The \(\Phi_{\alpha}\)-energy of X. \\
\hline p & A perturbation map \(\mathbf{p}: \mathrm{A}_{2} \rightarrow \mathbb{R}^{2}\). \\
\hline \(\mathrm{A}_{2}+\mathbf{p}\) & The perturbed lattice configuration. \\
\hline \(\|\mathbf{p}\|\) & Size of the perturbation, \(\sup _{x}|\mathbf{p}(x)|\). \\
\hline \(\mathrm{Q}_{x}\) & Probability measure of relative displacements. \\
\hline \(\mathrm{C}_{x}\) & Covariance matrix of relative displacements. \\
\hline \(\mathrm{R}_{x}\) & Autocorrelation matrix of the perturbation field. \\
\hline FS(p) & First-Shell size of \(\mathbf{p}, \sum_{x \in S^{\star}} \int|u|^{2} d \mathrm{Q}_{x}\). \\
\hline \(\widehat{\mathrm{R}}\) & The \(\mathrm{S}_{2}^{+}\)-valued spectral measure of p. \\
\hline \(\tau \widehat{\mathrm{R}}\) & The trace measure \(\widehat{\mathrm{R}}^{11}+\widehat{\mathrm{R}}^{22}\). \\
\hline \(\widehat{\mathrm{R}}^{\prime}\) & The trace derivative, \(d \widehat{\mathrm{R}} / d \tau \widehat{\mathrm{R}}\). \\
\hline SM(p) & Spectral Measure size of \(\mathbf{p}, \operatorname{tr}\left(\int|\omega|^{2} d \widehat{\mathrm{R}}\right)\). \\
\hline \(\Psi_{\alpha, v}(u)\) & Auxiliary lattice sum \(\sum|(x+u) \cdot v|^{2} e^{-\frac{\pi}{\alpha}|x+u|^{2}}\). \\
\hline \(\Psi_{\alpha, v}^{\star}(u)\) & Contribution to \(\Psi_{\alpha, v}(u)\) from \(S^{\star} \cup\{0\}\). \\
\hline \(\alpha_{\dagger}\) & Threshold \(\alpha\) separating large/small regimes. \\
\hline \(\bar{\alpha}\) & Numerical constant, 0.552. \\
\hline \(\mu_{\star}\) & Numerical constant, 2.73. \\
\hline \(\hat{\mu}\) & Numerical constant, 1.5. \\
\hline
\end{tabular}
\end{table}

\section*{References}
\begin{itemize}
\item[] [BF23] L. Bétermin and M. Faulhuber. Maximal theta functions universal optimality of the hexagonal lattice for Madelung-like lattice energies. J. Anal. Math., 149(1):307-341, 2023.
\item[] [BL15] X. Blanc and M. Lewin. The crystallization conjecture: a review. EMS Surv. Math. Sci., 2(2):255-306, 2015.
\item[] [CK07] H. Cohn and A. Kumar. Universally optimal distribution of points on spheres. J. Amer. Math. Soc., 20(1):99-148, 2007.
\item[] [CKM \({ }^{+} 22\) ] H. Cohn, A. Kumar, S. Miller, D. Radchenko, and M. Viazovska. Universal optimality of the \(E_{8}\) and Leech lattices and interpolation formulas. Ann. Math., 196(3):983-1082, 2022.
\item[] [CS12] R. Coulangeon and A. Schürmann. Energy minimization, periodic sets and spherical designs. Int. Math. Res. Not., 2012(4):829-848, 2012.
\item[] [CS22] R. Coulangeon and A. Schürmann. Erratum: Energy minimization, periodic sets, and spherical designs. Int. Math. Res. Not., 2022(4):3198-3200, 2022.
\item[] [Fal69] P. Falb. On a theorem of Bochner. Publ. Math. IHÉS, 36:59-67, 1969.
\item[] [FSZ24] M. Faulhuber, I. Shafkulovska, and I. Zlotnikov. A note on energy minimization in dimension 2. Proc. Am. Math. Soc, Series B, 11(57):664-679, 2024.
\item[] [FV17] S. Friedli and Y. Velenik. Statistical mechanics of lattice systems: a concrete mathematical introduction. Cambridge University Press, 2017.
\item[] [Gru00] P. Gruber. In many cases optimal configurations are almost regular hexagonal. Rend. Circ. Mat. Palermo (2), 65:121-145, 2000.
\item[] [HT25] D. Hardin and N. Tenpas. Universally optimal periodic configurations in the plane. Discrete Analysis, 22, 2025.
\item[] [Kim11] D. P. Kimsey. Matrix-valued moment problems. PhD thesis, Drexel University, 2011.
\item[] [Mon88] H. L. Montgomery. Minimal theta functions. Glasg. Math. J., 30(1):75-85, 1988.
\item[] [Ros64] Milton Rosenberg. The square-integrability of matrix-valued functions with respect to a non-negative Hermitian measure. Duke Math. J., 31(1):291-298, 1964.
\item[] [SS12] E. Sandier and S. Serfaty. From the Ginzburg-Landau model to vortex lattice problems. Commun. Math. Phys., 313:635-743, 2012.
\item[] [Sti76] F. H. Stillinger. Phase transitions in the Gaussian core system. The Journal of Chemical Physics, 65(10):3968-3974, 1976.
\item[] [Tao07] T. Tao. Fourier analysis on abelian groups. https://www.math.ucla.edu/ tao/247b.1.07w/notes9.pdf, 032007.
\item[] [Wil72] C. H. Wilcox. Measurable eigenvectors for Hermitian matrix-valued polynomials. Journal of Mathematical Analysis and Applications, 40(1):12-19, 1972.
\end{itemize}