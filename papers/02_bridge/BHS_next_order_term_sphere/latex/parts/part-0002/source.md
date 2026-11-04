Proof of Proposition 5. We follow the proof of the upper bound in Proposition 3. Since \(X_{N}^{*}\) is a minimal \(s\)-energy configuration, for each \(j=1, \ldots, N\) the function
\[
U_{j}(\mathbf{x}):=\sum_{k: k \neq j} \frac{1}{\left|\mathbf{x}_{k}^{*}-\mathbf{x}\right|^{s}}, \quad \mathbf{x} \in \mathbb{S}^{d} \backslash\left(X_{N}^{*} \backslash\left\{\mathbf{x}_{j}^{*}\right\}\right),
\]
attains its minimum at \(\mathbf{x}_{j}^{*}\). By Lemma 8 with \(\rho=r N^{-1 / d}(0<\rho<2)\) we get
\[
\begin{aligned}
\sigma_{d}(D(r)) U_{j}\left(\mathbf{x}_{j}\right) & \leq \int_{D(r)} U_{j}(\mathbf{x}) \mathrm{d} \sigma_{d}(\mathbf{x}) \leq \sum_{k: k \neq j} \int_{D_{k}(r)} \frac{1}{\left|\mathbf{x}_{k}^{*}-\mathbf{x}\right|^{s}} \mathrm{~d} \sigma_{d}(\mathbf{x}) \\
& =(N-1)\left\{V_{s}\left(\mathbb{S}^{d}\right)+\frac{1}{s-d} \frac{\omega_{d-1}}{\omega_{d}} r^{d-s} N^{-1+s / d}{ }_{2} \mathrm{~F}_{1}\left(\begin{array}{c}
1-d / 2,(d-s) / 2 \\
1-(s-d) / 2
\end{array} ; \frac{r^{2}}{4} N^{-2 / d}\right)\right\} .
\end{aligned}
\]
Hence
\[
\begin{aligned}
\sigma_{d}(D(r)) \mathcal{E}_{s}\left(\mathbb{S}^{d} ; N\right) & \leq N^{2}\left\{V_{s}\left(\mathbb{S}^{d}\right)+\frac{1}{s-d} \frac{\omega_{d-1}}{\omega_{d}} r^{d-s} N^{-1+s / d}{ }_{2} \mathrm{~F}_{1}\left(\begin{array}{c}
1-d / 2,(d-s) / 2 \\
1-(s-d) / 2
\end{array} ; \frac{r^{2}}{4} N^{-2 / d}\right)\right\} \\
& =\frac{1}{s-d} \frac{\omega_{d-1}}{\omega_{d}} r^{d-s} N^{1+s / d}+V_{s}\left(\mathbb{S}^{d}\right) N^{2}+\mathcal{O}\left(r^{2+d-s} N^{1+s / d-2 / d}\right)
\end{aligned}
\]
By relations (19) and (36), we have
\[
\sigma_{d}(D(r)) \mathcal{E}_{s}\left(\mathbb{S}^{d} ; N\right) \geq\left(1-\frac{1}{d} \frac{\omega_{d-1}}{\omega_{d}} r^{d}\right) \mathcal{E}_{s}\left(\mathbb{S}^{d} ; N\right)+\mathcal{O}\left(r^{2+d} N^{1+s / d-2 / d}\right) .
\]
Note, that for \(d=2\) the hypergeometric function in (36) reduces to one and the \(\mathcal{O}\) (.)-term above disappears. Hence
\[
\mathcal{E}_{s}\left(\mathbb{S}^{d} ; N\right) \leq \frac{1}{s-d} \frac{\omega_{d-1}}{\omega_{d}} \frac{r^{d-s}}{1-\frac{1}{d} \frac{\omega_{d-1}}{\omega_{d}} r^{d}} N^{1+s / d}+\frac{V_{s}\left(\mathbb{S}^{d}\right)}{1-\frac{1}{d} \frac{\omega_{d-1}}{\omega_{d}} r^{d}} N^{2}+\mathcal{O}\left(r^{2+d-s} N^{1+s / d-2 / d}\right) .
\]
The function \(h(r)=r^{d-s} /\left(1-c r^{d}\right)\) (where \(c=(1 / d)\left(\omega_{d-1} / \omega_{d}\right)\) ) has a single minimum in the interval \((0, \infty)\) at \(r^{*}=c^{-1 / d}(1-d / s)^{1 / d}\) with value \(h\left(r^{*}\right)=(s / d) c^{-1+s / d}(1-d / s)^{1-s / d}\), where \(1-c r^{d}=d / s>0\). The result follows. \(\square\)

