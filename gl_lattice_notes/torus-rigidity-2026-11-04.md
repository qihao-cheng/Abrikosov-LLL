# 零亏损磁环面的严格三角性：整数壳支撑与纯态分类

日期：2026-11-04。状态：本轮得到的完整工作证明，尚待独立复核；没有修改现有论文。下文先证明一个不依赖 Gaussian certificate 的有限维代数命题，再陈述条件性的 Abrikosov 等号分类。数值实验不是论证输入。

## 1. 结论与新增假设

沿用 `paper/abrikosov_gaussian_certificate.tex` §§1–3 的单位、磁平移、纯态和 overlap measure。记

\[
b=\sqrt3/2,\qquad \mathcal O=\mathbb Z[\omega],\quad
\omega=e^{2\pi i/3},\qquad \mathcal N(r+s\omega)=r^2-rs+s^2.
\]

令 $A$ 为面积一的三角格，$A^*=JA$。以下是核心结论。

**整数壳刚性定理。** 设 $\Lambda$ 是面积 $N\in\mathbb N$ 的任意磁环面，$u\ne0$ 是其纯 LLL 态。若其 overlap measure

\[
\mu_u=\sum_{k\in\Lambda^*}|\langle v,T_{Jk}v\rangle|^2\delta_k,
\qquad v=u/\|u\|_{L^2(Q)},
\]

满足

\[
\operatorname{supp}\mu_u\setminus\{0\}
\subset\{k:b|k|^2\in\mathbb Z_{>0}\}, \tag{IS}
\]

则存在旋转 $R$，使 $\mu_u=\sum_{k\in RA^*}\delta_k$。此外 $\Lambda\subset RA$，$u$ 是 $RA$ 上的一磁通量态，其零点恰为 $z_0+RA$，全部为简单零点。

**条件性 Abrikosov 等号分类。** 在现有论文的 sharp-certificate 假设之外，再假设所用证书满足

\[
(g-f)(x)>0\quad\text{当 }x\ne0\text{ 且 }b|x|^2\notin\mathbb Z_{>0}. \tag{IZ}
\]

则对每个整数磁通量胞及每组兼容边界相位，$\beta_Q(u)=\Theta_\triangle$ 当且仅当 $u$ 的零点为一个面积一的三角格平移。特别地，固定胞存在等号态，当且仅当它是某个旋转面积一三角格的有限指数子格。

这里 (IZ) **不是**现有论文 Hypothesis 1.1 的逻辑推论。`fourier_stability_proposal/certificate.md` 对 atomic certificate 给出的严格正性，具有更小的零集 $b|x|^2\in\mathcal N_{\rm res}$，因此足以提供 (IZ)，但仍以那一外部证书构造及其严格性证明为条件。本刚性证明只需 direct slack 的 (IZ)，不再需要 Fourier slack 的严格性；两侧非负性仍用于原来的亏损恒等式。

零亏损通过原论文的非负亏损恒等式逐项给出 (IS)。下文因而只证明整数壳刚性定理。它同时解释为何假节点 $40$ 不妨碍纯态的等号分类。

## 2. Weyl 算子与张量分解：所需的精确事实

面积 $M$ 的磁环面上，$G_M=(\mathbb Z/M)^2$ 的 Weyl 算子 $U_j$ 满足

\[
U_jU_k=e^{2\pi i(j\wedge k)/M}U_kU_j,
\qquad \operatorname{tr}(U_j^*U_k)=M\delta_{jk}.
\]

对于 $P=|v\rangle\langle v|$，$q_j=0$ 等价于 $P$ 的 $U_j$ 展开系数为零。所有论证只用系数是否为零，故 Weyl 算子的整体相位不影响结论。

若 $M=\prod_p d_p$，$d_p=p^{n_p}$，CRT 将 $G_M$ 分解为各 $G_{d_p}$。不同素数分量的 Weyl 算子互相交换；在 $p$ 分量上，交换配对是 $e^{2\pi i c_p(j\wedge k)/d_p}$，其中 $c_p$ 为模 $d_p$ 的单位。于是存在酉识别

