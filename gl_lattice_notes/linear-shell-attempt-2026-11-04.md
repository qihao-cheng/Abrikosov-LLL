# 从 atomic 插值逆到真壳层的统一线性稳定性

日期：2026-11-04。状态：完整条件性工作证明；待交叉复核及独立人工检查。本文件承接 [近线性估计](lll-shell-stability-2026-11-04.md) 的 §8，不修改该旧稿或主论文。新的关键并非继续优化 Gaussian 多项式，而是使用 atomic 原文证明中的**整个有界插值逆**，其适用范围比原文的 Gaussian 参数族更大。

**本轮结论。** 若接受 atomic 源文的全 Banach 空间 Schur 逆、谱收敛及 α=1 的定量余量，则对任意 tempered 双正测度 μ、μ̂、两个 origin atoms 均为1，任意有限 S，有

\[
\int_{0<b|x|^2\le S}
\operatorname{dist}(b|x|^2,\mathcal E)^2\,d\mu(x)
\le C_S\left(\int e^{-\pi|x|^2}\,d\mu-\Theta_\triangle\right).
\tag{L}
\]

Cₛ 不依赖 μ。特别地，对纯 LLL 环面它与胞形、通量和相位均无关。同一界用于 μ̂。因此可以把此前统一 δ^θ（θ<1）加强为真正的统一线性 δ 率。这里的常数保守且可能极大；没有声称数值有效性。

完整证明在 §§1–5。§6 专门核查原点与可积性；§7 区分这个结果与仍未证明的角向、状态和零点一致稳定性。

## 1. 外部输入及其准确范围

记 b=√3/2、h=17/50、H=27/50、s=b|x|²。用 𝒩 表示 atomic 的正 residue 节点，用

\[
\mathcal E=\{m^2+mn+n^2:m,n\in\mathbb Z\}\setminus\{0\}
\]

表示真正的三角壳，𝒠⊂𝒩。原文位置均指本地 [atomic build/main.tex](../papers/00_openai_090/An-atomic-certificate-for-triangular-lattice-universal-optimality-September-26-2026/build/main.tex)。

本证明明确使用以下源内容。

1. **任意 ℓ¹ 系数的函数论性质。** 约900–912行写明：tail spectral measures 在总变差范数收敛，相应函数级数在每个 Schwartz seminorm 收敛；无需任何 Σnʳ|cₙ| 的额外矩条件。约913–979行证明 Fourier 波公式、所有 divided transformed waves 的正衰减及 F₂=F̂₁。
2. **完整节点的 jets 与重复项。** 约980–1057行给出 direct jet map、反变换坐标及 trigonometric columns 在后续同余节点上的重复项。它们是任意 coefficient lists 的线性恒等式。
3. **有界 Schur 逆。** 约1490–1624行给出固定算子 R、B、C、D、A 及其范数，分成 ± 两个系统，并在完整 Banach 空间 ℓ¹(T;ℝ²) 上用 Neumann 级数求逆。Gaussian 目标只用来验证具体 target summable，以及后续较小系数和正性；求逆本身没有 Gaussian 参数、参数多面体或 target range 限制。
4. **曲率算子界。** 约1756–1833行的 curvature envelopes 对任意具有给定 coefficient norm 的列表成立；s₀=0 可用 finite bound 1510、tail bound 26500。
5. **α=1 的正余量。** [certificate.md](../fourier_stability_proposal/certificate.md) 及 [audit](../fourier_stability_proposal/certificate-audit.md) 从源文得到
\[
g-f\ge a_0e^{-\pi hs}d_{\mathcal N}(s)^2,\qquad
\widehat f\ge a_0e^{-\pi hs}d_{\mathcal N}(s)^2,\qquad
a_0=\frac{0.00024}{D_1}>0.
\tag{1}
\]
这里 f 是源文 α=1 的 Gaussian certificate，g=e^{-π|x|²}，D₁ 是其归一化常数。

下面构造的 F₁ 一般**不是**正性证书；它无需满足 F₁≤φ 或 F̂₁≥0。使用的是其 signed remainders 能被 (1) 的两项正余量绝对控制。

