# A linear false-band estimate for periodic motifs of bounded size

**Conditional project proposition.** Assume the OpenAI manuscripts ①/②/④ in the project conventions. This argument uses only ①'s sharp Gaussian certificate and its positive off-node margin as extracted in [certificate.md](certificate.md). Fix \(\alpha>0\), an integer \(M\ge1\), and \(J=[39.75,40.25]\) in squared-radius coordinate \(s=b|\xi|^2\), \(b=\sqrt3/2\). Let \(X=\Lambda+\{z_1,\ldots,z_n\}\) be a unit-density simple periodic array, with distinct sites modulo \(\Lambda\), \(\operatorname{covol}\Lambda=n\), \(1\le n\le M\). The period need not be primitive. Then for a finite constant \(K_{\alpha,M,J}\), common to all shapes and motifs in this class,
\[
\sigma_X\{s\in J\}\le K_{\alpha,M,J}\,[E_\alpha(X)-E_\alpha(A)] .
\]
Here \(\sigma_X\) denotes the limiting periodic diffraction measure. The statement also bounds the finite-window limsup for this closed band. No uniformity as \(M\to\infty\) is claimed.

### Compactness at small excess

Suppose \(\delta_j=E_\alpha(X_j)-E_\alpha(A)\to0\). Pass to a subsequence on which \(n\le M\) is fixed. If the shortest nonzero period has length \(\ell_j\to0\), every site has its own periodic images at \(\pm k v_j\), \(1\le k\le\lfloor1/\ell_j\rfloor\). These interactions alone force \(E_\alpha(X_j)\ge2e^{-\pi\alpha}\lfloor1/\ell_j\rfloor\), impossible. Also \(\ell_j\le2\sqrt{n/\pi}\) by disk packing of the periods. A reduced basis for \(\Lambda_j\) uses a shortest primitive vector and a second vector with perpendicular length \(n/\ell_j\) and parallel component bounded by \(\ell_j/2\). Thus basis matrices admit a subsequence \(B_j\to B\) of determinant \(n\). Choose representatives \(B_j t_{ij}\) with \(t_{ij}\in[0,1]^2\); after extraction each converges modulo the limiting period.

In the periodic sharp identity, the real slack is the nonnegative per-particle pair sum of \(P_\alpha=k_\alpha-f_\alpha\). Any collision of two limiting labels modulo \(B\mathbb Z^2\) contributes at least \(2P_\alpha(0)/n>0\) in the limit, even if representatives on opposite faces must first be translated by a period. This contradicts \(\delta_j\to0\). The limiting motif is simple, and the Gaussian energies converge by summable Gaussian tails uniform on the compact set of bases and representatives. The limiting periodic configuration has zero excess.

### Equality identifies its periods

No pair at distance less than \(a=b^{-1/2}\) can occur in a zero-deficit periodic motif: each would pay positive real slack since \(s<1\). Density one is the maximal packing density for circles of diameter \(a\). For the equality classification one can repeat [the finite-cell argument](local-order.md) in a period cell using lifted Voronoi cells: upon rescaling to separation 2, each cell truncated at radius \(2/\sqrt3\) has area at least \(2\sqrt3\), and the available area per site is exactly \(2\sqrt3\). Integrating the periodic indicators counts each truncated cell once per motif site even if it crosses the fundamental-cell boundary. Equality in the cap formula forces all nonzero cap half-angles to equal \(\pi/6\) and their sum to equal \(\pi\). Thus every site has six contact neighbors in the six regular directions. A shared edge identifies adjacent frames modulo \(\pi/3\); propagation in the two basis directions realizes a full translate of a rotated \(A\). Its covering radius \(a/\sqrt3<a\) and the separation condition exclude any additional site. In particular the limiting period lattice is a sublattice of a rotated \(A\), of index \(n\).

### A reciprocal grid cannot accumulate at 40 at zero excess

In the limiting dual period lattice every vector has rational coordinates in the rotated triangular dual basis. Its squared-radius coordinate is \(x^2-xy+y^2\) for rational \(x,y\). This cannot equal 40: after clearing denominators, each nonzero value of the binary form on integers has even 2-adic valuation, since an even value forces both arguments even modulo 2; division by a square preserves parity of the valuation. But \(v_2(40)=3\). This obstruction concerns the entire period reciprocal grid, including extinct modes.

Consequently there are \(\varepsilon>0,\ u>0\), depending on \(\alpha,M,J\), such that if \(\delta<\varepsilon\), then all \(w\in\Lambda^*\) hitting \(J\) satisfy \(|s(w)-40|\ge u\). Indeed otherwise there would be a sequence with \(\delta_j\to0\) and \(s(B_j^{-\top}k_j)\to40\). The \(k_j=B_j^\top w_j\in\mathbb Z^2\) are bounded since \(J\) and the bases are bounded. A constant subsequential index would yield an impossible vector at 40 in the limiting period lattice. The interval \(J\) lies wholly in the nearest-node interval of the positive interpolation node 40.

### Paying for diffraction in both energy regimes

The limiting atom weights are \(a_w=n^{-2}|\sum_i e^{2\pi i w\cdot z_i}|^2\). For \(\delta<\varepsilon\), retain the Fourier slack of the sharp certificate: throughout \(J\), \(\widehat f_\alpha(w)\ge c_\alpha(40.25)u^2\) on the reciprocal grid, so \(\sigma_X(J)\le\delta/[c_\alpha(40.25)u^2]\). When \(\delta\ge\varepsilon\), periodic Poisson summation for the Gaussian gives
\[
\sum_{w\in\Lambda^*}e^{-\pi|w|^2/\alpha}a_w=\alpha(1+E_\alpha(X)).
\]
It follows that the band mass is at most \(\alpha e^{\pi\sup J/(b\alpha)}[1+(1+E_\alpha(A))/\varepsilon]\,\delta\). Take the larger of the two constants. The limsup for finite disk-window measures follows from vague convergence on the compact closed annulus; claiming convergence of its indicator additionally requires zero limiting boundary mass. This proves the proposition. [Periodic normalization](derivations.md) · [Bravais-sector comparison](linear-band.md)

This proof extends the bounded-motif case beyond Bravais phases, including nontrivial basis satellites. Rational denominators can grow with the period index, so the grid-exclusion argument cannot yield the general \(O(\delta)\) conjecture. A uniform estimate when the number of sites per period grows, or an obstruction with vanishing excess and unbounded mass-to-excess ratio, would materially change that question.
