Consider a pair \(\tau, \tau^{\prime} \in \mathcal{O}_{\mathcal{F}}\) such that \(\tau^{\prime}=\omega \tau\) for some \(\omega \in \Omega\). We claim for each \(i \leq 6\) that
\[
\begin{aligned}
\left(\left.f\right|_{k} M_{i}^{\prime} \omega\right)(\tau)= & \sum_{j \leq 6} \sigma_{i j}^{\prime}(\omega)\left(\left.f\right|_{k} M_{j}^{\prime}\right)(\tau) \\
& +\left(\left.h_{1}\right|_{k} N_{1 i}^{\prime}(\omega)\right)(\tau)+\left(\left.h_{2}\right|_{k} N_{2 i}^{\prime}(\omega)\right)(\tau),
\end{aligned}
\]
where \(\sigma_{i j}^{\prime}(\omega)\) denote the matrix entries of \(\sigma^{\prime}(\omega)\), and \(N_{1 i}^{\prime}(\omega)\) and \(N_{2 i}^{\prime}(\omega)\) denote the vector entries of \(\vec{N}_{1}^{\prime}(\omega)\) and \(\vec{N}_{2}^{\prime}(\omega)\), respectively. This claim would follow immediately from (4.16) if we knew we could apply the functional equations (4.9), and so all we must do is to verify the hypotheses of (4.9), namely that \(\gamma \tau \in \mathcal{O} \cap T^{-1} \mathcal{O} \cap T^{-2} \mathcal{O}\) for every term \(\gamma\) that occurs in \(N_{1 i}^{\prime}(\omega)\), and \(\gamma \tau \in S \mathcal{O} \cap T^{-1} S \mathcal{O} \cap T^{-2} S \mathcal{O}\) for every term \(\gamma\) in \(N_{2 i}^{\prime}(\omega)\). To begin, we write (4.16) as
\[
M_{i}^{\prime} \omega-\sum_{j \leq 6} \sigma_{i j}^{\prime}(\omega) M_{j}^{\prime}=(T-I)^{2} N_{1 i}^{\prime}(\omega)+S(T-I)^{2} N_{2 i}^{\prime}(\omega) .
\]
Similarly to (3.17), it is straightforward to check for each possible choice of \(i\) and \(\omega\) that either \(N_{1 i}^{\prime}(\omega)=N_{2 i}^{\prime}(\omega)=0\), in which case the hypotheses of (4.9) hold vacuously and (4.17) follows, or one of \(N_{1 i}^{\prime}(\omega)\) and \(N_{2 i}^{\prime}(\omega)\) is zero and the other is a group element \(\gamma \in \operatorname{PSL}_{2}(\mathbb{Z})\). In other words, the right side of (4.18) is of the form \((T-I)^{2} \gamma\) or \(S(T-I)^{2} \gamma\) with \(\gamma \in \operatorname{PSL}_{2}(\mathbb{Z})\) whenever is it nonzero. Since \(M_{i}^{\prime} \omega \tau=M_{i}^{\prime} \tau^{\prime} \in \mathcal{O}\) and \(M_{j}^{\prime} \tau \in \mathcal{O}\) for all \(i\) and \(j\), all the terms on the left side of (4.18) map \(\tau\) to points in \(\mathcal{O}\); therefore \(\tau\) is mapped to \(\mathcal{O}\) by all of \(T^{2} \gamma, T \gamma, \gamma\) or \(S T^{2} \gamma, S T \gamma, S \gamma\) (depending on which form the right side has). This assertion is the hypothesis needed for (4.9) to apply at the point \(\gamma \tau\), and (4.17) follows by applying the slash operator to \(f\).

Having shown (4.17), we now extend \(f\) to arbitrary \(w \in \mathbb{H}\) by imitating (4.14) (but with slightly different notation). Namely, we write \(w\) as \(\gamma \tau\) with \(\tau \in \mathcal{O}_{\mathcal{F}}\) and \(\gamma \in \operatorname{PSL}_{2}(\mathbb{Z})\), and we define \(f(w)\) by
\[
\begin{aligned}
j(\gamma, \tau)^{-k} f(w) & =\left(\left.f\right|_{k} \gamma\right)(\tau) \\
& =\sum_{j \leq 6} \sigma_{1 j}^{\prime}(\gamma)\left(\left.f\right|_{k} M_{j}^{\prime}\right)(\tau)+\left(\left.h_{1}\right|_{k} N_{11}^{\prime}(\gamma)\right)(\tau)+\left(\left.h_{2}\right|_{k} N_{21}^{\prime}(\gamma)\right)(\tau),
\end{aligned}
\]
where as usual \(j(\gamma, \tau)\) is the factor of automorphy from (2.2). That \(f(w)\) is well defined follows from (4.17) and the cocycle relation for \(\sigma^{\prime}, \vec{N}_{1}^{\prime}\), and \(\vec{N}_{2}^{\prime}\) analogous to (3.20). Specifically, suppose that \(w=\gamma \tau=\gamma^{\prime} \tau^{\prime}\), with \(\tau, \tau^{\prime} \in \mathcal{O}_{\mathcal{F}}\) and \(\gamma, \gamma^{\prime} \in \operatorname{PSL}_{2}(\mathbb{Z})\). Then \(\tau^{\prime}=\omega \tau\) for some \(\omega \in \Omega\), and hence \(\gamma=\gamma^{\prime} \omega\). Starting with the definition of \(j(\gamma, \tau)^{-k} f(w)\) given above, we expand the right
side using \(\sigma^{\prime}(\gamma)=\sigma^{\prime}\left(\gamma^{\prime}\right) \sigma^{\prime}(\omega)\) and the cocycle relations to obtain
\[
\begin{aligned}
& \sum_{i \leq 6} \sigma_{1 i}^{\prime}\left(\gamma^{\prime}\right)\left(\sum_{j \leq 6} \sigma_{i j}^{\prime}(\omega)\left(\left.f\right|_{k} M_{j}^{\prime}\right)(\tau)+\left(\left.h_{1}\right|_{k} N_{1 i}^{\prime}(\omega)\right)(\tau)+\left(\left.h_{2}\right|_{k} N_{2 i}^{\prime}(\omega)\right)(\tau)\right) \\
& +\left(\left.h_{1}\right|_{k} N_{11}^{\prime}\left(\gamma^{\prime}\right) \omega\right)(\tau)+\left(\left.h_{2}\right|_{k} N_{21}^{\prime}\left(\gamma^{\prime}\right) \omega\right)(\tau) .
\end{aligned}
\]
Applying (4.17) to the expression in parentheses shows that \(j(\gamma, \tau)^{-k} f(w)\) equals
\[
\sum_{i \leq 6} \sigma_{1 i}^{\prime}\left(\gamma^{\prime}\right)\left(\left.f\right|_{k} M_{i}^{\prime} \omega\right)(\tau)+\left(\left.h_{1}\right|_{k} N_{11}^{\prime}\left(\gamma^{\prime}\right) \omega\right)(\tau)+\left(\left.h_{2}\right|_{k} N_{21}^{\prime}\left(\gamma^{\prime}\right) \omega\right)(\tau),
\]
or equivalently
\[
j(\omega, \tau)^{-k}\left(\sum_{i} \sigma_{1 i}^{\prime}\left(\gamma^{\prime}\right)\left(\left.f\right|_{k} M_{i}^{\prime}\right)+\left(\left.h_{1}\right|_{k} N_{1 i}^{\prime}\left(\gamma^{\prime}\right)\right)+\left(\left.h_{2}\right|_{k} N_{2 i}^{\prime}\left(\gamma^{\prime}\right)\right)\right)(\omega \tau)
\]
by the definition of the slash operator \(\left.\right|_{k} \omega\). Finally, using \(\omega \tau=\tau^{\prime}\) and \(j(\gamma, \tau)=\) \(j\left(\gamma^{\prime}, \tau^{\prime}\right) j(\omega, \tau)\) yields
\[
j\left(\gamma^{\prime}, \tau^{\prime}\right)^{-k} f(w)=\sum_{i} \sigma_{1 i}^{\prime}\left(\gamma^{\prime}\right)\left(\left.f\right|_{k} M_{i}^{\prime}\right)\left(\tau^{\prime}\right)+\left(\left.h_{1}\right|_{k} N_{1 i}^{\prime}\left(\gamma^{\prime}\right)\right)\left(\tau^{\prime}\right)+\left(\left.h_{2}\right|_{k} N_{2 i}^{\prime}\left(\gamma^{\prime}\right)\right)\left(\tau^{\prime}\right),
\]
which is the definition of \(f(w)\) as we would obtain by using \(\tau^{\prime}\) and \(\gamma^{\prime}\). Therefore \(f(w)\) is well defined.

We have now defined a holomorphic function on \(\mathbb{H}\) agreeing with \(f\) on the open neighborhood \(\bigcup_{i \leq 6} M_{j}^{\prime} \mathcal{O}_{\mathcal{F}}\) of \(\mathcal{D}\) (and thus also the original neighborhood \(\mathcal{O}\) ). Since the holomorphic identity (4.9) holds for the original function, it must hold for the extension as well. \(\square\)

Equation (4.5) recasts the interpolation formula (1.4) from Theorem 1.7 in terms of properties of the function \(F: \mathbb{H} \times \mathbb{R}^{d} \rightarrow \mathbb{R}\). To construct \(F\), we make the Ansatz that \(\left.\widetilde{F}\right|_{d / 2} ^{\tau} S\) can (essentially) be written as a Laplace transform, which is equivalent to a contour integral construction introduced by Viazovska in her work on sphere packing [53] and motivated by cycle integrals of modular forms appearing in [19]. Specifically, we will construct an integral kernel \(\mathcal{K}\) on \(\mathbb{H} \times \mathbb{H}\) such that
\[
F(\tau, x)=e^{\pi i \tau|x|^{2}}+4 \sin \left(\pi|x|^{2} / 2\right)^{2} \int_{0}^{\infty} \mathcal{K}(\tau, i t) e^{-\pi|x|^{2} t} d t
\]
at least for \(|x|\) sufficiently large and \(\tau\) inside the fundamental domain \(\mathcal{F}\) for the action of \(\mathrm{SL}_{2}(\mathbb{Z})\) on \(\mathbb{H}\) defined in (4.7). Such a formula requires initially restricting \(\tau\), because the kernel \(\mathcal{K}(\tau, z)\) will have poles; see part (1) of Theorem 4.3. This is the reason we have taken the fundamental domain \(\mathcal{F}\) to be different from the usual keyhole fundamental domain for \(\mathrm{SL}_{2}(\mathbb{Z}) \backslash \mathbb{H}\), so that in particular \(\mathcal{F}\) does not intersect the imaginary axis \(z=i t\).

It is natural here to decompose the proposed kernel into eigenfunctions of \(\left.\right|_{d / 2} ^{\tau} S\) as \(\mathcal{K}=\frac{1}{2}\left(\mathcal{K}_{+}+\mathcal{K}_{-}\right)\)using (3.12), where
\[
\mathcal{K}_{ \pm}(\tau, z):=\left.\mathcal{K}(\tau, z)\right|_{d / 2} ^{\tau}(I \mp S) .
\]
Note that \(\mathcal{K}_{ \pm}\)has eigenvalue \(\mp 1\) under \(\left.\right|_{d / 2} ^{\tau} S\), not ±1. However, the notation is consistent with our use of signs elsewhere, such as in part (2) of the next theorem. This labeling reflects the fact that \(\mathcal{K}_{ \pm}\)contributes to the decomposition of \(F\) into eigenfunctions of the Fourier transform with eigenvalue ±1. In terms of the relationship \(\widetilde{F}=\left.\left(e^{\pi i \tau|x|^{2}}-F\right)\right|_{d / 2} ^{\tau} S\) between \(\widetilde{F}\) and \(F\) when \(d\) is a multiple of 8, the right side contains \(-\left.F\right|_{d / 2} ^{\tau} S\), which introduces an extra minus sign.

The next result, which is proved in Section 4.4, shows the existence of a kernel \(\mathcal{K}\) that will be used to construct the solution \(F\) of the functional equations (4.5) via (4.19) and later extensions of this formula.