\section*{7. Motivations for conjectures}

Motivation for Conjecture 4. Suppose Conjecture 3 holds. Proceeding formally, we obtain
\[
\mathcal{E}_{\log }\left(\mathbb{S}^{d} ; N\right)=\left.\frac{\mathrm{d}}{\mathrm{~d} s} \mathcal{E}_{s}\left(\mathbb{S}^{d} ; N\right)\right|_{s \rightarrow 0^{+}}=\left.\frac{\mathrm{d}}{\mathrm{~d} s}\left[V_{s}\left(\mathbb{S}^{d}\right) N^{2}+\left(\frac{\left|\Lambda_{d}\right|}{\omega_{d}}\right)^{s / d} \zeta_{\Lambda_{d}}(s) N^{1+s / d}\right]\right|_{s \rightarrow 0^{+}}+\Delta\left(\mathbb{S}^{d} ; N\right),
\]
where
\[
\Delta\left(\mathbb{S}^{d} ; N\right)=\lim _{s \rightarrow 0^{+}} \frac{1}{s}\left[\mathcal{E}_{s}\left(\mathbb{S}^{d} ; N\right)-V_{s}\left(\mathbb{S}^{d}\right) N^{2}-\left(\frac{\left|\Lambda_{d}\right|}{\omega_{d}}\right)^{s / d} \zeta_{\Lambda_{d}}(s) N^{1+s / d}\right] .
\]

Assuming the limit exists and that \(\Delta\left(\mathbb{S}^{d} ; N\right)=o(N)\) as \(N \rightarrow \infty\), we have
\[
\begin{aligned}
\mathcal{E}_{\log }\left(\mathbb{S}^{d} ; N\right) & =\left.\frac{\mathrm{d}}{\mathrm{~d} s}\left[V_{s}\left(\mathbb{S}^{d}\right) N^{2}+\left(\frac{\left|\Lambda_{d}\right|}{\omega_{d}}\right)^{s / d} \zeta_{\Lambda_{d}}(s) N^{1+s / d}\right]\right|_{s \rightarrow 0^{+}}+o(N), \\
& =V_{\log }\left(\mathbb{S}^{d}\right) N^{2}+\zeta_{\Lambda_{d}}(0) \frac{1}{d} N \log N+\left[\zeta_{\Lambda_{d}}^{\prime}(0)+\frac{\zeta_{\Lambda_{d}}(0)}{d} \log \left(\frac{\left|\Lambda_{d}\right|}{\omega_{d}}\right)\right] N+o(N), \\
& =V_{\log }\left(\mathbb{S}^{d}\right) N^{2}-\frac{1}{d} N \log N+\left[\zeta_{\Lambda_{d}}^{\prime}(0)-\frac{1}{d} \log \left(\frac{\left|\Lambda_{d}\right|}{\omega_{d}}\right)\right] N+o(N), \\
& =V_{\log }\left(\mathbb{S}^{d}\right) N^{2}-\frac{1}{d} N \log N+C_{\log , d} N+o(N) \quad \text { as } N \rightarrow \infty,
\end{aligned}
\]
where (cf. (3) and (10)) we used
\[
\left.\frac{\mathrm{d}}{\mathrm{~d} s} V_{s}\left(\mathbb{S}^{d}\right)\right|_{s \rightarrow 0^{+}}=\left.\frac{\mathrm{d}}{\mathrm{~d} s}\left[2^{d-s-1} \frac{\Gamma((d+1) / 2) \Gamma((d-s) / 2)}{\sqrt{\pi} \Gamma(d-s / 2)}\right]\right|_{s \rightarrow 0^{+}}=\log \frac{1}{2}+\frac{1}{2}[\psi(d)-\psi(d / 2)]=V_{\log }\left(\mathbb{S}^{d}\right),
\]
and also used the fact that \(\zeta_{\Lambda}(0)=-1\) holds for any lattice \(\Lambda\) (cf. [46]).
Using Proposition 6 in the appendix and \(\left|\Lambda_{2}\right|=\sqrt{3} / 2\) (for the hexagonal lattice with unit length edges), we obtain
\[
C_{\log , 2}=\zeta_{\Lambda_{2}}^{\prime}(0)-\frac{1}{2} \log \frac{\sqrt{3}}{8 \pi}=\log (2 \pi)-\frac{\log 3}{4}-3 \log \Gamma(1 / 3)-\frac{1}{2} \log \frac{\sqrt{3}}{8 \pi}=2 \log 2+\frac{1}{2} \log \frac{2}{3}+3 \log \frac{\sqrt{\pi}}{\Gamma(1 / 3)} .
\] \(\square\)

