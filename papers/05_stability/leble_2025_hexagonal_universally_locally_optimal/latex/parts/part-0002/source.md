Let \(\alpha_{\dagger}\) be the threshold given by Lemma 3.2. We first focus on the contributions coming from \(\alpha \geq \alpha_{\dagger}\).
Claim 3.9 (Large \(\alpha\) 's). Let \(\alpha_{1} \geq \alpha_{\dagger}\) to be chosen later, and assume that \(\|\mathbf{p}\| \leq \frac{1}{\alpha_{1}}\). We have:
\[
\begin{aligned}
\int_{\alpha_{\dagger}}^{+\infty}\left(\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}+\mathbf{p}\right)-\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}\right)\right) \mathrm{dW}_{f} & (\alpha) \\
& \geq\left(\mathrm{c} \int_{\alpha_{\dagger}}^{+\infty} e^{-\pi \alpha r_{\star}^{2}} \mathrm{dW}_{f}(\alpha)-\mathrm{C} \int_{\alpha_{1}}^{+\infty} e^{-\frac{\pi \alpha}{2} r_{\star}^{2}} \mathrm{dW}_{f}(\alpha)\right) \mathrm{FS}(\mathbf{p})
\end{aligned}
\]
Proof. We split the integral into two parts:
\begin{itemize}
\item[-] For \(\alpha\) between \(\alpha_{\dagger}\) and \(\alpha_{1}\), since we assume that \(\|\mathbf{p}\| \leq \frac{1}{\alpha_{1}} \leq \frac{1}{\alpha}\) we can use our quantitative local minimality statement (3.3) and integrate it over \(\alpha\), which yields:
\[
\int_{\alpha_{\dagger}}^{\alpha_{1}}\left(\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}+\mathbf{p}\right)-\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}\right)\right) \mathrm{dW}_{f}(\alpha) \geq \mathrm{c} \int_{\alpha_{\dagger}}^{\alpha_{1}} e^{-\pi \alpha r_{\star}^{2}} \mathrm{dW}_{f}(\alpha) \times \mathrm{FS}(\mathbf{p}) .
\]
\item[-] If \(\alpha \geq \alpha_{1}\), we use instead the rough lower bound (3.4), which gives:
\[
\int_{\alpha_{1}}^{+\infty}\left(\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}+\mathbf{p}\right)-\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}\right)\right) \mathrm{dW}_{f}(\alpha) \geq-\mathrm{C} \int_{\alpha_{1}}^{+\infty} e^{-\frac{\pi \alpha}{2} r_{\star}^{2}} \mathrm{dW}_{f}(\alpha) \times \mathrm{FS}(\mathbf{p}) .
\]
\end{itemize}
We also write, for simplicity:
\[
\begin{aligned}
\int_{\alpha_{\dagger}}^{\alpha_{1}} e^{-\pi \alpha r_{\star}^{2}} \mathrm{dW}_{f}(\alpha)=\int_{\alpha_{\dagger}}^{+\infty} e^{-\pi \alpha r_{\star}^{2}} \mathrm{dW}_{f}(\alpha)-\int_{\alpha_{1}}^{+\infty} & e^{-\pi \alpha r_{\star}^{2}} \mathrm{dW}_{f}(\alpha) \\
& \geq \int_{\alpha_{\dagger}}^{+\infty} e^{-\pi \alpha r_{\star}^{2}} \mathrm{dW}_{f}(\alpha)-\int_{\alpha_{1}}^{+\infty} e^{-\frac{\pi \alpha}{2} r_{\star}^{2}} \mathrm{dW}_{f}(\alpha) .
\end{aligned}
\]
We obtain (3.35). \(\square\)

Next, we focus on the contributions to \(\mathrm{E}_{f}\) coming from \(\alpha \leq \alpha_{\dagger}\).

\section*{Step 2. Selecting \(\varepsilon\) for the small \(\alpha\) 's}

Claim 3.10. Let \(0<\alpha_{0} \leq \alpha_{\dagger}\) to be chosen later, and assume that \(\|\mathbf{p}\| \leq \mathrm{c}_{1} e^{-\frac{2 \pi}{\alpha_{0}} r_{\star}^{2}}\) with \(\mathrm{c}_{1}\) the constant appearing in Lemma 3.3. We have:
\[
\int_{0}^{\alpha_{\dagger}}\left(\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}+\mathbf{p}\right)-\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}\right)\right) \mathrm{dW}_{f}(\alpha) \geq\left(\mathrm{c}_{1} \int_{0}^{\alpha_{\dagger}} e^{-\frac{\pi}{\alpha} r_{\star}^{2}} \mathrm{dW}_{f}(\alpha)-\mathrm{C} \int_{0}^{\alpha_{0}} e^{-\frac{\pi}{2 \alpha} r_{\star}^{2}} \mathrm{dW}_{f}(\alpha)\right) \times \mathrm{SM}(\mathbf{p}) .
\]
Proof. We split again the integral into two parts:
\begin{itemize}
\item[-] If \(\alpha\) is between \(\alpha_{0}\) and \(\alpha_{\dagger}\), since we assume that \(\|\mathbf{p}\| \leq \mathrm{c}_{1} e^{-\frac{2 \pi}{\alpha_{0}} r_{\star}^{2}} \leq \mathrm{c}_{1} e^{-\frac{2 \pi}{\alpha} r_{\star}^{2}}\), we can use our quantitative local minimality bound (3.5), which yields:
\[
\int_{\alpha_{0}}^{\alpha_{\dagger}}\left(\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}+\mathbf{p}\right)-\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}\right)\right) \mathrm{dW}_{f}(\alpha) \geq \mathrm{c}_{1} \int_{\alpha_{0}}^{\alpha_{\dagger}} e^{-\frac{\pi}{\alpha} r_{\star}^{2}} \mathrm{dW}_{f}(\alpha) \times \mathrm{FS}(\mathbf{p}) .
\]
\item[-] If \(\alpha\) is smaller than \(\alpha_{0}\), we use instead the rough lower bound (3.6), which gives:
\[
\int_{0}^{\alpha_{0}}\left(\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}+\mathbf{p}\right)-\mathrm{E}_{\alpha}\left(\mathrm{A}_{2}\right)\right) \mathrm{dW}_{f}(\alpha) \geq-\mathrm{C} \int_{0}^{\alpha_{0}} \alpha^{-1} \mathrm{dW}_{f}(\alpha) \times \mathrm{FS}(\mathbf{p}) .
\]
\end{itemize}
Again, for simplicity, we write:
\[
\begin{aligned}
\int_{\alpha_{0}}^{\alpha_{\dagger}} e^{-\frac{\pi}{\alpha} r_{\star}^{2}} \mathrm{dW}_{f} & (\alpha)=\int_{0}^{\alpha_{\dagger}} e^{-\frac{\pi}{\alpha} r_{\star}^{2}} \mathrm{dW}_{f}(\alpha)-\int_{0}^{\alpha_{0}} e^{-\frac{\pi}{\alpha} r_{\star}^{2}} \mathrm{dW}_{f}(\alpha) \\
& \geq \int_{0}^{\alpha_{\dagger}} e^{-\frac{\pi}{\alpha} r_{\star}^{2}} \mathrm{dW}_{f}(\alpha)-\int_{0}^{\alpha_{0}} e^{-\frac{\pi}{2 \alpha} r_{\star}^{2}} \mathrm{dW}_{f}(\alpha) \geq \int_{0}^{\alpha_{\dagger}} e^{-\frac{\pi}{\alpha} r_{\star}^{2}} \mathrm{dW}_{f}(\alpha)-\int_{0}^{\alpha_{0}} \alpha^{-1} \mathrm{dW}_{f}(\alpha),
\end{aligned}
\]
and we obtain (3.36). \(\square\)

\section*{Step 3. Conclusion}

In summary, for all \(\alpha_{0} \leq \alpha_{\dagger} \leq \alpha_{1}\), assuming that
\[
\|\mathbf{p}\| \leq \min \left(\frac{1}{\alpha_{1}}, \mathrm{c}_{1} e^{-\frac{2 \pi}{\alpha_{0}} r_{\star}^{2}}\right),
\]
we obtain the following lower bound on \(\mathrm{E}_{f}\left(\mathrm{~A}_{2}+\mathbf{p}\right)-\mathrm{E}_{f}\left(\mathrm{~A}_{2}\right)\) (recall that SM(p) controls FS(p) by (2.15)):
\[
\begin{aligned}
\mathrm{E}_{f}\left(\mathrm{~A}_{2}+\mathbf{p}\right)-\mathrm{E}_{f}\left(\mathrm{~A}_{2}\right) \geq\left(\mathrm { c } \left(\int_{\alpha_{\dagger}}^{+\infty}\right.\right. & \left.e^{-\pi \alpha r_{\star}^{2}} \mathrm{dW}_{f}(\alpha)+\int_{0}^{\alpha_{\dagger}} e^{-\frac{\pi}{\alpha} r_{\star}^{2}} \mathrm{dW}_{f}(\alpha)\right) \\
& \left.-\mathrm{c}\left(\int_{\alpha_{1}}^{+\infty} e^{-\frac{\pi \alpha}{2} r_{\star}^{2}} \mathrm{dW}_{f}(\alpha)+\int_{0}^{\alpha_{0}} \alpha^{-1} \mathrm{dW}_{f}(\alpha)\right)\right) \times \mathrm{FS}(\mathbf{p}) .
\end{aligned}
\]
We make two observations:
\begin{itemize}
\item[1.] By definition, for all \(r>0\), the integral \(\int_{0}^{+\infty} e^{-\pi \alpha r^{2}} \mathrm{dW}_{f}(\alpha)=f(r)\) is finite, so in particular \(\alpha \mapsto e^{-\frac{\pi \alpha}{2} r_{\star}^{2}}\) is \(\mathrm{W}_{f}\)-integrable at infinity.
\item[2.] The condition \(\mathrm{E}_{f}\left(\mathrm{~A}_{2}\right)<+\infty\) is equivalent to \(r \mapsto r f(r)\) being integrable at infinity, see Remark 1.1. A direct computation shows that:
\[
\int_{1}^{+\infty} r f(r) \mathrm{d} r=\int_{0}^{+\infty} \int_{1}^{+\infty} r e^{-\pi \alpha r^{2}} \mathrm{~d} r \mathrm{dW}_{f}(\alpha)=\int_{0}^{+\infty} \alpha^{-1} \int_{\sqrt{\alpha}}^{+\infty} e^{-\pi u^{2}} \mathrm{~d} u \mathrm{dW}_{f}(\alpha),
\]
and thus this finiteness condition implies that \(\alpha \mapsto \alpha^{-1}\) must be \(\mathrm{W}_{f}\)-integrable near 0.
\end{itemize}

As a consequence, by choosing \(\alpha_{1}\) large enough and \(\alpha_{0}\) small enough (depending on \(f\) ), we can ensure that the parenthesis in (3.38) is positive. Taking \(\varepsilon\) as the right-hand side of (3.37), and imposing \(\|\mathbf{p}\| \leq \varepsilon\), we deduce that \(\mathrm{A}_{2}\) is locally optimal for \(\mathrm{E}_{f}\). This proves the first statement in Theorem 2.

Moreover, we see that \(\alpha_{0}, \alpha_{1}\) can be chosen uniformly over families \(\mathcal{F}\) of c.m.s.d functions \(f\) such that:
\[
\lim _{\alpha_{0} \rightarrow 0, \alpha_{1} \rightarrow \infty} \frac{\int_{\alpha_{1}}^{+\infty} e^{-\frac{\pi \alpha}{2} r_{\star}^{2}} \mathrm{dW}_{f}(\alpha)+\int_{0}^{\alpha_{0}} \alpha^{-1} \mathrm{dW}_{f}(\alpha)}{\int_{\alpha_{\dagger}}^{+\infty} e^{-\pi \alpha r_{\star}^{2}} \mathrm{dW}_{f}(\alpha)+\int_{0}^{\alpha_{\dagger}} e^{-\frac{\pi}{\alpha} r_{\star}^{2}} \mathrm{dW}_{f}(\alpha)}=0 \text { uniformly for } f \in \mathcal{F} \text {. }
\]
Here \(\alpha_{\dagger} \geq 1\) is the threshold from Lemma 3.2, for which we never searched an explicit value. For simplicity, we replace it by 1 in the integral bounds, which is valid because:
\[
\int_{1}^{+\infty} e^{-\pi \alpha r_{\star}^{2}} \mathrm{dW}_{f}(\alpha)+\int_{0}^{1} e^{-\frac{\pi}{\alpha} r_{\star}^{2}} \mathrm{dW}_{f}(\alpha) \leq \mathrm{C}\left(\int_{\alpha_{\dagger}}^{+\infty} e^{-\pi \alpha r_{\star}^{2}} \mathrm{dW}_{f}(\alpha)+\int_{0}^{\alpha_{\dagger}} \alpha^{-1} \mathrm{dW}_{f}(\alpha)\right),
\]
indeed, \(e^{-\pi \alpha r_{\star}^{2}}, e^{-\frac{\pi}{\alpha} r_{\star}^{2}}\) are comparable for \(\alpha \in\left[1, \alpha_{\dagger}\right]\). This concludes the proof of Theorem 2.

\section*{A. Reduction to periodic perturbations: proof of Lemma 2.1}