Theorem 4.3. For dimensions \(d=8\) and 24 there exist unique meromorphic functions \(\mathcal{K}=\mathcal{K}^{(d)}\) and \(\mathcal{K}_{ \pm}=\mathcal{K}_{ \pm}^{(d)}\) for \(d=8\) and 24 (related by (4.20)) on \(\mathbb{H} \times \mathbb{H}\) satisfying the following properties.
\begin{itemize}
\item[(1)] For fixed \(z \in \mathbb{H}\) the poles of \(\mathcal{K}(\tau, z)\) and \(\mathcal{K}_{ \pm}(\tau, z)\) as functions of \(\tau\) are all simple and contained in the \(\mathrm{SL}_{2}(\mathbb{Z})\)-orbit of \(z\).
\item[(2)] The kernel \(\mathcal{K}\) satisfies the functional equations
\[
\left.\mathcal{K}(\tau, z)\right|_{d / 2} ^{\tau}(T-I)^{2}=0 \quad \text { and }\left.\quad \mathcal{K}(\tau, z)\right|_{d / 2} ^{\tau} S(T-I)^{2}=0 ;
\]
that is, \(\left.\mathcal{K}\right|_{d / 2} ^{\tau} r=0\) for all \(r \in \mathcal{I}\). Also, \(\mathcal{K}_{+}\)and \(\mathcal{K}_{-}\)satisfy the functional equations
\[
\left.\mathcal{K}_{ \pm}(\tau, z)\right|_{d / 2} ^{\tau}(T-I)^{2}=0 \quad \text { and }\left.\quad \mathcal{K}_{ \pm}(\tau, z)\right|_{d / 2} ^{\tau}(S \pm I)=0 ;
\]
that is, \(\left.\mathcal{K}_{ \pm}\right|_{d / 2} ^{\tau} r=0\) for all \(r \in \mathcal{I}_{ \pm}\).
\item[(3)] For \(z \in \mathbb{H}\) and \(r \in R\), the residues of \(\mathcal{K}\) and \(\mathcal{K}_{ \pm}\)as functions of \(\tau\) satisfy
\[
\operatorname{Res}_{\tau=z}\left(\left.\mathcal{K}\right|_{d / 2} ^{\tau} r\right)=-\frac{1}{2 \pi} \phi(r)
\]
and
\[
\operatorname{Res}_{\tau=z}\left(\left.\mathcal{K}_{ \pm}\right|_{d / 2} ^{\tau} r\right)=-\frac{1}{2 \pi} \phi_{ \pm}(r),
\]
where \(\phi: R / \mathcal{I} \rightarrow \mathbb{C}\) is the linear map defined by
\[
\begin{aligned}
\phi(I) & =0, & \phi(T) & =1, & \phi(T S) & =0, \\
\phi(S) & =0, & \phi(S T) & =0, & \phi(S T S) & =0
\end{aligned}
\]
and \(\phi_{ \pm}: R / \mathcal{I}_{ \pm} \rightarrow \mathbb{C}\) is the linear map from (3.22) defined by
\[
\phi_{ \pm}(I)=0, \quad \phi_{ \pm}(T)=1, \quad \phi_{ \pm}(T S)=0 .
\]
(Note that \(\phi\) and \(\phi_{ \pm}\)are defined modulo \(\mathcal{I}\) and \(\mathcal{I}_{ \pm}\)thanks to part (2) above, so it suffices to define them on the bases from Proposition 3.9.)
\end{itemize}
\begin{itemize}
\item[(4)] The functions
\[
\Delta(\tau) \Delta(z)(j(\tau)-j(z)) \mathcal{K}_{ \pm}^{(8)}(\tau, z)
\]
and
\[
\Delta(\tau) \Delta(z)^{2}(j(\tau)-j(z)) \mathcal{K}_{ \pm}^{(24)}(\tau, z)
\]
are in the class \(\mathcal{P}\) both as functions of \(\tau\) and \(z\). Furthermore, for \(z\) fixed the kernels satisfy the bounds
\[
\mathcal{K}_{ \pm}^{(8)}(\tau, z)=O\left(\left|\tau e^{2 \pi i \tau}\right|\right) \quad \text { and } \quad \mathcal{K}_{ \pm}^{(24)}(\tau, z)=O\left(\left|\tau e^{4 \pi i \tau}\right|\right)
\]
as \(\operatorname{Im}(\tau) \rightarrow \infty\).
\end{itemize}

It is not difficult to check that the functional equations for \(\mathcal{K}_{ \pm}\)in part (2) are equivalent to those for \(\mathcal{K}\), and the same is true for the residue calculations in part (3). We have stated both cases for completeness.

Our first step in proving Theorem 4.3 is to solve the functional equations satisfied by \(\mathcal{K}_{ \pm}\). Part (2) of the theorem asserts that \(\left.\mathcal{K}_{ \pm}(\tau, z)\right|_{d / 2} ^{\tau} r=0\) for all \(r \in \mathcal{I}_{ \pm}\), and we will see in Proposition 4.10 that \(\left.\mathcal{K}_{ \pm}(\tau, z)\right|_{2-d / 2} ^{z} r=0\) for all \(r \in \widetilde{\mathcal{I}}_{ \pm}\). Furthermore, part (4) reduces the problem to the case of functions in \(\mathcal{P}\), with the factors of \(\Delta(\tau)\) and \(\Delta(z)\) changing the weights of the actions in \(\tau\) and \(z\).
4.2. Functions in \(\mathcal{P}\) annihilated by \(\mathcal{I}_{ \pm}\)and \(\widetilde{\mathcal{I}}_{ \pm}\). Given a right ideal \(J\) of \(R=\mathbb{C}\left[\operatorname{PSL}_{2}(\mathbb{Z})\right]\) and an even integer \(k\), let
\[
\operatorname{Ann}_{k}(J, \mathcal{P})=\left\{f \in \mathcal{P}:\left.f\right|_{k} r=0 \text { for all } r \in J\right\} .
\]
The following four propositions describe \(\operatorname{Ann}_{k}(J, \mathcal{P})\) for \(J=\mathcal{I}_{ \pm}=(S \pm I) \cdot R+\) \((T-I)^{2} \cdot R\) and \(\widetilde{\mathcal{I}}_{ \pm}=\left(T-2 I+T^{-1} \mp 2 S\right) \cdot R+(I \mp S T S) \cdot R\) from (3.15).

Proposition 4.4. Let \(k\) be an even integer. The space \(\operatorname{Ann}_{k}\left(\mathcal{I}_{+}, \mathcal{P}\right)\), i.e., the solutions \(f \in \mathcal{P}\) to the system
\[
\left.f\right|_{k}(T-I)^{2}=0 \quad \text { and }\left.\quad f\right|_{k}(S+I)=0,
\]
is equal to
\[
\varphi_{2} \mathcal{M}_{k-2}\left(\mathrm{SL}_{2}(\mathbb{Z})\right)+\varphi_{0} \mathcal{M}_{k}\left(\mathrm{SL}_{2}(\mathbb{Z})\right)+\varphi_{-2} \mathcal{M}_{k+2}\left(\mathrm{SL}_{2}(\mathbb{Z})\right),
\]
where
\[
\varphi_{2}(\tau)=\tau E_{2}(\tau)^{2}-\frac{6 i}{\pi} E_{2}(\tau), \quad \varphi_{0}(\tau)=\tau E_{2}(\tau)-\frac{3 i}{\pi}, \quad \text { and } \quad \varphi_{-2}(\tau)=\tau .
\]
In particular, the dimension of the space of solutions equals \(\max \left(0,\left\lceil\frac{k}{4}\right\rceil+1\right)\).
Proof. Suppose that \(f \in \mathcal{P}\) is a solution to (4.22). The vector space spanned by \(f,\left.f\right|_{k} T\), and \(\left.f\right|_{k} T S\) is preserved by the action of \(R\), because \(I, T, T S\) are a basis of \(R / \mathcal{I}_{+}\)by part (2) of Proposition 3.9, and the remainder of the proof will consist of a careful study of this action.

Set
\[
\begin{aligned}
& g_{0}:=\left.f\right|_{k}(T-I)=\left.f\right|_{k} T-f, \\
& g_{1}:=f, \text { and } \\
& g_{2}:=\left.f\right|_{k}(T-I) S=\left.f\right|_{k} T S+f,
\end{aligned}
\]
from which it follows that
\[
\begin{aligned}
& \left(\begin{array}{l}
\left.g_{0}\right|_{k} T \\
\left.g_{1}\right|_{k} T \\
\left.g_{2}\right|_{k} T
\end{array}\right)=\left(\begin{array}{lll}
1 & 0 & 0 \\
1 & 1 & 0 \\
1 & 2 & 1
\end{array}\right)\left(\begin{array}{l}
g_{0} \\
g_{1} \\
g_{2}
\end{array}\right) \quad \text { and } \\
& \left(\begin{array}{l}
\left.g_{0}\right|_{k} S \\
\left.g_{1}\right|_{k} S \\
\left.g_{2}\right|_{k} S
\end{array}\right)=\left(\begin{array}{rrr}
0 & 0 & 1 \\
0 & -1 & 0 \\
1 & 0 & 0
\end{array}\right)\left(\begin{array}{l}
g_{0} \\
g_{1} \\
g_{2}
\end{array}\right) .
\end{aligned}
\]
Define \(h_{0}, h_{1}, h_{2}\) by
\[
\left(\begin{array}{c}
h_{0}(\tau) \\
h_{1}(\tau) \\
h_{2}(\tau)
\end{array}\right)=\left(\begin{array}{ccc}
1 & 0 & 0 \\
-2 \tau & 2 & 0 \\
\tau^{2} & -2 \tau & 1
\end{array}\right)\left(\begin{array}{l}
g_{0}(\tau) \\
g_{1}(\tau) \\
g_{2}(\tau)
\end{array}\right) .
\]
Denote the above matrix by \(M(\tau)\), and the column vectors by \(H(\tau)\) and \(G(\tau)\), so that \(H(\tau)=M(\tau) G(\tau)\), and denote the matrices from (4.24) for the actions of \(\left.\right|_{k} T\) and \(\left.\right|_{k} S\) on \(G\) by \(T_{G}\) and \(S_{G}\), respectively. Then
\[
\left(\left.H\right|_{k} T\right)(\tau)=M(\tau+1) T_{G} M(\tau)^{-1} H(\tau)=\left(\begin{array}{lll}
1 & 0 & 0 \\
0 & 1 & 0 \\
0 & 0 & 1
\end{array}\right) H(\tau)=H(\tau)
\]
and
\[
\left(\left.H\right|_{k} S\right)(\tau)=M(-1 / \tau) S_{G} M(\tau)^{-1} H(\tau)=\left(\begin{array}{ccc}
\tau^{2} & \tau & 1 \\
0 & 1 & 2 / \tau \\
0 & 0 & 1 / \tau^{2}
\end{array}\right) H(\tau) .
\]
In other words,
\[
\begin{aligned}
& \left.h_{2}\right|_{k-2} T=h_{2},\left.\quad h_{2}\right|_{k-2} S=h_{2}, \\
& \left.h_{1}\right|_{k} T=h_{1}, \quad\left(\left.h_{1}\right|_{k} S\right)(\tau)=h_{1}(\tau)+2 \tau^{-1} h_{2}(\tau), \\
& \left.h_{0}\right|_{k+2} T=h_{0}, \quad \text { and } \quad\left(\left.h_{0}\right|_{k+2} S\right)(\tau)=h_{0}(\tau)+\tau^{-1} h_{1}(\tau)+\tau^{-2} h_{2}(\tau) .
\end{aligned}
\]
Therefore, \(h_{2} \in \mathcal{M}_{k-2}\left(\mathrm{SL}_{2}(\mathbb{Z})\right)\) because of this invariance and since it has moderate growth (it is an element of \(\mathcal{P}\) ). It follows from (2.8) and the transformation properties of \(h_{1}\) that \(h_{1}-\frac{\pi i}{3} h_{2} E_{2} \in \mathcal{M}_{k}\left(\operatorname{SL}_{2}(\mathbb{Z})\right)\); in particular, \(h_{1}\) is a quasimodular form of weight \(k\) and depth at most 1 for \(\operatorname{SL}_{2}(\mathbb{Z})\). Similarly, \(h_{0}-\frac{\pi i}{6} h_{1} E_{2}-\frac{\pi^{2}}{36} h_{2} E_{2}^{2} \in \mathcal{M}_{k+2}\left(\mathrm{SL}_{2}(\mathbb{Z})\right)\), and \(h_{0}\) is therefore a quasimodular form of weight \(k+2\) and depth at most 2 for \(\operatorname{SL}_{2}(\mathbb{Z})\).

Thus we have shown the existence of modular forms \(f_{0} \in \mathcal{M}_{k+2}\left(\mathrm{SL}_{2}(\mathbb{Z})\right)\), \(f_{1} \in \mathcal{M}_{k}\left(\mathrm{SL}_{2}(\mathbb{Z})\right)\), and \(f_{2} \in \mathcal{M}_{k-2}\left(\mathrm{SL}_{2}(\mathbb{Z})\right)\) such that \(h_{0}=f_{0}+f_{1} E_{2}+f_{2} E_{2}^{2}\).

