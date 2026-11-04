In this section, we describe a more precise connection between sphere packing and the Gaussian core model. It will be convenient to normalize the sphere packing problem in \(\mathbb{R}^{n}\) as follows: what is the smallest \(r>0\) for which there is a discrete subset \(\mathcal{C}\) of \(\mathbb{R}^{n}\) with density 1 and minimal distance at least \(r \sqrt{n}\) (i.e., no two distinct
points in \(\mathcal{C}\) are separated by a distance of less than \(r \sqrt{n}\) ? Centering spheres of radius \(r \sqrt{n} / 2\) at the points of such a configuration yields a packing density of
\[
\operatorname{vol}\left(B_{r \sqrt{n} / 2}^{n}(0)\right)=\frac{\pi^{n / 2}}{(n / 2)!}\left(\frac{r \sqrt{n}}{2}\right)^{n}=\left(\frac{r \sqrt{2 \pi e}}{2}+o(1)\right)^{n}
\]
as \(n \rightarrow \infty\). The best sphere packings known in high dimensions achieve packing density \((1 / 2+o(1))^{n}\), i.e., \(r=1 / \sqrt{2 \pi e}+o(1)\), and determining whether this value of \(r\) is optimal is a major open problem.

The following proposition gives an upper bound for the Gaussian energy of a sphere packing when the Gaussian is steep enough. The primary difficulty is ruling out large numbers of pairs of points just slightly further apart than the minimal distance, and a crude bound based on volume suffices.

Proposition 9.1. Fix \(\alpha>0\) and \(r>0\), and let \(f(t)=e^{-\alpha t^{2}}\). If \(2 \alpha r^{2} \geq 1\), then every discrete subset of \(\mathbb{R}^{n}\) with density 1 and minimal distance at least \(r \sqrt{n}\) has \(f\)-energy at most
\[
\left(3 e^{-\alpha r^{2}}+o(1)\right)^{n}
\]
as \(n \rightarrow \infty\).
Proof. Let \(\mathcal{C}\) be such a configuration. To estimate the \(f\)-energy of \(\mathcal{C}\), we will show that
\[
\sum_{y \in \mathcal{C} \backslash\{x\}} e^{-\alpha|x-y|^{2}} \leq\left(3 e^{-\alpha r^{2}}+o(1)\right)^{n}
\]
uniformly for each \(x \in \mathcal{C}\).
To bound this sum, we let \(\varepsilon>0\) and look at concentric open balls \(U_{0}, U_{1}, \ldots\) about \(x\), where
\[
U_{i}=\left\{y \in \mathbb{R}^{n}:|y-x|<(1+\varepsilon)^{i} r \sqrt{n}\right\} .
\]
By hypothesis, there are no points of \(\mathcal{C}\) in \(U_{0}\) except \(x\). Thus,
\[
\begin{aligned}
\sum_{y \in \mathcal{C} \backslash\{x\}} e^{-\alpha|x-y|^{2}} & =\sum_{k=0}^{\infty} \sum_{y \in \mathcal{C} \cap\left(U_{k+1} \backslash U_{k}\right)} e^{-\alpha|x-y|^{2}} \\
& \leq \sum_{k=0}^{\infty}\left|\mathcal{C} \cap\left(U_{k+1} \backslash U_{k}\right)\right| e^{-\alpha r^{2}(1+\varepsilon)^{2 k} n} \\
& \leq \sum_{k=0}^{\infty}\left|\mathcal{C} \cap U_{k+1}\right| e^{-\alpha r^{2}(1+\varepsilon)^{2 k} n} .
\end{aligned}
\]

To bound \(\left|\mathcal{C} \cap U_{k+1}\right|\), note that if we place a sphere of radius \(r \sqrt{n} / 2\) at each point of \(\mathcal{C} \cap U_{k+1}\), then these spheres do not overlap and all lie within a sphere of radius \((1+\varepsilon)^{k+1} r \sqrt{n}+r \sqrt{n} / 2\). Thus,
\[
\left|\mathcal{C} \cap U_{k+1}\right| \leq \frac{\operatorname{vol}\left(B_{(1+\varepsilon)^{k+1} r \sqrt{n}+r \sqrt{n} / 2}^{n}\right)}{\operatorname{vol}\left(B_{r \sqrt{n} / 2}^{n}\right)}=\left(2(1+\varepsilon)^{k+1}+1\right)^{n},
\]
and our upper bound becomes
\[
\sum_{k=0}^{\infty}\left(2(1+\varepsilon)^{k+1}+1\right)^{n} e^{-\alpha r^{2}(1+\varepsilon)^{2 k} n}
\]

Because \(2(1+\varepsilon)^{k+1}+1 \leq 3(1+\varepsilon)^{k+1}\) and \(-\alpha r^{2}(1+\varepsilon)^{2 k} n<-\alpha r^{2}(1+2 k \varepsilon) n\), we obtain a simpler upper bound of
\[
\begin{aligned}
\sum_{k=0}^{\infty}\left(3(1+\varepsilon)^{k+1}\right)^{n} e^{-\alpha r^{2}(1+2 k \varepsilon) n} & =3^{n} e^{-\alpha r^{2} n}(1+\varepsilon)^{n} \sum_{k=0}^{\infty}\left((1+\varepsilon)^{n} e^{-2 \alpha r^{2} n \varepsilon}\right)^{k} \\
& =\frac{3^{n} e^{-\alpha r^{2} n}(1+\varepsilon)^{n}}{1-(1+\varepsilon)^{n} e^{-2 \alpha r^{2} n \varepsilon}},
\end{aligned}
\]
where the geometric series converges because our hypothesis that \(2 \alpha r^{2} \geq 1\) implies that \((1+\varepsilon) e^{-2 \alpha r^{2} \varepsilon}<1\).

Thus, we obtain an energy upper bound of a constant times \(3^{n} e^{-\alpha r^{2} n}(1+\varepsilon)^{n}\) for each fixed \(\varepsilon\) as \(n \rightarrow \infty\), and letting \(\varepsilon \rightarrow 0\) shows that the energy is at most \(\left(3 e^{-\alpha r^{2}}+o(1)\right)^{n}\). \(\square\)

The factor of \(e^{-\alpha r^{2} n}\) in this bound is the dominant factor when \(\alpha\) is large, and it is essentially optimal: given an upper bound of \(e^{-\alpha s^{2} n}\) for energy as \(n \rightarrow \infty\) for some constant \(s\), a \(1-o(1)\) fraction of points must have no neighbors at distance less than \((s+o(1)) \sqrt{n}\) (or else the energy would be too large), and we can then obtain minimal distance \((s+o(1)) \sqrt{n}\) by removing a negligible fraction of the points. In other words, every low-energy configuration can be modified to form a dense packing, which is a partial converse to Proposition 9.1.

By contrast, the factor of \(3^{n}\) comes from the volume estimate (9.1). One could improve this factor by using a more sophisticated packing density bound in place of (9.1), but that would not suffice to eliminate it entirely. For comparison, the energy must be at least \(K e^{-\alpha r^{2} n}\), where \(K\) is the average kissing number (i.e., the average number of neighbors at distance \(r \sqrt{n}\) ), and this factor of \(K\) might grow exponentially with \(n\).

If we apply Proposition 9.1 to the best packings currently known, with \(r=\) \(1 / \sqrt{2 \pi e}+o(1)\), then we obtain an upper bound of \(\left(3 e^{-\alpha /(2 \pi e)}+o(1)\right)^{n}\) when \(\alpha \geq \pi e\), compared with \(\left(e^{-\alpha /(2 \pi e)} \sqrt{\pi e / \alpha}+o(1)\right)^{n}\) from Proposition 8.2. The dominant behavior as \(\alpha \rightarrow \infty\) is the same, with the difference being the lower-order factors of 3 or \(\sqrt{\pi e / \alpha}\). In particular, the coefficient of \(-1 /(2 \pi e)\) for \(\alpha\) in Proposition 8.2 cannot be improved unless there exist exponentially denser sphere packings than those currently known.

Another consequence of Proposition 9.1 is that lower bounds for energy yield upper bounds for the sphere packing density. Suppose there exist packings with \(\rho=1\) and \(r=\beta / \sqrt{2 \pi e}+o(1)\) as \(n \rightarrow \infty\), i.e., packing density \((\beta / 2+o(1))^{n}\). Then Proposition 9.1 gives an energy upper bound of \(\left(3 e^{-\alpha \beta^{2} /(2 \pi e)}+o(1)\right)^{n}\) when \(\alpha\) is large enough, while Theorem 1.3 gives a lower bound of
\[
\left(\frac{1}{2} e^{1-\alpha e /(8 \pi)}+o(1)\right)^{n} .
\]
Comparing these bounds yields
\[
\frac{1}{2} e^{1-\alpha e /(8 \pi)} \leq 3 e^{-\alpha \beta^{2} /(2 \pi e)},
\]
and as \(\alpha \rightarrow \infty\) we find that
\[
-\frac{e}{8 \pi} \leq-\frac{\beta^{2}}{2 \pi e} .
\]

In other words, \(\beta \leq e / 2\), which means no sphere packing can have packing density greater than \((e / 4+o(1))^{n}\). This argument recovers Levenshtein's bound [24], which is no surprise given that similar Bessel function constructions prove this bound directly [9, 12, 18]. Levenshtein's bound is not the best upper bound known for the sphere packing density in high dimensions. The best bound known can be obtained from the linear programming bound [23, 17], and it is natural to hope for a corresponding lower bound for energy, but we do not have one.

\section*{10. Open problems}

Many problems remain open, most notably determining the true asymptotics for minimal energy and for the linear programming bound. We expect that both the upper and the lower bounds can be improved when \(\alpha\) is large, and we have no idea which may be closer to the truth.

One natural extension of our work would be to consider other potential functions, particularly inverse power laws. As discussed in Section 1, the conditional expectation bound is sharp to within a constant factor for inverse power laws \(t \mapsto 1 / t^{n+s}\) with \(s>0\) fixed as \(n \rightarrow \infty\), and that constant factor would become \(1+o(1)\) if Theorem 1.2 could be extended to all \(\alpha<\pi e\). We conjecture that it can be extended:

Conjecture 10.1. When \(f(t)=e^{-\alpha t^{2}}\) with \(0<\alpha<\pi e\), the minimal \(f\)-energy in \(\mathbb{R}^{n}\) for configurations of density \(\rho\) is \((\rho+o(1))(\pi / \alpha)^{n / 2}\) as \(n \rightarrow \infty\) with \(\alpha\) and \(\rho\) fixed, or more generally with \((\alpha, \rho)\) confined to a compact subset of \((0, \pi e) \times(0, \infty)\).

The conditional expectation bound shows that the bound \(\pi e\) for \(\alpha\) cannot be increased in Conjecture 10.1. What happens beyond that point? We would guess that there is some range of \(\alpha\) over which the conditional expectation bound is asymptotically sharp. Perhaps it is sharp for all \(\alpha>\pi e\), or perhaps there are further phase transitions when \(\alpha\) is large, after which other bounds take over.

Note that the transition at \(\pi e\) affects only the asymptotics for energy, and not the form of the ground states. Specifically, for fixed \(\alpha>\pi e\) and \(\rho\), a random lattice in \(\mathbb{R}^{n}\) of density \(\rho\) has energy at most
\[
\rho(\pi / \alpha)^{n / 2}\left(e^{1 / 2-\alpha /(2 \pi e)}+o(1)\right)^{n}
\]
with probability \(1-o(1)\) as \(n \rightarrow \infty\), because the bound in Proposition 8.2 is the expectation conditioned on an event of probability \(1-o(1)\). (If there were a more than \(o(1)\) chance of greater energy, then that alone would increase the expectation.) Thus, we have not disproved the hypothesis that random lattices asymptotically minimize Gaussian energy in high dimensions for all \(\alpha\), as they do for \(\alpha<4 \pi / e\). We suspect that this hypothesis is false, but we cannot propose any better constructions. As \(\alpha\) grows, we expect that these problems will become increasingly difficult to resolve.

\section*{References}
\begin{itemize}
\item[] [1] G. E. Andrews, R. Askey, and R. Roy, Special Functions, Encyclopedia of Mathematics and its Applications 71, Cambridge University Press, Cambridge, 1999. MR1688958 doi:10.1017/CBO9781107325937
\item[] [2] R. Ben Ghanem and C. Frappier, Explicit quadrature formulae for entire functions of exponential type, J. Approx. Theory 92 (1998), no. 2, 267-279. MR1604935 doi:10.1006/jath.1997.3122
\end{itemize}
\begin{itemize}
\item[] [3] P. G. Boyvalenkov, P. D. Dragnev, D. P. Hardin, E. B. Saff, and M. M. Stoyanova, Universal lower bounds for potential energy of spherical codes, Constr. Approx. 44 (2016), no. 3, 385-415. MR3562402 doi:10.1007/s00365-016-9327-5
\item[] [4] N. G. de Bruijn, Asymptotic methods in analysis, corrected reprint of the third edition, Dover Publications, Inc., New York, 1981. MR0671583
\item[] [5] E. Carneiro and F. Littmann, Extremal functions in de Branges and Euclidean spaces, II, Amer. J. Math. 139 (2017), no. 2, 525-566. MR3636639 doi:10.1353/ajm.2017.0014 arXiv:1508.02436
\item[] [6] E. Carneiro, F. Littmann, and J. D. Vaaler, Gaussian subordination for the Beurling-Selberg extremal problem, Trans. Amer. Math. Soc. 365 (2013), no. 7, 3493-3534. MR3042593 doi:10.1090/S0002-9947-2013-05716-9 arXiv:1008.4969
\item[] [7] E. Carneiro and J. D. Vaaler, Some extremal functions in Fourier analysis. II, Trans. Amer. Math. Soc. 362 (2010), no. 11, 5803-5843. MR2661497 doi:10.1090/S0002-9947-2010-04886-X arXiv:0809.4050
\item[] [8] E. Carneiro and J. D. Vaaler, Some extremal functions in Fourier analysis, III, Constr. Approx. 31 (2010), no. 2, 259-288. MR2581230 doi:10.1007/s00365-009-9050-6 arXiv:0809.4053
\item[] [9] H. Cohn, New upper bounds on sphere packings II, Geom. Topol. 6 (2002), 329-353. MR1914571 doi:10.2140/gt.2002.6.329 arXiv:math/0110010
\item[] [10] H. Cohn, Order and disorder in energy minimization, Proceedings of the International Congress of Mathematicians, Volume IV, 2416-2443, Hindustan Book Agency, New Delhi, 2010. MR2827978 doi:10.1142/9789814324359_0152 arXiv:1003.3053
\item[] [11] H. Cohn, Packing, coding, and ground states, in Mathematics and materials (M. J. Bowick, D. Kinderlehrer, G. Menon, and C. Radin, eds.), 45-102, IAS/Park City Math. Ser. 23, Amer. Math. Soc., Providence, RI, 2017. MR3700014 arXiv:1603.05202
\item[] [12] H. Cohn and N. Elkies, New upper bounds on sphere packings I, Ann. of Math. (2) 157 (2003), no. 2, 689-714. MR1973059 doi:10.4007/annals.2003.157.689 arXiv:math/0110009
\item[] [13] H. Cohn and A. Kumar, Universally optimal distribution of points on spheres, J. Amer. Math. Soc. 20 (2007), no. 1, 99-148. MR2257398 doi:10.1090/S0894-0347-06-00546-7 arXiv:math/0607446
\item[] [14] H. Cohn, A. Kumar, S. D. Miller, D. Radchenko, and M. Viazovska, The sphere packing problem in dimension 24, Ann. of Math. (2) 185 (2017), no. 3, 1017-1033. MR3664817 doi:10.4007/annals.2017.185.3.8 arXiv:1603.06518
\item[] [15] H. Cohn, A. Kumar, and A. Schürmann, Ground states and formal duality relations in the Gaussian core model, Phys. Rev. E (3) 80 (2009), no. 6, 061116, 7 pp. doi:10.1103/PhysRevE.80.061116 arXiv:0911.2169
\item[] [16] H. Cohn and J. Woo, Three-point bounds for energy minimization, J. Amer. Math. Soc. 25 (2012), no. 4, 929-958. MR2947943 doi:10.1090/S0894-0347-2012-00737-1 arXiv:1103.0485
\item[] [17] H. Cohn and Y. Zhao, Sphere packing bounds via spherical codes, Duke Math. J. 163 (2014), no. 10, 1965-2002. MR3229046 doi:10.1215/00127094-2738857 arXiv:1212.5966
\item[] [18] D. V. Gorbachev, An extremal problem for entire functions of exponential spherical type, which is connected with the Levenshtein bound for the density of a packing of \(\mathbb{R}^{n}\) by balls (Russian), Izv. Tul. Gos. Univ. Ser. Mat. Mekh. Inform. 6 (2000), no. 1, Matematika, 71-78. MR2018751
\item[] [19] S. W. Graham and J. D. Vaaler, A class of extremal functions for the Fourier transform, Trans. Amer. Math. Soc. 265 (1981), no. 1, 283-302. MR0607121 doi:10.2307/1998495
\item[] [20] J. J. Holt and J. D. Vaaler, The Beurling-Selberg extremal functions for a ball in Euclidean space, Duke Math. J. 83 (1996), no. 1, 202-248. MR1388849 doi:10.1215/S0012-7094-96-08309-X
\item[] [21] L. Hörmander, The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis, reprint of the second edition, Classics in Mathematics, Springer-Verlag, Berlin, 2003. MR1996773 doi:10.1007/978-3-642-61497-2
\item[] [22] R. A. Horn and C. R. Johnson, Matrix Analysis, second edition, Cambridge University Press, 2013. MR2978290
\item[] [23] G. A. Kabatyanskii and V. I. Levenshtein, Bounds for packings on a sphere and in space (Russian), Problemy Peredači Informacii 14 (1978), no. 1, 3-25; English translation in Problems of Information Transmission 14 (1978), no. 1, 1-17. MR0514023
\item[] [24] V. I. Levenšteǐn, On bounds for packings in \(n\)-dimensional Euclidean space (Russian), Dokl. Akad. Nauk SSSR 245 (1979), no. 6, 1299-1303; English translation in Soviet Math. Dokl. 20 (1979), no. 2, 417-421. MR529659
\end{itemize}
\begin{itemize}
\item[] [25] F. W. J. Olver, D. W. Lozier, R. F. Boisvert, and C. W. Clark, NIST Handbook of Mathematical Functions, National Institute of Standards and Technology, U.S. Department of Commerce, Washington, DC and Cambridge University Press, Cambridge, 2010. MR2723248 http://dlmf.nist.gov/
\item[] [26] G. Poltyrev, On coding without restrictions for the AWGN channel, IEEE Trans. Inform. Theory 40 (1994), no. 2, 409-417. doi:10.1109/18.312163
\item[] [27] J. Ramanathan, Methods of Applied Fourier Analysis, Applied and Numerical Harmonic Analysis, Birkhäuser Boston, Inc., Boston, MA, 1998. MR1632358 doi:10.1007/978-1-4612-1756-5
\item[] [28] P. Sarnak and A. Strömbergsson, Minima of Epstein's zeta function and heights of flat tori, Invent. Math. 165 (2006), no. 1, 115-151. MR2221138 doi:10.1007/s00222-005-0488-2
\item[] [29] A. Scardicchio, F. H. Stillinger, and S. Torquato, Estimates of the optimal density of sphere packings in high dimensions, J. Math. Phys. 49 (2008), no. 4, 043301, 15 pp. MR2412293 doi:10.1063/1.2897027 arXiv:0705.1482
\item[] [30] I. J. Schoenberg, Positive definite functions on spheres, Duke Math. J. 9 (1942), 96-108. MR0005922 doi:10.1215/S0012-7094-42-00908-6
\item[] [31] A. Selberg, Collected Papers II, reprint of the 1991 edition, Springer Collected Works in Mathematics, Springer, Heidelberg, 2014. MR3308963
\item[] [32] C. L. Siegel, A mean value theorem in geometry of numbers, Ann. of Math. (2) 46 (1945), 340-347. MR0012093 doi:10.2307/1969027
\item[] [33] B. Simon, Real Analysis, A Comprehensive Course in Analysis, Part 1, American Mathematical Society, Providence, RI, 2015. MR3408971
\item[] [34] F. H. Stillinger, Phase transitions in the Gaussian core system, J. Chem. Phys. 65 (1976), no. 10, 3968-3974. doi:10.1063/1.432891
\item[] [35] G. Szegö, Orthogonal Polynomials, fourth edition, AMS Colloquium Publications 23, American Mathematical Society, Providence, RI, 1975. MR0372517
\item[] [36] S. Torquato and F. H. Stillinger, New conjectural lower bounds on the optimal density of sphere packings, Experiment. Math. 15 (2006), no. 3, 307-331. MR2264469 http://projecteuclid.org/euclid.em/1175789761 arXiv:math/0508381
\item[] [37] J. D. Vaaler, Some extremal functions in Fourier analysis, Bull. Amer. Math. Soc. (N.S.) 12 (1985), no. 2, 183-216. MR0776471 doi:10.1090/S0273-0979-1985-15349-2
\item[] [38] S. Vance, Improved sphere packing lower bounds from Hurwitz lattices, Adv. Math. 227 (2011), 2144-2156. MR2803798 doi:10.1016/j.aim.2011.04.016 arXiv:1105.3779
\item[] [39] A. Venkatesh, A note on sphere packings in high dimension, Int. Math. Res. Not. IMRN 2013 (2013), 1628-1642. MR3044452 doi:10.1093/imrn/rns096
\item[] [40] M. S. Viazovska, The sphere packing problem in dimension 8, Ann. of Math. (2) 185 (2017), no. 3, 991-1015. MR3664816 doi:10.4007/annals.2017.185.3.7 arXiv:1603.04246
\item[] [41] G. N. Watson, A Treatise on the Theory of Bessel Functions, reprint of the second edition, Cambridge Mathematical Library, Cambridge University Press, Cambridge, 1995. MR1349110
\item[] [42] D. V. Widder, The Laplace Transform, Princeton University Press, Princeton, New Jersey, 1941. MR0005923
\end{itemize}

Microsoft Research New England, One Memorial Drive, Cambridge, MA 02142
E-mail address: cohn@microsoft.com
Department of Mathematics, Princeton University, Princeton NJ 08544
E-mail address: mdc4@math.princeton.edu