Motivation for Conjecture 5. We first remark that \(V_{s}\left(\mathbb{S}^{d}\right)\) has a simple pole at \(s=d\) with
\[
V_{s}\left(\mathbb{S}^{d}\right)=\frac{a_{-1, d}}{s-d}+A_{d}+\mathcal{O}(|s-d|) \text { as } s \rightarrow d,
\]
where
\[
a_{-1, d}:=\operatorname{Res}_{s=d} V_{s}\left(\mathbb{S}^{d}\right)=-d \frac{\mathcal{H}_{d}\left(\mathbb{B}^{d}\right)}{\mathcal{H}_{d}\left(\mathbb{S}^{d}\right)}
\]
and
\[
A_{d}:=\lim _{s \rightarrow d}\left[V_{s}\left(\mathbb{S}^{d}\right)-\frac{a_{-1, d}}{s-d}\right]=-\frac{1}{2} \frac{\omega_{d-1}}{\omega_{d}}(\gamma-2 \log 2+\psi(d / 2)) .
\]
In addition to Conjecture 3, we further assume that \(C_{s, d}\) behaves, near \(s=d\), as follows
\[
\frac{C_{s, d}}{\left[\mathcal{H}_{d}\left(\mathbb{S}^{d}\right)\right]^{s / d}}=b_{-1, d} /(s-d)+B_{d}+\mathcal{O}(|s-d|) \text { as } s \rightarrow d,
\]
where
\[
b_{-1, d}:=-a_{-1, d} \quad \text { and } \quad B_{d}:=\lim _{s \rightarrow d}\left[\frac{C_{s, d}}{\left[\mathcal{H}_{d}\left(\mathbb{S}^{d}\right)\right]^{s / d}}-\frac{b_{-1, d}}{s-d}\right] .
\]