Expanding and comparing with the last transformation law for \(\left.h_{0}\right|_{k+2} S\) in (4.26), we deduce from the periodicity of \(h_{0}, h_{1}\), and \(h_{2}\) that \(h_{1}=-\frac{6 i}{\pi}\left(f_{1}+2 f_{2} E_{2}\right)\) and \(h_{2}=-\frac{36}{\pi^{2}} f_{2}\), and thus
\[
f=g_{1}=\tau h_{0}+\frac{1}{2} h_{1}=\varphi_{-2} f_{0}+\varphi_{0} f_{1}+\varphi_{2} f_{2} .
\]
Hence \(f\) lies in (4.23), and it is straightforward to verify that all elements of (4.23) satisfy the conditions in (4.22). Finally, the dimension assertion follows directly from (2.4). \(\square\)

Proposition 4.5. Let \(k\) be an even integer. The space \(\operatorname{Ann}_{k}\left(\mathcal{I}_{-}, \mathcal{P}\right)\), i.e., the space of solutions \(f \in \mathcal{P}\) to the system
\[
\left.f\right|_{k}(T-I)^{2}=0 \quad \text { and }\left.\quad f\right|_{k}(S-I)=0,
\]
is equal to
\[
\psi_{4} \mathcal{M}_{k-4}\left(\mathrm{SL}_{2}(\mathbb{Z})\right)+\psi_{2} \mathcal{M}_{k-2}\left(\mathrm{SL}_{2}(\mathbb{Z})\right)+\psi_{0} \mathcal{M}_{k}\left(\mathrm{SL}_{2}(\mathbb{Z})\right),
\]
where
\[
\psi_{4}=\xi_{4} \cdot \mathcal{L}+\left(\left.\xi_{4}\right|_{4} S\right) \cdot \mathcal{L}_{S}, \quad \psi_{2}=\xi_{2} \cdot \mathcal{L}+\left(\left.\xi_{2}\right|_{2} S\right) \cdot \mathcal{L}_{S}, \quad \text { and } \quad \psi_{0}=1,
\]
with
\[
\xi_{4}=U^{2}+W^{2}-2 V^{2} \quad \text { and } \quad \xi_{2}=U+W
\]
defined in terms of the theta functions in (2.9). In particular, the dimension of the space of solutions equals \(\max \left(0,\left\lceil\frac{k-2}{4}\right\rceil+1\right)\).

Proof. As with the proof of Proposition 4.4, it is straightforward to use (2.11) and (2.17) to verify that all elements of (4.28) satisfy (4.27), as well as to deduce the dimension formula from (2.4). Thus we will show that any solution \(f \in \mathcal{P}\) to (4.27) lies in (4.28). Set \(h_{0}:=f, h_{1}:=\left.f\right|_{k}(T-I) S\), and \(h_{2}:=\left.f\right|_{k}(T-I)\), from which it follows that
\[
\left(\begin{array}{l}
\left.h_{0}\right|_{k} T \\
\left.h_{1}\right|_{k} T \\
\left.h_{2}\right|_{k} T
\end{array}\right)=\left(\begin{array}{rrr}
1 & 0 & 1 \\
0 & -1 & -1 \\
0 & 0 & 1
\end{array}\right)\left(\begin{array}{l}
h_{0} \\
h_{1} \\
h_{2}
\end{array}\right) \text { and }\left(\begin{array}{l}
\left.h_{0}\right|_{k} S \\
\left.h_{1}\right|_{k} S \\
\left.h_{2}\right|_{k} S
\end{array}\right)=\left(\begin{array}{lll}
1 & 0 & 0 \\
0 & 0 & 1 \\
0 & 1 & 0
\end{array}\right)\left(\begin{array}{l}
h_{0} \\
h_{1} \\
h_{2}
\end{array}\right) .
\]
From this we see that \(\left.h_{2}\right|_{k} T\) and \(\left.h_{2}\right|_{k}\left(S T^{2} S\right)\) equal \(h_{2}\). Since \(f \in \mathcal{P}, h_{2}(\tau)=\) \(f(\tau+1)-f(\tau)\) grows at most polynomially as \(\operatorname{Im}(\tau) \rightarrow \infty\), and the same is true for \(\left.h_{2}\right|_{k} S=h_{1}\). Hence \(h_{2} \in \mathcal{M}_{k}\left(\Gamma_{0}(2)\right)\), where \(\Gamma_{0}(2)=\left\langle T, S T^{2} S\right\rangle\) is the subgroup of matrices in \(\mathrm{SL}_{2}(\mathbb{Z})\) whose bottom-left entries are even. Furthermore, \(\left.h_{2}\right|_{k}(I+S+S T)=0\) and \(h_{0}\) satisfies the system
\[
\left.h_{0}\right|_{k}(S-I)=0 \quad \text { and }\left.\quad h_{0}\right|_{k}(T-I)=h_{2} .
\]
A solution to (4.29) is given by the function
\[
g_{0}:=\frac{1}{\pi i}\left(h_{2} \cdot \mathcal{L}+h_{1} \cdot \mathcal{L}_{S}\right),
\]
as can be seen by inserting the transformation laws (2.17), and thus \(h_{0}-g_{0} \in\) \(\mathcal{M}_{k}\left(\mathrm{SL}_{2}(\mathbb{Z})\right)\), since it satisfies the homogeneous version of (4.29) and inherits polynomial growth from \(\mathcal{P}\) and (2.16).

Thus
\[
f=h_{0}=h \cdot \mathcal{L}+\left(\left.h\right|_{k} S\right) \cdot \mathcal{L}_{S}+g,
\]
where \(h=\frac{1}{\pi i} h_{2} \in \mathcal{M}_{k}\left(\Gamma_{0}(2)\right)\) satisfies \(\left.h\right|_{k}(I+S+S T)=0\), and \(g \in \mathcal{M}_{k}\left(\operatorname{SL}_{2}(\mathbb{Z})\right)\). We now invoke (2.13) and write \(h\) uniquely as
\[
h=f_{1}+U f_{2}+V f_{3}+U^{2} f_{4}+V^{2} f_{5}+U V W f_{6},
\]
where \(f_{1} \in \mathcal{M}_{k}\left(\mathrm{SL}_{2}(\mathbb{Z})\right), f_{2}, f_{3} \in \mathcal{M}_{k-2}\left(\mathrm{SL}_{2}(\mathbb{Z})\right), f_{4}, f_{5} \in \mathcal{M}_{k-4}\left(\mathrm{SL}_{2}(\mathbb{Z})\right)\), and \(f_{6} \in \mathcal{M}_{k-6}\left(\operatorname{SL}_{2}(\mathbb{Z})\right)\). Using (2.11), we can compute the set of all solutions to the system \(\left.h\right|_{k}(I+S+S T)=\left.h\right|_{k}(T-I)=0\) in \(\mathcal{M}_{k}(\Gamma(2))\). For instance, the latter condition alone forces \(f_{6}=f_{4}=0\) and \(f_{2}=-2 f_{3}\). We find that the space of solutions is \(\xi_{4} \mathcal{M}_{k-4}\left(\operatorname{SL}_{2}(\mathbb{Z})\right)+\xi_{2} \mathcal{M}_{k-2}\left(\operatorname{SL}_{2}(\mathbb{Z})\right)\), which then implies \(f\) lies in (4.28). \(\square\)

For small values of \(k\) the solution spaces in Propositions 4.4 and 4.5 are small enough to rule out certain asymptotic behaviors. For example, the following lemma, which is used below to show various uniqueness statements, can be proved by direct computation of asymptotics as \(\operatorname{Im}(\tau) \rightarrow \infty\) using \(q\)-expansions (i.e., expansions in possibly fractional powers of \(q=e^{2 \pi i z}\) or \(e^{2 \pi i \tau}\), where we allow polynomials in \(z\) or \(\tau\) as coefficients).

Lemma 4.6. No nonzero \(f \in \operatorname{Ann}_{4}\left(\mathcal{I}_{ \pm}, \mathcal{P}\right)\) satisfies the bound \(f(\tau)=o(1)\) as \(\operatorname{Im}(\tau) \rightarrow \infty\) with \(-1 \leq \operatorname{Re}(\tau) \leq 1\). Likewise, no nonzero \(f \in \operatorname{Ann}_{12}\left(\mathcal{I}_{ \pm}, \mathcal{P}\right)\) satisfies the bound \(f(\tau)=o\left(e^{-2 \pi \operatorname{Im}(\tau)}\right)\) as \(\operatorname{Im}(\tau) \rightarrow \infty\) with \(-1 \leq \operatorname{Re}(\tau) \leq 1\).

Proposition 4.7. Let \(k\) be an even integer. The space \(\operatorname{Ann}_{k}\left(\widetilde{\mathcal{I}}_{+}, \mathcal{P}\right)\), i.e., the solutions \(f \in \mathcal{P}\) to the system
\[
\left.f\right|_{k}\left(T-2 I+T^{-1}-2 S\right)=0 \quad \text { and }\left.\quad f\right|_{k}(I-S T S)=0,
\]
is equal to
\[
\widetilde{\varphi}_{2} \mathcal{M}_{k-2}\left(\mathrm{SL}_{2}(\mathbb{Z})\right)+\widetilde{\varphi}_{0} \mathcal{M}_{k}\left(\mathrm{SL}_{2}(\mathbb{Z})\right)+\widetilde{\varphi}_{-2} \mathcal{M}_{k+2}\left(\mathrm{SL}_{2}(\mathbb{Z})\right),
\]
where
\[
\widetilde{\varphi}_{2}(z)=z^{2}\left(\left(\left.E_{2}\right|_{2} S\right)(z)\right)^{2}, \quad \widetilde{\varphi}_{0}(z)=z^{2}\left(\left.E_{2}\right|_{2} S\right)(z), \quad \text { and } \quad \widetilde{\varphi}_{-2}(z)=z^{2} .
\]
In particular, the dimension of the space of solutions equals \(\max \left(0,\left\lceil\frac{k}{4}\right\rceil+1\right)\).
Proof. Given a solution \(f \in \mathcal{P}\) to (4.30), let
\[
g_{0}=\left.f\right|_{k} S, \quad g_{1}=-\left.\frac{1}{2} f\right|_{k}(I+S-T), \quad \text { and } \quad g_{2}=f .
\]
Using the fact that \(I-S T S=S(I-T) S\), one verifies that \(g_{0}, g_{1}, g_{2}\) satisfy the transformation law (4.24). As was shown in the proof of Proposition 4.4,
\(g_{0}\) is consequently a quasimodular form of weight \(k+2\) and depth at most 2 for \(\mathrm{SL}_{2}(\mathbb{Z})\). Thus, \(g_{0} \in E_{2}^{2} \mathcal{M}_{k-2}\left(\mathrm{SL}_{2}(\mathbb{Z})\right)+E_{2} \mathcal{M}_{k}\left(\mathrm{SL}_{2}(\mathbb{Z})\right)+\mathcal{M}_{k+2}\left(\mathrm{SL}_{2}(\mathbb{Z})\right)\). It follows that \(f=\left.g_{0}\right|_{k} S\) lies in (4.31). The other aspects of the proof are straightforward to verify as above. \(\square\)