## 2. 任意紧支撑径向目标的插值引理

以 φ∈C_c^\infty([0,∞);ℝ) 表示平方半径 profile；其物理函数为 Φ(x)=φ(b|x|²)。这里光滑性采用可光滑延拓到原点左侧的 usual half-line 约定，故 Φ∈𝒮(ℝ²)。

**引理 1（任意 compact profile 的共同节点插值）。** 存在实径向 Schwartz 函数 F₁、F₂，F̂₁=F₂，使

\[
F_1(n)=\varphi(n),\quad F_1'(n)=\varphi'(n),\qquad
F_2(n)=F_2'(n)=0\quad(n\in\mathcal N).
\tag{2}
\]

本式把 Fᵢ 写成 s-profile，导数均为 d/ds。若 Jᵢ(s)=e^{πhs}Fᵢ(s)，则存在有限 Kφ，使

\[
\frac12|J_i''(s)|\le K_\varphi
\qquad(s\ge0,\ i=1,2).
\tag{3}
\]

该常数可由 φ 的有限节点数据和源文固定矩阵界明确计算。

**证明与 source 适用性核对。**

源文的有限节点 f={1,3,4,7,9,12,13,16,19,21}，tail 为 T=𝒩∖f。对两侧 input ansatz 保留这些 unknown finite/tail columns，但把全部 fixed columns 设为

\[
c_{i,0}=d_{i,0}=C_i=0.
\tag{4}
\]

这是对同一线性插值系统换右端；R、B、C、D、A 都不改变。特别地，源文为了 Gaussian sign proof 固定的 cᵢ,₀=.44、C₁=−.006、C₂=.006 **不再需要**。改变它们不改变未知量的线性算子，只删掉对应的 fixed-column forcing。

在正节点 n，令 vₙ=H（n∈f）或 h（n∈T）。direct local jet map 为

\[
(c_n,d_n)\longmapsto
e^{-\pi v_n n}Q_n
\bigl(c_n,\ d_n+(D_n-\pi v_n)c_n\bigr).
\]

因此所需的 side-1 target coefficient vector 是

\[
y_n=
\frac{e^{\pi v_n n}}{Q_n}
\begin{pmatrix}
\varphi(n)\\
\varphi'(n)+(\pi v_n-D_n)\varphi(n)
\end{pmatrix};
\tag{5}
\]

side-2 target 为0。φ 紧支撑，所以 y 的 finite 部分 r 和 tail 部分 s 都是有限列表；特别 s∈ℓ¹。这里没有目标值在原点的方程，也没有需要另外满足的 origin compatibility condition。

直接代入源文 block equations：

\[
u_1=Ru_2+\mathcal B w_2+r,\qquad
u_2=Ru_1+\mathcal B w_1,
\]
\[
w_1=\mathcal C u_2+\mathcal D w_2-\mathcal A u_1+s,\qquad
w_2=\mathcal C u_1+\mathcal D w_1-\mathcal A u_2.
\tag{6}
\]

取 uε=u₁+εu₂、wε=w₁+εw₂，ε=±1。两侧的 target 都是 rε=r、sε=s。源文给出

\[
\|(I-\varepsilon R)^{-1}\|\le N_\varepsilon,\quad
N_+=17,\ N_-=5,
\]
\[
\|\mathcal B\|\le340,\quad
\|\mathcal D\|\le\gamma=3\cdot10^{-8},\quad
\|\mathcal C\|+\|\mathcal A\|\le\beta=3\cdot10^{-10}.
\]

Schur 算子满足

\[
\left\|
\varepsilon\mathcal D+
(\varepsilon\mathcal C-\mathcal A)
(I-\varepsilon R)^{-1}\varepsilon\mathcal B
\right\|
\le\gamma+340\beta N_\varepsilon<1.
\tag{7}
\]

故它在完整 ℓ¹ 空间有逆，适用于 (5) 的任意有限 target。设 Rφ=||r||₁、Sφ=||s||₁，则可以取

