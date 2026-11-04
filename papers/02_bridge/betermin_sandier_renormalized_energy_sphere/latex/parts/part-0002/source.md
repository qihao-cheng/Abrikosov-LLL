Proof. Let \(\left(x_{1}, \ldots, x_{n}\right)\) be a minimizer of \(\bar{w}_{n}\). We define \(y_{i}:=T\left(x_{i}\right)\) for any \(1 \leq i \leq n\) and we notice that
\[
\int_{\mathbb{R}^{2}} \log \left(1+|x|^{2}\right) d \nu_{n}(x)=-2 \int_{\mathbb{R}^{2}} \log \left(\frac{1}{\sqrt{1+|x|^{2}}}\right) d \nu_{n}(x)=-2 \int_{\mathcal{S}} \log \|y-N\| d T \# \nu_{n}(y)
\]
and by Lemma 7.2, \(\left(y_{1}, \ldots, y_{n}\right)\) is a minimizer of \(\mathrm{E}_{\text {log }}\) on \(\mathcal{S}\).
Now, denoting by \(\sigma\) the normalized Haar measure on SO(3), for any point \(y_{0}\) on the sphere we have that the image of \(\sigma\) by the map \(R \rightarrow R\left(y_{0}\right)\) is the normalized uniform measure on the sphere. Therefore
\[
-\int_{\mathrm{SO}(3)}\left(\frac{2}{n} \sum_{i} \log \left\|R y_{i}-N\right\|\right) d \sigma(R)=-2 f_{\mathcal{S}} \log \|y-N\| d y,
\]
where \(f\) denotes the average with respect to the uniform measure on \(\mathcal{S}\). It follows that for some \(R_{1}\) the integrand of left-hand side is no greater than the right-hand side and that for some (possibly identical) \(R_{2}\) the reverse is true. Then since SO(3) is connected we may connect \(R_{1}\) and \(R_{2}\) by a continuous path, and we may further assume that \(R y_{i} \neq N\) for every \(i\) when \(R\) is along this path. Since the integrand of the left-hand side is continuous with respect to \(R\) on the path we deduce that there exists a rotated configuration \(\left(\bar{y}_{1}, \ldots, \bar{y}_{n}\right)\) such that
\[
\frac{1}{n} \sum_{i} \log \left\|\bar{y}_{i}-N\right\|=f_{\mathcal{S}} \log \|y-N\| d y .
\]
But, for any rotation \(R\) of \(\mathcal{S}\) the rotated configuration of points is still a minimizer. Thus, transporting back to \(\mathbb{R}^{2}\) with \(T^{-1}\), we obtain a minimizer \(\left(\bar{x}_{1}, \ldots, \bar{x}_{n}\right)\) of \(\bar{w}_{n}\) such that
\[
\frac{1}{n} \sum_{i} \log \left(1+\left|\bar{x}_{i}\right|^{2}\right)=\int_{\mathbb{R}^{2}} \log \left(1+|x|^{2}\right) d \mu_{V}(x) .
\]

