Step 2. The Coulomb negative case. Let us next turn to the case \(D(\Omega) \leq 0\), still in the Coulomb case. We now find the excess energy inside \(\Omega\). For \(t<-\lambda / 2\) we have
\[
\int_{d(x)<t} d\left(\sum_{i=1}^{N} \delta_{x_{i}}^{\left(\mathrm{r}_{i}\right)}-N \mu\right) \leq D(\Omega)+N \int_{t<d(x)<0} d \mu .
\]
Thus
\[
\begin{aligned}
&-\int_{d(x)=t} \frac{\partial h_{N, \mathrm{r}}}{\partial \nu}=-\int_{d(x)<t} \Delta h_{N, \mathrm{r}}=\mathrm{c}_{\mathrm{d}} \int_{d(x)<t} d\left(\sum_{i=1}^{N} \delta_{x_{i}}^{\left(\mathrm{r}_{i}\right)}-N \mu\right) \\
& \leq D(\Omega)+N\|\mu\|_{L^{\infty}}|\{t<d(x)<0\}|
\end{aligned}
\]
Arguing as in the case \(D(\Omega) \geq 0\) we deduce that for \(\delta<-\lambda\)
\[
\int_{\delta<d(x)<-\frac{1}{2} \lambda}\left|\nabla h_{N, \mathrm{r}}\right|^{2} \geq\left(D(\Omega)+N\|\mu\|_{L^{\infty}}\left|\Omega \backslash \Omega_{\delta}\right|\right)_{-}^{2} \int_{\delta}^{-\frac{1}{2} \lambda} \frac{d t}{|\{d(x)=t\}|}
\]
We conclude as above that (4.4.3) holds.
Specializing now to a ball \(B_{R}\) of radius \(R>2 \lambda\) we find
\[
\int_{B_{R} \backslash B_{R+\delta}}\left|\nabla h_{N, \mathrm{r}}\right|^{2} \geq\left(D(\Omega)+C_{0} N\|\mu\|_{L^{\infty}}\left(R^{\mathrm{d}}-(R+\delta)^{\mathrm{d}}\right)\right)_{-}^{2} \int_{\delta}^{-\frac{1}{2} \lambda} \frac{d t}{(R+t)^{\mathrm{d}-1}}
\]
Choosing
\[
\delta:=\max \left(\left(R^{\mathrm{d}}+\frac{D\left(B_{R}\right)}{2 C_{0} N\|\mu\|_{L^{\infty}}}\right)^{\frac{1}{\mathrm{~d}}}-R,-\frac{1}{2} R\right) \leq-R \min \left(\frac{1}{2}, C \frac{\left|D\left(B_{R}\right)\right|}{N R^{\mathrm{d}}\|\mu\|_{L^{\infty}}}\right)
\]
we then obtain that either \(\delta \geq-\lambda\) in which case \(\left|D\left(B_{R}\right)\right| \leq C \lambda N R^{\mathrm{d}-1}\|\mu\|_{L^{\infty}}\) or \(\delta<-\lambda\) and
\[
C \int_{B_{R} \backslash B_{R+\delta}}\left|\nabla h_{N, \mathrm{r}}\right|^{2} \geq D\left(B_{R}\right)^{2} R^{2-\mathrm{d}} \min \left(1, C \frac{\left|D\left(B_{R}\right)\right|}{N\|\mu\|_{L^{\infty}} R^{\mathrm{d}}}\right),
\]
concluding the proof of (4.4.8) in the Coulomb case.
Step 3. The Riesz positive case. The relation (4.4.9) can be replaced by
\[
\begin{array}{r}
-\int_{\partial(\{d(x)<t\} \times[-m-t, m+t])}|y|^{\gamma} \frac{\partial h_{N, \mathrm{r}}}{\partial \nu}=-\int_{\{d(x)<t\} \times[-m-t, m+t]} \operatorname{div}\left(|y|^{\gamma} \nabla h_{N, \mathrm{r}}\right) \delta_{\mathbb{R}^{\mathrm{d}}} \\
\geq D(\Omega)-N\|\mu\|_{L^{\infty}\left|\Omega_{\delta} \backslash \Omega\right|}
\end{array}
\]
for \(t>\frac{1}{2} \lambda\), where \(m \geq 0\) is to be determined later, and (4.4.10)-(4.4.11) are replaced by
\[
\begin{aligned}
& \int_{\left\{\frac{1}{2} \lambda<d(x)<\delta\right\} \times[-m-\delta, m+\delta]}|y|^{\gamma}\left|\nabla h_{N, \mathrm{r}}\right|^{2} \\
& \geq \int_{\frac{1}{2} \lambda}^{\delta}\left(\int_{\partial(\{d(x)<t\} \times[-m-t, m+t])}|y|^{\gamma} \frac{\partial h_{N, \mathrm{r}}}{\partial \nu}\right)^{2}\left(\int_{\partial(\{d(x)<t\} \times[-m-t, m+t])}|y|^{\gamma}\right)^{-1} d t \\
& \geq\left(D(\Omega)-N\|\mu\|_{\left.L^{\infty}\left|\Omega_{\delta} \backslash \Omega\right|\right)_{+}^{2}} \int_{\frac{1}{2} \lambda}^{\delta}\left(\int_{\partial(\{d(x)<t\} \times[-m-t, m+t])}|y|^{\gamma}\right)^{-1} d t\right.
\end{aligned}
\]

We next evaluate that for \(t \in\left[\frac{1}{2} \lambda, \delta\right]\)
\[
\begin{aligned}
& \int_{\partial(\{d(x)<t\} \times[-m-t, m+t])}|y|^{\gamma} \\
& \quad=\frac{2}{\gamma+1}(m+t)^{\gamma+1}|\{d=t\}|+2\left|\Omega_{t}\right|(m+t)^{\gamma} \leq C(m+\delta)^{\gamma+1}\left|\partial \Omega_{\delta}\right|+2\left|\Omega_{\delta}\right|(m+t)^{\gamma} .
\end{aligned}
\]
Let us now take \(m=\frac{\left|\Omega_{\delta}\right|}{\left|\partial \Omega_{\delta}\right|}\) to balance the two terms, and note that \(m\) is bounded below independently of \(\delta \leq 1\). We then obtain
\[
\int_{\partial(\{d(x)<t\} \times[-m-t, m+t])}|y|^{\gamma} \leq C\left(m^{\gamma+1}\left|\partial \Omega_{\delta}\right|+m^{\gamma}\left|\Omega_{\delta}\right|\right)=C\left(\frac{\left|\Omega_{\delta}\right|}{\left|\partial \Omega_{\delta}\right|}\right)^{\gamma}\left|\Omega_{\delta}\right| .
\]
Inserting into (4.4.17), it follows that
\[
C \int_{\left(\Omega_{\delta} \backslash \Omega\right) \times \mathbb{R}^{k}}|y|^{\gamma}\left|\nabla h_{N, \mathrm{r}}\right|^{2} \geq\left(D(\Omega)-N\|\mu\|_{L^{\infty}}\left|\Omega_{\delta} \backslash \Omega\right|\right)_{+}^{2}+\frac{\delta}{\left|\Omega_{\delta}\right|}\left(\frac{\left|\Omega_{\delta}\right|}{\left|\partial \Omega_{\delta}\right|}\right)^{-\gamma},
\]
where we recall that \(\gamma=\mathrm{s}-\mathrm{d}+1\) in the non-Coulomb case. This proves (4.4.5).
Let us now specialize to the case of a ball \(B_{R}, R>2 \lambda\), assuming \(D\left(B_{R}\right) \geq 0\). We obtain
\[
C \int_{\left(B_{R+\delta} \backslash B_{R}\right) \times \mathbb{R}^{\mathrm{k}}}|y|^{\gamma}\left|\nabla h_{N, \mathrm{r}}\right|^{2} \geq\left(D\left(B_{R}\right)-C_{0} N\|\mu\|_{L^{\infty}}\left((R+\delta)^{\mathrm{d}}-R^{\mathrm{d}}\right)\right)_{+}^{2} \delta(R+\delta)^{-\gamma-\mathrm{d}} .
\]
Choosing
\[
\delta:=\min \left(\left(R^{\mathrm{d}}+\frac{D\left(B_{R}\right)}{2 C_{0} N\|\mu\|_{L^{\infty}}}\right)^{\frac{1}{\mathrm{~d}}}-R, \frac{1}{2} R\right) \geq R \min \left(\frac{1}{2}, C \frac{D}{N R^{\mathrm{d}}\|\mu\|_{L^{\infty}}}\right)
\]
we then obtain that either \(\delta \leq \lambda\) in which case \(D\left(B_{R}\right) \leq C \lambda N R^{\mathrm{d}-1}\|\mu\|_{L^{\infty}}\) or
\[
C \int_{\left(B_{R+\delta} \backslash B_{R}\right) \times \mathbb{R}^{\mathrm{k}}}|y|^{\gamma}\left|\nabla h_{N, \mathrm{r}}\right|^{2} \geq D\left(B_{R}\right)^{2} \delta R^{-\gamma-\mathrm{d}}
\]
hence the result (4.4.7) follows in this case after noticing that \(-\gamma-\mathrm{d}=-\mathrm{s}-1\).
The Riesz negative case is similar. \(\square\)

\subsection*{4.5. Localized version of the energy}

One of the features of \(\mathrm{F}_{N}\) is that once in electric formulation, it can naturally be localized, which will be important for obtaining results at meso- and microscale later. Let us now define this localized version of the energy.

First, for any subset \(\Omega\) of \(\mathbb{R}^{\mathrm{d}}\), we define a variant of the nearest neighbor distance, relative to the set \(\Omega\) (we may say relative to \(\partial \Omega\) ):
\[
\tilde{\mathrm{r}}_{i}:=\frac{1}{4} \begin{cases}\min \left(\min _{j \neq i}\left|x_{i}-x_{j}\right|, \lambda\right) & \text { if } \operatorname{dist}\left(x_{i}, \partial \Omega\right) \geq 2 \lambda, \\ \lambda & \text { if } \operatorname{dist}\left(x_{i}, \partial \Omega\right) \leq \lambda \\ t \min \left(\min _{j \neq i}\left|x_{i}-x_{j}\right|, \lambda\right)+(1-t) \lambda & \text { if } \operatorname{dist}\left(x_{i}, \partial \Omega\right)=(1+t) \lambda, t \in[0,1] .\end{cases}
\]

Definition 4.27 (Localized version of the energy). Given \(\Omega \subset \mathbb{R}^{\mathrm{d}}\), and \(X_{N} \in\left(\mathbb{R}^{\mathrm{d}}\right)^{N}\), we let \(I_{\Omega}=\left\{i, x_{i} \in \Omega\right\}\) and define the localized modulated energy by
\[
\mathrm{F}_{N}^{\Omega}\left(X_{N}, \mu\right):=\frac{1}{2 \mathrm{c}_{\mathrm{d}, \mathrm{~s}}}\left(\int_{\Omega \times \mathbb{R}^{\mathrm{k}}}|y|^{\gamma}\left|\nabla h_{N, \tilde{\mathrm{r}}}\right|^{2}-\mathrm{c}_{\mathrm{d}, \mathrm{~s}} \sum_{i \in I_{\Omega}} \mathrm{g}\left(\tilde{\mathrm{r}}_{i}\right)\right)-N \sum_{i \in I_{\Omega}} \int_{\mathbb{R}^{\mathrm{d}}} \mathrm{f}_{\tilde{\mathrm{r}}_{i}}\left(x-x_{i}\right) d \mu(x),
\]
where we denote \(h_{N, \tilde{\mathrm{r}}}\) for \(h_{N, \vec{\eta}}\) with \(\eta_{i}=\tilde{\mathrm{r}}_{i}\) as in (4.5.1).
Note that points that lie outside \(\Omega\) but near \(\partial \Omega\) affect the truncation in \(h_{N, \tilde{\mathrm{r}}}\).
In view of Lemma 4.13, changing for all points the radii \(\mathrm{r}_{i}\) into \(\tilde{\mathrm{r}}_{i}\) relative to \(\Omega\) (which is the same as relative to \(\Omega^{c}\) ) can only decrease the computed value of \(\mathrm{F}_{N}\), hence we find the important subadditivity property
\[
\mathrm{F}_{N}\left(X_{N}, \mu\right) \geq \mathrm{F}_{N}^{\Omega}\left(X_{N}, \mu\right)+\mathrm{F}_{N}^{\Omega^{c}}\left(X_{N}, \mu\right) .
\]