Proposition 4.8. Let \(k\) be an even integer. The space \(\operatorname{Ann}_{k}\left(\widetilde{\mathcal{I}}_{-}, \mathcal{P}\right)\), i.e., the solutions \(f \in \mathcal{P}\) to the system
\[
\left.f\right|_{k}\left(T-2 I+T^{-1}+2 S\right)=0 \quad \text { and }\left.\quad f\right|_{k}(I+S T S)=0,
\]
is equal to
\[
\widetilde{\psi}_{4} \mathcal{M}_{k-4}\left(\mathrm{SL}_{2}(\mathbb{Z})\right)+\widetilde{\psi}_{2} \mathcal{M}_{k-2}\left(\mathrm{SL}_{2}(\mathbb{Z})\right)+\widetilde{\psi}_{0} \mathcal{M}_{k}\left(\mathrm{SL}_{2}(\mathbb{Z})\right),
\]
where
\[
\widetilde{\psi}_{4}=U^{2}-V^{2}, \quad \widetilde{\psi}_{2}=W, \quad \text { and } \quad \widetilde{\psi}_{0}=\mathcal{L} .
\]
In particular, the dimension of the space of solutions equals \(\max \left(0,\left\lceil\frac{k-2}{4}\right\rceil+1\right)\).
Proof. For the same reasons as before, we again restrict our attention to showing that solutions \(f \in \mathcal{P}\) to (4.32) lie in (4.33). Let \(g=\left.f\right|_{k}(S+T-I)\). We check that \(\left.g\right|_{k} S=\left.g\right|_{k} T=g\), and so \(g \in \mathcal{M}_{k}\left(\operatorname{SL}_{2}(\mathbb{Z})\right)\) since it has moderate growth. Because
\[
\left.(g \cdot \mathcal{L})\right|_{k}(S+T-I)=\pi i g,
\]
the function \(h:=f-\frac{1}{\pi i} g \cdot \mathcal{L}\) has moderate growth and satisfies the homogeneous equations
\[
\left.h\right|_{k}(S+T-I)=0 \quad \text { and }\left.\quad h\right|_{k} S(T+I)=0,
\]
with the latter equation being a restatement of the second equation in (4.32) since \(\left.\mathcal{L}_{S}\right|_{0}(T+I)=0\). Then \(h\) is a modular form of weight \(k\) for \(\Gamma(2)\), because
\[
T^{2}-I=(S+T-I)(T+I)-S(T+I)
\]
and
\[
S T^{2} S-I=(S T+S)(T S-S) .
\]
We complete the proof by arguing, as in the proof of Proposition 4.5, and again using (2.13), that these conditions force
\[
h \in \widetilde{\psi}_{4} \mathcal{M}_{k-4}\left(\mathrm{SL}_{2}(\mathbb{Z})\right)+\widetilde{\psi}_{2} \mathcal{M}_{k-2}\left(\mathrm{SL}_{2}(\mathbb{Z})\right) .
\] \(\square\)
4.3. Uniqueness of \(\mathcal{K}_{ \pm}\)and their transformation properties. The characterizations of \(\operatorname{Ann}_{k}\left(\mathcal{I}_{ \pm}, \mathcal{P}\right)\) in Section 4.2 can now be used to establish the uniqueness assertion in Theorem 4.3. Indeed, suppose \(\mathcal{K}(\tau, z)\) and \(\mathcal{K}^{\prime}(\tau, z)\) are two kernels satisfying conditions (1)-(4). Then for fixed \(z \in \mathbb{H}\), the function \(\tau \mapsto \mathcal{K}_{ \pm}(\tau, z)-\mathcal{K}_{ \pm}^{\prime}(\tau, z)\) is annihilated by \(\left.\right|_{d / 2} ^{\tau} r\) for all \(r \in \mathcal{I}_{ \pm}\)by part (2), and it is holomorphic at all \(\tau \in \mathbb{H}\) by parts (1) and (3). Furthermore, it is in \(\mathcal{P}\) by part (4) combined with the following lemma (recall that \(\mathcal{I} \subseteq \mathcal{I}_{ \pm}\)). By

Lemma 4.6 the growth condition (4.21) forces \(\mathcal{K}_{ \pm}(\tau, z)-\mathcal{K}_{ \pm}^{\prime}(\tau, z)\) to vanish identically, and hence uniqueness follows.

Lemma 4.9. Suppose \(f: \mathbb{H} \rightarrow \mathbb{C}\) is holomorphic, \(k\) is an even integer, \(\left.f\right|_{k} r=0\) for all \(r \in \mathcal{I}\), and \(\tau \mapsto \Delta(\tau)(j(\tau)-j(z)) f(\tau)\) is in \(\mathcal{P}\) for some fixed \(z \in \mathbb{H}\). Then \(f \in \mathcal{P}\).

Proof. The function \(f\) has moderate growth on \(\mathcal{D}\), because
\[
(\Delta(\tau)(j(\tau)-j(z)))^{-1}
\]
is bounded as \(\tau\) approaches any cusp from inside \(\mathcal{D}\) (specifically, \(\Delta\) is a cusp form and \(j\) has a pole at infinity). Now Part (2) of Proposition 4.2 with \(h_{1}=h_{2}=0\) shows that \(f \in \mathcal{P}\), as desired. \(\square\)

Next we show that the kernels \(K_{ \pm}(\tau, z)\) also satisfy modular functional equations in the variable \(z\). In order to do this, first we generalize the residue statements of part (3) of Theorem 4.3 to an action in the variable \(z\), in addition to \(\tau\). Suppose first that \(f\) is a meromorphic function on \(\mathbb{H}\), with at most simple poles. Then for any \(\alpha \in \operatorname{SL}_{2}(\mathbb{Z})\) and \(k \in \mathbb{Z}\),
\[
\operatorname{Res}_{\tau=\tau_{0}}\left(\left.f\right|_{k} \alpha\right)(\tau)=j\left(\alpha, \tau_{0}\right)^{2-k} \operatorname{Res}_{\tau=\alpha \tau_{0}} f(\tau)
\]
in terms of the factor of automorphy from (2.2). Therefore
\[
\operatorname{Res}_{\tau=z}\left(\left.\left.\mathcal{K}\right|_{d / 2} ^{\tau} \alpha\right|_{2-d / 2} ^{z} \alpha\right)(\tau, z)=\operatorname{Res}_{\tau=\alpha z} \mathcal{K}(\tau, \alpha z),
\]
since both sides are equal to \(\operatorname{Res}_{\tau=z} j(\alpha, z)^{d / 2-2}\left(\left.\mathcal{K}\right|_{d / 2} ^{\tau} \alpha\right)(\tau, \alpha z)\). This allows us to compute
\[
\begin{aligned}
\operatorname{Res}_{\tau=z}\left(\left.\left.\mathcal{K}\right|_{d / 2} ^{\tau} \alpha\right|_{2-d / 2} ^{z} \beta\right)(\tau, z) & =\operatorname{Res}_{\tau=z}\left(\left.\left.\left.\mathcal{K}\right|_{d / 2} ^{\tau} \alpha \beta^{-1}\right|_{d / 2} ^{\tau} \beta\right|_{2-d / 2} ^{z} \beta\right)(\tau, z) \\
& =\operatorname{Res}_{\tau=\beta z}\left(\left.\mathcal{K}\right|_{d / 2} ^{\tau} \alpha \beta^{-1}\right)(\tau, \beta z)
\end{aligned}
\]
for \(\alpha, \beta \in \mathrm{SL}_{2}(\mathbb{Z})\). Of course these identities also hold with \(\mathcal{K}\) replaced by \(\mathcal{K}_{ \pm}\). Combining them with (4.34), we see that part (3) of Theorem 4.3 generalizes to
\[
\left.\left.\operatorname{Res}_{\tau=\gamma z} \mathcal{K}_{ \pm}\right|_{d / 2} ^{\tau} \alpha\right|_{2-d / 2} ^{z} \beta=-\frac{j(\gamma, z)^{d / 2-2}}{2 \pi} \phi_{ \pm}\left(\alpha \gamma \beta^{-1}\right)
\]
for \(\alpha, \beta, \gamma \in \operatorname{PSL}_{2}(\mathbb{Z})\), because
\[
\begin{aligned}
\frac{\left.\left.\operatorname{Res}_{\tau=\gamma z} \mathcal{K}_{ \pm}\right|_{d / 2} ^{\tau} \alpha\right|_{2-d / 2} ^{z} \beta}{j(\gamma, z)^{d / 2-2}} & =\left.\left.\left.\operatorname{Res}_{\tau=z} \mathcal{K}_{ \pm}\right|_{d / 2} ^{\tau} \alpha\right|_{2-d / 2} ^{z} \beta\right|_{d / 2} ^{\tau} \gamma \\
& =\left.\left.\operatorname{Res}_{\tau=z} \mathcal{K}_{ \pm}\right|_{d / 2} ^{\tau} \alpha \gamma\right|_{2-d / 2} ^{z} \beta \\
& =\operatorname{Res}_{\tau=\beta z}\left(\left.\mathcal{K}_{ \pm}\right|_{d / 2} ^{\tau} \alpha \gamma \beta^{-1}\right)(\tau, \beta z) \\
& =-\frac{\phi_{ \pm}\left(\alpha \gamma \beta^{-1}\right)}{2 \pi} .
\end{aligned}
\]

Furthermore, for all \(r \in R=\mathbb{C}\left[\mathrm{PSL}_{2}(\mathbb{Z})\right]\) and \(\alpha \in \mathrm{PSL}_{2}(\mathbb{Z})\), we have the residue formula
\[
\operatorname{Res}_{\tau=\alpha z}\left(\left.\mathcal{K}_{ \pm}\right|_{2-d / 2} ^{z} r\right)(\tau, z)=-\frac{j(\alpha, z)^{d / 2-2}}{2 \pi} \phi_{ \pm}(\alpha \cdot \iota(r)) ;
\]
indeed, by linearity it suffices to verify this formula in the case that \(r=\iota(r)^{-1} \in\) \(\operatorname{PSL}_{2}(\mathbb{Z})\), in which case it follows from (4.36).

Proposition 4.10. Let \(\mathcal{K}_{ \pm}\)be the kernels whose existence and uniqueness are guaranteed by Theorem 4.3. Then
\[
\left.\mathcal{K}_{ \pm}(\tau, z)\right|_{2-d / 2} ^{z} r=0
\]
for all \(r \in \widetilde{\mathcal{I}}_{ \pm}\).
Proof. Let \(r \in \widetilde{\mathcal{I}}_{ \pm}\)and consider the function \(g_{r}:=\left.\mathcal{K}_{ \pm}\right|_{2-d / 2} ^{z} r\) on \(\mathbb{H} \times \mathbb{H}\). Part (1) of Theorem 4.3 implies that all possible poles of \(g_{r}(\tau, z)\) in \(\tau\) lie at points \(\tau=\alpha z\), where \(\alpha \in \operatorname{SL}_{2}(\mathbb{Z})\). The residues at such points are computed by formula (4.37), and actually vanish since \(\phi_{ \pm}(\alpha \cdot \iota(r))=0\) by Proposition 3.11. Thus \(\tau \mapsto g_{r}(\tau, z)\) is holomorphic, and it is in \(\mathcal{P}\) by Lemma 4.9 and part (4) of Theorem 4.3. Thus it vanishes by Lemma 4.6 and the bounds (4.21). \(\square\)
4.4. Proof of Theorem 4.3 and kernel asymptotics. We can now write down the kernels in Theorem 4.3 explicitly. We claim that they are given by
\[
\begin{aligned}
& \mathcal{K}_{+}^{(d)}(\tau, z)=\left(\begin{array}{c}
\varphi_{-2}(\tau) \\
\varphi_{0}(\tau) \\
\varphi_{2}(\tau)
\end{array}\right)^{t} \cdot \Upsilon_{+}^{(d)}(\tau, z) \cdot\left(\begin{array}{c}
\widetilde{\varphi}_{-2}(z) \\
\widetilde{\varphi}_{0}(z) \\
\widetilde{\varphi}_{2}(z)
\end{array}\right) \quad \text { and } \\
& \mathcal{K}_{-}^{(d)}(\tau, z)=\left(\begin{array}{c}
\psi_{0}(\tau) \\
\psi_{2}(\tau) \\
\psi_{4}(\tau)
\end{array}\right)^{t} \cdot \Upsilon_{-}^{(d)}(\tau, z) \cdot\left(\begin{array}{c}
\widetilde{\psi}_{0}(z) \\
\widetilde{\psi}_{2}(z) \\
\widetilde{\psi}_{4}(z)
\end{array}\right)
\end{aligned}
\]
in terms of the bases defined in Propositions 4.4 through 4.8, for certain coefficient matrices \(\Upsilon_{ \pm}^{(d)}(\tau, z)\). The entries of these matrices can be written with denominators given by \(\Delta(\tau) \Delta(z)(j(\tau)-j(z))\) when \(d=8\) and \(\Delta(\tau) \Delta(z)^{2}(j(\tau)-\) \(j(z))\) when \(d=24\), in accordance with part (4) of Theorem 4.3, and numerators that are modular forms for \(\mathrm{SL}_{2}(\mathbb{Z})\) in \(\tau\) and \(z\). Specifically, the matrix \(\Upsilon_{+}^{(d)}\) will have rows of weight \(d / 2+2, d / 2\), and \(d / 2-2\) in \(\tau\) and columns of weight \(4-d / 2,2-d / 2\), and \(-d / 2\) in \(z\), while \(\Upsilon_{-}^{(d)}\) will have rows of weight \(d / 2\), \(d / 2-2\), and \(d / 2-4\) in \(\tau\) and columns of weight \(2-d / 2,-d / 2\), and \(-2-d / 2\) in \(z\). (Note that although these weights can be negative, the numerator of each entry has positive weights when we use the denominator specified above.) By Propositions 4.4 through 4.8, these weights ensure that \(\left.\mathcal{K}_{ \pm}^{(d)}\right|_{d / 2} ^{\tau} r=0\) for all
\(r \in \mathcal{I}_{ \pm}\)and \(\left.\mathcal{K}_{ \pm}^{(d)}\right|_{2-d / 2} ^{z} r=0\) for all \(r \in \widetilde{\mathcal{I}}_{ \pm}\), as required by Theorem 4.3 and Proposition 4.10.