Proceeding similarly as before and taking \(s \rightarrow d\), we have
\[
\begin{aligned}
\mathcal{E}_{s}\left(\mathbb{S}^{d} ; N\right)= & V_{s}\left(\mathbb{S}^{d}\right) N^{2}+\frac{C_{s, d}}{\left[\mathcal{H}_{d}\left(\mathbb{S}^{d}\right)\right]^{s / d}} N^{1+s / d}+\Delta_{s}\left(\mathbb{S}^{d} ; N\right) \\
= & {\left[V_{s}\left(\mathbb{S}^{d}\right)-\frac{a_{-1, d}}{s-d}\right] N^{2}+\frac{a_{-1, d}}{s-d}\left(N^{2}-N^{1+s / d}\right) } \\
& +\left[\frac{C_{s, d}}{\left[\mathcal{H}_{d}\left(\mathbb{S}^{d}\right)\right]^{s / d}}-\frac{b_{-1, d}}{s-d}\right] N^{1+s / d}+\Delta_{s}\left(\mathbb{S}^{d} ; N\right) \\
& \longrightarrow A_{d} N^{2}+\frac{\mathcal{H}_{d}\left(\mathbb{B}^{d}\right)}{\mathcal{H}_{d}\left(\mathbb{S}^{d}\right)} N^{2} \log N+B_{d} N^{2}+\Delta_{d}\left(\mathbb{S}^{d} ; N\right),
\end{aligned}
\]
where we assume the limit \(\Delta_{d}\left(\mathbb{S}^{d} ; N\right)\) exists and that \(\Delta_{d}\left(\mathbb{S}^{d} ; N\right)=o\left(N^{2}\right)\) as \(N \rightarrow \infty\).
Multiplying both sides of (40) with \(\left[\mathcal{H}_{d}\left(\mathbb{S}^{d}\right)\right]^{s / d}\) and expanding \(\left[\mathcal{H}_{d}\left(\mathbb{S}^{d}\right)\right]^{s / d}\) about \(s=d\), we obtain that
\[
C_{s, d}=\frac{\omega_{d-1}}{s-d}+\widetilde{B}_{d}+\mathcal{O}(|s-d|) \quad \text { as } s \rightarrow d,
\]
where
\[
\widetilde{B}_{d}:=\lim _{s \rightarrow d}\left[C_{s, d}-\frac{\omega_{d-1}}{s-d}\right] .
\]
Furthermore, the following relation holds between coefficient of the \(N^{2}\)-term and \(\widetilde{B}_{d}\) :
\[
C_{d, d}:=A_{d}+B_{d}=-\frac{1}{2} \frac{\omega_{d-1}}{\omega_{d}}(\gamma-2 \log 2+\psi(d / 2))-\frac{1}{d} \frac{\omega_{d-1}}{\omega_{d}} \log \omega_{d}+\frac{\widetilde{B}_{d}}{\omega_{d}} .
\]

In the case \(d=2\) (with the help of Mathematica), we obtain
\[
a_{-1,2}=\operatorname{Res}_{s=2} \frac{2^{1-s}}{2-s}=-1 / 2, \quad b_{-1,2}=\operatorname{Res}_{s=2} \frac{C_{s, 2}}{(4 \pi)^{s / 2}}=1 / 2
\]
and
\[
\begin{aligned}
A_{2}=\lim _{s \rightarrow 2}\left[\frac{2^{1-s}}{2-s}-\frac{a_{-1,2}}{s-2}\right] & =\frac{\log 2}{2} \\
B_{2}=\lim _{s \rightarrow 2}\left[\frac{C_{s, 2}}{(4 \pi)^{s / 2}}-\frac{b_{-1,2}}{s-2}\right] & =\frac{1}{4}[\gamma-\log (8 \sqrt{3} \pi)]+\frac{\sqrt{3}}{4 \pi}\left[\gamma_{1}(2 / 3)-\gamma_{1}(1 / 3)\right],
\end{aligned}
\]
where \(\gamma\) is the Euler-Mascheroni constant and \(\gamma_{n}(a)\) is the generalized Stieltjes constant appearing as the coefficient of \((1-s)^{n}\) in the expansion of \(\zeta(s, a)\) about \(s=1\). \(\square\)

\section*{Appendix A. Auxiliary results}

