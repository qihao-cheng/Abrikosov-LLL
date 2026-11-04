# 任意目标插值与统一线性真壳层率：红队审查

日期：2026-11-04。审查对象：同轮提出的“atomic 全 Banach 插值逆 → 任意紧支撑径向测试函数的线性误差界 → 通量一致真壳层线性率”。本记录由另一子代理逐式核读原始 TeX 后形成，不是独立人工认证。没有改动主论文或 LaTeX 补篇。

**结论：在 atomic 源文已经使用的算子估计及 α=1 双余量二次下界为条件下，这条路线闭合。未发现 range、原点兼容性、固定列、尾列正则性或 Poisson 常数方面的缺口。** 原文命题的正式陈述以 Gaussian 为目标，但其证明中的 Schur 算子逆确实作用于完整的有限维加 ℓ¹ 数据空间，允许下述推广；这项推广应单独证明，不能只引用原命题的标题。

## 1. 实际核读范围

原始文件：

`papers/00_openai_090/An-atomic-certificate-for-triangular-lattice-universal-optimality-September-26-2026/build/main.tex`。

核读了以下内容：

- §§3.2–3.3 的固定频率表示、尾列总变差界、任意 ℓ¹ 系数的 Schwartz 收敛及 Fourier 交换（约 885–968 行）；
- direct jets、repeated poles、transformed jets（约 977–1054 行）；
- finite matrix 定义及 inverse bounds（约 1058–1107、1590–1616 行）；
- §5.1 的四个无穷维 block norm 与 §5.2 的完整 Schur 消元（约 1453–1631 行）；
- §6 的 divided curvature envelopes 与全半线指数符号（约 1756–1833 行）。

本次没有重跑原证书 checker，因此沿用项目明确保留的外部条件状态；重点是验证从这些源材料到新推论的逻辑。

## 2. Schur 逆的确不依赖 Gaussian 目标

记 $f=\{1,3,4,7,9,12,13,16,19,21\}$，$T=\mathcal N\setminus f$。每一侧未知系数在

\[
X=\mathbb R^{20}\oplus\ell^1(T;\mathbb R^2)
\]

中。源文的未知量是 $u_i,w_i$，固定列是 $c_{i,0},d_{i,0},C_i$。所有 block maps $R,\mathcal A,\mathcal B,\mathcal C,\mathcal D$ 均由固定列函数、阻尼参数、节点和 Fourier 变换决定，与 Gaussian 参数及目标值无关。

把固定列设为零后，完整方程仍为

\[
u_1=Ru_2+\mathcal B w_2+r_1,\quad
u_2=Ru_1+\mathcal B w_1+r_2,
\]

\[
w_1=\mathcal C u_2+\mathcal D w_2-\mathcal A u_1+s_1,
\quad
w_2=\mathcal C u_1+\mathcal D w_1-\mathcal A u_2+s_2.
\]

唯一改变是右端不再包含固定列的 transformed/repeated contributions。取 $\varepsilon=\pm1$ 后，有限块逆

\[
L_\varepsilon=(I-\varepsilon R)^{-1},\qquad
\|L_+\|<17,\quad\|L_-\|<5
\]

与 Schur 方程

\[
\left[I-\varepsilon\mathcal D
 -(\varepsilon\mathcal C-\mathcal A)L_\varepsilon\varepsilon\mathcal B\right]w_\varepsilon
=s_\varepsilon+(\varepsilon\mathcal C-\mathcal A)L_\varepsilon r_\varepsilon
\]

均与源文一致。括号内从恒等算子扣掉的算子范数严格小于

\[
3\cdot10^{-8}+340(3\cdot10^{-10})N_\varepsilon<1,
\quad N_+=17,\quad N_-=5.
\]

因而对于**任意** $r_i\in\mathbb R^{20}$ 和 $s_i\in\ell^1(T;\mathbb R^2)$ 都有唯一解，而且有界依赖数据。例如

\[
\|w_\varepsilon\|_1
\le\frac{\|s_\varepsilon\|_1+(3\cdot10^{-10})N_\varepsilon\|r_\varepsilon\|_1}
{1-3\cdot10^{-8}-340(3\cdot10^{-10})N_\varepsilon},
\]

\[
\|u_\varepsilon\|_1\le N_\varepsilon(\|r_\varepsilon\|_1+340\|w_\varepsilon\|_1).
\]