If \(\left(x_{1}, \ldots, x_{n}\right)\) is a minimizer of \(w_{n}\) we use [4, Theorem 15] about the optimal point separation which yields the existence of constants \(C\) and \(n_{0}\) such that for any \(n \geq n_{0}\) and any minimizer \(\left\{y_{1}, \ldots, y_{n}\right\} \in \mathcal{S}^{n}\) of the logarithmic energy on the sphere, we have
\[
\min _{i \neq j}\left\|y_{i}-y_{j}\right\|>\frac{C}{\sqrt{n-1}} .
\]
Letting \(y_{i}=T\left(x_{i}\right)\) we have that \(\left(N, y_{1}, \ldots, y_{n}\right)\) is a minimizer of the logarithmic energy, hence for any \(1 \leq i \leq n\),
\[
\left\|y_{i}-N\right\|>\frac{C}{\sqrt{n-1}} .
\]
For \(n \geq n_{0}\) and \(\delta>0\) sufficiently small, we define, for any \(0<r \leq \delta\),
\[
k(r):=\#\left\{y_{i} \mid y_{i} \in B(N, r) \cap \mathcal{S}\right\},
\]
and \(r_{i}=\left\|y_{i}-N\right\|\). From the separation property there exists a constant \(C\) such that \(k(r) \leq C r^{2} n\) for any \(r\). Hence we have \(k(r)=0\) if \(r<1 / \sqrt{C n}\). Thus, using integration by parts, for some small enough \(c>0\) we have
\[
\begin{aligned}
-\sum_{y_{i} \in B(N, \delta)} \log r_{i} & =-\int_{c / \sqrt{n-1}}^{\delta} \log r d k(r) \\
& =-n(\delta) \log \delta+\int_{c / \sqrt{n-1}}^{\delta} \frac{k(r)}{r} d r
\end{aligned}
\]
\[
\leq-C n \delta^{2} \log \delta+C n \int_{c / \sqrt{n-1}}^{\delta} r d r \leq C \delta^{2} n|\log \delta|
\]
It follows that
\[
\lim _{\delta \rightarrow 0} \limsup _{n \rightarrow+\infty}-\frac{1}{n} \int_{B(N, \delta) \cap \mathcal{S}} \log \|y-N\| d T \# \nu_{n}(y)=\lim _{\delta \rightarrow 0} \limsup _{n \rightarrow+\infty}-\frac{1}{n} \sum_{y_{i} \in B(N, \delta)} \log \left\|y_{i}-N\right\|=0 .
\]
For every integer \(n\) and \(R>0\) we have
\[
\int_{\mathbb{R}^{2}} \log \left(1+|x|^{2}\right) d \nu_{n}(x)=\int_{B_{R}} \log \left(1+|x|^{2}\right) d \nu_{n}(x)+\int_{B_{R}^{c}} \log \left(1+|x|^{2}\right) d \nu_{n}(x)
\]
By Lemma 7.3, \(\nu_{n}\) goes weakly to the measure \(\mu_{V}\) on \(B_{R}\) for any \(R\) hence
\[
\lim _{R \rightarrow+\infty} \lim _{n \rightarrow+\infty} \int_{B_{R}} \log \left(1+|x|^{2}\right) d \nu_{n}(x)=\lim _{R \rightarrow+\infty} \int_{B_{R}} \log \left(1+|x|^{2}\right) d \mu_{V}(x)=\int_{\mathbb{R}^{2}} \log \left(1+|x|^{2}\right) d \mu_{V}(x),
\]
and from (7.2) we have
\[
\lim _{R \rightarrow+\infty} \limsup _{n \rightarrow+\infty} \frac{1}{n} \int_{B_{R}^{c}} \log \left(1+|x|^{2}\right) d \nu_{n}(x)=0
\]
Therefore, taking the limits \(n \rightarrow+\infty\) and then \(R \rightarrow+\infty\) in (7.3) we find
\[
\lim _{n \rightarrow+\infty} \int_{\mathbb{R}^{2}} \log \left(1+|x|^{2}\right) d \nu_{n}(x)=\int_{\mathbb{R}^{2}} \log \left(1+|x|^{2}\right) d \mu_{V}(x)
\]
The convergence is proved. \(\square\)

The following result proves the existence of the constant \(C\) in the Conjecture 1.2 of Rakhmanov, Saff and Zhou.