We next give localized versions of some results of the previous sections.
First, we have the following localized version of Proposition 4.19, from [RS24c].
Proposition 4.28 (Localized minimal distance and truncated electric energy controls). Assume \(\mathrm{s} \in\left[(\mathrm{d}-2)_{+}, \mathrm{d}\right)\). Let \(\Omega \subset \mathbb{R}^{\mathrm{d}}\) and let now
\[
\lambda=\left(N\|\mu\|_{L^{\infty}(\Omega)}\right)^{-\frac{1}{\mathrm{~d}}} .
\]
Denote \(\hat{\Omega}=\left\{x \in \mathbb{R}^{\mathrm{d}}, \operatorname{dist}(x, \Omega) \leq \frac{1}{4} \lambda\right\}\). For any \(\vec{\eta}\) satisfying \(\frac{1}{2} \tilde{\mathrm{r}}_{i} \leq \eta_{i} \leq \tilde{\mathrm{r}}_{i}\) for every \(1 \leq i \leq N\) and \(\eta_{i}=\tilde{\mathrm{r}}_{i}\) if \(\operatorname{dist}\left(x_{i}, \partial \Omega\right) \leq \eta_{i}\), it holds that
\[
\begin{aligned}
2\left(\mathrm{~F}_{N}^{\Omega}\left(X_{N}, \mu\right)-\left(\frac{\# I_{\Omega} \log \lambda}{2}\right) \mathbf{1}_{\mathrm{s}=0}\right)+C \# I_{\Omega} N^{\frac{\mathrm{s}}{\mathrm{~d}}}\|\mu\|_{L^{\infty}(\hat{\Omega})}\|\mu\|_{L^{\infty}(\Omega)}^{-1+\frac{\mathrm{s}}{\mathrm{~d}}} & \\
& \geq \begin{cases}\frac{1}{C} \sum_{i \in I_{\Omega}} \mathrm{g}\left(\eta_{i}\right) & \text { if } \mathrm{s} \neq 0 \\
\sum_{i \in I_{\Omega}} \mathrm{g}\left(\eta_{i} / \lambda\right) & \text { if } \mathrm{s}=0\end{cases}
\end{aligned}
\]
and
\[
\begin{aligned}
\int_{\Omega \times \mathbb{R}^{k}}|y|^{\gamma} \mid & \left.\nabla h_{N, \vec{\eta}}\right|^{2} \\
& \leq C\left(\mathrm{~F}_{N}^{\Omega}\left(X_{N}, \mu\right)-\left(\frac{\# I_{\Omega} \log \lambda}{2}\right) \mathbf{1}_{\mathrm{s}=0}\right)+C \# I_{\Omega} N^{\frac{\mathrm{s}}{\mathrm{~d}}}\|\mu\|_{L^{\infty}(\hat{\Omega})}\|\mu\|_{L^{\infty}(\Omega)}^{-1+\frac{\mathrm{s}}{\mathrm{~d}}},
\end{aligned}
\]
where \(C\) depends only on d and s.
Now that we have (4.5.5) as a localization of (4.2.15), we can use it in conjunction with the local controls such as Lemma 4.20 and 4.25.

In order to prove this proposition let us take another look at the monotonicity property.
Lemma 4.29. For \(\Omega \subset \mathbb{R}^{\mathrm{d}}\), denoting temporarily
\[
\mathcal{F}^{\vec{\alpha}}:=\frac{1}{2 \mathrm{c}_{\mathrm{d}, \mathrm{~s}}}\left(\int_{\Omega \times \mathbb{R}^{\mathrm{k}}}|y|^{\gamma}\left|\nabla h_{N, \vec{\alpha}}\right|^{2}-\mathrm{c}_{\mathrm{d}, \mathrm{~s}} \sum_{i \in I_{\Omega}} \mathrm{g}\left(\alpha_{i}\right)-2 N \mathrm{c}_{\mathrm{d}, \mathrm{~s}} \sum_{i \in I_{\Omega}} \int_{\mathbb{R}^{\mathrm{d}}} \mathrm{f}_{\alpha_{i}}\left(x-x_{i}\right) d \mu(x)\right),
\]
if \(\alpha_{i}=\tilde{\mathrm{r}}_{i}\) for all \(i\) 's such that \(\operatorname{dist}\left(x_{i}, \partial \Omega\right) \leq \alpha_{i}\), we have
\[
\mathrm{F}_{N}^{\Omega}\left(X_{N}, \mu\right)-\mathcal{F}^{\vec{\alpha}} \geq \frac{1}{2} \sum_{\substack{i, j \in I_{\Omega}, i \neq j \\ \operatorname{dist}\left(x_{i}, \partial \Omega\right) \geq \alpha_{i}}}\left(\mathrm{~g}\left(x_{i}-x_{j}\right)-\mathrm{g}\left(\alpha_{i}\right)\right)_{+} .
\]

Proof. Let us consider \(\vec{\eta}\) and \(\vec{\alpha}\) such that \(\alpha_{i} \leq \eta_{i}\), and \(\eta_{i}=\alpha_{i}\) except for \(i\) such that \(B\left(x_{i}, \eta_{i}\right) \subset \Omega\). Then (4.2.8) can be rewritten as
\[
\mathcal{F}^{\vec{\eta}}-\mathcal{F}^{\vec{\alpha}}=\sum_{i \neq j} \int_{\mathbb{R}^{\mathrm{d}+\mathrm{k}}} \mathrm{f}_{\alpha_{i}, \eta_{i}}\left(z-x_{i}\right) d\left(\delta_{x_{j}}^{\left(\alpha_{i}\right)}+\delta_{x_{j}}^{\left(\eta_{j}\right)}\right)(z),
\]
where we recall \(\mathrm{f}_{\alpha, \eta}=\mathrm{f}_{\alpha}-\mathrm{f}_{\eta}\). The couples \(i \neq j\) that contribute to sum on the right-hand side are those for which \(\alpha_{i} \neq \eta_{i}\) and \(B\left(x_{i}, \eta_{i}\right)\) intersects \(B\left(x_{j}, \eta_{j}\right)\). Moreover, there is no contribution for points that do not satisfy \(B\left(x_{i}, \eta_{i}\right) \subset \Omega\).

Applying this to \(\eta_{i}=\tilde{\mathrm{r}}_{i}\) for every \(i\), and \(\alpha_{i}=\eta_{i}\) if \(\operatorname{dist}\left(x_{i}, \partial \Omega\right) \leq \eta_{i}\), and \(\alpha_{i} \leq \tilde{\mathrm{r}}_{i}\) otherwise, we find that the right-hand side of (4.5.8) vanishes hence
\[
\mathcal{F}^{\vec{\alpha}}=\mathrm{F}_{N}^{\Omega}\left(X_{N}, \mu\right)
\]
for all such \(\vec{\alpha}\).
Let now \(\eta_{i}\) be arbitrary satisfying \(\eta_{i}=\tilde{\mathrm{r}}_{i}\) if \(\operatorname{dist}\left(x_{i}, \partial \Omega\right) \leq \eta_{i}\), and \(\alpha_{i} \leq \eta_{i}\) with equality if \(\operatorname{dist}\left(x_{i}, \partial \Omega\right) \leq \eta_{i}\). Using the monotonicity of g and the definition of \(\mathrm{f}_{\alpha}, \mathrm{f}_{\eta}\), we may deduce from (4.5.8), as in (4.2.9), that
\[
\mathcal{F}^{\vec{\eta}}-\mathcal{F}^{\vec{\alpha}} \leq \frac{1}{2} \sum_{\substack{i, j \in I_{\Omega}, i \neq j \\ B\left(x_{i}, \eta_{i}\right) \subset \Omega}}\left(\mathrm{g}\left(\eta_{i}\right)-\mathrm{g}_{\alpha_{i}}\left(\left|x_{i}-x_{j}\right|+\alpha_{j}\right)\right)_{-} .
\]

Letting \(\alpha_{i} \rightarrow 0\) for \(i\) such that \(\operatorname{dist}\left(x_{i}, \partial \Omega\right)>\eta_{i}\), and \(\alpha_{i}=\eta_{i}\) otherwise, we have \(\mathcal{F}^{\vec{\alpha}}=\) \(\mathrm{F}_{N}^{\Omega}\left(X_{N}, \mu\right)\) by (4.5.9) and thus
\[
\mathrm{F}_{N}^{\Omega}\left(X_{N}, \mu\right)-\mathcal{F}^{\vec{\eta}} \geq \frac{1}{2} \sum_{\substack{i, j \in I_{\Omega}, i \neq j \\ B\left(x_{i}, \eta_{i}\right) \subset \Omega}}\left(\mathrm{g}\left(x_{i}-x_{j}\right)-\mathrm{g}\left(\eta_{i}\right)\right)_{+} .
\]
Replacing the notation \(\eta_{i}\) by \(\alpha_{i}\) we have proved (4.5.7). \(\square\)

Proof of Proposition 4.28. For every \(i \in I_{\Omega}\), let us choose \(\alpha_{i}=\alpha:=\frac{1}{4} \lambda\). This choice satisfies the assumptions of the lemma. Applying inequality (4.5.7) and discarding nonnegative terms, we have
\[
\begin{aligned}
\mathrm{F}_{N}^{\Omega}\left(X_{N}, \mu\right) \geq-\frac{1}{2} \sum_{i \in I_{\Omega}} \mathrm{g}(\alpha)-N\|\mu\|_{L^{\infty}(\hat{\Omega})} & \left\|\mathrm{f}_{\alpha}\right\|_{L^{1}} \# I_{\Omega} \\
& \quad+\frac{1}{2} \sum_{\substack{i, j \in I_{\Omega}, i \neq j \\
\operatorname{dist}\left(x_{i}, \partial \Omega\right) \geq \alpha}}\left(\mathrm{g}\left(x_{i}-x_{j}\right)-\mathrm{g}(\alpha)\right)_{+} .
\end{aligned}
\]
From the definition of \(\tilde{\mathbf{r}}_{i}\) (4.5.1), we see that either \(\min _{j \neq i}\left|x_{i}-x_{j}\right|>\lambda=4 \tilde{\mathbf{r}}_{i}>\alpha\), in which case
\[
\forall j \neq i, \quad\left(\mathrm{~g}\left(x_{i}-x_{j}\right)-\mathrm{g}(\alpha)\right)_{+}=0>\mathrm{g}\left(4 \tilde{\mathrm{r}}_{i}\right)-\mathrm{g}(\alpha),
\]
or there exists \(x_{j} \in \Omega\) such that \(4 \tilde{\mathrm{r}}_{i} \geq\left|x_{i}-x_{j}\right|\). In all cases, there exists \(j \neq i\) such that
\[
\left(\mathrm{g}\left(x_{i}-x_{j}\right)-\mathrm{g}(\alpha)\right)_{+} \geq \mathrm{g}\left(4 \tilde{\mathrm{r}}_{i}\right)-\mathrm{g}(\alpha) .
\]
Keeping only that \(j\) in the sum, it follows from (4.5.11), in view of (4.1.27) applied to the factor \(\left\|\mathrm{f}_{\alpha}\right\|_{L^{1}}\) from (4.5.11), that if \(\mathrm{s} \neq 0\),
\[
\frac{1}{2} \sum_{\substack{i \in I_{\Omega} \\ \operatorname{dist}\left(x_{i}, \partial \Omega\right) \geq \alpha}} \mathrm{g}\left(4 \tilde{\mathrm{r}}_{i}\right) \leq \mathrm{F}_{N}^{\Omega}\left(X_{N}, \mu\right)+\# I_{\Omega} \mathrm{g}(\alpha)+C N\|\mu\|_{L^{\infty}(\hat{\Omega})} \# I_{\Omega} \alpha^{\mathrm{d}-\mathrm{s}}
\]
Now in view of our choice of \(\alpha\) and the definition of \(\tilde{\mathrm{r}}_{i}\), if \(x_{i} \in \Omega\) with \(\operatorname{dist}\left(x_{i}, \partial \Omega\right)<\alpha\), then \(\tilde{\mathrm{r}}_{i}=\alpha\) by definition. Hence, reinserting such points, we have
\[
\frac{1}{2} \sum_{i \in I_{\Omega}} \mathrm{g}\left(4 \tilde{\mathrm{r}}_{i}\right) \leq \mathrm{F}_{N}^{\Omega}\left(X_{N}, \mu\right)+\# I_{\Omega} \mathrm{g}(\alpha)+C\|\mu\|_{L^{\infty}(\hat{\Omega})} \# I_{\Omega} N \alpha^{\mathrm{d}-\mathrm{s}}+\frac{1}{2} \# I_{\Omega} \mathrm{g}(4 \alpha) .
\]
Inserting the definition of \(\alpha\) into this inequality and in view of our requirement that \(\frac{1}{2} \tilde{\mathrm{r}}_{i} \leq\) \(\eta_{i} \leq \tilde{\mathbf{r}}_{i}\), we conclude that (4.5.4) holds if \(\mathbf{s} \neq 0\). If \(\mathbf{s}=0\), using the same reasoning, we arrive at the inequality
\[
\sum_{i \in I_{\Omega}} \mathrm{g}\left(4 \tilde{\mathrm{r}}_{i} / \alpha\right) \leq 2\left(\mathrm{~F}_{N}^{\Omega}\left(X_{N}, \mu\right)+\frac{\# I_{\Omega}}{2} \mathrm{~g}(\alpha)+C\|\mu\|_{L^{\infty}(\hat{\Omega})} \# I_{\Omega} N \alpha^{\mathrm{d}-\mathrm{s}}\right)+\# I_{\Omega} \mathrm{g}(4)
\]
and the conclusion follows as well, absorbing the \(\mathbf{g}(4)\) term into \(\|\mu\|_{L^{\infty}}^{\mathbf{s} / \mathrm{d}}=1\).
We next turn to showing (4.5.5). Let us choose \(\alpha_{i}=\eta_{i}\) with \(\eta_{i} \in\left[\frac{1}{2} \tilde{\mathrm{r}}_{i}, \tilde{\mathrm{r}}_{i}\right]\) in (4.5.7), where we replace the right-hand side by 0 . Using that \(\tilde{\mathrm{r}}_{i} \leq \frac{1}{4} \lambda\), we deduce, using again (4.1.27), that
\[
\begin{aligned}
& \mathrm{F}_{N}^{\Omega}\left(X_{N}, \mu\right) \\
& \quad \geq \frac{1}{2 \mathrm{c}_{\mathrm{d}, \mathrm{~s}}}\left(\int_{\Omega \times \mathbb{R}^{\mathrm{k}}}|y|^{\gamma}\left|\nabla h_{N, \vec{\eta}}\right|^{2}-\mathrm{c}_{\mathrm{d}, \mathrm{~s}} \sum_{i \in I_{\Omega}} \mathrm{g}\left(\eta_{i}\right)\right)-C \# I_{\Omega}\|\mu\|_{L^{\infty}(\hat{\Omega})}\|\mu\|_{L^{\infty}(\Omega)}^{-1+\frac{\mathrm{s}}{\mathrm{~d}}} N N^{\frac{\mathrm{s}}{\mathrm{~d}}},
\end{aligned}
\]
and in view of (4.5.4), (4.5.5) follows. In the case \(\mathrm{s}=0\), we write \(\mathrm{g}\left(\eta_{i}\right)=\mathrm{g}\left(\eta_{i} / \lambda\right)+\mathrm{g}(\lambda)\), and then apply (4.5.4). \(\square\)

\section*{CHAPTER 5}

\section*{Splittings, concentration, and separation estimates}

In Chapter 3, we examined the leading order behavior of the Hamiltonian \(\mathcal{H}_{N}\) of (1.1.1) with g as in (2.0.1), which can be summarized by :
\begin{itemize}
\item[-] The minimal energy \(\min \mathcal{H}_{N}\) behaves like \(N^{2} \min \mathcal{E}\), where \(\mathcal{E}\) is the mean-field limit energy, defined on the set of probability measures of \(\mathbb{R}^{d}\).
\item[-] If each \(\left(x_{1}, \ldots, x_{N}\right)\) minimizes \(\mathcal{H}_{N}\), the empirical measures \(\widehat{\mu_{N}}=\frac{1}{N} \sum_{i=1}^{N} \delta_{x_{i}}\) converge weakly to the unique minimizer \(\mu_{V}\) of \(\mathcal{E}\), also known as Frostman's equilibrium measure, which can be characterized via an obstacle problem.
\item[-] This behavior also holds when \(\theta \rightarrow \infty\), where \(\theta=\beta N^{1-\frac{\mathrm{s}}{\mathrm{d}}}\), except with a very small probability determined by a large deviation principle.
\end{itemize}

The following questions thus arise naturally :
\begin{itemize}
\item[(1)] What lies beyond the term \(N \theta \mathcal{E}\left(\mu_{V}\right)\), respectively \(N \theta \mathcal{E}_{\theta}\left(\mu_{\theta}\right)\) in the expansion of \(\mathcal{H}_{N}\) or of the free energy \(-\frac{1}{\beta} \log Z_{N, \beta}\) ?
\item[(2)] What is the optimal microscopic distribution of the points ?
\end{itemize}

To study these questions, we wish to zoom or blow-up the configurations by the factor \(N^{1 / \mathrm{d}}\) (the inverse of the typical distance between two points or microscale), so that the points are well-separated, and find a way of expanding the Hamiltonian to next order. This very simple "splitting", or quadratic expansion, was first introduced in the context of Coulomb gases in [SS15b].

This will directly lead us to the next order (or modulated electric) energy \(\mathrm{F}_{N}\) of Chapter 4, whose coercivity properties we can then exploit.

Henceforth, we will make the assumption that \(V\) satisfies (A1)-(A5), thus the Frostman equilibrium measure \(\mu_{V}\) and the theorem equilibrium measure \(\mu_{\theta}\) uniquely exist, and we assume \(\mu_{V}\) is absolutely continuous with respect to the Lebesgue measure and has a bounded density.

We present two splitting formulas: one with respect to the equilibrium measure, which is the appropriate one when studying energy minimizers, and one with respect to the thermal equilibrium measure, more appropriate when studying the Gibbs measure. They lead, after subtracting off constant leading order terms, to \(\mathrm{F}_{N}\) becoming the main energy of the system. Combining with the results of Chapter 4 on \(\mathrm{F}_{N}\), one easily deduces energy and free energy bounds and first concentration estimates.

Let us point out that the splitting and in particular the electric formulation of the Gibbs measure have been instrumental in a number of studies that go beyond this text: they have served for instance to obtain DLR equations for the one-dimensional log gas in [DHLM21], obtain CLT for the linear statistics of the sine-beta process [Leb21], study the maximum of the log-gas potential in [LLZ24,Pei24b].

At the end of the chapter we will describe separation results for energy minimizers, and mention other approaches to such results in the literature which apply to the Gibbs measure as well, in particular the isotropic averaging method of [Tho24].

\subsection*{5.1. Splitting the Hamiltonian}
5.1.1. Splitting with respect to the equilibrium measure. The splitting consists in an exact formula that separates the leading \(\left(N^{2}\right)\) order term in \(\mathcal{H}_{N}\) from next order terms. It suffices to expand around \(\mu_{V}\) by writing \(\widehat{\mu_{N}}=\mu_{V}+\left(\widehat{\mu_{N}}-\mu_{V}\right)\). We note that since \(\mu_{V}\) is compactly supported, as seen in the proof of Theorem 2.1, it satisfies (4.1.1) and thus \(\mathrm{F}_{N}\left(\cdot, \mu_{V}\right)\) is well defined.

Lemma 5.1 (Splitting formula). Assume \(\mu_{V}\) is absolutely continuous with respect to the Lebesgue measure. For any \(N\) and any \(X_{N} \in\left(\mathbb{R}^{\mathrm{d}}\right)^{N}\) we have
\[
\mathcal{H}_{N}\left(X_{N}\right)=N^{2} \mathcal{E}\left(\mu_{V}\right)+N \sum_{i=1}^{N} \zeta\left(x_{i}\right)+\mathrm{F}_{N}\left(X_{N}, \mu_{V}\right)
\]
where △ denotes the diagonal of \(\mathbb{R}^{\mathrm{d}} \times \mathbb{R}^{\mathrm{d}}, \mathcal{E}\) is as in (2.0.2), \(\zeta\) is as in (2.1.12) and \(\mathrm{F}_{N}\) is as in (4.1.2).

Proof. We may write
\[
\begin{aligned}
\mathcal{H}_{N}\left(X_{N}\right) & =\frac{1}{2} \sum_{i \neq j} \mathrm{~g}\left(x_{i}-x_{j}\right)+N \sum_{i=1}^{N} V\left(x_{i}\right) \\
& =\frac{N^{2}}{2} \iint_{\triangle^{c}} \mathrm{~g}(x-y) d \widehat{\mu_{N}}(x) d \widehat{\mu_{N}}(y)+N^{2} \int_{\mathbb{R}^{d}} V d \widehat{\mu_{N}}(x) \\
& =\frac{N^{2}}{2} \iint_{\triangle^{c}} \mathrm{~g}(x-y) d \mu_{V}(x) d \mu_{V}(y)+N^{2} \int_{\mathbb{R}^{d}} V d \mu_{V} \\
& +N \iint_{\triangle^{c}} \mathrm{~g}(x-y) d \mu_{V}(x) d\left(\sum_{i=1}^{N} \delta_{x_{i}}-N \mu_{V}\right)(y)+N \int_{\mathbb{R}^{d}} V d\left(\sum_{i=1}^{N} \delta_{x_{i}}-N \mu_{V}\right) \\
& +\frac{1}{2} \iint_{\triangle^{c}} \mathrm{~g}(x-y) d\left(\sum_{i=1}^{N} \delta_{x_{i}}-N \mu_{V}\right)(x) d\left(\sum_{i=1}^{N} \delta_{x_{i}}-N \mu_{V}\right)(y) .
\end{aligned}
\]
We now recall that \(\zeta\) was defined in (2.1.12) by
\[
\zeta=h^{\mu_{V}}+V-c=\int_{\mathbb{R}^{\mathrm{d}}} \mathrm{~g}(\cdot-y) d \mu_{V}(y)+V-c
\]
We may then rewrite the medium line in the right-hand side of (5.1.2) as
\[
\begin{aligned}
& N \iint_{\triangle^{c}} \mathrm{~g}(x-y) d \mu_{V}(x) d\left(\sum_{i=1}^{N} \delta_{x_{i}}-N \mu_{V}\right)(y)+N \int_{\mathbb{R}^{d}} V d\left(\sum_{i=1}^{N} \delta_{x_{i}}-N \mu_{V}\right) \\
& \quad=N \int_{\mathbb{R}^{d}}\left(h^{\mu_{V}}+V\right) d\left(\sum_{i=1}^{N} \delta_{x_{i}}-N \mu_{V}\right)=N \int_{\mathbb{R}^{d}}(\zeta+c) d\left(\sum_{i=1}^{N} \delta_{x_{i}}-N \mu_{V}\right) \\
& \quad=N^{2} \int_{\mathbb{R}^{d}} \zeta d \widehat{\mu_{N}}-N^{2} \int_{\mathbb{R}^{d}} \zeta d \mu_{V}+N c \int_{\mathbb{R}^{d}} d\left(\sum_{i=1}^{N} \delta_{x_{i}}-N \mu_{V}\right)=N^{2} \int_{\mathbb{R}^{d}} \zeta d \widehat{\mu_{N}}
\end{aligned}
\]

The last equality is due to the facts that \(\zeta=0 \mu_{V}\)-a.e. as seen in (2.1.9) and that \(\widehat{\mu_{N}}\) and \(\mu_{V}\) are both probability measures. We also have to notice that since \(\mu_{V}\) is absolutely continuous with respect to the Lebesgue measure, we may include the diagonal back into the domain of integration. By that same argument, one may recognize in the first line of the right-hand side of (5.1.2), the quantity \(N^{2} \mathcal{E}\left(\mu_{V}\right)\). One then recognizes the last line of (5.1.2) as \(\mathrm{F}_{N}\left(X_{N}, \mu_{V}\right)\). This concludes the proof. \(\square\)

The function \(\zeta\) then appears as an effective confinement potential, which only acts outside \(\Sigma=\operatorname{supp} \mu_{V}\) and localizes the particles to \(\Sigma\). We discuss this localization further in Section 5.3.1 below. With this splitting, we may also rewrite the Gibbs measure (1.1.5) as
\[
d \mathbb{P}_{N, \beta}\left(X_{N}\right)=\frac{e^{-\theta N \mathcal{E}\left(\mu_{V}\right)}}{Z_{N, \beta}} \exp \left(-\beta N^{-\frac{\mathrm{s}}{\mathrm{~d}}}\left(\mathrm{~F}_{N}\left(X_{N}, \mu_{V}\right)+N \sum_{i=1}^{N} \zeta\left(x_{i}\right)\right)\right) d X_{N} .
\]

This leads us to introducing reduced measures and partition functions as follows.
\[
\tilde{\mathrm{K}}_{N, \beta}(\mu, \zeta):=\int_{\left(\mathbb{R}^{\mathrm{d}}\right)^{N}} \exp \left(-\beta N^{-\frac{\mathrm{s}}{\mathrm{~d}}}\left(\mathrm{~F}_{N}\left(X_{N}, \mu\right)+N \sum_{i=1}^{N} \zeta\left(x_{i}\right)\right)\right) d X_{N}
\]
and
\[
\tilde{\mathbb{Q}}_{N, \beta}(\mu, \zeta):=\frac{1}{\tilde{\mathrm{~K}}_{N, \beta}(\mu, \zeta)} \exp \left(-\beta N^{-\frac{\mathrm{s}}{\mathrm{~d}}}\left(\mathrm{~F}_{N}\left(X_{N}, \mu\right)+N \sum_{i=1}^{N} \zeta\left(x_{i}\right)\right)\right) d X_{N}
\]
which make sense for any probability density \(\mu\) for which \(\mathrm{F}_{N}(\cdot, \mu)\) is defined, and \(\zeta\) growing fast enough at infinity. With this notation, we may rewrite
\[
d \mathbb{P}_{N, \beta}\left(X_{N}\right)=d \tilde{\mathbb{Q}}_{N, \beta}\left(\mu_{V}, \zeta\right), \quad Z_{N, \beta}=e^{-\theta N \mathcal{E}\left(\mu_{V}\right)} \tilde{\mathrm{K}}_{N, \beta}\left(\mu_{V}, \zeta\right),
\]
with the \(\zeta\) of (2.1.12).
5.1.2. Splitting with respect to the thermal equilibrium measure. It is advantageous to split with respect to \(\mu_{\theta}\), the minimizer of (2.0.3), where \(\theta=\beta N^{1-\frac{\mathrm{s}}{\mathrm{d}}}\), which may depend on \(N\). As explained already in Chapter 2, when \(\theta \gg 1, \mu_{\theta}\) can be considered as an \(N\)-dependent deterministic correction to \(\mu_{V}\).

We recall that under (A1)-(A5), in view of Propositions 2.16 and 2.19, the thermal equilibrium measure \(\mu_{\theta}\) minimizing (2.0.3) exists and satisfies
\[
h^{\mu_{\theta}}+V+\frac{1}{\theta} \log \mu_{\theta}=c_{\theta} \quad \text { in } \mathbb{R}^{\mathrm{d}}
\]
where \(c_{\theta}\) is a constant. Moreover, thanks to (2.5.5), we have that (4.1.1) holds and \(\mathrm{F}_{N}\left(\cdot, \mu_{\theta}\right)\) is well-defined.

Lemma 5.2 (Splitting formula with the thermal equilibrium measure). For any configuration \(X_{N} \in\left(\mathbb{R}^{\mathbf{d}}\right)^{N}\), we have
\[
\mathcal{H}_{N}\left(X_{N}\right)=N^{2} \mathcal{E}_{\theta}\left(\mu_{\theta}\right)-\frac{N}{\theta} \sum_{i=1}^{N} \log \mu_{\theta}\left(x_{i}\right)+\mathrm{F}_{N}\left(X_{N}, \mu_{\theta}\right),
\]
where \(\mathcal{E}_{\theta}\) is as in (2.0.3) and \(\mathrm{F}_{N}\) as in (4.1.2).

Proof. Similarly as in (5.1.2), it suffices to rewrite \(\mathcal{H}_{N}\left(X_{N}\right)\) as
\[
\mathcal{H}_{N}\left(X_{N}\right)=\frac{1}{2} \iint_{\triangle^{c}} \mathrm{~g}(x-y) d\left(\sum_{i=1}^{N} \delta_{x_{i}}\right)(x) d\left(\sum_{i=1}^{N} \delta_{x_{i}}\right)(y)+N \int_{\mathbb{R}^{\mathrm{d}}} V(x) d\left(\sum_{i=1}^{N} \delta_{x_{i}}\right)(x),
\]
and expand the integral after writing \(\sum_{i=1}^{N} \delta_{x_{i}}=N \mu_{\theta}+\left(\sum_{i=1}^{N} \delta_{x_{i}}-N \mu_{\theta}\right)\), to find
\[
\begin{aligned}
\mathcal{H}_{N}\left(X_{N}\right) & =N^{2} \mathcal{E}\left(\mu_{\theta}\right)+N \iint_{\triangle^{c}} \mathrm{~g}(x-y) d\left(\sum_{i=1}^{N} \delta_{x_{i}}-N \mu_{\theta}\right)(x) d \mu_{\theta}(y) \\
& +N \int_{\mathbb{R}^{\mathrm{d}}} V(x)\left(\sum_{i=1}^{N} \delta_{x_{i}}-N \mu_{\theta}\right)+\mathrm{F}_{N}\left(X_{N}, \mu_{\theta}\right) \\
& =N^{2} \mathcal{E}\left(\mu_{\theta}\right)+N \int_{\mathbb{R}^{\mathrm{d}}}\left(h^{\mu_{\theta}}+V\right) d\left(\sum_{i=1}^{N} \delta_{x_{i}}-N \mu_{\theta}\right)+\mathrm{F}_{N}\left(X_{N}, \mu_{\theta}\right)
\end{aligned}
\]
Inserting (5.1.8), we obtain
\[
\mathcal{H}_{N}\left(X_{N}\right)=N^{2} \mathcal{E}\left(\mu_{\theta}\right)-\frac{N}{\theta}\left(\sum_{i=1}^{N} \log \mu_{\theta}\left(x_{i}\right)-N \int_{\mathbb{R}^{\mathrm{d}}} \mu_{\theta} \log \mu_{\theta}\right)+\mathrm{F}_{N}\left(X_{N}, \mu_{\theta}\right),
\]
hence the result by definition of \(\mathcal{E}_{\theta}\). \(\square\)

This splitting works out nicely when inserted into the Gibbs measure definition: it then yields as an alternate to (5.1.4)
\[
d \mathbb{P}_{N, \beta}\left(X_{N}\right)=\frac{e^{-\theta N \mathcal{E}_{\theta}\left(\mu_{\theta}\right)}}{Z_{N, \beta}} \exp \left(-\beta N^{-\frac{\mathrm{s}}{\mathrm{~d}}} \mathrm{~F}_{N}\left(X_{N}, \mu_{\theta}\right)\right) d \mu_{\theta}\left(x_{1}\right) \ldots d \mu_{\theta}\left(x_{N}\right) .
\]
The measure is thus made absolutely continuous with respect to the probability measure \(\mu_{\theta}^{\otimes N}\) instead of the (nonintegrable) Lebesgue measure \(d X_{N}\) in (5.1.4), and a confinement potential is no longer needed. The only disadvantage to this more precise description is that \(\mu_{\theta}\) still depends on \(N\), but this is remedied by the fact that we can have precise estimates for \(\mu_{\theta}\) in \(\Sigma\), as seen in Theorem 2.2. We can thus rewrite
\[
d \mathbb{P}_{N, \beta}\left(X_{N}\right)=\frac{1}{\mathrm{~K}_{N, \beta}\left(\mu_{\theta}\right)} \exp \left(-\beta N^{-\frac{\mathrm{s}}{\mathrm{~d}}} \mathrm{~F}_{N}\left(X_{N}, \mu_{\theta}\right)\right) d \mu_{\theta}\left(x_{1}\right) \ldots d \mu_{\theta}\left(x_{N}\right),
\]
where we let, for any probability density \(\mu\),
\[
\mathrm{K}_{N, \beta}(\mu):=\int_{\left(\mathbb{R}^{\mathrm{d}}\right)^{N}} \exp \left(-\beta N^{-\frac{\mathrm{s}}{\mathrm{~d}}} \mathrm{~F}_{N}\left(X_{N}, \mu\right)\right) d \mu\left(x_{1}\right) \ldots d \mu\left(x_{N}\right)
\]

Definition 5.3. The modulated Gibbs measure \({ }^{1}\) with respect to a reference probability density \(\mu\) is defined by
\[
d \mathbb{Q}_{N, \beta}(\mu):=\frac{1}{\mathrm{~K}_{N, \beta}(\mu)} \exp \left(-\beta N^{-\frac{\mathrm{s}}{\mathrm{~d}}} \mathrm{~F}_{N}\left(X_{N}, \mu\right)\right) d \mu^{\otimes N}\left(X_{N}\right) .
\]

\footnotetext{
\({ }^{1}\) by analogy with the modulated energy, but it could also be called a relative Gibbs measure. Its connection with the modulated energy and modulated free energy is explored in [RS23b].
}

Using the definition, we have thus obtained
\[
d \mathbb{P}_{N, \beta}=d \mathbb{Q}_{N, \beta}\left(\mu_{\theta}\right), \quad Z_{N, \beta}=\exp \left(-\theta N \mathcal{E}_{\theta}\left(\mu_{\theta}\right)\right) \mathrm{K}_{N, \beta}\left(\mu_{\theta}\right) .
\]

In both cases, we have thus reduced to studying \(\mathrm{F}_{N}\), whose main properties were studied in the previous chapter.

When one wishes to go back and forth between the two representations (5.1.14) and (5.1.11), one may use that for \(\mu>0\),
\[
\begin{aligned}
& \frac{\tilde{\mathrm{K}}_{N, \beta}(\mu, \zeta)}{\mathrm{K}_{N, \beta}(\mu)} \\
& =\frac{1}{\mathrm{~K}_{N, \beta}(\mu)} \int_{\left(\mathbb{R}^{\mathrm{d}}\right)^{N}} \exp \left(-\beta N^{-\frac{\mathrm{s}}{\mathrm{~d}}}\left(\mathrm{~F}_{N}\left(X_{N}, \mu\right)+N \sum_{i=1}^{N} \zeta\left(x_{i}\right)\right)-\sum_{i=1}^{N} \log \mu\left(x_{i}\right)\right) d \mu^{\otimes N}\left(X_{N}\right) \\
& =\mathbb{E}_{\mathbb{Q}_{N, \beta}(\mu)}\left(\exp \left(-\beta N^{1-\frac{\mathrm{s}}{\mathrm{~d}}} \sum_{i=1}^{N} \zeta\left(x_{i}\right)-\sum_{i=1}^{N} \log \mu\left(x_{i}\right)\right)\right) \\
& =\exp \left(-\theta N \int_{\mathbb{R}^{\mathrm{d}}} \zeta d \mu-N \int_{\mathbb{R}^{\mathrm{d}}} \mu \log \mu\right) \mathbb{E}_{\mathbb{Q}_{N, \beta}(\mu)}\left(e^{\mathrm{Fluct}_{\mu}(-\theta \zeta-\log \mu)}\right)
\end{aligned}
\]
where
\[
\operatorname{Fluct}_{\mu}(\xi):=\sum_{i=1}^{N} \xi\left(x_{i}\right)-N \int_{\mathbb{R}^{d}} \xi d \mu
\]

A relative entropy control can be deduced from the rewriting of the Gibbs measure by splitting combined with the lower bound for \(\mathrm{F}_{N}\). It ensures that the Gibbs measure is close to \(\mu_{\theta}^{\otimes N}\) when \(\beta \ll 1\). This observation is due to Zhenfu Wang [Wan24].

Remark 5.4 (Concentration in relative entropy around the thermal equilibrium measure). Assume \(\mathrm{s}>0\). Let the normalized relative entropy \(H_{N}\) be defined \({ }^{2}\) by
\[
H_{N}\left(f_{N} \mid \mu^{\otimes N}\right)=N \int_{\left(\mathbb{R}^{\mathrm{d}}\right)^{N}} f_{N} \log \frac{f_{N}}{\mu^{\otimes N}} d X_{N}
\]
Then we have
\[
\frac{1}{N^{2}} H_{N}\left(\mathbb{Q}_{N, \beta}(\mu) \mid \mu^{\otimes N}\right) \leq C \beta,
\]
for \(C\) depending only on \(\mathrm{d}, \mathrm{s}\) and \(\|\mu\|_{L^{\infty}}\). In particular,
\[
\frac{1}{N^{2}} H_{N}\left(\mathbb{P}_{N, \beta} \mid \mu_{\theta}^{\otimes N}\right) \leq C \beta,
\]
where \(\mu_{\theta}\) is the thermal equilibrium measure.
Proof. By definition of the relative entropy and (5.1.13), we have
\[
\frac{\mathbb{Q}_{N, \beta}(\mu)}{\mu^{\otimes N}}=\frac{1}{\mathrm{~K}_{N, \beta}(\mu)} \exp \left(-\beta N^{-\frac{\mathrm{s}}{\mathrm{~d}}} \mathrm{~F}_{N}\left(X_{N}, \mu\right)\right)
\]

\footnotetext{
\({ }^{2}\) It is the quantity \(\frac{1}{N^{2}} H_{N}\) which quantifies the convergence of \(f_{N}\) to \(\mu^{\otimes N}\), see the discussion at the beginning of Section 6.2.5.
}
hence by definition (5.1.18) we find that
\[
\begin{aligned}
H_{N}\left(\mathbb{Q}_{N, \beta}(\mu) \mid \mu^{\otimes N}\right)+ & H_{N}\left(\mu^{\otimes N} \mid \mathbb{Q}_{N, \beta}(\mu)\right) \\
& =-\beta N^{1-\frac{\mathrm{s}}{\mathrm{~d}}}\left(\int_{\left(\mathbb{R}^{\mathrm{d}}\right)^{N}} \mathrm{~F}_{N}\left(X_{N}, \mu\right) d \mathbb{Q}_{N, \beta}(\mu)-\int_{\left(\mathbb{R}^{\mathrm{d}}\right)^{N}} \mathrm{~F}_{N}\left(X_{N}, \mu\right) d \mu^{\otimes N}\right)
\end{aligned}
\]
For the second integral in the right-hand side, we compute as in (5.2.25) below that
\[
\int_{\left(\mathbb{R}^{d}\right)^{N}} \mathrm{~F}_{N}\left(X_{N}, \mu\right) d \mu^{\otimes N}=-\frac{N}{2} \iint \mathrm{~g}(x-y) d \mu(x) d \mu(y) \leq 0
\]
under the assumption \(\mathrm{s}>0\), while for the first, we insert the lower bound (4.2.11), written as
\[
\mathrm{F}_{N}\left(X_{N}, \mu\right) \geq-C N^{1+\frac{\mathrm{s}}{\mathrm{~d}}} .
\]
By nonnegativity of the relative entropy, we thus obtain as claimed
\[
H_{N}\left(\mathbb{Q}_{N, \beta}(\mu) \mid \mu^{\otimes N}\right) \leq C \beta N^{2} .
\]
The second relation follows by (5.1.14). \(\square\)

\subsection*{5.2. Free energy bounds and concentration}
5.2.1. Lower bound for the (free) energy. The properties of \(\mathrm{F}_{N}\) shown in Chapter 4 allow us to immediately deduce a few statements. The first is a bound on the free energy obtained from using that \(\mathrm{F}_{N}\) is (almost) bounded below. Combining (5.1.1), Corollary 4.14 and the fact that \(\zeta \geq 0\), we easily obtain

Corollary 5.5 (First energy lower bound). If \(\mu_{V} \in L^{\infty}\left(\mathbb{R}^{\mathrm{d}}\right)\), then for any configuration \(X_{N}\) in \(\left(\mathbb{R}^{\mathrm{d}}\right)^{N}\), we have
\[
\mathcal{H}_{N}\left(X_{N}\right) \geq N^{2} \mathcal{E}\left(\mu_{V}\right)+N \sum_{i=1}^{N} \zeta\left(x_{i}\right)-\left(\frac{N}{2 \mathrm{~d}} \log \left(N\left\|\mu_{V}\right\|_{L^{\infty}}\right)\right) \mathbf{1}_{\mathrm{s}=0}-C\left\|\mu_{V}\right\|_{L^{\infty}}^{\frac{\mathrm{s}}{\mathrm{~d}}} N^{1+\frac{\mathrm{s}}{\mathrm{~d}}} \mathbf{1}_{\mathrm{s} \geq 0},
\]
where \(C\) depends only on d and s . In particular
\[
\min \mathcal{H}_{N} \geq N^{2} \mathcal{E}\left(\mu_{V}\right)-\left(\frac{N}{2 \mathrm{~d}} \log \left(N\left\|\mu_{V}\right\|_{L^{\infty}}\right)\right) \mathbf{1}_{\mathrm{s}=0}-C\left\|\mu_{V}\right\|_{L^{\infty}}^{\frac{\mathrm{s}}{\mathrm{~d}}} N^{1+\frac{\mathrm{s}}{\mathrm{~d}}} \mathbf{1}_{\mathrm{s} \geq 0} .
\]

This lower bound easily translates into a lower bound for the free energy \(-\frac{1}{\beta} \log Z_{N, \beta}\) or the generic modulated free energy \(-\frac{1}{\beta} \log \mathrm{~K}_{N, \beta}(\mu)\) of (5.1.12).

Corollary 5.6 (Upper bound for the partition function - thermal equilibrium measure version). Assume that \(\mu\) and \(\mu_{\theta}\) are \(L^{\infty}\) probability densities. Then for all \(\beta>0\), and for \(N\) large enough, we have
\[
\log \mathrm{K}_{N, \beta}(\mu) \leq \beta\left(\frac{N}{2 \mathrm{~d}} \log \left(N\|\mu\|_{L^{\infty}}\right)\right) \mathbf{1}_{\mathrm{s}=0}+C \beta N\|\mu\|_{L^{\infty}}^{\frac{\mathrm{s}}{\mathrm{~d}}} \mathbf{1}_{\mathrm{s} \geq 0}
\]
and
\[
-\frac{1}{\beta} \log Z_{N, \beta} \geq N^{2-\frac{\mathrm{s}}{\mathrm{~d}}} \mathcal{E}_{\theta}\left(\mu_{\theta}\right)-\left(\frac{N}{2 \mathrm{~d}} \log \left(N\left\|\mu_{\theta}\right\|_{L^{\infty}}\right)\right) \mathbf{1}_{\mathrm{s}=0}-C N\left\|\mu_{\theta}\right\|_{L^{\infty}}^{\frac{\mathrm{s}}{\mathrm{~d}}} \mathbf{1}_{\mathrm{s} \geq 0},
\]
where \(C\) depends only on s and d .
Proof. It suffices to insert the result of Corollary 4.14 into (5.1.12) or (5.1.10). \(\square\)

We next turn to the analogous result expressed with the regular equilibrium measure.
Corollary 5.7 (Upper bound for the partition function - regular equilibrium measure version). Assume (A1)-(A4) so that \(\mu_{V}\) exists and is compactly supported. Assume also that \(\mu_{V}\) has a bounded density. Then for all \(\beta>0\) and for \(N\) large enough, we have
\[
-\frac{1}{\beta} \log Z_{N, \beta} \geq N^{2-\frac{\mathrm{s}}{\mathrm{~d}}} \mathcal{E}\left(\mu_{V}\right)-\left(\frac{N}{2 \mathrm{~d}} \log \left(N\left\|\mu_{V}\right\|_{L^{\infty}}\right)\right) \mathbf{1}_{\mathrm{s}=0}-C N\left\|\mu_{V}\right\|_{L^{\infty}}^{\frac{\mathrm{s}}{\mathrm{~d}}} \mathbf{1}_{\mathrm{s} \geq 0}-\frac{N}{\beta} C_{\zeta},
\]
where \(C\) depends only on s and d , and \(C_{\zeta}\) depends on the integral in (A4) and on \(\zeta\).
Proof. We insert (5.2.1) into (1.1.6) and obtain
\[
\begin{aligned}
\log Z_{N, \beta} \leq-\beta N^{2-\frac{\mathrm{s}}{\mathrm{~d}}} \mathcal{E}\left(\mu_{V}\right)+\beta \frac{N}{2 \mathrm{~d}} \log \left(N\left\|\mu_{V}\right\|_{L^{\infty}}\right) \mathbf{1}_{\mathrm{s}=0} & +\beta C N\left\|\mu_{V}\right\|_{L^{\infty}}^{\frac{\mathrm{s}}{\mathrm{~d}}} \mathbf{1}_{\mathrm{s} \geq 0} \\
& +\log \int_{\left(\mathbb{R}^{\mathrm{d}}\right)^{N}} \exp \left(-\theta \sum_{i=1}^{N} \zeta\left(x_{i}\right)\right) d X_{N} .
\end{aligned}
\]
By separation of variables,
\[
\log \int_{\left(\mathbb{R}^{\mathrm{d}}\right)^{N}} \exp \left(-\theta \sum_{i=1}^{N} \zeta\left(x_{i}\right)\right) d X_{N}=N \log \int_{\mathbb{R}^{\mathrm{d}}} \exp (-\theta \zeta(x)) d x
\]
In view of (2.1.14) we have \(\zeta \geq \mathrm{g}+V-C\), thus in view of (A4) the last integral above converges. Either \(\theta\) is fixed and it is a fixed constant, or \(\theta \rightarrow+\infty\) as \(N \rightarrow \infty\) and since \(\zeta \geq 0\) the integral in the right-hand side converges monotonically to \(|\{\zeta=0\}|=|\omega|\). Thus in all cases, we obtain the result. \(\square\)

Remark 5.8. As discussed in the proof, \(C_{\zeta}\) is bounded below by a positive constant independent of \(N\), thus the estimate is less good than (5.2.4), particularly when \(\beta\) is small, illustrating again that the thermal equilibrium measure provides a more precise description than the reg-ular equilibrium measure.

To obtain a converse bound on the free energy, it will be more convenient to work in the "blown-up scale" which we now introduce.
5.2.2. Rescaling the energy by blow up. We now define potentials and electric fields in blown-up coordinates \(x^{\prime}=N^{1 / \mathrm{d}} x\), which turn out to be more natural in several instances. For a measure \(\mu\) we let \(\mu^{\prime}(x)=\mu\left(x N^{-1 / \mathrm{d}}\right)\) and observe that if \(\mu\) is a probability density then \(\int_{\mathbb{R}^{\mathrm{d}}} \mu^{\prime}=N\). We let
\[
x_{i}^{\prime}=N^{1 / \mathrm{d}} x_{i}, \quad X_{N}^{\prime}=\left(x_{1}^{\prime}, \ldots, x_{N}^{\prime}\right)
\]
be the blown-up configuration. Analogously to (4.1.2), we may define
\[
\mathrm{F}\left(X_{N}^{\prime}, \mu^{\prime}\right)=\frac{1}{2} \iint_{\triangle^{c}} \mathrm{~g}(x-y) d\left(\sum_{i=1}^{N} \delta_{x_{i}^{\prime}}-\mu^{\prime}\right)(x) d\left(\sum_{i=1}^{N} \delta_{x_{i}^{\prime}}-\mu^{\prime}\right)(y),
\]
where this time the subscript \(N\) is absent. Changing variables in (5.2.7) we find the rescaling formula for the modulated energy
\[
N^{-\frac{\mathrm{s}}{\mathrm{~d}}}\left(\mathrm{~F}_{N}\left(X_{N}, \mu\right)+\left(\frac{N}{2 \mathrm{~d}} \log N\right) \mathbf{1}_{\mathrm{s}=0}\right)=\mathrm{F}\left(X_{N}^{\prime}, \mu^{\prime}\right) .
\]

This explains the recurring appearance of the additive term \(\left(\frac{N}{2 \mathrm{~d}} \log N\right) \mathbf{1}_{\mathrm{s}=0}\) in the logarithmic case \(\mathrm{s}=0\), and in that case one should think of the full sum \(\mathrm{F}_{N}\left(X_{N}, \mu\right)+\left(\frac{N}{2 \mathrm{~d}} \log N\right) \mathbf{1}_{\mathrm{s}=0}\) as being the energy, instead of just \(\mathrm{F}_{N}\left(X_{N}, \mu\right)\).

We have seen in Remark 4.15 that we expect \(\mathrm{F}_{N}\left(X_{N}, \mu\right)+\left(\frac{N}{2 \mathrm{~d}} \log N\right) \mathbf{1}_{\mathrm{s}=0}\) to be of order \(N^{1+\frac{\mathrm{s}}{\mathrm{d}}}\), this way in view of (5.2.8) the blown-up energy \(\mathrm{F}\left(X_{N}^{\prime}, \mu^{\prime}\right)\) will be of order \(N\). In other words, \(\mathrm{F}\left(X_{N}^{\prime}, \mu^{\prime}\right)\) then becomes proportional to the number of points, or to the volume \(N^{1 / \mathrm{d}}|\Sigma|\) effectively occupied by the zoomed gas.

We may now drop the primes and consider the following general definition.
Definition 5.9 (Blown-up scale modulated electric energy). For any configuration \(X_{N} \in\) \(\left(\mathbb{R}^{\mathrm{d}}\right)^{N}\) and any density \(\mu\) with \(\int_{\mathbb{R}^{\mathrm{d}}} \mu=N\), the blown-up scale modulated energy is defined by
\[
\mathrm{F}\left(X_{N}, \mu\right):=\frac{1}{2} \iint_{\triangle^{c}} \mathrm{~g}(x-y) d\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mu\right)(x) d\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mu\right)(y) .
\]

We may now define a general blown-up scale partition function and modulated Gibbs measure.

Definition 5.10 (Blown-up modulated Gibbs measure and partition function). Let \(\mu\) be a bounded density with \(\int_{\mathbb{R}^{\mathrm{d}}} \mu=N\) an integer, we let
\[
\mathrm{K}_{\beta}(\mu):=N^{-N} \int_{\left(\mathbb{R}^{\mathrm{d}}\right)^{N}} \exp \left(-\beta \mathrm{F}\left(X_{N}, \mu\right)\right) d \mu^{\otimes N}\left(X_{N}\right)
\]
and
\[
d \mathbb{Q}_{\beta}(\mu):=\frac{1}{N^{N} \mathrm{~K}_{\beta}(\mu)} \exp \left(-\beta \mathrm{F}\left(X_{N}, \mu\right)\right) d \mu^{\otimes N}\left(X_{N}\right)
\]
where we omit \(N\) from the notation since we can recover it from \(\int_{\mathbb{R}^{\mathrm{d}}} \mu\).
In view of (5.2.8) we have
\[
\log \mathrm{K}_{N, \beta}(\mu)=\log \mathrm{K}_{\beta}\left(\mu^{\prime}\right)+\beta\left(\frac{N}{2 \mathrm{~d}} \log N\right) \mathbf{1}_{\mathrm{s}=0}
\]
where \(\mu^{\prime}\) is the blown-up of \(\mu\) as above.
The upper bound of (5.2.3) becomes in blown-up scale
\[
\log \mathrm{K}_{\beta}(\mu) \leq C \beta N\|\mu\|_{L^{\infty}}^{\frac{\mathrm{s}}{\mathrm{~d}}} \mathbf{1}_{\mathrm{s} \geq 0} .
\]

The choice of temperature/energy scaling with \(\beta N^{-\frac{\mathrm{s}}{\mathrm{d}}}\) made in (1.1.5) becomes more transparent after blow-up: when (5.2.8) is inserted into (1.1.5), we may write using the above definition that
\[
d \mathbb{P}_{N, \beta}\left(X_{N}\right)=\frac{1}{N^{N} \mathrm{~K}_{\beta}\left(\mu_{\theta}^{\prime}\right)} \exp \left(-\beta \mathrm{F}\left(X_{N}, \mu_{\theta}^{\prime}\right)\right) d\left(\mu_{\theta}^{\prime}\right)^{\otimes N}\left(X_{N}\right)=d \mathbb{Q}_{\beta}\left(\mu_{\theta}^{\prime}\right)
\]

We can give an electric interpretation of F similarly as what was done in Chapter 4.
Analogously to (4.1.4), define
\[
h_{N}^{\mu}\left[X_{N}\right]:=\int_{\mathbb{R}^{\mathrm{d}}} \mathrm{~g}(\cdot-y) d\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mu\right)(y) \quad h_{N, \vec{\eta}}^{\mu}\left[X_{N}\right]:=\int_{\mathbb{R}^{\mathrm{d}}} \mathrm{~g}(\cdot-y) d\left(\sum_{i=1}^{N} \delta_{x_{i}}^{\left(\eta_{i}\right)}-\mu\right)(y) .
\]

Dropping the \(\left[X_{N}\right]\) and \(\mu\), they solve (in extended space)
\[
\begin{gathered}
-\operatorname{div}\left(|y|^{\gamma} \nabla h_{N}\right)=\mathrm{c}_{\mathrm{d}}\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mu \delta_{\mathbb{R}^{\mathrm{d}}}\right) \quad \text { in } \mathbb{R}^{\mathrm{d}+\mathrm{k}}, \\
-\operatorname{div}\left(|y|^{\gamma} \nabla h_{N, \vec{\eta}}\right)=\mathrm{c}_{\mathrm{d}}\left(\sum_{i=1}^{N} \delta_{x_{i}}^{\left(\eta_{i}\right)}-\mu \delta_{\mathbb{R}^{\mathrm{d}}}\right) \quad \text { in } \mathbb{R}^{\mathrm{d}+\mathrm{k}} .
\end{gathered}
\]
Similarly as (4.2.13) we define instead
\[
\mathrm{r}_{i}:=\frac{1}{4} \min \left(\min _{i \neq j}\left|x_{i}-x_{j}\right|,\|\mu\|_{L^{\infty}}^{-1 / \mathrm{d}}\right) .
\]

The lower bound for F deduced from (4.2.11) is in this setting
\[
\mathrm{F}\left(X_{N}, \mu\right) \geq-C\|\mu\|_{L^{\infty}}^{\frac{\mathrm{s}}{\mathrm{~d}}} N \mathbf{1}_{\mathrm{s} \geq 0},
\]
with \(C\) depending only on d and s. It is of order \(N\), as announced.
We next record here the equivalent of the discrepancy bounds of Lemma 4.25 at the blown-up scale.

Lemma 5.11 (Control of charge discrepancy, blown-up scale). Let \(X_{N}\) be a configuration in \(\left(\mathbb{R}^{\mathrm{d}}\right)^{N}\), let \(h_{N}\) be associated via (5.2.16), and let \(\Omega\) be a set of finite perimeter and \(\Omega_{\delta}\) as in (4.4.2). Let \(D(\Omega)=\int_{\Omega} d\left(\sum_{i=1}^{N} \delta_{x_{i}}-\mu\right)\). We have, for a constant \(C>0\) depending only on d and s,
\begin{itemize}
\item[-] in the Coulomb case, if \(D(\Omega) \geq 0\), for any \(\|\mu\|_{L^{\infty}}^{-1 / \mathrm{d}}<\delta \leq N^{1 / \mathrm{d}}\),
\end{itemize}
\[
\left(D(\Omega)-\|\mu\|_{\left.L^{\infty}\left|\Omega_{\delta} \backslash \Omega\right|\right)_{+}^{2}} \leq C \frac{\left|\partial \Omega_{\delta}\right|}{\delta} \int_{\Omega_{\delta} \backslash \Omega}\left|\nabla h_{N, \mathrm{r}}\right|^{2}\right.
\]
- in the Coulomb case, if \(D(\Omega) \leq 0\), for any \(-N^{1 / \mathrm{d}} \leq \delta<-\|\mu\|_{L^{\infty}}^{-1 / \mathrm{d}}\),
\[
\left(D(\Omega)+\|\mu\|_{L^{\infty}}\left|\Omega \backslash \Omega_{\delta}\right|\right)_{-}^{2} \leq C \frac{|\partial \Omega|}{\delta} \int_{\Omega \backslash \Omega_{\delta}}\left|\nabla h_{N, \mathrm{r}}\right|^{2}
\]
- in the Riesz case, if \(D(\Omega) \geq 0\), for any \(\|\mu\|_{L^{\infty}}^{-1 / \mathrm{d}}<\delta \leq N^{1 / \mathrm{d}}\),
\[
\left(D(\Omega)-\|\mu\|_{\left.L^{\infty}\left|\Omega_{\delta} \backslash \Omega\right|\right)_{+}^{2}} \leq C\left(\frac{\left|\Omega_{\delta}\right|}{\left|\partial \Omega_{\delta}\right|}\right)^{\gamma} \frac{\left|\Omega_{\delta}\right|}{\delta} \int_{\left(\Omega_{\delta} \backslash \Omega\right) \times \mathbb{R}^{\mathrm{k}}}|y|^{\gamma}\left|\nabla h_{N, \mathrm{r}}\right|^{2}\right.
\]
- in the Riesz case, if \(D(\Omega) \leq 0\), for any \(-N^{1 / \mathrm{d}} \leq \delta<-\|\mu\|_{L^{\infty}}^{-1 / \mathrm{d}}\),
\[
\left(D(\Omega)+\|\mu\|_{L^{\infty}\left|\Omega \backslash \Omega_{\delta}\right|}\right)_{-}^{2} \leq C\left(\frac{|\Omega|}{|\partial \Omega|}\right)^{\gamma} \frac{|\Omega|}{\delta} \int_{\left(\Omega \backslash \Omega_{\delta}\right) \times \mathbb{R}^{\mathrm{k}}}|y|^{\gamma}\left|\nabla h_{N, \mathrm{r}}\right|^{2} .
\]
5.2.3. Upper bound for the free energy, thermal equilibrium version. To complement this lower bound, we present an upper bound based on Garcia-Zelada's Jensen argument [GZ19] (as used in the proof of Theorem 3.3). This is done in the blown-up scale. As an alternate, the proof of Proposition 5.17 below will be done at the original scale.

Lemma 5.12. If \(0<\mathrm{s}<\mathrm{d}\), for any bounded nonnegative density \(\mu\) such that \(\int_{\mathbb{R}^{\mathrm{d}}} \mu=N\), we have
\[
\log \mathrm{K}_{\beta}(\mu) \geq 0 .
\]

Proof. Starting from (5.2.10) and using Jensen's inequality, we may then write
\[
\log \mathrm{K}_{\beta}(\mu) \geq-\frac{\beta}{\left(\int_{\mathbb{R}^{d}} \mu\right)^{N}} \int_{\left(\mathbb{R}^{d}\right)^{N}} \mathrm{~F}\left(X_{N}, \mu\right) d \mu^{\otimes N}\left(X_{N}\right) .
\]
We next insert (5.2.9) to obtain, since \(\int_{\mathbb{R}^{\mathrm{d}}} \mu=N\),
\[
\begin{array}{rl}
\int_{\left(\mathbb{R}^{\mathrm{d}}\right)^{N}} & \mathrm{~F}\left(X_{N}, \mu\right) d \mu^{\otimes N}\left(X_{N}\right) \\
= & \frac{1}{2} \int_{\left(\mathbb{R}^{\mathrm{d}}\right)^{N}}\left(\sum_{i \neq j} \mathrm{~g}\left(x_{i}-x_{j}\right)-2 \sum_{i=1}^{N} \int_{\mathbb{R}^{\mathrm{d}}} \mathrm{~g}\left(x_{i}-y\right) d \mu(y)\right. \\
& \left.\quad+\iint_{\mathbb{R}^{\mathrm{d}} \times \mathbb{R}^{\mathrm{d}}} \mathrm{~g}(x-y) d \mu(x) d \mu(y)\right) d \mu^{\otimes N}\left(X_{N}\right) \\
= & \frac{1}{2}\left(N(N-1) N^{N-2}-2 N N^{N-1}+N^{N}\right) \iint_{\left(\mathbb{R}^{\mathrm{d}}\right)^{2}} \mathrm{~g}(x-y) d \mu(x) d \mu(y) \\
= & -\frac{N^{N-1}}{2} \iint_{\left(\mathbb{R}^{\mathrm{d}}\right)^{2}} \mathrm{~g}(x-y) d \mu(x) d \mu(y)
\end{array}
\]
It follows that
\[
\log \mathrm{K}_{\beta}(\mu) \geq \frac{\beta}{2 N} \iint_{\left(\mathbb{R}^{\mathrm{d}}\right)^{2}} \mathrm{~g}(x-y) d \mu(x) d \mu(y) .
\]
Since s is assumed to be positive, \(\mathrm{g} \geq 0\) and this yields the desired result. \(\square\)

The case \(\mathrm{s} \leq 0\) is more delicate. The above proof can be seen to give (after a change of scales, assuming \(\mu\) compactly supported for instance) that \(\log \mathrm{K}_{\beta}(\mu) \geq-C \beta N \mathrm{~g}\left(N^{\frac{1}{\mathrm{~d}}}\right)\) which is not the optimal bound. A better bound, proportional to \(N\), can be obtained by a form of superadditivity property of \(\log \mathrm{K}_{\beta}\) (see also Chapter 8) after partitioning the support of \(\mu\) into regions of size that should be taken to depend on \(\beta\) if one seeks a sharp estimate as \(\beta \rightarrow 0\). We present here a much simpler proof than the one originally used in [AS21] and that gives a better result if \(\mathrm{d} \geq 3\).

In order to do so we need extra assumptions which ensure that \(\mu\) 's tails are thin. Let us define
\[
\chi(\beta)= \begin{cases}1 & \text { if } \mathrm{s}>0 \text { or } \beta \geq 1 \\ \beta^{\frac{\mathrm{s}}{\mathrm{~d}-\mathrm{s}}}|\log \beta|+1 & \text { if } \mathrm{s} \leq 0 \text { and } \beta \leq 1,\end{cases}
\]
a quantity which will appear repeatedly.
The assumptions are:

There exists a set \(\Lambda\) with piecewise \(C^{1}\) boundary, s.t. \(\mu \geq m>0\) in \(\Lambda\)
with (if \(\mu\left(\Lambda^{c}\right) \neq 0\) and \(\mathrm{s} \leq 0\) )
\[
\frac{1}{\mu\left(\Lambda^{c}\right)} \iint_{\left(\Lambda^{c}\right)^{2}} \mathrm{~g}(x-y) d \mu(x) d \mu(y) \geq-C \chi(\beta) N .
\]

In Theorem 2.2 we have seen that, in the Coulomb cases, under suitable assumptions on \(V, \Sigma\) being the compact support of \(\mu_{V}\), from (2.5.24) and (2.5.28) we have \(\mu_{\theta}\left(\Sigma^{c}\right) \leq \frac{C}{\sqrt{\theta}}=\) \(C \beta^{-1 / 2} N^{\frac{\mathrm{s}-\mathrm{d}}{2 \mathrm{~d}}}\) and \(\mu_{\theta} \geq m>0\) (independent of \(N\) ) in \(\Sigma\). Moreover by scaling, if \(\mu\) is the
blown-up of \(\mu_{\theta}\) and \(\Sigma^{\prime}\) the blown-up of \(\Sigma\), remembering that we are treating the case \(\mathrm{s} \leq 0\) and using (2.1.1), we have
\[
\begin{gathered}
\iint_{\left(\left(\Sigma^{\prime}\right)^{c}\right)^{2}} \mathrm{~g}(x-y) d \mu(x) d \mu(y)=N^{2-\frac{\mathrm{s}}{\mathrm{~d}}} \iint_{\left(\Sigma^{c}\right)^{2}} \mathrm{~g}(x-y) d \mu_{\theta}(x) d \mu_{\theta}(y)-N^{2} \log N^{1 / \mathrm{d}} \mu_{\theta}\left(\Sigma^{c}\right)^{2} \mathbf{1}_{\mathrm{s}=0} \\
\geq 2 N^{2-\frac{\mathrm{s}}{\mathrm{~d}}} \iint_{\left(\Sigma^{c}\right)^{2}}\left(\mathrm{~g}(x)_{-} \wedge \mathrm{g}_{-}(y)-C\right) d \mu_{\theta}(x) d \mu_{\theta}(y)-N^{2} \log N^{1 / \mathrm{d}} \mu_{\theta}\left(\Sigma^{c}\right)^{2} \mathbf{1}_{\mathrm{s}=0} \\
\geq-C N^{2-\frac{\mathrm{s}}{\mathrm{~d}}} \mu_{\theta}\left(\Sigma^{c}\right)-N^{2} \log N^{1 / \mathrm{d}} \mu_{\theta}\left(\Sigma^{c}\right)^{2} \mathbf{1}_{\mathrm{s}=0},
\end{gathered}
\]
where we used (2.5.6), which is true if (A5) holds. Therefore,
\[
\begin{aligned}
& \frac{1}{\mu\left(\left(\Sigma^{\prime}\right)^{c}\right)} \iint_{\left(\left(\Sigma^{\prime}\right)^{c}\right)^{2}} \mathrm{~g}(x-y) d \mu(x) d \mu(y) \\
& =\frac{1}{N \mu_{\theta}\left(\Sigma^{c}\right)} \iint_{\left(\left(\Sigma^{\prime}\right)^{c}\right)^{2}} \mathrm{~g}(x-y) d \mu(x) d \mu(y) \geq-C N^{1-\frac{\mathrm{s}}{\mathrm{~d}}}-C \beta^{-\frac{1}{2}} N^{\frac{\mathrm{s}-\mathrm{d}}{2 \mathrm{~d}}+1} \log N \mathbf{1}_{\mathrm{s}=0}
\end{aligned}
\]

We may check that in view of (5.2.27), the right-hand side is \(\geq-C \chi(\beta) N\) as long as \(\beta \geq \theta_{0} N^{\frac{\mathrm{s}}{\mathrm{d}}-1}\) for some \(\theta_{0}>0\), which is equivalent to \(\theta \geq \theta_{0}>0\), hence we can consider always satisfied. Thus, these assumptions are verified for the blown-up thermal equilibrium measure with \(\Lambda=\Sigma^{\prime}\), at least in the Coulomb case.

To partition the support, we may use the following tiling lemma, adapted from [SS15a, Lemma 6.5], that we will use several times in later chapters.

Lemma 5.13 (Tiling with quantized cells). Assume the set \(\Lambda\) is such that \(\partial \Lambda\) is \(C^{1}\), and the density \(\mu\) is bounded below in \(\Lambda\) by a constant \(m>0\). There exists a constant \(C>0\) depending on \(m\), such that, given any \(R \geq 1\), there exists for any \(n \in \mathbb{N}^{*}\) a collection \(\mathcal{K}\) of closed hyperrectangles in \(\Lambda\) with disjoint interiors, whose sidelengths are between \(R\) and \(R+R^{1-\mathrm{d}} m^{-1}\), and which are such that
\[
\{x \in \Lambda, \operatorname{dist}(x, \partial \Lambda) \geq C R\} \subset \bigcup_{K \in \mathcal{K}} K:=\Lambda_{\mathrm{int}} \subset\{x \in \Lambda, \operatorname{dist}(x, \partial \Lambda) \geq R\},
\]
and
\[
\forall K \in \mathcal{K}, \quad \int_{K} \mu \in \mathbb{N} .
\]
Moreover, if \(\Lambda\) is a hyperrectangle with \(\int_{\Lambda} \mu\) an integer, then \(\mathcal{K}\) can be constructed so that
\[
\bigcup_{K \in \mathcal{K}} K=\Lambda ;
\]
and if \(\Lambda\) is not a hyperrectangle, the same tiling into (5.2.34) with (5.2.33) can be performed with \(K\) 's belonging to the larger class of sets of piecewise \(C^{1}\) boundary and diameter bounded by \(C R\).

Proof. Let us first look at dimension \(\mathrm{d}=1\). Then \(\Lambda\) is an interval, say \((a, b)\) over which \(\mu \geq m\). We let \(t_{0}=a\), and for each \(k \geq 1, t_{k}\) be the minimal value \(\geq t_{k-1}+R\) such that
\[
\int_{t_{k-1}}^{t_{k}} \mu(x) d x \in \mathbb{N} .
\]

By definition we have
\[
m\left(t_{k}-\left(t_{k-1}+R\right)\right) \leq \int_{t_{k-1}+R}^{t_{k}} \mu(x) d x \leq 1
\]
hence
\[
R \leq t_{k}-t_{k-1} \leq R+\frac{1}{m} .
\]
We take \(\mathcal{K}\) to be the family of intervals \(\left(t_{k}, t_{k-1}\right)\) and obtain the result.
Let us now consider \(\mathrm{d} \geq 2\). For each \(\vec{k}\), we let \(t_{\vec{k}, 0}=-\infty\) and define by induction \(t_{\vec{k}, l}\) to be the smallest \(t \geq t_{\vec{k}, l-1}+R\) such that
\[
\int_{k_{1} R}^{\left(k_{1}+1\right) R} d x_{1} \ldots \int_{k_{\mathrm{d}-1} R}^{\left(k_{\mathrm{d}-1}+1\right) R} d x_{\mathrm{d}-1} \int_{t_{\vec{k}, l-1}}^{t} d u \mu\left(x_{1}, \ldots, x_{\mathrm{d}-1}, u\right) \in \mathbb{N}
\]
We next consider the hyperrectangles \(\left[k_{1} R,\left(k_{1}+1\right) R\right] \times \cdots \times\left[k_{\mathrm{d}-1} R,\left(k_{\mathrm{d}-1}+1\right) R\right] \times\left[t_{\vec{k}, l}, t_{\vec{k}, l+1}\right]\). If such a rectangle \(K\) is entirely contained in \(\Lambda\), then we have \(\mu(x) \geq m\) for each \(x \in K\), and so by definition of \(t_{\vec{k}, l}\) we must have
\[
\begin{aligned}
& m R^{\mathrm{d}-1}\left(t_{\vec{k}, l}-\left(t_{\vec{k}, l-1}+R\right)\right) \\
& \quad \leq \int_{k_{1} R}^{\left(k_{1}+1\right) R} d x_{1} \ldots \int_{k_{\mathrm{d}-1} R}^{\left(k_{\mathrm{d}-1}+1\right) R} d x_{\mathrm{d}-1} \int_{t_{\vec{k}, l-1}+R}^{t_{\vec{k}, l}} d u \mu\left(x_{1}, \ldots, x_{\mathrm{d}-1}, u\right) \leq 1,
\end{aligned}
\]
hence
\[
R \leq t_{\vec{k}, l}-t_{\vec{k}, l-1} \leq R+\frac{1}{m R^{\mathrm{d}-1}}
\]

We then define \(\mathcal{K}\) to be the collection of such hyperrectangles which are entirely included in \(\{x \in \Lambda, \operatorname{dist}(x, \partial \Lambda)>R\}\). By construction, (5.2.33) is satisfied, the sidelengths of the rectangle are as desired by (5.2.36), and (5.2.32) holds by arguing as above in (5.2.35) and using the regularity of \(\partial \Lambda\).

The case of \(\Lambda\) equal to a hyperrectangle is even easier and follows from the same proof. If we want to completely tile \(\Lambda\), it suffices to split the boundary layer \(\Lambda \backslash \Lambda_{\text {int }}\) into cells of diameter \(\leq C R\), which is possible by the same reasoning (using that \(\mu \geq m>0\) and that the layer has "width" at least \(R\) ). \(\square\)

We now proceed to obtaining a lower bound for \(\log \mathrm{K}_{\beta}\) in the case \(\mathrm{s} \leq 0\).
Proposition 5.14. Assume \(\mathrm{s} \leq 0\). Then, if \(\mu\) is a bounded nonnegative density such that \(\int_{\mathbb{R}^{\mathrm{d}}} \mu=N\) and (5.2.28)-(5.2.29) hold and if
\[
\theta \geq \theta_{0}>0
\]
where \(\theta\) is as in (3.2.4), we have
\[
\log \mathrm{K}_{\beta}(\mu) \geq-C \beta \chi(\beta) N
\]
where \(\chi\) is as in (5.2.27), and \(C>0\) depends only on \(\mathrm{d}, \mathrm{s},\|\mu\|_{L^{\infty}}, \theta_{0}\) and the constants in the assumptions.

Proof. Let us apply Lemma 5.13 to \(\Lambda\) as in the assumptions, and let us denote \(Q_{i}\), \(i=1, \ldots, p\) the cells of diameter \(\leq C R\) constructed via the last statement in the lemma (so they are not necessarily hyperrectangles, and partition all of \(\Lambda\) ) and \(n_{i}=\int_{Q_{i}} d \mu\) integer. We also let \(\mu_{i}=\mu \mathbf{1}_{Q_{i}}\). Finally, we let \(\mu_{0}:=\mu-\sum_{i=1}^{p} \mu_{i}=\mu \mathbf{1}_{\Lambda^{c}}\), for which \(n_{0}:=\int \mu_{0}\) must also be integer.

Returning to the definition (5.2.10), and decomposing \(\mu=\sum_{i=0}^{p} \mu_{i}\) we may write
\[
\mu^{\otimes N}=\left(\sum_{i=0}^{p} \mu_{i}\right)^{\otimes N} \geq \frac{N!}{n_{0}!\ldots n_{p}!} \prod_{i=0}^{p} \mu_{i}^{\otimes n_{i}}
\]
hence
\[
\begin{aligned}
\mathrm{K}_{\beta}(\mu) & \geq N^{-N} \frac{N!}{n_{0}!\ldots n_{p}!} \int \exp \left(-\beta \mathrm{F}\left(X_{N}, \mu\right)\right) d\left(\prod_{i=0}^{p} \mu_{i}^{\otimes n_{i}}\right)\left(X_{N}\right) \\
& =\frac{N!\prod_{i=0}^{p} n_{i}^{n_{i}}}{N^{N} \prod_{i=0}^{p} n_{i}!} \int \exp \left(-\beta \mathrm{F}\left(X_{N}, \mu\right)\right) d\left(\prod_{i=0}^{p} \frac{\mu_{i}^{\otimes n_{i}}}{n_{i}^{n_{i}}}\right)\left(X_{N}\right)
\end{aligned}
\]
Thus, using Jensen's inequality, we find
\[
\log \mathrm{K}_{\beta}(\mu) \geq \log \frac{N!\prod_{i=0}^{p} n_{i}^{n_{i}}}{N^{N} \prod_{i=0}^{p} n_{i}!}-\beta \int \mathrm{F}\left(X_{N}, \mu\right) d\left(\prod_{i=0}^{p} \frac{\mu_{i}^{\otimes n_{i}}}{n_{i}^{n_{i}}}\right)\left(X_{N}\right) .
\]
First, with Stirling's formula and since \(\sum_{i} n_{i}=N\), we have
\[
\log \frac{N!\prod_{i=0}^{p} n_{i}^{n_{i}}}{N^{N} \prod_{i=0}^{p} n_{i}!}=\sum_{i=0}^{p} O\left(\log n_{i}\right) .
\]
Secondly, we separate the points into batches by letting \(I_{i}=\left\{n_{i}, \ldots, n_{i+1}-1\right\}\) so that \(\{1, \ldots, N\}=\cup_{i=0}^{p} I_{i}\) and \(X_{N}^{i}=\left\{x_{k}\right\}_{k \in I_{i}}\) and we may expand F as
\[
\begin{aligned}
& \mathrm{F}\left(X_{N}, \mu\right)=\sum_{i=0}^{p} \mathrm{~F}\left(X_{N}^{i}, \mu_{i}\right) \\
& \qquad \begin{aligned}
+ & \frac{1}{2} \sum_{0 \leq i \neq j \leq p}\left(\sum_{k \in I_{i}, l \in I_{j}} \mathrm{~g}\left(x_{k}-x_{l}\right)-\sum_{k \in I_{i}} \int \mathrm{~g}\left(x_{k}-y\right) d \mu_{j}(y)\right. \\
& \left.-\sum_{k \in I_{j}} \mathrm{~g}\left(x_{k}-y\right) d \mu_{i}(y)+\iint \mathrm{g}(x-y) d \mu_{i}(x) d \mu_{j}(y)\right)
\end{aligned}
\end{aligned}
\]
Integrating against \(d\left(\prod_{i=0}^{p} \frac{\mu_{i}^{\otimes n_{i}}}{n_{i}^{n_{i}}}\right)\) we find
\[
\int \mathrm{F}\left(X_{N}, \mu\right) d\left(\prod_{i=0}^{p} \frac{\mu_{i}^{\otimes n_{i}}}{n_{i}^{n_{i}}}\right)\left(X_{N}\right)=\sum_{i=0}^{p} \frac{1}{n_{i}^{n_{i}}} \int \mathrm{~F}\left(X_{N}^{i}, \mu_{i}\right) d \mu_{i}^{\otimes n_{i}}\left(X_{N}^{i}\right)
\]
after noticing that the integral of the second line in (5.2.42) vanishes. Computing as in (5.2.25), we thus find
\[
\int \mathrm{F}\left(X_{N}, \mu\right) d\left(\prod_{i=0}^{p} \frac{\mu_{i}^{\otimes n_{i}}}{n_{i}^{n_{i}}}\right)\left(X_{N}\right) \geq-\frac{1}{2} \sum_{i=0}^{p} \frac{1}{n_{i}} \iint \mathrm{~g}(x-y) d \mu_{i}(x) d \mu_{i}(y) .
\]

Combining with (5.2.40) and (5.2.41), we have obtained
\[
\log \mathrm{K}_{\beta}(\mu) \geq \frac{\beta}{2} \sum_{i=0}^{p} \frac{1}{n_{i}} \iint \mathrm{~g}(x-y) d \mu_{i}(x) d \mu_{i}(y)+O\left(\log n_{i}\right) .
\]
This can be bounded below by
\[
\begin{aligned}
& \log \mathrm{K}_{\beta}(\mu) \\
& \geq \frac{\beta}{2} \frac{1}{n_{0}} \iint_{\left(\Lambda^{c}\right)^{2}} \mathrm{~g}(x-y) d \mu(x) d \mu(y)-C \log n_{0}+\sum_{i=1}^{p}\left(-\frac{\beta}{2} n_{i}\left|\mathrm{~g}\left(\operatorname{diam}\left(\operatorname{supp} \mu_{i}\right)\right)\right|-C \log n_{i}\right) .
\end{aligned}
\]
Since the support of \(\mu_{i}\) is of size \(\in[R, C R]\) for \(i \geq 1\), and \(n_{i}=O\left(R^{\mathrm{d}}\right)\) since \(\mu\) has bounded density, we have \(p \leq C \frac{N}{R^{\mathrm{d}}}\) and using also (5.2.29), we arrive at
\[
\begin{aligned}
\log \mathrm{K}_{\beta}(\mu) \geq-C \frac{N}{R^{\mathrm{d}}}\left(\frac{\beta}{2} R^{\mathrm{d}}|\mathrm{~g}(R)|\right. & +C \log R)-C \beta \chi(\beta) N-C \log N \\
\geq & -C N\left(\frac{\log R}{R^{\mathrm{d}}}-\beta \mathrm{g}(R)\right)-C \beta \chi(\beta) N-C \log N,
\end{aligned}
\]
where \(C\) depends only on \(\mathrm{s} \leq 0, \mathrm{~d}\) and the constants in the assumptions. Optimizing over \(R\) leads to the choice
\[
R= \begin{cases}1 & \text { if } \beta \geq 1 \\ \beta^{-\frac{1}{\mathrm{~d}-\mathrm{s}}} & \text { if } \beta \leq 1\end{cases}
\]
for which we find by definition (5.2.27)
\[
-C N\left(\frac{\log R}{R^{\mathrm{d}}}-\beta \mathrm{g}(R)\right) \geq-C N \beta^{1+\frac{\mathrm{s}}{\mathrm{~d}-\mathrm{s}}}|\log \beta|=-C N \beta \chi(\beta) .
\]
On the other hand \(\log N\) can be absorbed into \(\beta \chi(\beta) N\) because the assumption (5.2.37) implies that \(C \beta \chi(\beta) \geq \frac{\log N}{N}\). The conclusion then follows from inserting into (5.2.45). \(\square\)

This concludes the proof of the converse to (5.2.13) in all cases.
Corollary 5.15 (Bound on the reduced free energy). Let \(\mu\) be a bounded nonnegative density with \(\int_{\mathbb{R}^{\mathrm{d}}} \mu=N\). If \(\mathrm{s} \leq 0\), assume (5.2.28)-(5.2.29) and (5.2.37). Then
\[
\left|\log \mathrm{K}_{\beta}(\mu)\right| \leq C \beta \chi(\beta) N
\]
where \(C>0\) depends only on \(\mathrm{s}, \mathrm{d},\|\mu\|_{L^{\infty}}\) and the constants in the assumptions.
We can translate this into a bound at the original scale, and inserting into (5.1.14), an approximation for the original free energy.

Corollary 5.16 (First approximation of the free energy). Assume \(\mu_{\theta}\) satisfies the assumptions of the previous corollary, where \(\theta\) as in (2.0.3) \({ }^{3}\)
\[
\left|\log Z_{N, \beta}+\theta N \mathcal{E}_{\theta}\left(\mu_{\theta}\right)-\left(\frac{\beta}{2 \mathrm{~d}} N \log N\right) \mathbf{1}_{\mathrm{s}=0}\right| \leq C \beta \chi(\beta) N
\]
where \(C\) depends only on \(\mathrm{d}, \mathrm{s},\left\|\mu_{\theta}\right\|_{L^{\infty}}\) and the constants in the assumptions.
We emphasize that these bounds are valid for all \(\beta\) and \(N\) (within the range (5.2.37) for \(\mathrm{s} \leq 0\) ), so that we may let \(\beta\) depend on \(N\).

\footnotetext{
3which we have seen is proven at least in the Coulomb case on the basis of Theorem 2.2.
}
5.2.4. Upper bound for the free energy, equilibrium measure version. We next describe how to obtain the analogous results to the previous subsection for the free energy relative to the standard equilibrium measure as in (5.1.7).

Proposition 5.17. Assume \(\mu\) is a bounded probability density with support \(\Sigma\), and that \(\zeta=0\) in \(\Sigma\). Then, letting \(\tilde{\mathrm{K}}_{N, \beta}(\mu, \zeta)\) be as in (5.1.5), we have
\[
\log \tilde{\mathrm{K}}_{N, \beta}(\mu, \zeta) \geq-N \int \mu \log \mu+\left(\frac{\beta N}{2 \mathrm{~d}} \log N\right) \mathbf{1}_{\mathrm{s}=0}-C \beta \chi(\beta) N,
\]
and in particular, if \(\mu_{V}\) exists and has compact support, then for all \(\beta\), we have
\[
\log Z_{N, \beta} \geq-\theta N \mathcal{E}_{\theta}\left(\mu_{V}\right)+\left(\frac{\beta N}{2 \mathrm{~d}} \log N\right) \mathbf{1}_{\mathrm{s}=0}-C \beta \chi(\beta) N,
\]
where \(C>0\) depends only on d, s and \(\|\mu\|_{L^{\infty}}\), resp. \(\left\|\mu_{V}\right\|_{L^{\infty}}\).
Proof. Starting from (5.1.5) and using that \(\zeta=0\) in \(\Sigma\), the support of \(\mu\), we have
\[
\begin{aligned}
\tilde{\mathrm{K}}_{N, \beta}(\mu, \zeta) & \geq \int_{(\Sigma)^{N}} \exp \left(-\beta N^{-\frac{\mathrm{s}}{\mathrm{~d}}} \mathrm{~F}_{N}\left(X_{N}, \mu\right)\right) d X_{N} \\
& =\int_{(\Sigma)^{N}} \exp \left(-\beta N^{-\frac{\mathrm{s}}{\mathrm{~d}}} \mathrm{~F}_{N}\left(X_{N}, \mu\right)-\sum_{i=1}^{N} \log \mu\left(x_{i}\right)\right) d \mu^{\otimes N}\left(X_{N}\right)
\end{aligned}
\]
Applying Jensen's inequality, we then find
\[
\log \tilde{\mathrm{K}}_{N, \beta}(\mu, \zeta) \geq \int_{\Sigma^{N}}\left(-\beta N^{-\frac{\mathrm{s}}{\mathrm{~d}}} \mathrm{~F}_{N}\left(X_{N}, \mu\right)-\sum_{i=1}^{N} \log \mu\left(x_{i}\right)\right) d \mu^{\otimes N}\left(X_{N}\right)
\]
Reasoning as in (5.2.25) (except we are now working at the usual scale) we obtain
\[
\log \tilde{\mathrm{K}}_{N, \beta}(\mu, \zeta) \geq-\beta N^{-\frac{\mathrm{s}}{\mathrm{~d}}}\left(-\frac{N}{2} \iint_{\Sigma^{2}} \mathrm{~g}(x-y) d \mu(x) d \mu(y)\right)-N \int \mu \log \mu .
\]
If \(\mathrm{s}>0\) then \(\mathrm{g} \geq 0\) and the result follows. If \(\mathrm{s} \leq 0\), we argue as in the proof of Proposition 5.14 and split \(\mu=\sum_{i=1}^{p} \mu_{i}\) where \(\mu_{i}\) is supported in \(Q_{i}\), cell of diameter \(\leq R N^{-\frac{1}{\mathrm{~d}}}\), with the \(Q_{i}\) 's forming a partition of \(\Sigma, N \int_{Q_{i}} \mu_{i}=n_{i}\), an integer. We then obtain, as in (5.2.40),
\[
\begin{aligned}
& 5.2 .53) \quad \log \tilde{\mathrm{K}}_{N, \beta}(\mu, \zeta) \\
& \geq \log \frac{N!\prod_{i=1}^{p}\left(n_{i} / N\right)^{n_{i}}}{\prod_{i=1}^{p} n_{i}!}+\int\left(-\beta N^{-\frac{\mathrm{s}}{\mathrm{~d}}} \mathrm{~F}_{N}\left(X_{N}, \mu\right)-\sum_{i=1}^{N} \log \mu\left(x_{i}\right)\right) d\left(\prod_{i=1}^{p} \frac{\mu_{i}^{\otimes n_{i}}}{\left(n_{i} / N\right)^{n_{i}}}\right)\left(X_{N}\right) .
\end{aligned}
\]
First, using Stirling's formula and \(\sum_{i} n_{i}=N\), we have
\[
\log \frac{N!\prod_{i=1}^{p}\left(n_{i} / N\right)^{n_{i}}}{\prod_{i=1}^{p} n_{i}!}=\log \frac{N!\prod_{i=1}^{p} n_{i}^{n_{i}}}{N^{N} \prod_{i=1}^{p} n_{i}!}=\sum_{i=1}^{p} O\left(\log n_{i}\right) .
\]

Separating the points into batches, and integrating, we obtain as in (5.2.43) and (5.2.44) that
\[
\begin{aligned}
& 2.55) \int \mathrm{F}_{N}\left(X_{N}, \mu\right) d\left(\prod_{i=1}^{p} \frac{\mu_{i}^{\otimes n_{i}}}{\left(n_{i} / N\right)^{n_{i}}}\right)\left(X_{N}\right)=\sum_{i=1}^{p} \frac{N^{n_{i}}}{n_{i}^{n_{i}}} \int \mathrm{~F}_{N}\left(X_{N}^{i}, \mu_{i}\right) d \mu_{i}^{\otimes n_{i}}\left(X_{N}^{i}\right) \\
& \begin{aligned}
=\frac{1}{2} \sum_{i=1}^{p} \frac{N^{n_{i}}}{n_{i}^{n_{i}}}\left(n_{i}\left(n_{i}-1\right)\left(\frac{n_{i}}{N}\right)^{n_{i}-2}-2 n_{i} N\left(\frac{n_{i}}{N}\right)^{n_{i}-1}\right. & \left.+N^{2}\left(\frac{n_{i}}{N}\right)^{n_{i}}\right) \iint \mathrm{g}(x-y) d \mu_{i}(x) d \mu_{i}(y) \\
& =-\frac{1}{2} \sum_{i=1}^{p} \frac{N^{2}}{n_{i}} \iint \mathrm{~g}(x-y) d \mu_{i}(x) d \mu_{i}(y) .
\end{aligned}
\end{aligned}
\]
Also
\[
\int \sum_{i=1}^{N} \log \mu\left(x_{i}\right) d\left(\prod_{i=1}^{p} \frac{\mu_{i}^{\otimes n_{i}}}{\left(n_{i} / N\right)^{n_{i}}}\right)\left(X_{N}\right)=\sum_{i=1}^{p} n_{i} \frac{N}{n_{i}} \int \log \mu d \mu_{i}=N \int \mu \log \mu .
\]
It follows that
\[
\begin{aligned}
& \log \tilde{\mathrm{K}}_{N, \beta}(\mu, \zeta) \\
& \quad \geq \sum_{i=1}^{p} O\left(\log n_{i}\right)+\frac{\beta}{2} N^{-\frac{\mathrm{s}}{\mathrm{~d}}} \sum_{i=1}^{p} \frac{N^{2}}{n_{i}} \iint \mathrm{~g}(x-y) d \mu_{i}(x) d \mu_{i}(y)-N \int \mu \log \mu
\end{aligned}
\]
The sizes of the cells being \(R N^{-1 / \mathrm{d}}\), and thus \(n_{i}=O\left(R^{\mathrm{d}}\right)\) and \(p \leq C N R^{-\mathrm{d}}\), we find
\[
\begin{aligned}
& \log \tilde{\mathrm{K}}_{N, \beta}(\mu, \zeta) \\
& \quad \geq-C \frac{N}{R^{\mathrm{d}}} \log R+\frac{\beta}{2} N^{-\frac{\mathrm{s}}{\mathrm{~d}}} \sum_{i=1}^{p} \frac{N^{2}}{n_{i}} \frac{n_{i}^{2}}{N^{2}}\left(N^{\frac{\mathrm{s}}{\mathrm{~d}}} \mathrm{~g}(R)+\frac{1}{\mathrm{~d}} \log N \mathbf{1}_{\mathrm{s}=0}\right)-N \int \mu \log \mu \\
& \quad \geq-N \int \mu \log \mu+\left(\frac{\beta N}{2 \mathrm{~d}} \log N\right) \mathbf{1}_{\mathrm{s}=0}-C N\left(\frac{N}{R^{\mathrm{d}}} \log R-\frac{\beta}{2} \mathrm{~g}(R)\right)
\end{aligned}
\]
Optimizing and choosing \(R\) as in (5.2.46), we obtain the result and (5.2.50) follows from (5.1.7) after grouping terms in the form (2.0.3). \(\square\)

Combining with the converse bound in Corollary 5.7, we obtain the following equilibrium measure version of Corollary 5.16. As explained above, the estimate is less precise that that one.

Corollary 5.18 (First approximation of the free energy - equilibrium measure case). Assume (A1)-(A4) so that \(\mu_{V}\) exists and is compactly supported. Assume also that \(\mu_{V}\) has a bounded density. Then for all \(\beta>0\), and for \(N\) large enough, we have
\[
\left.\left\lvert\, \log Z_{N, \beta}+\theta N \mathcal{E}_{\theta}\left(\mu_{V}\right)-\left(\frac{\beta N}{2 \mathrm{~d}} \log N\right)\right.\right) \mathbf{1}_{\mathrm{s}=0} \mid \leq C \beta \chi(\beta) N+N C_{\zeta},
\]
where \(C\) depends only on \(\mathrm{s}, \mathrm{d}\) and \(\left\|\mu_{V}\right\|_{L^{\infty}}\) and \(C_{\zeta}\) depends only on the quantity in (A4) and on \(\zeta\).
5.2.5. Concentration bounds and minimal energy bound. We can directly deduce from the above a first concentration bound, in the form of a control in exponential moments of the next-order energy.

\subsection*{5.2.5.1. Concentration around the thermal equilibrium measure.}