没有目标必须很小、属于 Gaussian polytope、满足 positivity，或某个有限维 range condition 的限制。Gaussian 的特定形状只在源文后续“小修正估计”和 sign proof 中使用。这里不主张所得任意目标插值对本身有符号，而只用它的绝对值上界。

## 3. 任意紧支撑径向目标的 jets 属于上述数据空间

令 $\psi\in C^\infty([0,\infty))$ 在充分大的 $s$ 后恒为零，令

\[
\phi(x)=\psi(b|x|^2),\qquad b=\sqrt3/2.
\]

这里“光滑至 $0$”指它可光滑延拓到 $0$ 的邻域；**不要求** $\psi(0)=0$。因此 $\phi\in C_c^\infty(\mathbb R^2)$。这可避免把 $C_c^\infty([0,\infty))$ 误读为在端点必须平坦的函数。

要求 $F_1$ 的物理 $s$-jets 等于 $\psi$，$F_2$ 的 jets 为零。对于有限节点取 $v=H$，尾节点取 $v=h$，源文 direct jet map 的逆给出 side-one 的数据

\[
\frac{e^{\pi vn}}{Q_n}
\left(\psi(n),\ \psi'(n)+(\pi v-D_n)\psi(n)\right).
\tag{J}
\]

它在 $f$ 上为有限维数据，在 $T$ 上为有限支持序列。side two 的数据全为零。故 §2 的有界逆确实给出有限加 ℓ¹ 系数及一个实径向 Fourier 对

\[
\widehat F_1=F_2,
\quad F_1(n)=\psi(n),\quad F'_1(n)=\psi'(n),
\quad F_2(n)=F'_2(n)=0
\quad(n\in\mathcal N),
\tag{I}
\]

其中在 (I) 中将 $F_i$ 同时记作其 $s$-profile。有限 trigonometric columns 在远处 repeated nodes 的贡献已由 $\mathcal A$ 计入，不能略去；上述完整 Schur 方程保留了它。

## 4. ℓ¹ 尾不需要额外矩条件

源文已经对任意 summable tail lists 证明 Schwartz 收敛，不只对 Gaussian 解证明：尾列各自是同一紧频率区间上的波积分，其谱测度总变差对列中心 $n$ 一致有界。任意 Schwartz seminorm 因而仅由系数 ℓ¹ 范数控制，不需要 $\sum n^r|c_n|<\infty$。

置 $J_i(s)=e^{\pi hs}F_i(s)$。direct divided waves 的指数实部为 $-\pi(k-h)\le0$，transformed divided waves 的额外衰减率也严格为正；频率及幅度在固定紧区间上有界。故得到

\[
\|J_i''\|_{L^\infty([0,\infty))}<\infty.
\]

新目标的系数未必有原 Gaussian 的小范数，但它们的有限范数已经足够，常数可以依赖 $\psi$。这一步的常数不依赖磁通量、胞形或待测状态。

## 5. 两个误差由原证书两侧余量逐点控制

记 $\Psi(s)=e^{\pi hs}\psi(s)$。由 (I)，$\Psi-J_1$ 与 $J_2$ 在每个正节点均有零的一阶 jet。其二阶导都全局有界。因此 Taylor 的积分余项（取最近**正**节点）给出

\[
|\Psi(s)-J_1(s)|\le K_1d_{\mathcal N}(s)^2,
\qquad |J_2(s)|\le K_2d_{\mathcal N}(s)^2
\quad(s\ge0),
\]

其中可取 $K_1=\tfrac12\|\Psi''-J_1''\|_\infty$、$K_2=\tfrac12\|J_2''\|_\infty$。$s\in[0,1]$ 也合法：最近正节点为 $1$，连接线段仍在定义域内，且 $d_{\mathcal N}(0)=1$。

原 atomic $\alpha=1$ 的两侧余量 $S_1=g-f$、$S_2=\widehat f$ 满足项目已经推导的点态下界

\[
S_i(x)\ge\frac{0.00024}{D_1}
e^{-\pi h s(x)}d_{\mathcal N}(s(x))^2.
\]

所以

\[
|\phi-F_1|\le C_\psi S_1,
\qquad |F_2|\le C_\psi S_2,
\quad
C_\psi=\frac{D_1}{0.00024}\max(K_1,K_2).
\tag{D}
\]

这没有把只在节点成立的插值当作全局控制；全局二阶导上界正是补齐此步的必要输入。

## 6. 原点是自由度，Poisson 自动给出正确常数

没有对 $F_1(0),F_2(0)$ 施加额外 jets。这并非缺陷。由于所有真三角壳都属于 $\mathcal N$，对面积一三角格用 Poisson 及 (I) 得

\[
F_1(0)+\sum_{a\in A\setminus\{0\}}\phi(a)=F_2(0),
\]

亦即

\[
\phi(0)-F_1(0)+F_2(0)=\sum_{a\in A}\phi(a).
\tag{O}
\]

它是求解后的恒等式，而不是对输入 target jets 的额外兼容条件。若另行强求 $F_1(0)=F_2(0)=0$，反而会人为加入一般不可满足的条件；新论证没有这样做。

设 $\mu,\widehat\mu$ 为双正 tempered measures，原点原子均为一，且采用原证书的亏损

\[
\delta=\int g\,d\mu-\Theta_\triangle
=\int_{x\ne0}S_1\,d\mu+\int_{\xi\ne0}S_2\,d\widehat\mu.
\]

所有 Schwartz 配对绝对收敛。$F_1$ 径向偶对称，故 Fourier 配对给 $\int F_1d\mu=\int F_2d\widehat\mu$。将两个原点明确扣除，再用 (O)，得到

\[
\int\phi\,d\mu-\sum_{a\in A}\phi(a)
=\int_{x\ne0}(\phi-F_1)\,d\mu
 +\int_{\xi\ne0}F_2\,d\widehat\mu.
\]

由 (D) 即得

\[
\boxed{\quad
\left|\int\phi\,d\mu-\sum_{a\in A}\phi(a)\right|
\le C_\psi\,\delta.
\quad}
\tag{L}
\]

这甚至不需要纯态自对偶 $\widehat\mu=J_*\mu$；两个正测度及两个单位原点足够。对 LLL overlap measures，它当然适用。该推广不等于把 overlap 解释成涡旋差分测度。

## 7. 真壳层 majorant 的明确构造

固定 $S<\infty$，取 $T>S+1$，并选非负光滑 cutoff $\chi$，在 $[0,S]$ 等于一，在 $s\ge T$ 等于零。令

\[
p(s)=\chi(s)\prod_{e\in\mathcal E,\ e\le T}(s-e)^2,
\quad
\mathcal E=\{r^2-rs+s^2:(r,s)\in\mathbb Z^2\}\setminus\{0\}.
\]

这个有限乘积非负；在每个真壳取零；在 $[0,S]$ 之外没有任何必须正的要求。其比值 $p(s)/d_{\mathcal E}(s)^2$ 在 $[0,S]$ 的真壳处有严格正的二阶延拓，其它点为正，故有正最小值 $m_S$。置 $\psi=p/m_S$，则

\[
\psi\ge0,\qquad \psi(e)=0\ (e\in\mathcal E),\qquad
\psi(s)\ge d_{\mathcal E}(s)^2\quad(0\le s\le S).
\]

因为 $\sum_{a\in A}\phi(a)=\phi(0)$，(L) 的左端现在正好是非负量 $\int_{x\ne0}\phi\,d\mu$。于是

\[
\boxed{\quad
\int_{0<s(x)\le S}d_{\mathcal E}(s(x))^2\,d\mu(x)
\le C_S\delta,
\quad}
\tag{TS}
\]

其中 $C_S<\infty$ 与磁通量、胞形、相位和纯态无关。对 Fourier 侧可交换 $F_1,F_2$ 重复论证；在 LLL 情形也可直接由旋转自对偶得到。联合矩常数至多增加一个因子二。

## 8. 审查意见及保留边界

建议把 §2–6 的“任意 compact radial target 的 bounded interpolation and discrepancy”写成独立引理，再由 §7 推出真壳层定理。不能仅写“由原文 Gaussian 插值命题显然推广”，因为原文正式命题只陈述了 Gaussian，读者必须看到无关目标的 block 逆。

这条路线严格加强此前全参数 polynomial-filter 的近线性率，并保留了明确的外部依赖：atomic 的有限逆/无穷 block bounds、Schwartz/curvature 控制与 α=1 两侧二次下界。它不依赖所有 Gaussian 参数同时取零这一额外路线，也没有给出统一角向、状态或零点稳定性。

没有发现需要退回 Hölder 或 near-linear 指数的障碍。常数随 $S$ 很可能非常差，但有限性及与通量无关已经由目标有限支撑、固定 Schur 逆和固定 wave bounds 保证；不能因常数巨大而把证明降格为数值观察。
