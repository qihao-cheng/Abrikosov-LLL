---
title: "A conceptual breakthrough in sphere packing"
author: ["Henry Cohn"]
---

Henry Cohn

[原版 PDF](source.pdf) · [全部论文](../../../library.md)

On March 14, 2016, the world of mathematics received an extraordinary Pi Day surprise when Maryna Viazovska posted to the arXiv a solution of the sphere packing problem in eight dimensions \[15\]. Her proof shows that the $E_{8}$ root lattice is the densest sphere packing in eight dimensions, via a beautiful and conceptually simple argument. Sphere packing is notorious for complicated proofs of intuitively obvious facts, as well as hopelessly difficult unsolved problems, so it’s wonderful to see a relatively simple proof of a deep theorem in sphere packing. No proof of optimality had been known for any dimension above three, and Viazovska’s paper does not even address four through seven dimensions. Instead, it relies on remarkable properties of the $E_{8}$ lattice. Her proof is thus a notable contribution to the story of $E_{8}$, and more generally the story of exceptional structures in mathematics.

One measure of the complexity of a proof is how long it takes the community to digest it. By this standard, Viazovska’s proof is remarkably simple. It was understood by a number of people within a few days of her arXiv posting, and within a week it led to further progress: Abhinav Kumar, Stephen D. Miller, Danylo Radchenko, and I worked with Viazovska to adapt her methods to prove that the Leech lattice is an optimal sphere packing in twenty-four dimensions \[4\]. This is the only other case above three dimensions in which the sphere packing problem has been solved.

The new ingredient in Viazovska’s proof is a certain special function, which enforces the optimality of $E_{8}$ via the Poisson summation formula. The existence of such a function had been conjectured by Cohn and Elkies in 2003, but what sort of function it might be remained mysterious despite considerable effort. Viazovska constructs this function explicitly in terms of modular forms by using an unexpected integral transform, which establishes a new connection between modular forms and discrete geometry.

A landmark achievement like Viazovska’s deserves to be appreciated by a broad audience of mathematicians, and indeed it can be. In this article we’ll take a look at how her proof works, as well as the background and context. We won’t cover all the details completely, but we’ll see the main ideas and how they fit together. Readers who wish to read a complete proof will then be well prepared to study Viazovska’s paper \[15\] and the follow-up work on the Leech lattice \[4\]. See also de Laat and Vallentin’s survey article and interview \[13\] for a somewhat different perspective, as well as \[1\] and \[7\] for further background and references.

> [!note]- Source note
> Henry Cohn is principal researcher at Microsoft Research New England and adjunct professor of mathematics at the Massachusetts Institute of Technology. His email address is cohn@microsoft.com.