Let \(f\) be a c.m.s.d function - in particular, \(f\) is smooth and decreasing. Without loss of generality, we can assume that \(x \mapsto f(|x|)\) (or equivalently \(r \mapsto r f(r)\) ) is integrable at \(\infty\), otherwise both \(\mathrm{E}_{f}\left(\mathrm{~A}_{2}\right)\) and \(\mathrm{E}_{f}\left(\mathrm{~A}_{2}+\mathbf{p}\right)\) are infinite and there is nothing to prove.

For \(N \geq 1\), let \(\mathrm{L}_{N}\) be the sub-lattice of \(\mathrm{A}_{2}\) generated by the vectors \(2 N \sigma\) and \(2 N \tau\), and let \(\Lambda_{N}\) be a fundamental domain (here a parallelogram) for \(\mathrm{L}_{N}\) given by \(\Lambda_{N}:=\left\{s N \sigma+t N \tau,(s, t) \in[-1,1]^{2}\right\}\).

The sequence of shapes \(\left(\Lambda_{N}\right)_{N \geq 1}\) converges to \(\mathbb{R}^{2}\) in the sense of Van Hove, see [FV17, Sec. 3.2.1]. It is folklore that the following limit exists (see e.g. [BL15, Sec. 2.4]):
\[
\lim _{r \rightarrow \infty} \frac{1}{\left|\left(\mathrm{~A}_{2}+\mathbf{p}\right) \cap \mathrm{B}_{r}\right|} \sum_{x, y \in\left(\mathrm{~A}_{2}+\mathbf{p}\right) \cap \mathrm{B}_{r}, x \neq y} f(|x-y|),
\]
cf. (1.1), and coincides with the same limit taken along the sequence \(\left(\Lambda_{N}\right)_{N \geq 1}\), thus we have:
\[
\mathrm{E}_{f}\left(\mathrm{~A}_{2}+\mathbf{p}\right)=\lim _{N \rightarrow \infty} \frac{1}{\left|\left(\mathrm{~A}_{2}+\mathbf{p}\right) \cap \Lambda_{N}\right|} \sum_{x, y \in\left(\mathrm{~A}_{2}+\mathbf{p}\right) \cap \Lambda_{N}, x \neq y} f(|x-y|) .
\]
In particular, we can take \(N\) large enough such that:
\[
\frac{1}{\left|\left(\mathrm{~A}_{2}+\mathbf{p}\right) \cap \Lambda_{N}\right|} \sum_{x, y \in\left(\mathrm{~A}_{2}+\mathbf{p}\right) \cap \Lambda_{N}, x \neq y} f(|x-y|) \leq \mathrm{E}_{f}\left(\mathrm{~A}_{2}+\mathbf{p}\right)+\delta .
\]
We restrict \(\mathbf{p}\) to the parallelogram \(\Lambda_{N}\), and define \(\mathbf{p}_{\text {per }}\) as the \(\mathrm{L}_{N}\)-periodic extension of \(\mathbf{p}\) to \(\mathrm{A}_{2}\). Of course, we have \(\left\|\mathbf{p}_{\text {per }}\right\| \leq\|\mathbf{p}\|\). It remains to prove that \(\mathrm{E}_{f}\left(\mathrm{~A}_{2}+\mathbf{p}_{\text {per }}\right)\) is not much larger than \(\mathrm{E}_{f}\left(\mathrm{~A}_{2}+\mathbf{p}\right)\).

Consider the sub-sequence of shapes \(\left(\Lambda_{k N}\right)_{k \geq 1}\). For the same reason as above, we have:
\[
\mathrm{E}_{f}\left(\mathrm{~A}_{2}+\mathbf{p}_{\text {per }}\right)=\lim _{k \rightarrow \infty} \frac{1}{\left|\left(\mathrm{~A}_{2}+\mathbf{p}_{\text {per }}\right) \cap \Lambda_{k N}\right|} \sum_{x, y \in\left(\mathrm{~A}_{2}+\mathbf{p}_{\text {per }}\right) \cap \Lambda_{k N}, x \neq y} f(|x-y|) .
\]
Notice that \(\Lambda_{k N}\) is the disjoint union of \(k^{2}\) disjoint copies of \(\Lambda_{N}\). Since \(\mathbf{p}_{\text {per }}\) is periodic by construction, and coincides with \(\mathbf{p}\) on \(\Lambda_{N}\), we have:
\[
\left|\left(\mathrm{A}_{2}+\mathbf{p}_{\text {per }}\right) \cap \Lambda_{k N}\right|=k^{2}\left|\left(\mathrm{~A}_{2}+\mathbf{p}\right) \cap \Lambda_{N}\right| .
\]
Moreover, the energy within \(\Lambda_{k N}\) is given by \(k^{2}\) times the energy within \(\Lambda_{N}\), plus the interactions between each copy of \(\Lambda_{N}\) and the rest of the configuration. Since \(f\) is decreasing and \(x \mapsto f(|x|)\) is integrable at infinity, we have, for \(x \in \Lambda_{N}\)
\[
\sum_{y \in\left(\mathbf{A}_{2}+\mathbf{p}_{\text {per }}\right) \backslash \Lambda_{N}}|f(x-y)|=o_{\operatorname{dist}\left(x, \partial \Lambda_{N}\right) \rightarrow \infty}(1),
\]
and thus we can bound the interaction between each copy and the rest of the configuration by:
\[
\sum_{x \in\left(\mathrm{~A}_{2}+\mathbf{p}_{\mathrm{per}}\right) \cap \Lambda_{N}, y \in\left(\mathrm{~A}_{2}+\mathbf{p}_{\mathrm{per}}\right) \backslash \Lambda_{N}}|f(|x-y|)|=o\left(\left|\Lambda_{N}\right|\right),
\]
using the fact that boundary contributions are negligible with respect to the volume. In particular, choosing \(N\) large enough, we have:
\[
\frac{1}{\left|\Lambda_{N}\right|} \sum_{x \in\left(\mathrm{~A}_{2}+\mathbf{p}_{\text {per }}\right) \cap \Lambda_{N}, y \in\left(\mathrm{~A}_{2}+\mathbf{p}_{\text {per }}\right) \backslash \Lambda_{N}}|f(x-y)| \leq \delta,
\]
which in particular implies for all \(k \geq 1\) :
\[
\sum_{x, y \in\left(\mathrm{~A}_{2}+\mathbf{p}_{\text {per }}\right) \cap \Lambda_{k N}, x \neq y} f(|x-y|) \leq k^{2} \times \sum_{x, y \in\left(\mathrm{~A}_{2}+\mathbf{p}\right) \cap \Lambda_{N}, x \neq y} f(|x-y|)+k^{2} \delta .
\]
Dividing by \(\left|\left(\mathrm{A}_{2}+\mathbf{p}_{\text {per }}\right) \cap \Lambda_{k N}\right|=k^{2}\left|\left(\mathrm{~A}_{2}+\mathbf{p}\right) \cap \Lambda_{N}\right|\), inserting (A.1), and sending \(k \rightarrow \infty\) (see (A.2)) yields the result.

\section*{B. Proof of the "geometric" Lemma 2.10}

Without loss of generality, we assume that \(S\) has sidelength \(r=1\). For \(k, v\) fixed, we want to prove:
\[
\sum_{s \in S} w_{s}(k)|s \cdot v|^{2} \geq \frac{1}{4}\left(\sum_{s \in S} w_{s}(k)\right)|v|^{2}, \quad \text { with } w_{s}(k):=2(1-\cos (2 \pi k \cdot s)) .
\]
This can be rewritten in "linear algebraic" terms as:
\[
\mathrm{M} v \cdot v \geq \frac{1}{4}|v|^{2}, \quad \text { where } \mathrm{M}:=\frac{1}{\sum_{s \in S} w_{s}(u)} \sum_{s \in S} w_{s}(k) s s^{T} .
\]
The matrix M is positive symmetric as a mixture of orthogonal projections. We can write it down explicitly using the fact that the vertices of \(S\) are given by:
\[
s_{1}:=(1,0), \quad s_{2}:=\left(\frac{1}{2}, \frac{\sqrt{3}}{2}\right), \quad s_{3}=s_{2}-s_{1}=\left(-\frac{1}{2}, \frac{\sqrt{3}}{2}\right),
\]
together with their opposites, which yield the same contributions. We obtain:
\[
\mathrm{M}=\frac{1}{w_{1}+w_{2}+w_{3}}\left(\begin{array}{ll}
w_{1}+\frac{w_{2}+w_{3}}{4} & \frac{\sqrt{3}}{4}\left(w_{2}-w_{3}\right) \\
\frac{\sqrt{3}}{4}\left(w_{2}-w_{3}\right) & \frac{3}{4}\left(w_{2}+w_{3}\right)
\end{array}\right)
\]
where we write \(w_{1}, w_{2}, w_{3}\) instead of \(w_{s_{1}}(k), w_{s_{2}}(k), w_{s_{3}}(k)\). Clearly, trM = 1, and det M is given by
\[
\operatorname{det} \mathrm{M}=\frac{3}{4} \frac{w_{1} w_{2}+w_{2} w_{3}+w_{1} w_{3}}{\left(w_{1}+w_{2}+w_{3}\right)^{2}} .
\]
An elementary computation shows that the smallest eigenvalue \(\lambda_{\text {min }}\) of M is then equal to
\[
\lambda_{\min }=\frac{1-\sqrt{1-4 \operatorname{det} \mathrm{M}}}{2} .
\]
Proving that \(\lambda_{\text {min }} \geq \frac{1}{4}\) will imply (B.1). By our expression (B.2) for \(\operatorname{det} \mathrm{M}\), this is equivalent to having:
\[
\frac{w_{1} w_{2}+w_{2} w_{3}+w_{1} w_{3}}{\left(w_{1}+w_{2}+w_{3}\right)^{2}} \geq \frac{1}{4} .
\]
Such an inequality is of course false if \(w_{1}, w_{2}, w_{3}\) are arbitrary positive numbers, because one of them could be much larger than the other two, making the ratio very small. We now claim that since \(s_{3}=s_{2}-s_{1}\), there cannot be one term among \(w_{1}, w_{2}, w_{3}\) which is much larger than the other two.

Claim B.1. We have:
\[
w_{1} w_{2}+w_{2} w_{3}+w_{1} w_{3} \geq \frac{1}{4}\left(w_{1}+w_{2}+w_{3}\right)^{2} .
\]
Proof. For \(j \in\{1,2,3\}\) let \(\theta_{j}:=2 \pi s_{j} \cdot k\) and let \(c_{j}:=\cos \theta_{j}\). We have by definition:
\[
w_{j}=2\left(1-c_{j}\right)=4 \sin ^{2}\left(\frac{\theta_{j}}{2}\right) .
\]
The inequality (B.3) can then be re-written, after some algebra, as:
\[
4\left(c_{1} c_{2}+c_{2} c_{3}+c_{3} c_{1}\right)-\left(c_{1}+c_{2}+c_{3}\right)^{2}-2\left(c_{1}+c_{2}+c_{3}\right)+3 \geq 0 .
\]
Introduce the auxiliary variable \(t:=\sin \left(\theta_{1}\right) \sin \left(\theta_{2}\right)\). Since \(s_{3}=s_{2}-s_{1}\) as vectors, we have:
\[
c_{3}=\cos \left(\theta_{3}\right)=\cos \left(2 \pi s_{3} \cdot k\right)=\cos \left(2 \pi\left(s_{2}-s_{1}\right) \cdot k\right)=\cos \left(\theta_{2}-\theta_{1}\right)=c_{1} c_{2}+\sin \left(\theta_{1}\right) \sin \left(\theta_{2}\right)=c_{1} c_{2}+t .
\]

Injecting this, and noticing that \(t^{2}=\left(1-c_{1}^{2}\right)\left(1-c_{2}^{2}\right)\), we can re-write the left-hand side of (B.4) as:
\[
\begin{aligned}
4\left(c_{1} c_{2}+c_{2} c_{3}+c_{3} c_{1}\right)-\left(c_{1}+c_{2}+c_{3}\right)^{2}-2\left(c_{1}+c_{2}\right. & \left.+c_{3}\right)+3 \\
& =4\left(1-c_{1}\right)\left(1-c_{2}\right)-\left(t+\left(1-c_{1}\right)\left(1-c_{2}\right)\right)^{2}
\end{aligned}
\]
Finally, some elementary trigonometry yields:
\[
\left(1-c_{1}\right)\left(1-c_{2}\right)=4 \sin ^{2}\left(\frac{\theta_{1}}{2}\right) \sin ^{2}\left(\frac{\theta_{2}}{2}\right), \quad t+\left(1-c_{1}\right)\left(1-c_{2}\right)=4 \sin \left(\frac{\theta_{1}}{2}\right) \sin \left(\frac{\theta_{2}}{2}\right) \cos \left(\frac{\theta_{1}-\theta_{2}}{2}\right) .
\]
The inequality (B.4) expresses that the right-hand side of (B.5) is non-negative, and is thus equivalent to:
\[
16 \sin ^{2}\left(\frac{\theta_{1}}{2}\right) \sin ^{2}\left(\frac{\theta_{2}}{2}\right)-16 \sin ^{2}\left(\frac{\theta_{1}}{2}\right) \sin ^{2}\left(\frac{\theta_{2}}{2}\right) \cos ^{2}\left(\frac{\theta_{1}-\theta_{2}}{2}\right) \geq 0,
\]
which is true, and concludes the proof of the claim. \(\square\)

