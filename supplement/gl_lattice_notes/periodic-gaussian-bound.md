# The Gaussian lower bound on a magnetic torus

This is an English rendering of the periodic argument in Sections 1–3 of the November source. The hypothesis is the sharp planar Gaussian certificate at parameter one. The earlier manuscript already gives the argument in English, including the projection with general boundary phases. [Original note](https://github.com/qihao-cheng/Abrikosov-LLL/blob/29f24fdce994ed1bf5558b639113504e1fb05a12/gl_lattice_notes/lll-test.md) · [Dated manuscript](https://github.com/qihao-cheng/Abrikosov-LLL/blob/29f24fdce994ed1bf5558b639113504e1fb05a12/paper/abrikosov_gaussian_certificate.tex)

## Normalization and the overlap weights

Use one unit of area per flux quantum. The magnetic field is $2\pi$ and a lowest-Landau-level field has the form $u(z)=e^{-\pi|z|^2/2}F(z)$ with $F$ entire. Let $\Lambda=D\mathbb Z^2$ be an oriented period lattice with $\det D=N\in\mathbb N$, fix compatible magnetic boundary phases, and write $Q=\mathbb R^2/\Lambda$. The LLL space has complex dimension $N$. Write $\langle h\rangle_Q=|Q|^{-1}\int_Qh$ for a spatial average and use the integral $L^2(Q)$ inner product for fields. For $u\ne0$ put $v=u/\|u\|_{L^2(Q)}$ and $\beta_Q=\langle |u|^4\rangle_Q/\langle |u|^2\rangle_Q^2$.

Let $Jz=iz$, $k=D^{-T}j$ for $j\in\mathbb Z^2$, and set
$$
(T_hu)(z)=e^{i\pi\operatorname{Im}(z\bar h)}u(z-h),
\qquad q_j=|\langle v,T_{Jk}v\rangle|^2.
$$
The translation preserves the prescribed boundary phases. The identity $NJ D^{-T}=DJ$ makes $q$ periodic modulo $N$. Thus $q$ lives on $G=(\mathbb Z/N\mathbb Z)^2$ and $q_0=1$, $q_j=q_{-j}\in[0,1]$.

The LLL kernel is $K(z,w)=\exp(-\pi(|z|^2+|w|^2)/2+\pi z\bar w)$. Inserting $e^{-2\pi i k\cdot w}u(w)$ in this projector reproduces a shifted entire factor and gives $e^{-\pi |k|^2/2}T_{Jk}u(z)$. The bounded modulus of a periodic field suffices for absolute convergence. Decomposition of the plane integral into translates of the cell gives the self-adjoint torus projector with the prescribed boundary phases. Taking the inner product with $v$ yields $|\rho_k/\rho_0|^2=e^{-\pi|k|^2}q_j$ for the Fourier coefficients of $\rho=|u|^2$. Parseval gives
$$
\beta_Q(u)=\sum_{j\in\mathbb Z^2}e^{-\pi|D^{-T}j|^2}q_j.
$$

## The two origin atoms

Write $U_j=T_{JD^{-T}j}$ modulo a scalar of modulus one. The Weyl commutator is the phase $e^{\pm 2\pi i(j\wedge l)/N}$. For each nonzero class $j$ some $l$ makes this phase nontrivial, so $\operatorname{tr}U_j=0$ by conjugation. It follows that the $N^2$ operators $U_j/\sqrt N$ form an orthonormal Hilbert–Schmidt basis. Parseval for $P_v=|v\rangle\langle v|$ then gives $\sum_{j\in G}q_j=N\operatorname{tr}(P_v^2)=N$.

Also $q_j=\langle P_v,\operatorname{Ad}(U_j)P_v\rangle_{\rm HS}$. Conjugation removes the scalar phases, so the adjoint action is an ordinary unitary representation of $G$. Resolving $P_v$ into character spaces shows that the finite Fourier transform of $q$ is nonnegative. For the measures below the Fourier kernel is $e^{-2\pi i x\cdot k}$. Poisson summation on the period lattice $ND^{-T}\mathbb Z^2$ gives
$$
\mu=\sum_{j\in\mathbb Z^2}q_j\,\delta_{D^{-T}j},
\qquad
\widehat\mu(\{Dh/N\})=\frac1N\sum_{j\in G}q_je^{-2\pi i j\cdot h/N}\ge0,\quad h\in\mathbb Z^2.
$$
Both origin atoms have mass one. The weights in $\mu$ describe translation overlaps of the wavefunction.

## Gaussian comparison

Let $A$ be a triangular lattice of covolume one, $A^*$ its reciprocal, and $g(x)=e^{-\pi|x|^2}$. Assume there is a real even Schwartz function $f$ with $f\le g$, $\widehat f\ge0$, $f=g$ on $A\setminus\{0\}$ and $\widehat f=0$ on $A^*\setminus\{0\}$. Poisson summation on $A$ gives $\Theta_\triangle=\sum_{a\in A}g(a)=1-f(0)+\widehat f(0)$. The overlap formula and the two unit origin atoms now give
$$
\beta_Q(u)-\Theta_\triangle
=\int_{x\ne0}(g-f)(x)\,d\mu(x)+\int_{k\ne0}\widehat f(k)\,d\widehat\mu(k)\ge0.
$$
The sums converge absolutely on each fixed cell. For a one-flux triangular state all the allowed primitive translations have overlap of modulus one. Its ratio equals $\Theta_\triangle$. It remains the same when the state is viewed on a compatible supercell. This proves sharpness across the allowed cells under the stated Gaussian assumption.

The disk arguments and later equality classification have additional steps. The [November 4 disk proof](https://github.com/qihao-cheng/Abrikosov-LLL/blob/29f24fdce994ed1bf5558b639113504e1fb05a12/paper/abrikosov_gaussian_certificate.tex) records the scope of the original assertions. The [current manuscript](../../paper/main_v2_share.tex) states the subsequent perimeter-order bounds.