The entries of the matrices \(\Upsilon_{ \pm}^{(d)}\) are by no means obvious, but they are uniquely determined by the list of required properties for \(\mathcal{K}_{ \pm}^{(d)}\) in Theorem 4.3. One can solve for them explicitly, with the following result. Let
\[
\left(f_{-2}, f_{0}, f_{2}, \ldots, f_{14}\right)=\left(E_{10} / \Delta, 1, E_{14} / \Delta, E_{4}, E_{6}, E_{8}, E_{10}, \Delta, E_{14}\right),
\]
let \(\Pi_{k_{1}, k_{2}, k_{3}}\) be the diagonal matrix \(\operatorname{diag}\left(f_{k_{1}}, f_{k_{2}}, f_{k_{3}}\right)\), and let us abbreviate \(j_{\tau}=j(\tau), j_{z}=j(z), j_{\tau, z}=j(\tau)-j(z)\), and \(N=1728\). Then we define
\[
\begin{gathered}
\Upsilon_{+}^{(8)}(\tau, z)=\frac{\Pi_{6,4,2}(\tau)\left(\begin{array}{ccc}
j_{\tau, z} & 0 & 1 \\
-2 j_{\tau, z} & -2 & 0 \\
1 & 0 & 0
\end{array}\right) \Pi_{12,10,8}(z)}{36 \pi^{-2} i \Delta(z)(j(\tau)-j(z))}, \\
\Upsilon_{+}^{(24)}(\tau, z)=\frac{\Pi_{14,12,10}(\tau)\left(\begin{array}{ccc}
6 & 0 & N j_{\tau, z}^{-1}-6 \\
-12 j_{\tau}+5 N & -2 N j_{\tau, z}^{-1} & 12 j_{\tau}-7 N \\
N j_{\tau, z}^{-1}+6 & 0 & -6
\end{array}\right) \Pi_{4,2,0}(z)}{36 N \pi^{-2} i \Delta(z)}, \\
\Upsilon_{-}^{(8)}(\tau, z)=\frac{\Pi_{4,2,0}(\tau)\left(\begin{array}{ccc}
-2 N & 0 & 0 \\
0 & 1 & -1 \\
0 & N-j_{\tau} & j_{\tau}
\end{array}\right) \Pi_{10,8,6}(z)}{2 N \pi \Delta(z)(j(\tau)-j(z))},
\end{gathered}
\]
and
\[
\Upsilon_{-}^{(24)}(\tau, z)=\frac{\Pi_{12,10,8}(\tau)\left(\begin{array}{ccc}
-2 N & -2 N j_{\tau, z} & 0 \\
0 & j_{\tau}+2 j_{\tau, z} & -1 \\
0 & N-2 j_{\tau, z}-j_{\tau} & 1
\end{array}\right) \Pi_{2,0,-2}(z)}{2 N \pi \Delta(z)(j(\tau)-j(z))} .
\]
Note that the particular form in which we have written these matrices has no special significance beyond being fairly compact (and it does not make the denominators readily apparent).

All that remains in the proof of Theorem 4.3 is to verify that these formulas work. Poles occur in the entries of \(\Upsilon_{ \pm}^{(d)}(\tau, z)\) only from dividing by \(j(\tau)-j(z)\). Thus, the poles of these matrix entries in \(\tau\) are contained in the \(\mathrm{SL}_{2}(\mathbb{Z})\)-orbit of \(z\), and they are all simple poles unless \(j^{\prime}(z)=0\). Because \(j^{\prime}=-2 \pi i E_{4}^{2} E_{6} / \Delta\) by (2.6), that can happen only if \(E_{4}(z)=0\) or \(E_{6}(z)=0\). The Eisenstein series \(E_{4}\) and \(E_{6}\) have single roots on the \(\mathrm{SL}_{2}(\mathbb{Z})\)-orbits of \(e^{2 \pi i / 3}\) and \(i\), respectively, and no other roots by [8, Proposition 5.6.5]; the function \(j=1728 E_{4}^{3} /\left(E_{4}^{3}-E_{6}^{2}\right)\) takes the values 0 and 1728 on these orbits. Using these facts, one can check that the matrices \(\Upsilon_{ \pm}^{(d)}(\tau, z)\) never have poles in \(\tau\) of order greater than one.

We can calculate residues by using the identity
\[
\lim _{\tau \rightarrow z} \frac{f(\tau)(\tau-z)}{j(\tau)-j(z)}=\frac{f(z)}{j^{\prime}(z)}=\frac{i f(z) \Delta(z)}{2 \pi E_{14}(z)}
\]
for a holomorphic function \(f\) on a neighborhood of \(z\), where we interpret the right side by continuity if \(f(z)=j^{\prime}(z)=0\). We find that for both \(d=8\) and 24,
\[
\begin{aligned}
& \operatorname{Res}_{\tau=z} \Upsilon_{+}^{(d)}(\tau, z)=\frac{\pi}{72}\left(\begin{array}{ccc}
0 & 0 & 1 \\
0 & -2 & 0 \\
1 & 0 & 0
\end{array}\right) \quad \text { and } \\
& \operatorname{Res}_{\tau=z} \Upsilon_{-}^{(d)}(\tau, z)=\frac{i}{6912 \pi^{2} \Delta(z)}\left(\begin{array}{ccc}
-3456 \Delta(z) & 0 & 0 \\
0 & E_{4}(z)^{2} & -E_{6}(z) \\
0 & -E_{6}(z) & E_{4}(z)
\end{array}\right) .
\end{aligned}
\]
For matrices \(\alpha, \beta \in \mathrm{SL}_{2}(\mathbb{Z})\),
\[
\left(\left.\left.\mathcal{K}_{+}^{(d)}\right|_{d / 2} ^{\tau} \alpha\right|_{2-d / 2} ^{z} \beta\right)(\tau, z)=\left(\begin{array}{c}
\left(\left.\varphi_{-2}\right|_{-2} \alpha\right)(\tau) \\
\left(\left.\varphi_{0}\right|_{0} \alpha\right)(\tau) \\
\left(\left.\varphi_{2}\right|_{2} \alpha\right)(\tau)
\end{array}\right)^{t} \cdot \Upsilon_{+}^{(d)}(\tau, z) \cdot\left(\begin{array}{c}
\left(\left.\widetilde{\varphi}_{-2}\right|_{-2} \beta\right)(z) \\
\left(\left.\widetilde{\varphi}_{0}\right|_{0} \beta\right)(z) \\
\left(\left.\widetilde{\varphi}_{2}\right|_{2} \beta\right)(z)
\end{array}\right)
\]
and
\[
\left(\left.\left.\mathcal{K}_{-}^{(d)}\right|_{d / 2} ^{\tau} \alpha\right|_{2-d / 2} ^{z} \beta\right)(\tau, z)=\left(\begin{array}{c}
\left(\left.\psi_{0}\right|_{0} \alpha\right)(\tau) \\
\left(\left.\psi_{2}\right|_{2} \alpha\right)(\tau) \\
\left(\left.\psi_{4}\right|_{4} \alpha\right)(\tau)
\end{array}\right)^{t} \cdot \Upsilon_{-}^{(d)}(\tau, z) \cdot\left(\begin{array}{c}
\left(\left.\widetilde{\psi}_{0}\right|_{0} \beta\right)(z) \\
\left(\left.\widetilde{\psi}_{2}\right|_{2} \beta\right)(z) \\
\left(\left.\widetilde{\psi}_{4}\right|_{4} \beta\right)(z)
\end{array}\right),
\]
using the \(\mathrm{SL}_{2}(\mathbb{Z})\)-automorphy properties of the matrix entries of \(\Upsilon_{ \pm}^{(d)}(\tau, z)\).
Theorem 4.3 can now be straightforwardly verified from these formulas. The uniqueness was already shown in Section 4.3, we have seen that property (1) holds, and property (2) follows from Propositions 4.4 and 4.5 and the weights of the coefficients of \(\varphi_{k}\) and \(\psi_{k}\). The residue property (3) follows from computing \(\left.\operatorname{Res}_{\tau=z} \mathcal{K}_{+}^{(d)}\right|_{d / 2} ^{\tau} \alpha\) as
\[
\frac{\pi}{72}\left(\begin{array}{c}
\left(\left.\varphi_{-2}\right|_{-2} \alpha\right)(z) \\
\left(\left.\varphi_{0}\right|_{0} \alpha\right)(z) \\
\left(\left.\varphi_{2}\right|_{2} \alpha\right)(z)
\end{array}\right)^{t} \cdot\left(\begin{array}{rrr}
0 & 0 & 1 \\
0 & -2 & 0 \\
1 & 0 & 0
\end{array}\right) \cdot\left(\begin{array}{c}
\widetilde{\varphi}_{-2}(z) \\
\widetilde{\varphi}_{0}(z) \\
\widetilde{\varphi}_{2}(z)
\end{array}\right)
\]
and \(\left.\operatorname{Res}_{\tau=z} \mathcal{K}_{-}^{(d)}\right|_{d / 2} ^{\tau} \alpha\) as
\[
\frac{i}{6912 \pi^{2} \Delta(z)}\left(\begin{array}{c}
\left(\left.\psi_{0}\right|_{0} \alpha\right)(z) \\
\left(\left.\psi_{2}\right|_{2} \alpha\right)(z) \\
\left(\left.\psi_{4}\right|_{4} \alpha\right)(z)
\end{array}\right)^{t} \cdot\left(\begin{array}{ccc}
-3456 \Delta(z) & 0 & 0 \\
0 & E_{4}(z)^{2} & -E_{6}(z) \\
0 & -E_{6}(z) & E_{4}(z)
\end{array}\right) \cdot\left(\begin{array}{c}
\widetilde{\psi}_{0}(z) \\
\widetilde{\psi}_{2}(z) \\
\widetilde{\psi}_{4}(z)
\end{array}\right)
\]
for \(\alpha \in\{I, T, T S\}\). Finally, the membership in \(\mathcal{P}\) asserted in property (4) follows from the formulas by using \(j \Delta \in \mathcal{P}\), and (4.21) follows from a \(q\)-expansion calculation. This completes the proof of Theorem 4.3.

For the detailed analysis of the generating functions \(F\) and \(\widetilde{F}\) in Section 5, we will need to understand the non-decaying asymptotics of \(\mathcal{K}_{ \pm}^{(d)}(\tau, i t)\) as \(t \rightarrow \infty\) with \(t \in \mathbb{R}\). To do so, we expand \(\mathcal{K}_{ \pm}^{(d)}(\tau, z)\) as a series in powers of \(e^{\pi i z}\),
whose coefficients are functions of \(\tau\) and polynomials in \(z\) of degree at most 2, and we define \(\mathcal{G}_{ \pm}^{(d)}(\tau, z)\) to be the sum of the \(e^{n \pi i z}\) terms for \(n \leq 0\). Then \(\mathcal{K}_{ \pm}^{(d)}(\tau, i t)=\mathcal{G}_{ \pm}^{(d)}(\tau, i t)+O\left(t^{2} e^{-\pi t}\right)\) as \(t \rightarrow \infty\).

Explicit calculation shows that these functions can be expanded in \(z\) as
\[
\mathcal{G}_{ \pm}^{(d)}(\tau, z)=\sum_{k=-1}^{0} \sum_{j=0}^{1} z^{j} e^{2 \pi i k z} \mathcal{G}_{k, j, \pm}^{(d)}(\tau),
\]
where the coefficient functions \(\mathcal{G}_{k, j, \pm}^{(d)}(\tau)\) are polynomials in \(\tau, E_{2}(\tau), U(\tau)\), \(V(\tau), W(\tau), \mathcal{L}(\tau)\), and \(\mathcal{L}_{S}(\tau)\), and so in particular they lie in \(\mathcal{P}\). Note that there are no terms with \(j=2\) in \(\mathcal{G}_{ \pm}^{(d)}(\tau, z)\), although such terms occur elsewhere in these series expansions of \(\mathcal{K}_{ \pm}^{(d)}(\tau, z)\). In addition,
\[
\mathcal{G}_{-1, j, \pm}^{(8)}=0,
\]
which will be important in Sections 5 and 6. We furthermore define \(\mathcal{G}^{(d)}=\) \(\frac{1}{2}\left(\mathcal{G}_{+}^{(d)}+\mathcal{G}_{-}^{(d)}\right)\) to correspond with \(\mathcal{K}^{(d)}\), and set \(\mathcal{G}_{k, j}^{(d)}=\frac{1}{2}\left(\mathcal{G}_{k, j,+}^{(d)}+\mathcal{G}_{k, j,-}^{(d)}\right)\) so that
\[
\mathcal{G}^{(d)}(\tau, z)=\sum_{k=-1}^{0} \sum_{j=0}^{1} z^{j} e^{2 \pi i k z} \mathcal{G}_{k, j}^{(d)}(\tau) .
\]