Now, the inequality (B.3) being satisfied, we get (B.1), which yields the result.

\section*{C. Proof of Proposition 2.12}

Recall that \(v\) is a fixed unit vector and that \(\Psi_{\alpha, v}\) is defined on the fundamental domain \(\mathcal{H}\) of \(\mathrm{A}_{2}\) by:
\[
\Psi_{\alpha, v}: u \mapsto \sum_{x \in \mathrm{~A}_{2}}|(x+u) \cdot v|^{2} e^{-\frac{\pi}{\alpha}|x+u|^{2}} .
\]
We want to show that \(\Psi_{\alpha}\) is minimal at 0 , with a lower bound of the form \(\Psi_{\alpha, v}(u)-\Psi_{\alpha, v}(0) \geq \mathrm{c} e^{-\frac{\pi}{\alpha} r_{\star}^{2}}|u|^{2}\).

\begin{figure}
\includegraphics[alt={},max width=\textwidth]{https://cdn.mathpix.com/cropped/160d7437-9055-405e-aec6-db8456b73df4-23.jpg?height=256&width=295&top_left_y=1418&top_left_x=886}
\captionsetup{labelformat=empty}
\caption{Figure 2: A close-up of the fundamental hexagon \(\mathcal{H}\), surrounded by the first "shell" of the lattice.}
\end{figure}

We will use the following numerical constants:
\[
r_{\star}=\sqrt{\frac{2}{\sqrt{3}}} \approx 1.0746, \quad \bar{\alpha}:=0.552 .
\]
We distinguish between two ranges for \(\alpha\) : "large" (between \(\bar{\alpha}\) and \(\alpha_{\dagger}\) ) and "small" (between 0 and \(\bar{\alpha}\) ).

\section*{C.1. First case: \(\alpha\) large.}

Lemma C.1. Let \(\alpha_{\dagger}\) be fixed. There exists \(\mathrm{c}>0\) such that for all \(\alpha \in\left(\bar{\alpha}, \alpha_{\dagger}\right)\), for all unit vector \(v\), and all \(u\) in \(\mathcal{H}\), we have:
\[
\Psi_{\alpha, v}(u)-\Psi_{\alpha, v}(0) \geq c e^{-\frac{\pi}{\alpha} r_{\star}^{2}}|u|^{2} .
\]
Proof. Assume that \(\alpha \in\left(\bar{\alpha}, \alpha_{\dagger}\right)\) and fix a unit vector \(v\).

Step 1. Moving to Fourier side. Taking the Fourier transform of \(x \mapsto|(x+u) \cdot v|^{2} e^{-\frac{\pi}{\alpha}|x+u|^{2}}\) in \(\mathbb{R}^{2}\), for \(u \in \mathbb{R}^{2}\) fixed and \(|v|=1\) yields:
\[
k \mapsto \frac{\alpha^{2}}{2 \pi}\left(1-2 \pi \alpha|k \cdot v|^{2}\right) e^{-\pi \alpha|k|^{2}} e^{2 i \pi u \cdot k},
\]
and thus, applying Poisson's summation formula, for all \(u \in \mathcal{H}\) we have the identity:
\[
\Psi_{\alpha}(u)=\frac{\alpha^{2}}{2 \pi}\left(1+\sum_{k \in \widehat{\mathrm{~A}}_{2}, k \neq 0}\left(1-2 \pi \alpha|k \cdot v|^{2}\right) e^{-\pi \alpha|k|^{2}} \cos (2 \pi u \cdot k)\right),
\]
and thus in particular, we can write the difference \(\Psi_{\alpha}(u)-\Psi_{\alpha}(0)\) as:
\[
\Psi_{\alpha}(u)-\Psi_{\alpha}(0)=\frac{\alpha^{2}}{2 \pi} \sum_{k \in \widehat{\mathrm{~A}}_{2}, k \neq 0}\left(2 \pi \alpha|k \cdot v|^{2}-1\right) e^{-\pi \alpha|k|^{2}}(1-\cos (2 \pi u \cdot k)) .
\]

Step 2. Using the periodic 2-design property. Fix a shell \(S\) of radius \(r>0\) within \(\widehat{\mathrm{A}}_{2}\) and write:
\[
\sum_{s \in S}\left(2 \pi \alpha|s \cdot v|^{2}-1\right) e^{-\pi \alpha|s|^{2}}(1-\cos (2 \pi u \cdot s))=\left(\pi \alpha \sum_{s \in S} w_{s}(u)|s \cdot v|^{2}-\frac{1}{2} \sum_{s \in S} w_{s}(u)\right) e^{-\pi \alpha r^{2}},
\]
with non-negative weights \(w_{s}(u)=2(1-\cos (2 \pi u \cdot s))\) as in (2.20). Applying Lemma 2.10 we get:
\[
\pi \alpha \sum_{s \in S} w_{s}(u)|s \cdot v|^{2}-\frac{1}{2} \sum_{s \in S} w_{s}(u) \geq\left(\frac{1}{4} \pi \alpha r^{2}-\frac{1}{2}\right) \sum_{s \in S} w_{s}(u)=\frac{1}{4} \pi r^{2}\left(\alpha-\frac{2}{\pi r^{2}}\right) \sum_{s \in S} w_{s}(u) .
\]
Since \(r \geq r_{\star}\), since we assume \(\alpha \geq \bar{\alpha}\), and since the following numerical inequality is true:
\[
\bar{\alpha}>\frac{2}{\pi r_{\star}^{2}}=\frac{\sqrt{3}}{\pi} \quad(0.552>0.55132 . .)
\]
the right-hand side of (C.5) is non-negative, thus so is (C.4).
Step 3. Quadratic lower bound. All the shells have a positive contribution, we focus on the first one.
Claim C.2. For all \(u \in \mathcal{H}\), we have, \(S^{\star}\) being the first shell of the lattice \(\widehat{\mathrm{A}}_{2}\) :
\[
\sum_{s \in S^{\star}} w_{s}(u) \geq 48 r_{\star}^{2}|u|^{2} .
\]
Proof. By the choice of the fundamental cell \(\mathcal{H}\), we have \(|u \cdot s| \leq \frac{1}{2}\) for all \(s \in S^{\star}\) and \(u \in \mathcal{H}\). Using the lower bound \(1-\cos x \geq \frac{2}{\pi^{2}} x^{2}\) valid for \(|x| \leq \pi\), we get:
\[
w_{s}(u)=2(1-\cos (2 \pi u \cdot s)) \geq 16|u \cdot s|^{2} .
\]
Summing over the six vertices of \(S^{\star}\) and using the 2-design property (2.16), we get (C.6). \(\square\)

Combining (C.4), (C.5) and (C.6) we obtain:
\[
\sum_{s \in S^{\star}}\left(2 \pi \alpha|s \cdot v|^{2}-1\right) e^{-\pi \alpha|s|^{2}}(1-\cos (2 \pi u \cdot s)) \geq 12 \pi r_{\star}^{4}\left(\alpha-\frac{2}{\pi r_{\star}^{2}}\right)|u|^{2} .
\]
Returning to (C.3) and keeping only the first shell as a lower bound, we thus get:
\[
\Psi_{\alpha, v}(u)-\Psi_{\alpha, v}(0) \geq 6 \alpha^{2} r_{\star}^{4}\left(\alpha-\frac{2}{\pi r_{\star}^{2}}\right) e^{-\pi \alpha r_{\star}^{2}}|u|^{2} .
\]

For \(\alpha \geq \bar{\alpha}>\frac{2}{\pi r_{\star}^{2}}\), we can write, for some small universal constant c
\[
6 r_{\star}^{4}\left(\alpha-\frac{2}{\pi r_{\star}^{2}}\right) \geq \mathrm{c} \alpha .
\]
We have thus obtained
\[
\Psi_{\alpha, v}(u)-\Psi_{\alpha, v}(0) \geq \mathrm{c} \alpha^{3} e^{-\pi \alpha r_{\star}^{2}}|u|^{2} .
\]
It is more convenient for us to re-write this as in (C.2). This is valid because, for \(\alpha\) between \(\bar{\alpha}\) and \(\alpha_{\dagger}\) :
\[
\alpha^{3} e^{-\pi \alpha r_{\star}^{2}} \geq c e^{-\frac{\pi}{\alpha} r_{\star}^{2}} .
\] \(\square\)

\section*{C.2. Second case: \(\alpha\) small.}

Returning to the original expression (C.1) for \(\Psi_{\alpha, v}\), we write for \(u \in \mathcal{H}\) :
\[
\Psi_{\alpha, v}(u)=|u \cdot v|^{2} e^{-\frac{\pi}{\alpha}|u|^{2}}+\sum_{x \in \mathrm{~A}_{2} \backslash\{0\}}|(x+u) \cdot v|^{2} e^{-\frac{\pi}{\alpha}|x+u|^{2}}, \quad \Psi_{\alpha, v}(0)=\sum_{x \in \mathrm{~A}_{2} \backslash\{0\}}|x \cdot v|^{2} e^{-\frac{\pi}{\alpha}|x|^{2}} .
\]
Until the end of the proof, we assume that \(\alpha\) is "small" in the sense:
\[
\alpha \leq \bar{\alpha}:=0.552
\]
and our goal is to prove, for some constant \(\mathrm{c}>0\) independent of \(\alpha, u\) :
\[
\Psi_{\alpha, v}(u)-\Psi_{\alpha, v}(0) \geq c e^{-\frac{\pi}{\alpha} r_{\star}^{2}}|u|^{2} .
\]

The proof uses only elementary tools but is a bit intricate. We treat the first shell (and the origin) and the higher shells separately, and then distinguish several regimes in each case.

\section*{C.3. The first shell and the origin}

Let \(S^{\star}\) be the first shell of \(\mathrm{A}_{2}\). We denote by \(\Psi_{\alpha, v}^{\star}\) the contribution coming from \(S^{\star} \cup\{0\}\) :
\[
\Psi_{\alpha, v}^{\star}: u \mapsto|u \cdot v|^{2} e^{-\frac{\pi}{\alpha}|u|^{2}}+\sum_{s \in S^{\star}}|(s+u) \cdot v|^{2} e^{-\frac{\pi}{\alpha}|s+u|^{2}} .
\]
Using the 2 -design property (2.16), for every shell \(S\) of radius \(r\) we have
\[
\sum_{s \in S}|s \cdot v|^{2} e^{-\frac{\pi}{\alpha}|s|^{2}}=3 r^{2} e^{-\frac{\pi}{\alpha} r^{2}}
\]
so we are interested in finding a lower bound of the form:
\[
\Psi_{\alpha, v}^{\star}(u)-\Psi_{\alpha, v}^{\star}(0)=|u \cdot v|^{2} e^{-\frac{\pi}{\alpha}|u|^{2}}+\sum_{s \in S^{\star}}|(s+u) \cdot v|^{2} e^{-\frac{\pi}{\alpha}|s+u|^{2}}-3 r_{\star}^{2} e^{-\frac{\pi}{\alpha} r_{\star}^{2}} \geq \mathrm{c}|u|^{2} e^{-\frac{\pi}{\alpha} r_{\star}^{2}} .
\]
We will consider three cases:
\begin{itemize}
\item[1.] If \(|u \cdot v|\) is "large", a direct computation suffices.
\item[2.] If \(|u \cdot v|\) is "small" and \(|u|\) is "small", we use a Taylor expansion.
\item[3.] If \(|u \cdot v|\) is "small" and \(|u|\) is "large", direct or perturbative computations fail. We identify a "good vertex" within the first shell and show that its contribution is always big enough for (C.7) to hold. This relies on a tedious identification of the "worst case scenario" among all possible parameters.
\end{itemize}
Some of the arguments below rely on purely numerical inequalities between certain explicit quantities. A Python notebook that checks those inequalities is available here.

\section*{C.4. First situation: \(|u \cdot v|\) is large.}

This first part deals only with the contribution of the origin. We make a simple observation:
Claim C. 3 (If \(|u \cdot v|\) is "large".). There exists a constant \(\mathrm{c}>0\) such that the following holds. Assume that \(u, \alpha, v\) are such that:
\[
|u \cdot v| \geq \sqrt{3.01} r_{\star} e^{\frac{\pi}{2 \alpha}\left(|u|^{2}-r_{\star}^{2}\right)},
\]
then we have:
\[
\Psi_{\alpha, v}^{\star}(u)-\Psi_{\alpha, v}^{\star}(0) \geq \mathrm{c}|u|^{2} e^{-\frac{\pi}{\alpha} r_{\star}^{2}} .
\]
Proof. Discarding the contribution from the first shell and keeping only the one from 0 in (C.8), we get:
\[
\Psi_{\alpha, v}^{\star}(u)-\Psi_{\alpha, v}^{\star}(0) \geq|u \cdot v|^{2} e^{-\frac{\pi}{\alpha}|u|^{2}}-3 r_{\star}^{2} e^{-\frac{\pi}{\alpha} r_{\star}^{2}}=\left(|u \cdot v|^{2} e^{\frac{\pi}{\alpha}\left(r_{\star}^{2}-|u|^{2}\right)}-3 r_{\star}^{2}\right) e^{-\frac{\pi}{\alpha} r_{\star}^{2}} .
\]
Our assumption (C.9) ensures that
\[
|u \cdot v|^{2} e^{\frac{\pi}{\alpha}\left(r_{\star}^{2}-|u|^{2}\right)} \geq 3.01 r_{\star}^{2},
\]
so in particular, for some small constant \(\mathrm{c}>0\) we can guarantee that, as stated in (C.10):
\[
\Psi_{\alpha, v}^{\star}(u)-\Psi_{\alpha, v}^{\star}(0) \geq c r_{\star}^{2} e^{-\frac{\pi}{\alpha} r_{\star}^{2}} \geq c|u|^{2} e^{-\frac{\pi}{\alpha} r_{\star}^{2}} .
\] \(\square\)

In the sequel, when considering \(\Psi_{\alpha, v}^{\star}\), we may thus assume that \(|u \cdot v|\) is not "large" as in (C.9).

\section*{C.5. Second situation: \(|u \cdot v|\) is small and \(|u|\) is small.}

We now turn to the case where \(|u|\) is small compared to \(\alpha\), in the sense that \(\frac{\pi}{\alpha}|u| \leq \mu_{\star}\), for a certain threshold \(\mu_{\star}\).

Lemma C.4. There exists \(\mathrm{c}>0\) such that the following holds. Assume that \(u, v, \alpha\) are such that:
\[
\alpha \leq \bar{\alpha}, \quad|u \cdot v| \leq \sqrt{3.01} r_{\star} e^{\frac{\pi}{2 \alpha}}\left(|u|^{2}-r_{\star}^{2}\right), \quad \frac{\pi}{\alpha}|u| \leq \mu_{\star}=2.73 .
\]
Then we have:
\[
\Psi_{\alpha, v}^{\star}(u)-\Psi_{\alpha, v}^{\star}(0) \geq \mathrm{c}|u|^{2} e^{-\frac{\pi}{\alpha} r_{\star}^{2}} .
\]
Proof. We will prove that
\[
\sum_{s \in S^{\star}}|(s+u) \cdot v|^{2} e^{-\frac{\pi}{\alpha}|s+u|^{2}}-3 r_{\star}^{2} \geq 0.01|u|^{2} e^{-\frac{\pi}{\alpha} r_{\star}^{2}}
\]
which clearly implies (C.12). Expand the squares in the summands of (C.13) and write, for \(s \in S^{\star}\) :
\[
((s+u) \cdot v)^{2} e^{-\frac{\pi}{\alpha}|s+u|^{2}}=\left((s \cdot v)^{2}+2(s \cdot v)(u \cdot v)+(u \cdot v)^{2}\right) e^{-\frac{2 \pi}{\alpha} s \cdot u} e^{-\frac{\pi}{\alpha}|u|^{2}-\frac{\pi}{\alpha} r_{\star}^{2}} .
\]
We focus first on the \(s\)-dependent part of the sum, namely:
\[
\text { Sum }:=\sum_{s \in S^{\star}}\left((s \cdot v)^{2}+2(s \cdot v)(u \cdot v)+(u \cdot v)^{2}\right) e^{-\frac{2 \pi}{\alpha} s \cdot u} \text {. }
\]

\section*{Step 1. A Taylor expansion to third order.}

Using the following elementary lower bound:
\[
e^{-\frac{2 \pi}{\alpha} s \cdot u} \geq \sum_{k=0}^{3} \frac{1}{k!}\left(-\frac{2 \pi}{\alpha} s \cdot u\right)^{k},
\]
we see that \(\operatorname{Sum} \geq \mathrm{F}_{3}\), where \(\mathrm{F}_{3}\) is the "third order Taylor Expansion" of Sum, namely
\[
\mathrm{F}_{3}:=\sum_{k=0}^{3} \frac{1}{k!} \sum_{s \in S^{\star}}\left((s \cdot v)^{2}+2(s \cdot v)(u \cdot v)+|u \cdot v|^{2}\right)\left(-\frac{2 \pi}{\alpha} s \cdot u\right)^{k} .
\]
By symmetry of \(S^{\star}\) with respect to \(s \mapsto-s\), the sums with an odd total power in \(s\) vanish. Moreover, we can use the following identities due to the symmetries of a regular hexagon:
\begin{itemize}
\item[-] By the 2-design property (2.16), we have:
\[
\sum_{s \in S^{\star}}(s \cdot v)^{2}=3 r_{\star}^{2}, \quad \sum_{s \in S^{\star}}(s \cdot u)^{2}=3 r_{\star}^{2}|u|^{2}, \quad \sum_{s \in S^{\star}}(s \cdot v)(s \cdot u)=3 r_{\star}^{2}(u \cdot v)
\]
\item[-] By the 4-design property stated in Remark 2.8, we have
\[
\sum_{s \in S^{\star}}(s \cdot v)^{2}(s \cdot u)^{2}=\frac{3}{4} r_{\star}^{4}|u|^{2}+\frac{3}{2} r_{\star}^{4}(u \cdot v)^{2}, \quad, \quad \sum_{s \in S^{\star}}(s \cdot v)(s \cdot u)^{3}=\frac{9}{4} r_{\star}^{4}(u \cdot v)|u|^{2}, \quad \sum_{s \in S^{\star}}(s \cdot u)^{4}=\frac{9}{4} r_{\star}^{4}|u|^{4} .
\]
\end{itemize}
In the sequel, we use
\[
\mathrm{K}:=\frac{\pi}{\alpha}
\]
Expanding the right-hand side of (C.16), and using the identities above, we get:
\[
\mathrm{F}_{3}=3 r_{\star}^{2}+\frac{3}{2} \mathrm{~K}^{2} r_{\star}^{4}|u|^{2}+(u \cdot v)^{2}\left(6+3 \mathrm{~K}^{2} r_{\star}^{4}\left(1-2 \mathrm{~K}|u|^{2}\right)+6 \mathrm{~K} r_{\star}^{2}\left(\mathrm{~K}|u|^{2}-2\right)\right) .
\]
The following term might give a negative contribution:
\[
\Gamma:=6+3 \mathrm{~K}^{2} r_{\star}^{4}\left(1-2 \mathrm{~K}|u|^{2}\right)+6 \mathrm{~K} r_{\star}^{2}\left(\mathrm{~K}|u|^{2}-2\right) .
\]

Step 2. Preliminaries Using the first and third constraints in (C.11) and our notation, we have:
\[
\mathrm{K} \geq \mathrm{K}_{0}:=\frac{\pi}{\bar{\alpha}} \approx 5.691, \quad|u| \leq \frac{\mu_{\star}}{\mathrm{K}} .
\]
Moreover, from the second condition in (C.11) we know that:
\[
(u \cdot v)^{2} \leq 3.01 r_{\star}^{2} e^{\mathrm{K}\left(|u|^{2}-r_{\star}^{2}\right)}
\]
Using the variable \(y:=|u|^{2}\), we thus have:
\[
\mathrm{F}_{3} \geq 3 r_{\star}^{2}+\frac{3}{2} \mathrm{~K}^{2} r_{\star}^{4} y+A(\mathrm{~K}, y) \min (0, \Gamma(\mathrm{~K}, y)),
\]
where
\[
y \leq y_{\text {max }}(\mathrm{K}):=\frac{\mu_{\star}^{2}}{\mathrm{~K}^{2}}, \quad A(\mathrm{~K}, y):=3.01 r_{\star}^{2} e^{\mathrm{K}\left(y-r_{\star}^{2}\right)}, \quad \Gamma(\mathrm{K}, y):=\left(6+3 \mathrm{~K}^{2} r_{\star}^{4}(1-2 \mathrm{~K} y)+6 \mathrm{~K} r_{\star}^{2}(\mathrm{~K} y-2)\right) .
\]
Observe that:
\begin{itemize}
\item[-] \(\partial_{y} \Gamma\) is always negative, because \(\mathrm{K} r_{\star}^{2} \geq \mathrm{K}_{0} r_{\star}^{2}>1\), and \(\partial_{y y}^{2} \Gamma=0\).
\item[-] \(\Gamma(\mathrm{K}, 0)=3\left(2+\mathrm{K}^{2} r_{\star}^{4}-4 \mathrm{~K} r_{\star}^{2}\right)\) is positive because \(\mathrm{K} \geq \mathrm{K}_{0} \geq \frac{(2+\sqrt{2})}{r_{\star}^{2}}\), which is the largest root.
\item[-] \(\partial_{y} A=\mathrm{K} A\) and \(\partial_{y y}^{2} A=\mathrm{K}^{2} A\)
\end{itemize}

Step 3. Concavity Consider the function
\[
\Phi(\mathrm{K}, y):=3 r_{\star}^{2}+\frac{3}{2} \mathrm{~K}^{2} r_{\star}^{4} y+A(\mathrm{~K}, y) \min (0, \Gamma(\mathrm{~K}, y))-3 r_{\star}^{2} e^{\mathrm{K} y}-0.01 y e^{\mathrm{K} y} .
\]
We want to prove that \(\Phi \geq 0\) for all admissible values of K, \(y\). Clearly, we have \(\Phi(\mathrm{K}, 0)=0\) for all K. We claim that \(\Phi\) is concave with respect to the second variable. Indeed:
\begin{itemize}
\item[-] On \(\{\Gamma \geq 0\}\), we have:
\[
\partial_{y y}^{2} \Phi=-3 r_{\star}^{2} \mathrm{~K}^{2} e^{\mathrm{K} y}-0.01\left(2 \mathrm{~K} e^{\mathrm{K} y}+\mathrm{K}^{2} y e^{\mathrm{K} y}\right) \leq 0 .
\]
\item[-] On \(\{\Gamma \leq 0\}\), we have:
\[
\partial_{y y}^{2} \Phi=\partial_{y y}^{2} A \Gamma+2 \partial_{y} A \partial_{y} \Gamma-0.01\left(2 \mathrm{~K} e^{\mathrm{K} y}+\mathrm{K}^{2} e^{\mathrm{K} y}\right)=\mathrm{K} A\left(\mathrm{~K} \Gamma+2 \partial_{y} \Gamma\right)-0.01\left(2 \mathrm{~K} e^{\mathrm{K} y}+\mathrm{K}^{2} y e^{\mathrm{K} y}\right) .
\]
\end{itemize}

Here \(\Gamma \leq 0\), and we know that \(\partial_{y} \Gamma \leq 0\), so clearly \(\partial_{y y}^{2} \Phi \leq 0\).
Since \(\Phi(\mathrm{K}, \cdot)\) is concave on \(\left[0, y_{\text {max }}(\mathrm{K})\right]\), it is enough to prove that \(\Phi\left(\mathrm{K}, y_{\text {max }}(\mathrm{K})\right) \geq 0\).
Step 4. Study at \(y=y_{\text {max }}\). Plugging \(y=y_{\text {max }}=\frac{\mu_{x}^{2}}{\mathrm{~K}^{2}}\) into the expression of \(\Phi\), we are left to show that:
\[
3 r_{\star}^{2}+\frac{3}{2} r_{\star}^{4} \mu_{\star}^{2}+3.01 r_{\star}^{2} e^{\frac{\mu_{\star}^{2}}{\mathrm{~K}}-\mathrm{K} r_{\star}^{2}} \min \left(0, \Gamma\left(\mathrm{~K}, y_{\max }\right)\right)-3 r_{\star}^{2} e^{\frac{\mu_{\star}^{2}}{\mathrm{~K}}}-0.01 \frac{\mu_{\star}^{2}}{\mathrm{~K}^{2}} e^{\frac{\mu_{\star}^{2}}{\mathrm{~K}}} \geq 0 .
\]
with \(\Gamma\left(\mathrm{K}, y_{\text {max }}\right)\) given by:
\[
\Gamma\left(\mathrm{K}, y_{\text {max }}\right)=6+3 \mathrm{~K}^{2} r_{\star}^{4}-6 \mathrm{~K} \mu_{\star}^{2} r_{\star}^{4}+6 r_{\star}^{2} \mu_{\star}^{2}-12 \mathrm{~K} r_{\star}^{2} .
\]
Observe that:
\begin{itemize}
\item[-] The quantity \(e^{\frac{\mu_{*}^{2}}{\mathrm{~K}}-\mathrm{K} r_{*}^{2}}\) is decreasing on \(\left[\mathrm{K}_{0},+\infty\right)\)
\item[-] The quantity \(3 r_{\star}^{2} e^{\frac{\mu_{\star}^{2}}{\mathrm{~K}}}+0.01 \frac{\mu_{\star}^{2}}{\mathrm{~K}^{2}} e^{\frac{\mu_{\star}^{2}}{\mathrm{~K}}}\) is decreasing on \(\left[\mathrm{K}_{0},+\infty\right)\)
\item[-] The map \(\mathrm{K} \mapsto 6+3 \mathrm{~K}^{2} r_{\star}^{4}-6 \mathrm{~K} \mu_{\star}^{2} r_{\star}^{4}+6 r_{\star}^{2} \mu_{\star}^{2}-12 \mathrm{~K} r_{\star}^{2}\) is bounded below by \(-3\left(2+2 r_{\star}^{2} \mu_{\star}^{2}+r_{\star}^{4} \mu_{\star}^{4}\right)\).
\end{itemize}
It is thus enough to check that:
\[
3 r_{\star}^{2}+\frac{3}{2} r_{\star}^{4} \mu_{\star}^{2}-3.01 r_{\star}^{2} e^{\frac{\mu_{\star}^{2}}{\mathrm{~K}_{0}}-\mathrm{K}_{0} r_{\star}^{2}} \times 3\left(2+2 r_{\star}^{2} \mu_{\star}^{2}+r_{\star}^{4} \mu_{\star}^{4}\right)-3 r_{\star}^{2} e^{\frac{\mu_{\star}^{2}}{\mathrm{~K}_{0}}}-0.01 \frac{\mu_{\star}^{2}}{\mathrm{~K}_{0}^{2}} e^{\frac{\mu_{\star}^{2}}{\mathrm{~K}_{0}}} \geq 0 .
\]
This is a purely numerical inequality which is true with our choices \(\bar{\alpha}=0.552\left(\right.\) and \(\left.\mathrm{K}_{0}=\frac{\pi}{\bar{\alpha}}\right), \mu_{\star}=2.73\). \(\square\)

\section*{C.6. Third situation: \(|u|\) is "large", and \(|u \cdot v|\) is "small".}

This last regime is the most difficult one to study. The following lemma, whose proof occupies the next few pages, deals with the first shell.

Lemma C.5. There exists a constant \(\mathrm{c}>0\) such that the following holds. Assume that \(u, \alpha, v\) are such that:
\[
|u \cdot v| \leq \sqrt{3.01} r_{\star} e^{\frac{\pi}{2 \alpha}\left(|u|^{2}-r_{\star}^{2}\right)}, \quad \frac{\pi}{\alpha}|u| \geq \mu_{\star}=2.73 .
\]
Then we have:
\[
\Psi_{\alpha, v}^{\star}(u)-\Psi_{\alpha, v}^{\star}(0) \geq \mathrm{c}|u|^{2} e^{-\frac{\pi}{\alpha} r_{\star}^{2}} .
\]
Proof. From (C.8), we know that:
\[
\Psi_{\alpha, v}^{\star}(u)-\Psi_{\alpha, v}^{\star}(0) \geq \sum_{s \in S^{\star}}|(s+u) \cdot v|^{2} e^{-\frac{\pi}{\alpha}|s+u|^{2}}-3 r_{\star}^{2} e^{-\frac{\pi}{\alpha} r_{\star}^{2}} .
\]
Studying the full sum over the six vertices is challenging, but fortunately we can show that the contribution of a single "good" vertex of \(S^{\star}\) is sufficient to beat the negative term.

\begin{figure}
\includegraphics[alt={},max width=\textwidth]{https://cdn.mathpix.com/cropped/160d7437-9055-405e-aec6-db8456b73df4-29.jpg?height=420&width=507&top_left_y=229&top_left_x=772}
\captionsetup{labelformat=empty}
\caption{Figure 3: Without loss of generality, we assume that \(\theta \in\left[0, \frac{\pi}{6}\right]\).}
\end{figure}

Choice of the good vertex. Denote the vertex of \(S^{\star}\) in the direction of \((1,0)\) by \(s_{1}\) and label the other vertices as shown on the picture below. Without loss of generality, we can assume that the angle \(\theta\) between \(s_{1}\) and the vector \(u\) is in \(\left[0, \frac{\pi}{6}\right]\), in which case we select \(s_{5}\) as our "good vertex".

Focus on the contribution of \(s_{5}\), expand the squares in the exponent, and write
\[
\left|\left(s_{5}+u\right) \cdot v\right|^{2} e^{-\frac{\pi}{\alpha}\left|s_{5}+u\right|^{2}}=\left|\left(s_{5}+u\right) \cdot v\right|^{2} e^{-\frac{2 \pi}{\alpha} s_{5} \cdot u-\frac{\pi}{\alpha}|u|^{2}} e^{-\frac{\pi}{\alpha} r_{\star}^{2}} .
\]
We want this to beat \(3 r_{\star}^{2} e^{-\frac{\pi}{\alpha} r_{\star}^{2}}\). In that regard, the vertex \(s_{5}\) has two interesting features:
\begin{itemize}
\item[-] It is "opposite" to \(u\), so the term \(-\frac{2 \pi}{\alpha} s_{5} \cdot u\) in the exponent should be "very positive" ( \(\alpha\) being "small").
\item[-] It is not aligned with \(u\), so that \(\left(s_{5}+u\right) \cdot v\) should not be too small.
Indeed, the first condition in (C.18) tells us that \(|u \cdot v|\) is "small", thus \(u\) and \(v\) are "almost orthogonal". If we chose the vertex \(s_{4}\), which is "even more opposite" to \(u\), there would be a risk to have \(\left(s_{4}+u\right) \cdot v \approx 0\).
\end{itemize}
The rest of the proof of Lemma C. 5 consists in showing that, with our conditions (C.18), we always have
\[
\left|\left(s_{5}+u\right) \cdot v\right|^{2} e^{-\frac{2 \pi}{\alpha} s_{5} \cdot u-\frac{\pi}{\alpha}|u|^{2}} \geq 3 r_{\star}^{2}+\mathrm{c}|u|^{2} .
\]

\section*{Step 0. Admissible parameters.}
\begin{itemize}
\item[-] Write \(u\) as \(u=(\rho \cos \theta, \rho \sin \theta)\). We have the following constraints:
\[
\left.\rho \leq \frac{r_{\star}}{\sqrt{3}} \text { (because } u \in \mathcal{H}\right), \quad \theta \in\left[0, \frac{\pi}{6}\right] .
\]
\item[-] We recall that \(\alpha\) is such that
\[
\alpha \leq \min \left(\bar{\alpha}, \frac{\pi \rho}{\mu_{\star}}\right) .
\]
\item[-] The vector \(v\) has norm 1 and must satisfy the condition
\[
|u \cdot v| \leq b(\alpha):=\sqrt{3.01} r_{\star} e^{\frac{\pi}{2 \alpha}\left(|u|^{2}-r_{\star}^{2}\right)} .
\]
This condition is "increasing" in \(\alpha\) in the sense that for a fixed \(u\), there are more admissible \(v\) 's when \(\alpha\) increases.
\end{itemize}
We consider the following function of \(u, \alpha, v\) :
\[
\mathrm{F}(u, \alpha, v):=\left|\left(s_{5}+u\right) \cdot v\right|^{2} e^{-\frac{2 \pi}{\alpha} s_{5} \cdot u-\frac{\pi}{\alpha}|u|^{2}} .
\]
Our goal is to prove that, for all admissible values of \(u, \alpha, v\), we have:
\[
\mathrm{F}(u, \alpha, v) \geq 3 r_{\star}^{2}+\mathrm{c}|u|^{2} .
\]

Step 1. Worst case for \(v\). We start by minimizing the prefactor \(\left|\left(s_{5}+u\right) \cdot v\right|^{2}\) over \(v\) (there is no \(v\)-dependency in the exponential term).
Claim C.6. Let \(u \in \mathbb{R}^{2}\) be a nonzero vector, let \(a \in \mathbb{R}^{2}\), and \(\kappa \in[0,1]\). Let \(z_{1}:=\frac{u}{|u|}\) and choose \(z_{2}\) such \(\left(z_{1}, z_{2}\right)\) is an orthonormal basis of \(\mathbb{R}^{2}\). Let \(a_{1}, a_{2}\) be the coordinates of a in this basis. We have:
\[
\min _{|v|=1,|u \cdot v| \leq \kappa|u|}|a \cdot v|=\max \left(0,\left|a_{2}\right| \sqrt{1-\kappa^{2}}-\left|a_{1}\right| \kappa\right) .
\]
Proof. Write \(v\) in the basis \(\left(z_{1}, z_{2}\right)\) as \(v=(\cos \varphi, \sin \varphi)\) for some \(\varphi\). We must then minimize the quantity \(|a \cdot v|=\left|a_{1} \cos \varphi+a_{2} \sin \varphi\right|\) under the constraint \(|u \cdot v| \leq \kappa|u|\), which is equivalent to \(|\cos \varphi| \leq \kappa\).

For a fixed value of \(t:=|\cos \varphi| \in[0, \kappa]\), the quantity \(\left|a_{1} \cos \varphi+a_{2} \sin \varphi\right|\) is minimal when the two summands have opposite signs (so they subtract), in which case it is equal to \(\left|\left|a_{2}\right| \sqrt{1-t^{2}}-\left|a_{1}\right| t\right|\). Therefore:
\[
\min _{|v|=1,|u \cdot v| \leq \kappa|u|}|a \cdot v|=\min _{t \in[0, \kappa]} h(t), \quad h(t):=\left|\left|a_{2}\right| \sqrt{1-t^{2}}-\left|a_{1}\right| t\right| .
\]
The function \(g:=t \mapsto\left|a_{2}\right| \sqrt{1-t^{2}}-\left|a_{1}\right| t\) is strictly decreasing on \([0,1]\), with \(g(0)=\left|a_{2}\right| \geq 0\), and \(g(\kappa)=\left|a_{2}\right| \sqrt{1-\kappa^{2}}-\left|a_{1}\right| \kappa\). There are two cases:
\begin{itemize}
\item[-] If \(g(\kappa) \geq 0\). Then \(g(t) \geq 0\) for all \(t \in[0, \kappa]\), and \(h(t)=g(t) \geq g(\kappa)\) on \([0, \kappa]\).
\item[-] If \(g(\kappa) \leq 0\). Since \(g(0) \geq 0\) and \(g\) is continuous and strictly decreasing, there exists \(t_{*} \in[0, \kappa]\) with \(g\left(t_{*}\right)=0\). Then \(h\left(t_{*}\right)=\left|g\left(t_{*}\right)\right|=0\), and thus \(\min _{t \in[0, \kappa]} h(t)=0\).
\end{itemize}
Combining both cases yields the result. \(\square\)

In particular, choosing \(a=s_{5}+u\), so that:
\[
\begin{aligned}
a_{1}=\left(s_{5}+u\right) \cdot \frac{u}{|u|}=r_{\star} \cos \left(\pi+\frac{\pi}{3}-\theta\right)+\rho=\rho-r_{\star} \cos & \left(\frac{\pi}{3}-\theta\right), \\
& \left|a_{2}\right|=r_{\star}\left|\sin \left(\pi+\frac{\pi}{3}-\theta\right)\right|=r_{\star} \sin \left(\frac{\pi}{3}-\theta\right)
\end{aligned}
\]
and letting \(\kappa=\kappa(\alpha, \rho)\), where
\[
\kappa(\alpha, \rho):=\frac{b(\alpha)}{\rho}, \text { with } b(\alpha)=\sqrt{3.01} r_{\star} e^{\frac{\pi}{2 \alpha}\left(|u|^{2}-r_{\star}^{2}\right)} \text { as in (C.21), }
\]
applying (C.23) yields:
\[
\begin{aligned}
\mathrm{M}(u, \alpha):= & \min _{|v|=1,|u \cdot v| \leq b(\alpha)}\left|\left(s_{5}+u\right) \cdot v\right| \\
& \quad=\max \left(0, r_{\star} \sin \left(\frac{\pi}{3}-\theta\right) \sqrt{1-(\kappa(\alpha, \rho))^{2}}-\left|\rho-r_{\star} \cos \left(\frac{\pi}{3}-\theta\right)\right| \kappa(\alpha, \rho)\right),
\end{aligned}
\]
and in particular we can write for all admissible \(u, \alpha, v\) :
\[
\mathrm{F}(u, \alpha, v) \geq \mathrm{G}(u, \alpha):=\mathrm{M}(u, \alpha)^{2} e^{-\frac{2 \pi}{\alpha} s_{5} \cdot u-\frac{\pi}{\alpha}|u|^{2}} .
\]

Step 2. Worst case for \(\alpha\).
Claim C.7. For all admissible \(u, \alpha\), we have:
\[
\mathrm{G}(u, \alpha) \geq \mathrm{G}\left(u, \alpha_{m}(\rho)\right), \quad \alpha_{m}(\rho):=\min \left(\bar{\alpha}, \frac{\pi \rho}{\mu_{\star}}\right) .
\]
Proof. It follows from the fact that the map \(\alpha \mapsto \mathrm{G}(u, \alpha)\) is decreasing. Indeed:
\begin{itemize}
\item[-] Write \(s_{5} \cdot u\) as \(-r_{\star} \rho \cos \left(\frac{\pi}{3}-\theta\right)\). Since \(\theta \in[0, \pi / 6]\), we have \(\cos \left(\frac{\pi}{3}-\theta\right) \geq \frac{1}{2}\), hence
\[
2 r_{\star} \rho \cos \left(\frac{\pi}{3}-\theta\right)-\rho^{2} \geq r_{\star} \rho-\rho^{2} \geq 0
\]
because \(\rho \leq \frac{1}{\sqrt{3}} r_{\star}\), thus the exponential term is decreasing in \(\alpha\).
\item[-] The quantity \(b(\alpha)\) defined in (C.21) is increasing in \(\alpha\), hence the constraint \(|u \cdot v| \leq b(\alpha)\) weakens as \(\alpha\) increases, and thus, for fixed \(u\), the quantity \(\mathrm{M}(u, \alpha)\), defined as a minimum, is decreasing in \(\alpha\).
\end{itemize}

The maximal admissible \(\alpha\) must satisfy both \(\alpha \leq \bar{\alpha}\) and \(\alpha \leq \frac{\pi \rho}{\mu_{k}}\), hence the expression (C.25) for \(\alpha_{m}\). \(\square\)

For \(u=(\rho \cos \theta, \rho \sin \theta)\), the quantity G \(\left(u, \alpha_{m}(\rho)\right)\) is given, with M \(\left(u, \alpha_{m}(\rho)\right)\) as in (C.24), by:
\[
\mathrm{G}\left(u, \alpha_{m}(\rho)\right)=\mathrm{M}\left(u, \alpha_{m}(\rho)\right)^{2} e^{\frac{2 \pi}{\alpha_{m}(\rho)}\left(2 r_{\star} \rho \cos \left(\frac{\pi}{3}-\theta\right)-\rho^{2}\right)} .
\]
In the following, we will denote by \(\kappa(\rho)\) the quantity appearing in \(\mathrm{M}\left(u, \alpha_{m}(\rho)\right)\) :
\[
\kappa(\rho):=\kappa\left(\alpha_{m}(\rho), \rho\right):=\frac{b\left(\alpha_{m}(\rho)\right)}{\rho}:=\sqrt{3.01} \frac{r_{\star}}{\rho} e^{\frac{\pi}{2 \alpha_{m}(\rho)}\left(\rho^{2}-r_{\star}^{2}\right)}, \text { with } \alpha_{m}(\rho):=\min \left(\bar{\alpha}, \frac{\pi \rho}{\mu_{\star}}\right) .
\]

Step 3. A quick study of \(\kappa\). With our choice for \(\mu_{\star}\), the following holds.
Claim C.8. The map \(\rho \mapsto \kappa(\rho)\) is increasing over \(\left[0, \frac{r_{\star}}{\sqrt{3}}\right]\), and we have:
\[
\max _{\rho \in\left[0, \frac{r_{\star}}{\sqrt{3}}\right]} \kappa(\rho)=\kappa\left(\frac{r_{\star}}{\sqrt{3}}\right)=\sqrt{3.01} \times \sqrt{3} e^{-\frac{\pi}{3 \alpha} r_{\star}^{2}} \leq 0.337<\frac{1}{2} .
\]
Proof. In view of our expression for \(\alpha_{m}(\rho)\), define the threshold \(\rho_{0}\) as:
\[
\rho_{0}:=\frac{\mu_{\star} \bar{\alpha}}{\pi},
\]
so that if \(\rho \leq \rho_{0}\), then \(\alpha_{m}(\rho)=\frac{\pi \rho}{\mu_{\star}}\) and if \(\rho \geq \rho_{0}\), then \(\alpha_{m}(\rho)=\bar{\alpha}\).
\begin{itemize}
\item[-] If \(\rho \leq \rho_{0}\), the expression for \(\kappa(\rho)\) (see (C.27)) is \(\sqrt{3.01} \frac{r_{\star}}{\rho} e^{\frac{\mu_{\star}}{2}}\left(\rho-\frac{r_{\star}^{2}}{\rho}\right)\). Positivity of its derivative is equivalent to \(\frac{\mu_{\star}}{2} \rho^{2}-\rho+\frac{\mu_{\star}}{2} r_{\star}^{2} \geq 0\), which is true because the discriminant is negative, indeed:
\[
\mu_{\star} \geq 1 \geq \frac{1}{r_{\star}} .
\]
\item[-] If \(\rho \geq \rho_{0}\), the expression for \(\kappa(\rho)\) is \(\sqrt{3.01} \frac{r_{\star}}{\rho} e^{\frac{\pi}{2 \bar{\alpha}}}\left(\rho^{2}-r_{\star}^{2}\right)\). This is increasing if \(\rho \geq \sqrt{\frac{\bar{\alpha}}{\pi}}\), but here \(\rho \geq \rho_{0}=\frac{\mu_{\star} \bar{\alpha}}{\pi}\) and we do have \(\mu_{\star} \geq \sqrt{\frac{\pi}{\bar{\alpha}}}\).
\end{itemize}
This shows that \(\rho \mapsto \kappa(\rho)\) is increasing. Finally, we simply compute
\[
\kappa\left(\frac{r_{\star}}{\sqrt{3}}\right)=\sqrt{3.01} \times \sqrt{3} e^{-\frac{\pi}{3 \alpha} r_{\star}^{2}} \leq 0.337<\frac{1}{2} .
\] \(\square\)

It will be relevant in the sequel to notice that, with our choice for \(\mu_{\star}\), we have:
\[
\rho_{0}=\frac{\mu_{\star} \bar{\alpha}}{\pi} \leq \frac{r_{\star}}{2} .
\]

\section*{Step 4. Checking the positivity of the prefactor.}

Claim C.9. The quantity \(r_{\star} \sin \left(\frac{\pi}{3}-\theta\right) \sqrt{1-(\kappa(\rho))^{2}}-\left|\rho-r_{\star} \cos \left(\frac{\pi}{3}-\theta\right)\right| \kappa(\rho)\) is always positive.
Proof. Since \(\theta \in[0, \pi / 6]\), we have \(\sin \left(\frac{\pi}{3}-\theta\right) \geq \frac{1}{2}\), as well as \(0 \leq \cos \left(\frac{\pi}{3}-\theta\right) \leq \frac{\sqrt{3}}{2}\), which implies:
\[
\left|\rho-r_{\star} \cos \left(\frac{\pi}{3}-\theta\right)\right| \leq \max \left(\rho, r_{\star} \cos \left(\frac{\pi}{3}-\theta\right)\right) \leq \max \left(\frac{r_{\star}}{\sqrt{3}}, \frac{\sqrt{3}}{2} r_{\star}\right)=\frac{\sqrt{3}}{2} r_{\star} .
\]
It is thus enough to show that \(\left(\sqrt{1-\kappa(\rho)^{2}}-\sqrt{3} \kappa(\rho)\right) \geq 0\) for all admissible \(\rho\). This is equivalent to having \(\kappa(\rho) \leq \frac{1}{2}\), which we know is true. \(\square\)

As a consequence, the prefactor \(\mathrm{M}\left(u, \alpha_{m}(\rho)\right)\) in (C.26) is always given, cf. (C.24), by
\[
\mathrm{M}\left(u, \alpha_{m}(\rho)\right)=r_{\star} \sin \left(\frac{\pi}{3}-\theta\right) \sqrt{1-(\kappa(\rho))^{2}}-\left|\rho-r_{\star} \cos \left(\frac{\pi}{3}-\theta\right)\right| \kappa(\rho) .
\]

Step 5. Re-expressing \(\mathrm{G}\left(u, \alpha_{m}(\rho)\right)\) Introduce the following additional variables:
\[
\phi:=\frac{\pi}{3}-\theta \in\left[\frac{\pi}{6}, \frac{\pi}{3}\right], \quad \delta(\rho):=\arcsin (\kappa(\rho))
\]
In view of (C.28) we can write, using the variable \(\phi\) :
\[
\mathrm{N}(\rho, \phi):=\mathrm{M}\left(u, \alpha_{m}(\rho)\right)=r_{\star} \sin (\phi) \sqrt{1-(\kappa(\rho))^{2}}-\left|\rho-r_{\star} \cos (\phi)\right| \kappa(\rho),
\]
the only ambiguity being the sign of \(\rho-r_{\star} \cos (\phi)\). There are several cases:
\begin{itemize}
\item[-] If \(\rho \leq \frac{r_{\star}}{2}\), then for all \(\phi \in\left[\frac{\pi}{6}, \frac{\pi}{3}\right]\) we have
\[
\mathrm{N}(\rho, \phi)=r_{\star} \sin (\phi) \sqrt{1-(\kappa(\rho))^{2}}-r_{\star} \cos (\phi) \kappa(\rho)+\rho \kappa(\rho)=r_{\star} \sin (\phi-\delta(\rho))+\rho \kappa(\rho) .
\]
\item[-] If \(\rho \geq \frac{r_{\star}}{2}\) and \(\frac{\pi}{6} \leq \phi \leq \arccos \left(\frac{\rho}{r_{\star}}\right)\), we have again:
\[
\mathrm{N}(\rho, \phi)=r_{\star} \sin (\phi-\delta(\rho))+\rho \kappa(\rho) .
\]
\item[-] If \(\rho \geq \frac{r_{\star}}{2}\) and \(\arccos \left(\frac{\rho}{r_{\star}}\right) \leq \phi \leq \frac{\pi}{3}\), we have instead:
\[
\mathrm{N}(\rho, \phi)=r_{\star} \sin (\phi) \sqrt{1-(\kappa(\rho))^{2}}+r_{\star} \cos (\phi) \kappa(\rho)-\rho \kappa(\rho)=r_{\star} \sin (\phi+\delta(\rho))-\rho \kappa(\rho) .
\]
\end{itemize}
We are left to study the following map over \(\left[0, \frac{r_{\star}}{\sqrt{3}}\right] \times\left[\frac{\pi}{6}, \frac{\pi}{3}\right]\), cf. (C.26)
\[
\mathrm{H}:(\rho, \phi) \mapsto \mathrm{N}(\rho, \phi)^{2} \exp \left(\frac{\pi}{\alpha_{m}(\rho)}\left(2 r_{\star} \rho \cos \phi-\rho^{2}\right)\right) .
\]

Step 5. Worst case for \(\phi\).
Claim C.10. For all admissible \(\rho\), the quantity \(\mathrm{H}(\rho, \phi)\) is minimal at \(\phi=\frac{\pi}{3}\).
Proof. The proof goes in two steps: first, we show that the minimum is always at \(\frac{\pi}{3}\) or \(\frac{\pi}{6}\), then we compare the two values directly and find that the smaller one is always at \(\frac{\pi}{3}\).
\begin{itemize}
\item[1.] The minimum is at the endpoints. It suffices to show that \(\partial_{\phi} \mathrm{H}(\rho, \cdot)\) is decreasing for fixed \(\rho\). Write:
\[
\partial_{\phi} \mathrm{H}(\rho, \phi)=\left(2 \mathrm{~N}(\rho, \phi) \partial_{\phi} \mathrm{N}(\rho, \phi)-\frac{2 \pi r_{\star} \rho}{\alpha_{m}(\rho)} \mathrm{N}(\rho, \phi)^{2} \sin \phi\right) \exp \left(\frac{\pi}{\alpha_{m}(\rho)}\left(2 r_{\star} \rho \cos \phi-\rho^{2}\right)\right),
\]
\end{itemize}
and recall that \(\mathrm{N}(\rho, \phi)\) is always positive, thus the sign of \(\partial_{\phi} \mathrm{H}(\rho, \phi)\) is the same as the sign of
\[
\mathrm{T}(\rho, \phi):=\partial_{\phi} \mathrm{N}(\rho, \phi)-\frac{\pi r_{\star} \rho}{\alpha_{m}(\rho)} \mathrm{N}(\rho, \phi) \sin \phi .
\]
We split the discussion into several cases.
\begin{itemize}
\item[-] If \(\rho \leq \frac{r_{\star}}{2}\), we know from (C.30) that
\[
\mathrm{N}(\rho, \phi)=r_{\star} \sin (\phi-\delta)+\rho \kappa(\rho), \text { and thus } \partial_{\phi} \mathrm{N}(\rho, \phi)=r_{\star} \cos (\phi-\delta),
\]
in which case we obtain the following expression for \(\mathrm{T}(\rho, \phi)\) :
\[
\mathrm{T}(\rho, \phi)=r_{\star} \cos (\phi-\delta)-\frac{\pi r_{\star} \rho}{\alpha_{m}(\rho)}\left(r_{\star} \sin (\phi-\delta)+\rho \kappa(\rho)\right) \sin \phi .
\]
Since \(0 \leq \delta \leq \frac{\pi}{6}\), this is strictly decreasing for \(\phi \in\left[\frac{\pi}{6}, \frac{\pi}{3}\right]\).
\item[-] If \(\rho \geq \frac{r_{\star}}{2}\), the expression for \(\mathrm{N}(\rho, \phi)\) changes when \(\phi\) reaches \(\arccos \left(\frac{\rho}{r_{\star}}\right)\), so we distinguish two intervals:
\begin{itemize}
\item[-] On \(\left[\frac{\pi}{6}, \arccos \left(\frac{\rho}{r_{\star}}\right)\right]\), the expression for \(\mathrm{T}(\rho, \phi)\) is as above, and still strictly decreasing in \(\phi\).
\item[-] On \(\left[\arccos \left(\frac{\rho}{r_{\star}}\right), \frac{\pi}{3}\right]\), we have instead:
\[
\mathrm{N}(\rho, \phi)=r_{\star} \sin (\phi+\delta)-\rho \kappa(\rho), \text { and thus } \partial_{\phi} \mathrm{N}(\rho, \phi)=r_{\star} \cos (\phi+\delta),
\]
which yields the following expression for \(\mathrm{T}(\rho, \phi)\)
\[
\mathrm{T}(\rho, \phi)=r_{\star} \cos (\phi+\delta)-\frac{\pi r_{\star} \rho}{\alpha_{m}(\rho)}\left(r_{\star} \sin (\phi+\delta)-\rho \kappa(\rho)\right) \sin \phi,
\]
which is again strictly decreasing in \(\phi\).
\end{itemize}
\end{itemize}
2. The minimum is at \(\frac{\pi}{3}\). We now compare the values of \(\mathrm{H}\left(\rho, \frac{\pi}{6}\right)\) and \(\mathrm{H}\left(\rho, \frac{\pi}{3}\right)\) in different regimes, and show that:
\[
\frac{\mathrm{H}\left(\rho, \frac{\pi}{6}\right)}{\mathrm{H}\left(\rho, \frac{\pi}{3}\right)}=\left(\frac{\mathrm{N}\left(\rho, \frac{\pi}{6}\right)}{\mathrm{N}\left(\rho, \frac{\pi}{3}\right)}\right)^{2} \exp \left(\frac{\pi}{\alpha_{m}(\rho)} r_{\star} \rho(\sqrt{3}-1)\right) \geq 1 .
\]
First, observe that since we assume \(\frac{\pi}{\alpha} \rho \geq \mu_{\star}\), we have:
\[
\exp \left(\frac{\pi}{\alpha_{m}(\rho)} r_{\star} \rho(\sqrt{3}-1)\right) \geq \exp \left(\mu_{\star} r_{\star}(\sqrt{3}-1)\right) \approx 8.56
\]
and we are left to prove that the ratio \(\frac{\mathrm{N}\left(\rho, \frac{\pi}{6}\right)}{\mathrm{N}\left(\rho, \frac{\pi}{3}\right)}\) cannot be too small, so that:
\[
\left(\frac{\mathrm{N}\left(\rho, \frac{\pi}{6}\right)}{\mathrm{N}\left(\rho, \frac{\pi}{3}\right)}\right)^{2} \exp \left(\mu_{\star} r_{\star}(\sqrt{3}-1)\right) \geq 1 .
\]
\begin{itemize}
\item[-] If \(0 \leq \rho \leq \frac{9 r_{\star}}{20}\). Then of course \(\rho \leq \frac{1}{2} r_{\star}\). According to the expressions for N given in (C.29), we have:
\[
\mathrm{N}\left(\rho, \frac{\pi}{6}\right)=\frac{1}{2} r_{\star} \sqrt{1-(\kappa(\rho))^{2}}-\left(\frac{\sqrt{3}}{2} r_{\star}-\rho\right) \kappa(\rho), \quad \mathrm{N}\left(\rho, \frac{\pi}{3}\right)=\frac{\sqrt{3}}{2} r_{\star} \sqrt{1-(\kappa(\rho))^{2}}-\left(\frac{1}{2} r_{\star}-\rho\right) \kappa(\rho) .
\]
For \(\bar{\kappa}=\kappa(\rho)\) fixed, a quick computation shows that the map
\[
\tilde{\rho} \mapsto \frac{\frac{1}{2} r_{\star} \sqrt{1-\bar{\kappa}^{2}}-\left(\frac{\sqrt{3}}{2} r_{\star}-\tilde{\rho}\right) \bar{\kappa}}{\frac{\sqrt{3}}{2} r_{\star} \sqrt{1-\bar{\kappa}^{2}}-\left(\frac{1}{2} r_{\star}-\tilde{\rho}\right) \bar{\kappa}}=\frac{\left(\frac{1}{2} r_{\star} \sqrt{1-\bar{\kappa}^{2}}-\frac{\sqrt{3}}{2} r_{\star} \bar{\kappa}\right)+\tilde{\rho} \bar{\kappa}}{\left(\frac{\sqrt{3}}{2} r_{\star} \sqrt{1-\bar{\kappa}^{2}}-\frac{1}{2} r_{\star} \bar{\kappa}\right)+\tilde{\rho} \bar{\kappa}}
\]
\end{itemize}
is increasing, and thus minimal at 0. We obtain:
\[
\frac{\mathrm{N}\left(\rho, \frac{\pi}{6}\right)}{\mathrm{N}\left(\rho, \frac{\pi}{3}\right)} \geq \frac{\sqrt{1-\bar{\kappa}^{2}}-\sqrt{3} \bar{\kappa}}{\sqrt{3} \sqrt{1-\bar{\kappa}^{2}}-\bar{\kappa}},
\]
and this quantity is decreasing in \(\bar{\kappa}\). Since \(\rho \mapsto \kappa(\rho)\) is increasing, we have \(\bar{\kappa} \leq \kappa\left(\frac{9 r_{\star}}{20}\right)\), and thus:
\[
\frac{\mathrm{N}\left(\rho, \frac{\pi}{6}\right)}{\mathrm{N}\left(\rho, \frac{\pi}{3}\right)} \geq \frac{\sqrt{1-\kappa\left(\frac{9 r_{\star}}{20}\right)^{2}}-\sqrt{3} \kappa\left(\frac{9 r_{\star}}{20}\right)}{\sqrt{3} \sqrt{1-\kappa\left(\frac{9 r_{\star}}{20}\right)^{2}}-\kappa\left(\frac{9 r_{\star}}{20}\right)} .
\]
To prove (C.31), it remains to check the purely numerical inequality:
\[
\left(\frac{\sqrt{1-\kappa\left(\frac{9 r_{\star}}{20}\right)^{2}}-\sqrt{3} \kappa\left(\frac{9 r_{\star}}{20}\right)}{\sqrt{3} \sqrt{1-\kappa\left(\frac{9 r_{\star}}{20}\right)^{2}}-\kappa\left(\frac{9 r_{\star}}{20}\right)}\right)^{2} \exp \left(\mu_{\star} r_{\star}(\sqrt{3}-1)\right) \geq 1 .
\]
\begin{itemize}
\item[-] If \(\frac{9 r_{\star}}{20} \leq \rho \leq \frac{1}{\sqrt{3}} r_{\star}\). Now, we write:
\[
\mathrm{N}\left(\rho, \frac{\pi}{6}\right) \geq \frac{1}{2} r_{\star} \sqrt{1-(\kappa(\rho))^{2}}-\left(\frac{\sqrt{3}}{2}-\frac{9}{20}\right) r_{\star} \kappa(\rho),
\]
and observe that even if the expression of \(\mathrm{N}\left(\rho, \frac{\pi}{3}\right)\) changes at \(\rho=\frac{1}{2} r_{\star}\), we always have:
\[
\mathrm{N}\left(\rho, \frac{\pi}{3}\right) \leq \frac{\sqrt{3}}{2} r_{\star} \sqrt{1-(\kappa(\rho))^{2}} .
\]
Dividing each term by \(\frac{1}{2} r_{\star}\) gives the lower bound:
\[
\frac{\mathrm{N}\left(\rho, \frac{\pi}{6}\right)}{\mathrm{N}\left(\rho, \frac{\pi}{3}\right)} \geq \frac{\sqrt{1-\kappa^{2}}-\left(\sqrt{3}-\frac{9}{10}\right) \kappa}{\sqrt{3} \sqrt{1-\kappa^{2}}} .
\]
This quantity is decreasing in \(\kappa\) and thus (since \(\kappa\) is increasing with \(\rho\) )
\[
\frac{\mathrm{N}\left(\rho, \frac{\pi}{6}\right)}{\mathrm{N}\left(\rho, \frac{\pi}{3}\right)} \geq \frac{\sqrt{1-\kappa\left(\frac{1}{\sqrt{3}} r_{\star}\right)^{2}}-\left(\sqrt{3}-\frac{9}{10}\right) \kappa\left(\frac{1}{\sqrt{3}} r_{\star}\right)}{\sqrt{3} \sqrt{1-\kappa\left(\frac{1}{\sqrt{3}} r_{\star}\right)^{2}}} .
\]
To prove (C.31), it remains to check the purely numerical inequality:
\[
\left(\frac{\sqrt{1-\kappa\left(\frac{1}{\sqrt{3}} r_{\star}\right)^{2}}-\left(\sqrt{3}-\frac{9}{10}\right) \kappa\left(\frac{1}{\sqrt{3}} r_{\star}\right)}{\sqrt{3} \sqrt{1-\kappa\left(\frac{1}{\sqrt{3}} r_{\star}\right)^{2}}}\right)^{2} \exp \left(\mu_{\star} r_{\star}(\sqrt{3}-1)\right) \geq 1 .
\] \(\square\)
As a consequence, for all admissible values of \(\rho\), letting
\[
\widetilde{\mathrm{N}}(\rho):=\mathrm{N}\left(\rho, \frac{\pi}{3}\right)=\frac{\sqrt{3}}{2} r_{\star} \sqrt{1-(\kappa(\rho))^{2}}-\left|\rho-\frac{1}{2} r_{\star}\right| \kappa(\rho),
\]
\end{itemize}
we obtain the following lower bound on \(\mathrm{H}(\rho, \phi)\) :
\[
\mathrm{H}(\rho, \phi) \geq \mathrm{I}(\rho):=\mathrm{H}\left(\rho, \frac{\pi}{3}\right)=\widetilde{\mathrm{N}}(\rho)^{2} \exp \left(\frac{\pi}{\alpha_{m}(\rho)}\left(r_{\star} \rho-\rho^{2}\right)\right) .
\]

Step 6. Worst case for \(\rho\).
Claim C.11. For all admissible \(\rho\), we have \(\mathrm{I}(\rho) \geq \mathrm{I}\left(\frac{r_{\star}}{\sqrt{3}}\right)\).
Proof. We consider three possibilities for \(\rho\) : between 0 and \(\rho_{0}\), between \(\rho_{0}\) and \(\frac{1}{2} r_{\star}\), between \(\frac{1}{2} r_{\star}\) and \(\frac{r_{\star}}{\sqrt{3}}\).
\begin{itemize}
\item[-] If \(0 \leq \rho \leq \rho_{0} \leq \frac{r_{\star}}{2}\), we have:
\[
\tilde{\mathrm{N}}(\rho)=\left(\frac{\sqrt{3}}{2} r_{\star} \sqrt{1-(\kappa(\rho))^{2}}-\left(\frac{1}{2} r_{\star}-\rho\right) \kappa(\rho)\right), \quad \exp \left(\frac{\pi}{\alpha_{m}(\rho)}\left(r_{\star} \rho-\rho^{2}\right)\right)=\exp \left(\mu_{\star}\left(r_{\star}-\rho\right)\right),
\]
and thus the sign of \(\mathrm{I}^{\prime}(\rho)\) is the same as the sign of \(2 \widetilde{\mathrm{~N}}^{\prime}(\rho)-\mu_{\star} \widetilde{\mathrm{N}}(\rho)\). We claim that \(\mathrm{I}^{\prime}(\rho) \leq 0\). Indeed:
\begin{itemize}
\item[-] We know by Claim C. 8 that \(\rho \mapsto \kappa(\rho)\) is increasing and thus:
\[
\rho \mapsto \sqrt{1-(\kappa(\rho))^{2}} \text { is decreasing, } \quad-\left(\frac{1}{2} r_{\star}-\rho\right) \kappa^{\prime}(\rho) \text { is negative, }
\]
in particular we see that \(\widetilde{\mathrm{N}}^{\prime}(\rho) \leq \kappa(\rho)\).
\item[-] We have \(\widetilde{\mathrm{N}} \geq \frac{\sqrt{3}}{2} r_{\star} \sqrt{1-(\kappa(\rho))^{2}}-\frac{1}{2} r_{\star} \kappa(\rho)\)
\end{itemize}
\end{itemize}
It remains to check that for all \(0 \leq \kappa \leq \kappa\left(\frac{r_{\star}}{\sqrt{3}}\right)\) we have:
\[
2 \kappa-\mu_{\star}\left(\frac{\sqrt{3}}{2} r_{\star} \sqrt{1-\kappa^{2}}-\frac{1}{2} r_{\star} \kappa\right) \leq 0
\]
which boils down to a quadratic inequality in \(\kappa\) that can be checked by hand.
\begin{itemize}
\item[-] If \(\rho_{0} \leq \rho \leq \frac{r_{\star}}{2}\), the expression of \(\widetilde{\mathrm{N}}(\rho)\) does not change but \(\exp \left(\frac{\pi}{\alpha_{m}(\rho)}\left(r_{\star} \rho-\rho^{2}\right)\right)=\exp \left(\frac{\pi}{\bar{\alpha}}\left(r_{\star} \rho-\rho^{2}\right)\right)\). Since \(\rho \leq \frac{1}{2} r_{\star}\), this exponential term is increasing. We claim that \(\widetilde{\mathrm{N}}(\rho)\) is also increasing, which will prove that \(\mathrm{I}(\rho)\) is increasing on this interval. We write:
\[
\widetilde{\mathrm{N}}^{\prime}(\rho)=\frac{\sqrt{3}}{2} r_{\star} \frac{-\kappa(\rho) \kappa^{\prime}(\rho)}{\sqrt{1-(\kappa(\rho))^{2}}}+\kappa-\left(\frac{1}{2} r_{\star}-\rho\right) \kappa^{\prime}(\rho)=\kappa(\rho)-\kappa^{\prime}(\rho)\left(\frac{1}{2} r_{\star}-\rho+\frac{\sqrt{3} r_{\star} \kappa(\rho)}{2 \sqrt{1-(\kappa(\rho))^{2}}}\right) .
\]
Since \(\rho \geq \rho_{0}\), we have \(\alpha_{m}(\rho)=\bar{\alpha}\) and \(\kappa(\rho)\) is given, see (C.27), by:
\[
\kappa(\rho)=\left(\sqrt{3.01} r_{\star} e^{-\frac{\pi}{2 \bar{\alpha}} r_{\star}^{2}}\right) \times \frac{1}{\rho} e^{\frac{\pi}{2 \bar{\alpha}} \rho^{2}}, \quad \kappa^{\prime}(\rho)=\frac{1}{\rho}\left(\frac{\pi}{\bar{\alpha}} \rho^{2}-1\right) \kappa(\rho) .
\]
After factoring out \(\kappa(\rho)\), which is positive, we are left to show that:
\[
1-\frac{1}{\rho}\left(\frac{\pi}{\bar{\alpha}} \rho^{2}-1\right)\left(\frac{1}{2} r_{\star}-\rho+\frac{\sqrt{3} r_{\star} \kappa(\rho)}{2 \sqrt{1-(\kappa(\rho))^{2}}}\right) \geq 0
\]
We now use some simple bounds: \(\frac{1}{\rho} \leq \frac{1}{\rho_{0}}, \frac{\pi}{\bar{\alpha}} \rho^{2} \leq \frac{\pi}{\bar{\alpha}}\left(\frac{r_{\star}}{2}\right)^{2}, \frac{1}{2} r_{\star}-\rho \leq \frac{1}{2} r_{\star}-\rho_{0}, \frac{\kappa(\rho)}{\sqrt{1-(\kappa(\rho))^{2}}} \leq \frac{\kappa\left(\frac{r_{\star}}{2}\right)}{\sqrt{1-\left(\kappa\left(\frac{r_{\star}}{2}\right)\right)^{2}}}\) (because \(\kappa\) is increasing), and we obtain the purely numerical inequality:
\[
1-\frac{1}{\rho_{0}}\left(\frac{\pi}{\bar{\alpha}}\left(\frac{r_{\star}}{2}\right)^{2}-1\right)\left(\frac{1}{2} r_{\star}-\rho_{0}+\frac{\sqrt{3} r_{\star}}{2} \frac{\kappa\left(\frac{r_{\star}}{2}\right)}{\sqrt{1-\left(\kappa\left(\frac{r_{\star}}{2}\right)\right)^{2}}}\right) \geq 0
\]
which is true.
\end{itemize}
\begin{itemize}
\item[-] If \(\frac{r_{\star}}{2} \leq \rho \leq \frac{r_{\star}}{\sqrt{3}}\), we have:
\[
\widetilde{\mathrm{N}}(\rho)=\left(\frac{\sqrt{3}}{2} r_{\star} \sqrt{1-(\kappa(\rho))^{2}}-\left(\rho-\frac{1}{2} r_{\star}\right) \kappa(\rho)\right), \quad \exp \left(\frac{\pi}{\alpha_{m}(\rho)}\left(r_{\star} \rho-\rho^{2}\right)\right)=\exp \left(\frac{\pi}{\bar{\alpha}}\left(r_{\star} \rho-\rho^{2}\right)\right) .
\]
Since \(\rho \geq \frac{r_{\star}}{2}\), we have \(\left(r_{\star} \rho-\rho^{2}\right)^{\prime} \leq 0\), so the exponential term is decreasing. On the other hand \(\widetilde{\mathrm{N}}\) is also decreasing, because \(\kappa\) increases.
\end{itemize}
From this study, we get that I is decreasing on \(\left[0, \rho_{0}\right]\), then increasing on \(\left[\rho_{0}, \frac{1}{2} r_{\star}\right]\), and then decreasing again on \(\left[\frac{1}{2} r_{\star}, \frac{r_{\star}}{\sqrt{3}}\right]\). Numerically, one finds
\[
\mathrm{I}\left(\rho_{0}\right)>\mathrm{I}\left(\frac{r_{\star}}{\sqrt{3}}\right) \approx 3.581 \text { versus } 3 r_{\star}^{2} \approx 3.464 .
\] \(\square\)

\section*{Step 7. Conclusion.}

Returning to (C.22), we have found that for all admissible \(u, \alpha, v\), we have:
\[
\left|\left(s_{5}+u\right) \cdot v\right|^{2} e^{-\frac{2 \pi}{\alpha} s_{5} \cdot u-\frac{\pi}{\alpha}|u|^{2}} \geq 3 r_{\star}^{2}+0.1
\]
In view of (C.19), (C.20), we can then guarantee that:
\[
\Psi_{\alpha, v}^{\star}(u)-\Psi_{\alpha, v}^{\star}(0) \geq 0.1 e^{-\frac{\pi}{\alpha} r_{\star}^{2}} .
\]
Since \(u \in \mathcal{H}\) is bounded, we may write \(|u|^{2} \leq \frac{1}{c} 0.1\) for c small enough, and we obtain (C.8). \(\square\)

\section*{C.7. Higher shells}

We conclude this section with a quick study of higher shells. We claim that if \(S\) is shell of radius \(r \geq r_{\star \star}:=r_{\star} \sqrt{3}\) (the second smallest non-zero distance between lattice points), we have:
\[
\sum_{s \in S}|(s+u) \cdot v|^{2} e^{-\frac{\pi}{\alpha}|s+u|^{2}}-3 r^{2} e^{-\frac{\pi}{\alpha} r^{2}} \geq 0 .
\]
We also split the discussion into two cases, which are easier to treat than their "first shell" counterparts.
Lemma C. \(12\left(\frac{\pi}{\alpha}|u|\right.\) small). Assume that \(u, \alpha\) are such that:
\[
\alpha \leq \bar{\alpha}, \quad \frac{\pi}{\alpha}|u| \leq \hat{\mu}:=1.5 .
\]
Then (C.32) holds.
Proof. We follow the same strategy of proof as for Lemma C.4: perform a Taylor expansion to third order and use the symmetries of the hexagon. Replacing \(r_{\star}\) by \(r\) in (C.14), (C.15), (C.17), we obtain that (C.32) holds if:
\[
3 r^{2}+\frac{3}{2} \mathrm{~K}^{2} r^{4}|u|^{2}+|u \cdot v|^{2}\left(6+3 \mathrm{~K}^{2} r^{4}\left(1-2 \mathrm{~K}|u|^{2}\right)+6 \mathrm{~K} r^{2}\left(\mathrm{~K}|u|^{2}-2\right)\right) \geq 3 r^{2} e^{\mathrm{K}|u|^{2}} .
\]
We still have the constraints \(\mathrm{K} \geq \mathrm{K}_{0}:=\frac{\pi}{\bar{\alpha}}\), and \(\mu:=\mathrm{K}|u| \leq \hat{\mu}\). The good news is that the quantity within the parenthesis is now non-negative: write it as
\[
6+3 \mathrm{~K}^{2} r^{4}-6 \mathrm{~K} r^{4} \mu^{2}+6 \mu^{2} r^{2}-12 \mathrm{~K} r^{2} \geq 6+3 \mathrm{~K}^{2} r^{4}-6 \mathrm{~K} r^{4} \hat{\mu}^{2}+6 \hat{\mu}^{2} r^{2}-12 \mathrm{~K} r^{2}
\]
the critical point of this convex quantity \(\mathrm{K}=\hat{\mu}^{2}+\frac{2}{r^{2}} \leq \mathrm{K}_{0}\), so the minimal value is at \(\mathrm{K}_{0}\), furthermore:
\[
\frac{\mathrm{d}}{\mathrm{~d} r}\left(6+3 \mathrm{~K}_{0}^{2} r^{4}-6 \mathrm{~K}_{0} r^{4} \hat{\mu}^{2}+6 \hat{\mu}^{2} r^{2}-12 \mathrm{~K}_{0} r^{2}\right) \geq 0 \Longleftrightarrow r^{2} \geq \frac{2 \mathrm{~K}_{0}-\hat{\mu}^{2}}{\mathrm{~K}_{0}^{2}-2 \mathrm{~K}_{0} \hat{\mu}^{2}},
\]
which is true for \(r \geq r_{\star \star}:=\sqrt{3} r_{\star}\), and we can finally check a purely numerical inequality:
\[
6+3 \mathrm{~K}_{0}^{2} r^{4}-6 \mathrm{~K}_{0} r^{4} \hat{\mu}^{2}+6 \hat{\mu}^{2} r^{2}-12 \mathrm{~K}_{0} r^{2} \geq 6+3 \mathrm{~K}_{0}^{2} r_{\star \star}^{4}-6 \mathrm{~K}_{0} r_{\star \star}^{4} \hat{\mu}^{2}+6 \hat{\mu}^{2} r_{\star \star}^{2}-12 \mathrm{~K}_{0} r_{\star \star}^{2} \geq 0 .
\]

We are thus left to prove that, for all admissible K, u,
\[
1+\frac{1}{2} \mathrm{~K}^{2} r^{2}|u|^{2} \geq e^{\mathrm{K}|u|^{2}}, \text { i.e. } 1+\frac{1}{2} \mu^{2} r^{2} \geq e^{\frac{\mu^{2}}{\mathrm{~K}}}
\]
which again boils down to an explicit computation: the worst case for K is at \(\mathrm{K}=\mathrm{K}_{0}\), and the quantity \(1+\frac{1}{2} \mu^{2} r^{2}-e^{\frac{\mu^{2}}{\mathrm{~K}_{0}}}\) is concave in \(\mu^{2}\), vanishes at \(\mu^{2}=0\), so it remains to check that:
\[
1+\frac{1}{2} \hat{\mu}^{2} r^{2}-e^{\frac{\hat{\mu}^{2}}{\mathrm{~K}_{0}}} \geq 0
\]
which is true with our choices \(\bar{\alpha}=0.552\left(\right.\) and \(\left.\mathrm{K}_{0}=\frac{\pi}{\bar{\alpha}}\right), \hat{\mu}=1.5\). \(\square\)

Lemma C. \(13\left(\frac{\pi}{\alpha}|u|\right.\) large \()\). Assume that \(u, \alpha\) are such that:
\[
\frac{\pi}{\alpha}|u| \geq \hat{\mu}:=1.5
\]
Then (C.32) holds.
Proof. We follow a similar strategy as for the proof of Lemma C.5. Returning to the situation shown in Figure 3, we now focus on the contributions of \(s_{5}\) and \(s_{4}\) together. The first key observation is that, taking \(\theta \in\left[0, \frac{\pi}{6}\right]\) as in Figure 3, we have both \(\pi-\theta\) and \(\pi+\frac{\pi}{3}-\theta\) in \(\left[\pi-\frac{\pi}{3}, \pi+\frac{\pi}{3}\right]\), hence:
\[
s_{4} \cdot u \leq-\frac{1}{2} r|u|, \quad s_{5} \cdot u \leq-\frac{1}{2} r|u| .
\]
The contributions from \(s_{4}\) and \(s_{5}\) are thus bounded below by:
\[
\left|\left(s_{5}+u\right) \cdot v\right|^{2} e^{-\frac{\pi}{\alpha}\left|s_{5}+u\right|^{2}}+\left|\left(s_{4}+u\right) \cdot v\right|^{2} e^{-\frac{\pi}{\alpha}\left|s_{4}+u\right|^{2}} \geq\left(\left|\left(s_{5}+u\right) \cdot v\right|^{2}+\left|\left(s_{4}+u\right) \cdot v\right|^{2}\right) e^{-\frac{\pi}{\alpha} r^{2}-\frac{\pi}{\alpha}|u|^{2}+\frac{\pi}{\alpha} r|u|},
\]
and to get (C.32) it suffices to prove:
\[
\left(\left|\left(s_{5}+u\right) \cdot v\right|^{2}+\left|\left(s_{4}+u\right) \cdot v\right|^{2}\right) e^{\frac{\pi}{\alpha}\left(r|u|-|u|^{2}\right)} \geq 3 r^{2} .
\]

Claim C.14. We have
\[
\left|\left(s_{5}+u\right) \cdot v\right|^{2}+\left|\left(s_{4}+u\right) \cdot v\right|^{2} \geq r^{2}\left(\frac{1}{2}-\frac{3|u|^{2}}{r^{2}}\right)
\]
Proof. Write \(v=(\cos \phi, \sin \phi)\). Expanding the squares, using that \(\left(s_{5}+s_{4}\right) \cdot v=\sqrt{3} r \cos \left(\pi+\frac{\pi}{6}-\phi\right)\) (see Figure 3), and that \((u \cdot v) \geq-|u|\), we get:
\[
\begin{aligned}
& \left|\left(s_{5}+u\right) \cdot v\right|^{2}+\left|\left(s_{4}+u\right) \cdot v\right|^{2}=r^{2}\left(\cos ^{2}(\pi-\phi)+\cos ^{2}\left(\pi+\frac{\pi}{3}-\phi\right)\right)+2\left(\left(s_{5}+s_{4}\right) \cdot v\right)(u \cdot v)+2|u \cdot v|^{2} \\
\geq & r^{2}\left(\cos ^{2}(\phi)+\cos ^{2}\left(\phi-\frac{\pi}{3}\right)\right)-2 \sqrt{3}|u| r\left|\cos \left(\phi-\frac{\pi}{6}\right)\right|=r^{2}\left(\frac{1}{2}+\cos ^{2}\left(\phi-\frac{\pi}{6}\right)\right)-2 \sqrt{3}|u| r\left|\cos \left(\phi-\frac{\pi}{6}\right)\right| .
\end{aligned}
\]
The minimum of \(c \mapsto r^{2}\left(\frac{1}{2}+c^{2}\right)-2 \sqrt{3}|u| r c\) for \(c \in[0,1]\) is \(\frac{r^{2}}{2}-3|u|^{2}\). \(\square\)

In order to get (C.33), it remains to show that:
\[
\left(\frac{1}{2}-\frac{3|u|^{2}}{r^{2}}\right) e^{\frac{\pi}{\alpha}\left(r|u|-|u|^{2}\right)} \geq 3 .
\]
The worst possibility for \(r\) is the smallest one, namely \(r=r_{\star \star}:=\sqrt{3} r_{\star}\). Let
\[
\mathrm{F}(\alpha, \rho):=\left(\frac{1}{2}-\frac{\rho^{2}}{r_{\star}^{2}}\right) e^{\frac{\pi}{\alpha}\left(\sqrt{3} r_{\star} \rho-\rho^{2}\right)} .
\]