\[
\mathcal H_M\simeq\bigotimes_p\mathbb C^{d_p}
\]

使 Weyl 算子按这些分量张量分解，容许每个因子的局部坐标及相位改变。以下初等论证足够，不必调用一般 Clifford 群定理：任取交换相位为一个本原 $d$ 次单位根的两个局部生成元，先调整它们的相位使 $d$ 次方为一；取一个生成元的特征向量，反复作用另一个，得到 $d$ 个互异特征值对应的正交基。这给出标准 clock-and-shift 表示。对各个互相交换的素数分量依次如此处理；总维数等于各 $d_p$ 之积，故没有额外重数。

同理，对于模奇素数幂 $d$ 的任意可逆线性坐标变换，若变换后交换配对乘了单位，只需在一个坐标再乘单位即可恢复标准 clock-and-shift 约定。在下文 split 情形，这种额外单位既不改变 $XY=0\pmod d$，也不改变坐标的 $p$-adic valuation。

**避免张量分解中的错误。** 全态可能纠缠，不能只检查局部 reduced state。若全局 Weyl 系数在某个局部标签 $j$ 上，对所有其余标签均为零，那么

\[
\operatorname{Tr}_{\mathbb C^d}[(U_j^*\otimes I)P]=0
\]

是其余因子上的**算子恒等式**，因为其余 Weyl 算子构成完整算子基。第 3 节正是处理这种算子值约束。

## 3. Split 素数的纯态引理（含任意辅助空间）

**引理。** 令 $d=p^n$，$p$ 为奇素数，$K$ 为任意有限维 Hilbert 空间，$v\in\mathbb C^d\otimes K$ 为单位向量。设 $P=|v\rangle\langle v|$ 的局部 Weyl 展开只在

\[
XY=0\pmod{p^n} \tag{HYP}
\]

的标签上有系数（系数是 $\operatorname{End}(K)$ 中的算子）。则存在 $0\le r\le n$、$a\in\mathbb Z/p^r$、$c\in\mathbb Z/p^{n-r}$ 及单位向量 $w\in K$，使

\[
v_{a+p^r t}=p^{-(n-r)/2}e^{2\pi i ct/p^{n-r}}w,
\quad t\in\mathbb Z/p^{n-r},
\qquad v_s=0\ (s\not\equiv a\pmod{p^r}), \tag{C}
\]

容许整体相位。因此 $v$ 为局部纯态与辅助态的张量积，局部 overlap 恰为

\[
q_{X,Y}=\mathbf1_{H_r}(X,Y),\qquad
H_r=\{p^r\mid X,\ p^{n-r}\mid Y\}. \tag{Hr}
\]

**证明。** 写 $v=\sum_t e_t\otimes v_t$，定义算子值序列

\[
F_X(t)=|v_{t+X}\rangle\langle v_t|.
\]

局部 Weyl 系数（容许无关紧要的单位相位及 $X$ 的符号）是 $F_X$ 关于 $t$ 的有限 Fourier 系数。对 $X\ne0$ 令 $a_X=v_p(X)<n$。由 (HYP)，该 Fourier 支撑只可含 $Y$ 的 $p^{n-a_X}$ 倍数。因此

\[
F_X(t+p^{a_X})=F_X(t). \tag{per}
\]

若某个单位 $X$ 的 $F_X$ 不恒为零，则 (per) 说明 $F_X(t)=B\ne0$ 对所有 $t$ 成立。故所有 $v_t$ 非零，且都落在 $B$ 的同一个一维值域中。写 $v_t=z_t w$，得到 $z_{t+X}\overline{z_t}=c\ne0$。$X$ 生成长度为 $p^n$ 的奇循环；相邻模长乘积固定，故所有 $|z_t|$ 相同。随后 $z_{t+X}/z_t$ 为固定单位根，故 $z_t$ 是 character。这正是 (C) 的 $r=0$ 情形。

若每个单位 $X$ 的 $F_X$ 都恒为零，则任意两个非零系数 $v_s,v_t$ 的差 $s-t$ 不可能是单位：两个非零向量的 outer product 不为零。因此所有非零系数集中在一个模 $p$ 陪集。经平移写成 $v_{a+pt}=w_t$，其余为零。对 $X=pX'$，(per) 在该陪集上化为