\section*{Proposition 6.}
\[
\begin{array}{ll}
\mathrm{L}_{-3}(0)=1 / 3, & \mathrm{~L}_{-3}^{\prime}(0)=-\frac{1}{3} \log 3+\log \frac{\Gamma(1 / 3)}{\Gamma(2 / 3)}=\frac{\log 3}{6}+2 \log \frac{\Gamma(1 / 3)}{\sqrt{2 \pi}}, \\
\zeta_{\Lambda_{2}}(0)=-1, & \zeta_{\Lambda_{2}}^{\prime}(0)=\log \frac{\sqrt{3}}{\sqrt{2 \pi}}+\frac{3}{2} \log \frac{\Gamma(2 / 3)}{\Gamma(1 / 3)}=\log (2 \pi)-\frac{\log 3}{4}-3 \log \Gamma(1 / 3) .
\end{array}
\]
Proof. Note that one has the following identities (cf. [6, p. 264])
\[
\zeta(0, a)=(1 / 2)-a,\left.\quad \frac{\mathrm{~d}}{\mathrm{~d} s} \zeta(s, a)\right|_{s \rightarrow 0}=\log \Gamma(a)-\log \sqrt{2 \pi} .
\]
By (29) and the last two relations
\[
\begin{aligned}
& \mathrm{L}_{-3}(0)=\zeta(0,1 / 3)-\zeta(0,2 / 3)=(1 / 2)-(1 / 3)-(1 / 2)+(2 / 3)=1 / 3, \\
& \mathrm{~L}_{-3}^{\prime}(0)=\left.\frac{\mathrm{d}}{\mathrm{~d} s}\left\{3^{-s}[\zeta(s, 1 / 3)-\zeta(s, 2 / 3)]\right\}\right|_{s \rightarrow 0}=-\log 3 \mathrm{~L}_{-3}(0)+\log \Gamma(1 / 3)-\log \Gamma(2 / 3) .
\end{aligned}
\]
For the second relation for \(\mathrm{L}_{-3}^{\prime}(0)\) we used \(\Gamma(2 / 3)=2 \pi /[\sqrt{3} \Gamma(1 / 3)]\).
By (27) and \(\zeta(0)=-1 / 2\), we get
\[
\begin{aligned}
& \zeta_{\Lambda_{2}}(0)=6 \zeta(0) \mathrm{L}_{-3}(0)=6(-1 / 2)(1 / 3)=-1 \\
& \zeta_{\Lambda_{2}}^{\prime}(0)=\left.\frac{\mathrm{d}}{\mathrm{~d} s}\left\{6 \zeta(s / 2) \mathrm{L}_{-3}(s / 2)\right\}\right|_{s \rightarrow 0}=3 \zeta^{\prime}(0) \mathrm{L}_{-3}(0)+3 \zeta(0) \mathrm{L}_{-3}^{\prime}(0) .
\end{aligned}
\]
Since \(\zeta(s)=\zeta(s, 1)\), we derive from (41) the special values \(\zeta(0)=-1 / 2\) and \(\zeta^{\prime}(0)=\) \(-\log \sqrt{2 \pi}\). This completes the proof. \(\square\)