Theorem 7.5. We have
\[
\mathcal{E}_{\log }(n)=\left(\frac{1}{2}-\log 2\right) n^{2}-\frac{n}{2} \log n+\left(\frac{1}{\pi} \min _{\mathcal{A}_{1}} W+\frac{\log \pi}{2}+\log 2\right) n+o(n), \quad \text { as } n \rightarrow+\infty .
\]
Proof. As \(\mathrm{E}_{\text {log }}\) is invariant by translation of the 2 -sphere, we work on the sphere \(\tilde{\mathbb{S}}^{2}\) of radius 1 and centered at (0, 0, 1). Let \(\left(y_{1}, \ldots, y_{n}\right) \in \tilde{\mathbb{S}}^{2}\) be a minimizer of \(\mathrm{E}_{\text {log }}\). Without loss of generality, for any \(n\), we can choose this configuration such that \(y_{i} \neq N\) for any \(1 \leq i \leq n\). Hence there exists \(\left(x_{1}, \ldots, x_{n}\right)\) such that \(\frac{y_{i}}{2}=T\left(x_{i}\right)\) for any \(i\) and we get
\[
\begin{aligned}
\mathrm{E}_{\log }\left(y_{1}, \ldots, y_{n}\right) & =-\sum_{i \neq j}^{n} \log \left\|y_{i}-y_{j}\right\| \\
& =-\sum_{i \neq j}^{n} \log \left\|T\left(x_{i}\right)-T\left(x_{j}\right)\right\|-n(n-1) \log 2 \\
& =\bar{w}_{n}\left(x_{1}, \ldots, x_{n}\right)-n(n-1) \log 2 .
\end{aligned}
\]
By Lemma 7.2, \(\left(y_{1}, \ldots, y_{n}\right)\) is a minimizer of \(\mathrm{E}_{\text {log }}\) if and only if \(\left(x_{1}, \ldots, x_{n}\right)\) is a minimizer of \(\bar{w}_{n}\). By the lower bound (6.1) and the convergence of Lemma 7.4, we have, for some minimizer \(\left(\bar{x}_{1}, \ldots, \bar{x}_{n}\right)\) of \(\bar{w}_{n}\) :
\[
\liminf _{n \rightarrow+\infty} \frac{1}{n}\left[\bar{w}_{n}\left(\bar{x}_{1}, \ldots, \bar{x}_{n}\right)-n^{2} I_{V}\left(\mu_{V}\right)+\frac{n}{2} \log n\right]
\]
\[
\begin{aligned}
& =\liminf _{n \rightarrow+\infty} \frac{1}{n}\left[w_{n}\left(\bar{x}_{1}, \ldots, \bar{x}_{n}\right)-\sum_{i=1}^{n} \log \left(1+\left|\bar{x}_{i}\right|^{2}\right)-n^{2} I_{V}\left(\mu_{V}\right)+\frac{n}{2} \log n\right] \\
& \geq \alpha_{V}-\int_{\mathbb{R}^{2}} \log \left(1+|x|^{2}\right) d \mu_{V}(x) .
\end{aligned}
\]
The upper bound (6.2) and Lemma 7.2 yield, \(\left(x_{1}, \ldots, x_{n}\right)\) being a minimizer of \(w_{n}\) :
\[
\begin{aligned}
& \limsup _{n \rightarrow+\infty} \frac{1}{n}\left[\bar{w}_{n}\left(\bar{x}_{1}, \ldots, \bar{x}_{n}\right)-n^{2} I_{V}\left(\mu_{V}\right)+\frac{n}{2} \log n\right] \\
& \leq \limsup _{n \rightarrow+\infty} \frac{1}{n}\left[\bar{w}_{n}\left(x_{1}, \ldots, x_{n}\right)-n^{2} I_{V}\left(\mu_{V}\right)+\frac{n}{2} \log n\right] \\
& =\limsup _{n \rightarrow+\infty} \frac{1}{n}\left[w_{n}\left(x_{1}, \ldots, x_{n}\right)-\sum_{i=1}^{n} \log \left(1+\left|x_{i}\right|^{2}\right)-n^{2} I_{V}\left(\mu_{V}\right)+\frac{n}{2} \log n\right] \\
& =\alpha_{V}-\int_{\mathbb{R}^{2}} \log \left(1+|x|^{2}\right) d \mu_{V}(x)
\end{aligned}
\]
Thus, we get
\[
\lim _{n \rightarrow+\infty} \frac{1}{n}\left[\bar{w}_{n}\left(\bar{x}_{1}, \ldots, \bar{x}_{n}\right)-n^{2} I_{V}\left(\mu_{V}\right)+\frac{n}{2} \log n\right]=\alpha_{V}-\int_{\mathbb{R}^{2}} \log \left(1+|x|^{2}\right) d \mu_{V}(x)
\]
Therefore, we have the following asymptotic expansion, as \(n \rightarrow+\infty\), for some minimizer \(\left(\bar{x}_{1}, \ldots, \bar{x}_{n}\right)\) of \(\bar{w}_{n}\) :
\[
\begin{aligned}
& \bar{w}_{n}\left(\bar{x}_{1}, \ldots, \bar{x}_{n}\right) \\
& =n^{2} I_{V}\left(\mu_{V}\right)-\frac{n}{2} \log n+\left(\frac{1}{\pi} \min _{\mathcal{A}_{1}} W-\frac{1}{2} \int_{\mathbb{R}^{2}} m_{V}(x) \log m_{V}(x) d x-\int_{\mathbb{R}^{2}} V(x) d \mu_{V}(x)\right) n+o(n)
\end{aligned}
\]
We know that \(I_{V}\left(\mu_{V}\right)=\frac{1}{2}\) (see [3, Eq. (2.26)]) and
\[
\begin{aligned}
\int_{\mathbb{R}^{2}} \log \left(1+|x|^{2}\right) d \mu_{V}(x) & =\frac{1}{\pi} \int_{\mathbb{R}^{2}} \frac{\log \left(1+|x|^{2}\right)}{\left(1+|x|^{2}\right)^{2}} d x \\
& =2 \int_{0}^{+\infty} \frac{r \log \left(1+r^{2}\right)}{\left(1+r^{2}\right)^{2}} d r \\
& =-\left[\frac{\log \left(1+r^{2}\right)}{1+r^{2}}\right]_{0}^{+\infty}+\int_{0}^{+\infty} \frac{2 r}{\left(1+r^{2}\right)^{2}} d r \\
& =-\left[\frac{1}{1+r^{2}}\right]_{0}^{+\infty} \\
& =1
\end{aligned}
\]
Hence we obtain, as \(n \rightarrow+\infty\),
\[
\begin{aligned}
\bar{w}_{n}\left(\bar{x}_{1}, \ldots, \bar{x}_{n}\right) & =\frac{n^{2}}{2}-\frac{n}{2} \log n+\left(\frac{1}{\pi} \min _{\mathcal{A}_{1}} W+\frac{1}{2} \int \log \left(\pi\left(1+|x|^{2}\right)^{2}\right) d \mu_{V}(x)-1\right) n+o(n) \\
& =\frac{n^{2}}{2}-\frac{n}{2} \log n+\left(\frac{1}{\pi} \min _{\mathcal{A}_{1}} W+\frac{\log \pi}{2}+\int \log \left(1+|x|^{2}\right) d \mu_{V}(x)-1\right) n+o(n) \\
& =\frac{n^{2}}{2}-\frac{n}{2} \log n+\left(\frac{1}{\pi} \min _{\mathcal{A}_{1}} W+\frac{\log \pi}{2}\right) n+o(n),
\end{aligned}
\]
and the asymptotic expansion of \(\mathcal{E}_{\log }(n)\) is
\[
\mathcal{E}_{\log }(n)=\left(\frac{1}{2}-\log 2\right) n^{2}-\frac{n}{2} \log n+\left(\frac{1}{\pi} \min _{\mathcal{A}_{1}} W+\frac{\log \pi}{2}+\log 2\right) n+o(n) .
\] \(\square\)

