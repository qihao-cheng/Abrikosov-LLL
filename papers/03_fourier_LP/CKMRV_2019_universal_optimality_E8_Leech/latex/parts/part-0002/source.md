For our purposes, the significance of Lemma 2.1 is that we can restrict our attention to radial derivatives when dealing with radial Schwartz functions. Let \(D\) denote the radial derivative, defined by \(D f(x)=f_{0}^{\prime}(|x|)\), and define the radial seminorms by
\[
\|f\|_{k, \ell}^{\mathrm{rad}}=\sup _{x \in \mathbb{R}^{d}}|x|^{k}\left|D^{\ell} f(x)\right|
\]
for \(k, \ell \in \mathbb{Z}_{\geq 0}\). (Note that \(\mathcal{S}_{\text {rad }}\left(\mathbb{R}^{d}\right)\) is not closed under \(D\), because the derivative of an even function is odd, but \(D^{\ell} f(x)\) is nevertheless well defined.) Then Lemma 2.1 tells us that a smooth, radial function \(f\) is a Schwartz function if and only if \(\|f\|_{k, \ell}^{\text {rad }}<\infty\) for all \(k\) and \(\ell\), and these seminorms characterize the topology of \(\mathcal{S}_{\text {rad }}\left(\mathbb{R}^{d}\right)\).

We will also need the first part of the following lemma, which we prove using the techniques from [40, Section 6]. See also Lemma 2 and Remark 4 in [29] for a more general density result.

Lemma 2.2. The complex Gaussians \(x \mapsto e^{\pi i \tau|x|^{2}}\) with \(\tau \in \mathbb{H}\) span a dense subspace of \(\mathcal{S}_{\text {rad }}\left(\mathbb{R}^{d}\right)\). In fact, for any \(y>0\), the same is true if we use only complex Gaussians with \(\operatorname{Im}(\tau)=y\).

Proof. Compactly supported functions are dense in \(\mathcal{S}_{\text {rad }}\left(\mathbb{R}^{d}\right)\), as is easily shown by multiplying by a suitable bump function. Thus it will suffice to show that compactly supported, smooth, radial functions can be approximated arbitrarily well by linear combinations of complex Gaussians with \(\operatorname{Im}(\tau)=y\).

Removing a factor of \(e^{\pi y|x|^{2}}\) shows that every compactly supported, smooth, radial \(f\) on \(\mathbb{R}^{d}\) can be written as
\[
f(x)=g\left(|x|^{2}\right) e^{-\pi y|x|^{2}},
\]
where \(g\) is a smooth, compactly supported function on \(\mathbb{R}\). Let \(\widehat{g}\) be its one-dimensional Fourier transform
\[
\widehat{g}(t)=\int_{\mathbb{R}} g(x) e^{-2 \pi i t x} d x .
\]
Then
\[
g\left(|x|^{2}\right)=\int_{\mathbb{R}} \widehat{g}(t) e^{2 \pi i t|x|^{2}} d t=\lim _{T \rightarrow \infty} \int_{-T}^{T} \widehat{g}(t) e^{2 \pi i t|x|^{2}} d t
\]
by Fourier inversion, and hence
\[
f(x)=\lim _{T \rightarrow \infty} \int_{-T}^{T} \widehat{g}(t) e^{\pi i(2 t+i y)|x|^{2}} d t
\]
The functions
\[
x \mapsto \int_{-T}^{T} \widehat{g}(t) e^{\pi i(2 t+i y)|x|^{2}} d t
\]
are Schwartz functions that converge to \(f\) in \(\mathcal{S}_{\text {rad }}\left(\mathbb{R}^{d}\right)\) as \(T \rightarrow \infty\), because \(\widehat{g}\) is rapidly decreasing and we can therefore control the radial Schwartz seminorms of the error term
\[
x \mapsto \int_{\mathbb{R} \backslash[-T, T]} \widehat{g}(t) e^{\pi i(2 t+i y)|x|^{2}} d t .
\]
Furthermore, for each \(T\), equally spaced Riemann sums for (2.24) converge to this function in \(\mathcal{S}_{\text {rad }}\left(\mathbb{R}^{d}\right)\), by the usual error estimate in terms of the derivative. These Riemann sums are linear combinations of complex Gaussians with \(\tau=\) \(2 t+i y\) for different values of \(t\) in \(\mathbb{R}\), as desired. \(\square\)

\section*{3. Functional equations and the group algebra \(\mathbb{C}\left[\mathbf{P S L}_{2}(\mathbb{Z})\right]\)}
3.1. From interpolation to functional equations and back. As mentioned in (1.6) and (1.7), we consider the generating functions
\[
F(\tau, x)=\sum_{n \geq n_{0}} a_{n}(x) e^{2 \pi i n \tau}+2 \pi i \tau \sum_{n \geq n_{0}} \sqrt{2 n} b_{n}(x) e^{2 \pi i n \tau}
\]
and
\[
\widetilde{F}(\tau, x)=\sum_{n \geq n_{0}} \widetilde{a}_{n}(x) e^{2 \pi i n \tau}+2 \pi i \tau \sum_{n \geq n_{0}} \sqrt{2 n} \widetilde{b}_{n}(x) e^{2 \pi i n \tau}
\]
for the interpolation basis, where \(x \in \mathbb{R}^{d}\) and \(\tau\) is in the upper half-plane \(\mathbb{H}=\{z \in \mathbb{C}: \operatorname{Im}(z)>0\}\). In equations (1.8)-(1.10), we derived functional equations for \(F\) and \(\widetilde{F}\) from the existence of an interpolation basis. We now show that the converse holds as well: the existence of a well-behaved solution to the functional equations (1.8)-(1.10) implies an interpolation theorem, regardless of the dimension.

Theorem 3.1. Suppose there exist smooth functions \(F, \widetilde{F}: \mathbb{H} \times \mathbb{R}^{d} \rightarrow \mathbb{C}\) such that
\begin{itemize}
\item[(1)] \(F(\tau, x)\) and \(\widetilde{F}(\tau, x)\) are holomorphic in \(\tau\),
\item[(2)] \(F(\tau, x)\) and \(\widetilde{F}(\tau, x)\) are radial in \(x\),
\item[(3)] for all nonnegative integers \(k\) and \(\ell\), the radial derivative \(D_{x}\) with respect to \(x\) satisfies the uniform bounds
\[
|x|^{k}\left|D_{x}^{\ell} F(\tau, x)\right|<\alpha_{k, \ell} \operatorname{Im}(\tau)^{-\beta_{k, \ell}}+\gamma_{k, \ell}|\tau|^{\delta_{k, \ell}}
\]
\end{itemize}
\begin{itemize}
\item[] and
\[
|x|^{k}\left|D_{x}^{\ell} \widetilde{F}(\tau, x)\right|<\alpha_{k, \ell} \operatorname{Im}(\tau)^{-\beta_{k, \ell}}+\gamma_{k, \ell}|\tau|^{\delta_{k, \ell}}
\]
for some nonnegative constants \(\alpha_{k, \ell}, \beta_{k, \ell}, \gamma_{k, \ell}\), and \(\delta_{k, \ell}\),
\item[(4)] in the special case \((k, \ell)=(0,0)\),
\[
\max (|F(\tau, x)|,|\widetilde{F}(\tau, x)|) \leq \alpha_{0,0} \operatorname{Im}(\tau)^{-\beta_{0,0}}
\]
for \(-1 \leq \operatorname{Re}(\tau) \leq 1\) and \(x \in \mathbb{R}^{d}\), with \(\beta_{0,0}>0\), and
\item[(5)] \(F\) and \(\widetilde{F}\) satisfy the functional equations (1.8)-(1.10), i.e.,
\[
\begin{aligned}
F(\tau+2, x)-2 F(\tau+1, x)+F(\tau, x) & =0, \\
\widetilde{F}(\tau+2, x)-2 \widetilde{F}(\tau+1, x)+\widetilde{F}(\tau, x) & =0, \text { and } \\
F(\tau, x)+(i / \tau)^{d / 2} \widetilde{F}(-1 / \tau, x) & =e^{\pi i \tau|x|^{2}} .
\end{aligned}
\]
\end{itemize}
Then \(F\) and \(\widetilde{F}\) have expansions of the form (3.1) and (3.2) with \(n_{0}=1\), for some radial Schwartz functions \(a_{n}, b_{n}, \widetilde{a}_{n}, \widetilde{b}_{n}\). Moreover, for every radial Schwartz function \(f: \mathbb{R}^{d} \rightarrow \mathbb{R}\), the interpolation formula
\[
\begin{aligned}
f(x)= & \sum_{n=1}^{\infty} f(\sqrt{2 n}) a_{n}(x)+\sum_{n=1}^{\infty} f^{\prime}(\sqrt{2 n}) b_{n}(x) \\
& +\sum_{n=1}^{\infty} \widehat{f}(\sqrt{2 n}) \widetilde{a}_{n}(x)+\sum_{n=1}^{\infty} \widehat{f}^{\prime}(\sqrt{2 n}) \widetilde{b}_{n}(x),
\end{aligned}
\]
holds, and the right side converges absolutely. Finally, for fixed \(k\) and \(\ell\), the radial seminorms
\[
\begin{array}{ll}
\sup _{x \in \mathbb{R}^{d}}|x|^{k}\left|a_{n}^{(\ell)}(x)\right|, & \sup _{x \in \mathbb{R}^{d}}|x|^{k}\left|b_{n}^{(\ell)}(x)\right|, \\
\sup _{x \in \mathbb{R}^{d}}|x|^{k}\left|\widetilde{a}_{n}^{(\ell)}(x)\right|, & \sup _{x \in \mathbb{R}^{d}}|x|^{k}\left|\widetilde{b}_{n}^{(\ell)}(x)\right|
\end{array}
\]
all grow at most polynomially in \(n\).
Furthermore, \(a_{1}=\widetilde{a}_{1}=b_{1}=\widetilde{b}_{1}=0\) if and only if \(F(\tau, x)\) and \(\widetilde{F}(\tau, x)\) are \(o\left(e^{-2 \pi \operatorname{Im}(\tau)}\right)\) as \(\operatorname{Im}(\tau) \rightarrow \infty\) in the strip \(-1 \leq \operatorname{Re}(\tau) \leq 1\) with \(x\) fixed.

This last statement concerns starting the interpolation formula at \(n_{0}=2\), which Theorem 1.7 asserts is the case for \(d=24\). The separate condition (4) is important for ruling out a contribution from \(n=0\) in the interpolation formula; the restriction to the strip \(-1 \leq \operatorname{Re}(\tau) \leq 1\) is because generic solutions to the recurrences in part (5) grow linearly in \(\operatorname{Re}(\tau)\) (see (3.5)).

Proof. We begin by obtaining the expansion of \(F\). The difference
\[
F(\tau+1, x)-F(\tau, x)
\]
is holomorphic in \(\tau\) and invariant under \(\tau \mapsto \tau+1\), by the functional equation
\[
F(\tau+2, x)-2 F(\tau+1, x)+F(\tau, x)=0 .
\]
Thus, for each \(x\) there is a holomorphic function \(g_{x}\) on the punctured disk \(\{z \in \mathbb{C}: 0<|z|<1\}\) such that
\[
F(\tau+1, x)-F(\tau, x)=g_{x}\left(e^{2 \pi i \tau}\right),
\]
because \(\tau \mapsto e^{2 \pi i \tau}\) is a covering map from \(\mathbb{H}\) to the punctured disk. Furthermore, it follows from part (4) of the hypotheses that
\[
\lim _{z \rightarrow 0} g_{x}(z)=0
\]
and thus \(g_{x}\) extends to a holomorphic function that vanishes at 0. By taking the Taylor series of \(g_{x}\) about 0, we obtain coefficients \(b_{n}(x)\) for \(n \geq 1\) such that
\[
F(\tau+1, x)-F(\tau, x)=2 \pi i \sum_{n \geq 1} \sqrt{2 n} b_{n}(x) e^{2 \pi i n \tau} .
\]
To obtain \(a_{n}(x)\), we remove the \(b_{n}(x)\) terms and instead look at
\[
F(\tau, x)-\tau(F(\tau+1, x)-F(\tau, x)),
\]
which is again holomorphic in \(\tau\) and invariant under \(\tau \mapsto \tau+1\). The parenthetical expression decays exponentially as \(\operatorname{Im}(\tau) \rightarrow \infty\) by (3.3), so the bound in part (4) again yields coefficients \(a_{n}(x)\) for \(n \geq 1\) such that
\[
F(\tau, x)-\tau(F(\tau+1, x)-F(\tau, x))=\sum_{n \geq 1} a_{n}(x) e^{2 \pi i n \tau} .
\]
Thus,
\[
F(\tau, x)=\sum_{n \geq 1} a_{n}(x) e^{2 \pi i n \tau}+2 \pi i \tau \sum_{n \geq 1} \sqrt{2 n} b_{n}(x) e^{2 \pi i n \tau} .
\]
Because of the symmetry of the hypotheses, the case of \(\widetilde{F}\) works exactly the same way, with coefficients \(\widetilde{a}_{n}(x)\) and \(\widetilde{b}_{n}(x)\). The assertion at the end of the theorem statement about when \(a_{1}=\widetilde{a}_{1}=b_{1}=\widetilde{b}_{1}=0\) is then an immediate consequence of formula (3.5) and its counterpart for \(\widetilde{F}\).