\[
W_\varepsilon=
\frac{S_\varphi+\beta N_\varepsilon R_\varphi}
{1-\gamma-340\beta N_\varepsilon},
\qquad
U_\varepsilon=N_\varepsilon(R_\varphi+340W_\varepsilon).
\tag{8}
\]

由 half-sum/half-difference 恢复两侧可取

\[
a_L=\frac{U_++U_-}{2},\qquad
a_T=\frac{W_++W_-}{2},
\quad
\|u_i\|_1\le a_L,\quad\|w_i\|_1\le a_T.
\tag{9}
\]

源文的 arbitrary-ℓ¹ spectral convergence 于是给实径向 Schwartz Fourier pair，完整 block equations 正是 (2)，包括有限列的所有重复节点。没有省略 tail equations，也不要求 φ 属于 Gaussian targets 的有限参数族。

固定列全为0，故无需 constant-column 曲率项。源文 s₀=0 的 curvature envelope 给出 (3)，可以取

\[
K_\varphi=1510a_L+26500a_T.
\tag{10}
\]

证毕。

## 3. 两个 signed remainders 的全局控制

令 Gφ(s)=e^{πhs}φ(s)。由 (2)，

\[
(G_\varphi-J_1)(n)=(G_\varphi-J_1)'(n)=0,\qquad
J_2(n)=J_2'(n)=0
\quad(n\in\mathcal N).
\]

Gφ 仍为光滑紧支撑 profile，故其二阶导有有限上界。对任意 s≥0，选择最近的**正**节点 m；在 m 到 s 的整个线段上用 Taylor 积分余项，得到

\[
|G_\varphi(s)-J_1(s)|
\le \left(\frac12\|G_\varphi''\|_\infty+K_\varphi\right)
|s-m|^2,\qquad
|J_2(s)|\le K_\varphi|s-m|^2.
\tag{11}
\]

这包含 s=0：此时 m=1，|s−m|=1。这里没有把原点错误地加入节点集，也没有把仅远场成立的曲率界用于近场。

置

\[
A_\varphi=\frac12\|G_\varphi''\|_\infty+K_\varphi,\qquad
C_\varphi=A_\varphi/a_0.
\tag{12}
\]

若 supp φ⊂[0,R]，上述有限 target 数据给 Rφ+Sφ≤CR||φ||C¹；(8)–(10) 对其线性，且 ||(e^{πhs}φ)''||∞≤CR||φ||C²。因此还可统一取 Cφ≤CR||φ||C²。这里 R 固定，未声称 CR 对 support radius 一致。

乘回 e^{-πhs}，结合 (1)，全空间逐点有

\[
|\Phi-F_1|\le C_\varphi(g-f),\qquad
|F_2|\le C_\varphi\widehat f.
\tag{13}
\]

本式是新的核心：没有额外 Gaussian 参数，没有失去平方根，也没有逼近极限的归一化损失。

## 4. 统一的径向求积误差

设 μ 为 positive tempered measure，Fourier transform μ̂ 也是 positive tempered measure，且

\[
\mu(\{0\})=\widehat\mu(\{0\})=1.
\tag{14}
\]

定义

\[
\delta=\int g\,d\mu-\Theta_\triangle
=\int_{x\ne0}(g-f)\,d\mu
+\int_{\xi\ne0}\widehat f\,d\widehat\mu
\ge0.
\tag{15}
\]

**定理 2（任意 compact radial test 的线性求积估计）。** 对每个 φ 如上，

\[
\boxed{\quad
\left|\int\Phi\,d\mu-\sum_{a\in A}\Phi(a)\right|
\le C_\varphi\,\delta.
\quad}
\tag{16}
\]

**证明。** F₁ 为 even Schwartz 函数，故 distributional Fourier pairing 给

\[
\int F_1\,d\mu=\int F_2\,d\widehat\mu.
\]

分别拆开两个原点得到

\[
\int\Phi\,d\mu
=\Phi(0)-F_1(0)+F_2(0)
+\int_{x\ne0}(\Phi-F_1)\,d\mu
+\int_{\xi\ne0}F_2\,d\widehat\mu.
\]

Poisson 求和在单位面积 A 上给