Remark 7.6. It follows from the lower bound proved by Rakhmanov, Saff and Zhou [20, Theorem 3.1], that
\[
\begin{aligned}
\frac{1}{\pi} \min _{\mathcal{A}_{1}} W+\frac{\log \pi}{2}+\log 2 & =\lim _{n \rightarrow+\infty} \frac{1}{n}\left[\mathrm{E}_{\log }\left(y_{1}, \ldots, y_{n}\right)-\left(\frac{1}{2}-\log 2\right) n^{2}+\frac{n}{2} \log n\right] \\
& \geq-\frac{1}{2} \log \left[\frac{\pi}{2}\left(1-e^{-a}\right)^{b}\right]
\end{aligned}
\]
where \(a:=\frac{2 \sqrt{2 \pi}}{\sqrt{27}}(\sqrt{2 \pi+\sqrt{27}}+\sqrt{2 \pi})\) and \(b:=\frac{\sqrt{2 \pi+\sqrt{27}}-\sqrt{2 \pi}}{\sqrt{2 \pi+\sqrt{27}}+\sqrt{2 \pi}}\), and we get
\[
\min _{\mathcal{A}_{1}} W \geq-\frac{\pi}{2} \log \left[2 \pi^{2}\left(1-e^{-a}\right)^{b}\right] \approx-4.6842707 .
\]

\subsection*{7.3 Computation of renormalized energy for the triangular lattice and upper bound for the term of order \(n\)}