![Figure 1](<https://cdn.mathpix.com/cropped/bcc3425c-1ba7-45f9-937d-fead904f20d1-02.jpg?height=581&width=685&top_left_y=406&top_left_x=720>)

Figure 1. Maryna Viazovska solved the sphere packing problem in eight dimensions.

![Figure 1](<https://cdn.mathpix.com/cropped/bcc3425c-1ba7-45f9-937d-fead904f20d1-02.jpg?height=427&width=1235&top_left_y=1162&top_left_x=445>)

Figure 2. Henry Cohn, Abhinav Kumar, Stephen D. Miller, and Danylo Radchenko collaborated with Maryna Viazovska to extend her methods to twenty-four dimensions.

## 1. Sphere packing

The sphere packing problem asks for the densest packing of $\mathbb{R}^{n}$ with congruent balls. In other words, what is the largest fraction of $\mathbb{R}^{n}$ that can be covered by congruent balls with disjoint interiors?

Pathological packings may not have well-defined densities, but we can handle the technicalities as follows. A sphere packing $\mathcal{P}$ is a nonempty subset of $\mathbb{R}^{n}$ consisting of congruent balls with disjoint interiors. The upper density of $\mathcal{P}$ is

$$
\limsup _{r \rightarrow \infty} \frac{\operatorname{vol}\left(B_{r}^{n}(0) \cap \mathcal{P}\right)}{\operatorname{vol}\left(B_{r}^{n}(0)\right)},
$$

where $B_{r}^{n}(x)$ denotes the closed ball of radius $r$ about $x$, and the sphere packing density $\Delta_{\mathbb{R}^{n}}$ in $\mathbb{R}^{n}$ is the supremum of all the upper densities of sphere packings. In other words, we avoid technicalities by using a generous definition of the packing density. This generosity does not cause any harm, as shown by the theorem of

Groemer that there exists a sphere packing $\mathcal{P}$ for which

$$
\lim _{r \rightarrow \infty} \frac{\operatorname{vol}\left(B_{r}^{n}(x) \cap \mathcal{P}\right)}{\operatorname{vol}\left(B_{r}^{n}(x)\right)}=\Delta_{\mathbb{R}^{n}}
$$

uniformly for all $x \in \mathbb{R}^{n}$. Thus, the supremum of the upper densities is in fact achieved as the density of some packing, in the nicest possible way. Of course the densest packing is not unique, since there are any number of ways to perturb a packing without changing its overall density.

Why should we care about the sphere packing problem? Two obvious reasons are that it’s a natural geometric problem in its own right and a toy model for granular materials. A more surprising application is that sphere packings are error-correcting codes for a continuous communication channel. Real-world communication channels can be modeled using high-dimensional vector spaces, and thus high-dimensional sphere packings have practical importance.

Instead of justifying sphere packing by aspects of the problem or its applications, we’ll justify it by its solutions: a question is good if it has good answers. Sphere packing turns out to be a far richer and more beautiful topic than the bare problem statement suggests. From this perspective, the point of the subject is the remarkable structures that arise as dense sphere packings.

To begin, let’s examine the familiar cases of one, two, and three dimensions. The one-dimensional sphere packing problem is the interval packing problem on the line, which is of course trivial: the optimal density is 1. The two- and three-dimensional problems are far from trivial, but the optimal packings, shown in Figure 3, are exactly what one would expect. In particular, the sphere packing density is $\pi / \sqrt{12}=0.9068 \ldots$ in $\mathbb{R}^{2}$ and $\pi / \sqrt{18}=0.7404 \ldots$ in $\mathbb{R}^{3}$. The two-dimensional problem was solved by Thue. Giving a rigorous proof requires a genuine idea, but there exist short, elementary proofs \[8\]. The three-dimensional problem was solved by Hales \[9\] via a lengthy and complex computer-assisted proof, which was extraordinarily difficult to check but has since been completely verified using formal logic \[10\].

In both two and three dimensions, one can obtain an optimal packing by stacking layers that are packed optimally in the previous dimension, with the layers nestled together as closely as possible. Guessing this answer is not difficult, nor is computing the density of such a packing. Instead, the difficulty lies in proving that no other construction could achieve a greater density.

Unfortunately, our low-dimensional experience is poor preparation for understanding high-dimensional sphere packing. Based on the first three dimensions, it appears that guessing the optimal packing is easy, but this expectation turns out to be completely false in high dimensions. In particular, stacking optimal layers from the previous dimension does not always yield an optimal packing. (One can recursively determine the best packings in successive dimensions under such a hypothesis \[6\], and this procedure yields a suboptimal packing by the time it reaches $\mathbb{R}^{10}$.)

The sphere packing problem seems to have no simple, systematic solution that works across all dimensions. Instead, each dimension has its own idiosyncracies and charm. Understanding the densest sphere packing in $\mathbb{R}^{8}$ tells us only a little about $\mathbb{R}^{7}$ or $\mathbb{R}^{9}$, and hardly anything about $\mathbb{R}^{10}$.

Aside from $\mathbb{R}^{8}$ and $\mathbb{R}^{24}$, our ignorance grows as the dimension increases. In high dimensions, we have absolutely no idea how the densest sphere packings behave. We

![Figure 1](<https://cdn.mathpix.com/cropped/bcc3425c-1ba7-45f9-937d-fead904f20d1-04.jpg?height=445&width=1176&top_left_y=403&top_left_x=473>)

Figure 3. Fragments of optimal sphere packings in two and three dimensions, with density $\pi / \sqrt{12}=0.9068 \ldots$ in $\mathbb{R}^{2}$ and $\pi / \sqrt{18}=$ $0.7404 \ldots$ in $\mathbb{R}^{3}$.

do not know even the most basic facts, such as whether the densest packings should be crystalline or disordered. Here "do not know" does not merely mean "cannot prove," but rather the much stronger "cannot predict."

A simple greedy argument shows that the optimal density in $\mathbb{R}^{n}$ is at least $2^{-n}$. To see why, consider any sphere packing in which there is no room to add even one more sphere. If we double the radius of each sphere, then the enlarged spheres must cover space completely, because any uncovered point could serve as the center of a new sphere that would fit in the original packing. Doubling the radius multiplies volume by $2^{n}$, and so the original packing must cover at least a $2^{-n}$ fraction of $\mathbb{R}^{n}$.

That may sound appallingly low, but it is very nearly the best lower bound known. Even the most recent bounds, obtained by Venkatesh \[14\] in 2013, have been unable to improve on $2^{-n}$ by more than a linear factor in general and an $n \log \log n$ factor in special cases. As for upper bounds, in 1978 Kabatyanskii and Levenshtein \[11\] proved an upper bound of $2^{(-0.599 \ldots+o(1)) n}$, which remains essentially the best upper bound known in high dimensions. Thus, we know that the sphere packing density decreases exponentially as a function of dimension, but the best upper and lower bounds known are exponentially far apart.

Table 1 lists the best packing densities currently known in up to 36 dimensions, and Figure 4 shows a logarithmic plot. The plot has several noteworthy features:

- (1)  The curve is jagged and irregular, with no obvious way to interpolate data points from their neighbors.

- (2)  The density is clearly decreasing exponentially, but the irregularity makes it unclear how to extrapolate to estimate the decay rate as the dimension tends to infinity.

- (3)  There seem to be parity effects. Even dimensions look slightly better than odd dimensions, multiples of four are better yet, and multiples of eight are the best of all.

- (4)  Certain dimensions, most notably 24, have packings so good that they seem to pull the entire curve in their direction. The fact that this occurs is not so surprising, since one expects cross sections and stackings of great packings to be at least good, but the effect is surprisingly large.

![Figure 1](<https://cdn.mathpix.com/cropped/bcc3425c-1ba7-45f9-937d-fead904f20d1-05.jpg?height=977&width=1174&top_left_y=413&top_left_x=475>)

Figure 4. The sphere packing density is jagged and irregular, with no obvious way to interpolate data points from their neighbors.

| $n$ | density | $n$ | density | $n$ | density |
|:---|:---|:---|:---|:---|:---|
| 1 | 1.000000000 | 13 | 0.0320142921 | 25 | 0.00067721200977 |
| 2 | 0.906899682 | 14 | 0.0216240960 | 26 | 0.00026922005043 |
| 3 | 0.740480489 | 15 | 0.0168575706 | 27 | 0.00015759439072 |
| 4 | 0.616850275 | 16 | 0.0147081643 | 28 | 0.00010463810492 |
| 5 | 0.465257613 | 17 | 0.0088113191 | 29 | 0.00003414464690 |
| 6 | 0.372947545 | 18 | 0.0061678981 | 30 | 0.00002191535344 |
| 7 | 0.295297873 | 19 | 0.0041208062 | 31 | 0.00001183776518 |
| 8 | 0.253669507 | 20 | 0.0033945814 | 32 | 0.00001104074930 |
| 9 | 0.145774875 | 21 | 0.0024658847 | 33 | 0.00000414068828 |
| 10 | 0.099615782 | 22 | 0.0024510340 | 34 | 0.00000176697388 |
| 11 | 0.066238027 | 23 | 0.0019053281 | 35 | 0.00000094619041 |
| 12 | 0.049454176 | 24 | 0.0019295743 | 36 | 0.00000061614660 |

Table 1. The record sphere packing densities in $\mathbb{R}^{n}$ with $1 \leq n \leq$ 36, from Table I. 1 of \[7, pp. xix-xx\]. All numbers are rounded down.

![Figure 1](<https://cdn.mathpix.com/cropped/bcc3425c-1ba7-45f9-937d-fead904f20d1-06.jpg?height=438&width=935&top_left_y=403&top_left_x=595>)

Figure 5. The spheres in a lattice packing form a single orbit under translation (left), while those in a periodic packing can form several orbits (right). The small parallelograms are fundamental cells.

## 2. Lattices and periodic packings

How can we describe sphere packings? Random or pathological packings can be infinitely complicated, but the most important packings can generally be given a finite description via periodicity.

Recall that a lattice in $\mathbb{R}^{n}$ is a discrete subgroup of rank $n$. In other words, it consists of the integral span of a basis of $\mathbb{R}^{n}$. Equivalently, a lattice is the image of $\mathbb{Z}^{n}$ under an invertible linear operator.

A sphere packing $\mathcal{P}$ is periodic if there exists a lattice $\Lambda$ such that $\mathcal{P}$ is invariant under translation by every element of $\Lambda$. In that case, the translational symmetry group of $\mathcal{P}$ must be a lattice, since it is clearly a discrete group, and $\mathcal{P}$ consists of finitely many orbits of this group. A lattice packing is a periodic packing in which the spheres form a single orbit under the translational symmetry group (i.e., their centers form a lattice, up to translation). See Figure 5 for an illustration.

It is not known whether periodic packings attain the optimal sphere packing density in each dimension, aside from the five cases in which the sphere packing problem has been solved. They certainly come arbitrarily close to the optimal density: given an optimal packing, one can approximate it by taking the spheres contained in a large box and repeating them periodically throughout space, and the density loss is negligible if the box is large enough. However, there seems to be no reason why periodic packings should reach the exact optimum, and perhaps they don’t in high dimensions.

By contrast, lattices probably do not even come arbitrarily close to the optimal packing density in high dimensions. For example, the best periodic packing known in $\mathbb{R}^{10}$ is more than 8% denser than the best lattice packing known. Seen in this light, the optimality of lattices in $\mathbb{R}^{8}$ and $\mathbb{R}^{24}$ is not a foregone conclusion, but rather an indication that sphere packing in these dimensions is particularly simple.

To compute the density of a lattice packing, it’s convenient to view the lattice as a tiling of space with parallelotopes (the $n$-dimensional analogue of parallelograms). Given a basis $v_{1}, \ldots, v_{n}$ for a lattice $\Lambda$, the parallelotope

$$
\left\{x_{1} v_{1}+\cdots+x_{n} v_{n}: 0 \leq x_{i}<1 \text { for } i=1,2, \ldots, n\right\}
$$

is called the fundamental cell of $\Lambda$ with respect to this basis. Translating the fundamental cell by elements of $\Lambda$ tiles $\mathbb{R}^{n}$, as in Figure 5. From this perspective, a lattice sphere packing amounts to placing spheres at the vertices of such a tiling. On a global scale, there is one sphere for each copy of the fundamental cell. Thus, if the packing uses spheres of radius $r$ and has fundamental cell $C$, then its density is the ratio

$$
\frac{\operatorname{vol}\left(B_{r}^{n}\right)}{\operatorname{vol}(C)} .
$$

Both factors in this ratio are easily computed if we are given $r$ and $C$. The volume of a fundamental cell is just the absolute value of the determinant of the corresponding lattice basis; we will write it as $\operatorname{vol}\left(\mathbb{R}^{n} / \Lambda\right)$, the volume of the quotient torus, to avoid having to specify a basis. Computing the volume of a ball of radius $r$ in $\mathbb{R}^{n}$ is a multivariate calculus exercise, whose answer is

$$
\operatorname{vol}\left(B_{r}^{n}\right)=\frac{\pi^{n / 2}}{(n / 2)!} r^{n},
$$

where of course $(n / 2)!$ means $\Gamma(n / 2+1)$ when $n$ is odd. We can therefore compute the density of any lattice packing explicitly. The density of a periodic packing is equally easy to compute: if the packing consists of $N$ translates of a lattice $\Lambda$ in $\mathbb{R}^{n}$ and uses spheres of radius $r$, then its density is

$$
\frac{N \operatorname{vol}\left(B_{r}^{n}\right)}{\operatorname{vol}\left(\mathbb{R}^{n} / \Lambda\right)} .
$$

Of course the density of a packing depends on the radius of the spheres. Given a lattice with no radius specified, it is standard to use the largest radius that does not lead to overlap. The minimal vector length of a lattice $\Lambda$ is the length of the shortest nonzero vector in $\Lambda$, or equivalently the shortest distance between two distinct points in $\Lambda$. If the minimal vector length is $r$, then $r / 2$ is the largest radius that yields a packing, since that is the radius at which neighboring spheres become tangent.

## 3. The $E_{8}$ and Leech lattices

Many dimensions feature noteworthy sphere packings, but the $E_{8}$ root lattice in $\mathbb{R}^{8}$ and the Leech lattice in $\mathbb{R}^{24}$ are perhaps the most remarkable of all, with connections to exceptional structures across mathematics. In this section, we’ll construct $E_{8}$ and prove some of its basic properties. It was discovered by Korkine and Zolotareff in 1873, in the guise of a quadratic form they called $W_{8}$. We’ll give a construction much like Korkine and Zolotareff’s but more modern. The Leech lattice $\Lambda_{24}$, discovered by Leech in 1967, is similar in spirit, but more complicated. In lieu of constructing it, we will briefly summarize its properties.

To specify $E_{8}$, we just need to describe a lattice basis $v_{1}, \ldots, v_{8}$ in $\mathbb{R}^{8}$. Furthermore, only the relative positions of the basis vectors matter, so all we need to specify is their inner products with each other. All this information will be encoded by the Dynkin diagram \![\](https://cdn.mathpix.com/cropped/bcc3425c-1ba7-45f9-937d-fead904f20d1-07.jpg?height=120&width=488&top_left_y=2310&top_left_x=818) of $E_{8}$. In this diagram, the eight nodes correspond to the basis vectors, each of squared length 2. The inner product between distinct vectors is -1 if the nodes are joined by an edge, and 0 otherwise. Thus, if we number the nodes \![\](https://cdn.mathpix.com/cropped/bcc3425c-1ba7-45f9-937d-fead904f20d1-08.jpg?height=120&width=487&top_left_y=548&top_left_x=819) then the Gram matrix of inner products for this basis is given by

$$
\left(\left\langle v_{i}, v_{j}\right\rangle\right)_{1 \leq i, j \leq 8}=\left[\begin{array}{cccccccc}
2 & -1 & 0 & 0 & 0 & 0 & 0 & 0 \\
-1 & 2 & -1 & 0 & 0 & 0 & 0 & 0 \\
0 & -1 & 2 & -1 & -1 & 0 & 0 & 0 \\
0 & 0 & -1 & 2 & 0 & 0 & 0 & 0 \\
0 & 0 & -1 & 0 & 2 & -1 & 0 & 0 \\
0 & 0 & 0 & 0 & -1 & 2 & -1 & 0 \\
0 & 0 & 0 & 0 & 0 & -1 & 2 & -1 \\
0 & 0 & 0 & 0 & 0 & 0 & -1 & 2
\end{array}\right] .
$$

Before we go further, we must address a fundamental question: how do we know there really are vectors $v_{1}, \ldots, v_{8}$ with these inner products? All we need is for the matrix in (3.1) to be symmetric and positive definite, and indeed it is, although it’s not obviously positive definite. That can be checked in several ways. We’ll take the pedestrian approach of observing that the characteristic polynomial of this matrix is

$$
t^{8}-16 t^{7}+105 t^{6}-364 t^{5}+714 t^{4}-784 t^{3}+440 t^{2}-96 t+1,
$$

which clearly has no roots when $t<0$ because every term is then positive. We can now define the $E_{8}$ root lattice to be the integral span of $v_{1}, \ldots, v_{8}$. We will use this definition to derive several fundamental properties of $E_{8}$. These properties will let us determine its packing density, and they will also be essential for Viazovska’s proof.

The $E_{8}$ lattice is an integral lattice, which means all the inner products between vectors in $E_{8}$ are integers. This follows immediately from the integrality of the inner products of the basis vectors $v_{1}, \ldots, v_{8}$. Even more importantly, $E_{8}$ is an even lattice, which means the squared length of every vector is an even integer. Specifically, for $m_{1}, \ldots, m_{8} \in \mathbb{Z}$ the vector $m_{1} v_{1}+\cdots+m_{8} v_{8}$ has squared length

$$
\left|m_{1} v_{1}+\cdots+m_{8} v_{8}\right|^{2}=2 m_{1}^{2}+\cdots+2 m_{8}^{2}+\sum_{1 \leq i<j \leq 8} 2 m_{i} m_{j}\left\langle v_{i}, v_{j}\right\rangle,
$$

which is visibly even. Thus, the distances between distinct points in $E_{8}$ are all of the form $\sqrt{2 k}$ with $k=1,2, \ldots$, and in fact each of those distances does occur.

In particular, the distance between neighboring points in $E_{8}$ is $\sqrt{2}$, so we can form a packing with spheres of radius $\sqrt{2} / 2$ and density

$$
\frac{\operatorname{vol}\left(B_{\sqrt{2} / 2}^{8}\right)}{\operatorname{vol}\left(\mathbb{R}^{8} / E_{8}\right)}=\frac{\pi^{4}}{384 \operatorname{vol}\left(\mathbb{R}^{8} / E_{8}\right)} .
$$

To compute the density of the $E_{8}$ packing, all we need to compute is $\operatorname{vol}\left(\mathbb{R}^{8} / E_{8}\right)$.

To compute this volume, recall that it’s the absolute value of the determinant of the basis matrix:

$$
\operatorname{vol}\left(\mathbb{R}^{8} / E_{8}\right)=\left|\operatorname{det}\left[\begin{array}{c}
\longleftarrow v_{1} \longrightarrow \\
\longleftarrow v_{2} \longrightarrow \\
\vdots \\
\longleftarrow v_{8} \longrightarrow
\end{array}\right]\right| .
$$

However, we can write the Gram matrix $\left(\left\langle v_{i}, v_{j}\right\rangle\right)_{1 \leq i, j \leq 8}$ as the product

$$
\left[\begin{array}{c}
\longleftarrow v_{1} \longrightarrow \\
\longleftarrow v_{2} \longrightarrow \\
\vdots \\
\longleftarrow v_{8} \longrightarrow
\end{array}\right]\left[\begin{array}{cccc}
\uparrow & \uparrow & & \uparrow \\
v_{1} & v_{2} & \cdots & v_{8} \\
\downarrow & \downarrow & & \downarrow
\end{array}\right]
$$

of the basis matrix with its transpose, and thus

$$
\operatorname{det}\left(\left\langle v_{i}, v_{j}\right\rangle\right)_{1 \leq i, j \leq 8}=\operatorname{vol}\left(\mathbb{R}^{8} / E_{8}\right)^{2} .
$$

Computing the determinant of the matrix in (3.1) then shows that $\operatorname{vol}\left(\mathbb{R}^{8} / E_{8}\right)=1$. In other words, $E_{8}$ is a unimodular lattice.

Putting together our calculations, we have proved the following proposition:

**Proposition 3.1**. The $E_{8}$ lattice packing in $\mathbb{R}^{8}$ has density $\pi^{4} / 384=0.2536 \ldots$. Our calculations so far have led us to what turns out to be the densest sphere packing in $\mathbb{R}^{8}$, but it’s not obvious from this construction that $E_{8}$ is an especially interesting lattice. The $E_{8}$ lattice is in fact magnificently symmetrical, far more so than one might naively guess based on its lopsided Dynkin diagram. Its symmetry group is the $E_{8}$ Weyl group, which is generated by reflections in the hyperplanes orthogonal to each of $v_{1}, \ldots, v_{8}$. We will not make use of this group, but it’s important to keep in mind that the lattice itself is far more symmetrical than its definition. This is a common pattern when defining highly symmetrical objects.

Our density calculation for $E_{8}$ was based on its being an even unimodular lattice. In fact, $E_{8}$ is the unique even unimodular lattice in $\mathbb{R}^{8}$, up to orthogonal transformations. Even unimodular lattices exist only when the dimension is a multiple of eight, and they play a surprisingly large role in the theory of sphere packing.

The last property of $E_{8}$ we will need for Viazovska’s proof is that it is its own dual lattice, a concept we will define shortly. Given a lattice $\Lambda$ with basis $v_{1}, \ldots, v_{n}$, let $v_{1}^{*}, \ldots, v_{n}^{*}$ be the dual basis with respect to the usual inner product. In other words,

$$
\left\langle v_{i}, v_{j}^{*}\right\rangle= \begin{cases}1 & \text { if } i=j, \text { and } \\ 0 & \text { otherwise } .\end{cases}
$$

Then the dual lattice $\Lambda^{*}$ of $\Lambda$ is the lattice with basis $v_{1}^{*}, \ldots, v_{n}^{*}$. It is not difficult to check that $\Lambda^{*}$ is independent of the choice of basis for $\Lambda$; one basis-free way to characterize it is that

$$
\Lambda^{*}=\left\{y \in \mathbb{R}^{n}:\langle x, y\rangle \in \mathbb{Z} \text { for all } x \in \Lambda\right\} .
$$

The self-duality $E_{8}^{*}=E_{8}$ is a consequence of the following lemma:

**Lemma 3.2**. Every integral unimodular lattice $\Lambda$ satisfies $\Lambda^{*}=\Lambda$.

![Figure 1](<https://cdn.mathpix.com/cropped/bcc3425c-1ba7-45f9-937d-fead904f20d1-10.jpg?height=684&width=1083&top_left_y=406&top_left_x=521>)

Figure 6. Stephen D. Miller explains dual lattices and transference theorems to his graduate class on the geometry of numbers.

> [!proof]- Proof
> Let $v_{1}, \ldots, v_{n}$ be a basis of $\Lambda$, and $v_{1}^{*}, \ldots, v_{n}^{*}$ the dual basis of $\Lambda^{*}$. By construction, the basis matrix formed by $v_{1}^{*}, \ldots, v_{n}^{*}$ is the inverse of the transpose of that formed by $v_{1}, \ldots, v_{n}$, and hence $\operatorname{vol}\left(\mathbb{R}^{n} / \Lambda^{*}\right)=1 / \operatorname{vol}\left(\mathbb{R}^{n} / \Lambda\right)$. If $\Lambda$ is an integral lattice, then $\Lambda \subseteq \Lambda^{*}$, and the index of $\Lambda$ in $\Lambda^{*}$ is given by
>
> $$
> \left[\Lambda^{*}: \Lambda\right]=\operatorname{vol}\left(\mathbb{R}^{n} / \Lambda\right) / \operatorname{vol}\left(\mathbb{R}^{n} / \Lambda^{*}\right)=\operatorname{vol}\left(\mathbb{R}^{n} / \Lambda\right)^{2} .
> $$
>
> If $\Lambda$ is unimodular as well, then $\left[\Lambda^{*}: \Lambda\right]=1$ and hence $\Lambda^{*}=\Lambda$. $\square$



As mentioned above, the Leech lattice $\Lambda_{24}$ is similar to $E_{8}$ but more elaborate. It’s an even unimodular lattice in $\mathbb{R}^{24}$, but this time with no vectors of length $\sqrt{2}$, and it’s the unique lattice with these properties, up to orthogonal transformations. The nonzero vectors in $\Lambda_{24}$ have lengths $\sqrt{2 k}$ for $k=2,3, \ldots$, and of course $\Lambda_{24}^{*}=\Lambda_{24}$ because $\Lambda_{24}$ is integral and unimodular. One noteworthy property of $\Lambda_{24}$ is that it’s chiral: all of its symmetries are orientation-preserving, and the Leech lattice therefore occurs in left-handed and right-handed variants, which are mirror images of each other. (By contrast, the symmetry group of $E_{8}$ is generated by reflections, so $E_{8}$ is certainly not chiral.)

The sphere packing density of the Leech lattice is

$$
\frac{\operatorname{vol}\left(B_{1}^{24}\right)}{\operatorname{vol}\left(\mathbb{R}^{24} / \Lambda_{24}\right)}=\frac{\pi^{12}}{12!}=0.001929 \ldots,
$$

which looks awfully low, but keep in mind that the optimal density decreases exponentially as a function of dimension. In fact, the density of the Leech lattice is remarkably high, as one can see from Figure 4 and Table 1. For comparison, the best density known in $\mathbb{R}^{23}$ is $0.001905 \ldots$, which is lower than the density of the Leech lattice, and this is the only case in which the density increases from one dimension to the next in Table 1.

![Figure 1](<https://cdn.mathpix.com/cropped/bcc3425c-1ba7-45f9-937d-fead904f20d1-11.jpg?height=665&width=883&top_left_y=407&top_left_x=622>)

Figure 7. Noam Elkies developed the linear programming bounds for sphere packing with Henry Cohn.

## 4. Linear programming bounds

The underlying technique used in Viazovska’s proof is linear programming bounds for the sphere packing density in $\mathbb{R}^{n}$. These upper bounds were developed by Cohn and Elkies \[2\], based on several decades of previous work initiated by Delsarte and extended by numerous mathematicians. In this approach to sphere packing, one uses auxiliary functions with certain properties to obtain density bounds. Viazovska’s breakthrough consists of a new technique for constructing these auxiliary functions, but before we turn to her proof let’s examine the general theory and review how the bounds work. We will see that the general bounds do not refer to special dimensions such as eight and twenty-four, which makes it all the more remarkable that they can be used to solve the sphere packing problem in these dimensions.

Linear programming bounds are based on harmonic analysis. That may sound surprising, since sphere packing is a problem in discrete geometry, which at first glance seems to have little to do with the continuous problems studied in harmonic analysis. However, there is a deep connection between these fields, because the Fourier transform is essential for understanding the action of the additive group $\mathbb{R}^{n}$ on itself by translation, so much so that one can’t truly understand lattices without harmonic analysis.

Define the Fourier transform $\widehat{f}$ of an integrable function $f: \mathbb{R}^{n} \rightarrow \mathbb{R}$ by

$$
\widehat{f}(y)=\int_{\mathbb{R}^{n}} f(x) e^{-2 \pi i\langle x, y\rangle} d x
$$

Fourier inversion tells us that if $\widehat{f}$ is integrable as well, then one can similarly recover $f$ from $\widehat{f}$ :

$$
f(x)=\int_{\mathbb{R}^{n}} \widehat{f}(y) e^{2 \pi i\langle x, y\rangle} d y
$$

almost everywhere. In other words, the Fourier transform gives the unique coefficients needed to express $f$ in terms of complex exponentials.

To avoid analytic technicalities, we will focus on Schwartz functions. Recall that $f: \mathbb{R}^{n} \rightarrow \mathbb{R}$ is a Schwartz function if $f$ is infinitely differentiable, $f(x)=$ $O\left((1+|x|)^{-k}\right)$ for all $k=1,2, \ldots$, and the same holds for all the partial derivatives of $f$ (of every order). Schwartz functions behave particularly well, well enough to justify everything we’d like to do with them, and they are closed under the Fourier transform. We could get by with weaker hypotheses, but in fact Viazovska’s construction produces Schwartz functions, so we might as well focus on that case.

The significance of the Fourier transform in sphere packing is that it diagonalizes the operation of translation by any vector. Specifically, (4.1) implies that

$$
f(x+t)=\int_{\mathbb{R}^{n}} \widehat{f}(y) e^{2 \pi i\langle t, y\rangle} e^{2 \pi i\langle x, y\rangle} d y,
$$

which means that translating the input to the function $f$ by $t$ amounts to multiplying its Fourier transform $\widehat{f}(y)$ by $e^{2 \pi i\langle t, y\rangle}$. Simultaneously diagonalizing all these translation operators makes the Fourier transform an ideal tool for studying periodic structures.

The key technical tool behind linear programming bounds is the Poisson summation formula, which expresses a duality between summing a function over a lattice and summing the Fourier transform over the dual lattice, as defined in (3.2). Poisson summation says that if $f$ is a Schwartz function, then

$$
\sum_{x \in \Lambda} f(x)=\frac{1}{\operatorname{vol}\left(\mathbb{R}^{n} / \Lambda\right)} \sum_{y \in \Lambda^{*}} \widehat{f}(y) .
$$

In other words, summing $\widehat{f}$ over $\Lambda^{*}$ is almost the same as summing $f$ over $\Lambda$, with the only difference being a factor of $\operatorname{vol}\left(\mathbb{R}^{n} / \Lambda\right)$. When expressed in this form, Poisson summation looks mysterious, but it becomes far more transparent when written in the translated form

$$
\sum_{x \in \Lambda} f(x+t)=\frac{1}{\operatorname{vol}\left(\mathbb{R}^{n} / \Lambda\right)} \sum_{y \in \Lambda^{*}} \widehat{f}(y) e^{2 \pi i\langle y, t\rangle}
$$

This equation reduces to (4.2) when $t=0$, and it has a simple proof. As a function of $t$, the left side of (4.3) is periodic modulo $\Lambda$, while the right side is its Fourier series. In particular, the right side uses exactly the complex exponentials $t \mapsto e^{2 \pi i\langle y, t\rangle}$ that are periodic modulo $\Lambda$, namely those with $y \in \Lambda^{*}$ (as follows easily from (3.2)). Orthogonality let us compute the coefficient of such an exponential, and some manipulation yields $\widehat{f}(y) / \operatorname{vol}\left(\mathbb{R}^{n} / \Lambda\right)$.

Now we can state and prove the linear programming bounds, which show how to convert a certain sort of auxiliary function into a sphere packing bound. Specifically, we will use functions $f: \mathbb{R}^{n} \rightarrow \mathbb{R}$ such that $f$ is eventually nonpositive (i.e., there exists a radius $r$ such that $f(x) \leq r$ for $|x| \geq r$ ) while $\widehat{f}$ is nonnegative everywhere.

**Theorem 4.1** (Cohn and Elkies \[2\]). Let $f: \mathbb{R}^{n} \rightarrow \mathbb{R}$ be a Schwartz function and $r$ a positive real number such that $f(0)=\widehat{f}(0)>0, \widehat{f}(y) \geq 0$ for all $y \in \mathbb{R}^{n}$, and $f(x) \leq 0$ for $|x| \geq r$. Then the sphere packing density in $\mathbb{R}^{n}$ is at most $\operatorname{vol}\left(B_{r / 2}^{n}\right)$.

The name "linear programming" refers to optimizing a linear function subject to linear constraints. The optimization problem of choosing $f$ so as to minimize $r$ can be rephrased as an infinite-dimensional linear program after a change of variables, but we will not adopt that perspective here.

> [!proof]- Proof
> The proof consists of applying the contrasting inequalities $f(x) \leq 0$ and $\widehat{f}(y) \geq 0$ to the two sides of Poisson summation. We will begin by proving the theorem for lattice packings, which is the simplest case.
>
> Suppose $\Lambda$ is a lattice in $\mathbb{R}^{n}$, and suppose without loss of generality that the minimal vector length of $\Lambda$ is $r$ (since the sphere packing density is invariant under rescaling). In other words, the packing uses balls of radius $r / 2$, and its density is
>
> $$
> \frac{\operatorname{vol}\left(B_{r / 2}^{n}\right)}{\operatorname{vol}\left(\mathbb{R}^{n} / \Lambda\right)} .
> $$
>
> Proving the desired density bound $\operatorname{vol}\left(B_{r / 2}^{n}\right)$ for $\Lambda$ amounts to showing that $\operatorname{vol}\left(\mathbb{R}^{n} / \Lambda\right) \geq 1$. By Poisson summation,
>
> $$
> \sum_{x \in \Lambda} f(x)=\frac{1}{\operatorname{vol}\left(\mathbb{R}^{n} / \Lambda\right)} \sum_{y \in \Lambda^{*}} \widehat{f}(y) .
> $$
>
> Now the inequality $f(x) \leq 0$ for $|x| \geq r$ tells us that the left side of (4.4) is bounded above by $f(0)$, and the inequality $\widehat{f}(y) \geq 0$ tells us that the right side is bounded below by $\widehat{f}(0) / \operatorname{vol}\left(\mathbb{R}^{n} / \Lambda\right)$. It follows that
>
> $$
> f(0) \geq \frac{\widehat{f}(0)}{\operatorname{vol}\left(\mathbb{R}^{n} / \Lambda\right)},
> $$
>
> which yields $\operatorname{vol}\left(\mathbb{R}^{n} / \Lambda\right) \geq 1$ because $f(0)=\widehat{f}(0)>0$. The general case is almost as simple, but the algebraic manipulations are a little trickier. Because periodic packings come arbitrarily close to the optimal sphere packing density, without loss of generality we can consider a periodic packing using balls of radius $r / 2$, centered at the translates of a lattice $\Lambda \subseteq \mathbb{R}^{n}$ by vectors $t_{1}, \ldots, t_{N}$. The packing density is
>
> $$
> \frac{N \operatorname{vol}\left(B_{r / 2}^{n}\right)}{\operatorname{vol}\left(\mathbb{R}^{n} / \Lambda\right)},
> $$
>
> and so we wish to prove that $\operatorname{vol}\left(\mathbb{R}^{n} / \Lambda\right) \geq N$. We will use the translated Poisson summation formula (4.3), which after a little manipulation implies that
>
> $$
> \sum_{j, k=1}^{N} \sum_{x \in \Lambda} f\left(t_{j}-t_{k}+x\right)=\frac{1}{\operatorname{vol}\left(\mathbb{R}^{n} / \Lambda\right)} \sum_{y \in \Lambda^{*}} \widehat{f}(y)\left|\sum_{j=1}^{N} e^{2 \pi i\left\langle y, t_{j}\right\rangle}\right|^{2} .
> $$
>
> Again we apply the contrasting inequalities on $f$ and $\widehat{f}$ to the left and right sides, respectively. On the left, we obtain an upper bound by throwing away every term except when $j=k$ and $x=0$; on the right, we obtain a lower bound by throwing away every term except when $y=0$. Thus,
>
> $$
> N f(0) \geq \frac{N^{2}}{\operatorname{vol}\left(\mathbb{R}^{n} / \Lambda\right)} \widehat{f}(0),
> $$
>
> which implies that $\operatorname{vol}\left(\mathbb{R}^{n} / \Lambda\right) \geq N$ and hence that the density is at most $\operatorname{vol}\left(B_{r / 2}^{n}\right)$, as desired. $\square$



This proof technique may look absurdly inefficient. We start with Poisson summation, which expresses a deep duality, and then we recklessly throw away all the nontrivial terms, leaving only the contributions from the origin. One practical justification is that we have little choice in the matter, since we don’t know what the other terms are (they all depend on the lattice). A deeper justification is that the omitted terms are generally small, and sometimes zero, so omitting them is not as bad as it sounds.

To apply Theorem 4.1, we must choose an auxiliary function $f$. The theorem then shows how to obtain a density bound from $f$, but it says nothing about how to choose $f$ so as to minimize $r$ and hence minimize the density bound. Sadly, optimizing the auxiliary function remains an unsolved problem, and the best possible choice of $f$ is known only when $n=1,8$, or 24 .

As a first step towards solving this problem, note that we can radially symmetrize $f$, so that $f(x)$ depends only on $|x|$, because all the constraints on $f$ are linear and rotationally invariant. Then $f$ is really a function of one radial variable, as is $\widehat{f}$. Functions of one variable feel like they should be tractable, but this optimization problem turns out to be impressively subtle.

If we can’t fully optimize the choice of $f$, then what can we do? Several explicit constructions are known, but in general we must resort to numerical computation. For this purpose, it’s convenient to use auxiliary functions of the form $f(x)=$ $p\left(|x|^{2}\right) e^{-\pi|x|^{2}}$, where $p$ is a polynomial. These functions are flexible enough to approximate arbitrary radial Schwartz functions, but simple enough to be tractable. Numerical optimization then yields a high-precision approximation to the linear programming bound, which is shown in Figure 8 and Table 2.

## 5. The hunt for the magic functions

The most striking property of Figure 8 is that the upper and lower bounds in $\mathbb{R}^{n}$ seem to touch when $n=8$ or 24. In other words, there should be magic auxiliary functions that solve the sphere packing problem in these dimensions, by achieving $r=\sqrt{2}$ in Theorem 4.1 when $n=8$ and $r=2$ when $n=24$. (These values of $r$ are the minimal vector lengths in $E_{8}$ and $\Lambda_{24}$, respectively.) This is exactly what has now been proved, and the proof simply amounts to constructing an appropriate auxiliary function. Linear programming bounds do not seem to be sharp for any other $n>2$, which makes these two cases truly remarkable.

The existence of these magic functions was conjectured by Cohn and Elkies \[2\] on the basis of numerical evidence and analogies with other problems in coding theory. Further evidence was obtained by Cohn and Kumar \[3\] in the course of proving that the Leech lattice is the densest lattice in $\mathbb{R}^{24}$, while Cohn and Miller \[5\] carried out an even more detailed study of the magic functions. These calculations left no doubt that the magic functions existed: one could compute them to fifty decimal places, plot them, approximate their roots and power series coefficients, etc. They were perfectly concrete and accessible functions, amenable to exploration and experimentation, which indeed uncovered various intriguing patterns. All that was missing was an existence proof.

However, proving existence was no easy matter. There was no sign of an explicit formula, or any other characterization that could lead to a proof. Instead, the magic functions seemed to come out of nowhere.

![Figure 1](<https://cdn.mathpix.com/cropped/bcc3425c-1ba7-45f9-937d-fead904f20d1-15.jpg?height=978&width=1176&top_left_y=413&top_left_x=475>)

Figure 8. The logarithm of sphere packing density as a function of dimension. The upper curve is the numerically optimized linear programming bound, while the lower curve is the best packing currently known. The truth lies somewhere in between.

| $n$ | upper bound | $n$ | upper bound | $n$ | upper bound |
|:---|:---|:---|:---|:---|:---|
| 1 | 1.000000000 | 13 | 0.0624817002 | 25 | 0.001384190723 |
| 2 | 0.906899683 | 14 | 0.0463644893 | 26 | 0.000991023890 |
| 3 | 0.779746762 | 15 | 0.0342482621 | 27 | 0.000708229796 |
| 4 | 0.647704966 | 16 | 0.0251941308 | 28 | 0.000505254217 |
| 5 | 0.524980022 | 17 | 0.0184640904 | 29 | 0.000359858186 |
| 6 | 0.417673416 | 18 | 0.0134853405 | 30 | 0.000255902875 |
| 7 | 0.327455611 | 19 | 0.0098179552 | 31 | 0.000181708382 |
| 8 | 0.253669508 | 20 | 0.0071270537 | 32 | 0.000128843289 |
| 9 | 0.194555339 | 21 | 0.0051596604 | 33 | 0.000091235604 |
| 10 | 0.147953479 | 22 | 0.0037259420 | 34 | 0.000064522197 |
| 11 | 0.111690766 | 23 | 0.0026842799 | 35 | 0.000045574385 |
| 12 | 0.083775831 | 24 | 0.0019295744 | 36 | 0.000032153056 |

Table 2. The linear programming bound for the sphere packing density in $\mathbb{R}^{n}$ with $1 \leq n \leq 36$. All numbers are rounded up.

The fundamental difficulty is explaining where the magic comes from. One can optimize the auxiliary function in any dimension, but that will generally not produce a sharp bound for the packing density. Why should eight and twenty-four dimensions be any different? The numerical results show that the bound is nearly sharp in those dimensions, but why couldn’t it be exact for a hundred decimal places, followed by random noise? That’s not a plausible scenario for anyone with faith in the beauty of mathematics, but faith does not amount to a proof, and any proof must take advantage of special properties of these dimensions.

For comparison, the answer is far less nice in sixteen dimensions. By analogy with $r=\sqrt{2}$ when $n=8$ and $r=2$ when $n=24$, one might guess that $r=\sqrt{3}$ when $n=16$, but that bound cannot be achieved. Instead, numerical optimization seems to converge to $r^{2}=3.0252593116828820 \ldots$, which is close to 3 but not equal to it. This number has not yet been identified exactly.

Despite the lack of an existence proof, the proof of Theorem 4.1 implicitly describes what the magic functions must look like:

**Lemma 5.1**. Suppose $f$ satisfies the hypotheses of the linear programming bounds for sphere packing in $\mathbb{R}^{n}$, with $f(x) \leq 0$ for $|x| \geq r$, and suppose $\Lambda$ is a lattice in $\mathbb{R}^{n}$ with minimal vector length $r$. Then the density of $\Lambda$ equals the bound $\operatorname{vol}\left(B_{r / 2}^{n}\right)$ from Theorem 4.1 if and only if $f$ vanishes on $\Lambda \backslash\{0\}$ and $\widehat{f}$ vanishes on $\Lambda^{*} \backslash\{0\}$.

> [!proof]- Proof
> Recall that the proof of Theorem 4.1 for a lattice $\Lambda$ amounted to dropping all the nontrivial terms in the Poisson summation formula, to obtain the inequality
>
> $$
> f(0) \geq \sum_{x \in \Lambda} f(x)=\frac{1}{\operatorname{vol}\left(\mathbb{R}^{n} / \Lambda\right)} \sum_{y \in \Lambda^{*}} \widehat{f}(y) \geq \frac{\widehat{f}(0)}{\operatorname{vol}\left(\mathbb{R}^{n} / \Lambda\right)} .
> $$
>
> The only way this argument could yield a sharp bound is if all the omitted terms were already zero. In other words, $f$ proves that $\Lambda$ is an optimal sphere packing if and only if $f$ vanishes on $\Lambda \backslash\{0\}$ and $\widehat{f}$ vanishes on $\Lambda^{*} \backslash\{0\}$. $\square$



As discussed in the previous section, without loss of generality we can assume that $f$ is a radial function, as is $\widehat{f}$. We know exactly where the roots of $f$ and $\widehat{f}$ should be, since $E_{8}=E_{8}^{*}$ with vector lengths $\sqrt{2 k}$ for $k=1,2, \ldots$, while $\Lambda_{24}=\Lambda_{24}^{*}$ with vector lengths $\sqrt{2 k}$ for $k=2,3, \ldots$. These roots should have order two, to avoid sign changes, except that the first root of $f$ should be a single root. See Figure 9 for a diagram.

Thus, our problem is simple to state: how can we construct a radial Schwartz function $f$ such that $f$ and $\widehat{f}$ have the desired roots and no others? Note that Poisson summation over $E_{8}$ or $\Lambda_{24}$ then implies that $f(0)=\widehat{f}(0)$, and flipping the sign of $f$ if necessary ensures that all the necessary inequalities hold.

Unfortunately it’s difficult to take advantage of this characterization. The problem is that it’s hard to control a function and its Fourier transform simultaneously: it’s easy to produce the desired roots in either one separately, but not at the same time. Our inability to control $f$ without losing control of $\widehat{f}$ is at the root of the Heisenberg uncertainty principle, and it’s a truly fundamental obstacle.

One natural way to approach this problem is to carry out numerical experiments. Cohn and Miller used functions of the form $f(x)=p\left(|x|^{2}\right) e^{-\pi|x|^{2}}$ to approximate the magic functions, where $p$ is a polynomial chosen to force $f$ and $\widehat{f}$ to have many of the desired roots. Such an approximation can never be exact, since it has only

![Figure 1](<https://cdn.mathpix.com/cropped/bcc3425c-1ba7-45f9-937d-fead904f20d1-17.jpg?height=312&width=1192&top_left_y=402&top_left_x=466>)

Figure 9. A schematic diagram showing the roots of the magic function $f$ and its Fourier transform $\widehat{f}$ in eight dimensions. The figure is not to scale, because the actual functions decrease too rapidly for an accurate plot to be illuminating.

finitely many roots, but it can come arbitrarily close to the truth. This investigation uncovered several noteworthy properties of the magic functions, which showed that they had unexpected structure. For example, if we normalize the magic functions $f_{8}$ and $f_{24}$ in 8 and 24 dimensions so that $f_{8}(0)=f_{24}(0)=1$, then Cohn and Miller conjectured that their second Taylor coefficients are rational:

$$
\begin{aligned}
f_{8}(x) & =1-\frac{27}{10}|x|^{2}+O\left(|x|^{4}\right), \\
f_{24}(x) & =1-\frac{14347}{5460}|x|^{2}+O\left(|x|^{4}\right),
\end{aligned}
$$

$$
\begin{aligned}
& \widehat{f}_{8}(x)=1-\frac{3}{2}|x|^{2}+O\left(|x|^{4}\right), \\
& \widehat{f}_{24}(x)=1-\frac{205}{156}|x|^{2}+O\left(|x|^{4}\right) .
\end{aligned}
$$

If all the higher-order coefficients had been rational as well, then it would have opened the door to determining these functions exactly, but frustratingly it seems that the other coefficients are far more subtle and presumably irrational. The magic functions retained their mystery, and this Taylor series behavior went unexplained until the exact formulas for the magic functions were discovered.

Given the difficulty of controlling $f$ and $\widehat{f}$ simultaneously, one natural approach is to split them into eigenfunctions of the Fourier transform. By Fourier inversion, every radial function $f$ satisfies $\widehat{\widehat{f}}=f$. Thus, if we set $f_{+}=(f+\widehat{f}) / 2$ and $f_{-}=(f-\widehat{f}) / 2$, then $f=f_{+}+f_{-}$with $\widehat{f}_{+}=f_{+}$and $\widehat{f}_{-}=-f_{-}$. Because $f$ and $\widehat{f}$ vanish at the same points, they share these roots with $f_{+}$and $f_{-}$. Our goal is therefore to construct radial eigenfunctions of the Fourier transform with prescribed roots. The advantage of this approach is that it conveniently separates into two distinct problems, namely constructing the +1 and -1 eigenfunctions, but these problems remain difficult.

## 6. Modular forms

Ever since the Cohn-Elkies paper in 2003, number theorists had hoped to construct the magic functions using modular forms. The reasoning is simple: modular forms are deep and mysterious functions connected with lattices, as are the magic functions, so wouldn’t it make sense for them to be related? Unfortunately, they are entirely different sorts of functions, with no clear connection between them. That’s where matters stood until Viazovska discovered a remarkable integral transform, which enabled her to construct the magic functions using modular forms. We’ll get there shortly, but first let’s briefly review how modular forms work.

We’ll start with some examples. Every lattice $\Lambda$ has a theta series $\Theta_{\Lambda}$, defined by

$$
\Theta_{\Lambda}(z)=\sum_{x \in \Lambda} e^{\pi i|x|^{2} z} .
$$

This series converges when $\operatorname{Im} z>0$, and it defines an analytic function on the upper half-plane $\mathfrak{h}=\{z \in \mathbb{C}: \operatorname{Im} z>0\}$. To motivate the definition, think of the theta series as a generating function, where the coefficient of $e^{\pi i t z}$ counts the number of $x \in \Lambda$ with $|x|^{2}=t$. However, there’s one aspect not explained by the generating function interpretation: why write this function in terms of $e^{\pi i z}$ ? Doing so may at first look like a gratuitous nod to Fourier series, but it leads to an elegant transformation law based on applying Poisson summation to a Gaussian:

**Proposition 6.1**. If $\Lambda$ is a lattice in $\mathbb{R}^{n}$, then

$$
\Theta_{\Lambda}(z)=\frac{1}{\operatorname{vol}\left(\mathbb{R}^{n} / \Lambda\right)}\left(\frac{i}{z}\right)^{n / 2} \Theta_{\Lambda^{*}}(-1 / z)
$$

for all $z \in \mathfrak{h}$.

> [!proof]- Proof
> One of the most important properties of Gaussians is that the set of Gaussians is closed under the Fourier transform: the Fourier transform of a wide Gaussian is a narrow Gaussian, and vice versa. More precisely, for $t>0$ the Fourier transform of the Gaussian $x \mapsto e^{-t \pi|x|^{2}}$ on $\mathbb{R}^{n}$ is $x \mapsto t^{-n / 2} e^{-\pi|x|^{2} / t}$. In fact, the same holds whenever $t$ is a complex number with $\operatorname{Re} t>0$, by analytic continuation. Then Poisson summation tells us that
>
> $$
> \sum_{x \in \Lambda} e^{-t \pi|x|^{2}}=\frac{1}{\operatorname{vol}\left(\mathbb{R}^{n} / \Lambda\right)} \sum_{y \in \Lambda^{*}} t^{-n / 2} e^{-\pi|y|^{2} / t} .
> $$
>
> Setting $z=i t$, we find that
>
> $$
> \Theta_{\Lambda}(z)=\frac{1}{\operatorname{vol}\left(\mathbb{R}^{n} / \Lambda\right)}\left(\frac{i}{z}\right)^{n / 2} \Theta_{\Lambda^{*}}(-1 / z)
> $$
>
> whenever $\operatorname{Im} z>0$, as desired. $\square$



If we set $\Lambda=E_{8}$, then $\Lambda^{*}=E_{8}$ as well, and we find that

$$
\Theta_{E_{8}}(-1 / z)=z^{4} \Theta_{E_{8}}(z) .
$$

Furthermore, $E_{8}$ is an even lattice, and hence the Fourier series (6.1) implies that

$$
\Theta_{E_{8}}(z+1)=\Theta_{E_{8}}(z) .
$$

These two symmetries are the most important properties of $\Theta_{E_{8}}$. For exactly the same reasons, the theta series of the Leech lattice $\Lambda_{24}$ satisfies

$$
\Theta_{\Lambda_{24}}(-1 / z)=z^{12} \Theta_{\Lambda_{24}}(z) \quad \text { and } \quad \Theta_{\Lambda_{24}}(z+1)=\Theta_{\Lambda_{24}}(z) .
$$

The mappings $z \mapsto z+1$ and $z \mapsto-1 / z$ generate a discrete group of transformations of the upper half-plane, called the modular group. It turns out to be the same as the action of the group $\operatorname{SL}_{2}(\mathbb{Z})$ on the upper half-plane by linear fractional transformations, but we will not need this fact except for naming purposes.

A modular form of weight $k$ for $\operatorname{SL}_{2}(\mathbb{Z})$ is a holomorphic function $\varphi: \mathfrak{h} \rightarrow \mathbb{C}$ such that $\varphi(z+1)=\varphi(z)$ and $\varphi(-1 / z)=z^{k} \varphi(z)$ for all $z \in \mathfrak{h}$, while $\varphi(z)$ remains bounded as $\operatorname{Im} z \rightarrow \infty$. (The latter condition is called being holomorphic at infinity, because it means the singularity there is removable.) It’s not hard to show that the weight of a nonzero modular form must be nonnegative and even, and the only modular forms of weight zero are the constant functions.

We have seen that $\Theta_{E_{8}}$ and $\Theta_{\Lambda_{24}}$ satisfy the transformation laws for modular forms of weight 4 and 12, respectively, and it is easy to check that they are holomorphic at infinity. Thus, these theta series are modular forms.

There are a number of other well-known modular forms. For example, the Eisenstein series $E_{k}$ defined by

$$
E_{k}(z)=\frac{1}{2 \zeta(k)} \sum_{\substack{(m, n) \in \mathbb{Z}^{2} \\(m, n) \neq(0,0)}} \frac{1}{(m z+n)^{k}}
$$

is a modular form of weight $k$ for $\operatorname{SL}_{2}(\mathbb{Z})$ whenever $k$ is an even integer greater than 2 (while it vanishes when $k$ is odd). The proofs of the required identities $E_{k}(z+1)=E_{k}(z)$ and $E_{k}(-1 / z)=z^{k} E_{k}(z)$ simply amount to rearranging the sum. Here $\zeta$ denotes the Riemann zeta function, and $2 \zeta(k)$ is a normalizing factor. The advantage of this normalization is that it leads to the Fourier expansion

$$
E_{k}(z)=1+\frac{2}{\zeta(1-k)} \sum_{m=1}^{\infty} \sigma_{k-1}(m) e^{2 \pi i m z},
$$

where $\sigma_{k-1}(m)$ is the sum of the $(k-1)$-st powers of the divisors of $m$ and $\zeta(1-k)$ turns out to be a rational number.

The notational conflict between the Eisenstein series $E_{k}$ and the $E_{8}$ lattice is unfortunate, but both notations are well established. Fortunately, we will never need to set $k=8$, and the context should easily distinguish between Eisenstein series and lattices.

Modular forms are highly constrained objects, which makes coincidences commonplace. For example, $\Theta_{E_{8}}$ is the same as $E_{4}$, because there is a unique modular form of weight 4 for $\operatorname{SL}_{2}(\mathbb{Z})$ with constant term 1 . Equivalently, for $m=1,2, \ldots$ there are exactly $240 \sigma_{3}(m)$ vectors $x \in E_{8}$ with $|x|^{2}=2 m$. The theta series $\Theta_{\Lambda_{24}}$ is not an Eisenstein series, but it can be written in terms of them as

$$
\Theta_{\Lambda_{24}}=\frac{7}{12} E_{4}^{3}+\frac{5}{12} E_{6}^{2} .
$$

More generally, let $\mathcal{M}_{k}$ denote the space of modular forms of weight $k$ for $\operatorname{SL}_{2}(\mathbb{Z})$. Then $\bigoplus_{k \geq 0} \mathcal{M}_{k}$ is a graded ring, because the product of modular forms of weights $k$ and $\ell$ is a modular form of weight $k+\ell$. This ring is isomorphic to a polynomial ring on two generators, namely $E_{4}$ and $E_{6}$. In other words, the set

$$
\left\{E_{4}^{i} E_{6}^{j}: i, j \geq 0 \text { and } 4 i+6 j=k\right\}
$$

is a basis for the modular forms of weight $k$. In particular, there is no modular form of weight 2 for $\operatorname{SL}_{2}(\mathbb{Z})$, because the weights of $E_{4}$ and $E_{6}$ are too high to generate such a form.

One cannot obtain a modular form of weight 2 by setting $k=2$ in the double sum definition of $E_{k}$. The problem is that rearranging the terms is crucial for proving modularity, but when $k=2$ the series converges only conditionally, not absolutely. Instead, we can define $E_{2}$ using (6.2). That defines a merely quasimodular form, rather than an actual modular form, because one can show that $E_{2}(-1 / z)=$ $z^{2} E_{2}(z)-6 i z / \pi$ rather than $z^{2} E_{2}(z)$. This imperfect Eisenstein series will play a role in constructing the magic functions.

By default all modular forms are required to be holomorphic, but we can of course consider quotients that are no longer holomorphic. A meromorphic modular form is the quotient of two modular forms, and it is weakly holomorphic if it is holomorphic on $\mathfrak{h}$ (but not necessarily at infinity). Unlike the holomorphic case, there is an infinite-dimensional space of weakly holomorphic modular forms of each even weight, positive or negative. Allowing a pole at infinity offers tremendous flexibility.

On the face of it, modular forms seem to have little to do with the magic functions. In particular, it’s not clear what modular forms have to do with the radial Fourier transform in $n$ dimensions. One hint that they may be relevant comes from the Laplace transform. As we saw when we looked at theta series, Gaussians are a particularly useful family of functions for which we can easily compute the Fourier transform. It’s natural to define a function $f$ as a continuous linear combination of Gaussians via

$$
f(x)=\int_{0}^{\infty} e^{-t \pi|x|^{2}} g(t) d t
$$

where the weighting function $g(t)$ gives the coefficient of the Gaussian $e^{-t \pi|x|^{2}}$. This formula is simply the Laplace transform of $g$, evaluated at $\pi|x|^{2}$.

Assuming $g$ is sufficiently well behaved, we can compute $\widehat{f}$ by interchanging the Fourier transform with the integral over $t$, which yields

$$
\begin{aligned}
\widehat{f}(y) & =\int_{0}^{\infty} t^{-n / 2} e^{-\pi|y|^{2} / t} g(t) d t \\
& =\int_{0}^{\infty} e^{-t \pi|y|^{2}} t^{n / 2-2} g(1 / t) d t
\end{aligned}
$$

In other words, taking the Fourier transform of $f$ amounts to replacing $g$ with $t \mapsto t^{n / 2-2} g(1 / t)$.

As a consequence, if $g(1 / t)=\varepsilon t^{2-n / 2} g(t)$ with $\varepsilon= \pm 1$, then $\widehat{f}=\varepsilon f$. Thus, we can construct eigenfunctions of the Fourier transform by taking the Laplace transform of functions satisfying a certain functional equation. What’s noteworthy about this functional equation is how much it looks like the transformation law for a modular form on the imaginary axis. If we set $g(t)=\varphi(i t)$, then the modular form equation $\varphi(-1 / z)=z^{k} \varphi(z)$ with $z=i t$ corresponds to $g(1 / t)=i^{k} t^{k} g(t)$. If $\varphi$ is a meromorphic modular form of weight $k=2-n / 2$ that vanishes at $i \infty$ and has no poles on the imaginary axis, then $f$ is a radial eigenfunction of the Fourier transform in $\mathbb{R}^{n}$ with eigenvalue $i^{k}$.

Of course this is far from the only way to construct Fourier eigenfunctions, but it’s a natural way to construct them from modular forms. As stated here, it’s clearly not flexible enough to construct the magic functions, because it produces only one eigenvalue. If we take $n=8$ and weight $k=2-n / 2=-2$, then $i^{k}=-1$, so we can construct a -1 eigenfunction but not a +1 eigenfunction for the same dimension. This turns out not to be a serious obstacle: there are many variants of modular forms (for other groups or with characters), and it’s not hard to produce eigenfunctions with both eigenvalues. However, there’s a much worse problem. If we build an eigenfunction this way, then there’s no obvious way to control the roots of the eigenfunction using the Laplace transform. Given that our goal is to prescribe the roots, this approach seems to be useless. What’s holding us back is that we have not taken full advantage of the modular form: we are using only the identity $\varphi(-1 / z)=z^{k} \varphi(z)$, and not $\varphi(z+1)=\varphi(z)$.

## 7. Viazovska’s proof

The fundamental problem with the Laplace transform approach in the previous section is that it seems to be impossible to achieve the desired roots. Viazovska gets around this difficulty by a bold construction: she simply inserts the desired roots by brute force, by including an explicit factor of $\sin ^{2}\left(\pi|x|^{2} / 2\right)$, which vanishes to second order at $|x|=\sqrt{2 k}$ for $k=1,2, \ldots$ and fourth order at $x=0$. In her construction for eight dimensions, both eigenfunctions have the form

$$
\sin ^{2}\left(\pi|x|^{2} / 2\right) \int_{0}^{\infty} g(t) e^{-\pi|x|^{2} t} d t
$$

for some function $g$. One obvious issue with this approach is that $\sin ^{2}\left(\pi|x|^{2} / 2\right)$ vanishes more often than we would like. Specifically, it vanishes to fourth order when $x=0$ and second order when $|x|=\sqrt{2}$, whereas we wish to have no root when $x=0$ and only a first-order root when $|x|=\sqrt{2}$. To avoid this difficulty, the integral in (7.1) must have poles at 0 and $\sqrt{2}$ as a function of $|x|$, which cancel the unwanted roots. The integral will converge only for $|x|>\sqrt{2}$, but the function defined by (7.1) extends to $|x| \leq \sqrt{2}$ by analytic continuation.

Which choices of $g$ will produce eigenfunctions of the Fourier transform in $\mathbb{R}^{8}$ ? This is not clear, because the factor of $\sin ^{2}\left(\pi|x|^{2} / 2\right)$ disrupts the straightforward Laplace transform calculations from the end of Section 6. Instead, Viazovska writes the sine function in terms of complex exponentials and carries out elegant contour integral arguments to show that (7.1) gives an eigenfunction whenever $g$ satisfies certain transformation laws. Identifying the right conditions on $g$ is not at all obvious, and it’s the heart of her paper.

To get a +1 eigenfunction, Viazovska shows that it suffices to take $g(t)=t^{2} \varphi(i / t)$, where $\varphi$ is a weakly holomorphic quasimodular form of weight 0 and depth 2 for $\operatorname{SL}_{2}(\mathbb{Z})$. Here, a quasimodular form of depth 2 is a quadratic polynomial in $E_{2}$ with modular forms as coefficients, where $E_{2}$ is the Eisenstein series of weight 2. Recall that $E_{2}$ fails to be a modular form because of the strange transformation law $E_{2}(-1 / z)=z^{2} E_{2}(z)-6 i z / \pi$, but that functional equation works perfectly here.

To get a -1 eigenfunction, Viazovska shows that it suffices to take $g(t)=\psi(i t)$, where $\psi$ is a weakly holomorphic modular form of weight -2 for a subgroup of $\mathrm{SL}_{2}(\mathbb{Z})$ called $\Gamma(2)$ and $\psi$ satisfies the additional functional equation

$$
\psi(z)=\psi(z+1)+z^{2} \psi(-1 / z) .
$$

We have not discussed modular forms for other groups such as $\Gamma(2)$, but they are similar in spirit to those for $\mathrm{SL}_{2}(\mathbb{Z})$. In particular, the ring of modular forms for $\Gamma(2)$ is generated by two forms of weight 2 , namely $\Theta_{\mathbb{Z}}^{4}$ (the fourth power of the theta series of the one-dimensional integer lattice) and its translate $z \mapsto \Theta_{\mathbb{Z}}^{4}(z+1)$.

These conditions for $\varphi$ and $\psi$ are every bit as arcane as they look. It’s far from obvious that they lead to eigenfunctions, but Viazovska’s contour integral proof shows that they do. Even once we know that this method gives eigenfunctions, it’s unclear how to choose $\varphi$ and $\psi$ to yield the magic eigenfunctions, or whether this is possible at all.

Fortunately, one can write down some necessary conditions, and then the simplest functions satisfying those conditions work perfectly. In particular, we can take

$$
\varphi=\frac{4 \pi\left(E_{2} E_{4}-E_{6}\right)^{2}}{5\left(E_{6}^{2}-E_{4}^{3}\right)}
$$

and

$$
\psi=-\frac{\left.32 \Theta_{\mathbb{Z}}^{4}\right|_{T}\left(5 \Theta_{\mathbb{Z}}^{8}-\left.5 \Theta_{\mathbb{Z}}^{4}\right|_{T} \Theta_{\mathbb{Z}}^{4}+\left.2 \Theta_{\mathbb{Z}}^{8}\right|_{T}\right)}{15 \pi \Theta_{\mathbb{Z}}^{8}\left(\Theta_{\mathbb{Z}}^{4}-\left.\Theta_{\mathbb{Z}}^{4}\right|_{T}\right)^{2}},
$$

where $\left.f\right|_{T}$ denotes the translate $z \mapsto f(z+1)$ of a function $f$. Thus, to obtain the magic function for $E_{8}$ we set

$$
f(x)=\sin ^{2}\left(\pi|x|^{2} / 2\right) \int_{0}^{\infty}\left(t^{2} \varphi(i / t)+\psi(i t)\right) e^{-\pi|x|^{2} t} d t
$$

for the specific $\varphi$ and $\psi$ identified by Viazovska. Because the $\varphi$ and $\psi$ terms yield eigenfunctions of the Fourier transform, we find that

$$
\widehat{f}(y)=\sin ^{2}\left(\pi|y|^{2} / 2\right) \int_{0}^{\infty}\left(t^{2} \varphi(i / t)-\psi(i t)\right) e^{-\pi|y|^{2} t} d t
$$

The integral in the formula for $f(x)$ converges only when $|x|>\sqrt{2}$, but the one in the formula for $\widehat{f}(y)$ turns out to converge whenever $|y|>0$, because the problematic growth of the integrand cancels in the difference $t^{2} \varphi(i / t)-\psi(i t)$.

These formulas define Schwartz functions that have the desired roots, and one can check that $f(0)=\widehat{f}(0)=1$, but it’s not obvious that they satisfy the inequalities $f(x) \leq 0$ for $|x| \geq \sqrt{2}$ and $\widehat{f}(y) \geq 0$ for all $y$, because there might be additional sign changes. In fact, these inequalities hold for a fundamental reason:

$$
t^{2} \varphi(i / t)+\psi(i t)<0 \quad \text { and } \quad t^{2} \varphi(i / t)-\psi(i t)>0
$$

for all $t \in(0, \infty)$. In other words, the inequalities already hold at the level of the quasimodular forms, with no need to worry about the Laplace transform except to observe that it preserves positivity. Note that the restriction of the inequality $f(x) \leq 0$ to $|x| \geq \sqrt{2}$ fits perfectly into this framework, because the integral in (7.2) diverges for $|x|<\sqrt{2}$ and thus we do not obtain $f(x) \leq 0$ there. All that remains is to prove the inequalities (7.3). Unfortunately, no simple proof of these inequalities is known at present, but one can verify them by reducing the problem to a finite calculation.

Thus, Viazovska’s formula (7.2) defines the long-sought magic function for $E_{8}$ and solves the sphere packing problem in eight dimensions. What about twenty-four dimensions? The same basic approach works, but choosing the quasimodular forms requires more effort. Fortunately, the conjectures by Cohn and Miller can be used to help pin down the right choices. Once the magic function has been identified, there are additional technicalities involved in verifying the inequality for $\widehat{f}$, but these challenges can be overcome, which leads to a solution of the sphere packing problem in twenty-four dimensions.

## 8. Future prospects

Nobody expects Viazovska’s proof to generalize to any other dimensions above two. Why just eight and twenty-four? At one level, we really don’t know why. Nobody has been able to find a proof, or even a compelling heuristic argument, that rules out similar phenomena in higher dimensions. We can’t even rule out the possibility that linear programming bounds might solve the sphere packing problem in every sufficiently high dimension, although that’s clearly ridiculous.

Despite our lack of understanding, the special role of eight and twenty-four dimensions aligns with our experience elsewhere in mathematics. Mathematics is full of exceptional or sporadic phenomena that occur in only finitely many cases, and the $E_{8}$ and Leech lattices are prototypical examples. These objects do not occur in isolation, but rather in constellations of remarkable structures. For example, both $E_{8}$ and the Leech lattice are connected with binary error-correcting codes, combinatorial designs, spherical designs, finite simple groups, etc. Each of these connections constrains the possibilities, especially given the classification of finite simple groups, and there just doesn’t seem to be room for a similar constellation in higher dimensions.

Instead, solving the sphere packing problem in further dimensions will presumably require new techniques. One particularly attractive case is the $D_{4}$ root lattice, which is surely the best sphere packing in $\mathbb{R}^{4}$. This lattice shares some of the wonderful properties of $E_{8}$ and the Leech lattice, but not enough for the four-dimensional linear programming bound to be sharp. It would be a plausible target for any generalization of this bound, and in fact such a generalization may be emerging.

Building on work of Schrijver, Bachoc and Vallentin, and other researchers, de Laat and Vallentin have generalized linear programming bounds to a hierarchy of semidefinite programming bounds \[12\]. Linear programming bounds are the first level of this hierarchy, which means that $E_{8}$ and the Leech lattice have the simplest possible proofs from this perspective. What about $D_{4}$ ? Perhaps this case can be solved at one of the next few levels of the hierarchy. Much work remains to be done here, and it’s unclear what the prospects are for any particular dimension, but it is not beyond hope that four dimensions could someday join eight and twenty-four among the solved cases of the sphere packing problem.

## Acknowledgments

I am grateful to James Bernhard, Donald Cohn, Matthew de Courcy-Ireland, Stephen D. Miller, Frank Morgan, David Rohrlich, Achill Schürmann, Frank Vallentin, and Maryna Viazovska for their feedback and suggestions.

## Photo Credits

Figure 1 is courtesy of Daniil Yevtushynsky. The photos in Figure 2 are courtesy of Mary Caisley, Mark Ostow, C. J. Mozzochi, and Julia Semikina, from left to right. Figures 3 and 7 are courtesy of Henry Cohn. Figure 6 is courtesy of Matthew Kownacki.

## References

- [1] H. Cohn, Packing, coding, and ground states, PCMI 2014 lecture notes, 2016. arXiv:1603.05202

- [2] H. Cohn and N. Elkies, New upper bounds on sphere packings I, Ann. of Math. (2) 157 (2003), no. 2, 689-714. arXiv:math/0110009 MR1973059 doi:10.4007/annals.2003.157.689

- [3] H. Cohn and A. Kumar, Optimality and uniqueness of the Leech lattice among lattices, Ann. of Math. (2) 170 (2009), no. 3, 1003-1050. arXiv:math/0403263 MR2600869 doi:10.4007/annals.2009.170.1003

- [4] H. Cohn, A. Kumar, S. D. Miller, D. Radchenko, and M. Viazovska, The sphere packing problem in dimension 24, preprint, 2016. arXiv:1603.06518

<!-- -->

- [5] H. Cohn and S. D. Miller, Some properties of optimal functions for sphere packing in dimensions 8 and 24, preprint, 2016. arXiv:1603.04759

- [6] J. H. Conway and N. J. A. Sloane, What are all the best sphere packings in low dimensions?, Discrete Comput. Geom. 13 (1995), no. 3-4, 383-403. MR1318784 doi:10.1007/BF02574051

- [7] J. H. Conway and N. J. A. Sloane, Sphere packings, lattices and groups, third edition, Grundlehren der Mathematischen Wissenschaften 290, Springer, New York, 1999. MR1662447 doi:10.1007/978-1-4757-6568-7

- [8] T. C. Hales, Cannonballs and honeycombs, Notices Amer. Math. Soc. 47 (2000), no. 4, 440-449. MR1745624

- [9] T. C. Hales, A proof of the Kepler conjecture, Ann. of Math. (2) 162 (2005), no. 3, 1065-1185. MR2179728 doi:10.4007/annals.2005.162.1065

- [10] T. Hales, M. Adams, G. Bauer, D. T. Dang, J. Harrison, T. L. Hoang, C. Kaliszyk, V. Magron, S. McLaughlin, T. T. Nguyen, T. Q. Nguyen, T. Nipkow, S. Obua, J. Pleso, J. Rute, A. Solovyev, A. H. T. Ta, T. N. Tran, D. T. Trieu, J. Urban, K. K. Vu, and R. Zumkeller, A formal proof of the Kepler conjecture, preprint, 2015. arXiv:1501.02155

- [11] G. A. Kabatyanskii and V. I. Levenshtein, Bounds for packings on a sphere and in space, Problems Inform. Transmission 14 (1978), no. 1, 1-17. MR0514023

- [12] D. de Laat and F. Vallentin, A semidefinite programming hierarchy for packing problems in discrete geometry, Math. Program. 151 (2015), no. 2, Ser. B, 529-553. arXiv:1311.3789 MR3348162 doi:10.1007/s10107-014-0843-4

- [13] D. de Laat and F. Vallentin, A breakthrough in sphere packing: the search for magic functions, Nieuw Arch. Wiskd. (5) 17 (2016), no. 3, 184-192. arXiv:1607.02111

- [14] A. Venkatesh, A note on sphere packings in high dimension, Int. Math. Res. Not. 2013 (2013), no. 7, 1628-1642. MR3044452 doi:10.1093/imrn/rns096

- [15] M. S. Viazovska, The sphere packing problem in dimension 8, preprint, 2016. arXiv:1603.04246