\[
F_1(0)+\sum_{a\in A\setminus\{0\}}\Phi(a)
=\sum_{a\in A}F_1(a)
=\sum_{a^*\in A^*}F_2(a^*)
=F_2(0).
\]

因 A 和 A* 的所有非零 squared radii 都在𝒩，(2) 已满足这里全部 contacts。故 origin 常数恰为 Σa∈AΦ(a)。对余项用 (13) 和 (15)，即得 (16)。□

这个结论不要求纯态、自对偶、周期性或 point-configuration interpretation。实 radial test 不会识别角向结构；右侧的三角和只取其径向壳层重数。

## 5. 统一线性真壳层、假壳40及壳层重数

固定 S>0。选择非负 χ∈C_c^\infty([0,∞))，满足 χ≡1 于 [0,S] 且 supp χ⊂[0,S+1]。令

\[
R_S(s)=\prod_{\substack{n\in\mathcal E\\n\le S+1}}(s-n)^2
\]

（空积为1），并取

\[
m_S=\min_{0\le s\le S}
\frac{R_S(s)}{d_{\mathcal E}(s)^2}>0.
\tag{17}
\]

在区间中的 true-node 零点按严格正的二阶极限延拓；其他点分子、分母正，故最小值确实正。设

\[
\varphi_S(s)=m_S^{-1}\chi(s)R_S(s).
\tag{18}
\]

则 φS≥0，φS(s)≥d𝒠(s)²（0≤s≤S），并且 φS(n)=0 对所有 n∈𝒠 成立；有限 support 内的真壳由 R 消掉，其余由 χ 消掉。

定理2中 ΣAΦS=ΦS(0)，而 μ 的 origin atom 为1，因此

\[
0\le\int_{x\ne0}\Phi_S\,d\mu
=\int\Phi_S\,d\mu-\Phi_S(0)
\le C_{\varphi_S}\delta.
\]

这证明 (L)，可取 CS=CφS，其完全可计算的保守定义由 (5)、(8)–(12)、(17)–(18) 给出。

μ̂ 同样满足 (14)，且 Fourier inversion 返回 μ 的 reflection，而 g 是偶且自对偶。因此它有同一个 δ；应用定理2得

\[
M_{\mathcal E}(S;\mu)+M_{\mathcal E}(S;\widehat\mu)
\le2C_S\delta.
\tag{19}
\]

若 μ̂=J_*μ（纯 LLL 态的情形），两个径向矩恰相等；仍是同一式 (19)。

特别地，对 0<ε<1，选择 bump φ≥1 于 [40−ε,40+ε]，支撑在 (39,43) 内，并取非负值。这个带内没有任何真壳，故 φ 在所有真壳取零，φ(0)=0。于是

\[
\mu\{40-\varepsilon\le s\le40+\varepsilon\}
\le C_\varepsilon\delta.
\tag{20}
\]

常数对所有通量一致。更一般，带内离真壳至少 η 的质量由 (L) 除 η² 控制。

还可以恢复固定真壳的强度。固定 e∈𝒠，选一个仅含此 true shell 的有限区间 I⊂(0,∞)，e 在其内部，两个端点与所有 true shells 有正距离；选择 smooth bump 等于1于 e 的较小邻域、支撑于 I 内部。定理2给该 smooth shell intensity=rₑ+O(δ)。使用 (L) 控制 I 内 bump 不等于1的区域，就得到 μ{s∈I}=rₑ+O_I(δ)。包含或不包含端点均可：这一步不需要 boundary 无原子，因为相应边界及 transition region 离真壳有固定正距。I 必须排除原点，否则还要加单位原子。

若 I 还位于 e 的最近壳区间内，则一个固定孤立真壳的归一化平方半径 RMS 宽度，即 [∫_{s∈I}|s−e|²dμ/μ{s∈I}]^{1/2}，是 O_I(√δ)，只要 δ 足够小使分母 rₑ+O_I(δ) 保持正下界。它没有给共同角向取向或峰的半高宽。

## 6. 双正测度推广的原点与可积性边界

