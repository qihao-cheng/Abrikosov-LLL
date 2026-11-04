We can rewrite the last integrand in (5.12) using
\[
\begin{aligned}
\left.\mathcal{K}\right|_{2-d / 2} ^{z}\left(T+T^{-1}-2 I\right)= & \left.\frac{1}{2} \mathcal{K}_{+}\right|_{2-d / 2} ^{z}\left(T+T^{-1}-2 I\right) \\
& +\left.\frac{1}{2} \mathcal{K}_{-}\right|_{2-d / 2} ^{z}\left(T+T^{-1}-2 I\right) \\
= & \left.\mathcal{K}_{+}\right|_{2-d / 2} ^{z} S-\left.\mathcal{K}_{-}\right|_{2-d / 2} ^{z} S \\
= & \left.2 \widehat{\mathcal{K}}\right|_{2-d / 2} ^{z} S \\
= & -\left.\left.2 \mathcal{K}\right|_{d / 2} ^{\tau} S\right|_{2-d / 2} ^{z} S
\end{aligned}
\]

\begin{figure}
\includegraphics[alt={},max width=\textwidth]{https://cdn.mathpix.com/cropped/09e838ae-4a79-406d-bc21-4d249ad811be-072.jpg?height=615&width=1274&top_left_y=410&top_left_x=419}
\captionsetup{labelformat=empty}
\caption{Figure 5.3. The contours \(\alpha_{-1}, \alpha_{0}, \alpha_{1}, \alpha_{\infty}, S T \alpha_{-1}\), and \(S T^{-1} \alpha_{1}\) superimposed on the fundamental domain \(\mathcal{D}\) shown in Figure 4.1. All four contours on the left share a common terminus at \(6 i / 5\), with \(\alpha_{-1}, \alpha_{0}\), and \(\alpha_{1}\) ending there and \(\alpha_{\infty}\) starting there, while those on the right go from \(i \infty\) to \(-1 /( \pm 1+6 i / 5)\).}
\end{figure}
by Proposition 4.10, the definition of \(\widetilde{\mathcal{I}}_{ \pm}\)from (3.15), and (4.20). Thus,
\[
\begin{aligned}
F(\tau, r)= & i \int_{\alpha_{1}} \mathcal{K}(\tau, z-1) e^{\pi i r^{2} z} d z+i \int_{\alpha_{-1}} \mathcal{K}(\tau, z+1) e^{\pi i r^{2} z} d z \\
& -2 i \int_{\alpha_{0}} \mathcal{K}(\tau, z) e^{\pi i r^{2} z} d z \\
& -2 i \int_{\alpha_{\infty}}\left(\left.\left.\mathcal{K}\right|_{d / 2} ^{\tau} S\right|_{2-d / 2} ^{z} S\right)(\tau, z) e^{\pi i r^{2} z} d z
\end{aligned}
\]

If we instead start with formula (5.2) for \(\widetilde{F}=-\left.F_{2}\right|_{d / 2} ^{\tau} S\), or with (5.1) for \(\left.F_{2}\right|_{d / 2} ^{\tau} T S\) or \(\left.F_{2}\right|_{d / 2} ^{\tau} T^{-1} S\), then no poles are encountered in these contour shifts, again because of the residue formula from part (3) of Theorem 4.3. Thus after a change of variables (5.13) generalizes to
\[
\begin{aligned}
\Phi(\tau, r)= & i \int_{S T-1}\left(\left.\left.\mathcal{K}\right|_{d / 2} ^{\tau} \gamma\right|_{2-d / 2} ^{z} S\right)(\tau, z) e^{\pi i r^{2}(1-1 / z)} \frac{d z}{z^{d / 2}} \\
& +i \int_{S T \alpha_{-1}}\left(\left.\left.\mathcal{K}\right|_{d / 2} ^{\tau} \gamma\right|_{2-d / 2} ^{z} S\right)(\tau, z) e^{\pi i r^{2}(-1-1 / z)} \frac{d z}{z^{d / 2}} \\
& -2 i \int_{S \alpha_{0}}\left(\left.\left.\mathcal{K}\right|_{d / 2} ^{\tau} \gamma\right|_{2-d / 2} ^{z} S\right)(\tau, z) e^{\pi i r^{2}(-1 / z)} \frac{d z}{z^{d / 2}} \\
& -2 i \int_{\alpha_{\infty}}\left(\left.\left.\mathcal{K}\right|_{d / 2} ^{\tau} S \gamma\right|_{2-d / 2} ^{z} S\right)(\tau, z) e^{\pi i r^{2} z} d z,
\end{aligned}
\]
where \((\Phi, \gamma)\) is one of the four pairs
\[
\begin{array}{ll}
(F, I), & (-\widetilde{F}, S), \\
\left(\left.F_{2}\right|_{d / 2} ^{\tau} T S, T S\right), & \left(\left.F_{2}\right|_{d / 2} ^{\tau} T^{-1} S, T^{-1} S\right),
\end{array}
\]
and we assume \(-1 \leq \operatorname{Re}(\tau) \leq 1\) and \(\operatorname{Im}(\tau)\) is large. Note that these pairs are exactly the cases we must analyze to treat the four cusps of \(\mathcal{D}\). Since
\[
\mathcal{K}=\frac{1}{2}\left(\mathcal{K}_{+}+\mathcal{K}_{-}\right) \quad \text { and } \quad \widehat{\mathcal{K}}=-\left.\mathcal{K}\right|_{d / 2} ^{\tau} S=\frac{1}{2}\left(\mathcal{K}_{+}-\mathcal{K}_{-}\right),
\]
estimates on the first two kernels in (5.15) are provided in (4.42), and estimates on the last two kernels are provided in (4.40).

Though its derivation initially assumed \(|r|\) large, formula (5.14) actually gives an analytic continuation to all \(r \in \mathbb{R}\), as can be seen from (4.40) and (4.42), which show that each of its four integrals is absolutely convergent and can be differentiated under the integral sign. In particular, letting
\[
e_{k, \ell}(z, r)=r^{k} \frac{d^{\ell}}{d r^{\ell}} e^{\pi i z r^{2}},
\]
we have
\[
\begin{aligned}
r^{k} \frac{d^{\ell}}{d r^{\ell}} \Phi(\tau, r)= & i \int_{S T^{-1} \alpha_{1}}\left(\left.\left.\mathcal{K}\right|_{d / 2} ^{\tau} \gamma\right|_{2-d / 2} ^{z} S\right)(\tau, z) e_{k, \ell}(1-1 / z, r) \frac{d z}{z^{d / 2}} \\
& +i \int_{S T \alpha_{-1}}\left(\left.\left.\mathcal{K}\right|_{d / 2} ^{\tau} \gamma\right|_{2-d / 2} ^{z} S\right)(\tau, z) e_{k, \ell}(-1-1 / z, r) \frac{d z}{z^{d / 2}} \\
& -2 i \int_{S \alpha_{0}}\left(\left.\left.\mathcal{K}\right|_{d / 2} ^{\tau} \gamma\right|_{2-d / 2} ^{z} S\right)(\tau, z) e_{k, \ell}(-1 / z, r) \frac{d z}{z^{d / 2}} \\
& -2 i \int_{\alpha_{\infty}}\left(\left.\left.\mathcal{K}\right|_{d / 2} ^{\tau} S \gamma\right|_{2-d / 2} ^{z} S\right)(\tau, z) e_{k, \ell}(z, r) d z .
\end{aligned}
\]
Claims (5.9)-(5.11) are now reduced to bounding the four integrals in (5.17). Each of these four contours in (5.17) lies above \(\operatorname{Im}(z)=1 / 3\), and consists of a semi-infinite ray along the imaginary axis (possibly) together with a compact curve in \(\mathbb{H}\) (see Figure 5.3). Thus for \(\operatorname{Im}(\tau)\) sufficiently large the only \(\operatorname{SL}_{2}(\mathbb{Z})\) -translates of \(\tau\) near any of these contours are \(\tau-1, \tau\), and \(\tau+1\), which can only possibly contribute poles for \(z\) on the imaginary axis portion of the contour.

We shift the contours (if necessary) to keep \(z\) at distance at least 1/4 from any of these potential poles, in particular by taking the integration over \(C_{1} \cup C_{2} \cup C_{3}\), where \(C_{1}\) runs along the compact curve and the imaginary axis between \(i\) and \(i(\operatorname{Im}(\tau)-1 / 4), C_{2}\) is a contour between \(i(\operatorname{Im}(\tau)-1 / 4)\) and \(i(\operatorname{Im}(\tau)+1 / 4)\) keeping distance at least 1/4 from any \(\operatorname{SL}_{2}(\mathbb{Z})\)-translate of \(\tau\), and \(C_{3}\) runs along the imaginary axis between \(i(\operatorname{Im}(\tau)+1 / 4)\) and \(\infty\) (see Figure 5.4).

\begin{figure}
\includegraphics[alt={},max width=\textwidth]{https://cdn.mathpix.com/cropped/09e838ae-4a79-406d-bc21-4d249ad811be-074.jpg?height=703&width=1275&top_left_y=409&top_left_x=419}
\captionsetup{labelformat=empty}
\caption{Figure 5.4. The contours \(C_{1}, C_{2}\), and \(C_{3}\) (shown here for \(S T \alpha_{-1}\) ) keep distance at least 1/4 from any \(\mathbb{Z}\)-translate of \(\tau\).}
\end{figure}

Next we use (5.16) with the estimates (4.40) and (4.42) from Lemma 4.11 to bound the kernel factors by positive linear combinations of terms of the form
\[
\left|\frac{e^{\pi i\left(B_{\tau} \tau+B_{z} z\right)} \tau^{2} z^{2}}{\Delta(\tau) \Delta(z)(j(\tau)-j(z))}\right|,
\]
with the integers \(B_{\tau}\) and \(B_{z}\) coming from the exponents on the right sides of those bounds. We claim this last expression is itself bounded by a constant multiple of
\[
\left|\frac{e^{\pi i\left(B_{\tau} \tau+B_{z} z\right)} \tau^{2} z^{2}}{e^{2 \pi i \tau}-e^{2 \pi i z}}\right|
\]
for \(\operatorname{Im}(z) \geq 1 / 3\) and sufficiently large \(\operatorname{Im}(\tau)\). Indeed, writing \(j\) 's \(q\)-expansion (2.5) as
\[
j(w)=J\left(e^{2 \pi i w}\right)=e^{-2 \pi i w}+744+\widetilde{J}\left(e^{2 \pi i n w}\right),
\]
where \(\widetilde{J}(u)=\sum_{n \geq 1} c_{j}(n) u^{n}\), we see that \(\widetilde{J}^{\prime}(u)=O(1)\) as \(|u| \rightarrow 0\) and hence
\[
j(\tau)-j(z)=J\left(e^{2 \pi i \tau}\right)-J\left(e^{2 \pi i z}\right)=e^{-2 \pi i \tau}-e^{-2 \pi i z}+\int_{e^{2 \pi i z}}^{e^{2 \pi i \tau}} \widetilde{J}^{\prime}(u) d u,
\]
which is \(\left(e^{2 \pi i z}-e^{2 \pi i \tau}\right)\left(e^{-2 \pi i(\tau+z)}+O(1)\right)\) for \(\operatorname{Im}(\tau), \operatorname{Im}(z) \geq 1 / 3\). Furthermore, the product formula for \(\Delta\) implies that \(|\Delta(z)| \gg\left|e^{2 \pi i z}\right|\) for \(\operatorname{Im}(z) \geq 1 / 3\), where \(\gg\) indicates inequality up to a positive constant factor. Hence for sufficiently large \(\operatorname{Im}(\tau)\), the \(O(1)\) term is less than half the \(e^{-2 \pi i(\tau+z)}\) to which it is added, so \(|\Delta(\tau) \Delta(z)(j(\tau)-j(z))| \gg\left|e^{2 \pi i \tau}-e^{2 \pi i z}\right|\), and the claim follows.

To deal with the functions \(e_{k, \ell}\) appearing in (5.17), we note that for each \(k\) and \(\ell\), there exists a constant \(A\) such that
\[
\max _{r \in \mathbb{R}}\left|r^{k} \frac{d^{\ell}}{d r^{\ell}} e^{\pi i z r^{2}}\right| \ll|z|^{A},
\]
and the same holds if \(z\) is replaced with \(-1 / z, 1-1 / z\), or \(-1-1 / z\) on the left side of the inequality (this follows from (5.5) and \(\operatorname{Im}(-1 / z)=\operatorname{Im}(z) /|z|^{2}\) ). We can assume that \(A \geq 0\) because \(\operatorname{Im}(z)\) is bounded away from 0 . We have thus reduced the verification of (5.9)-(5.11) to estimates for large \(\operatorname{Im}(\tau)\) of the three integrals
\[
I_{j}(\tau)=\int_{C_{j}}\left|\frac{e^{\pi i\left(B_{\tau} \tau+B_{z} z\right)}}{e^{2 \pi i \tau}-e^{2 \pi i z}}\right||z|^{A} d z
\]
for \(j=1,2,3\), where \(A\) is a positive integer depending on \(k\) and \(\ell\). In all cases
\[
1 \leq B_{z} \leq 2 \quad \text { and } \quad B_{\tau}+B_{z} \geq 2,
\]
by (4.39).
For \(z \in C_{1}\), the denominator \(\left|e^{2 \pi i \tau}-e^{2 \pi i z}\right|\) in (5.18) is at least a constant multiple of \(\left|e^{2 \pi i z}\right|\), and
\[
\left|I_{1}(\tau)\right| \ll|\tau|^{A} e^{-\pi B_{\tau} \operatorname{Im}(\tau)}\left(1+\int_{1}^{\operatorname{Im}(\tau)-1 / 4} e^{\left(2-B_{z}\right) \pi t} d t\right)
\]
which is \(O\left(e^{-\pi\left(B_{\tau}+B_{z}-2\right) \operatorname{Im}(\tau)}|\tau|^{A+1}\right)\); note that in the displayed formula above, the term 1 inside the parentheses accounts for the portion of the contour below imaginary part 1. Next, let \(z \in C_{2}\), which keeps distance at least 1/4 from all integral translates of \(\tau\), but has imaginary part within 1/4 of \(\operatorname{Im}(\tau)\); that is,
\[
z-\tau \in\left\{w \in \mathbb{C}:|\operatorname{Im}(w)| \leq \frac{1}{4} \text { and }|w-n| \geq \frac{1}{4} \text { for all } n \in \mathbb{Z}\right\} \text {. }
\]
The image of this last region under the map \(w \mapsto e^{2 \pi i w}\) is compact but omits 1, and hence is bounded away from 1. It follows that the denominator \(\left|e^{2 \pi i \tau}-e^{2 \pi i z}\right|=e^{-2 \pi \operatorname{Im}(\tau)}\left|1-e^{2 \pi i(z-\tau)}\right|\) is at least some constant multiple of \(e^{-2 \pi \operatorname{Im}(\tau)}\). Consequently,
\[
\left|I_{2}(\tau)\right| \ll e^{-\pi\left(B_{\tau}+B_{z}-2\right) \operatorname{Im}(\tau)}|\tau|^{A} .
\]
Finally, for \(z \in C_{3}\) the denominator satisfies \(\left|e^{2 \pi i \tau}-e^{2 \pi i z}\right| \gg\left|e^{2 \pi i \tau}\right|\), and the fact that \(B_{z} \geq 1\) allows us to show
\[
\begin{aligned}
\left|I_{3}(\tau)\right| & \leq e^{-\pi\left(B_{\tau}-2\right) \operatorname{Im}(\tau)} \int_{\operatorname{Im}(\tau)+1 / 4}^{\infty} e^{-\pi B_{z} t} t^{A} d t \\
& \ll e^{-\pi\left(B_{\tau}+B_{z}-2\right) \operatorname{Im}(\tau)}|\tau|^{A} .
\end{aligned}
\]

Combined, \(I_{1}(\tau)+I_{2}(\tau)+I_{3}(\tau)=O\left(e^{-\pi\left(B_{\tau}+B_{z}-2\right) \operatorname{Im}(\tau)}|\tau|^{A+1}\right)\). Thus (5.9) follows, since \(B_{\tau}+B_{z}=2\) in all cases in (4.40) (recall (5.16)). Finally, the estimates (4.42) imply (5.10) (with \(B_{\tau}+B_{z}=3\) ) and (5.11) (with \(B_{\tau}+B_{z}=5\) ), which completes the proof of Theorem 1.7.
5.3. Proof of Theorem 1.9. The following lemma is a direct consequence of applying Lemma 4.6 to the eigenfunctions \(g \pm \widetilde{g}\) of \(\left.\right|_{d / 2} S\) :
\[
\begin{aligned}
& g(\tau+2)-2 g(\tau+1)+g(\tau)=0, \\
& \widetilde{g}(\tau+2)-2 \widetilde{g}(\tau+1)+\widetilde{g}(\tau)=0, \\
& \quad g(\tau)+(i / \tau)^{d / 2} \widetilde{g}(-1 / \tau)=0,
\end{aligned}
\]
and \(g(\tau), \widetilde{g}(\tau)=o\left(e^{-2 \pi\left(n_{0}-1\right) \operatorname{Im}(\tau)}\right)\) as \(\operatorname{Im}(\tau) \rightarrow \infty\) with \(-1 \leq \operatorname{Re}(\tau) \leq 1\), then \(g=\widetilde{g}=0\).

Recall that the conditions of Theorem 3.1 for \(F(\tau, x)\) and \(\widetilde{F}(\tau, x)\) were shown to hold in the previous subsection. Therefore \(F(\tau, x)\) and \(\widetilde{F}(\tau, x)\) have the form (3.1) and (3.2), and it follows that they and their partial derivatives of all orders in \(x\) are \(o\left(e^{-2 \pi\left(n_{0}-1\right) \operatorname{Im}(\tau)}\right)\) as \(\operatorname{Im}(\tau) \rightarrow \infty\), for any fixed \(x\). Furthermore, for any fixed \(x\), the functions \(F(\tau, x)\) and \(\widetilde{F}(\tau, x)\) satisfy the first two equations in (5.19), and an inhomogeneous variant of the third, in which the right side is replaced by \(e^{\pi i \tau|x|^{2}}\). For \(m \geq n_{0}\) and \(|x|=\sqrt{2 m}\), the pair of functions \(g(\tau)=F(\tau, \sqrt{2 m})-e^{2 \pi i m \tau}\) and \(\widetilde{g}(\tau)=\widetilde{F}(\tau, \sqrt{2 m})\) satisfies (5.19), since \(e^{2 \pi i m \tau}\) is periodic. Thus the lemma shows \(g\) and \(\widetilde{g}\) are identically zero, i.e.,
\[
F(\tau, \sqrt{2 m})=e^{2 \pi i m \tau} \quad \text { and } \quad \widetilde{F}(\tau, \sqrt{2 m})=0 .
\]
In terms of the coefficients of the Fourier series expansion (1.6), we deduce for \(m, n \geq n_{0}\) that \(a_{n}(\sqrt{2 m})=\delta_{n, m}\) and \(b_{n}(\sqrt{2 m})=\widetilde{a}_{n}(\sqrt{2 m})=\widetilde{b}_{n}(\sqrt{2 m})=0\).

Next consider the radial derivatives (i.e., derivatives with respect to \(r=|x|\) ) of equations (1.8)-(1.10), which again have unique solutions for any fixed \(x\) by the same logic as above. Suppose \(n, m \geq n_{0}\). At \(|x|=\sqrt{2 m}\) we similarly deduce that \(\frac{\partial F}{\partial r}(\tau, \sqrt{2 m})=2 \pi i \sqrt{2 m} \tau e^{2 \pi i m \tau}\) and \(\frac{\partial \widetilde{F}}{\partial r}(\tau, \sqrt{2 m})=0\), from which we obtain \(b_{n}^{\prime}(\sqrt{2 m})=\delta_{n, m}\) and \(a_{n}^{\prime}(\sqrt{2 m})=\widetilde{a}_{n}^{\prime}(\sqrt{2 m})=\widetilde{b}_{n}^{\prime}(\sqrt{2 m})=0\).

Applying the Fourier transform \(\mathcal{F}_{x}\) in \(x\) and replacing \(\tau\) with \(-1 / \tau\) in equations (1.8)-(1.10) shows that if \((F(\tau, x), \widetilde{F}(\tau, x))\) is a solution to these three equations, then so is \(\left(\mathcal{F}_{x} \widetilde{F}(\tau, x), \mathcal{F}_{x} F(\tau, x)\right)\). Applying the lemma to the difference of these two solutions shows that \(\widetilde{F}(\tau, x)=\mathcal{F}_{x} F(\tau, x)\). In terms of the Fourier series (1.6) and (1.7), \(\widetilde{a}_{n}=\widehat{a}_{n}\) and \(\widetilde{b}_{n}=\widehat{b}_{n}\). This shows that (1.4) is in fact inverse to the map in the statement of Theorem 1.9. The image of the latter map is contained in \(\mathcal{S}(\mathbb{N})^{4}\) because of the decay of Schwartz functions, and the image of the inverse map is a radial Schwartz function because the radial
seminorms of the interpolation basis grow at most polynomially by Theorem 3.1. This completes the proof of Theorem 1.9.
5.4. Integral formulas for the interpolation basis. We can now prove integral formulas for the interpolation basis, which generalize the formulas for the sphere packing auxiliary functions from [53, 15]. These formulas are not needed to prove the interpolation theorem or universal optimality, but they are of interest in their own right, and they help clarify the relationship with the sphere packing constructions.

We begin by noting that for \(z\) in any fixed compact subset of \(\mathbb{H}\), whenever \(\operatorname{Im}(\tau)\) is sufficiently large the kernels can be expanded as
\[
\mathcal{K}(\tau, z)=\sum_{n \geq n_{0}} \alpha_{n}(z) e^{2 \pi i n \tau}+2 \pi i \tau \sum_{n \geq n_{0}} \sqrt{2 n} \beta_{n}(z) e^{2 \pi i n \tau}
\]
and
\[
\widehat{\mathcal{K}}(\tau, z)=\sum_{n \geq n_{0}} \widetilde{\alpha}_{n}(z) e^{2 \pi i n \tau}+2 \pi i \tau \sum_{n \geq n_{0}} \sqrt{2 n} \widetilde{\beta}_{n}(z) e^{2 \pi i n \tau}
\]
for some functions \(\alpha_{n}, \beta_{n}, \widetilde{\alpha}_{n}\), and \(\widetilde{\beta}_{n}\) that depend only on the dimension \(d \in\{8,24\}\). The existence of expansions of these forms is ensured by parts (2) and (4) of Theorem 4.3. To obtain the explicit expansions, we use the \(q\)-series in \(\tau\) for the quasimodular forms appearing in the explicit constructions of \(\mathcal{K}\) and \(\widehat{\mathcal{K}}\), as well as the analogous expansions of \(\mathcal{L}\) and \(\mathcal{L}_{S}\), and we write
\[
\frac{1}{j(\tau)-j(z)}=\sum_{n \geq 0} \frac{j(z)^{n}}{j(\tau)^{n+1}}
\]
to deal with the factor of \(j(\tau)-j(z)\) in the denominator. (Note that \(1 / j(\tau)\) has an expansion in terms of positive powers of \(e^{2 \pi i \tau}\).)

Proposition 5.4. For \(d \in\{8,24\}\), the interpolation basis functions from Theorem 1.7 satisfy
\[
a_{n}(r)=4 \sin \left(\pi r^{2} / 2\right)^{2} \int_{0}^{\infty} \alpha_{n}(i t) e^{-\pi r^{2} t} d t
\]
and
\[
b_{n}(r)=4 \sin \left(\pi r^{2} / 2\right)^{2} \int_{0}^{\infty} \beta_{n}(i t) e^{-\pi r^{2} t} d t
\]
whenever \(r^{2}>2 n\), and
\[
\widetilde{a}_{n}(r)=4 \sin \left(\pi r^{2} / 2\right)^{2} \int_{0}^{\infty} \widetilde{\alpha}_{n}(i t) e^{-\pi r^{2} t} d t
\]
and
\[
\widetilde{b}_{n}(r)=4 \sin \left(\pi r^{2} / 2\right)^{2} \int_{0}^{\infty} \widetilde{\beta}_{n}(i t) e^{-\pi r^{2} t} d t
\]
whenever \(r^{2}>0\) for \(d=8\), and whenever \(r^{2}>2\) for \(d=24\).

In other words, the interpolation basis functions are integral transforms of the coefficients in the series expansions of \(\mathcal{K}\) and \(\widehat{\mathcal{K}}\). As usual, one can meromorphically continue the integrals in \(r\) by removing the non-decaying terms from the \(q\)-expansion of the integrand and handling them separately. Specifically, one can show (using the proof of Proposition 5.4 and the explicit formulas for the kernels \(\mathcal{K}\) and \(\widehat{\mathcal{K}}\) ) that the coefficients have expansions of the form
\[
\begin{aligned}
& \alpha_{n}(z)=-i z e^{-2 \pi i n z}+\sum_{m \geq m_{0}}\left(\alpha_{0, m, n}+\alpha_{1, m, n} z+\alpha_{2, m, n} z^{2}\right) e^{\pi i m z}, \\
& \beta_{n}(z)=\frac{e^{-2 \pi i n z}}{2 \pi \sqrt{2 n}}+\sum_{m \geq m_{0}}\left(\beta_{0, m, n}+\beta_{1, m, n} z+\beta_{2, m, n} z^{2}\right) e^{\pi i m z}, \\
& \widetilde{\alpha}_{n}(z)=\sum_{m \geq m_{0}}\left(\widetilde{\alpha}_{0, m, n}+\widetilde{\alpha}_{1, m, n} z+\widetilde{\alpha}_{2, m, n} z^{2}\right) e^{\pi i m z}, \quad \text { and } \\
& \widetilde{\beta}_{n}(z)=\sum_{m \geq m_{0}}\left(\widetilde{\beta}_{0, m, n}+\widetilde{\beta}_{1, m, n} z+\widetilde{\beta}_{2, m, n} z^{2}\right) e^{\pi i m z}
\end{aligned}
\]
for some constants \(\alpha_{\ell, m, n}, \beta_{\ell, m, n}, \widetilde{\alpha}_{\ell, m, n}\), and \(\widetilde{\beta}_{\ell, m, n}\), where \(m_{0}=0\) for \(d=8\) and \(m_{0}=-2\) for \(d=24\). However, we will not need these expansions.

Proof of Proposition 5.4. As in (3.6) and (3.7), we can write the basis functions as integrals involving the generating functions \(F\) and \(\widetilde{F}\). We begin with \(\widetilde{F}\), for which the subsequent analysis is a little simpler. For any \(y>0\), the analogues of (3.6) and (3.7) for \(\widetilde{a}_{n}\) and \(\widetilde{b}_{n}\) are
\[
\widetilde{a}_{n}(r)=\int_{-1+i y}^{i y}(\widetilde{F}(\tau, r)-\tau(\widetilde{F}(\tau+1, r)-\widetilde{F}(\tau, r))) e^{-2 \pi i n \tau} d \tau
\]
and
\[
\widetilde{b}_{n}(r)=\frac{1}{2 \pi i \sqrt{2 n}} \int_{-1+i y}^{i y}(\widetilde{F}(\tau+1, r)-\widetilde{F}(\tau, r)) e^{-2 \pi i n \tau} d \tau .
\]
Now we use the identity (5.2), i.e.,
\[
\widetilde{F}(\tau, r)=4 \sin \left(\pi r^{2} / 2\right)^{2} \int_{0}^{\infty} \widehat{\mathcal{K}}(\tau, i t) e^{-\pi r^{2} t} d t,
\]
which holds for \(\tau \in \mathcal{D}\) and \(|r|\) sufficiently large (specifically, \(r^{2}>0\) when \(d=8\) and \(r^{2}>2\) when \(d=24\) ). We would like to use the formulas
\[
\widetilde{\alpha}_{n}(z)=\int_{-1+i y}^{i y}(\widehat{\mathcal{K}}(\tau, z)-\tau(\widehat{\mathcal{K}}(\tau+1, z)-\widehat{\mathcal{K}}(\tau, z))) e^{-2 \pi i n \tau} d \tau
\]
and
\[
\widetilde{\beta}_{n}(z)=\frac{1}{2 \pi i \sqrt{2 n}} \int_{-1+i y}^{i y}(\widehat{\mathcal{K}}(\tau+1, z)-\widehat{\mathcal{K}}(\tau, z)) e^{-2 \pi i n \tau} d \tau,
\]

\begin{figure}
\includegraphics[alt={},max width=\textwidth]{https://cdn.mathpix.com/cropped/09e838ae-4a79-406d-bc21-4d249ad811be-079.jpg?height=340&width=505&top_left_y=421&top_left_x=803}
\captionsetup{labelformat=empty}
\caption{Figure 5.5. Contour shift when \(\operatorname{Im}(z)>1\).}
\end{figure}
which hold for sufficiently large \(y\) (depending on \(z\) ) because of the series expansions (5.20) and (5.21). Before we can use these formulas, we must check whether there is a single choice of \(y\) that works for all \(z\) on the imaginary axis. Fortunately, any \(y \geq 1\) will work. Specifically, it follows from the residue formulas in part (3) of Theorem 4.3 that \(\tau \mapsto \widehat{\mathcal{K}}(\tau, z)\) has no poles at \(z,-1 / z\), \(z \pm 1\), or \(-1 / z \pm 1\). In particular, if \(z\) is on the imaginary axis, then this function is holomorphic for \(\operatorname{Im}(\tau) \geq 1\) and \(-1 \leq \operatorname{Re}(\tau) \leq 1\). Therefore the contour integral of the integrands in (5.26) and (5.27) around the rectangle with vertex set \(\left\{-1+i y, i y, i y^{\prime},-1+i y^{\prime}\right\}\) is zero for any \(y, y^{\prime} \geq 1\). The contributions from the vertical sides cancel since the integrand is invariant under \(\tau \mapsto \tau+1\), which proves that the integrals in (5.26) and (5.27) are independent of \(y\) as long as \(y \geq 1\).

Now we substitute (5.25) into (5.23) and (5.24) for an arbitrary choice of \(y \geq 1\). By the Fubini-Tonelli theorem we can interchange the order of integration. (To prove absolute convergence of the iterated integral, we can use inequalities (4.40) and (4.41) from Lemma 4.11 with \(\gamma=I\) to obtain bounds on the integrand as \(t \rightarrow 0\) or \(t \rightarrow \infty\) that are uniform in \(\tau\). Again we need \(r^{2}>0\) when \(d=8\) and \(r^{2}>2\) when \(d=24\), because of the behavior of \(\mathcal{G}_{ \pm}^{(d)}\) in these cases.) When we do so and apply (5.26) and (5.27), we arrive at the desired formulas for \(\widetilde{a}_{n}\) and \(\widetilde{b}_{n}\) in terms of \(\widetilde{\alpha}_{n}\) and \(\widetilde{\beta}_{n}\).

The case of \(a_{n}\) and \(b_{n}\) involves two complications. The function \(\tau \mapsto \mathcal{K}(\tau, z)\) has no poles at \(z,-1 / z\), or \(-1 / z \pm 1\), but it has poles at \(z+1\) and \(z-1\) with residues \(-1 /(2 \pi)\) and \(1 /(2 \pi)\), respectively. Furthermore, we must account for the \(e^{\pi i \tau r^{2}}\) term in (5.1), which says that
\[
F(\tau, r)=e^{\pi i \tau r^{2}}+4 \sin \left(\pi r^{2} / 2\right)^{2} \int_{0}^{\infty} \mathcal{K}(\tau, i t) e^{-\pi r^{2} t} d t
\]
as long as \(\tau \in \mathcal{D}\) and \(r\) satisfies \(r^{2}>0\) when \(d=8\) and \(r^{2}>2\) when \(d=24\). The \(e^{\pi i \tau r^{2}}\) term will turn out to cancel the contributions from the poles.

We begin by analyzing the effects of the poles. As above,
\[
\alpha_{n}(z)=\int_{-1+i y}^{i y}(\mathcal{K}(\tau, z)-\tau(\mathcal{K}(\tau+1, z)-\mathcal{K}(\tau, z))) e^{-2 \pi i n \tau} d \tau
\]
and
\[
\beta_{n}(z)=\frac{1}{2 \pi i \sqrt{2 n}} \int_{-1+i y}^{i y}(\mathcal{K}(\tau+1, z)-\mathcal{K}(\tau, z)) e^{-2 \pi i n \tau} d \tau
\]
when \(z\) is on the imaginary axis and \(y\) is sufficiently large. If \(\operatorname{Im}(z)<1\), then we can shift the contour in these integrals for \(\alpha_{n}\) and \(\beta_{n}\) to \(y=1\), as in the case of \(\widetilde{\alpha}_{n}\) and \(\widetilde{\beta}_{n}\), because the integrand is holomorphic (since \(\tau \mapsto \mathcal{K}(\tau, z)\) has no poles at \(-1 / z\) and \(-1 / z \pm 1\) ). We may and shall ignore the case of \(z=i\), since it has measure zero in the integrals for \(a_{n}\) and \(b_{n}\) and the integrand is not singular there. If \(\operatorname{Im}(z)>1\), then the integrand has poles at \(z-1\) and \(z\). If we shift the contour to \(y=1\) by passing to the right of these poles, as in Figure 5.5, then this contour shift contributes a residue from integrating the terms involving \(\mathcal{K}(\tau+1, z)\) clockwise around the pole at \(z\). Thus, we obtain the formulas
\[
\alpha_{n}(z)=-i z e^{-2 \pi i n z}+\int_{-1+i}^{i}(\mathcal{K}(\tau, z)-\tau(\mathcal{K}(\tau+1, z)-\mathcal{K}(\tau, z))) e^{-2 \pi i n \tau} d \tau
\]
and
\[
\beta_{n}(z)=\frac{1}{2 \pi i \sqrt{2 n}}\left(i e^{-2 \pi i n z}+\int_{-1+i}^{i}(\mathcal{K}(\tau+1, z)-\mathcal{K}(\tau, z)) e^{-2 \pi i n \tau} d \tau\right)
\]
for \(\operatorname{Im}(z)>1\) (note that the terms coming from the poles are the dominant terms in the first two asymptotic expansions listed in (5.22)).

Now substituting (5.28) into (3.6) and (3.7) and interchanging the order of integration yields
\[
\begin{aligned}
a_{n}(r)= & \int_{-1+i}^{i}\left(e^{\pi i \tau r^{2}}-\tau\left(e^{\pi i(\tau+1) r^{2}}-e^{\pi i \tau r^{2}}\right)\right) e^{-2 \pi i n \tau} d \tau \\
& +4 \sin \left(\pi r^{2} / 2\right)^{2} \int_{0}^{1} \alpha_{n}(i t) e^{-\pi r^{2} t} d t \\
& +4 \sin \left(\pi r^{2} / 2\right)^{2} \int_{1}^{\infty}\left(\alpha_{n}(i t)-t e^{2 \pi n t}\right) e^{-\pi r^{2} t} d t
\end{aligned}
\]
and
\[
\begin{aligned}
b_{n}(r)= & \frac{1}{2 \pi i \sqrt{2 n}} \int_{-1+i}^{i}\left(e^{\pi i(\tau+1) r^{2}}-e^{\pi i \tau r^{2}}\right) e^{-2 \pi i n \tau} d \tau \\
& +4 \sin \left(\pi r^{2} / 2\right)^{2} \int_{0}^{1} \beta_{n}(i t) e^{-\pi r^{2} t} d t \\
& +4 \sin \left(\pi r^{2} / 2\right)^{2} \int_{1}^{\infty}\left(\beta_{n}(i t)-\frac{e^{2 \pi n t}}{2 \pi \sqrt{2 n}}\right) e^{-\pi r^{2} t} d t .
\end{aligned}
\]

As above, the estimates (4.40) and (4.41) imply absolute convergence for the original integrals, and then the Fubini-Tonelli theorem shows that the interchanged integrals converge absolutely and the interchange is justified, as long as \(r\) satisfies \(r^{2}>0\) when \(d=8\) and \(r^{2}>2\) when \(d=24\), to justify the application of (5.28). If furthermore \(r^{2}>2 n\), then \(t \mapsto \alpha_{n}(i t) e^{-\pi r^{2} t}\) and \(t \mapsto \beta_{n}(i t) e^{-\pi r^{2} t}\) are integrable over \([1, \infty)\), because the equations
\[
\alpha_{n}(i t) e^{-\pi r^{2} t}=\left(\alpha_{n}(i t)-t e^{2 \pi n t}\right) e^{-\pi r^{2} t}+t e^{-\pi\left(r^{2}-2 n\right) t}
\]
and
\[
\beta_{n}(i t) e^{-\pi r^{2} t}=\left(\beta_{n}(i t)-\frac{e^{2 \pi n t}}{2 \pi \sqrt{2 n}}\right) e^{-\pi r^{2} t}+\frac{e^{-\pi\left(r^{2}-2 n\right) t}}{2 \pi \sqrt{2 n}}
\]
express them as the sum of integrable functions. Thus,
\[
\int_{1}^{\infty}\left(\alpha_{n}(i t)-t e^{2 \pi n t}\right) e^{-\pi r^{2} t} d t=\int_{1}^{\infty} \alpha_{n}(i t) e^{-\pi r^{2} t} d t-\int_{1}^{\infty} t e^{-\pi\left(r^{2}-2 n\right) t} d t
\]
and
\[
\int_{1}^{\infty}\left(\beta_{n}(i t)-\frac{e^{2 \pi n t}}{2 \pi \sqrt{2 n}}\right) e^{-\pi r^{2} t} d t=\int_{1}^{\infty} \beta_{n}(i t) e^{-\pi r^{2} t} d t-\int_{1}^{\infty} \frac{e^{-\pi\left(r^{2}-2 n\right) t}}{2 \pi \sqrt{2 n}} d t
\]
All the extraneous terms not involving \(\alpha_{n}\) or \(\beta_{n}\) cancel, and we obtain the desired formulas for \(a_{n}\) and \(b_{n}\). \(\square\)

\section*{6. Positivity of kernels and universal optimality}
6.1. Sharp bounds for energy. In this section we will prove that \(E_{8}\) and the Leech lattice are universally optimal (Theorem 1.4). Let \(d\) be 8 or 24, with \(\Lambda_{d}\) being the corresponding lattice and \(F\) the generating function from Theorem 3.1. The key inequality is the following proposition:

Proposition 6.1. Suppose \(\operatorname{Re}(\tau)=0\) and \(r>0\). Then \(\widetilde{F}(\tau, r) \geq 0\), with equality if and only if \(r^{2}\) is an even integer and \(r^{2} \geq 2 n_{0}\), where \(n_{0}=1\) if \(d=8\) and \(n_{0}=2\) if \(d=24\).

The rest of this section is devoted to proving Proposition 6.1, but first we show in this subsection that it implies universal optimality.

Lemma 6.2. For \(\alpha>0\), the function \(f: \mathbb{R}^{d} \rightarrow \mathbb{R}\) defined by \(f(x)=\) \(F(i \alpha / \pi, x)\) is a Schwartz function and satisfies the inequalities \(f(x) \leq e^{-\alpha|x|^{2}}\) and \(\widehat{f}(x) \geq 0\) for all \(x \in \mathbb{R}^{d}\). When \(x \neq 0\), equality holds if and only if \(|x|\) is the length of a nonzero vector in \(\Lambda_{d}\).

In fact, equality does not hold when \(x=0\) either. That follows from (6.1) below, but we will not need it.

Proof. This function is a Schwartz function since \(F\) satisfies condition (3) from Theorem 3.1, so the substantive content of the lemma is the inequalities. The second inequality follows directly from Proposition 6.1, because \(\widehat{f}(x)=\) \(\widetilde{F}(i \alpha / \pi, x)\) (as shown at the end of Section 5.3). To prove that \(f(x) \leq e^{-\alpha|x|^{2}}\), we use the functional equation \(F(\tau, x)+(i / \tau)^{d / 2} \widetilde{F}(-1 / \tau, x)=e^{\pi i \tau|x|^{2}}\) with \(\tau=i \alpha / \pi\) to obtain
\[
e^{-\alpha|x|^{2}}-f(x)=(\pi / \alpha)^{d / 2} \widetilde{F}(i \pi / \alpha, x) .
\]
Thus, the first inequality amounts to Proposition 6.1 as well, as do the conditions for equality. \(\square\)

Although the inequalities \(f(x) \leq e^{-\alpha|x|^{2}}\) and \(\widehat{f}(x) \geq 0\) look different, the preceding proof derives them from the same underlying inequality. More generally, Cohn and Miller [17, Section 6] observed a duality principle when the potential function \(p\) is a Schwartz function: the auxiliary function \(f\) proves a bound for \(p\)-energy in Proposition 1.6 if and only if \(\widehat{p}-\widehat{f}\) proves a bound for \(\widehat{p}-\)energy, and this transformation interchanges the two inequalities. Furthermore, a lattice \(\Lambda\) attains the \(p\)-energy bound proved by \(f\) if and only if \(\Lambda^{*}\) attains the \(\widehat{p}\)-energy bound proved by \(\widehat{p}-\widehat{f}\).

It follows immediately from Lemma 6.2 that \(\Lambda_{d}\) minimizes energy for all Gaussian potential functions (recall the conditions (1.2) for equality in the linear programming bounds). Furthermore, we can prove uniqueness among periodic configurations under Gaussian potential functions as follows. If \(\mathcal{C}\) is any periodic configuration in \(\mathbb{R}^{d}\) of density 1 with the same energy as \(\Lambda_{d}\) under some Gaussian, then the distances between points in \(\mathcal{C}\) must be a subset of those in \(\Lambda_{d}\), because of the equality conditions. Without loss of generality we can assume \(0 \in \mathcal{C}\). Then, by [12, Lemma 8.2], \(\mathcal{C}\) is contained in an even integral lattice (namely, the subgroup of \(\mathbb{R}^{d}\) generated by \(\mathcal{C}\) ), because all the distances between points in \(\mathcal{C}\) are square roots of even integers. Because \(\mathcal{C}\) has density 1, it must be the entire lattice. We conclude that it must be isometric to \(\Lambda_{d}\), because there is only one such lattice with minimal vector length \(\sqrt{2 n_{0}}\) (see [18, Chapters 16 and 18]). Thus, Theorem 1.4 holds for Gaussian potential functions.

Handling other potential functions via linear programming bounds is slightly more technical, because the potential function might decrease too slowly for any Schwartz function to interpolate its values. For example, no Schwartz function can directly prove a sharp bound for energy under an inverse power law potential in Proposition 1.6. Nevertheless, we will show that Schwartz functions come arbitrarily close to a sharp bound. Suppose we are using a completely monotonic function of squared distance \(p:(0, \infty) \rightarrow \mathbb{R}\). By Bernstein's theorem
[48, Theorem 9.16], there is some measure \(\mu\) on \([0, \infty)\) such that
\[
p(r)=\int e^{-\alpha r^{2}} d \mu(\alpha)
\]
for all \(r \in(0, \infty)\) (which implies that \(\mu\) must be locally finite). Without loss of generality we can assume \(\mu(\{0\})=0\), since otherwise all configurations of density 1 have infinite energy. We would like to use
\[
f(x)=\int F(i \alpha / \pi, x) d \mu(\alpha)
\]
as an auxiliary function for the potential function \(p\), and it might plausibly work under the weaker hypotheses for linear programming bounds proved in [11, Proposition 2.2]. However, it will not be a Schwartz function in general, and we will not analyze the behavior of this integral. Instead, let
\[
f_{\varepsilon}(x)=\int_{\varepsilon}^{1 / \varepsilon} F(i \alpha / \pi, x) d \mu(\alpha),
\]
which defines a Schwartz function for each \(\varepsilon>0\) because \(F\) satisfies condition (3) of Theorem 3.1. Then
\[
\widehat{f}_{\varepsilon}(y)=\int_{\varepsilon}^{1 / \varepsilon} \widetilde{F}(i \alpha / \pi, y) d \mu(\alpha),
\]
and the inequalities \(f_{\varepsilon}(x) \leq p(|x|)\) for all \(x \in \mathbb{R}^{d} \backslash\{0\}\) and \(\widehat{f_{\varepsilon}}(y) \geq 0\) for all \(y \in \mathbb{R}^{d}\) follow from Lemma 6.2. Thus, every configuration in \(\mathbb{R}^{d}\) of density 1 has lower \(p\)-energy at least \(\widehat{f_{\varepsilon}}(0)-f_{\varepsilon}(0)\), by Proposition 1.6. Because of the sharp bound for each \(\alpha\),
\[
\begin{aligned}
\widehat{f_{\varepsilon}}(0)-f_{\varepsilon}(0) & =\int_{\varepsilon}^{1 / \varepsilon} E_{r \mapsto e^{-\alpha r^{2}}}\left(\Lambda_{d}\right) d \mu(\alpha) \\
& =\int_{\varepsilon}^{1 / \varepsilon} \sum_{x \in \Lambda_{d} \backslash\{0\}} e^{-\alpha|x|^{2}} d \mu(\alpha) \\
& =\sum_{x \in \Lambda_{d} \backslash\{0\}} \int_{\varepsilon}^{1 / \varepsilon} e^{-\alpha|x|^{2}} d \mu(\alpha) .
\end{aligned}
\]
As \(\varepsilon \rightarrow 0\), this bound converges to the \(p\)-energy of \(\Lambda_{d}\) by monotone convergence since \(\mu(\{0\})=0\), and we conclude that \(\Lambda_{d}\) has minimal \(p\)-energy.

Uniqueness among periodic configurations also follows from Bernstein's theorem. Suppose \(\mathcal{C}\) is any periodic configuration of density 1 that is not isometric to \(\Lambda_{d}\). We have seen that the energy of \(\mathcal{C}\) under \(r \mapsto e^{-\alpha r^{2}}\) is strictly greater than that of \(\Lambda_{d}\) for each \(\alpha>0\), and these energies are continuous functions of \(\alpha\) by (1.1). By continuity, for each compact subinterval \(I\) of \((0, \infty)\), there exists \(\varepsilon>0\) such that the energy gap between \(\mathcal{C}\) and \(\Lambda_{d}\) is at least \(\varepsilon\) for all \(\alpha \in I\). Thus, Bernstein's theorem and monotone convergence show
that \(E_{p}(\mathcal{C}) \geq E_{p}\left(\Lambda_{d}\right)+\delta\) for some \(\delta>0\). In particular, \(E_{p}(\mathcal{C})>E_{p}\left(\Lambda_{d}\right)\) if \(E_{p}\left(\Lambda_{d}\right)<\infty\), as desired. This completes the proof of Theorem 1.4, except for proving Proposition 6.1.

In addition to proving universal optimality, our construction also establishes other properties of the optimal auxiliary functions. For example, the following proposition follows directly from (5.1), (5.3), and (5.4) for \(\tau \in \mathcal{D}\), and for all \(\tau \in \mathbb{H}\) by analytic continuation:

Proposition 6.3. For all \(\tau \in \mathbb{H}\) and \(d \in\{8,24\}\),
\[
\begin{aligned}
F(\tau, 0) & =1+i \mathcal{G}_{0,1}(\tau), \\
F(\tau, \sqrt{2}) & =e^{2 \pi i \tau}+i \mathcal{G}_{-1,1}(\tau), \\
\left.\frac{\partial^{2}}{\partial r^{2}}\right|_{r=0} F(\tau, r) & =2 \pi i \tau+2 \pi \mathcal{G}_{0,0}(\tau), \quad \text { and } \\
\left.\frac{\partial}{\partial r}\right|_{r=\sqrt{2}} F(\tau, r) & =2 \pi i \sqrt{2} e^{2 \pi i \tau}+2 \pi \sqrt{2} \mathcal{G}_{-1,0}(\tau) .
\end{aligned}
\]

Equivalently, the proposition specifies these values and derivatives of the interpolation basis functions. It gives another interpretation of the non-decaying asymptotics \(\mathcal{G}_{k, j}\) of the kernel \(\mathcal{K}\), and it generalizes the computation of special values of the optimal sphere packing auxiliary functions in [53, Propositions 4 and 8] and [15, Sections 2 and 3].

If one computes \(\widetilde{F}(\tau, 0)\) using Proposition 6.3 and the functional equation relating \(F\) and \(\widetilde{F}\), one obtains \(\tau\) times an explicit quasimodular form. Using the theta series for \(\Lambda_{d}\) and Ramanujan's derivative formulas for modular forms [57, Section 5], a straightforward calculation shows that
\[
\widetilde{F}(\tau, 0)=-\frac{2 \pi i \tau}{d} \sum_{x \in \Lambda_{d}}|x|^{2} e^{\pi i|x|^{2} \tau} .
\]
Equivalently, if \(f\) is the auxiliary function from Lemma 6.2 for the potential function \(r \mapsto e^{-\alpha r^{2}}\) (corresponding to \(\tau=i \alpha / \pi\) in the formula above), then
\[
\widehat{f}(0)=\frac{2 \alpha}{d} E_{r \mapsto r^{2} e^{-\alpha r^{2}}}\left(\Lambda_{d}\right),
\]
in agreement with the prediction in [17, Conjecture 6.1].
6.2. Reduction to positivity of kernels. To complete the proof of universal optimality, all that remains is to prove Proposition 6.1, i.e., the inequality \(F(\tau, r) \geq 0\) and the conditions for equality. For the rest of the section we thus assume \(\operatorname{Re}(\tau)=0\) (in particular, \(\tau \in \mathcal{D}\) ).

The first obstacle to proving that \(\widetilde{F}(\tau, r) \geq 0\) is dealing with the integral transform that defines \(\widetilde{F}\) in terms of the kernel \(\widehat{\mathcal{K}}\). The kernel is written
explicitly in terms of well-known special functions, and we will deduce the positivity of the integral at the level of the kernel itself. As in the sphere packing papers [53] and [15], that will involve additional complications for \(d=24\) beyond those that occur in the case of \(d=8\).

Specifically, recall from (5.2) that
\[
\widetilde{F}(\tau, r)=4 \sin \left(\pi r^{2} / 2\right)^{2} \int_{0}^{\infty} \widehat{\mathcal{K}}(\tau, i t) e^{-\pi r^{2} t} d t
\]
which is absolutely convergent for \(\tau \in \mathcal{D}\) and \(|r|\) sufficiently large, and has an analytic continuation to \(r\) in some open neighborhood of \(\mathbb{R}\) in \(\mathbb{C}\). We showed in Section 5.1 that this continuation of (6.2) can be achieved by subtracting pieces of the asymptotics of \(\mathcal{K}(\tau, i t)\) as \(t \rightarrow \infty\), as in (5.3) and (5.4). Since Proposition 6.1 does not involve the point \(r=0\), here it suffices to perform a milder truncation by subtracting only the \(k=-1\) terms in (4.38), and only for dimension \(d=24\), since for \(d=8\) the \(k=-1\) terms vanish and the integral in (6.2) is absolutely convergent for all \(r>0\).

When \(d=8\), our strategy for proving Proposition 6.1 is to show that \(\widehat{\mathcal{K}}^{(8)}(\tau, i t)>0\), which immediately implies both the desired inequality and the equality conditions. The analogous inequality \(\widehat{\mathcal{K}}^{(24)}(\tau, i t)>0\) for \(d=24\) holds as well, but additional work is needed to deal with small \(r\). Specifically, we write \(\widehat{\mathcal{K}}^{(24)}(\tau, i t)=\widehat{\mathcal{E}}(\tau, i t)+O(t)\) as \(t \rightarrow \infty\), where
\[
\widehat{\mathcal{E}}(\tau, z)=\frac{e^{-2 \pi i z}}{3456 \pi}\left(z \widehat{\mathcal{E}}_{1}(\tau)+\widehat{\mathcal{E}}_{0}(\tau)\right) \quad \text { and } \quad \widehat{\mathcal{E}}_{j}(\tau)=\tau \widehat{\mathcal{E}}_{j, 1}(\tau)+\widehat{\mathcal{E}}_{j, 0}(\tau),
\]
with
\[
\begin{aligned}
& \widehat{\mathcal{E}}_{0,0}=-6912 \log (2) \Delta-36 E_{2} E_{4} E_{6}+16 E_{4}^{3}+20 E_{6}^{2}+108 E_{4} \sqrt{\Delta}\left(V \mathcal{L}+W \mathcal{L}_{S}\right), \\
& \widehat{\mathcal{E}}_{0,1}=-\pi i\left(6 E_{2}^{2} E_{4} E_{6}-5 E_{2} E_{4}^{3}-7 E_{2} E_{6}^{2}+6 E_{4}^{2} E_{6}\right), \\
& \widehat{\mathcal{E}}_{1,0}=12 \pi i\left(-E_{2} E_{4} E_{6}+E_{6}^{2}+720 \Delta\right), \quad \text { and } \\
& \widehat{\mathcal{E}}_{1,1}=2 \pi^{2}\left(E_{2}^{2} E_{4} E_{6}-2 E_{2} E_{6}^{2}-1728 E_{2} \Delta+E_{4}^{2} E_{6}\right)
\end{aligned}
\]
expressed in terms of quasimodular forms, \(\mathcal{L}\), and \(\mathcal{L}_{S}\).
For \(d=24\) the integral in (6.2) converges absolutely for \(|r|>\sqrt{2}\). For the range \(0<|r| \leq \sqrt{2}\) we will use the truncation method from [15], by instead setting \(p=1.01\) and writing
\[
\int_{0}^{\infty} \widehat{\mathcal{K}}^{(24)}(\tau, i t) e^{-\pi r^{2} t} d t=\int_{0}^{\infty} \widehat{\mathcal{K}}^{\text {trunc }}(\tau, i t) e^{-\pi r^{2} t} d t+\int_{p}^{\infty} \widehat{\mathcal{E}}(\tau, i t) e^{-\pi r^{2} t} d t
\]
where
\[
\widehat{\mathcal{K}}^{\text {trunc }}(\tau, i t)= \begin{cases}\widehat{\mathcal{K}}^{(24)}(\tau, i t) & \text { for } t<p, \text { and } \\ \widehat{\mathcal{K}}^{(24)}(\tau, i t)-\widehat{\mathcal{E}}(\tau, i t) & \text { for } t \geq p .\end{cases}
\]

The value of \(p\) has been chosen to ensure the positivity properties below, in particular so that \(\lambda(i p)<0.49\), where \(\lambda\) is the modular function from Section 2.1.3 (for comparison, \(\lambda(i)=1 / 2\) ). The last integral in (6.3) can be evaluated as
\[
\begin{aligned}
\int_{p}^{\infty} \frac{i t \widehat{\mathcal{E}}_{1}(\tau)+\widehat{\mathcal{E}}_{0}(\tau)}{3456 \pi} e^{\pi\left(2-r^{2}\right) t} d t & = \\
\frac{e^{-p \pi\left(r^{2}-2\right)}}{\left(r^{2}-2\right)^{2}} \cdot & \frac{\widehat{\mathcal{E}}_{0}(\tau) \pi\left(r^{2}-2\right)+i \widehat{\mathcal{E}}_{1}(\tau)\left(1+p \pi\left(r^{2}-2\right)\right)}{3456 \pi^{3}} .
\end{aligned}
\]
The singularities from the factor of \(\left(r^{2}-2\right)^{2}\) in the denominator are compensated for by the vanishing of the \(\sin \left(\pi r^{2} / 2\right)^{2}\) factor in (6.2). Because \(n_{0}=2\) and \(\sin \left(\pi r^{2} / 2\right)^{2}\) vanishes at other \(r^{2} \in 2 \mathbb{Z}\), we deduce that Proposition 6.1 is a consequence of the following three statements for \(\operatorname{Re}(\tau)=0\) and \(t \in(0, \infty)\) :
\[
\begin{aligned}
& \text { (1) } \widehat{\mathcal{K}}^{(d)}(\tau, i t)>0 \text { for } d \in\{8,24\} \text {, } \\
& \text { (2) } \widehat{\mathcal{K}}^{\text {trunc }}(\tau, i t)>0 \text { for } t \geq p \text {, and } \\
& \text { (3) } \widehat{\mathcal{E}}_{0}(\tau) \pi\left(r^{2}-2\right)+i \widehat{\mathcal{E}}_{1}(\tau)\left(1+p \pi\left(r^{2}-2\right)\right)>0 \text { for } r \leq \sqrt{2} \text {. }
\end{aligned}
\]
Statement (3) is itself a consequence of
\[
\begin{aligned}
& \text { (3a) } \widehat{\mathcal{E}}_{0}(\tau)+i p \widehat{\mathcal{E}}_{1}(\tau)<0 \text {, and } \\
& \text { (3b) } i \widehat{\mathcal{E}}_{1}(\tau)>0 \text {. }
\end{aligned}
\]
We have no simple proof of these inequalities, but we will outline below how we have proved them by mathematically rigorous computer calculations.

Proving inequalities of this sort for quasimodular forms also arose in the sphere packing papers [53] and [15], but the computations are much more challenging in our case. In the sphere packing cases, all that was needed was to prove positivity for relatively simple functions of a single variable. Asymptotic calculations reduce the proof to analyzing functions on compact intervals, and that is a straightforward and manageable computation using any of several techniques ([53] used interval arithmetic and [15] used \(q\)-expansions).

By contrast, inequalities (1) and (2) in (6.4) involve much more complicated functions of two variables. We must analyze singularities along curves, which are more subtle than the point singularities in one dimension. Furthermore, these curves intersect, and the intersection points are particularly troublesome. In the rest of this section we explain how to overcome these obstacles.

Inequalities (3a) and (3b) involve only a single variable \(\tau\), and can be verified using the methods from [15, Appendix A], or the \(\lambda\) function coordinates that we use below for the other inequalities. We thus focus on inequalities (1) and (2), describing the underlying mathematical ideas that were rigorously verified by a computer calculation.
6.3. Passing to the unit square. Recall from Section 2.1.3 that \(t \mapsto \lambda(i t)\) is a decreasing function mapping \((0, \infty)\) onto ( 0,1 ). Our first step is to express the kernels \(\widehat{\mathcal{K}}^{(d)}\) and \(\widehat{\mathcal{K}}^{\text {trunc }}\) in terms of functions on the interior of the unit square by inverting the map \((\tau, z) \mapsto(\lambda(\tau), \lambda(z))\). Rewriting the kernels in this way is not logically necessary, but it has the advantage of expressing everything in terms of a small number of functions that can be bounded systematically and efficiently, and we can take advantage of relationships between these functions to obtain more accurate estimates when proving bounds.

Specifically, if we use the identities (2.12), (2.20), (2.21), and (2.22) to write modular forms, \(z, \tau\), and \(E_{2}\) in terms of \(\lambda\) and write \(\mathcal{L}=\log (\lambda)\) and \(\mathcal{L}_{S}=\log (1-\lambda)\) on the imaginary axis, we obtain functions \(L^{(d)}\) and \(L^{\text {trunc }}\) on \((0,1) \times(0,1)\) such that
\[
\mathcal{K}^{(d)}(\tau, z)=L^{(d)}(\lambda(\tau), \lambda(z)) \quad \text { and } \quad \mathcal{K}^{\text {trunc }}(\tau, z)=L^{\text {trunc }}(\lambda(\tau), \lambda(z))
\]
when \(\operatorname{Re}(\tau)=\operatorname{Re}(z)=0\). The resulting functions \(L^{(d)}(x, y)\) are rational functions of \(x, y\), and the logarithms and complete elliptic integrals of \(x, 1-x\), \(y\), and \(1-y\), while \(L^{\text {trunc }}\) is slightly more complicated, as described below.

The inequalities (1) and (2) in (6.4) thus transform into the assertions that
\[
L^{(d)}(x, y)>0
\]
for \(0<x, y<1\) and \(d=8\) or 24, and that
\[
L^{\text {trunc }}(x, y)=L^{(24)}(x, y)-\psi^{\text {trunc }}(x, y)>0
\]
for \(0<x<1\) and \(0<y<0.49\), where \(\psi^{\text {trunc }}(\lambda(\tau), \lambda(z))=\widehat{\mathcal{E}}(\tau, z)\) by (6.3) and the constant 0.49 is just slightly larger than \(\lambda(i p)=\lambda(1.01 i)=0.4891135 \ldots\). One complication with \(L^{\text {trunc }}\) is that \(\widehat{\mathcal{E}}(\tau, z)\) involves a factor of \(e^{-2 \pi i z}\), which becomes \(e^{2 \pi K(1-y) / K(y)}\) by (2.21) when we set \(y=\lambda(z)\). We write
\[
\psi^{\text {trunc }}(x, y)=e^{2 \pi K(1-y) / K(y)} \widetilde{\psi}^{\text {trunc }}(x, y),
\]
where \(\widetilde{\psi}^{\text {trunc }}(\lambda(\tau), \lambda(z))=\left(z \widehat{\mathcal{E}}_{1}(\tau)+\widehat{\mathcal{E}}_{0}(\tau)\right) /(3456 \pi)\). Observe that
\[
L^{\text {trunc }}(x, y) \geq L^{(24)}(x, y)
\]
whenever \(\widetilde{\psi}^{\text {trunc }}(x, y) \leq 0\), and otherwise \(L^{\text {trunc }}(x, y)\) is bounded below by
\[
\widetilde{L}^{\text {trunc }}(x, y):=L^{(24)}(x, y)-\left(\frac{256}{y^{2}}-\frac{256}{y}+24+\frac{4 \cdot 10^{9}}{970299} y^{2}\right) \widetilde{\psi}^{\text {trunc }}(x, y)
\]
according to (6.5) below. In particular, inequality (1) in (6.4) and the positivity of \(\widetilde{L}^{\text {trunc }}(x, y)\) for \(0<x<1\) and \(0<y<0.49\) together imply inequality (2).

The lower bound used above can be obtained by truncating the Taylor series of \(e^{2 \pi K(1-y) / K(y)}\) and bounding the omitted coefficients. It is most convenient to obtain such bounds via complex analysis. For example, the functions \(A_{j}(z)\) in (2.23), along with \(E(z), K(z)\), and \(\log (1-z)\), all have modulus bounded by 5 on \(\{z \in \mathbb{C}:|z|=0.99\}\), and so their Taylor series coefficients of \(z^{n}\) are bounded
above by \(5 \cdot 0.99^{-n}\). (This bound of 5, which is easily improved for some of these individual functions, comes from the constant sign of the coefficients of \(z^{n}\) for \(n>1\) and the value at \(z=0.99\).) For the bound needed above, one can check that \(z^{2} e^{2 \pi K(1-z) / K(z)}\) is holomorphic on the open unit disk and
\[
e^{2 \pi K(1-y) / K(y)} \leq \frac{256}{y^{2}}-\frac{256}{y}+24+\frac{4 \cdot 10^{9}}{970299} y^{2}
\]
for \(0<y<1 / 2\), where the error term comes from the bound \(|K(z)| \geq 1.3\) for \(|z|=0.99\) (which itself can be shown by evaluation at close points on the circle and derivative bounds).

The next several subsections describe the verification of inequalities (1) and (2) in (6.4). The primary difficulty is dealing with singularities. Since our formulas for the kernels involve denominators of \(j(\tau)-j(z)\), which vanish when \(\tau=z\) or \(\tau=-1 / z\), our formulas for \(L^{(d)}(x, y)\) and \(\widetilde{L}^{\text {trunc }}(x, y)\) naively yield 0/0 when \(x=y\) or \(x=1-y\). The kernels themselves are not actually singular along these lines, because \(\phi(I)=\phi(S)=0\) in the residue formulas from part (3) of Theorem 4.3, but in practice we must treat the diagonal lines \(x=y\) and \(x=1-y\) as singularities in the formulas. In addition, there are singularities at the edges of the unit square coming from (2.23). In this rest of this section, we describe the methods used to treat these singularities, starting away from any singularities and working our way up to the most singular points: the four corners of the unit square, at which three singularities meet.

In our numerical calculations, it is convenient to remove obviously positive factors from \(L^{(d)}(x, y)\) and \(\widetilde{L}^{\text {trunc }}(x, y)\). To do so, we multiply each of them by
\[
(1-x y)(1-x(1-y))(1-y(1-x))(1-(1-x)(1-y)),
\]
and we furthermore multiply \(L^{(8)}(x, y)\) by
\[
\frac{\pi^{4} K(y)^{2} K(1-x)}{K(x)^{4}},
\]
\(L^{(24)}(x, y)\) by
\[
\frac{6 \pi^{4} y^{2}(1-y)^{2} K(y)^{10} K(1-x)}{K(x)^{12}},
\]
and \(\widetilde{L}^{\text {trunc }}(x, y)\) by
\[
\frac{54 \pi^{14} y^{2}(1-y)^{2} K(y)^{12}}{K(x)^{11}} .
\]
For simplicity of notation, in the remainder of Section 6 we use the notation \(L^{(d)}(x, y)\) and \(\widetilde{L}^{\text {trunc }}(x, y)\) to refer to the functions after removing these factors.
6.4. Interval bounds for elliptic integrals. Away from all singularities it is possible to prove positivity via interval arithmetic estimates on \(L^{(d)}(x, y)\) and \(\widetilde{L}^{\text {trunc }}(x, y)\). Interval arithmetic provides rigorous upper and lower bounds on the values of a function over a given interval (see, for example, [37]). It works beautifully for small intervals and well-behaved functions, but the bounds become much less tight for large intervals or near singularities. In practice, instead of simply subdividing intervals to improve the bounds, we obtained better results by using interval arithmetic to evaluate Taylor series expansions, while controlling the error terms by using crude interval arithmetic bounds on partial derivatives, because these error bounds do not need to be tight.

Interval arithmetic for polynomials and logarithms is standard and is part of many software packages. We will next describe how to obtain rigorous interval bounds for the complete elliptic integrals \(E\) and \(K\) by adapting the arithmetic-geometric mean algorithms for computing them from [4, Chapter 1]. Consider the sequences \(\left(a_{n}\right)_{n \geq 0}\) and \(\left(b_{n}\right)_{n \geq 0}\) with \(a_{0} \geq b_{0}>0\) and
\[
a_{n+1}=\frac{a_{n}+b_{n}}{2} \quad \text { and } \quad b_{n+1}=\sqrt{a_{n} b_{n}} .
\]
Then \(b_{n} \leq b_{n+1} \leq a_{n+1} \leq a_{n}\) and both \(a_{n}\) and \(b_{n}\) converge to the same limit \(M\left(a_{0}, b_{0}\right)\) (the arithmetic-geometric mean of \(a_{0}\) and \(b_{0}\) ), which is related to the complete elliptic integral \(K\) by
\[
K(x)=\frac{\pi}{2 M(1, \sqrt{1-x})}
\]
for \(0<x<1\). Since the interval \(\left[b_{n}, a_{n}\right]\) contains \(M\left(a_{0}, b_{0}\right)\), these recurrences give a fast interval-arithmetic algorithm for \(K\).

Computations of \(E\) are more subtle and use the formula
\[
\frac{E(x)}{K(x)}=1-\sum_{n \geq 0} 2^{n-1} c_{n}^{2}
\]
from [4, Algorithm 1.2], where \(c_{0}=\sqrt{x}\) and
\[
c_{n+1}=\frac{a_{n}-b_{n}}{2}
\]
with \(a_{n}\) and \(b_{n}\) defined as above, starting with \(\left(a_{0}, b_{0}\right)=(1, \sqrt{1-x})\); one can show that \(c_{n+1}=c_{n}^{2} /\left(4 a_{n+1}\right)\), which avoids potential precision loss from subtracting \(a_{n}\) and \(b_{n}\). Since
\[
c_{n}=\frac{a_{n-1}-b_{n-1}}{2} \leq \frac{a_{n-1}}{2} \leq a_{n} \leq 2 a_{n+1},
\]
we have
\[
c_{n+1}=\frac{c_{n}^{2}}{4 a_{n+1}} \leq \frac{c_{n}}{2},
\]
and therefore the tail of the series is
\[
\sum_{n>m} 2^{n-1} c_{n}^{2} \leq \sum_{n>m} 2^{n-1}\left(2^{m+1-n} c_{m+1}\right)^{2}=2^{m+1} c_{m+1}^{2} .
\]
From this tail bound, truncating the series in (6.6) yields interval bounds for the ratio \(E(x) / K(x)\), and hence \(E(x)\) itself in light of the algorithm for \(K(x)\) above.
6.5. Near the diagonals and their crossing. After removing factors that are obviously positive as discussed above, the kernels \(L^{(d)}(x, y)\) and \(\widetilde{L}^{\text {trunc }}(x, y)\) have denominator \((x-y)(1-x-y)\), and numerators that vanish at \(x=y\) and \(x=1-y\), as they must in order to be well defined on the interior of the unit square. We use Taylor expansions in one of the variables (along with rigorous interval bounds on partial derivatives, which are themselves expressible in terms of polynomials, logarithms, \(E\), and \(K\) ) to prove that the kernels are positive near the diagonals. For this purpose it is convenient to work with the coordinate system \((u, v)=(x-y, 1-x-y)\) and take partial derivatives in \(u\) and \(v\).

The most subtle point is the diagonal crossing point \((x, y)=\left(\frac{1}{2}, \frac{1}{2}\right)\). There both \(u=x-y\) and \(v=1-x-y\) vanish, and so \(L^{(d)}(x, y)\) and \(\widetilde{L}^{\text {trunc }}(x, y)\) can each be written in the form \(\frac{f(u, v)}{u v}\), where \(f(u, 0)=f(0, v)=0\) for all \(u\) and \(v\). To analyze these functions, we obtain bounds on their Taylor series coefficients by writing
\[
\frac{f(u, v)}{u v}=\int_{0}^{1} \int_{0}^{1} f^{(1,1)}(u s, v t) d s d t
\]
where \(f^{(i, j)}(u, v)\) denotes \(\left(\partial^{i} / \partial u^{i}\right)\left(\partial^{j} / \partial v^{j}\right) f(u, v)\), and hence
\[
\frac{\partial^{i}}{\partial u^{i}} \frac{\partial^{j}}{\partial v^{j}} \frac{f(u, v)}{u v}=\int_{0}^{1} \int_{0}^{1} s^{i} t^{j} f^{(i+1, j+1)}(u s, v t) d s d t .
\]
It follows that
\[
\left|\frac{\partial^{i}}{\partial u^{i}} \frac{\partial^{j}}{\partial v^{j}} \frac{f(u, v)}{u v}\right| \leq \frac{\max _{0 \leq s, t \leq 1}\left|f^{(i+1, j+1)}(u s, v t)\right|}{(i+1)(j+1)} .
\]
Interval arithmetic bounds on the derivatives then gives rigorous upper bounds on the error terms in the Taylor expansion, which can be used to show positivity close to \((x, y)=\left(\frac{1}{2}, \frac{1}{2}\right)\).
6.6. Near the edges. For the rest of this section, we reduce to the situation of \(0<x, y \leq \frac{1}{2}\) by changing coordinates from \(x\) to \(1-x\) and from \(y\) to \(1-y\) as needed. The singularities at the edges come from logarithms as well as the logarithmic behavior of the elliptic integrals \(E(z)\) and \(K(z)\) near \(z=1\) from (2.23). After substituting those formulas for \(E\) and \(K\), we arrive at a sum of powers of logarithms times holomorphic functions. We compute Taylor
series for these holomorphic functions in the direction orthogonal to the edge in question, and use interval arithmetic in the tangential direction, while taking into account the Taylor coefficient bounds for special functions mentioned in the paragraph containing (6.5). On narrow strips near the edges we obtain a lower bound for \(L^{(d)}(x, y)\) and \(\widetilde{L}^{\text {trunc }}(x, y)\) as a linear or quadratic polynomial in the logarithm that is responsible for the singularity, whose positivity is straightforward to verify (e.g., using Sturm's theorem or interval arithmetic).
6.7. The corners. The corners are intersections of three distinct singular curves. As in Section 6.6, we change coordinates if necessary so that the corner is at \((x, y)=(0,0)\). After substituting the formulas in (2.23), we obtain expressions for \(L^{(d)}(x, y)\) and \(\widetilde{L}^{\text {trunc }}(x, y)\) of the form
\[
\mathcal{H}(x, y)=\frac{1}{x-y} \sum_{i, j \geq 0} h_{i, j}(x, y) \log (x)^{i} \log (y)^{j}
\]
where the sum contains only finitely many terms and each coefficient function \(h_{i, j}(x, y)\) is holomorphic in \(\{x \in \mathbb{C}:|x|<1\} \times\{y \in \mathbb{C}:|y|<1\}\). In particular, these coefficient functions can be written in terms of \(\log (1-u), E(u), K(u)\), and the functions \(A_{j}(u)\) from (2.23) for \(u=x\) and \(u=y\).

Since the kernel \(\mathcal{H}(x, y)\) is well defined on the diagonal, the sum in (6.7) must vanish there, but the individual coefficients \(h_{i, j}(x, y)\) might not. To remedy this, we choose \(\beta \in \mathbb{Z}\) and write
\[
\begin{aligned}
\mathcal{H}(x, y)= & \sum_{i, j \geq 0} \frac{\widetilde{h}_{i, j}(x, y)}{x-y} \log (x)^{i} \log (y)^{j} \\
& +\left(\frac{y}{x}\right)^{\beta} \sum_{i, j} h_{i, j}(x, x) \frac{\log (x)^{i} \log (y)^{j}}{x-y},
\end{aligned}
\]
with
\[
\widetilde{h}_{i, j}(x, y)=h_{i, j}(x, y)-\left(\frac{y}{x}\right)^{\beta} h_{i, j}(x, x),
\]
so that \(\widetilde{h}_{i, j}(x, x)=0\) and therefore \(\widetilde{h}_{i, j}(x, y) /(x-y)\) is holomorphic at \(x=y\). This procedure is required in only one corner for \(L^{(8)}(x, y)\) and \(L^{(24)}(x, y)\) (with \(\beta=0\) ), and one corner of \(\widetilde{L}^{\text {trunc }}(x, y)\) (with \(\beta=2\), in order to obtain better estimates).

Each function \(\widetilde{h}_{i, j}(x, y)\) has a Taylor series expansion \(\sum_{n, m \geq 0} b_{n, m} x^{n} y^{m}\) that vanishes on the diagonal. In other words,
\[
\sum_{n, m \geq 0} b_{n, m} y^{n} y^{m}=0,
\]
and therefore
\[
\frac{\widetilde{h}_{i, j}(x, y)}{x-y}=\sum_{n, m \geq 0} b_{n, m} \frac{x^{n} y^{m}-y^{n} y^{m}}{x-y}=\sum_{n, m \geq 0} b_{n, m}\left(x^{n-1}+x^{n-2} y+\cdots+y^{n-1}\right) y^{m}
\]
gives a series expansion of this ratio. The individual coefficients \(b_{n, m}\) can be computed from the Taylor series of \(\log (1-z), E(z), K(z)\), and \(A_{j}(z)\), while at the same time the \(5 \cdot 0.99^{-n}\) bound on the Taylor coefficients of these special functions gives an upper bound on all \(b_{n, m}\). Computing a finite number of coefficients explicitly and using this upper bound on the rest, we obtain a rigorous lower bound on the first sum in (6.8).

When \(h_{i, j}(x, x)\) is nonzero, direct computations show that it has a fairly simple form, from which its positivity for small values of \(x\) is manifest. For example, \(\widetilde{L}^{\text {trunc }}(x, y)\) has \(h_{i, j}(x, x)\) nonzero only for one corner and two choices of indices \((i, j)\), where it equals
\[
(2-x)(x-1)^{4}(x+1)(1-2 x)\left(x^{2}-x+1\right)^{2} K(x)^{2}
\]
up to a positive constant factor (as well as the obviously positive factors that were removed from \(L^{(d)}\) and \(\widetilde{L}^{\text {trunc }}\) earlier, as mentioned above). Similar, and in fact simpler, formulas hold in all other cases, and direct computation shows that the second sum in (6.8), namely
\[
\sum_{i, j} h_{i, j}(x, x) \frac{\log (x)^{i} \log (y)^{j}}{x-y},
\]
can be rewritten as \((\log (y)-\log (x)) /(y-x)\) times an explicit, manifestly positive holomorphic function \(d(x, y)\). From this we obtain a rigorous lower bound for \(\mathcal{H}(x, y)\) for \(0<x, y \leq \frac{1}{2}\), of the form
\[
\sum_{i, j} p_{i, j}(x, y) \log (x)^{i} \log (y)^{j}+d(x, y) \frac{\log (y)-\log (x)}{y-x}
\]
with \(p_{i, j}(x, y) \in \mathbb{R}[x, y]\) coming from the Taylor series argument above. The coefficient functions \(p_{i, j}(x, y)\) and \(d(x, y)\) can all be approximated well on small regions using interval arithmetic, as can the quotient \((\log (y)-\log (x)) /(y-x)\). To obtain the positivity as both \(x\) and \(y\) approach zero, we found it efficient in situations where \(d(x, y)\) vanishes identically and \(p_{i, j}(0,0)=0\) to deduce lower bounds on (6.9) and similar expressions via lower bounds on gradients, for which interval arithmetic had better behavior. These arguments complete the proof of Proposition 6.1, and thus Theorem 1.4.
6.8. Computer implementation. Code to prove the inequalities needed for Proposition 6.1 is available from the MIT Libraries at https://hdl.handle. net/1721.1/141226. We provide two implementations, one via Mathematica notebooks [55] and the other via Sage code [49].

The Mathematica notebooks closely follow the techniques we have outlined in this section. They run for about a week on a 16-core server. Documentation is included in the notebooks, and we provide a README file that gives an overview of how to use the notebooks.

The Sage code is a revised and optimized version of the proof. The fundamental approach to treating the diagonals, edges, and corners remains the same, but instead of using the arithmetic-geometric mean algorithm from Section 6.4 to compute elliptic integrals, we instead expand all the functions we use as multivariate power series and derive bounds for the error introduced by truncation. These techniques and bounds are explained in the documentation provided with the code. The resulting calculations finish in less than an hour on a single core.

\section*{7. Generalizations and open questions}

Theorem 1.7 is ideally suited to proving universal optimality for \(E_{8}\) and the Leech lattice, but the underlying analytic phenomena are not limited to 8 and 24 dimensions. Instead, it seems that the remarkable aspect of these dimensions is the existence of the lattices, while interpolation theorems may hold much more broadly.

Open Problem 7.1. Let \(d\) and \(k\) be positive integers. If \(f \in \mathcal{S}_{\text {rad }}\left(\mathbb{R}^{d}\right)\) satisfies \(f^{(j)}(\sqrt{k n})=\widehat{f}^{(j)}(\sqrt{k n})=0\) for all integers \(n \geq 0\) and \(0 \leq j<k\), then must \(f\) vanish identically?

The answer is yes when \(k=d=1\) by [40, Corollary 1], and it follows for \(k=1\) and all dimensions using the techniques of [40] without much difficulty. It also holds when \((d, k)=(8,2)\) or \((d, k)=(24,2)\) by Theorem 1.7, and likely holds more broadly for \(k=2\). As far as we know, interpolation theorems of this form would not lead to any optimality theorems in packing or energy minimization beyond \(E_{8}\) and the Leech lattice.

The special nature of the interpolation points \(\sqrt{2 n}\) plays an essential role in our proofs. For example, the functional equations
\[
F(\tau+2, x)-2 F(\tau+1, x)+F(\tau, x)=0
\]
and
\[
\widetilde{F}(\tau+2, x)-2 \widetilde{F}(\tau+1, x)+\widetilde{F}(\tau, x)=0
\]
encode algebraic properties of \(\sqrt{2 n}\), without which we would be unable to construct the interpolation basis. This framework (i.e., Theorem 3.1) generalizes naturally to the interpolation points \(\sqrt{k n}\) from Open Problem 7.1, with the corresponding functional equations using a \(k\)-th difference operator in \(\tau\). However, our methods cannot apply to \(k>2\) without serious modification.

There is no reason why interpolation theorems should be restricted to radii that are square roots of integers. We expect that far more is true, at the cost of giving up the algebraic structure behind our proofs. In particular, optimizing the linear programming bound for Gaussian energy seems to lead to interpolation formulas, except in low dimensions. Recall that the optimal functions for linear programming bounds seem to work as specified by the following conjecture, which is a variant of [12, Section 7] and [14, Section 9]:

Conjecture 7.2. Fix a dimension \(d \geq 3\), density \(\rho=1\), and \(\alpha>0\). Then the optimal linear programming bound \(\widehat{f}(0)-f(0)\) from Proposition 1.6 for the potential \(p(r)=e^{-\alpha r^{2}}\) is achieved by some radial Schwartz function \(f\), the radii \(|x|\) for which \(f(x)=e^{-\alpha|x|^{2}}\) are the same as the radii \(|y|\) for which \(\widehat{f}(y)=0\), they form a discrete, infinite set, and these radii do not depend on \(\alpha\).

Note that at least one implication holds among the assertions of this conjecture: the radii at which \(f(x)=e^{-\alpha|x|^{2}}\) must be the same as those for which \(\widehat{f}(y)=0\) if all these radii are independent of \(\alpha\), thanks to the duality symmetry from [17, Section 6].

Open Problem 7.3. Let \(r_{1}, r_{2}, \ldots\) be the radii from Conjecture 7.2 for some \(d\). For which \(d\) is every \(f \in \mathcal{S}_{\text {rad }}\left(\mathbb{R}^{d}\right)\) uniquely determined by the values \(f\left(r_{n}\right), f^{\prime}\left(r_{n}\right), \widehat{f}\left(r_{n}\right)\), and \(\widehat{f}^{\prime}\left(r_{n}\right)\) for \(n \geq 1\) through an interpolation formula?

Numerically constructing the interpolation basis seems to work about as well for general \(d \geq 3\) as it does for \(d=8\) or \(d=24\), which suggests that interpolation holds for many or even all such \(d\). In particular, simple variants of the algorithms from [12] and [13] yield interpolation formulas of this sort for all functions of the form \(x \mapsto p\left(|x|^{2}\right) e^{-\pi|x|^{2}}\), where \(p\) is a polynomial of degree at most some bound \(N\). As \(N\) grows, these interpolation formulas seem to converge to well-behaved limits when \(d \geq 3\).

From an interpolation perspective, the numerical evidence suggests that these dimensions behave much like \(d=8\) and \(d=24\). On the other hand, we know of no simple description of the interpolation points \(r_{1}, r_{2}, \ldots\) when \(d \notin\{8,24\}\), and we are not aware of any point configurations in \(\mathbb{R}^{d}\) that meet the optimal linear programming bounds in these cases. In other words, \(d=8\) and \(d=24\) differ both algebraically and geometrically from the other dimensions.

When \(d \leq 2\), universally optimal configurations exist (conjecturally for \(d=2\) ), but the radii \(r_{1}, r_{2}, \ldots\) are more sparsely spaced, seemingly too much so to allow for an interpolation theorem. For \(d=1\), we can in fact rule out an interpolation theorem corresponding to the point configuration \(\mathbb{Z}\) :

Lemma 7.4. Radial Schwartz functions \(f: \mathbb{R} \rightarrow \mathbb{R}\) are not uniquely determined by the values \(f(n), f^{\prime}(n), \widehat{f}(n)\), and \(\widehat{f}^{\prime}(n)\) for integers \(n \geq 1\).

This lemma follows immediately from [40, Theorem 2], but for completeness we will give a simpler, direct proof.

Proof. Let \(t\) be the tent function
\[
t(x)= \begin{cases}1-|x| & \text { if }|x| \leq 1, \text { and } \\ 0 & \text { otherwise }\end{cases}
\]
Then
\[
\widehat{t}(y)=\left(\frac{\sin \pi y}{\pi y}\right)^{2},
\]
which vanishes to second order at all nonzero integers. Now let \(b\) be any even, smooth, nonnegative function with support contained in \(\left[-\frac{1}{2}, \frac{1}{2}\right]\), and consider the convolution \(f=b * t\). This function is smooth and compactly supported, and it is therefore a Schwartz function, whose Fourier transform \(\widehat{f}=\widehat{b} \widehat{t}\) again vanishes to second order at all nonzero integers. Furthermore, \(f\) vanishes to infinite order at all nonzero integers other than \(\pm 1\), because its support is contained in [-3/2, 3/2]. If the interpolation property in the lemma statement held, then \(f\) would be uniquely determined by \(f(1)\) and \(f^{\prime}(1)\). In other words, there would be just a two-dimensional space of functions of this form. Furthermore, those two dimensions would have to correspond to the support of \(f\) and scalar multiplication. Thus, \(f\) would be completely determined by the support and total integral of \(b\). However, that is manifestly false: the value
\[
f(0)=\int_{-1}^{1} b(x)(1-|x|) d x
\]
is not determined by the support and integral of \(b\). \(\square\)

The two-dimensional case is more difficult to analyze. If we scale the hexagonal lattice so that it has density 1, then the distances between the lattice points are given by
\[
(4 / 3)^{1 / 4} \sqrt{j^{2}+j k+k^{2}},
\]
where \(j\) and \(k\) range over the integers. Bernays [2] proved that as \(N \rightarrow \infty\), the number of such distances between 0 and \(N\) (counted without multiplicity) is asymptotic to
\[
\frac{C N^{2}}{\sqrt{\log N}}
\]
for some positive constant \(C\). Thus, the distances in the hexagonal lattice are slightly sparser than those in \(E_{8}\) or the Leech lattice, for which the corresponding counts of distinct distances are \(N^{2} / 2+O(1)\). This sparsity suggests that the
interpolation property might fail in \(\mathbb{R}^{2}\), and numerical computations indicate that it does:

Conjecture 7.5. Let \(r_{1}, r_{2}, \ldots\) be the positive real numbers of the form \((4 / 3)^{1 / 4} \sqrt{j^{2}+j k+k^{2}}\), where \(j\) and \(k\) are integers. Then radial Schwartz functions \(f: \mathbb{R}^{2} \rightarrow \mathbb{R}\) are not uniquely determined by the values \(f\left(r_{n}\right), f^{\prime}\left(r_{n}\right)\), \(\widehat{f}\left(r_{n}\right)\), and \(\widehat{f}^{\prime}\left(r_{n}\right)\) for integers \(n \geq 1\).

Indeed, this conjecture has subsequently been proved by Sardari [43]. More generally, in each dimension we expect that interpolation fails whenever the sequence \(r_{1}, r_{2}, \ldots\) contains only \(o\left(N^{2}\right)\) elements between 0 and \(N\) as \(N \rightarrow \infty\), and perhaps even \((c+o(1)) N^{2}\) elements for some constant \(c<\frac{1}{2}\). However, we have not explored this possibility thoroughly. Note that the interpolation property cannot depend solely on the asymptotic growth rate of the radii, because it is sensitive to deleting a single interpolation point. We have no characterization of when the interpolation property holds, and it is unclear just how sensitive it is. For example, does moving (but not removing) finitely many interpolation points preserve the interpolation property?

Cohn and Kumar [14] conjectured that the linear programming bounds are sharp in two dimensions and prove the universal optimality of the hexagonal lattice. There is strong numerical evidence in favor of this conjecture, and in fact the numerics converge far more quickly than in eight or twenty-four dimensions. However, it seems surprisingly difficult to prove that they converge to a sharp bound. Assuming Conjecture 7.5 holds, one cannot prove universal optimality in \(\mathbb{R}^{2}\) via a straightforward adaptation of the interpolation strategy used in \(\mathbb{R}^{8}\) and \(\mathbb{R}^{24}\). Instead, a more sophisticated approach may be needed.

Despite Lemma 7.4, universal optimality in \(\mathbb{R}^{1}\) can be proved using an interpolation theorem for a different function space, namely Shannon sampling for band-limited functions (see [14, p. 142]). Is it possible that universal optimality in \(\mathbb{R}^{2}\) also corresponds to an interpolation theorem for some space of radial functions? That would establish a satisfying pattern, but we are unable to propose what the relevant function space might be.

\section*{Acknowledgements}

We are grateful to Ganesh Ajjanagadde, Andriy Bondarenko, Matthew de Courcy-Ireland, Bill Duke, Noam Elkies, Yuri Gurevich, Tom Hales, Mathieu Lewin, Ed Saff, Peter Sarnak, Sylvia Serfaty, Rich Schwartz, Sal Torquato, Ramarathnam Venkatesan, Akshay Venkatesh, and Don Zagier for helpful conversations. We also thank Princeton and the Institute for Advanced Study for hosting Viazovska during part of this work.