To check that the coefficients are radial Schwartz functions, we note that for any \(y>0\),
\[
a_{n}(x)=\int_{-1+i y}^{i y}(F(\tau, x)-\tau(F(\tau+1, x)-F(\tau, x))) e^{-2 \pi i n \tau} d \tau
\]
and
\[
b_{n}(x)=\frac{1}{2 \pi i \sqrt{2 n}} \int_{-1+i y}^{i y}(F(\tau+1, x)-F(\tau, x)) e^{-2 \pi i n \tau} d \tau
\]
by orthogonality using (3.4) and (3.3). We can take radial derivatives in \(x\) under the integral sign, because all the derivatives are continuous. If we do so and apply part (3) of the hypotheses, we find that the radial seminorms
\[
\sup _{x \in \mathbb{R}^{d}}|x|^{k}\left|a_{n}^{(\ell)}(x)\right| \quad \text { and } \quad \sup _{x \in \mathbb{R}^{d}}|x|^{k}\left|b_{n}^{(\ell)}(x)\right|
\]
are all finite, for any \(k, \ell\), and \(n\). Thus, \(a_{n}\) and \(b_{n}\) are Schwartz functions (see Lemma 2.1). Furthermore, if we take \(y=1 / n\) and integrate over the straight line from -1+iy to \(i y\), we find that these radial seminorms of \(a_{n}\) and \(b_{n}\) grow at most polynomially in \(n\) for each \(k\) and \(\ell\). By symmetry, the same holds for \(\widetilde{a}_{n}\) and \(\widetilde{b}_{n}\) as well.

These estimates imply that the sum
\[
\begin{aligned}
& \sum_{n=1}^{\infty} f(\sqrt{2 n}) a_{n}(x)+\sum_{n=1}^{\infty} f^{\prime}(\sqrt{2 n}) b_{n}(x) \\
& +\sum_{n=1}^{\infty} \widehat{f}(\sqrt{2 n}) \widetilde{a}_{n}(x)+\sum_{n=1}^{\infty} \widehat{f}^{\prime}(\sqrt{2 n}) \widetilde{b}_{n}(x),
\end{aligned}
\]
converges absolutely whenever \(f\) is a radial Schwartz function, and that this formula defines a continuous linear functional on \(\mathcal{S}_{\text {rad }}\left(\mathbb{R}^{d}\right)\).

All that remains is to prove the interpolation formula. Fix \(x_{0} \in \mathbb{R}^{d}\), and define the functional \(\Lambda\) on \(\mathcal{S}_{\text {rad }}\left(\mathbb{R}^{d}\right)\) by
\[
\begin{aligned}
\Lambda(f)= & \sum_{n=1}^{\infty} f(\sqrt{2 n}) a_{n}\left(x_{0}\right)+\sum_{n=1}^{\infty} f^{\prime}(\sqrt{2 n}) b_{n}\left(x_{0}\right) \\
& +\sum_{n=1}^{\infty} \widehat{f}(\sqrt{2 n}) \widetilde{a}_{n}\left(x_{0}\right)+\sum_{n=1}^{\infty} \widehat{f}^{\prime}(\sqrt{2 n}) \widetilde{b}_{n}\left(x_{0}\right) \\
& -f\left(x_{0}\right),
\end{aligned}
\]
so that the interpolation formula for \(x_{0}\) is equivalent to \(\Lambda=0\). Because \(\Lambda\) is continuous, it suffices to prove that \(\Lambda(f)\) vanishes when \(f\) is a complex Gaussian, i.e., \(f(x)=e^{\pi i \tau|x|^{2}}\) with \(\tau \in \mathbb{H}\), by Lemma 2.2. This condition amounts to the function equation
\[
F\left(\tau, x_{0}\right)+(i / \tau)^{d / 2} \widetilde{F}\left(-1 / \tau, x_{0}\right)=e^{\pi i \tau\left|x_{0}\right|^{2}},
\]
because \(\widehat{f}(x)=(i / \tau)^{d / 2} e^{\pi i(-1 / \tau)|x|^{2}}\). Thus, the interpolation formula holds for all radial Schwartz functions, as desired. \(\square\)

Theorem 3.1 reduces Theorem 1.7 to constructing \(F\) and \(\widetilde{F}\), but the only hint it gives for how to do so is the functional equations they must satisfy. The rest of Sections 3 and 4 consists of a detailed study of these functional equations, in terms of the right action of \(\operatorname{PSL}_{2}(\mathbb{Z})\) via the slash operator \(\left.\right|_{d / 2} ^{\tau}\) in
the \(\tau\) variable (assuming \(d / 2\) is an even integer). Using the standard generators \(S\) and \(T\) from (2.3), the equation
\[
F(\tau, x)+(i / \tau)^{d / 2} \widetilde{F}(-1 / \tau, x)=e^{\pi i \tau|x|^{2}}
\]
expresses \(F\) in terms of \(\left.\widetilde{F}\right|_{d / 2} ^{\tau} S\) and vice versa (because \(S^{2}=I\) ). It therefore suffices to construct \(F\), from which we can obtain \(\widetilde{F}\). The remaining functional equations are best stated in terms of the linear extension of the slash operator action (2.1) of \(\mathrm{PSL}_{2}(\mathbb{Z})\) to the group algebra
\[
R=\mathbb{C}\left[\operatorname{PSL}_{2}(\mathbb{Z})\right]
\]
of finite formal linear combinations of elements of \(\mathrm{PSL}_{2}(\mathbb{Z})\). The equation
\[
F(\tau+2, x)-2 F(\tau+1, x)+F(\tau, x)=0
\]
says \(F\) is annihilated by the element \((T-I)^{2}=T^{2}-2 T+I\) of \(R\), while
\[
\widetilde{F}(\tau+2, x)-2 \widetilde{F}(\tau+1, x)+\widetilde{F}(\tau, x)=0
\]
specifies the action of \(S(T-I)^{2}\) on \(F\) (see (4.5) below). Thus, the functional equations specify the action of the right ideal \(\mathcal{I}=(T-I)^{2} \cdot R+S(T-I)^{2} \cdot R\) on \(F\). This ideal does not amount to all of \(R\), and in fact \(\operatorname{dim}_{\mathbb{C}}(R / \mathcal{I})=6\), as we will see in Proposition 3.9. (For simplicity we write \(R / \mathcal{I}\) rather than \(\mathcal{I} \backslash R\), despite the fact that \(\mathcal{I}\) is a right ideal.) To make further progress, we must understand the structure of \(\mathcal{I}\) and the action of \(\operatorname{PSL}_{2}(\mathbb{Z})\) on the six-dimensional vector space \(R / \mathcal{I}\).
3.2. A six-dimensional representation of \(\mathrm{SL}_{2}(\mathbb{Z})\). Many of our arguments use facts about a particular six-dimensional representation \(\sigma\) of \(\mathrm{SL}_{2}(\mathbb{Z})\), which we collect here for later reference. We will see in (3.18) that this representation describes the action of \(\operatorname{PSL}_{2}(\mathbb{Z})\) on \(R / \mathcal{I}\).

Recall that \(\operatorname{PSL}_{2}(\mathbb{Z})\) has the subgroup \(\overline{\Gamma(2)}\) of index 6, which is freely generated by \(T^{2}=\left(\begin{array}{ll}1 & 2 \\ 0 & 1\end{array}\right)\) and \(S T^{2} S=\left(\begin{array}{cc}-1 & 0 \\ 2 & -1\end{array}\right)\). The following lemma gives some standard bounds on the length of a word in these generators by the size of the matrix, in a way which will be useful for later applications such as Proposition 4.2. It follows from work of Eichler [23], but we give a direct proof. The idea of column domination that appears in part (1) dates back at least to Markov's 1954 book on algorithms [34, Chapter VI §10 2.5].

Let \(\|\gamma\|_{\text {Frob }}=\left(\operatorname{Tr}\left(\gamma \gamma^{t}\right)\right)^{1 / 2}\) denote the Frobenius norm of \(\gamma \in \operatorname{SL}_{2}(\mathbb{R})\), i.e.,
\[
\left\|\left(\begin{array}{ll}
a & b \\
c & d
\end{array}\right)\right\|_{\text {Frob }}^{2}=a^{2}+b^{2}+c^{2}+d^{2} .
\]
We apply this norm also to elements of \(\operatorname{PSL}_{2}(\mathbb{R})\), because \(\|\gamma\|_{\text {Frob }}=\|-\gamma\|_{\text {Frob }}\). Recall that it is submultiplicative: \(\left\|\gamma \gamma^{\prime}\right\|_{\text {Frob }} \leq\|\gamma\|_{\text {Frob }}\left\|\gamma^{\prime}\right\|_{\text {Frob }}\) for all \(\gamma\) and \(\gamma^{\prime}\).

Lemma 3.2. Let \(\gamma_{1}=T^{2}\) and \(\gamma_{2}=S T^{2} S\), so that every element \(\gamma \in\) \(\overline{\Gamma(2)} \subseteq \mathrm{PSL}_{2}(\mathbb{Z})\) has a unique expression as a finite reduced word \(\gamma_{1}^{e_{1}} \gamma_{2}^{f_{1}} \gamma_{1}^{e_{2}} \cdots\), with each \(e_{i}, f_{i} \in \mathbb{Z} \backslash\{0\}\) except perhaps \(e_{1}=0\).
\begin{itemize}
\item[(1)] (Column domination property) The second column of \(\gamma\) has strictly greater Euclidean norm than the first column if and only if \(\gamma\) 's reduced word ends in a nonzero power of \(\gamma_{1}=T^{2}\).
\item[(2)] The Frobenius norm of \(\gamma\) satisfies
\[
\left|e_{1}\right|+\left|f_{1}\right|+\left|e_{2}\right|+\cdots \leq\|\gamma\|_{\text {Frob }}^{2} \leq\left(2+4 e_{1}^{2}\right)\left(2+4 f_{1}^{2}\right)\left(2+4 e_{2}^{2}\right) \cdots .
\]
\item[(3)] The initial subwords
\[
\gamma_{1}^{\operatorname{sgn}\left(e_{1}\right)}, \gamma_{1}^{2 \operatorname{sgn}\left(e_{1}\right)}, \ldots, \gamma_{1}^{e_{1}}, \gamma_{1}^{e_{1}} \gamma_{2}^{\operatorname{sgn}\left(f_{1}\right)}, \ldots, \gamma_{1}^{e_{1}} \gamma_{2}^{f_{1}}, \ldots, \gamma
\]
of the reduced word of \(\gamma\) have strictly increasing Frobenius norms.
\end{itemize}

Of course the column vectors of an element of \(\mathrm{PSL}_{2}(\mathbb{Z})\) are defined only modulo multiplication by ±1, but that suffices for their norms to be well defined. The bounds in part (2) are not sharp, but they will suffice for our purposes.