**可积性。** 正 tempered measure 对 Schwartz 函数绝对可积；μ̂ 也为正 tempered measure。Φ 紧支撑，F₁、F₂、g、f、f̂ 均为 Schwartz，故 (15)–(16) 中每个积分有定义，Fourier pairing 和 Poisson 求和合法。更直接地，(13) 已把两个 signed remainders 的绝对积分控制在已知非负、有限的 α=1 slack 积分之下。

**无需孤立原点。** 只要求原点原子质量恰为1，其他质量可以积聚到原点附近。因为 μ−δ₀、μ̂−δ₀ 仍为正测度，可以精确拆除原点；(11) 全局含 s=0，邻近原点没有控制缺口。

**两个单位原点缺一不可。** 若原点质量是 m₀、n₀，则上述 origin 常数变成
m₀[Φ(0)−F₁(0)]+n₀F₂(0)，一般不等于 ΣAΦ。不能把 mixed state 的较小 Fourier origin mass、有限窗口连续 intensity 的零 origin atom，或未归一化密度直接代入 (16)。若要处理这些对象，必须另补 origin-mass error 或窗口极限估计。

**不是概率测度。** μ 可有无限总质量。本证明没有对常数1积分；Φ 紧支撑，其他测试为 Schwartz。旧近线性证明的 Pₖ(t) 需要前置 t，正是同一可积性要求。本线性证明使用 compact Φ，已自动满足它。

**一般 Fourier pairing。** 因 F₁ radial even，Fourier inversion 的 reflection 无影响；不需要预先假设 μ=μ̂ 或 μ=J_*μ。对 μ̂ 的对偶使用也只需要 g 的偶性及自对偶。

**适用对象。** 纯 LLL 环面 overlap measure 由既有论文自动满足这些条件。点配置的某些 thermodynamic limiting autocorrelation/diffraction pair 也可能满足，但有限窗 diffraction 通常没有单位原点原子，因此本文件不直接声称有限窗、磁盘或 GL 全模型的同一误差率。

这些核查也确认旧稿 §8.4 的 general double-positive 近线性推广在相同 (14) 与 tempered 假设下合法；新证明在这一类上直接加强为线性。

## 7. 失败路线、证明范围与剩余问题

此前的非负 Gaussian 多项式滤波只得到 δexp(O(√log(1/δ)))。其 K-dependent normalization 是该证明方法的损失，不是 θ=1 不成立的例子。本轮没有把这个损失解释为反例。

最初考虑过仅靠全部 Gaussian moments 的大小约束、Müntz 逼近或 complex Gaussian 延拓去寻找线性率。这些都未成为最终证明输入。直接读取源文的完整插值逆后，发现它允许 arbitrary compact radial jets；这绕过了无限次 Gaussian 逼近和参数一致解析延拓的额外问题。

(L) 是真正的**频带固定、通量一致、线性**真壳层稳定性，而且不依赖 pure-state equality classification。它只处理径向 overlap 数据。要由此统一控制一个共同旋转格、复 overlap 相位、状态距离或实际涡旋位置，仍需额外结构定理。另稿的固定胞 Hessian 和零点 O(√δ) 不能自动提供对 N 一致的常数。

本文件新增的外部依赖是 source 第5节整个 ℓ¹ 插值逆，不仅是原主论文的抽象 sharp-certificate hypothesis，也不仅是 certificate.md 中的 α=1 两项下界。应在任何对外定理中清楚写出这项更强输入。其 source finite checker 的既有运行记录不等于本轮对源文或新组合推论的独立人工认证。

**同轮交叉审查。** [interpolation-redteam-2026-11-04.md](interpolation-redteam-2026-11-04.md) 记录另一协作分支对源文 Schur 逆、fixed columns、targets、Schwartz 与曲率、origin 自由度及 linear majorant 的逐项审查，结论未发现缺口。主分支也读取了对应源文与本稿。它们均是同系统 AI 交叉检查，不是独立人工认证。


## 8. 更强的证书推论：同时消去所有假节点

这一节是前述插值引理的结论，不另加“真壳零集证书”假设。它也解释为何全参数 Gaussian 多项式逼近的损失不是本问题的障碍。

### 8.1 固定频带的 anti-self-dual perturbation