\[
|w_{t+X'}\rangle\langle w_t|
\quad\text{有周期 }p^{v_p(X')},
\]

这正是模 $p^{n-1}$ 的同一假设；$X'=0$ 没有额外约束。对 $n$ 归纳。基例 $n=0$ 为单个向量。得到 (C)，直接有限 Fourier 求和即得 (Hr)。证毕。

此引理不把 mixed-state positivity 当成 purity，也不丢掉其余素数因子的算子系数。奇性只用于单位平移的奇循环；本项目的 split 素数 $p\equiv1\pmod3$ 均为奇数，因此覆盖全部所需情况。

## 4. 同形三角胞的全部分类

考虑 $\Lambda=\sqrt M\,A$，$M\in\mathbb N$；旋转整个图形不影响论证。选复数 $c$ 使 $A^*=c\mathcal O$ 且 $b|c|^2=1$。于是

\[
\Lambda^*=\frac{c}{\sqrt M}\mathcal O,
\qquad b|k|^2=\frac{\mathcal N(z)}M,
\quad k=\frac{c}{\sqrt M}z.
\]

因此 (IS) 强迫

\[
q_z>0\quad\Longrightarrow\quad \mathcal N(z)=0\pmod M. \tag{Norm}
\]

这里标签 $z$ 模 $M\mathcal O$，$q_0=1$；$z=0$ 的特殊原点不会削弱模 $M$ 条件。逆向分类只需 (Norm)，无需完整 residue 节点集。

### 4.1 惯性素数 $p\equiv2\pmod3$，包括 $2$

对 $d=p^n$，Eisenstein norm 在模 $p$ 各向异性：若 $\mathcal N(z)=0\pmod p$ 则 $z\in p\mathcal O$。因此

\[
v_p\mathcal N(z)=2\min(v_p(r),v_p(s)),\qquad z=r+s\omega,
\]

且允许标签集合为

\[
H=p^{\lceil n/2\rceil}\mathcal O/p^n\mathcal O.
\]

这是交换 Weyl 子群，阶数 $h=p^{2\lfloor n/2\rfloor}$。其 Weyl 算子线性张成交换 *-代数；每个共同特征空间的维数均为 $d/h$。证明重数公式只需 trace orthogonality：选取任一共同特征 character 后，利用相对 character 的有限 Fourier 投影，恒等元贡献 trace $d$、其余元素 trace 零，故每个非零投影的 trace 为 $d/h$。这里相对 character 消去了 projective cocycle，不需偶数维 half-phase 选择。

全局 $P$ 只能属于该代数与 $\operatorname{End}(K)$ 的张量积，因此在共同特征空间分解下形如

\[
P=\bigoplus_\chi(I_{d/h}\otimes B_\chi).
\]

若 $n$ 为奇数，$d/h=p>1$，任何非零这种矩阵的秩至少为 $p$，与 $\operatorname{rank}P=1$ 矛盾。若 $n$ 为偶数，则 $h=d$、共同特征空间为一维，秩一性强迫仅一个非零块；该局部因子是一个纯态并与其余因子分离，overlap 恰为 $\mathbf1_H$。

### 4.2 分歧素数 $3$

令 $\pi=1-\omega$，则 $3$ 是 $\pi^2$ 的单位倍数。对 $d=3^n$，$3^n\mid\mathcal N(z)$ 等价于 $\pi^n\mid z$，因此允许标签集合为

\[
H=\pi^n\mathcal O/3^n\mathcal O.
\]

该子群阶数为 $3^n=d$，且各向同性：理想 $\pi^n\mathcal O$ 在 $\mathcal O$ 中的指数为 $3^n$，所以该理想任意两元素的坐标行列式均被 $3^n$ 整除。故 Weyl 算子交换。使用上一段 $h=d$ 的秩一块论证，局部态为纯 stabilizer、与其余因子分离，overlap 恰为 $\mathbf1_H$。奇数 $n$ 在这里是允许的。

### 4.3 分裂素数 $p\equiv1\pmod3$

多项式 $t^2+t+1$ 在 $\mathbb Z/p^n$ 中有两个互异根（模 $p$ 的两个简单根可逐级唯一提升）。因此

\[
\mathcal O/p^n\mathcal O\simeq
(\mathbb Z/p^n)\times(\mathbb Z/p^n),\qquad
\mathcal N(z)=XY.
\]

该坐标变化行列式为单位。第 2 节的 clock-and-shift 基变换将 Weyl pairing 化为标准 pairing，容许把 $X$ 或 $Y$ 乘单位；(Norm) 仍为 $XY=0\pmod{p^n}$。第 3 节引理给出纯局部因子及唯一某个 $r\in\{0,\ldots,n\}$ 的支撑

\[
H_r=\{p^r\mid X,\ p^{n-r}\mid Y\}.
\]

这在 Eisenstein 环中正是某一分裂素理想及其共轭的指数分配 $\mathfrak p^r\overline{\mathfrak p}^{\,n-r}$，模 $p^n\mathcal O$ 后所得的子群。

### 4.4 拼接及几何结论

上述算子值论证可依次处理每个素因子，故不允许残留纠缠。存在满足 (Norm) 的纯态，当且仅当 $M$ 的所有惯性素数指数均为偶数，即 $M$ 是 Eisenstein 整数的 norm。其全部 overlap 支撑均为

\[
H=I/M\mathcal O,\qquad [\mathcal O:I]=M,
\quad I\overline I=M\mathcal O,
\qquad q=\mathbf1_H, \tag{Ideal}
\]

其中各素数上的理想由 4.1–4.3 列出。$\mathcal O$ 为 Euclidean 整环，故 $I=\alpha\mathcal O$ 且 $\mathcal N(\alpha)=M$。于是完整的平面 overlap measure 为

\[
\mu_u=\sum_{z\in I}\delta_{cz/\sqrt M}
=\sum_{k\in(\alpha/\sqrt M)A^*}\delta_k. \tag{Comb}
\]

因 $|\alpha/\sqrt M|=1$，它恰为旋转面积一三角格的 comb。

这还给出明确的同形胞判据：$\sqrt M A$ 上有等号态，当且仅当 $M$ 为 Eisenstein norm。允许方向由 norm 为 $M$ 的 $\alpha$ 模六个单位给出；每个不同理想对应一个方向。若 $M=m^2$，方向数为

\[
\prod_{p\equiv1\ (3),\ p^e\parallel m}(2e+1).
\]

它们不一定与原三角格同向。例如 split 素数会产生旋转后的允许三角格；因此“严格三角性”不能强化成“与预先指定的 $A$ 同向”。

## 5. 任意胞约化到同形三角胞

现在设 $\Lambda$ 任意，面积 $N\in\mathbb N$，且 (IS) 成立。由 Weyl 标签的周期性，$q=1$ 于全部别名格

\[
N\Lambda^*=J\Lambda
\]

（作为无向格，符号不影响集合）。因此

\[
b|\lambda|^2\in\mathbb Z\quad(\lambda\in\Lambda). \tag{Gram}
\]

取正向基 $\lambda_1,\lambda_2$，定义

\[
a=b|\lambda_1|^2\in\mathbb Z_{>0},\qquad
B=2b\operatorname{Re}(\overline{\lambda_1}\lambda_2)\in\mathbb Z.
\]

$B$ 的整数性来自 (Gram) 对 $\lambda_1+\lambda_2$ 的极化。又因 $\operatorname{Im}(\overline{\lambda_1}\lambda_2)=N$，

\[
\tau=\frac{\lambda_2}{\lambda_1}
=\frac{B+i\sqrt3\,N}{2a}\in\mathbb Q(\sqrt{-3}).
\]

令 $\Gamma=\lambda_1\mathcal O$，它是面积 $a$ 的同形三角格。恒等式

\[
2N\omega=-(N+B)+2a\tau
\]

给出 $2N\Gamma\subset\Lambda$。故同一个 $u$ 也可视为更大周期胞

\[
\Lambda'=2N\Gamma
\]

上的纯 LLL 态，其磁通量为 $M=4aN^2\in\mathbb N$，且胞平均定义的 $\beta$ 不变。

若从整数壳定理本身出发，还须核对 (IS) 在换胞后保持：$|u|^2$ 的 Fourier 系数在更细格 $(\Lambda')^*$ 中，只能支撑于原 $\Lambda^*$。原论文的 Gaussian form-factor 恒等式说明新 overlap 对应于密度 Fourier 系数的模方乘 $e^{\pi|k|^2}$；因此新 overlap 在 $\Lambda^*$ 外为零，在 $\Lambda^*$ 上等于旧 overlap。换言之，新旧平面 measure $\mu_u$ 完全相同。故 (IS) 保持。

对 $\Lambda'$ 旋转坐标后应用第 4 节，即得 (Comb)。若从零亏损出发，也可直接利用 $\beta$ 不变，再用同一证书的亏损恒等式得到新胞的 (IS)。

## 6. 从 overlap comb 到真实零点

设已经得到 $\mu_u=\sum_{k\in RA^*}\delta_k$。则所有 $k\in RA^*$ 满足 $|\langle v,T_{Jk}v\rangle|=1$。Cauchy–Schwarz 的等号条件给出

\[
T_{Jk}u=\eta_k u,\qquad |\eta_k|=1.
\]

因为 $JRA^*=-RA$，$u$ 是面积一三角格 $RA$ 的磁周期态。原论文的维数及零点引理说明它每胞恰有一个简单零点，故全部零点为 $z_0+RA$。

原胞 $\Lambda$ 的任一周期平移保持该零点集，因此 $\Lambda\subset RA$。反过来，若 $\Lambda\subset RA$，任意一磁通量三角态都能限制为该胞上的态，磁平移可以实现任意给定兼容相位；其 $\beta$ 为 $\Theta_\triangle$，正是原论文已有的 attainment 构造。

此外，仅有“零点是三角格”也足以识别态：与同零点的一磁通量态相比，整个因子之比无零点，且密度比的对数为双周期调和函数，故为常数；因此在原胞相位约束下不存在另一个非三角密度的等号态。

## 7. 可检查的边界例与不能偷换的步骤

- $M=1$：有限空间一维，恢复标准三角态。
- 惯性素数 $M=2$ 或 $5$：允许局部 Weyl 支撑只有恒等标签，代数仅含标量矩阵，不可能有秩一投影。因此该同形胞不取等号。
- 分歧例 $M=3$：$I=(1-\omega)$，允许相对原格旋转 $30^\circ$（模 $60^\circ$）的三角态。
- $\Lambda=\sqrt{40}A$：$q_0$ 的全部别名确实可落在 residue 节点，因为 $40\equiv4\pmod{36}$；因此只检查别名 origin 的逐项费用不能排除它。但 $v_5(40)=1$，第 4.1 节严格排除纯态零亏损。这是检验耦合论证必要性的解析例。
- $\Lambda=mA$ 且 $m$ 无 split 素数：允许方向唯一，恢复与原 $A$ 同向的三角态。含 split 素数时需要保留旋转方向。
- $q\ge0$、有限 Fourier 非负、$q_0=1$、$\sum q=M$ 并不能直接替代秩一投影结构。上述 CRT 步骤使用所有其余 Weyl 标签的算子系数，而非仅局部 reduced state。
- 本证明是 exact equality 分类。它本身没有给出统一于磁通量的稳定性指数，也没有把弱 shell concentration 自动转成零点误差。固定胞的紧致性可给 qualitative stability，定量估计需要额外论证。

## 8. 来源及核查范围

1. 本地 `paper/abrikosov_gaussian_certificate.tex` §§2–3：维数/零点引理、Gaussian form factor、Weyl orthogonality、周期性、两原点及亏损恒等式。已逐式重新读取，本文沿用其约定。
2. 本地 `gl_lattice_notes/proposal_abrikosov/proposal_abrikosov.tex` Targets 2–3：待解决的 exact triangularity 与 stability；本文处理前者。
3. 本地 `fourier_stability_proposal/certificate.md`：$b=\sqrt3/2$、atomic residue 节点、严格非节点正性及 source verification boundary。该文件记录的外部条件没有因本代数证明而被取消。[Atomic construction](https://github.com/openai/math/blob/main/preprints/An-atomic-certificate-for-triangular-lattice-universal-optimality-September-26-2026/paper.pdf)
4. Eisenstein 环的 Euclidean 性及素数分裂规则已核对 Paul Garrett 的讲义 §2.3–2.4；其论证由基本 norm 除法及 $t^2+t+1$ 在有限域中的分解给出。本文使用 $\mathcal N(r+s\omega)=r^2-rs+s^2$ 的约定，所有局部 valuation 与 determinant 结论均在正文推导。[Garrett, Factorization of zeta-functions, reciprocity laws, non-vanishing, pp. 8–9](https://www-users.cse.umn.edu/~garrett/m/mfms/notes_c/factorization_zetas.pdf#page=8)
5. 第 3 节的算子值纯态递归、第 4 节的 tensor 拼接及第 5 节的一般胞提升是本轮推导，不将标准 Eisenstein 算术文献误列为这些新组合结论的来源。未调用有限 Hudson 定理，也没有假设 Wigner 非负。

**建议独立复核的关键关节：** 第 3 节算子值 Fourier 支撑与周期的等价；第 4.1 节 projective commuting subgroup 的等重数与 rank obstruction；第 4.3 节 split 坐标变化是否只引入单位；第 5 节换胞时平面 overlap measure 不变。以上均已在正文给出实际论证，仍须独立审查后再并入主论文。

## 9. 同轮交叉审查：全参数真壳层滤波

审查对象为 `lll-shell-stability-2026-11-04.md` §8；这是另一子代理的推导，本节记录实际逐项审查结果，不将其误称为独立人工认证。已重读 atomic 原始 `build/main.tex` 的 coefficient bounds、raw curvature table、curvature-envelope proof 及 exact jets。

未发现该节推导中的数学缺口，具体核查如下：

1. 统一 $K_J$ 来自有限系数范数、固定频率和 tail 总变差，不依赖“各参数分别为 Schwartz”这一不足的理由。源文 raw curvature table 直接给 transformed constant 的 $s_0=0$ 上界 $13530$；可将该节的 $C_{\rm tr}(0)$ 保守地取为此数。
2. $s\ge1/2$ 时 $z^{-2}e^{-s/z}\le16/e^2$；$s<1/2$ 则从节点 $1$ 展开 $J_i$ 并使用函数值上界。这样正确避开 Gaussian 的二阶导在 $s=0$ 随参数发散的问题。因此 $H_\alpha\le C_*H_1$ 对所有 $\alpha\ge1$ 确由所列原始界导出。
3. $P_K(t)=t\prod_{j\le K}(t-e^{-\kappa e_j})^2$ 的系数交替符号，故绝对和等于 $\prod_{j\le K}(1+e^{-\kappa e_j})^2$，一致有界。前置因子 $t$ 保证各项可积。
4. $P_K(1)\ne0$，所以必须精确扣除两侧原点。原稿已经做了此步；剩余三角格尾项确实由 $\exp(-2\kappa\sum_{j\le K}e_j)\le\exp(-\kappa K(K+1))$ 控制。
5. 固定频带上的比值 $P_{K_0}(e^{-\kappa s})/d_{\mathcal E}(s)^2$ 在所有真壳有严格正的二阶延拓；其它点为正。其紧区间最小值为正。其后每个因子只损失一个固定常数，故总损失为 $\exp(O_S(K))$。
6. 取 $K=\lceil\sqrt{\log(1/\delta)/\kappa}\rceil$ 后，尾项不大于 $\delta$，得到 $\delta\exp(O_S(\sqrt{\log(1/\delta)}))$。该稿所列显式保守常数及 $\delta_S$ 的方向正确。

因此该节确实在所声明的 atomic 全参数条件下，给出通量一致的每个有限频带真壳层近线性界。它没有恢复共同角向取向或复 Fourier 相位。以下固定胞 Hessian 结论来自本刚性证明的线性化，属于另一项结构输入。

## 10. 进一步闭合：固定胞的正定 Hessian 与平方根稳定性

本节检验并证明本轮提出的线性化刚性。它将固定胞结论从未指定指数的半代数误差界加强为平方根率；常数仍然可以依赖胞，不能据此宣称大通量一致状态或涡旋稳定性。

### 10.1 Split 引理的切向版本

保留第 3 节的 $d=p^n$、$p$ 为奇素数及任意辅助空间 $K$。设 $v=f\otimes b$，$b\in K$ 为单位向量，$f$ 为 (C) 的一个 normalized comb-character。设 $w\in\mathbb C^d\otimes K$，并令

\[
\dot P=|w\rangle\langle v|+|v\rangle\langle w|.
\]

若 $\dot P$ 的局部 Weyl 展开仍只支撑于 $XY=0\pmod{p^n}$，则

\[
w=f\otimes b'\qquad\text{对某个 }b'\in K. \tag{Tan}
\]

**证明。** Weyl 共轭只给展开系数乘相位，保持所需零集，故可将陪集平移到零，并按需消去 character。

先设 $f$ 在全群上为常数（即 $r=0$）。写 $w_t=z_t b+y_t$，$y_t\perp b$。对于每个单位 $X$，第 3 节的 Fourier 支撑论证在线性化后给出

\[
D_X(t)=|w_{t+X}\rangle\langle b|+|b\rangle\langle w_t|
\quad\text{与 }t\text{ 无关},
\]

略去共同的正归一化因子。投影到 $b^\perp\leftarrow\mathbb Cb$ 以及其反向块，得 $y_t$ 为常向量。标量块给 $z_{t+X}+\overline{z_t}$ 为常数。令 $\zeta=e^{2\pi i/d}$，对于每个非零 Fourier 标签 $k$，选择两个单位 $X=1,2$，得到

\[
\zeta^k\widehat z(k)+\overline{\widehat z(-k)}=0,
\qquad
\zeta^{2k}\widehat z(k)+\overline{\widehat z(-k)}=0.
\]

$\zeta^k-\zeta^{2k}\ne0$，故所有非零 Fourier 系数消失。于是 $z_t$ 也为常数，得到 (Tan)。这里 $2$ 是单位只需 $p$ 为奇数；所有 split 素数当然满足。

若 $r\ge1$，则 $v_t$ 只支撑于一个模 $p$ 陪集。对于单位 $X$，线性化序列

\[
D_X(t)=|w_{t+X}\rangle\langle v_t|+|v_{t+X}\rangle\langle w_t|
\]

仍为常数。因为 $p>2$，可选择一个模 $p$ 的剩余类，使 $t,t+X$ 都在该陪集外；在那里 $D_X(t)=0$，故该常数为零。固定一个 $t_0$ 满足 $v_{t_0}\ne0$。对于任意不在该陪集内的 $s$，$X=s-t_0$ 是单位；代入 $t=t_0$，得 $|w_s\rangle\langle v_{t_0}|=0$，因此 $w_s=0$。

所以 $w$ 也支撑在同一模 $p$ 陪集。压缩到该陪集后，$X=pX'$ 的 Fourier 支撑条件严格化为模 $p^{n-1}$ 的相同条件；原 $v$ 化为参数 $r-1$ 的 comb-character。对 $n$ 归纳即得 (Tan)。模 $1$ 的基例显然。证毕。

### 10.2 惯性、分歧与全部素因子的切向拼接

在第 4.1 节允许的偶惯性指数及第 4.2 节的分歧情形，局部允许 Weyl 代数是一个最大交换代数，且 $v=e_0\otimes b$，其中 $e_0$ 是某个一维共同特征向量。若 $\dot P$ 属于该交换代数与 $\operatorname{End}(K)$ 的张量积，则它没有不同局部特征空间之间的非对角块。

写 $w=\sum_i e_i\otimes w_i$。对于 $i\ne0$，$\dot P$ 的 $(i,0)$ 块为 $|w_i\rangle\langle b|$，故 $w_i=0$。这同样给出 $w=e_0\otimes b'$。惯性奇指数没有等号态，无需切向讨论。

把此论证与 10.1 按全部素数因子依次应用，得到同形三角胞上的**切向整数壳刚性**：若 $P=|v\rangle\langle v|$ 是 (Ideal) 的纯态，并且 $\dot P$ 的 Weyl 支撑也落在整数 norm cone，则 $w\in\mathbb Cv$。对复射影空间的标准水平切向量 $\langle v,w\rangle=0$，这强迫 $w=0$。

### 10.3 能量 Hessian 严格正定

继续假设第 1 节的 sharp certificate 与 (IZ)。先考虑同形胞 $\Lambda=\sqrt M A$，固定相位，并令 $v$ 是等号态。取任一非整数 norm 标签 $j$，选择其频率代表 $k_j$。由 (IZ)，$c_j=(g-f)(k_j)>0$；亏损恒等式的逐项非负性给

\[
\delta(v')\ge c_j|\langle v',U_jv'\rangle|^2
\quad\text{对所有附近单位态 }v'. \tag{LBtan}
\]

在 $v$ 处该 overlap 振幅为零。对实曲线 $v(t)=(v+tw)/\|v+tw\|$，$\langle v,w\rangle=0$，若能量 Hessian 沿 $w$ 为零，则 (LBtan) 强迫

\[
\operatorname{tr}(U_j\dot P)=0
\qquad\text{对所有非整数 norm 标签 }j.
\]

因此 $\dot P$ 支撑于整数 norm cone；10.2 给 $w=0$。由于极小值处 Hessian 本来非负，它现在在每个非零射影切向量上严格为正。这个论证不需要把无限 alias 权重逐项微分：对每个 forbidden 标签保留一个正的单项下界已经足够。

对任意一般胞的等号态，使用第 5 节的同形大胞。由较小胞到较大胞的态映射，在乘上固定归一化因子后，是固定相位 LLL Hilbert 空间之间的线性等距嵌入，而且对**该空间的每一个态**保持 $\beta$。因此其切向量及 Hessian 也保持。较大胞的正定性立即传回原胞。

### 10.4 固定胞的状态与零点平方根率

固定 $\Lambda$ 及兼容相位，假设等号集 $\mathcal Z$ 非空。在复射影距离

\[
d([v],[u])=\min_{\theta\in\mathbb R}\|v-e^{i\theta}u\|_2
\]

下，存在 $c_\Lambda>0$，使所有单位态满足

\[
\boxed{\quad
\beta_Q(v)-\Theta_\triangle
\ge c_\Lambda\,d([v],\mathcal Z)^2.
\quad} \tag{QS}
\]

证明如下：10.3 的正定 Hessian 使每个极小值孤立，并给其邻域内的二次下界。紧的射影空间内，闭的极小值集因此为有限集；取有限邻域的共同常数即可。剩余紧集上的亏损有正下界，且距离有有限上界，补齐全局 (QS)。不同边界相位之间可用磁平移作能量和内积保持的酉识别，故固定胞的常数还可取为对相位一致。

所有极小态的 $N$ 个零点都简单。固定有限维 LLL 空间中，系数范数控制每个固定坐标片上的 $C^1$ 范数；极小态集合有限，故可统一选择互不相交的零点小圆盘及正的局部导数下界。对足够小的 $\delta$，选最近极小态，Rouché 定理在半径为常数乘状态距离的圆盘中各给一个零点。由 (QS)，存在匹配使

\[
\max_{1\le j\le N}\operatorname{dist}_{\mathbb C/\Lambda}
(z_j,z_j^{\triangle})\le C_\Lambda\sqrt\delta. \tag{ZeroQS}
\]

这给出固定胞、允许旋转与相位/位置匹配后的实际零点平方根稳定性。若等号集为空，仅能陈述严格正能隙；不能定义到空集的距离再声称 (QS)。本节未控制 $c_\Lambda$ 或 $C_\Lambda$ 随胞形与磁通量的变化。