Proof. Note that conjugating by \(S\) maps \(\left(\begin{array}{cc}a & b \\ c & d\end{array}\right)\) to \(\left(\begin{array}{rr}d & -c \\ -b & a\end{array}\right)\), which interchanges the column norms as well as the generators \(\gamma_{1}=T^{2}\) and \(\gamma_{2}=S T^{2} S\). Because of this symmetry, part (1) implies that the first column of \(\gamma\) has strictly greater Euclidean norm than the second column if and only if \(\gamma\) 's reduced word ends in a nonzero power of \(\gamma_{2}=S T^{2} S\), and that only the identity element of \(\overline{\Gamma(2)}\) has columns of the same Euclidean norm. We will prove these three statements together by induction on the total number of factors \(\gamma_{1}^{e_{i}}\) or \(\gamma_{2}^{f_{i}}\) in \(\gamma\) 's reduced word. The base case of powers \(\gamma_{1}^{e_{1}}\) and \(\gamma_{2}^{f_{1}}\) is straightforward. For the inductive step, by symmetry we reduce to the case where \(\gamma\) has the form
\[
\gamma=\left(\begin{array}{ll}
a & b \\
c & d
\end{array}\right)\left(\begin{array}{cc}
1 & 2 e \\
0 & 1
\end{array}\right)=\left(\begin{array}{ll}
a & b+2 e a \\
c & d+2 e c
\end{array}\right),
\]
where \(\left(\begin{array}{cc}a & b \\ c & d\end{array}\right) \in \operatorname{PSL}_{2}(\mathbb{Z})\) is not the identity element, \(e\) is a nonzero integer, and \(a^{2}+c^{2}>b^{2}+d^{2}\) by the inductive assumption. The Euclidean norm squared of \(\gamma\) 's second column is
\[
h(e):=b^{2}+d^{2}+4 e^{2}\left(a^{2}+c^{2}\right)+4 e(a b+c d),
\]
and we must show that \(h(e)>a^{2}+c^{2}\) when \(e \neq 0\). Because \(h(e)\) is quadratic in \(e\) and \(h(0)<a^{2}+c^{2}\), it suffices to show that \(h( \pm 1)>a^{2}+c^{2}\). Indeed,
\[
\begin{aligned}
h( \pm 1) & \geq b^{2}+d^{2}+4\left(a^{2}+c^{2}\right)-4 \sqrt{a^{2}+c^{2}} \sqrt{b^{2}+d^{2}} \\
& =\left(2 \sqrt{a^{2}+c^{2}}-\sqrt{b^{2}+d^{2}}\right)^{2}>a^{2}+c^{2},
\end{aligned}
\]
as desired, where the first inequality follows from the Cauchy-Schwarz inequality. This proves part (1).

The upper bound in part (2) follows from the submultiplicativity of the Frobenius norm. The lower bound follows from part (3), because there are \(\left|e_{1}\right|+\left|f_{1}\right|+\left|e_{2}\right|+\cdots\) initial subwords. Finally, part (3) follows from part (1) and the fact that \(h(e)\) increases for \(e \geq 1\) and decreases for \(e \leq-1\) (it is a quadratic function of \(e\) whose minimum occurs between \(e=-1\) and \(e=1\) ). \(\square\)

We next introduce some representations of \(\mathrm{SL}_{2}(\mathbb{Z})\). First, we define the three-dimensional representation \(\rho_{3}: \mathrm{SL}_{2}(\mathbb{Z}) \rightarrow \mathrm{GL}_{3}(\mathbb{Z})\) by the formula
\[
\rho_{3}\left(\begin{array}{ll}
a & b \\
c & d
\end{array}\right)=\left(\begin{array}{ccc}
a^{2} & 2 a b & -b^{2} \\
a c & a d+b c & -b d \\
-c^{2} & -2 c d & d^{2}
\end{array}\right) ;
\]
it is the restriction of a three-dimensional representation \({ }^{5}\) of \(\operatorname{SL}_{2}(\mathbb{R})\) to \(\operatorname{SL}_{2}(\mathbb{Z})\). We define \(\rho_{2}: \mathrm{SL}_{2}(\mathbb{Z}) \rightarrow \mathrm{GL}_{2}(\mathbb{Z})\) by its action on the generators,
\[
\rho_{2}(T)=\rho_{2}\left(\begin{array}{ll}
1 & 1 \\
0 & 1
\end{array}\right)=\left(\begin{array}{rl}
-1 & 1 \\
0 & 1
\end{array}\right) \text { and } \rho_{2}(S)=\rho_{2}\left(\begin{array}{rr}
0 & -1 \\
1 & 0
\end{array}\right)=\left(\begin{array}{rr}
0 & -1 \\
-1 & 0
\end{array}\right) ;
\]
its image is a dihedral group of order 6 and its kernel is \(\Gamma(2)\), so \(\rho_{2}\) is just a faithful representation of the dihedral group \(\operatorname{SL}_{2}(\mathbb{Z}) / \Gamma(2)\). Finally, define the function \(\vec{v}: \mathrm{SL}_{2}(\mathbb{Z}) \rightarrow \mathbb{Z}^{2}\) by \(\vec{v}(S)=(0,0)\) and \(\vec{v}(T)=(1,-1)\) (thought of as row vectors), and then in general by the cocycle formula
\[
\vec{v}\left(\gamma \gamma^{\prime}\right)=\vec{v}(\gamma) \rho_{2}\left(\gamma^{\prime}\right)+\vec{v}\left(\gamma^{\prime}\right) ;
\]
to check that this cocycle is well defined, we can define it via (3.9) on the free group generated by \(S\) and \(T\), and then check that it annihilates \(S^{2}\) and \((S T)^{3}\), so that it factors though \(\operatorname{PSL}_{2}(\mathbb{Z})\). Then
\[
\rho(\gamma)=\left(\begin{array}{ccc}
\rho_{3}(\gamma) & 0 & 0 \\
0 & 1 & \vec{v}(\gamma) \\
0 & 0 & \rho_{2}(\gamma)
\end{array}\right)
\]
defines a six-dimensional representation of \(\operatorname{SL}_{2}(\mathbb{Z})\).
Many of our later calculations use a conjugate \(\sigma\) of \(\rho\) defined by
\[
\sigma(\gamma)=g_{\rho \sigma}^{-1} \rho(\gamma) g_{\rho \sigma},
\]
where
\[
g_{\rho \sigma}=\left(\begin{array}{rrrrrr}
1 & 0 & 1 & -1 & 0 & -1 \\
1 & 0 & 0 & -1 & 0 & 0 \\
1 & -1 & 0 & -1 & 1 & 0 \\
3 & -1 & -1 & 3 & -1 & -1 \\
-2 & 0 & 2 & -2 & 0 & 2 \\
2 & -2 & 0 & 2 & -2 & 0
\end{array}\right),
\]

\footnotetext{
\({ }^{5}\) There is a unique irreducible, continuous representation of \(\mathrm{SL}_{2}(\mathbb{R})\) of each finite dimension, up to isomorphism.
}
which is characterized by its values
\[
\sigma(S)=\left(\begin{array}{llllll}
0 & 0 & 0 & 1 & 0 & 0 \\
0 & 0 & 1 & 0 & 0 & 0 \\
0 & 1 & 0 & 0 & 0 & 0 \\
1 & 0 & 0 & 0 & 0 & 0 \\
0 & 0 & 0 & 0 & 0 & 1 \\
0 & 0 & 0 & 0 & 1 & 0
\end{array}\right) \quad \text { and } \quad \sigma(T)=\left(\begin{array}{rrrrrr}
0 & 1 & 0 & 0 & 0 & 0 \\
-1 & 2 & 0 & 0 & 0 & 0 \\
2 & 0 & 0 & 0 & 0 & -1 \\
0 & 0 & 0 & 0 & 1 & 0 \\
0 & 0 & 0 & -1 & 2 & 0 \\
0 & 0 & -1 & 2 & 0 & 0
\end{array}\right)
\]
on the generators (2.3). See the paragraph after the proof of Proposition 3.9 for more discussion of the role of \(\sigma\) in this paper and its relationship with \(\rho\).

The next result shows that the (integral) matrix entries of \(\rho(\gamma)\) and \(\sigma(\gamma)\) do not grow quickly in terms of those of \(\gamma\).

Lemma 3.3. There exist absolute constants \(C, N>0\) such that each matrix entry of \(\rho\left(\begin{array}{cc}a & b \\ c & d\end{array}\right)\) and of \(\sigma\left(\begin{array}{cc}a & b \\ c & d\end{array}\right)\) is bounded by \(C\left(a^{2}+b^{2}+c^{2}+d^{2}\right)^{N}\) in absolute value.

The boundedness assertion in this lemma depends on the realization of the abstract group \(\mathrm{SL}_{2}(\mathbb{Z})\) in integer matrices. In particular, it implies that the restrictions of \(\rho\) or \(\sigma\) to free subgroups of \(\mathrm{SL}_{2}(\mathbb{Z})\) satisfy the same bound, a fact that is false for general representations of these subgroups. For example, the entries of \(\sigma(T)^{n}\) grow only polynomially in \(n\), while exponential growth can occur for other representations of the subgroup \(\langle T\rangle\).

Proof. The assertions for these two conjugate representations are equivalent. The representation \(\rho_{3}\) satisfies this boundedness condition by virtue of its explicit algebraic formula in (3.8), while \(\rho_{2}\) has a finite image. Thus it suffices to verify that \(\vec{v}(\gamma)\) with \(\gamma=\left(\begin{array}{cc}a & b \\ c & d\end{array}\right)\) satisfies the claimed bound. Furthermore, formula (3.9) with \(\gamma \in \Gamma(2)\) and \(\gamma^{\prime}\) one of the six coset representatives for \(\Gamma(2)\) shows that it suffices to prove this last bound for \(\gamma \in \Gamma(2)\). Because \(\Gamma(2)\) is the kernel of \(\rho_{2}\), formula (3.9) restricted to \(\Gamma(2)\) shows that \(\vec{v}\) is a homomorphism from \(\Gamma(2)\) to \(\mathbb{Z} \oplus \mathbb{Z}\). Writing \(\gamma\) as \(\gamma_{1}^{e_{1}} \gamma_{2}^{f_{1}} \gamma_{1}^{e_{2}} \cdots\) as in the statement of Lemma 3.2, we see that the entries of \(\vec{v}(\gamma)\) are bounded in absolute value by a constant multiple of \(\left|e_{1}\right|+\left|f_{1}\right|+\left|e_{2}\right|+\cdots\), and the result follows from part (2) of Lemma 3.2. □
3.3. The group algebra \(R=\mathbb{C}\left[\operatorname{PSL}_{2}(\mathbb{Z})\right]\). In constructing a solution to the identities (1.8)-(1.10), it is convenient to use the slash operator action of \(R=\mathbb{C}\left[\operatorname{PSL}_{2}(\mathbb{Z})\right]\). Then (1.8)-(1.10) state that
\[
F+\left.i^{d / 2} \widetilde{F}\right|_{d / 2} ^{\tau} S=e^{\pi i \tau|x|^{2}} \quad \text { and }\left.\quad F\right|_{d / 2} ^{\tau}(T-I)^{2}=\left.\widetilde{F}\right|_{d / 2} ^{\tau}(T-I)^{2}=0,
\]
where \(I\) denotes the identity element while \(S\) and \(T\) are defined by (2.3).
This subsection is devoted to studying some properties of \(R\) that are used later in the paper, in particular quotients of the translation action of \(\operatorname{PSL}_{2}(\mathbb{Z})\) on \(R\). Recall that \(\operatorname{PSL}_{2}(\mathbb{Z})\) is the free product of the subgroups \(\{I, S\}\) and
\(\{I, S T, S T S T\}\). If we write
\[
x=S \quad \text { and } \quad y=S T,
\]
then every element \(\gamma\) of \(\Gamma=\operatorname{PSL}_{2}(\mathbb{Z})=\left\langle x, y \mid x^{2}=y^{3}=1\right\rangle\) has a unique reduced expression as a product \(w_{1} w_{2} \cdots w_{\ell}\), where \(\ell=\ell(\gamma)\) is the length of the product, each \(w_{j}\) is either \(x, y\), or \(y^{2}\), and the only allowable consecutive pairs \(w_{j}\) and \(w_{j+1}\) are
\[
\left(w_{j}, w_{j+1}\right)=(x, y),\left(x, y^{2}\right),(y, x), \text { or }\left(y^{2}, x\right) .
\]
We extend the notion of length to \(R=\mathbb{C}[\Gamma]\) by defining \(\ell\left(\sum_{\gamma \in \Gamma} c_{\gamma} \gamma\right)\) to be the maximum of all \(\ell(\gamma)\) for which \(c_{\gamma} \neq 0\) (otherwise, \(\ell(0)=-\infty\) ).

The order two element \(x=S\) acts by left multiplication on \(R\), which can be diagonalized into ±1 eigenspaces using the decomposition
\[
r=\frac{I+S}{2} r+\frac{I-S}{2} r
\]
for \(r \in R\). In particular,
\[
\{r \in R:(S \pm I) r=0\}=(S \mp I) R .
\]
Similarly we obtain
\[
\{r \in R:(y-1) r=0\}=\left(y^{2}+y+1\right) R
\]
from the idempotent decomposition
\[
r=\sum_{j=0}^{2} \frac{1+e^{2 \pi i j / 3} y+e^{4 \pi i j / 3} y^{2}}{3} r
\]
into three distinct eigenspaces for left multiplication by \(y\).
The equation \((T-I) v=w\) is a discretization of the derivative from singlevariable calculus, and it can be solved using a discretization of the integral as follows.