Sandier and Serfaty proved in [23, Lemma 3.3] that
\[
W\left(\Lambda_{1 / 2 \pi}\right)=-\frac{1}{2} \log \left(\sqrt{2 \pi b}|\eta(\tau)|^{2}\right),
\]
where \(\Lambda_{1 / 2 \pi}\) is the triangular lattice corresponding to the density \(m=1 / 2 \pi, \tau=a+i b=1 / 2+i \frac{\sqrt{3}}{2}\) and \(\eta\) is the Dedekind eta function defined, with \(q=e^{2 i \pi \tau}\), by
\[
\eta(\tau)=q^{1 / 24} \prod_{n \geq 1}\left(1-q^{n}\right) .
\]
We recall the Chowla-Selberg formula (see [8] or [9, Proposition 10.5.11] for details):
\[
4 \pi \sqrt{-D} b|\eta(\tau)|^{4}=\prod_{m=1}^{|D|} \Gamma\left(\frac{m}{|D|}\right)^{\frac{w}{2}\left(\frac{D}{m}\right)},
\]
for \(\tau\) a root of the integral quadratic equation \(\alpha z^{2}+\beta z+\gamma=0\) where \(D=\beta^{2}-4 \alpha \gamma<0,\left(\frac{D}{m}\right)\) is the Kronecker symbol, \(w\) the number of roots of unity in \(\mathbb{Q}(i \sqrt{-D})\) and when the class number of \(\mathbb{Q}(i \sqrt{-D})\) is equal to 1. In our case \(b=\sqrt{3} / 2, w=6, \alpha=\beta=\gamma=1\) because \(\tau\) is a root of unity, hence \(D=-3,\left(\frac{-3}{1}\right)=1\) and \(\left(\frac{-3}{2}\right)=-1\) by the Gauss Lemma. Finally we obtain
\[
|\eta(\tau)|^{4}=\frac{\Gamma(1 / 3)^{6} \sqrt{3}}{16 \pi^{4}} .
\]
Now it is possible to find the exact value of the renormalized energy of the triangular lattice \(\Lambda_{1}\) of density \(m=1\) :
\[
W\left(\Lambda_{1}\right)=2 \pi W\left(\Lambda_{1 / 2 \pi}\right)-\pi \frac{\log (2 \pi)}{2}
\]
\[
\begin{aligned}
& =-\pi \log \left(\sqrt{2 \pi b}|\eta(\tau)|^{2}\right)-\pi \frac{\log (2 \pi)}{2} \\
& =\pi \log \pi-\frac{\pi}{2} \log 3-3 \pi \log (\Gamma(1 / 3))+\frac{3}{2} \pi \log 2 \\
& =\pi \log \left(\frac{2 \sqrt{2} \pi}{\sqrt{3} \Gamma(1 / 3)^{3}}\right) \\
& \approx-4.1504128 .
\end{aligned}
\]
Thus, we get
\[
\begin{aligned}
& \frac{1}{\pi} W\left(\Lambda_{1}\right)+\frac{\log \pi}{2}+\log 2 \\
& =\frac{1}{\pi}\left(\pi \log \pi-\frac{\pi}{2} \log 3-3 \pi \log (\Gamma(1 / 3))+\frac{3}{2} \pi \log 2\right)+\frac{\log \pi}{2}+\log 2 \\
& =2 \log 2+\frac{1}{2} \log \frac{2}{3}+3 \log \frac{\sqrt{\pi}}{\Gamma(1 / 3)}=C_{B H S} \approx-0.0556053,
\end{aligned}
\]
and we find exactly the value \(C_{B H S}\) conjectured by Brauchart, Hardin and Saff in [6, Conjecture 4]. Therefore Conjecture 1.3 is true if and only if the triangular lattice \(\Lambda_{1}\) is a global minimizer of \(W\) among vector-fields in \(\mathcal{A}_{1}\), i.e.
\[
\min _{\mathcal{A}_{1}} W=W\left(\Lambda_{1}\right)=\pi \log \left(\frac{2 \sqrt{2} \pi}{\sqrt{3} \Gamma(1 / 3)^{3}}\right) .
\]
Thus we obtain the following result
Theorem 7.7. We have:
\begin{itemize}
\item[1.] It holds
\[
\lim _{n \rightarrow+\infty} \frac{1}{n}\left[\mathcal{E}_{\log }(n)-\left(\frac{1}{2}-\log 2\right) n^{2}+\frac{n}{2} \log n\right] \leq 2 \log 2+\frac{1}{2} \log \frac{2}{3}+3 \log \frac{\sqrt{\pi}}{\Gamma(1 / 3)} .
\]
\item[2.] Conjectures 1.3 and 1.4 are equivalent, i.e. \(\min _{\mathcal{A}_{1}} W=W\left(\Lambda_{1}\right) \Longleftrightarrow C=C_{B H S}\).
\end{itemize}