\section*{References}
\begin{itemize}
\item[] [1] Digital Library of Mathematical Functions. 2010-05-07. National Institute of Standards and Technology from http://dlmf.nist.gov/.
\item[] [2] R. Alexander. On the sum of distances between \(n\) points on a sphere. Acta Math. Acad. Sci. Hungar., 23:443-448, 1972.
\item[] [3] R. Alexander. Generalized sums of distances. Pacific J. Math., 56(2):297-304, 1975.
\item[] [4] R. Alexander. On the sum of distances between \(n\) points on a sphere. II. Acta Math. Acad. Sci. Hungar., 29(3-4):317-320, 1977.
\item[] [5] R. Alexander and K. B. Stolarsky. Extremal problems of distance geometry related to energy integrals. Trans. Amer. Math. Soc., 193:1-31, 1974.
\item[] [6] T. M. Apostol. Introduction to analytic number theory. Springer-Verlag, New York, 1976. Undergraduate Texts in Mathematics.
\item[] [7] J. Beck. Sums of distances between points on a sphere-an application of the theory of irregularities of distribution to discrete geometry. Mathematika, 31(1):33-41, 1984.
\item[] [8] A. A. Berezin. Asymptotics of the maximum number of repulsive particles on a spherical surface. J. Math. Phys., 27(6):1533-1536, 1986.
\item[] [9] G. Björck. Distributions of positive mass, which maximize a certain generalized energy integral. Ark. Mat., 3:255-269, 1956.
\end{itemize}
\begin{itemize}
\item[] [10] S. V. Borodachov, D. P. Hardin, and E. B. Saff. Asymptotics of best-packing on rectifiable sets. Proc. Amer. Math. Soc., 135(8):2369-2380 (electronic), 2007.
\item[] [11] S. V. Borodachov, D. P. Hardin, and E. B. Saff. Asymptotics for discrete weighted minimal Riesz energy problems on rectifiable sets. Trans. Amer. Math. Soc., 360(3):1559-1580 (electronic), 2008.
\item[] [12] S. V. Borodachov, D. P. Hardin, and E. B. Saff. Minimal discrete energy on the sphere and other manifolds. Springer-Verlag, to appear.
\item[] [13] J. S. Brauchart. About the second term of the asymptotics for optimal Riesz energy on the sphere in the potential-theoretical case. Integral Transforms Spec. Funct., 17(5):321-328, 2006.
\item[] [14] J. S. Brauchart. Optimal logarithmic energy points on the unit sphere. Math. Comp., 77(263):1599-1613, 2008.
\item[] [15] J. S. Brauchart, D. P. Hardin, and E. B. Saff. The Riesz energy of the \(N\) th roots of unity: an asymptotic expansion for large N. Bull. Lond. Math. Soc., 41(4):621-633, 2009.
\item[] [16] M. T. Calef and D. P. Hardin. Riesz \(s\)-equilibrium measures on \(d\)-rectifiable sets as \(s\) approaches \(d\). Potential Anal., 30(4):385-401, 2009.
\item[] [17] H. Cohn. Advanced number theory. Dover Publications Inc., New York, 1980. Reprint of \(A\) second course in number theory, 1962, Dover Books on Advanced Mathematics.
\item[] [18] H. Cohn and N. Elkies. New upper bounds on sphere packings. I. Ann. of Math. (2), 157(2):689-714, 2003.
\item[] [19] H. Cohn and A. Kumar. Universally optimal distribution of points on spheres. J. Amer. Math. Soc., 20(1):99-148 (electronic), 2007.
\item[] [20] H. Cohn, A. Kumar, and A. Schürmann. Ground states and formal duality relations in the gaussian core model. Phys. Rev. E, 80(3):061116, 2009.
\item[] [21] L. Fejes Tóth. Lagerungen in der Ebene auf der Kugel und im Raum, volume 65 of Die Grundlehren der mathematischen Wissenschaften. Springer-Verlag, Berlin, second edition, 1972.
\item[] [22] B. S. Gourary and F. J. Adrian. Solid State Physics, volume 10. Academic Press, New York and London, 1960.
\item[] [23] T. C. Hales. A proof of the Kepler conjecture. Ann. of Math. (2), 162(3):1065-1185, 2005.
\item[] [24] D. P. Hardin and E. B. Saff. Discretizing manifolds via minimum energy points. Notices Amer. Math. Soc., 51(10):1186-1194, 2004.
\item[] [25] D. P. Hardin and E. B. Saff. Minimal Riesz energy point configurations for rectifiable \(d\)-dimensional manifolds. Adv. Math., 193(1):174-204, 2005.
\item[] [26] G. Harman. Sums of distances between points of a sphere. Internat. J. Math. Math. Sci., 5(4):707-714, 1982.
\item[] [27] A. B. J. Kuijlaars and E. B. Saff. Asymptotics for minimal discrete energy on the sphere. Trans. Amer. Math. Soc., 350(2):523-538, 1998.
\item[] [28] N. S. Landkof. Foundations of modern potential theory. Springer-Verlag, New York, 1972. Translated from the Russian by A. P. Doohovskoy, Die Grundlehren der mathematischen Wissenschaften, Band 180.
\item[] [29] S. Lang. Introduction to Arakelov theory. Springer-Verlag, New York, 1988.
\item[] [30] P. Leopardi. A partition of the unit sphere into regions of equal area and small diameter. Electron. Trans. Numer. Anal., 25:309-327 (electronic), 2006.
\item[] [31] Y. L. Luke. The special functions and their approximations, Vol. I. Mathematics in Science and Engineering, Vol. 53. Academic Press, New York, 1969.
\item[] [32] A. Martínez-Finkelshtein, V. Maymeskul, E. A. Rakhmanov, and E. B. Saff. Asymptotics for minimal discrete Riesz energy on curves in \(\mathbb{R}^{d}\). Canad. J. Math., 56(3):529-552, 2004.
\item[] [33] T. W. Melnyk, O. Knop, and W. R. Smith. Extremal arrangements of points and unit charges on a sphere: equilibrium configurations revisited. Canad. J. Chem., 55(10):1745-1761, 1977.
\item[] [34] C. Müller. Spherical harmonics, volume 17 of Lecture Notes in Mathematics. Springer-Verlag, Berlin, 1966.
\end{itemize}
\begin{itemize}
\item[] [35] G. Pólya and G. Szegő. Über den transfiniten Durchmesser (Kapazitätskonstante) von ebenen und räumlichen Punktmengen. J. Reine Angew. Math., 165:4-49, 1931.
\item[] [36] A. P. Prudnikov, Y. A. Brychkov, and O. I. Marichev. Integrals and series. Vol. 1. Gordon \& Breach Science Publishers, New York, 1986. Elementary functions, Translated from the Russian and with a preface by N. M. Queen.
\item[] [37] A. P. Prudnikov, Y. A. Brychkov, and O. I. Marichev. Integrals and series. Vol. 3. Gordon and Breach Science Publishers, New York, 1990. More special functions, Translated from the Russian by G. G. Gould.
\item[] [38] E. A. Rakhmanov, E. B. Saff, and Y. M. Zhou. Minimal discrete energy on the sphere. Math. Res. Lett., 1(6):647-662, 1994.
\item[] [39] E. A. Rakhmanov, E. B. Saff, and Y. M. Zhou. Electrons on the sphere. In Computational methods and function theory 1994 (Penang), volume 5 of Ser. Approx. Decompos., pages 293-309. World Sci. Publ., River Edge, NJ, 1995.
\item[] [40] I. J. Schoenberg. Positive definite functions on spheres. Duke Math. J., 9:96-108, 1942.
\item[] [41] M. Shub and S. Smale. Complexity of Bezout's theorem. III. Condition number and packing. J. Complexity, 9(1):4-14, 1993. Festschrift for Joseph F. Traub, Part I.
\item[] [42] S. Smale. Mathematical problems for the next century. Math. Intelligencer, 20(2):7-15, 1998.
\item[] [43] S. Smale. Mathematical problems for the next century. In Mathematics: frontiers and perspectives, pages 271-294. Amer. Math. Soc., Providence, RI, 2000.
\item[] [44] K. B. Stolarsky. Sums of distances between points on a sphere. Proc. Amer. Math. Soc., 35:547-549, 1972.
\item[] [45] K. B. Stolarsky. Sums of distances between points on a sphere. II. Proc. Amer. Math. Soc., 41:575-582, 1973.
\item[] [46] A. Terras. Harmonic analysis on symmetric spaces and applications. II. Springer-Verlag, Berlin, 1988.
\item[] [47] S. Torquato and F. H. Stillinger. New conjectural lower bounds on the optimal density of sphere packings. Experiment. Math., 15(3):307-331, 2006.
\item[] [48] G. Wagner. On means of distances on the surface of a sphere (lower bounds). Pacific J. Math., 144(2):389-398, 1990.
\item[] [49] G. Wagner. On means of distances on the surface of a sphere. II. Upper bounds. Pacific J. Math., 154(2):381-396, 1992.
\item[] [50] E. W. Weisstein. Dirichlet L-Series. From MathWorld-A Wolfram Web Resource. http://mathworld.wolfram.com/DirichletL-Series.html, March 302009.
\item[] [51] R. S. Womersley and I. H. Sloan. Interpolation and Cubature on the Sphere: Minimum energy points. http://web.maths.unsw.edu.au/ \({ }^{\sim}\) rsw/Sphere/, Jan 2003.
\end{itemize}
J. S. Brauchart: School of Mathematics and Statistics, University of New South Wales, Sydney, NSW, 2052, Australia
E-mail address: j.brauchart@unsw.edu.au
D. P. Hardin and E. B. Saff: Center for Constructive Approximation, Department of Mathematics, Vanderbilt University, Nashville, TN 37240, USA
E-mail address: Doug.Hardin@Vanderbilt.Edu
E-mail address: Edward.B.Saff@Vanderbilt.Edu