Lemma 3.4. Let \(w=\sum_{\gamma \in \Gamma} c_{\gamma} \gamma\) with \(c_{\gamma} \in \mathbb{C}\). Then there exists a solution \(v \in R\) to
\[
(T-I) v=(x y-1) v=w
\]
if and only if \(\sum_{n \in \mathbb{Z}} c_{(x y)^{n} \gamma}=0\) for all \(\gamma\), in which case the unique solution in \(R\) is \(v=\sum_{\gamma \in \Gamma} d_{\gamma} \gamma\) with \(d_{\gamma}=\sum_{n>0} c_{(x y)^{n} \gamma}\).

Proof. Suppose \(v=\sum_{\gamma \in \Gamma} d_{\gamma} \gamma\). Then \((x y-1) v=w\) means \(c_{\gamma}=d_{(x y)^{-1} \gamma}-\) \(d_{\gamma}\) for all \(\gamma\), and hence \(\sum_{n \in \mathbb{Z}} c_{(x y)^{n} \gamma}=0\) via telescoping. Conversely, if \(\sum_{n \in \mathbb{Z}} c_{(x y)^{n} \gamma}=0\) for all \(\gamma\), then only finitely many of the numbers \(d_{\gamma}:=\) \(\sum_{n>0} c_{(x y)^{n} \gamma}\) are nonzero, and they satisfy \(d_{(x y)^{-1} \gamma}-d_{\gamma}=c_{\gamma}\), as desired. To see that the solution is unique, note that \((x y-1) v=0\) implies \(d_{\gamma}=d_{(x y)^{-1} \gamma}\) for all \(\gamma\), which can happen only when \(v=0\) because the coefficients have finite support. \(\square\)

Corollary 3.5. Suppose \(w=\sum_{\gamma} c_{\gamma} \gamma\) and there exists \(\gamma \in \Gamma\) such that \(c_{(x y)^{n} \gamma} \neq 0\) for exactly one \(n \in \mathbb{Z}\). Then \(w \notin(T-I) R\).

Lemma 3.6. The set of all \(v \in R\) for which there exist \(w \in R\) satisfying
\[
(T-I) v=(S+I) w
\]
is the right ideal \(\left(y^{2}-y+1\right)(x+1) R\). In other words,
\[
\{v \in R:(x y-1) v \in(x+1) R\}=\left(y^{2}-y+1\right)(x+1) R .
\]

Proof. Because \(x y-1=(x+1) y-(y+1)\), we see that \((x y-1) v \in(x+1) R\) if and only if \((y+1) v \in(x+1) R\). However, \(y+1\) is invertible in the ring \(R\), with multiplicative inverse \(\left(y^{2}-y+1\right) / 2\), because \(y^{3}=1\). Thus, \((y+1) v \in(x+1) R\) is equivalent to \(v \in\left(y^{2}-y+1\right)(x+1) R\), as desired. \(\square\)

Lemma 3.7. The set of all \(v \in R\) for which there exist \(w \in R\) satisfying
\[
(T-I) v=(S-I) w
\]
is the right ideal \(\left(y^{2}+y+1\right) R\).
Proof. The identity \((x y-1)\left(y^{2}+y+1\right)=(x-1)\left(y^{2}+y+1\right)\) shows that any element of that ideal provides a solution. Conversely, if \((x y-1) v=(x-1) w\), then multiplying by \(x\) shows that
\[
(1-x) w=(y-x) v=(y-1) v-(x-1) v
\]
and hence \((y-1) v \in(x-1) R\). We will show that \((x-1) R \cap(y-1) R=\{0\}\), from which it follows that \((y-1) v=0\) and thus \(v \in\left(y^{2}+y+1\right) R\) by (3.14), as needs to be shown. If \((y-1) v \in(x-1) R\), we may write \(y v-v=x u-u\), for some \(u=\sum_{\gamma} c_{\gamma} \gamma\) for which \(c_{\gamma}=0\) if \(\gamma\) 's reduced word begins with \(x\) (such \(\gamma\) can be replaced by \(-x \gamma\), which does not start with \(x\), because \((x-1)(-x)=x-1\) ). Multiplying both sides by \(y^{2}+y+1\) on the left annihilates \((y-1) v\) and yields \(y^{2} x u+y x u=y^{2} u+y u-x u+u\). If \(u\) is nonzero, then the right side of this equation has length at most \(\ell(u)+1\), while the left side has terms having length \(\ell(u)+2\) which cannot cancel each other. Thus \(u=0\), proving that \((x-I) R \cap(y-I) R=\{0\}\). \(\square\)
3.3.1. Some ideals of \(R=\mathbb{C}\left[\operatorname{PSL}_{2}(\mathbb{Z})\right]\). Define the right ideals
\[
\begin{aligned}
\mathcal{I} & =(T-I)^{2} \cdot R+S(T-I)^{2} \cdot R, \\
\mathcal{I}_{+} & =(S+I) \cdot R+(T-I)^{2} \cdot R, \\
\mathcal{I}_{-} & =(S-I) \cdot R+(T-I)^{2} \cdot R, \\
\widetilde{\mathcal{I}}_{+} & =\left(T-2 I+T^{-1}-2 S\right) \cdot R+(I-S T S) \cdot R, \text { and } \\
\widetilde{\mathcal{I}}_{-} & =\left(T-2 I+T^{-1}+2 S\right) \cdot R+(I+S T S) \cdot R
\end{aligned}
\]
of \(R\). (We treat \(\pm 1\) and ± synonymously in subscripts.) As mentioned at the end of Section 3.1, \(\mathcal{I}\) consists of the elements of \(R\) whose action on the generating function \(F\) is determined by the functional equations from Theorem 3.1. The ideals \(\mathcal{I}_{ \pm}\)play the same role when we decompose \(F\) into eigenfunctions for \(S\) (see also part (3) of Proposition 3.9), while the ideals \(\widetilde{\mathcal{I}}_{ \pm}\)are characterized by Proposition 3.11 and will be used to describe the residues of the kernels constructed in Theorem 4.3. Note in particular that \(\mathcal{I} \subseteq \mathcal{I}_{ \pm}\), because \(S(T-\) \(I)^{2}=(S \pm I)(T-I)^{2} \mp(T-I)^{2}\), and \(\mathcal{I}_{+} \cap \mathcal{I}_{-}=\mathcal{I}\), because \(S r \equiv \pm r(\bmod \mathcal{I})\) for \(r \in \mathcal{I}_{ \pm}\), so \(r \equiv-r(\bmod \mathcal{I})\) for \(r \in \mathcal{I}_{+} \cap \mathcal{I}_{-}\).

Proposition 3.8. The sums defining the ideals \(\mathcal{I}, \mathcal{I}_{+}\), and \(\mathcal{I}_{-}\)are all direct sums (i.e., these ideals are free modules of rank 2 over \(R\) ).

Proof. To deal with \(\mathcal{I}\), suppose that \((T-I)^{2} r=S(T-I)^{2} r^{\prime}\) for some \(r, r^{\prime} \in R\). Multiply both sides by \(S\) and combine to obtain the identity \((I-\varepsilon S)(T-I)^{2}\left(r+\varepsilon r^{\prime}\right)=0\) for \(\varepsilon= \pm 1\). By (3.13), this shows \((T-I)^{2}\left(r+\varepsilon r^{\prime}\right) \in\) \((S+\varepsilon I) R\). From this we see that the assertion for \(\mathcal{I}\) follows from those for \(\mathcal{I}_{ \pm}\).

First consider \(\mathcal{I}_{+}\)and \(u, w \in R\) for which \((T-I)^{2} u=(S+I) w\). By Lemma 3.6, \((T-I) u \in\left(y^{2}-y+1\right)(x+1) R\), where \(x=S\) and \(y=S T\) as above. We will prove that there is no \(u\) for which \((T-I) u\) is a nonzero member of this ideal, using Corollary 3.5. Suppose \((T-I) u=\left(y^{2}-y+1\right)(x+1) r\) for some \(r \in R\). Without loss of generality, we may assume \(r=r_{0}+y r_{1}+y^{2} r_{2}\), where \(r_{0} \in \mathbb{C}\) and the reduced words occurring in \(r_{1}\) or \(r_{2}\) all start with \(x\) or are the identity. (The nontrivial part of this assertion is that we can take \(r_{0} \in \mathbb{C}\), which holds because we can use the identity \((x+1) x=x+1\) to incorporate any other terms from \(r_{0}\) to \(\mathbb{C}, r_{1}\), or \(r_{2}\).) Then \(\left(y^{2}-y+1\right)(x+1) r\) equals
\[
\begin{aligned}
& y^{2} x\left(r_{0}+y r_{1}+y^{2} r_{2}\right)-y x\left(r_{0}+y r_{1}+y^{2} r_{2}\right)+x\left(r_{0}+y r_{1}+y^{2} r_{2}\right) \\
& \quad+y^{2}\left(r_{0}+y r_{1}+y^{2} r_{2}\right)-y\left(r_{0}+y r_{1}+y^{2} r_{2}\right)+\left(r_{0}+y r_{1}+y^{2} r_{2}\right) .
\end{aligned}
\]
Assume now that \(r_{1}\) and \(r_{2}\) are not both zero and that \(\ell\left(r_{2}\right) \geq \ell\left(r_{1}\right)\), so that \(\ell((T-I) u) \leq \ell\left(r_{2}\right)+3\). Choose \(\gamma \in \operatorname{PSL}_{2}(\mathbb{Z})\) occurring in \(r_{2}\) with \(\ell(\gamma)=\ell\left(r_{2}\right)\). The group elements \((x y)^{n} y x y^{2} \gamma=\left(y^{2} x\right)^{-n} y x y^{2} \gamma\) have length \(2 n+2+\ell\left(r_{2}\right)\) (if \(n \geq 1)\) or \(-2 n+3+\ell\left(r_{2}\right)\) (if \(n \leq 0\) ), and so cannot occur in \((T-I) u\) unless \(n=0\), when they occur in exactly one place, namely in \(-y x y^{2} r_{2}\) (they do not occur in the three terms in the second line because those have length at most \(\ell\left(r_{2}\right)+1\) ). Corollary 3.5 then proves there is no solution in this case. The same argument applies if \(\ell\left(r_{1}\right)>\ell\left(r_{2}\right)\) : if \(\gamma\) occurs in \(r_{1}\) with \(\ell(\gamma)=\ell\left(r_{1}\right)\), then the group elements \((x y)^{n} y x y \gamma\) occur only in \(-y x y r_{1}\) and with \(n=0\). Thus \(r_{1}=r_{2}=0\), and unless \(r_{0}=0\) we may renormalize to set \(r_{0}=1\) and obtain \((T-I) u=y^{2} x-y x+x+y^{2}-y+1\). Now \(y x\) is the only term in this expression of the form \((x y)^{n} y x\), and we again obtain a contradiction from Corollary 3.5.

The case of \(\mathcal{I}_{-}\)is slightly simpler: here \((T-I)^{2} u=(S-I) w\) implies \((T-I) u \in\left(y^{2}+y+1\right) R\) by Lemma 3.7. Suppose \((T-I) u=\left(y^{2}+y+1\right) r\) with \(r \in R\). This time there is no loss in generality in assuming \(r=r_{0}+x r_{1}\), where \(r_{0} \in \mathbb{C}\) and \(r_{1}\) does not begin with \(x\), because \(y^{2}+y+1\) annihilates both \(y-1\) and \(y^{2}-1\). Now
\[
\left(y^{2}+y+1\right) r=r_{0} y^{2}+r_{0} y+r_{0}+y^{2} x r_{1}+y x r_{1}+x r_{1} .
\]
The terms occurring in \((x y)^{n} y x r_{1}\) occur in this expression only if \(n=0\), and thus Corollary 3.5 applies unless possibly \(r_{1}=0\). If \(r_{1}=0\), then the term \((x y)^{n} y\) occurs only for \(n=0\), and so we conclude that \((T-I) u=0\), as desired. \(\square\)

Proposition 3.9. The ideals \(\mathcal{I}, \mathcal{I}_{+}\), and \(\mathcal{I}_{-}\)of \(R\) have the following properties:
\begin{itemize}
\item[(1)] \(\operatorname{dim}_{\mathbb{C}} R / \mathcal{I}=6\) and
\[
M_{1}=I, \quad M_{2}=T, \quad M_{3}=T S, \quad M_{4}=S, \quad M_{5}=S T, \quad M_{6}=S T S
\]
are a basis of \(R / \mathcal{I}\),
\item[(2)] \(\operatorname{dim}_{\mathbb{C}} R / \mathcal{I}_{ \pm}=3\) and \(I, T, T S\) are a basis of \(R / \mathcal{I}_{ \pm}\), and
\item[(3)] \(\mathcal{I}_{\varepsilon}=\{r \in R:(S-\varepsilon I) r \in \mathcal{I}\}\) for \(\varepsilon= \pm 1\).
\end{itemize}