\section*{Appendix}

Here we prove the following
Proposition 7.8. Assume \(X\) is a Polish space \(X\), on which \(\mathbb{R}^{n}\) acts continuously. We denote this action \((\lambda, u) \rightarrow \theta_{\lambda} u\) and assume it is separately continuous w.r.t both \(\lambda \in \mathbb{R}^{n}\) and \(u \in X\). Assume \(P\) is a probability measure on \(\mathbb{R}^{n} \times X\) which for every \(\lambda\) is invariant under the map \((x, u) \rightarrow\left(x, \theta_{\lambda} u\right)\). Then, for any continuous function \(x \rightarrow \lambda(x)\) it holds that \(P\) is invariant under the map \((x, u) \rightarrow\left(x, \theta_{\lambda}(x) u\right)\).

Proof. Let \(\Phi\) be any bounded continuous function on \(\mathbb{R}^{n} \times X\), we need to prove that for any continuous function \(x \rightarrow \lambda(x)\)
\[
\int \Phi(x, u) d P(x, u)=\int \Phi\left(x, \theta_{\lambda(x)} u\right) d P(x, u)
\]
for any integer \(k>0\) we let \(\left\{\chi_{i, k}\right\}_{i}\) be a partition of unity on \(\mathbb{R}^{n}\) subordinate to the covering of \(\mathbb{R}^{n}\) by balls of radius \(1 / k\), and we let \(x_{i, k}\) belong to the support of \(\chi_{i, k}\). Then, from the continuity of \(\Phi, \lambda\) and \(\theta\), it is straightforward to check that for every \((x, u) \in \mathbb{R}^{n} \times X\) we have
\[
\lim _{k \rightarrow+\infty} \sum_{i} \chi_{i, k}(x) \Phi\left(x, \theta_{\lambda\left(x_{i, k}\right)} u\right)=\Phi\left(x, \theta_{\lambda(x)} u\right) .
\]

It follows by dominated convergence that
\[
\lim _{k \rightarrow+\infty} \sum_{i} \int \chi_{i, k}(x) \Phi\left(x, \theta_{\lambda\left(x_{i, k}\right)} u\right) d P(x, u)=\int \Phi\left(x, \theta_{\lambda(x)} u\right) d P(x, u)
\]
But by the invariance of \(P\) we have
\[
\int \chi_{i, k}(x) \Phi\left(x, \theta_{\lambda\left(x_{i, k}\right)} u\right) d P(x, u)=\int \chi_{i, k}(x) \Phi(x, u) d P(x, u)
\]
hence
\[
\sum_{i} \int \chi_{i, k}(x) \Phi\left(x, \theta_{\lambda\left(x_{i, k}\right)} u\right) d P(x, u)=\int \Phi(x, u) d P(x, u)
\]
Replacing (7.4) we get the desired result. \(\square\)

Acknowledgements: We are grateful to Adrien Hardy, Edward B. Saff and Sylvia Serfaty for their interest and helpful discussions. We are also grateful to the anonymous referees for their suggestions, remarks and patience in reading the manuscript.