We will need the following lemma in Section 5.
Lemma 4.11. Let
\[
n_{+, \tau}=0, \quad n_{-, \tau}=1, \quad n_{+, z}=2, \quad n_{-, z}=1, \quad \widehat{n}_{\tau}^{(8)}=2, \quad \text { and } \widehat{n}_{\tau}^{(24)}=4 .
\]
For each \(\delta>0\) and \(\gamma \in \operatorname{PSL}_{2}(\mathbb{Z})\), there exists a constant \(C=C_{\gamma, \delta}>0\) such that for \(d \in\{8,24\}\),
\[
\begin{aligned}
& \left|\left(\left.\left.\mathcal{K}_{ \pm}^{(d)}\right|_{d / 2} ^{\tau} \gamma\right|_{2-d / 2} ^{z} S\right)(\tau, z)\right| \leq C\left|\frac{e^{\pi i\left(n_{ \pm, \tau} \tau+n_{ \pm, z} z\right)} \tau^{2} z^{2}}{\Delta(\tau) \Delta(z)(j(\tau)-j(z))}\right|, \\
& \left|\left(\left.\left(\mathcal{K}_{ \pm}^{(d)}-\mathcal{G}_{ \pm}^{(d)}\right)\right|_{d / 2} ^{\tau} \gamma\right)(\tau, z)\right| \leq C\left|\frac{e^{\pi i n_{ \pm, z} z} \tau^{2} z^{2}}{\Delta(\tau) \Delta(z)(j(\tau)-j(z))}\right|,
\end{aligned}
\]
and
\[
\left|\left(\left.\mathcal{K}_{ \pm}^{(d)}\right|_{2-d / 2} ^{z} S\right)(\tau, z)\right| \leq C\left|\frac{e^{\pi i\left(\hat{n}_{\tau}^{(d)} \tau+z\right)} \tau^{2} z^{2}}{\Delta(\tau) \Delta(z)(j(\tau)-j(z))}\right|,
\]
for \(\operatorname{Im}(\tau), \operatorname{Im}(z) \geq \delta\) with \(j(\tau) \neq j(z)\).
Proof. The kernels \(\mathcal{K}_{ \pm}^{(d)}\) are annihilated by \(\mathcal{I}_{ \pm}\)under \(\left.\right|_{d / 2} ^{\tau}\), and one can check that the same is true for \(\mathcal{G}_{ \pm}^{(d)}\). Thus, to cover all \(\gamma \in \operatorname{PSL}_{2}(\mathbb{Z})\) it suffices to check the cases \(\gamma=I, T\), or \(T S\), because they form a basis of \(R / \mathcal{I}_{ \pm}\)by Proposition 3.9.

For each of these three cases, the explicit formulas for the kernels show that the expressions inside the absolute values on the left sides, when multiplied by \(\Delta(\tau) \Delta(z)(j(\tau)-j(z))\), are finite sums of the form \(\sum_{j=0}^{2} \sum_{k=0}^{2} \phi_{j k}(\tau, z) \tau^{j} z^{k}\), where \(\phi_{j k}\) is a holomorphic function on \(\mathbb{H} \times \mathbb{H}\) satisfying \(\phi_{j k}(\tau+2, z)=\) \(\phi_{j k}(\tau, z)=\phi_{j k}(\tau, z+2)\). The claims then follow from the form of the double power series expansion of \(\phi_{j k}(\tau, z)\) in \(e^{\pi i \tau}\) and \(e^{\pi i z}\), which can be shown by direct calculation to vanish to the asserted order in these exponentials. \(\square\)

Note that the denominators of \(\Delta(\tau) \Delta(z)(j(\tau)-j(z))\) are not an obstacle to computing asymptotics. For example, if \(\tau\) is fixed and \(z=i t\) with \(t \in(0, \infty)\), then \(\Delta(\tau) \Delta(i t)(j(\tau)-j(i t))\) approaches \(-\Delta(\tau)\) as \(t \rightarrow \infty\), and it is asymptotic to \(-t^{-12} \Delta(\tau)\) as \(t \rightarrow 0\) by modularity, as in the proof of Lemma 4.9.

\section*{5. Proof of the interpolation formula}
5.1. The continuation of \(F\) from \(\mathcal{D}\) to \(\mathbb{H}\). Let \(d\) be 8 or 24, and let \(\mathcal{K}\) and \(\mathcal{K}_{ \pm}\)be the kernels from Theorem 4.3 for this value of \(d\) (we also suppress superscripts \((d)\) for \(\mathcal{G}\) and similar terms). As before, we identify radially symmetric functions of \(x \in \mathbb{R}^{d}\) with functions of \(r=|x|\). Analytic continuation will be important in both \(\tau\) and \(r\), and so we view \(r\) as a complex variable.

Using the kernel \(\mathcal{K}\), we can now construct the generating function \(F\) we need for Theorem 3.1. We start with the formal expression (4.19), which we decompose as \(F(\tau, r)=F_{1}(\tau, r)+F_{2}(\tau, r)\), where
\[
F_{1}(\tau, r)=e^{\pi i \tau r^{2}} \quad \text { and } \quad F_{2}(\tau, r)=4 \sin \left(\pi r^{2} / 2\right)^{2} \int_{0}^{\infty} \mathcal{K}(\tau, i t) e^{-\pi r^{2} t} d t .
\]
We have not yet addressed when the integral is defined. Part (1) of Theorem 4.3 shows that the poles of the integrand in \(\tau\) are constrained to \(\mathrm{SL}_{2}(\mathbb{Z})\)-translates of the imaginary axis. None of these translates intersects \(\mathcal{D}\) aside from the imaginary axis itself, which in fact does not contribute any poles since part (3) of Theorem 4.3 shows that \(\mathcal{K}(\tau, i t)\) is holomorphic at \(\tau=i t\) and \(\tau=i / t\) (as \(\phi(I)=\phi(S)=0\) ). Thus, poles are not an obstacle when \(\tau \in \mathcal{D}\).