Proof. Consider the six-dimensional representation \(\sigma\) of \(\operatorname{PSL}_{2}(\mathbb{Z})\) defined in (3.10). By linearity \(\sigma\) further extends to an algebra homomorphism from \(R=\mathbb{C}\left[\operatorname{PSL}_{2}(\mathbb{Z})\right]\) to \(\mathbb{C}^{6 \times 6}\), whose first row vanishes on \(\mathcal{I}\) because the first rows of both \(\sigma\left(S(T-I)^{2}\right)\) and \(\sigma\left((T-I)^{2}\right)\) vanish.

We begin by proving that \(M_{1}, \ldots, M_{6}\) span \(R / \mathcal{I}\). If \(\vec{M}\) denotes the column vector \(\left(M_{1}, \ldots, M_{6}\right) \in R^{6}\), then the calculations
\[
\begin{aligned}
\vec{M} \cdot S & =\left(\begin{array}{c}
S \\
T S \\
T \\
T \\
S T S \\
S T
\end{array}\right)=\sigma(S) \vec{M} \quad \text { and } \\
\vec{M} \cdot T & =\left(\begin{array}{c}
T \\
T^{2} \\
T S T \\
S T \\
S T T^{2} \\
S T S T
\end{array}\right)=\left(\begin{array}{c}
T \\
-I+2 T+(T-I)^{2} \\
2-S T S+S(T-I)^{2} T^{-1} S \\
S T \\
2 S T-S+S(T-I)^{2} \\
2 S-T S+(T-I)^{2} T^{-1} S
\end{array}\right) \\
& =\sigma(T) \vec{M}+(T-I)^{2} \cdot\left(\begin{array}{c}
0 \\
I \\
0 \\
0 \\
0 \\
T^{-1} S
\end{array}\right)+S(T-I)^{2} \cdot\left(\begin{array}{c}
0 \\
0 \\
T^{-1} S \\
0 \\
0
\end{array}\right)
\end{aligned}
\]
show that
\[
\vec{M} \cdot \gamma \in \sigma(\gamma) \vec{M}+\mathcal{I}^{6}
\]
for every \(\gamma \in \operatorname{PSL}_{2}(\mathbb{Z})\), because we inductively obtain
\[
\vec{M} \cdot \gamma \gamma^{\prime} \in\left(\sigma(\gamma) \vec{M}+\mathcal{I}^{6}\right) \cdot \gamma^{\prime} \in \sigma(\gamma) \sigma\left(\gamma^{\prime}\right) \vec{M}+\mathcal{I}^{6} .
\]
(In fact, (3.18) is the motivation for our definition of \(\sigma\).) It follows that \(\gamma\), which is the first entry of \(\vec{M} \cdot \gamma\), is a linear combination of \(M_{1}, \ldots, M_{6}\) plus an element of \(\mathcal{I}\).

To show that \(M_{1}, \ldots, M_{6}\) are linearly independent in \(R / \mathcal{I}\), we begin by checking that \(\sigma\left(M_{i}\right)\) has first row entries that are all 0 except for a 1 in the \(i\)-th position. Because the first row of \(\sigma(r)\) vanishes for all \(r \in \mathcal{I}\), no nontrivial linear combination of \(M_{1}, \ldots, M_{6}\) can lie in \(\mathcal{I}\), which completes the proof of part (1). (Note also that examining the first row of \(\sigma\) gives a convenient algorithm for reducing elements of \(\operatorname{PSL}_{2}(\mathbb{Z})\) modulo \(\mathcal{I}\).)

Next we prove part (2). First, we observe that left multiplication by \(S\) preserves each of \(\mathcal{I}\) and \(\mathcal{I}_{ \pm}\); for \(\mathcal{I}\) this preservation follows immediately from the definition of \(\mathcal{I}\), and for \(\mathcal{I}_{ \pm}\)it follows from the calculations in the paragraph containing (3.15). Because \(I, T, T S, S, S T\), and \(S T S\) span \(R / \mathcal{I}\), and \(S\) acts on the left by \(\mp 1\) modulo \(\mathcal{I}_{ \pm}\), we see that \(I, T\), and \(T S\) span \(R / \mathcal{I}_{ \pm}\). Now let \(\pi: R \rightarrow\left(R / \mathcal{I}_{+}\right) \oplus\left(R / \mathcal{I}_{-}\right)\)be the direct sum of the projections modulo these ideals. Because \(\mathcal{I}_{+} \cap \mathcal{I}_{-}=\mathcal{I}\), the kernel of \(\pi\) is \(\mathcal{I}\), and thus \(R / \mathcal{I}\) maps injectively to \(\left(R / \mathcal{I}_{+}\right) \oplus\left(R / \mathcal{I}_{-}\right)\). We have seen that \(R / \mathcal{I}_{ \pm}\)are both at most three-dimensional, while \(R / \mathcal{I}\) is six-dimensional by part (1). Thus, \(\operatorname{dim}_{\mathbb{C}} R / \mathcal{I}_{ \pm}=3\), and \(I, T\), and \(T S\) form a basis.

All that remains is to prove part (3). Since \((S-\varepsilon I)(S+\varepsilon I)=0\) and \((S-\varepsilon I)(T-I)^{2} r=S(T-I)^{2} r+(T-I)^{2}(-\varepsilon r)\) lies in \(\mathcal{I}\) for all \(r \in R\), it is clear that left multiplication by \(S-\varepsilon I\) maps \(\mathcal{I}_{\varepsilon}\) to \(\mathcal{I}\). To show the reverse inclusion, suppose that
\[
(S-\varepsilon I) r=(T-I)^{2} r_{1}+S(T-I)^{2} r_{2} \in \mathcal{I}
\]
for some \(r, r_{1}, r_{2} \in R\), and hence after multiplying both sides by \(S\),
\[
-\varepsilon(S-\varepsilon I) r=(T-I)^{2} r_{2}+S(T-I)^{2} r_{1} .
\]
Combining, we see that \(2(S-\varepsilon I) r=(S-\varepsilon I)(T-I)^{2}\left(r_{2}-\varepsilon r_{1}\right)\) and hence \((S-\varepsilon I)\left(2 r-(T-I)^{2}\left(r_{2}-\varepsilon r_{1}\right)\right)=0\). By (3.13), \(2 r-(T-I)^{2}\left(r_{2}-\varepsilon r_{1}\right) \in(S+\varepsilon I) R\), which implies \(r \in \mathcal{I}_{\varepsilon}\). \(\square\)

Note that (3.18) gives us a natural interpretation of \(\sigma\) in terms of the right action of \(\operatorname{PSL}_{2}(\mathbb{Z})\) on the six-dimensional vector space \(R / \mathcal{I}\). From this perspective, the conjugacy between \(\sigma\) and \(\rho\) in Section 3.2 means \(R / \mathcal{I}\) must decompose into the direct sum of two three-dimensional right \(R\)-modules. These submodules are the subspaces \(\mathcal{I}_{ \pm} / \mathcal{I}\) of \(R / \mathcal{I}\), which are spanned by \(I \pm S\), \((I \pm S) T\), and \((I \pm S) T S\). Here, \(\mathcal{I}_{-} / \mathcal{I}\) corresponds to \(\rho_{3}\), while \(\mathcal{I}_{+} / \mathcal{I}\) has a two-dimensional submodule corresponding to \(\rho_{2}\), namely \(\left(\mathcal{I}_{+} \cap \mathcal{I}_{\text {aug }}\right) / \mathcal{I}\), where \(\mathcal{I}_{\text {aug }}\) is the augmentation ideal of \(R\). (Recall that the augmentation ideal is the two-sided ideal generated by \(\gamma-I\) with \(\gamma \in \operatorname{PSL}_{2}(\mathbb{Z})\). It follows immediately from the definitions of \(\mathcal{I}_{ \pm}\)that \(\mathcal{I}_{-} \subseteq \mathcal{I}_{\text {aug }}\), while \(\mathcal{I}_{+} \nsubseteq \mathcal{I}_{\text {aug }}\).) Choosing a basis
compatible with the above structure led us to the representation \(\rho\) and the intertwining operator \(g_{\rho \sigma}\) introduced in Section 3.2. Note that the reason why \(\mathcal{I}_{+} / \mathcal{I}\) has a two-dimensional submodule rather than a two-dimensional quotient is that \(\sigma\) is a left representation, while we have a right action of \(R\) on \(R / \mathcal{I}\). This discrepancy is unfortunate, but avoiding it would require breaking convention by either using right representations or replacing the slash operator with a left action.

Since \(\mathcal{I}=(T-I)^{2} \cdot R+S(T-I)^{2} \cdot R\) is free as a right \(R\)-module, for each \(r \in R\) there exist unique column vectors \(\vec{N}_{1}(r), \vec{N}_{2}(r) \in R^{6}\) such that
\[
\vec{M} \cdot r=\sigma(r) \vec{M}+(T-I)^{2} \cdot \vec{N}_{1}(r)+S(T-I)^{2} \cdot \vec{N}_{2}(r) .
\]
It follows that
\[
\vec{N}_{i}\left(r_{1} r_{2}\right)=\sigma\left(r_{1}\right) \vec{N}_{i}\left(r_{2}\right)+\vec{N}_{i}\left(r_{1}\right) \cdot r_{2}
\]
for \(i=1,2\) and \(r_{1}, r_{2} \in R\), with the cocycle relation (3.20) describing the composition law for multiple applications of (3.19). Repeated applications of (3.20) result in the more general formula
\[
\begin{aligned}
\vec{N}_{i}\left(r_{1} r_{2} \cdots r_{n}\right)= & \sigma\left(r_{1} \cdots r_{n-1}\right) \vec{N}_{i}\left(r_{n}\right) \\
& +\sigma\left(r_{1} \cdots r_{n-2}\right) \vec{N}_{i}\left(r_{n-1}\right) \cdot r_{n} \\
& +\sigma\left(r_{1} \cdots r_{n-3}\right) \vec{N}_{i}\left(r_{n-2}\right) \cdot r_{n-1} r_{n} \\
& +\cdots+\vec{N}_{i}\left(r_{1}\right) \cdot r_{2} \cdots r_{n}
\end{aligned}
\]
for more than two factors.
Lemma 3.10. There exist positive constants \(C\) and \(N\) such that for all \(\gamma \in \operatorname{PSL}_{2}(\mathbb{Z})\), the entries of \(\vec{N}_{i}(\gamma)\) have the form \(\sum_{\delta \in \operatorname{PSL}_{2}(\mathbb{Z})} n_{\delta} \delta\), with \(\sum_{\delta}\left|n_{\delta}\right| \leq\) \(C\|\gamma\|_{\text {Frob }}^{N}\) and \(\|\delta\|_{\text {Frob }} \leq C\|\gamma\|_{\text {Frob }}\) whenever \(n_{\delta} \neq 0\).

Proof. Formula (3.20) reduces the claim to \(\gamma \in \overline{\Gamma(2)}\), as can be seen by taking \(r_{2} \in \overline{\Gamma(2)}\) and \(r_{1}\) one of the six coset representatives of \(\overline{\Gamma(2)}\). Lemma 3.3 shows the existence of constants \(C_{0}, N_{0}>0\) such that the matrix entries of \(\sigma(\gamma)\) are bounded by \(C_{0}\|\gamma\|_{\text {Frob }}^{N_{0}}\) in absolute value. Factor \(\gamma=\gamma_{1}^{e_{1}} \gamma_{2}^{f_{1}} \gamma_{1}^{e_{2}} \cdots\), with \(\gamma_{1}=T^{2}\) and \(\gamma_{2}=S T^{2} S\) as in Lemma 3.2, and refine the factorization to \(\gamma=r_{1} \ldots r_{n}\) with \(r_{i} \in\left\{\gamma_{1}^{ \pm 1}, \gamma_{2}^{ \pm 1}\right\}\) and \(n=\left|e_{1}\right|+\left|f_{1}\right|+\left|e_{2}\right|+\cdots \leq\|\gamma\|_{\text {Frob }}^{2}\) by part (2) of Lemma 3.2. By part (3) of Lemma 3.2, \(\left\|r_{1} r_{2} \cdots r_{i}\right\|_{\text {Frob }}\) is an increasing function of \(i\), while \(\left\|r_{i} r_{i+1} \cdots r_{n}\right\|_{\text {Frob }}\) is decreasing. Then (3.21) expresses \(\vec{N}_{i}(\gamma)\) as a combination of \(n\) terms, each of which satisfies the asserted bounds. \(\square\)