对任意 φ≥0、compact smooth、在所有 true shells 取零的 profile，取引理1的 F₁、F₂ 并令

\[
V_\varphi=F_1-F_2,\qquad
\widehat V_\varphi=-V_\varphi,\qquad
V_\varphi(n)=\varphi(n)\quad(n\in\mathcal N).
\]

Poisson 自动给

\[
V_\varphi(0)=F_1(0)-F_2(0)
=-\sum_{a\in A\setminus\{0\}}\varphi(s(a))=0.
\]

不要求 φ(0)=0。令 w(s)=e^{-πhs}d𝒩(s)²。由 (11)，

\[
V_\varphi\ge\Phi-L_\varphi w,\qquad
L_\varphi=A_\varphi+K_\varphi.
\]

选择 λ>0 满足 λLφ≤a₀/2。新函数 fφ=f−λVφ 的两个 slack **同时**加上 λVφ，故

\[
g-f^\varphi\ge\tfrac12(g-f)+\lambda\Phi,\qquad
\widehat f^\varphi\ge\tfrac12\widehat f+\lambda\Phi.
\tag{21}
\]

它仍为实径向 Schwartz sharp Gaussian certificate：true contacts 保持，Vφ(0)=V̂φ(0)=0 保持原点归一化。选择 §5 的 φS 即给一个在整个固定带上直接付出真壳层代价的 certificate。

### 8.2 单个证书的两个零集恰为真壳层

枚举假节点 𝒩∖𝒠={nⱼ}。取非负 bump φⱼ 支撑于 (nⱼ−1/4,nⱼ+1/4)，φⱼ(nⱼ)=1。它在所有 true nodes 和原点取零。对应 Vⱼ、Lⱼ 均如上。

取递增的 Schwartz seminorm 序列 pₘ，并选每个 λⱼ>0 满足

\[
\lambda_jL_j/a_0\le2^{-j-1},\qquad
\lambda_jp_m(V_j)\le2^{-j}\quad(1\le m\le j).
\tag{22}
\]

每个 j 只需满足有限个约束，因而总可选择正 λⱼ。对任意固定 seminorm，尾项几何可和，故

\[
V=\sum_j\lambda_jV_j\in\mathcal S(\mathbb R^2),
\qquad \widehat V=-V,\qquad V(0)=0.
\]

令 f*=f−V。对有限 partial sums 先用 (21) 的证明，再取点态极限，得

\[
g-f^*\ge\tfrac12(g-f)+\sum_j\lambda_j\Phi_j,\qquad
\widehat f^*\ge\tfrac12\widehat f+\sum_j\lambda_j\Phi_j.
\tag{23}
\]

旧 slack 在非节点严格正；假节点 nⱼ 新增至少 λⱼ>0；每个 true node 上旧 slack 与所有 Vⱼ 都为0。因此

\[
\{g-f^*=0\}=\{\widehat f^*=0\}
=\{x:b|x|^2\in\mathcal E\}.
\tag{24}
\]

在 true node 的邻域保留了旧二次下界的一半，且新 slack 光滑非负、取值为0，故其零在 s 坐标仍恰为二阶。原点没有改动，f* 保持 sharp normalization。

这给出一个**同时消去全部假零节点**的单一 sharp auxiliary function。它是 Schwartz 拓扑下的构造性存在性证明，没有声称给出可实算的有效小系数或最优 band 常数。任意固定 [0,S] 上，把 true nodes 的正二次系数与其余紧集上的严格正性结合，即有两个新 slack ≥cS d𝒠²，因而也可直接从双 slack identity 恢复统一线性定理。

英文完整证明已单独写入 [linear_shell.tex](../paper/parts/linear_shell.tex)，其中 (AI) 与原主稿的 (AF) 分开陈述，并包含 arbitrary compact radial test lemma、linear shell theorem、固定壳重数及上述 sharpened-certificate 命题。

本节 anti-self-dual 等式、Poisson 原点值、两侧同时加同一 perturbation、Schwartz seminorm 对角求和及 true-node 二阶下界，已由另一协作分支按公式逐项检查，未发现断点；此检查仍属于同系统 AI 交叉检查。


