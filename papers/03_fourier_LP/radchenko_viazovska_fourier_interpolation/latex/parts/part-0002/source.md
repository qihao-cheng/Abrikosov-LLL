If we take \(T\) to infinity, then we see that for all \(x^{2}\) greater than the order of the pole of \(g\) at \(i \infty\) we have
\[
f(x)=\sin \left(\pi x^{2}\right) \int_{0}^{\infty} g(1+i t) e^{-\pi x^{2} t} d t
\]
The integral on the right is simply the Laplace transform of \(g(1+i t)\) evaluated at \(\pi x^{2}\). This can be used to show that all but finitely many real zeros of \(b_{m}^{ \pm}(x)\) are of the form \(\pm \sqrt{n}\). Combined with the \(q\)-expansion of \(g(1+z)\) at infinity, this also implies that \(b_{m}^{ \pm}\)extends analytically to an entire function. Alternatively, this also follows directly from the definition (22).

Sine-sinh ratio. The function \(d_{0}^{+}(x)\) is quite special. Recall that it is defined by
\[
d_{0}^{+}(x)=\frac{1}{2} \int_{-1}^{1} \theta(z) x e^{i \pi x^{2} z} d z .
\]
Changing the contour of integration as before, we get
\[
d_{0}^{+}(x)=x \sin \left(\pi x^{2}\right) \int_{0}^{\infty} \theta(1+i t) e^{-\pi x^{2} t} d t
\]
Next, integrating the \(q\)-expansion of \(\theta\) termwise and using the identity
\[
\sum_{n \in \mathbb{Z}} \frac{(-1)^{n}}{\pi\left(x^{2}+n^{2}\right)}=\frac{1}{x \sinh (\pi x)}
\]
we find that \(d_{0}^{+}(x)\) is, in fact, an elementary function:
\[
d_{0}^{+}(x)=\frac{\sin \left(\pi x^{2}\right)}{\sinh (\pi x)} .
\]
Note that \(d_{0}^{+}(x)\) and its Fourier transform \(\widehat{d_{0}^{+}}(x)=(-i) d_{0}^{+}(x)\) both vanish at \(x= \pm \sqrt{n}\) for all \(n \geq 0\). It follows from Theorems 1 and 7 that any Schwartz function with this property is of the form \(\alpha d_{0}^{+}\).

It appears that this function was first considered by Ramanujan in [14], where he studies a number of integrals involving similar expressions, and, in particular, shows the Fourier invariance of \(d_{0}^{+}\)(see [14, eq. 34]). It is also directly related to the so-called Mordell integral [12], which played an important role in Zwegers's seminal work on mock theta functions [22].

\section*{References}
[1] B. C. Berndt, M. I. Knopp, Hecke's Theory of Modular Forms and Dirichlet Series, World Scientific (2008).
[2] H. Cohn, N. Elkies, New upper bounds on sphere packings I, Ann. of Math. (2) 157, no. 2, pp. 689-714 (2003).
[3] H. Cohn, A. Kumar, S. D. Miller, D. Radchenko, and M. S. Viazovska, The sphere packing problem in dimension 24, Ann. of Math. 185 (3), pp. 1017-1033 (2017).
[4] J. H. Curtiss, Faber polynomials and the Faber series, Amer. Math. Monthly 78, pp. 577-596 (1971).
[5] W. Duke, P. Jenkins, On the zeros and coefficients of certain weakly holomorphic modular forms, Pure Appl. Math. Q. 4, pp. 1327-1340 (2008).
[6] M. Eichler, Eine Verallgemeinerung der Abelschen Integrale, Math. Zeit. 67, pp. 267-298 (1957).
[7] J. R. Higgins, Five short stories about the cardinal series, Bull. Amer. Math. Soc. 12 (1), pp. 45-89 (1985).
[8] A. P. Guinand, Concordance and the harmonic analysis of sequences, Acta Math. 101, pp. 235-271 (1959).
[9] M. I. Knopp, Some new results on the Eichler cohomotogy of automorphic forms, Bull. Am. Math. Soc. 80, pp. 607-632 (1974).
[10] M. I. Knopp, On the growth of entire automorphic integrals, Result. Math. 8, pp. 146-152 (1985).
\begin{itemize}
\item[] [11] Y. F. Meyer, Measures with locally finite support and spectrum, Proc. Nat. Acad. Sci. 113 (12), pp. 3152-3158 (2016).
\item[] [12] L. J. Mordell, The value of the definite integral \(\int_{-\infty}^{\infty} \frac{e^{a t^{2}+b t}}{e^{c t}+d} d t\), Quarterly J. of Math 68, pp. 329-342 (1920).
\item[] [13] D. Mumford, Tata Lectures on Theta: Jacobian theta functions and differential equations, Progress in mathematics, Birkhäuser (1983).
\item[] [14] S. Ramanujan, Some Definite Integrals connected with Gauss's sums, Mess. Math. 44, pp. 75-85 (1915).
\item[] [15] C. E. Shannon, Communications in the presence of noise, Proc. IRE 37, pp. 10-21 (1949).
\item[] [16] J. D. Vaaler, Some extremal functions in Fourier analysis, Bull. Amer. Math. Soc., 12 (2), pp. 183-216 (1985).
\item[] [17] M. S. Viazovska, The sphere packing problem in dimension 8, Ann. of Math. 185 (3), pp. 991-1015 (2017).
\item[] [18] V. S. Vladimirov, Methods of the theory of generalized functions, Analytical Methods and Special Functions, 6, London (2002).
\item[] [19] E. T. Whittaker, On the functions which are represented by the expansions of the interpolation theory, Proc. Royal Soc. Edinburgh., 35, pp. 181-194 (1915).
\item[] [20] D. Zagier, Traces of singular moduli, in Motives, Polylogarithms and Hodge Theory, Part I. International Press Lecture Series (Eds. F. Bogomolov and L. Katzarkov), pp. 211-244 (2002).
\item[] [21] D. Zagier, Elliptic modular forms and their applications, in The 1-2-3 of Modular Forms (K. Ranestad, ed.), pp. 1-103, Universitext, Springer, Berlin (2008).
\item[] [22] S. Zwegers, Mock Theta Functions, Thesis, Universiteit Utrecht, 2002.
\end{itemize}

The Abdus Salam International Centre for Theoretical Physics, Str. Costiera 11, 34151 Trieste, Italy
E-mail address: danradchenko@gmail.com
École Polytechnique Fédérale de Lausanne, 1015 Lausanne, Switzerland
E-mail address: viazovska@gmail.com