Like all group rings, \(R\) is equipped with the anti-involution \(\iota\) that sends \(\sum_{\gamma} c_{\gamma} \gamma\) to \(\sum_{\gamma} c_{\gamma} \gamma^{-1}\).

Proposition 3.11. Define linear functionals \(\phi_{ \pm}: R / \mathcal{I}_{ \pm} \rightarrow \mathbb{C}\) on the basis vectors from Proposition 3.9 by setting
\[
\phi_{ \pm}(I)=0, \quad \phi_{ \pm}(T)=1, \quad \text { and } \quad \phi_{ \pm}(T S)=0 .
\]
Then
\[
\widetilde{\mathcal{I}}_{ \pm}=\left\{r \in R: \phi_{ \pm}\left(r^{\prime} \cdot \iota(r)\right)=0 \text { for all } r^{\prime} \in R\right\},
\]
and \(I, S, T\) are a basis of \(R / \widetilde{\mathcal{I}}_{ \pm}\).
The motivation for the maps \(\phi_{ \pm}\)is that they describe the residues in part (3) of Theorem 4.3, and therefore they play a key role in the contour shifts in Section 5.

Proof. Let \(\varepsilon= \pm 1\), let \(r_{1}=T-2 I+T^{-1}-2 \varepsilon S\) and \(r_{2}=I-\varepsilon S T S=\) \(I-\varepsilon T^{-1} S T^{-1}\) be the generators of \(\widetilde{\mathcal{I}}_{\varepsilon}\) from its definition (3.15), and let
\[
J_{\varepsilon}=\left\{r \in R: \phi_{\varepsilon}\left(r^{\prime} \cdot \iota(r)\right)=0 \text { for all } r^{\prime} \in R\right\},
\]
which we will show equals \(\widetilde{\mathcal{I}}_{\varepsilon}\).
To prove that \(\widetilde{\mathcal{I}}_{\varepsilon} \subseteq J_{\varepsilon}\), note first that \(J_{\varepsilon}\) is a right ideal. It will therefore suffice to show that \(\phi_{\varepsilon}\) annihilates \(\iota\left(r_{i}\right), T \iota\left(r_{i}\right)\), and \(T S \iota\left(r_{i}\right)\) for \(i=1,2\), because \(I, T\), and \(T S\) span \(R / \mathcal{I}_{\varepsilon}\) by part (2) of Proposition 3.9. We check in succession that
\[
\begin{aligned}
\phi_{\varepsilon}(S) & =-\varepsilon \phi_{\varepsilon}(I)=0, \\
\phi_{\varepsilon}(S T) & =-\varepsilon \phi_{\varepsilon}(T)=-\varepsilon, \\
\phi_{\varepsilon}\left(T^{2}\right) & =\phi_{\varepsilon}(2 T-I)=2 \phi_{\varepsilon}(T)=2, \\
\phi_{\varepsilon}\left(T^{-1}\right) & =\phi_{\varepsilon}(2 I-T)=-\phi_{\varepsilon}(T)=-1, \\
\phi_{\varepsilon}\left(T^{-1} S\right) & =\phi_{\varepsilon}((2 I-T) S)=0, \\
\phi_{\varepsilon}(T S T) & =\phi_{\varepsilon}\left(S T^{-1} S\right)=-\varepsilon \phi_{\varepsilon}\left(T^{-1} S\right)=0, \\
\phi_{\varepsilon}\left(S T^{-1}\right) & =-\varepsilon \phi_{\varepsilon}\left(T^{-1}\right)=\varepsilon, \\
\phi_{\varepsilon}\left(T^{-1} S T^{-1}\right) & =\phi_{\varepsilon}(S T S)=-\varepsilon \phi_{\varepsilon}(T S)=0, \\
\phi_{\varepsilon}\left(T S T^{-1}\right) & =\phi_{\varepsilon}\left(\left(2 I-T^{-1}\right) S T^{-1}\right)=2 \varepsilon, \quad \text { and } \\
\phi_{\varepsilon}\left(T^{2} S T\right) & =\phi_{\varepsilon}((2 T-I) S T)=\varepsilon .
\end{aligned}
\]
It is then straightforward to verify by direct calculation than \(\phi_{\varepsilon}\) evaluates to zero on \(\iota\left(r_{i}\right), T \iota\left(r_{i}\right)\), and \(T S \iota\left(r_{i}\right)\), because \(\iota\left(r_{1}\right)=r_{1}\) and \(\iota\left(r_{2}\right)=I-\varepsilon S T^{-1} S=\) \(I-\varepsilon T S T\). Thus, \(\widetilde{\mathcal{I}}_{\varepsilon} \subseteq J_{\varepsilon}\).

To complete the proof, we will show that \(\operatorname{dim}\left(R / \widetilde{\mathcal{I}}_{\varepsilon}\right) \leq \operatorname{dim}\left(R / J_{\varepsilon}\right)\). We first note that the map \(\psi: R \rightarrow \operatorname{Hom}_{\mathbb{C}}\left(R / \mathcal{I}_{\varepsilon}, \mathbb{C}\right)\) taking \(r\) to \(r^{\prime} \mapsto \phi_{\varepsilon}\left(r^{\prime} \cdot \iota(r)\right)\) has kernel \(J_{\varepsilon}\) by definition and is surjective, because the linear functionals \(\psi(I)\),
\(\psi(S)\), and \(\psi(T)\) satisfy
\[
\begin{array}{lll}
\psi(I)(I)=0, & \psi(I)(T)=1, & \psi(I)(T S)=0, \\
\psi(S)(I)=0, & \psi(S)(T)=0, & \psi(S)(T S)=1, \\
\psi(T)(I)=-1, & \psi(T)(T)=0, & \psi(T)(T S)=2 \varepsilon
\end{array}
\]
and hence span the three-dimensional space of linear functionals. Therefore \(R / J_{\varepsilon}\) is a three-dimensional vector space, and it suffices to show that \(I, S\), and \(T \operatorname{span} R / \widetilde{\mathcal{I}}_{\varepsilon}\).

To prove that \(I, S\), and \(T\) span \(R / \widetilde{\mathcal{I}}_{\varepsilon}\), we begin by reducing \(S T, S T^{-1}\), \(T S, T^{-1}\), and \(T^{2}\) to linear combinations of \(I, S\), and \(T\) modulo \(\widetilde{\mathcal{I}}_{\varepsilon}\) via
\[
\begin{aligned}
S T & =\varepsilon S-\varepsilon r_{2} S \\
& \equiv \varepsilon S \quad\left(\bmod \widetilde{\mathcal{I}}_{\varepsilon}\right), \\
S T^{-1} & =\varepsilon S+r_{2} S T^{-1} \\
& \equiv \varepsilon S \quad\left(\bmod \widetilde{\mathcal{I}}_{\varepsilon}\right), \\
T S & =2 \varepsilon I+2 S-T^{-1} S+r_{1} S \\
& \equiv 2 \varepsilon I+2 S-T^{-1} S \quad\left(\bmod \widetilde{\mathcal{I}}_{\varepsilon}\right) \\
& =2 \varepsilon I+2 S-\varepsilon T+\varepsilon r_{2} T \\
& \equiv 2 \varepsilon I+2 S-\varepsilon T \quad\left(\bmod \widetilde{\mathcal{I}}_{\varepsilon}\right), \\
T^{-1} & =\varepsilon T S-\varepsilon r_{2} T S \\
& \equiv \varepsilon T S \equiv 2 I+2 \varepsilon S-T \quad\left(\bmod \widetilde{\mathcal{I}}_{\varepsilon}\right), \quad \text { and } \\
T^{2} & =2 T-I+2 \varepsilon S T+r_{1} T \\
& \equiv 2 T-I+2 \varepsilon S T \quad\left(\bmod \widetilde{\mathcal{I}}_{\varepsilon}\right) \\
& \equiv 2 T-I+2 S \quad\left(\bmod \widetilde{\mathcal{I}}_{\varepsilon}\right) .
\end{aligned}
\]
Using these relations, we can reduce any \(\gamma \in \bar{\Gamma}\) (and therefore any \(r \in R\) ) to a linear combination of \(I, S\), and \(T\) modulo \(\widetilde{\mathcal{I}}_{\varepsilon}\), by starting from the left of the reduced word representing \(\gamma\). \(\square\)

\section*{4. Solutions of functional equations and modular form kernels}
4.1. The action of \(R\) on holomorphic functions and integral kernels. We begin by recalling a commonly used class of functions on the upper half-plane \(\mathbb{H}\), which appears in the literature dating at least as far back as 1974 in work of Knopp [31]: those satisfying a bound of the form
\[
|F(\tau)| \leq \alpha\left(\operatorname{Im}(\tau)^{-\beta}+|\tau|^{\gamma}\right)
\]
for some \(\alpha, \beta, \gamma \geq 0\). Such a bound has already appeared in part (3) of Theorem 3.1, and it is satisfied by any power series in \(e^{\pi i \tau}\) whose coefficients
grow more slowly than some polynomial (e.g., the classical modular forms \(E_{k}\) and theta functions from Section 2.1). Conversely, the boundedness condition in the definition of modular form is automatic for functions satisfying (4.1).

Recall also that a function \(F\) has moderate growth on the symmetric space \(\mathbb{H}\) if
\[
|F(g \cdot i)| \leq C\|g\|^{N}
\]
for some \(C, N \geq 0\), where \(g \cdot i=\frac{a i+b}{c i+d}\) denotes the action of \(g=\left(\begin{array}{cc}a & b \\ c & d\end{array}\right) \in \operatorname{SL}_{2}(\mathbb{R})\) on \(i \in \mathbb{H}\) (with \(i^{2}=-1\) ) and \(\|\cdot\|\) is some fixed matrix norm on \(\operatorname{SL}_{2}(\mathbb{R})\), such as the Frobenius norm. This notion is independent of the choice of matrix norm.

In fact, moderate growth is equivalent to (4.1). First, note that the notion of moderate growth does not depend on the choice of \(g\) : if \(g \cdot i=g^{\prime} \cdot i\) with \(g, g^{\prime} \in \operatorname{SL}_{2}(\mathbb{R})\), then \(g^{-1} g^{\prime} \in \operatorname{SO}_{2}(\mathbb{R})\) and hence \(\|g\|_{\text {Frob }}=\left\|g^{\prime}\right\|_{\text {Frob }}\). Now to see the equivalence between the two bounds, write \(\tau=x+i y\) and let \(g_{\tau}=y^{-1 / 2}\left(\begin{array}{cc}y & x \\ 0 & 1\end{array}\right)\). Then \(g_{\tau} \cdot i=\tau\) and
\[
\begin{aligned}
\left\|g_{\tau}\right\|_{\text {Frob }}^{2} & =y^{-1}+y^{-1}\left(x^{2}+y^{2}\right) \\
& \leq y^{-1}+\left(y^{-2}+\left(x^{2}+y^{2}\right)^{2}\right) / 2 \\
& =O\left(y^{-2}+\left(x^{2}+y^{2}\right)^{2}\right) .
\end{aligned}
\]
Thus, moderate growth implies (4.1). For the other direction, we must bound \(y^{-1}\) and \(x^{2}+y^{2}\) by polynomials in \(\left\|g_{\tau}\right\|_{\text {Frob }}^{2}\). To do so, we note that
\[
y^{-1} \leq \frac{1+x^{2}+y^{2}}{y}=\left\|g_{\tau}\right\|_{\text {Frob }}^{2} \quad \text { and } \quad y^{2} \leq\left(\frac{1+x^{2}+y^{2}}{y}\right)^{2}=\left\|g_{\tau}\right\|_{\text {Frob }}^{4},
\]
and hence
\[
x^{2}+y^{2}=y \frac{x^{2}+y^{2}}{y} \leq \frac{1}{2}\left(y^{2}+\frac{\left(x^{2}+y^{2}\right)^{2}}{y^{2}}\right) \leq\left\|g_{\tau}\right\|_{\text {Frob }}^{4},
\]
as desired.
When \(\mathcal{S}\) is a subset of \(\mathbb{H}\), we accordingly use the term moderate growth on \(\mathcal{S}\) to describe functions satisfying the bound (4.1) for \(\tau \in \mathcal{S}\). Following Knopp's notation, let
\[
\mathcal{P}=\{F: \mathbb{H} \rightarrow \mathbb{C}: F \text { is holomorphic and satisfies (4.1) for all } \tau \in \mathbb{H}\}
\]
denote the space of holomorphic functions having moderate growth on the full upper half-plane. In terms of the unit disk model of the hyperbolic plane, \(\mathcal{P}\) corresponds to holomorphic functions on \(\{z \in \mathbb{C}:|z|<1\}\) that are bounded in absolute value by \(C(1-|z|)^{-N}\) for some constants \(C, N \geq 0\).