\section*{References}
\begin{itemize}
\item[] [1] T. Bloom, N. Levenberg, and F. Wielonsky. Logarithmic Potential Theory and Large Deviation. Computational Methods and Function Theory, 15(4):555-594, 2015.
\item[] [2] A. Braides. Gamma-Convergence for Beginners. Oxford University Press, 2002.
\item[] [3] J. S. Brauchart. Optimal Logarithmic Energy Points on the Unit Sphere. Mathematics of Computation, 77:1599-1613, 2008.
\item[] [4] J. S. Brauchart, P. D. Dragnev, and E. B. Saff. Riesz External Field Problems on the Hypersphere and Optimal Point Separation. Potential Analysis, pages 1-32, 2014.
\item[] [5] J. S. Brauchart and P. Grabner. Distributing Many Points on Spheres: Minimal Energy and Designs. J. Complexity, 31:293-326, 2015.
\item[] [6] J. S. Brauchart, D. P. Hardin, and E. B. Saff. The Next-Order Term for Optimal Riesz and Logarithmic Energy Asymptotics on the Sphere. Contemporary Mathematics, 578:31-61, 2012.
\item[] [7] P. Chiu. Height of Flat Tori. Proceedings of the American Mathematical Society, 125:723-730, 1997.
\item[] [8] S. Chowla and A. Selberg. On Epstein's Zeta-Function. Proceedings of the National Academy of Sciences of the United States of America, 35(7):371-374, 1949.
\item[] [9] H. Cohen. Number theory II: Analytic and Modern Methods. Springer, 2007.
\item[] [10] R. Coulangeon and G. Lazzarini. Spherical Designs and Heights of Euclidean Lattices. Journal of Number Theory, 141:288-315, 2014.
\item[] [11] Peter Dragnev. On the Separation of Logarithmic Points on the Sphere. Approximation Theory X: Abstract and Classical Analysis, pages 137-144, 2002.
\item[] [12] O. Frostman. Potentiel d'équilibre et capacité des ensembles. PhD thesis, Faculté des Sciences de Lund, 1935.
\end{itemize}
\begin{itemize}
\item[] [13] A. Hardy. A Note on Large Deviations for 2D Coulomb Gas with Weakly Confining Potential. Electronic Communications in Probability, 17(19):1-12, 2012.
\item[] [14] A. Hardy and A. B. J. Kuijlaars. Weakly Admissible Vector Equilibrium Problems. Journal of Approximation Theory, 164:854-868, June 2012.
\item[] [15] A. B. J. Kuijlaars and E. B. Saff. Distributing Many Points on a Sphere. Mathematical Intelligencer, 19:5-11, 1997.
\item[] [16] A. B. J. Kuijlaars and E. B. Saff. Asymptotics For Minimal Discrete Energy on the Sphere. Transactions of the American Mathematical Society, 350(2):523-538, 1998.
\item[] [17] T. Leblé. A Uniqueness Result for Minimizers of the 1D Log-gas Renormalized Energy. Journal of Functional Analysis, 268(7):1649-1677, 2015.
\item[] [18] H. L. Montgomery. Minimal Theta Functions. Glasgow Mathematical Journal, 30, 1988.
\item[] [19] B. Osgood, R. Phillips, and P. Sarnak. Extremals of Determinants of Laplacians. Journal of Functional Analysis, 80:148-211, 1988.
\item[] [20] E. A. Rakhmanov, E. B. Saff, and Y. M. Zhou. Minimal Discrete Energy on the Sphere. Mathematical Research Letters, 1:647-662, 1994.
\item[] [21] E. A. Rakhmanov, E. B. Saff, and Y. M. Zhou. Electrons on the Sphere. Computational Methods and Function Theory, pages 111-127, 1995.
\item[] [22] E. B. Saff and V. Totik. Logarithmic Potentials with External Fields, volume 316 of Grundlehren der Mathematischen Wissenschaften [Fundamental Principles of Mathematical Sciences]. Springer-Verlag, Berlin, 1997.
\item[] [23] E. Sandier and S. Serfaty. From the Ginzburg-Landau Model to Vortex Lattice Problems. Communications in Mathematical Physics, 313(3):635-743, 2012.
\item[] [24] E. Sandier and S. Serfaty. 2d Coulomb gases and the renormalized energy. Ann. Probab., 43(4):2026-2083, 2015.
\item[] [25] S. Serfaty. Ginzburg-Landau Vortices, Coulomb Gases, and Renormalized Energies. Journal of Statistical Physics, 154(3):660-680, 072013.
\item[] [26] S. Smale. Mathematical Problems for the Next Century. Mathematical Intelligencer, 20:7-15, 1998.
\item[] [27] G. Wagner. On Means of Distances on the Surface of a Sphere. II. Upper Bounds. Pacific Journal of Mathematics, 154:381-396, 1992.
\end{itemize}

LAURENT BETERMIN
Institut für Angewandte Mathematik, Interdisciplinary Center for Scientific Computing (IWR), Universität Heidelberg, Im Neuenheimer Feld 205, 69120 Heidelberg. Deutschland
betermin@uni-heidelberg.de
ETIENNE SANDIER
Université Paris-Est, LAMA - CNRS UMR 8050,

61, Avenue du Général de Gaulle, 94010 Créteil. France
\& Institut Universitaire de France
sandier@u-pec.fr