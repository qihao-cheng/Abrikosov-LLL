# An exact peak on the first false shell

For each \(0<p<1\), we construct a configuration \(C_p\) of centered disk density one. Its limiting radial diffraction has an atom of mass exactly \(2p\) at the first false interpolation shell \(s=40\). Its Gaussian energy excess is \(p\Delta_\alpha\) with \(\Delta_\alpha>0\). Thus an upper bound on this atom that is \(o(\delta)\) as \(\delta\to0\) cannot hold for all configurations. The example supplies a lower obstruction. An upper bound of order \(\delta\) for arbitrary configurations is a separate question.

## Move one reciprocal shell

Use the direct and dual bases in [the experimental notes](analysis.md). The shell coordinate of \(G=u g_1+v g_2\) is \(s(G)=q(u,v)=u^2-uv+v^2\). Select \(G_0=7g_1+2g_2\), so \(q(7,2)=39\), and set \(e=G_0/|G_0|\), \(\lambda=\sqrt{40/39}\). Let \(D\) multiply the component along \(e\) by \(\lambda\) and the perpendicular component by \(\lambda^{-1}\). Set \(L=D^{-1}A\). Its covolume is one, \(L^*=D A^*\), and \(s(\pm DG_0)=40\).

There are precisely two such reciprocal vectors. If \(s(DG)=40\), then

\[
\frac{39}{40}q\ \le\ 40\ \le\ \frac{40}{39}q,
\qquad 39\le q\le\frac{1600}{39}<42.
\]

Neither 40 nor 41 is an Eisenstein norm, because 5 in 40 and 41 in 41 are primes congruent to 2 modulo 3 occurring with odd exponent. Therefore \(q=39\) and equality in the upper stretch bound forces \(G\) to be parallel to \(G_0\). Its length then forces \(G=\pm G_0\). This also proves that \(L\) is not congruent to \(A\), as \(A^*\) has no vector with \(s=40\). Montgomery’s strict minimization of the Gaussian theta sum among covolume-one planar lattices shows that \(\Delta_\alpha=E_\alpha(L)-E_\alpha(A)>0\) for every \(\alpha>0\). [Montgomery, *Minimal theta functions*, Theorem 1 (1988)](https://doi.org/10.1017/S0017089500007047)

## Separate the two phases

Let \(W_p\) be a sector with vertex at the origin and opening angle \(2\pi p\). Take the points of \(L\) in \(W_p\) and the points of \(A\) in its complement. Assign each boundary ray and the origin to only one side. Intersecting each lattice’s fundamental tiles with the corresponding sector of \(B_R\) gives point counts \(p\pi R^2+O(R+1)\) and \((1-p)\pi R^2+O(R+1)\). Indeed, only tiles meeting a boundary strip of fixed width can change the area count, and that strip has area \(O(R+1)\). In particular \(N_R=\#(C_p\cap B_R)\sim\pi R^2\).

Let \(\gamma_R=N_R^{-1}\sum_{x,y\in C_p\cap B_R}\delta_{x-y}\), including the diagonal. Test against a continuous function supported in \(B_H\), first keeping \(H\) fixed. Starting sites farther than \(H\) from the sector rays and from \(\partial B_R\) see precisely the full set of lattice neighbors within distance \(H\) in their own phase. The remaining \(O_H(R+1)\) sites each have at most \(O_H(1)\) neighbors within this range, since \(C_p\) is contained in the union of two lattices. Thus both cross-interface pairs and finite-disk boundary errors vanish upon division by \(N_R\). Writing \(\delta_\Lambda=\sum_{a\in\Lambda}\delta_a\), we obtain

\[
\gamma_R \longrightarrow (1-p)\delta_A+p\delta_L .
\]

This convergence extends to Schwartz tests. Uniformly in \(R\) and \(z\), the mass \(\gamma_R(z+B_1)\) is bounded by the maximal point count of the two full lattices in any translated unit disk. A sum over unit squares then bounds the tails of any Schwartz test uniformly. Testing against \(k_\alpha\) and subtracting the self term \(k_\alpha(0)=1\) proves

\[
\delta=E_\alpha(C_p)-E_\alpha(A)=p\Delta_\alpha.
\]

The finite intensity measure is the Fourier transform of \(\gamma_R\). Fourier transforming the tempered convergence, then using Poisson summation at covolume one, gives the limiting diffraction

\[
\sigma=(1-p)\delta_{A^*}+p\delta_{L^*}.
\]

These positive measures also converge vaguely: a smooth majorant bounds their mass on each fixed compact set, and smooth approximation gives convergence on compactly supported continuous tests. The forward atom has mass one. The radial atom at 40 has mass \(2p\), contributed solely by \(\pm DG_0\). At finite \(R\) the intensity has a density, so it assigns zero mass to a circle of zero width. Operationally one first passes to large windows at fixed annulus width and then shrinks that width. Because both reciprocal lattices are discrete, a sufficiently thin fixed annulus around 40 already isolates just the two vectors in the limiting measure.

## Energy check

The direct calculation sums \(e^{-\pi\alpha|D^{-1}a|^2}\) over \(a\ne0\). The second calculation sums \(e^{-\pi|DG|^2/\alpha}/\alpha\) over all reciprocal vectors and subtracts one. The two energy differences each use their own triangular reference. The square cutoff is 24 in each index, as in the other experiments. The stretch factors are within the range of the [Gaussian tail estimate](analysis.md). Numerical values are rounded in the table.

| \(\alpha\) | direct \(\Delta_\alpha\) | absolute direct–dual difference | \(2/\Delta_\alpha\) |
|---:|---:|---:|---:|
| 1 | \(1.53266043\,10^{-4}\) | \(2.78\,10^{-17}\) | \(1.30492\,10^4\) |
| 2 | \(2.60364251\,10^{-5}\) | \(5.03\,10^{-17}\) | \(7.68155\,10^4\) |
| 4 | \(8.82695188\,10^{-8}\) | \(4.39\,10^{-18}\) | \(2.26579\,10^7\) |

For \(p=0.01,\alpha=1\), the false-shell weight is \(0.02\) at energy excess \(1.53266043\,10^{-6}\). The interface has zero limiting density. The false peak instead comes from the strained minority phase throughout its interior. Full values are in [the false-shell table](false-shell.csv), generated by [the experiment script](run.py).