Lemma 4.1. Let \(F\) be a holomorphic function on \(\mathbb{H}\), and \(\mathcal{S} \subseteq \mathbb{H}\). If
\[
|F(g \cdot i)| \leq C\|g\|_{\mathrm{Frob}}^{N}
\]
for all \(g \in \operatorname{SL}_{2}(\mathbb{R})\) such that \(g \cdot i \in \mathcal{S}\), then
\[
\left|\left(\left.F\right|_{k} \gamma\right)(g \cdot i)\right| \leq C\|\gamma\|_{\text {Frob }}^{N+|k|}\|g\|_{\text {Frob }}^{N+2|k|}
\]
for all \(\gamma, g \in \operatorname{SL}_{2}(\mathbb{R})\) such that \(g \cdot i \in \gamma^{-1} \mathcal{S}\).
In particular, \(\mathcal{P}\) is preserved by the slash operation (2.1). It is consequently a representation space for \(\mathrm{SL}_{2}(\mathbb{Z})\), and for \(\mathrm{PSL}_{2}(\mathbb{Z})\) and thus \(R=\mathbb{C}\left[\mathrm{PSL}_{2}(\mathbb{Z})\right]\) when \(k\) is even (so that \(\pm \gamma\) act the same for \(\gamma \in \mathrm{SL}_{2}(\mathbb{Z})\); see [8, Section 1.1.6]).

Proof. The factor of automorphy \(j(g, z)=c z+d\) for a matrix \(g=\left(\begin{array}{cc}a & b \\ c & d\end{array}\right) \in\) \(\mathrm{SL}_{2}(\mathbb{R})\) and point \(z \in \mathbb{H}\) satisfies the bounds \(\|g\|_{\text {Frob }}^{-1} \leq|j(g, i)| \leq\|g\|_{\text {Frob }}\). The upper bound is trivial, while the lower bound follows from \(\|g\|_{\text {Frob }}^{2}>a^{2}+b^{2} \geq\) \(\left(c^{2}+d^{2}\right)^{-1}\), where the last inequality \(\left(a^{2}+b^{2}\right)\left(c^{2}+d^{2}\right) \geq 1=(a d-b c)^{2}\) is itself a consequence of the Cauchy-Schwarz inequality. Note that the same inequality also shows that \(\|g\|_{\text {Frob }} \geq \sqrt{2}\). Let \(g_{\tau}\) be some element of \(\operatorname{SL}_{2}(\mathbb{R})\) for which \(g_{\tau} \cdot i=\tau\). The identity \(j\left(g_{1} g_{2}, z\right)=j\left(g_{1}, g_{2} z\right) j\left(g_{2}, z\right)\) shows that \(j(\gamma, \tau)=j\left(\gamma g_{\tau}, i\right) / j\left(g_{\tau}, i\right)\), and thus
\[
|j(\gamma, \tau)|,|j(\gamma, \tau)|^{-1} \leq\left\|g_{\tau}\right\|_{\text {Frob }}\left\|\gamma g_{\tau}\right\|_{\text {Frob }} \leq\|\gamma\|_{\text {Frob }}\left\|g_{\tau}\right\|_{\text {Frob }}^{2}
\]
for all \(\gamma \in \mathrm{SL}_{2}(\mathbb{R})\) and \(\tau \in \mathbb{H}\). Now the desired bound follows from the definition
\[
\left(\left.F\right|_{k} \gamma\right)(z)=j(\gamma, z)^{-k} F(\gamma \cdot z)
\]
of the slash operation. \(\square\)

We now algebraically reformulate the system (3.11) in terms of this action on \(\mathcal{P}\). For simplicity we assume \(d\) is a multiple of 4, so that \(\operatorname{PSL}_{2}(\mathbb{Z})\) can act with weight \(d / 2\). Then if we let \(\widetilde{F}=\left.i^{-d / 2}\left(e^{\pi i \tau|x|^{2}}-F\right)\right|_{d / 2} ^{\tau} S\), system (3.11) becomes
\[
\left.F\right|_{d / 2} ^{\tau}(T-I)^{2}=0 \quad \text { and }\left.\quad F\right|_{d / 2} ^{\tau} S(T-I)^{2}=\left.e^{\pi i \tau|x|^{2}}\right|_{d / 2} ^{\tau} S(T-I)^{2} .
\]
Since \(\mathcal{I}=(T-I)^{2} \cdot R+S(T-I)^{2} \cdot R\), these equations govern the slash operator action of \(\mathcal{I}\) on \(F\) in the \(\tau\) variable. After we solve for \(F\) in this section, bounds on \(F\) (e.g., to show membership in \(\mathcal{P}\) ) will be shown in Section 5. Let
\[
\mathcal{D}=\left\{z \in \mathbb{H}: \operatorname{Re}(z) \in(-1,1),\left|z-\frac{1}{2}\right|>\frac{1}{2},\left|z+\frac{1}{2}\right|>\frac{1}{2}\right\}
\]
and
\[
\mathcal{F}=\{z \in \mathbb{H}: \operatorname{Re}(z) \in(0,1),|z|>1,|z-1|>1\}
\]
be the fundamental domains for \(\Gamma(2)\) and \(\operatorname{SL}_{2}(\mathbb{Z})\), respectively, which are shown in Figure 4.1 and satisfy
\[
\overline{\mathcal{D}}=\overline{\mathcal{F} \cup T^{-1} \mathcal{F} \cup S T S \mathcal{F} \cup S \mathcal{F} \cup S T^{-1} \mathcal{F} \cup T S \mathcal{F}} .
\]
The following proposition shows that functions with symmetry properties generalizing (4.5) are determined by their behavior on the closure \(\overline{\mathcal{D}}\) of \(\mathcal{D}\) in \(\mathbb{H}\).