To analyze the convergence of the integral in (5.1), we must understand how \(\mathcal{K}(\tau, i t)\) behaves as \(t \rightarrow 0\) or \(t \rightarrow \infty\). Inequality (4.40) (with \(\gamma=I\) ) in Lemma 4.11 shows that it decays exponentially in \(1 / t\) as \(t \rightarrow 0\) (see also the paragraph after Lemma 4.11), while it grows at most exponentially as \(t \rightarrow \infty\) because \(\mathcal{K}(\tau, i t)=\mathcal{G}(\tau, i t)+O\left(t^{2} e^{-\pi t}\right)\). Therefore the integral in (5.1) is convergent for \(\tau \in \mathcal{D}\) and \(r\) in some open set \(\mathcal{O} \subseteq \mathbb{C}\) containing all sufficiently large real numbers. More precisely, our analysis of \(\mathcal{G}(\tau, i t)\) in Section 4.4 shows that it suffices to take \(|r|>0\) for \(d=8\) and \(|r|>\sqrt{2}\) for \(d=24\). Furthermore, \(F_{2}(\tau, r)\) is holomorphic as a function of either variable on these sets. (This is a general principle about integrals of analytic functions: by Morera's theorem, it
suffices to show that contour integrals vanish, and that reduces to the analyticity of the integrand by Fubini's theorem.)

Theorem 3.1 also involves the function \(\widetilde{F}=\left.\left(e^{\pi i r^{2} \tau}-F\right)\right|_{d / 2} ^{\tau} S=-\left.F_{2}\right|_{d / 2} ^{\tau} S\) defined just above (4.5). Since \(S \mathcal{D}=\mathcal{D}\) and \(-\left.\mathcal{K}\right|_{d / 2} ^{\tau} S=\frac{1}{2}\left(\mathcal{K}_{+}-\mathcal{K}_{-}\right)=\widehat{\mathcal{K}}\), we may use (5.1) to write
\[
\widetilde{F}(\tau, r)=4 \sin \left(\pi r^{2} / 2\right)^{2} \int_{0}^{\infty} \widehat{\mathcal{K}}(\tau, i t) e^{-\pi r^{2} t} d t
\]
for \(\tau \in \mathcal{D}\) and \(r \in \mathcal{O}\).
We next analytically continue \(r \mapsto F_{2}(\tau, r)\) to an open neighborhood of \(\mathbb{R}\) in \(\mathbb{C}\) by breaking up the integral as follows. For \(\tau \in \mathcal{D}, r \in \mathcal{O}\), and fixed \(p>0\) we decompose \(F_{2}(\tau, r)\) as
\[
F_{2}(\tau, r)=F_{2, \text { low }}(\tau, r)+F_{2, \text { trunc }}(\tau, r)+F_{2, \text { high }}(\tau, r),
\]
where
\[
\begin{aligned}
F_{2, \text { low }}(\tau, r) & =4 \sin \left(\pi r^{2} / 2\right)^{2} \int_{0}^{p} \mathcal{K}(\tau, i t) e^{-\pi r^{2} t} d t, \\
F_{2, \text { trunc }}(\tau, r) & =4 \sin \left(\pi r^{2} / 2\right)^{2} \int_{p}^{\infty}(\mathcal{K}(\tau, i t)-\mathcal{G}(\tau, i t)) e^{-\pi r^{2} t} d t, \quad \text { and } \\
F_{2, \text { high }}(\tau, r) & =4 \sin \left(\pi r^{2} / 2\right)^{2} \int_{p}^{\infty} \mathcal{G}(\tau, i t) e^{-\pi r^{2} t} d t \\
& =\frac{4 \sin \left(\pi r^{2} / 2\right)^{2}}{\pi} \sum_{k=-1}^{0} e^{-p \pi\left(2 k+r^{2}\right)}\left(\frac{\mathcal{G}_{k, 0}(\tau)}{2 k+r^{2}}\right. \\
& \left.\quad+\frac{i\left(1+2 k p \pi+p \pi r^{2}\right) \mathcal{G}_{k, 1}(\tau)}{\pi\left(2 k+r^{2}\right)^{2}}\right),
\end{aligned}
\]
where \(\mathcal{G}_{k, 0}(\tau)\) and \(\mathcal{G}_{k, 1}(\tau)\) are as in (4.38). As noted above, the first two integrals are absolutely convergent because of the exponential decay in \(z\) in (4.40) and (4.41) with \(\gamma=I\). Thus both integrals define holomorphic functions for \(r\) in a neighborhood of \(\mathbb{R}\) in \(\mathbb{C}\). Furthermore, they are both averages of Gaussians, with the first weighted by \(\mathcal{K}(\tau, i t)\) (which decays exponentially in \(1 / t\) as \(t \rightarrow 0\) by (4.40), and hence damps the contributions of \(e^{-\pi r^{2} t}\) for \(t\) small) and the second by \(\mathcal{K}(\tau, i t)-\mathcal{G}(\tau, i t)\) (which decays exponentially as \(t \rightarrow \infty\) ). To analyze the Schwartz seminorms, we can use the identity
\[
\max _{r \in \mathbb{R}}\left|r^{c} e^{-\pi r^{2} t}\right|=\left(\frac{c}{2 \pi e t}\right)^{c / 2}
\]
for \(c \geq 0\) and \(t>0\), where we interpret the right side of (5.5) as 1 when \(c=0\). It follows by differentiating under the integral sign and using (5.5) to bound the integrand that the first two integrals in (5.4) define Schwartz functions, and
that for any fixed \(k, \ell \geq 0\), the Schwartz seminorms
\[
\max _{r \in \mathbb{R}}\left|r^{k} \frac{d^{\ell}}{d r^{\ell}} F_{2, \text { low }}(\tau, r)\right| \quad \text { and } \quad \max _{r \in \mathbb{R}}\left|r^{k} \frac{d^{\ell}}{d r^{\ell}} F_{2, \text { trunc }}(\tau, r)\right|
\]
are bounded as \(\tau\) ranges over any fixed compact subset of \(\mathcal{D}\). (Recall from Lemma 2.1 that it suffices to use radial seminorms.) Note that the uniformity in \(\tau\) makes use of (4.41) and (4.42), and not just our previous estimate \(\mathcal{K}^{(d)}(\tau, i t)=\) \(\mathcal{G}^{(d)}(\tau, i t)+O\left(t^{2} e^{-\pi t}\right)\) as \(t \rightarrow \infty\), although that would suffice to analyze the case of fixed \(\tau\).

The explicit evaluation of \(F_{2, \text { high }}(\tau, r)\) shows that it is in fact entire in \(r\), since the possible singularities at \(r^{2}=-2 k\) are compensated for by the vanishing of \(\sin \left(\pi r^{2} / 2\right)^{2}\) at those points. Furthermore, for any fixed \(k, \ell \geq 0\) the map \(\tau \mapsto \max _{r \in \mathbb{R}}\left|r^{k} \frac{d^{\ell}}{d r^{\ell}} F_{2, \text { high }}(\tau, r)\right|\) is in \(\mathcal{P}\) since each \(\mathcal{G}_{k, j} \in \mathcal{P}\). Formulas (5.3) and (5.4) accordingly serve as our definition of \(F_{2}(\tau, r)\), and in turn \(F(\tau, r)=e^{\pi i \tau r^{2}}+F_{2}(\tau, r)\), for arbitrary \(\tau \in \mathcal{D}\) and \(r \in \mathbb{R}\). Note that although the integrals in (5.4) all depend on a parameter \(p\), their sum is independent of \(p\) for large \(r\) by construction and hence for all \(r \in \mathbb{R}\) by analytic continuation. Aside from a technical point in the proof of Proposition 5.1 that requires two different choices of \(p\), this parameter will be fixed and hence suppressed from the notation (in Section 6 a similar construction uses the value \(p=1.01\) ).

Having defined \(F_{2}(\tau, r)\) for \(\tau \in \mathcal{D}\), we next turn to its analytic continuation to the full upper half-plane \(\mathbb{H}\). The anticipated transformation laws (4.5) for \(F\) can be restated via (5.1) as
\[
\begin{aligned}
& F_{2}(\tau+2, r)-2 F_{2}(\tau+1, r)+F_{2}(\tau, r)=4 e^{\pi i r^{2}(\tau+1)} \sin \left(\pi r^{2} / 2\right)^{2} \quad \text { and } \\
& \left(\left.F_{2}\right|_{d / 2} ^{\tau} S\right)(\tau+2, r)-2\left(\left.F_{2}\right|_{d / 2} ^{\tau} S\right)(\tau+1, r)+\left(\left.F_{2}\right|_{d / 2} ^{\tau} S\right)(\tau, r)=0 .
\end{aligned}
\]
In fact, we will use (5.6) to define the extension from \(\mathcal{D}\) to \(\mathbb{H}\), via Proposition 4.2. To satisfy the hypotheses of Proposition 4.2, we will need the following extension of \(F_{2}\) to an open neighborhood of the closure \(\overline{\mathcal{D}}\) of \(\mathcal{D}\) :

Proposition 5.1. There exists an open subset \(\mathcal{D}_{+}\)of \(\mathbb{H}\) containing \(\overline{\mathcal{D}}\) such that for each \(r\), the function \(\tau \mapsto F_{2}(\tau, r)\) extends to a holomorphic function on \(\mathcal{D}_{+}\), which satisfies the recurrences (5.6) whenever the left sides are defined. Moreover, \(r \mapsto F_{2}(\tau, r)\) is a Schwartz function for each \(\tau\), and for any fixed integers \(k, \ell \geq 0\) the Schwartz seminorm \(\max _{r \in \mathbb{R}}\left|r^{k} \frac{d^{\ell}}{d r^{\ell}} F_{2}(\tau, r)\right|\) is bounded as \(\tau\) ranges over any compact subset of \(\mathcal{D}_{+}\).

Proof. We first show the continuation to the right of \(\operatorname{Re}(\tau)=1\). The continuation to the left of \(\operatorname{Re}(\tau)=-1\) is nearly identical, and those across the bottom two semicircles of the boundary of \(\mathcal{D}\) are drastically simpler (owing to the homogeneity of the second equation in (5.6) and the absence of poles as one crosses those boundaries).

\begin{figure}
\includegraphics[alt={},max width=\textwidth]{https://cdn.mathpix.com/cropped/09e838ae-4a79-406d-bc21-4d249ad811be-066.jpg?height=847&width=1195&top_left_y=412&top_left_x=458}
\captionsetup{labelformat=empty}
\caption{Figure 5.1. The regions \(\mathcal{U}, \mathcal{U}^{\prime}=\{\tau \in \mathbb{C}:-\bar{\tau} \in \mathcal{U}\}, T S \mathcal{U}=S \mathcal{U}^{\prime}\), and \(T^{-1} S \mathcal{U}^{\prime}=S \mathcal{U}=\{\tau \in \mathbb{C}:-\bar{\tau} \in T S \mathcal{U}\}\) in the proof of continuation of \(F_{2}(\tau, r)\). The shaded region is the domain \(\mathcal{D}\) from (4.6), and \(\overline{\mathcal{D}}, \mathcal{U}, \mathcal{U}^{\prime}, T S \mathcal{U}\), and \(T^{-1} S \mathcal{U}^{\prime}\) together form \(\mathcal{D}_{+}\).}
\end{figure}

Let \(\mathcal{U}\) denote the interior of the closure of
\[
T\left\{\tau \in \mathcal{F}: \operatorname{Re}(\tau)<\frac{1}{2}\right\} \cup T S T^{-1}\left\{\tau \in \mathcal{F}: \operatorname{Re}(\tau)>\frac{1}{2}\right\} .
\]
Then its closure \(\overline{\mathcal{U}}\) includes the line \(\operatorname{Re}(\tau)=1\) but intersects no other \(\operatorname{SL}_{2}(\mathbb{Z})\) -translate of the imaginary axis (see Figure 5.1). For \(\tau \in \mathcal{U}\) and \(|r|\) sufficiently large, define
\[
F_{2}^{\sharp}(\tau, r):=4 \sin \left(\pi r^{2} / 2\right)^{2} \int_{0}^{\infty} \mathcal{K}(\tau, i t) e^{-\pi r^{2} t} d t,
\]
i.e., by the same integral formula as in (5.1). It, too, has an analytic continuation to a neighborhood of \(\mathbb{R}\) in \(\mathbb{C}\) using the integral formulas in (5.4), for exactly the same reason as before.

To relate \(F_{2}^{\sharp}\) and \(F_{2}\), we will examine the poles of \(\mathcal{K}(\tau, z)\) using part (3) of Theorem 4.3 and equation (4.37) (with the group algebra element \(r\) in this equation given by \(r=1\) ). For \(\tau \in \overline{\mathcal{U}}\) the only possible singularities of the integrand with \(z=i t\) are at \(z=T^{-1} \tau\) or \(z=S T^{-1} \tau\), with \(\tau\) on the left boundary of \(\mathcal{U}\). For \(\alpha \in \operatorname{PSL}_{2}(\mathbb{Z})\), there is a pole at \(z=\alpha \tau\) if and only if

\begin{figure}
\includegraphics[alt={},max width=\textwidth]{https://cdn.mathpix.com/cropped/09e838ae-4a79-406d-bc21-4d249ad811be-067.jpg?height=600&width=675&top_left_y=414&top_left_x=719}
\captionsetup{labelformat=empty}
\caption{Figure 5.2. A contour achieving analytic continuation for \(\tau\) near \(1+i t_{0}\).}
\end{figure}
\(\phi\left(\alpha^{-1}\right) \neq 0\), because \(z=\alpha \tau\) means \(\tau=\alpha^{-1} z\), and by (4.37) the residue is
\[
\begin{aligned}
\operatorname{Res}_{z=\alpha \tau} \mathcal{K}(\tau, z) & =\left.\left(\operatorname{Res}_{w=\alpha^{-1} z} \mathcal{K}(w, z)\right)\right|_{z=\alpha \tau} \lim _{z \rightarrow \alpha \tau} \frac{z-\alpha \tau}{\tau-\alpha^{-1} z} \\
& =-\frac{j\left(\alpha^{-1}, \alpha \tau\right)^{d / 2-2}}{2 \pi} \phi\left(\alpha^{-1}\right)\left(-\frac{1}{j(\alpha, \tau)^{2}}\right) \\
& =\frac{\phi\left(\alpha^{-1}\right)}{2 \pi j(\alpha, \tau)^{d / 2}} .
\end{aligned}
\]
Thus, there is no pole at \(S T^{-1} \tau\), because \(\phi(T S)=0\). On the other hand, there is a pole with residue \(1 /(2 \pi)\) at \(z=T^{-1} \tau\), because \(\phi(T)=1\). We must account for this pole if we wish to cross the line \(\operatorname{Re}(\tau)=1\).

To cross this line, we return to the integrals defining \(F_{2}(\tau, r)\) in (5.3) and (5.4), which are contour integrals along pieces of the imaginary axis in the variable \(z=i t\). Consider a point \(i t_{0}\) on one of these contours; we wish to continue \(\tau \mapsto F_{2}(\tau, r)\) from \(\operatorname{Re}(\tau)\) slightly less than 1 to a neighborhood of \(1+i t_{0}\). As shown in Figure 5.2, to do so we can shift the integration in \(z\) from the segment from \(i\left(t_{0}-\varepsilon\right)\) to \(i\left(t_{0}+\varepsilon\right)\) to the semicircle \(z=i t_{0}+e^{i \theta} \varepsilon\) with \(-\pi / 2 \leq \theta \leq \pi / 2\), where the radius \(\varepsilon=\varepsilon\left(t_{0}\right)\) is taken to be small enough that this semicircle remains inside \(\mathcal{D}\); it is at this point that we may need two different choices of \(p\) (e.g., \(p=1\) and \(p=2\) ), so that we can ensure that \(\left|p-t_{0}\right|>\varepsilon\) and thus \(i p\) is either above or below this semicircle. The contours having been moved out of the way of the poles of the integrand, these integrals now give an expression for \(F_{2}(\tau, r)\) that is holomorphic for \(T^{-1} \tau\) slightly to the left of the contour, in particular, for \(\tau\) in a ball of radius \(\varepsilon / 2\) around \(1+i t_{0}\). We now claim that \(F_{2}(\tau, r)\) is a Schwartz function of \(r\) whose Schwartz
seminorms are bounded in the region \(\left\{\tau \in \mathbb{C}:\left|\tau-1-i t_{0}\right| \leq \varepsilon / 2\right\}\). Indeed, the contribution of the integral from the undeformed contour along the imaginary axis retains this property, just as it did for \(\tau \in \mathcal{D}\) in the comments following (5.5). Meanwhile, \(\mathcal{K}(\tau, z)\) is continuous and hence bounded in terms of \(t_{0}\) for such \(\tau\) and for \(z\) on the deformed semicircle, which establishes the claimed seminorm bound, just as right after (5.5).

Having shown the analytic continuation of \(F_{2}(\tau, r)\) past \(\operatorname{Re}(\tau)=1\) to an open subset of \(\mathcal{U}\), we next claim that
\[
F_{2}(\tau, r)=F_{2}^{\sharp}(\tau, r)+4 e^{\pi i r^{2}(\tau-1)} \sin \left(\pi r^{2} / 2\right)^{2}
\]
on this common domain of definition. For sufficiently large \(r\), this identity follows from moving the deformed semicircles back into place and using \(\operatorname{Res}_{z=\tau-1} \mathcal{K}(\tau, z)=1 /(2 \pi)\), and hence it holds for all \(r \in \mathbb{R}\) by analytic continuation.

Arguing similarly, one continues \(\tau \mapsto F_{2}(\tau, r)\) across \(\operatorname{Re}(\tau)=-1\) to the reflected region \(\mathcal{U}^{\prime}=\{\tau \in \mathbb{C}:-\bar{\tau} \in \mathcal{U}\}\), as well as across the bottom semicircles \(|\tau \pm 1 / 2|=1 / 2\) to \(T S \mathcal{U}\) and \(T^{-1} S \mathcal{U}^{\prime}=\{\tau \in \mathbb{C}:-\bar{\tau} \in T S \mathcal{U}\}\). In particular, the integral (5.1) extends holomorphically for large \(r\) to these last two domains, because part (3) of Theorem 4.3 shows there is no pole on those bottom semicircles. (Specifically, the residue of \(\mathcal{K}(\tau, z)\) at \(\tau=\gamma z\) is proportional to \(\phi(\gamma)\), and \(\phi(S T S)=\phi(S T)=\phi\left(S T^{-1}\right)=\phi\left(S T^{-1} S\right)=0\); note also that \(\phi(T S)=\phi\left(T^{-1} S\right)=0\), so there is no need to take care with inverses.)

So far, we have seen how to analytically continue \(\tau \mapsto F_{2}(\tau, r)\) to all of \(\mathcal{D}_{+}:=\overline{\mathcal{D}} \cup \mathcal{U} \cup \mathcal{U}^{\prime} \cup T S \mathcal{U} \cup T^{-1} S \mathcal{U}^{\prime}\), and the boundedness of the Schwartz seminorms holds for the same reason as above. All that remains is to prove the recurrences (5.6). We begin with the first equation in (5.6), namely
\[
\left.F_{2}(\tau, r)\right|_{d / 2} ^{\tau}(T-I)^{2}=4 e^{\pi i r^{2}(\tau+1)} \sin \left(\pi r^{2} / 2\right)^{2}
\]
whenever \(\tau, \tau+1, \tau+2 \in \mathcal{D}_{+}\). The set of such \(\tau\) is connected (it is the interior of the closure of \(\mathcal{U}^{\prime} \cup T^{-2} \mathcal{U}\) ), and so by analyticity it suffices to prove this identity when \(r\) is sufficiently large and \(\tau+2 \in \mathcal{U}\), in which case \(\tau, \tau+1 \in \mathcal{D}\). Then
\[
F_{2}(\tau+2, r)=F_{2}^{\sharp}(\tau+2, r)+4 e^{\pi i r^{2}(\tau+1)} \sin \left(\pi r^{2} / 2\right)^{2}
\]
by (5.7), and therefore
\[
\begin{aligned}
\left.F_{2}(\tau, r)\right|_{d / 2} ^{\tau}(T-I)^{2}= & 4 e^{\pi i r^{2}(\tau+1)} \sin \left(\pi r^{2} / 2\right)^{2} \\
& +\left.F_{2}^{\sharp}(\tau, r)\right|_{d / 2} ^{\tau} T^{2}-\left.2 F_{2}(\tau, r)\right|_{d / 2} ^{\tau} T+F_{2}(\tau, r) \\
= & 4 e^{\pi i r^{2}(\tau+1)} \sin \left(\pi r^{2} / 2\right)^{2} \\
& +4 \sin \left(\pi r^{2} / 2\right)^{2} \int_{0}^{\infty}\left(\left.\mathcal{K}(\tau, i t)\right|_{d / 2} ^{\tau}(T-I)^{2}\right) e^{-\pi r^{2} t} d t .
\end{aligned}
\]

Because \(\left.\mathcal{K}(\tau, i t)\right|_{d / 2} ^{\tau}(T-I)^{2}=0\), we obtain
\[
\left.F_{2}(\tau, r)\right|_{d / 2} ^{\tau}(T-I)^{2}=4 e^{\pi i r^{2}(\tau+1)} \sin \left(\pi r^{2} / 2\right)^{2},
\]
which is the first identity in (5.6). The second identity states that
\[
\left.F_{2}(\tau, r)\right|_{d / 2} ^{\tau} S(T-I)^{2}=0,
\]
and it is proved almost exactly the same way. Because \(\mathcal{D}_{+}\)is invariant under \(S\), the set of \(\tau\) such that \(S \tau, S T \tau, S T^{2} \tau \in \mathcal{D}_{+}\)is again connected (it is the same as the set of \(\tau\) such that \(\tau, T \tau, T^{2} \tau \in \mathcal{D}_{+}\)). We can assume \(S T^{2} \tau \in T^{-1} S \mathcal{U}^{\prime}=S \mathcal{U}\) and \(r\) is sufficiently large. Then \(S T \tau, S \tau \in \mathcal{D}\), and each of the three terms in \(\left.F_{2}(\tau, r)\right|_{d / 2} ^{\tau} S(T-I)^{2}\) can be computed using the integral (5.1) when \(r\) is large enough. Thus, the second identity follows from \(\left.\mathcal{K}(\tau, i t)\right|_{d / 2} ^{\tau} S(T-I)^{2}=0\). \(\square\)

We conclude this subsection with some implications of Proposition 5.1 and both parts of Proposition 4.2.

Corollary 5.2. The function \(\tau \mapsto F_{2}(\tau, r)\) extends to a holomorphic function on \(\mathbb{H}\) satisfying the identities
\[
\left.F_{2}\right|_{d / 2} ^{\tau}(T-I)^{2}=-\left.e^{\pi i r^{2} \tau}\right|_{d / 2} ^{\tau}(T-I)^{2} \quad \text { and }\left.\quad F_{2}\right|_{d / 2} ^{\tau} S(T-I)^{2}=0,
\]
and consequently \(F=F_{1}+F_{2}\) extends to a holomorphic function on \(\mathbb{H}\) satisfying (4.5); in particular, conditions (1) and (5) of Theorem 3.1 hold with \(\widetilde{F}=\) \(\left.\left(e^{\pi i \tau|x|^{2}}-F\right)\right|_{d / 2} ^{\tau} S\). Furthermore, condition (3) of Theorem 3.1 holds if and only if \(\max _{r \in \mathbb{R}}\left|r^{k} \frac{d^{\ell}}{d r^{\ell}} F_{2}(\tau, r)\right|\) has moderate growth on \(\overline{\mathcal{D}}\).

Of course moderate growth on \(\overline{\mathcal{D}}\) is equivalent to that on \(\mathcal{D}\), by continuity.
Proof. The extension and the identities in (5.8) follow immediately from part (1) of Proposition 4.2, with \(f(\tau)=F_{2}(\tau, r), h_{1}=-\left.e^{\pi i r^{2} \tau}\right|_{d / 2} ^{\tau}(T-I)^{2}\), and \(h_{2}=0\). Equation (4.5) is a restatement of condition (5) of Theorem 3.1, since we have defined \(\widetilde{F}=\left.\left(e^{\pi i r^{2} \tau}-F\right)\right|_{d / 2} ^{\tau} S\). As for condition (3) of Theorem 3.1, the corresponding estimate for \(F_{2}\), namely that \(\max _{r \in \mathbb{R}}\left|r^{k} \frac{d^{\ell}}{d r^{\ell}} F_{2}(\tau, r)\right|\) has moderate growth on \(\mathbb{H}\), implies those for \(F(\tau, r)=e^{\pi i r^{2} \tau}+F_{2}(\tau, r)\) and \(\widetilde{F}=-\left.F_{2}\right|_{d / 2} ^{\tau} S\). (Here we have used that \(e^{\pi i r^{2} \tau}\) and all its derivatives with respect to \(r\) have moderate growth in \(\tau\), uniformly in \(r\), which follows from (5.5).) To reduce the moderate growth to \(\overline{\mathcal{D}} \subseteq \mathbb{H}\), we can apply part (2) of Proposition 4.2 with \(f(\tau)=r^{k} \frac{d^{\ell}}{d r^{\ell}} F_{2}(\tau, r), h_{1}=-\left.r^{k} \frac{d^{\ell}}{d r^{\ell}} e^{\pi i r^{2} \tau}\right|_{d / 2} ^{\tau}(T-I)^{2}\), and \(h_{2}=0\). For fixed \(r \in \mathbb{R}\) the bound (4.12) then shows moderate growth in \(\tau\) with constants coming from the Schwartz seminorms of \(F_{2}(\tau, r)\) and \(h_{1}\), and the final statement follows by maximizing over \(r \in \mathbb{R}\). \(\square\)
5.2. Proof of Theorem 1.7. The interpolation formula (1.4) will follow from Theorem 3.1 once we verify all the latter's hypotheses. The radial hypothesis (2) holds by construction, and hypotheses (1) and (5) were just demonstrated in Corollary 5.2, which also reduced hypothesis (3) to checking the moderate growth of \(\max _{r \in \mathbb{R}}\left|r^{k} \frac{d^{\ell}}{d r^{\ell}} F_{2}(\tau, r)\right|\) for \(\tau \in \overline{\mathcal{D}}\). Since the seminorm boundedness assertion in Proposition 5.1 gives the boundedness of \(\max _{r \in \mathbb{R}}\left|r^{k} \frac{d^{\ell}}{d r^{\ell}} F_{2}(\tau, r)\right|\) for \(\tau\) in any fixed compact subset of \(\overline{\mathcal{D}}\), it further suffices to verify the moderate growth for \(\tau\) lying in a neighborhood in \(\overline{\mathcal{D}}\) of one of its cusps. Thus to finish the proof of Theorem 1.7 we will show that
\[
\max _{r \in \mathbb{R}}\left|r^{k} \frac{d^{\ell}}{d r^{\ell}} F_{2}(\tau, r)\right| \text { has moderate growth for } \tau \text { near cusps of } \overline{\mathcal{D}} \text {, }
\]
and that there is an absolute constant \(A>0\) such that
\[
F^{(8)}(\tau, x), \widetilde{F}^{(8)}(\tau, x)=O\left(|\tau|^{A} e^{-\pi \operatorname{Im}(\tau)}\right)
\]
and
\[
F^{(24)}(\tau, x), \widetilde{F}^{(24)}(\tau, x)=O\left(|\tau|^{A} e^{-3 \pi \operatorname{Im}(\tau)}\right)
\]
as \(\operatorname{Im}(\tau) \rightarrow \infty\) with \(-1 \leq \operatorname{Re}(\tau) \leq 1\). Indeed, (5.10) and (5.11) are stronger than hypothesis (4) and the concluding statement in Theorem 3.1, which allows us to deduce \(n_{0}=2\) in \(d=24\) dimensions.

The fundamental domain \(\mathcal{D}\) has four cusps, namely -1, 0, 1, and \(\infty\) (see Figure 4.1). Neighborhoods of these cusps are respectively parametrized by the following elements of \(\operatorname{SL}_{2}(\mathbb{Z})\) acting on \(\tau\) with large imaginary part in the following strips: \(T^{-1} S\) applied to \(-1 \leq \operatorname{Re}(\tau) \leq 0 ; S\) applied to \(-1 \leq \operatorname{Re}(\tau) \leq 1\); \(T S\) applied to \(0 \leq \operatorname{Re}(\tau) \leq 1\); and \(I\) applied to \(-1 \leq \operatorname{Re}(\tau) \leq 1\). Since factors of automorphy do not affect moderate growth by (4.4), assertion (5.9) is equivalent to the moderate growth of \(\max _{r \in \mathbb{R}}\left|r^{k} \frac{d^{\ell}}{d r^{\ell}}\left(\left.F_{2}\right|_{d / 2} ^{\tau} \gamma\right)(\tau, r)\right|\) for each of these group elements \(\gamma\) and \(\tau\) with large imaginary part in its corresponding strip. Alternatively, since the corresponding seminorm growth assertion holds for \(F_{1}(\tau, r)=e^{\pi i \tau r^{2}}\), for each of these \(\gamma\) it is equivalent to replace \(F_{2}\) by \(F\) in this last assertion. For the rest of this subsection we thus assume
\[
-1 \leq \operatorname{Re}(\tau) \leq 1 \text { and } \operatorname{Im}(\tau) \text { is large. }
\]

Our key tool is a contour shift very similar to the proof of [53, Proposition 2]. For \(|r|\) and \(\operatorname{Im}(\tau)\) both sufficiently large, we write the factor \(\sin \left(\pi r^{2} / 2\right)^{2}\) in terms of complex exponentials, incorporate them into the integrand from (5.1),
and set \(z=i t\) to obtain
\[
\begin{aligned}
F_{2}(\tau, r)= & i \int_{1}^{1+i \infty} \mathcal{K}(\tau, z-1) e^{\pi i r^{2} z} d z+i \int_{-1}^{-1+i \infty} \mathcal{K}(\tau, z+1) e^{\pi i r^{2} z} d z \\
& -2 i \int_{0}^{i \infty} \mathcal{K}(\tau, z) e^{\pi i r^{2} z} d z
\end{aligned}
\]
where all the contours are vertical rays. We now claim that a shift to the contours \(\alpha_{-1}, \alpha_{0}, \alpha_{1}\), and \(\alpha_{\infty}\) shown in Figure 5.3 yields
\[
\begin{aligned}
F(\tau, r)= & e^{\pi i r^{2} \tau}+F_{2}(\tau, r) \\
= & i \int_{\alpha_{1}} \mathcal{K}(\tau, z-1) e^{\pi i r^{2} z} d z+i \int_{\alpha_{-1}} \mathcal{K}(\tau, z+1) e^{\pi i r^{2} z} d z \\
& -2 i \int_{\alpha_{0}} \mathcal{K}(\tau, z) e^{\pi i r^{2} z} d z \\
& +i \int_{\alpha_{\infty}}\left(\left.\mathcal{K}\right|_{2-d / 2} ^{z}\left(T+T^{-1}-2 I\right)\right)(\tau, z) e^{\pi i r^{2} z} d z
\end{aligned}
\]
Specifically, we must shift the contours involving \(\mathcal{K}(\tau, z-1)\) and \(\mathcal{K}(\tau, z+1)\), and the only poles that can intervene in this contour shift are the poles of \(z \mapsto \mathcal{K}(\tau, z \pm 1)\) at \(z=\tau\), with residues
\[
\operatorname{Res}_{z=\tau} \mathcal{K}(\tau, z \pm 1)=\mp \frac{1}{2 \pi}
\]
by part (3) of Theorem 4.3. When \(\operatorname{Re}(\tau)>0\), we obtain a contribution from \(\mathcal{K}(\tau, z-1)\) at \(z=\tau\), while \(\mathcal{K}(\tau, z+1)\) has no pole at \(z=\tau-1\); when \(\operatorname{Re}(\tau)<0\), we obtain a contribution from \(\mathcal{K}(\tau, z+1)\) at \(z=\tau\), while \(\mathcal{K}(\tau, z-1)\) has no pole at \(z=\tau+1\); finally, when \(\operatorname{Re}(\tau)=0\) both contour shifts contribute half as much (alternatively, this case follows by continuity). In each case, the residues cancel the \(e^{\pi i r^{2} \tau}\) term from \(F(\tau, r)=e^{\pi i r^{2} \tau}+F_{2}(\tau, r)\) and we obtain (5.12).