\begin{figure}
\includegraphics[alt={},max width=\textwidth]{https://cdn.mathpix.com/cropped/09e838ae-4a79-406d-bc21-4d249ad811be-046.jpg?height=838&width=1193&top_left_y=413&top_left_x=461}
\captionsetup{labelformat=empty}
\caption{Figure 4.1. The fundamental domain \(\mathcal{D}\) for \(\Gamma(2)\) defined in (4.6) is shaded, with the fundamental domain \(\mathcal{F}\) for \(\operatorname{SL}_{2}(\mathbb{Z})\) defined in (4.7) shaded darker (note that \(\mathcal{F} \subseteq \mathcal{D}\) ). The six marked points in the interior of \(\mathcal{D}\) are the images of a point \(\tau \in \mathcal{F}\).}
\end{figure}

Proposition 4.2. Let \(k\) be an even integer, and let \(h_{1}, h_{2}: \mathbb{H} \rightarrow \mathbb{C}\) be continuous functions. Then the following hold:
\begin{itemize}
\item[(1)] (Analytic continuation) Suppose \(h_{1}\) and \(h_{2}\) are holomorphic. Let \(\mathcal{O} \subseteq \mathbb{H}\) denote an open neighborhood of \(\overline{\mathcal{D}}\), and let \(f: \mathcal{O} \rightarrow \mathbb{C}\) be a holomorphic function satisfying the transformation laws
\end{itemize}
\[
\left.f\right|_{k}(T-I)^{2}=h_{1} \quad \text { and }\left.\quad f\right|_{k} S(T-I)^{2}=h_{2}
\]
whenever both sides are defined (that is, on \(\mathcal{O} \cap T^{-1} \mathcal{O} \cap T^{-2} \mathcal{O}\) for the first equation, and on \(S \mathcal{O} \cap T^{-1} S \mathcal{O} \cap T^{-2} S \mathcal{O}\) for the second equation). Then \(f\) extends to a holomorphic function on \(\mathbb{H}\) satisfying (4.9).
\begin{itemize}
\item[(2)] (Propagation of the moderate growth bound) Suppose \(f: \mathbb{H} \rightarrow \mathbb{C}\) is a continuous function that satisfies the transformation laws (4.9) on \(\mathbb{H}\) and grows moderately on \(\mathcal{D}\); i.e., there exist nonnegative constants \(C_{f}\) and \(N_{f}\) such that
\end{itemize}
\[
|f(g \cdot i)| \leq C_{f}\|g\|_{\text {Frob }}^{N_{f}}
\]
for \(g \cdot i \in \mathcal{D}\) (see (4.2)). Suppose also that \(h_{1}\) and \(h_{2}\) have moderate growth, and let \(C_{h_{1}}, C_{h_{2}}, N_{h_{1}}\), and \(N_{h_{2}}\) be nonnegative constants such
that
\[
\left|h_{1}(g \cdot i)\right| \leq C_{h_{1}}\|g\|_{\text {Frob }}^{N_{h_{1}}} \quad \text { and } \quad\left|h_{2}(g \cdot i)\right| \leq C_{h_{2}}\|g\|_{\text {Frob }}^{N_{h_{2}}}
\]
for \(g \in \operatorname{SL}_{2}(\mathbb{R})\). Then \(f\) has the following moderate growth bound on all of \(\mathbb{H}\) : for some constants \(C, N \geq 0\) depending only on \(N_{f}, N_{h_{1}}, N_{h_{2}}\), and \(k\),
\[
|f(g \cdot i)| \leq C\left(C_{f}+C_{h_{1}}+C_{h_{2}}\right)\|g\|_{\text {Frob }}^{N}
\]
for \(g \in \operatorname{SL}_{2}(\mathbb{R})\). In particular, if \(f, h_{1}\), and \(h_{2}\) are all holomorphic, then \(f \in \mathcal{P}\).

The fact that the bound (4.12) depends linearly on \(C_{f}, C_{h_{1}}\), and \(C_{h_{2}}\) will be used to obtain uniform moderate growth bounds in Section 5.

Proof. For expositional reasons we begin with the proof of part (2). When we refer to a "constant" in this proof, we mean that it can depend only on \(N_{f}, N_{h_{1}}, N_{h_{2}}\), and \(k\), and not on \(C_{f}, C_{h_{1}}\), or \(C_{h_{2}}\). By increasing the exponents if necessary, we may assume \(N_{h_{1}}=N_{h_{2}}=N_{f}\). Since \(f\) is continuous the moderate growth bound (4.10) holds over the closure \(\overline{\mathcal{D}}\). Recall the matrices \(M_{i} \in \operatorname{SL}_{2}(\mathbb{Z})\) from (3.16):
\[
\left(M_{1}, M_{2}, M_{3}, M_{4}, M_{5}, M_{6}\right)=(I, T, T S, S, S T, S T S) .
\]
It follows from the assumptions and (4.8) that (4.10) holds on \(M_{1} \mathcal{F}=\mathcal{F}\), \(M_{3} \mathcal{F}=T S \mathcal{F}, M_{4} \mathcal{F}=S \mathcal{F}\), and \(M_{6} \mathcal{F}=S T S \mathcal{F}\) (i.e., whenever \(g \cdot i\) is in these sets). Our first step is to check such an inequality on \(M_{2} \mathcal{F}=T \mathcal{F}\) and \(M_{5} \mathcal{F}=S T \mathcal{F}\).

We can analyze the growth of \(f\) on \(T \mathcal{F}\) as follows, using \(f\) 's moderate growth on \(\mathcal{F} \cup T^{-1} \mathcal{F} \subseteq \mathcal{D}\) and the functional equations (4.9). By Lemma 4.1, the moderate growth of \(f\) on \(T^{-1} \mathcal{F}\) implies that \(\left.f\right|_{k} T^{-1}\) has moderate growth on \(\mathcal{F}\), with suitably adjusted constants as in the lemma, and the moderate growth of \(h_{1}\) from (4.11) implies that \(\left.h_{1}\right|_{k} T^{-1}\) also has moderate growth. Now we write \(\left.f\right|_{k} T=\left.f\right|_{k}\left(2 I-T^{-1}\right)+\left.h_{1}\right|_{k} T^{-1}\) by (4.9), to deduce that \(\left.f\right|_{k} T\) has moderate growth on \(\mathcal{F}\); hence \(f\) has moderate growth on \(T \mathcal{F}\) by Lemma 4.1 again. Written out more explicitly, \(|f(g \cdot i)| \leq\left(c_{1} C_{f}+c_{2} C_{h_{1}}\right)\|g\|_{\text {Frob }}^{N_{f}+4|k|}\) on \(M_{2} \mathcal{F}=T \mathcal{F}\), for some constants \(c_{1}, c_{2}>0\). Likewise, the moderate growth on \(S \mathcal{F}\) and \(S T^{-1} \mathcal{F}\) implies a bound of the form \(|f(g \cdot i)| \leq\left(c_{1}^{\prime} C_{f}+c_{2}^{\prime} C_{h_{2}}\right)\|g\|_{\text {Frob }}^{N_{f}+4|k|}\) on \(M_{5} \mathcal{F}=\left(S T^{2}\right) T^{-1} \mathcal{F}=S T \mathcal{F}\), for some constants \(c_{1}^{\prime}, c_{2}^{\prime}>0\). Thus, by Lemma 4.1, there exist constants \(C_{1}, N_{1} \geq 0\) such that
\[
\left|\left(\left.f\right|_{k} M_{j}\right)(g \cdot i)\right| \leq C_{1}\left(C_{f}+C_{h_{1}}+C_{h_{2}}\right)\|g\|_{\text {Frob }}^{N_{1}}
\]
for \(g \cdot i \in \overline{\mathcal{F}}\) and each \(j \leq 6\).
For \(\tau \in \mathbb{H}\) choose \(\gamma=\left(\begin{array}{cc}a & b \\ c & d\end{array}\right) \in \operatorname{SL}_{2}(\mathbb{Z})\) such that \(w:=\gamma^{-1} \cdot \tau \in \overline{\mathcal{F}}\). Consider (3.19) with \(r=\gamma\), so that \(\gamma=I \cdot \gamma\) is the first entry of \(\sigma(\gamma) \vec{M}+(T-I)^{2}\).
\(\vec{N}_{1}(\gamma)+S(T-I)^{2} \cdot \vec{N}_{2}(\gamma)\). We next bound \(\left(\left.f\right|_{k} \gamma\right)(w)\) by expanding it according to this last decomposition. Write the matrix entries of \(\sigma(\gamma)\) as \(\sigma(\gamma)_{i j}\), and the first vector entries of \(\vec{N}_{1}(\gamma)\) and \(\vec{N}_{2}(\gamma)\) as \(\sum_{\delta \in \operatorname{PSL}_{2}(\mathbb{Z})} n_{\delta} \delta\) and \(\sum_{\delta \in \operatorname{PSL}_{2}(\mathbb{Z})} n_{\delta}^{\prime} \delta\), respectively (bounds on these quantities are given in Lemmas 3.3 and 3.10). Let \(g_{\tau}\) and \(g_{w}=\gamma^{-1} g_{\tau}\) be matrices in \(\operatorname{SL}_{2}(\mathbb{R})\) which map \(i\) to \(\tau\) and \(w\), respectively. Then
\[
\begin{aligned}
(c w+d)^{-k} f(\tau)= & \left(\left.f\right|_{k} \gamma\right)\left(g_{w} \cdot i\right) \\
= & \sum_{j \leq 6} \sigma(\gamma)_{1 j}\left(\left.f\right|_{k} M_{j}\right)\left(g_{w} \cdot i\right) \\
& +\sum_{\delta \in \mathrm{PSL}_{2}(\mathbb{Z})}\left(n_{\delta}\left(\left.h_{1}\right|_{k} \delta\right)\left(g_{w} \cdot i\right)+n_{\delta}^{\prime}\left(\left.h_{2}\right|_{k} \delta\right)\left(g_{w} \cdot i\right)\right) .
\end{aligned}
\]
Invoking (4.10) and (4.11), along with Lemma 4.1 and (4.13), yields the bound
\[
\begin{aligned}
\left|(c w+d)^{-k} f(\tau)\right| \leq C_{2}\left(C_{f}+C_{h_{1}}+C_{h_{2}}\right) & \left(\sum_{j \leq 6}\left|\sigma(\gamma)_{1 j}\right|\left\|g_{w}\right\|_{\text {Frob }}^{N_{2}}\right. \\
& \left.+\sum_{\delta}\left(\left|n_{\delta}\right|+\left|n_{\delta}^{\prime}\right|\right)\|\delta\|_{\text {Frob }}^{N_{2}}\left\|g_{w}\right\|_{\text {Frob }}^{N_{2}}\right)
\end{aligned}
\]
for some constants \(C_{2}, N_{2} \geq 0\). The estimates from Lemmas 3.3 and 3.10 show that the sums are at most \(C_{3}\|\gamma\|_{\text {Frob }}^{N_{3}}\left\|g_{w}\right\|_{\text {Frob }}^{N_{3}}\) for some constants \(C_{3}, N_{3} \geq 0\). The factor of automorphy \(c w+d=j(\gamma, w)\) has a bound of the same form in (4.4), and thus
\[
|f(\tau)| \leq C_{4}\left(C_{f}+C_{h_{1}}+C_{h_{2}}\right)\|\gamma\|_{\text {Frob }}^{N_{4}}\left\|g_{w}\right\|_{\text {Frob }}^{N_{4}}
\]
for some constants \(C_{4}, N_{4} \geq 0\).
We now claim that for \(z\) in the standard "keyhole" fundamental domain \(\left\{z \in \mathbb{H}:|z| \geq 1,-\frac{1}{2} \leq \operatorname{Re}(z) \leq \frac{1}{2}\right\}\),
\[
\left\|g_{z}\right\|_{\text {Frob }} \leq\left\|\delta g_{z}\right\|_{\text {Frob }}
\]
for all \(\delta \in \mathrm{SL}_{2}(\mathbb{Z})\), where \(g_{z}\) is some matrix in \(\mathrm{SL}_{2}(\mathbb{R})\) with \(g_{z} \cdot i=z\) (this defines \(g_{z}\) uniquely up to right multiplication by an element of \(\mathrm{SO}_{2}(\mathbb{R})\), so the quantities on both sides of inequality are independent of such a choice). Indeed, writing \(z=x+i y\) and \(\delta=\left(\begin{array}{cc}p & q \\ r & s\end{array}\right)\), we may take \(g_{z}=y^{-1 / 2}\left(\begin{array}{cc}y & x \\ 0 & 1\end{array}\right)\), compute the norms squared, and reduce the claim to showing that
\[
\left(x^{2}+y^{2}-1\right)\left(p^{2}+r^{2}-1\right)+p^{2}+q^{2}+r^{2}+s^{2}+2 x(p q+r s)-2 \geq 0
\]
for all \(\delta \in \mathrm{SL}_{2}(\mathbb{Z})\). Using the defining inequalities on \(z\), the expression on the left is at least \(p^{2}-|p q|+q^{2}+r^{2}-|r s|+s^{2}-2\), which is nonnegative because the rows of \(\delta\) are nonzero and the integral quadratic form \(m^{2}-m n+n^{2}\) takes positive integer values on integer pairs \((m, n) \neq(0,0)\).

Half of the fundamental domain \(\mathcal{F}\) lies in the keyhole fundamental domain, while the other half lies in its translate by \(T\). Therefore (4.15) and the submultiplicativity of the Frobenius norm imply that there exists a positive constant \(C^{\prime \prime}\) such that
\[
\left\|g_{w}\right\|_{\text {Frob }} \leq C^{\prime \prime}\left\|\delta g_{w}\right\|_{\text {Frob }}
\]
for all \(\delta \in \mathrm{SL}_{2}(\mathbb{Z})\). (Specifically, if \(w\) is not in the keyhole fundamental domain, then \(g_{w}=T g_{z}\) with \(z\) in it. In that case \(\left\|\delta g_{w}\right\|_{\text {Frob }}=\left\|\delta T g_{z}\right\|_{\text {Frob }} \geq\left\|g_{z}\right\|_{\text {Frob }} \geq\) \(\|T\|_{\text {Frob }}^{-1}\left\|g_{w}\right\|_{\text {Frob }}\), so we can take \(C^{\prime \prime}=\|T\|_{\text {Frob }}=\sqrt{3}\).) Now we can use the inequality
\[
\|\gamma\|_{\text {Frob }} \leq\left\|g_{\tau}\right\|_{\text {Frob }}\left\|g_{w}^{-1}\right\|_{\text {Frob }}=\left\|g_{\tau}\right\|_{\text {Frob }}\left\|g_{w}\right\|_{\text {Frob }} \leq C^{\prime \prime}\left\|g_{\tau}\right\|_{\text {Frob }}^{2}
\]
(the second step using the fact \(\left\|g_{w}\right\|_{\text {Frob }}=\left\|g_{w}^{-1}\right\|_{\text {Frob }}\) for \(g_{w} \in \operatorname{SL}_{2}(\mathbb{R})\) ) to deduce that
\[
\begin{aligned}
|f(\tau)| & \leq C_{4}\left(C_{f}+C_{h_{1}}+C_{h_{2}}\right)\|\gamma\|_{\text {Frob }}^{N_{4}}\left\|g_{w}\right\|_{\text {Frob }}^{N_{4}} \\
& \leq C_{4}\left(C_{f}+C_{h_{1}}+C_{h_{2}}\right)\left(C^{\prime \prime}\right)^{N_{4}}\left\|g_{\tau}\right\|_{\text {Frob }}^{3 N_{4}},
\end{aligned}
\]
which completes the proof of part (2).
We now turn to the proof of part (1), which shares similar ingredients but instead works with a different basis for \(R / \mathcal{I}\), namely the entries of the column vector
\[
\vec{M}^{\prime}=\left(M_{1}^{\prime}, M_{2}^{\prime}, M_{3}^{\prime}, M_{4}^{\prime}, M_{5}^{\prime}, M_{6}^{\prime}\right)=\left(I, T^{-1}, S T S, S, S T^{-1}, T S\right)
\]
coming from (4.8) (i.e., specifying the translates of \(\mathcal{F}\) that tile \(\mathcal{D}\) ). Checking that \(\overrightarrow{M^{\prime}}\) consists of a basis amounts to observing that \(T^{-1} \equiv 2 I-T(\bmod \mathcal{I})\) and \(S T^{-1} \equiv 2 S-S T(\bmod \mathcal{I})\).

As was the case in (3.19), there exist a representation \(\sigma^{\prime}: \operatorname{PSL}_{2}(\mathbb{Z}) \rightarrow\) \(\operatorname{GL}_{6}(\mathbb{Z})\) and maps \(\vec{N}_{i}^{\prime}: \operatorname{PSL}_{2}(\mathbb{Z}) \rightarrow R^{6}\) such that
\[
\vec{M}^{\prime} \cdot \gamma=\sigma^{\prime}(\gamma) \vec{M}^{\prime}+(T-I)^{2} \cdot \vec{N}_{1}^{\prime}(\gamma)+S(T-I)^{2} \cdot \vec{N}_{2}^{\prime}(\gamma)
\]
for all \(\gamma \in \operatorname{PSL}_{2}(\mathbb{Z})\), and such that these maps satisfy the analogous cocycle relation to (3.20). In particular, \(\vec{M}^{\prime}\) is an integral change of basis from \(\vec{M}\) modulo \(\mathcal{I}^{6}\), and thus \(\sigma^{\prime}\) is the corresponding conjugate of \(\sigma\).

By shrinking \(\mathcal{O}\) if necessary, we assume that its only \(\Gamma(2)\)-translates which intersect it are \(T^{2} \mathcal{O}, T^{-2} \mathcal{O}, S T^{2} S \mathcal{O}\), and \(S T^{-2} S \mathcal{O}\) (coming from the boundaries of \(\mathcal{D}\) ). There exists an open neighborhood \(\mathcal{O}_{\mathcal{F}}\) of \(\overline{\mathcal{F}}\) such that \(\bigcup_{j \leq 6} M_{j}^{\prime} \mathcal{O}_{\mathcal{F}} \subseteq \mathcal{O}\); in particular, \(\left.f\right|_{k} M_{j}^{\prime}\) is defined on \(\mathcal{O}_{\mathcal{F}}\) for each \(j \leq 6\). By shrinking \(\mathcal{O}_{\mathcal{F}}\) if necessary, we may assume that \(\gamma \mathcal{O}_{\mathcal{F}}\) intersects \(\mathcal{O}_{\mathcal{F}}\) with \(\gamma \in \operatorname{PSL}_{2}(\mathbb{Z})\) only when \(\gamma \overline{\mathcal{F}}\) and \(\overline{\mathcal{F}}\) share a boundary point. Accordingly, let
\[
\begin{aligned}
\Omega & =\left\{\omega \in \operatorname{PSL}_{2}(\mathbb{Z}): \omega \mathcal{O}_{\mathcal{F}} \cap \mathcal{O}_{\mathcal{F}} \neq \emptyset\right\} \\
& =\left\{S, T, T^{-1}, S T^{-1}, T S, T S T^{-1}\right\} .
\end{aligned}
\]

