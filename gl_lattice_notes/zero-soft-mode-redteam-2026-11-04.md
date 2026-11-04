# 零点软模反例的独立分支检查

日期：2026-11-04。范围：独立检查同轮提出的周期 phase family 是否排除对通量一致的零点最大匹配估计 Cδ^θ（θ>1/4）。这是同系统 AI 的交叉推导，不是独立人工认证。本文不改另一分支的构造文件。

**结论。** 候选成立，前提是距离精确定义为：磁长度单位下、不除以胞尺度的 torus 零点匹配距离，目标是一个与原胞相容的单一单位密度三角格。与所有相容旋转、所有平移、所有双射匹配同时取 inf，最大误差仍有下界 c/m；后续 §9 单独核查并证明 normalized RMS / Wasserstein-2 也有同阶下界。能量差为 O(m⁻⁴)，故在锐下界成立的条件下，任何通量一致的指数 θ>1/4 都不可能。这个反例不排除独立选择局部平移的局部 patch 几何估计。

下面按 holonomy、Fourier 表示、局部展开、任意匹配及度量边界逐项核查。

## 1. 单位三角态与 boundary phases

取面积一的正向三角基 a₁,a₂，a₁∧a₂=1，A=ℤa₁+ℤa₂。可选择一磁通量态 u₀ 满足

\[
T_{a_1}u_0=T_{a_2}u_0=u_0.
\]

因为这两个算子交换，此 phase choice 与磁 cocycle 相容。需要保留的细节是：对 λ=ra₁+sa₂，

\[
T_\lambda u_0=(-1)^{rs}u_0,
\tag{1}
\]

并非所有 λ 的 eigenvalue 都是1。此 scalar 不影响任何零点。

固定 u₀ 的一次归一化，例如 ||u₀||L²(A)=1，不随 m 变化。令 z₀ 为其一个简单零点。磁周期性使 |u₀| 在整个平面有界，而

\[
c=\partial_z u_0(z_0)\ne0,\qquad
\partial_{\bar z}u_0(z_0)=0.
\tag{2}
\]

第二式来自 LLL 方程及 u₀(z₀)=0。

设 Λm=mA、h=−a₂/m。每个 Tbh 都保持原 Λm 边界相位，因为对两基周期，ma₁∧bh=−b、ma₂∧bh=0。且

\[
T_{mh}u_0=T_{-a_2}u_0=u_0,\qquad
T_{(b+m)h}u_0=T_{bh}u_0.
\tag{3}
\]

这里相同方向的 Weyl multiplication 没有额外相位。

## 2. 连续 Fourier 级数与离散 phase family 是同一态

取固定 0<η≤1/2，

\[
\phi(x)=\eta\cos(2\pi x),\qquad F(x)=e^{i\phi(x)}
=\sum_{b\in\mathbb Z}a_be^{2\pi ibx}.
\]

F 为光滑周期函数，故

\[
\sum_b(1+b^2)|a_b|<\infty.
\tag{4}
\]

定义物理态

\[
v_m=\sum_{b\in\mathbb Z}a_bT_{bh}u_0.
\tag{5}
\]

级数在局部及所需导数意义下收敛。由 (3)，按 b mod m 分组，系数为

\[
\widetilde a_j=\sum_{b\equiv j\ (m)}a_b
=\frac1m\sum_{t=0}^{m-1}F(t/m)e^{-2\pi ijt/m}.
\tag{6}
\]

这是 exact alias identity，不是渐近公式。

也可以选 Weyl clock-and-shift 坐标 X=T_{a₁/m}、Z=T_h，满足 XZ=e^{-2πi/m²}ZX。因 X^N=Z^N=1（N=m²），可用标准 clock basis；u₀/m 对应 normalized comb

\[
c^{(0)}_{mt}=m^{-1/2},\quad c^{(0)}_j=0\ (m\nmid j).
\]

在该 basis 上，(5) 除以 m 后的系数正是

\[
c^{(m)}_{mt}=m^{-1/2}F(t/m),\qquad
c^{(m)}_j=0\ (m\nmid j).
\tag{7}
\]

因此它就是 [主稿 phase-family 构造](../paper/stability_and_rigidity.tex) 中已有的态。||v_m||L²(Λm)=m，除以 m 即为单位态；此归一化不改变 β 或零点。不要把随 m 归一后的 derivative c=O(1/m) 与下面固定 u₀ 的局部常数混用。

## 3. 每个宏观胞拉回后的相位

对 λ=ra₁+sa₂，由 Weyl commutator 与 λ∧h=−r/m，

\[
T_{-\lambda}v_m
=(-1)^{rs}\sum_ba_be^{2\pi ibr/m}T_{bh}u_0.
\tag{8}
\]

整体的 (−1)rs 可删去。T−λ 拉回后的零点 w，对应原态中 z₀+λ+w。因此局部方程仅依赖 x=r/m，不依赖 s。

正号 e^{+2πibr/m} 在此十分重要：它决定下面位移的符号。

## 4. 全 b 一致的 Taylor 余项与真实零点

对 |w| 在一个固定小圆盘内，有常数 C 使任意整数 b、任意足够大的 m 都满足

\[
\left|
T_{bh}u_0(z_0+w)-c(w-bh)
\right|
\le C\bigl(|w|^2+b^2|h|^2\bigr).
\tag{9}
\]

证明分两段。

- 若 |bh| 不超过固定小常数，在 z₀ 附近对 u₀(z₀+w−bh) 及 magnetic phase 做二阶展开。由于 u₀(z₀)=0、∂bar u₀(z₀)=0，线性项恰为 c(w−bh)。交叉项由 |w|²+b²|h|² 控制。
- 若 |bh| 超过该常数，|Tbh u₀|≤||u₀||∞，而线性比较项至多 C(|w|+|bh|)；这些均被一个固定倍数的 b²|h|² 控制。故大 b 不要求全平面普通导数一致有界。

将 (9) 乘 a_b e^{2πibx} 后求和，使用 (4) 得

\[
\sum_ba_be^{2\pi ibx}T_{bh}u_0(z_0+w)
=cF(x)\left(w-\frac{h\phi'(x)}{2\pi}\right)
+O(|w|^2+|h|^2),
\tag{10}
\]

误差对 x∈[0,1] 一致。这里

\[
\sum_bba_be^{2\pi ibx}
=\frac{F'(x)}{2\pi i}
=\frac{\phi'(x)}{2\pi}F(x).
\]

在候选中心 wₓ=hφ'(x)/(2π)=O(h) 附近，把左侧乘上局部 Fock factor e^{π|z₀+w|²/2}，得到真正的全纯函数。其与一个非零系数乘 (w−wₓ) 的差，在 |w|=O(h) 区域是 O(h²)。Rouché 应用于半径 C₀h² 的圆（C₀ 充分大、独立 x,m），给唯一简单零点

\[
w_r=\frac{h\phi'(r/m)}{2\pi}+O(m^{-2})
=-\eta h\sin(2\pi r/m)+O(m^{-2}).
\tag{11}
\]

物理 u 本身不全纯，不能省略这一 Fock-factor 步骤。u₀ 的简单零导数以及 |F(x)|=1 使 Rouché 常数一致。

每个 A 胞对应的这些小圆盘相互分离。它们在 Λm 上给 m² 个简单零点，已达到 LLL 零点总数 N=m²，因此穷尽全部零点。可以写成

\[
Z_m=\{z_{r,s}=z_0+ra_1+sa_2+w_r:
0\le r,s<m\}\pmod{\Lambda_m}.
\tag{12}
\]

为后续邻接论证，(11) 足以给

\[
w_{r+1}-w_r=O(m^{-2}),
\tag{13}
\]

因为主项差为 O(h/m)，而两个各为 O(m⁻²) 的余项相减仍是 O(m⁻²)；不需对 remainder 再求导。

## 5. 三点差分

当 m 被4整除，固定 s=0，并取 r₀=0、r₁=m/4、r₂=m/2。由于 λ₀−2λ₁+λ₂=0，(11) 给

\[
z_{0,0}-2z_{m/4,0}+z_{m/2,0}
=2\eta h+O(m^{-2}).
\tag{14}
\]

故其模至少为 c₀/m，其中 c₀>0 与 m 无关。符号与 (8)–(11) 一致；就下界而言符号不影响结论。

这一步对所有 m∈4ℕ 成立。选择 m=2ᵏ（k≥2）可与原 global-Hilbert 反例保持同一序列，但零点论证不需任何惯性素数或方向分类。

## 6. 任意旋转、平移与匹配：几何下界

明确定义比较族

\[
\mathscr T_{\Lambda_m}
=\{(t+RA)/\Lambda_m:\ R\text{ 为旋转},\
\Lambda_m\subset RA,\ t\in\mathbb C\}.
\tag{15}
\]

每个目标有 N 个零点。这个族允许任意平移，比固定 holonomy 的三角等号态零点族更大。定义 bottleneck 距离

\[
d_{\mathrm{match}}(Z_m,\mathscr T_{\Lambda_m})
=\inf_{Y\in\mathscr T_{\Lambda_m}}
\inf_{\pi:Z_m\to Y\ {\rm bijective}}
\max_{z\in Z_m}d_{\mathbb C/\Lambda_m}(z,\pi(z)).
\tag{16}
\]

torus 距离使用原始欧氏磁长度单位；不再除以 m。

取任意目标及任意匹配，设最大误差为 ε。对每个 canonical plane zero z_{r,0}，从对应目标点选一个 plane lift y_r，满足 |z_{r,0}−y_r|≤ε。因为 Λm⊂RA，每个这种 lift 都仍属于同一个 t+RA。这是 compatibility 在几何步骤中的必要用途。

若 ε 小于一个固定常数（例如三角格最小点距 ℓA 的1/8），由 (13)，

\[
y_{r+1}-y_r\in RA,\qquad
|y_{r+1}-y_r-a_1|\le2\varepsilon+O(m^{-2}).
\tag{17}
\]

对充分大的 m，右侧小于 ℓA/2。任何半径小于 ℓA/2 的圆盘至多含 RA 的一个格向量，因为 RA 的最小非零间距仍为 ℓA。因此所有这些相邻差 y_{r+1}−y_r 必须是同一个向量，尽管原始匹配任意、R 任意。

沿 r=0,…,m/2 的链求和，得到

\[
y_0-2y_{m/4}+y_{m/2}=0.
\]

三点各自的匹配误差于是给

\[
4\varepsilon
\ge|z_{0,0}-2z_{m/4,0}+z_{m/2,0}|
\ge c_0/m.
\tag{18}
\]

若 ε 不小于所选固定阈值，则它当然也大于 c/m（取 m 足够大）。因此对所有目标与匹配取 inf，仍有

\[
\boxed{\quad
d_{\mathrm{match}}(Z_m,\mathscr T_{\Lambda_m})\ge c/m.
\quad}
\tag{19}
\]

此证明正确处理了 torus lift；不假设匹配事先尊重网格标签，不假设目标与 A 同向，也没有把最大匹配误差误当成平均误差。

## 7. 与能量率合并

(7) 的 exact ambiguity identity 已在主稿证明。重核其能量估计的关键是

\[
W_r'(0)=0,\qquad
\sup_x|W_r''(x)|\le C e^{-3\kappa r^2/4},
\]

以及 discrete difference Parseval 给

\[
\sum_{p\bmod m}(p/m)^2|a_{m,r}(p)|^2
\le\frac{\|\phi''\|_\infty^2r^2}{16m^4}
\]

（p 取 centered representatives）。因此

\[
|\beta(v_m)-\Theta_\triangle|
\le \frac{\|\phi''\|_\infty^2}{32m^4}
\sum_{r\in\mathbb Z}r^2\sup_x|W_r''(x)|
\le C_\eta m^{-4}.
\tag{20}
\]

在 sharp Gaussian 下界条件下 δm≥0，故 0≤δm≤Cηm⁻⁴。若存在对所有通量一致的

\[
d_{\mathrm{match}}(Z,\mathscr T_\Lambda)\le C\,\delta^\theta
\]

且 θ>1/4，则 (19)–(20) 给 c/m≤CCη^θm⁻⁴θ，随 m→∞ 矛盾。若某个 δm=0，假定的不等式已经直接矛盾；不必为这个结论另外证明 δm 的严格正性。

因此这个序列排除 θ>1/4，包括通量一致的平方根零点最大匹配率。它没有排除 θ=1/4，也没有证明该指数可达或最优。

## 8. 必须保留的限制

1. 比较的是到**单一全局三角格**的最大匹配距离。零点局部位移的离散梯度仅 O(m⁻²)，所以独立平移或旋转后的固定大小局部 patch 可以比全局匹配好得多；本反例不否定相应局部 √δ 估计。
2. 使用未缩放的 torus 欧氏距离。若人为除以胞长 m，则该例的零点误差成为 O(m⁻²)，此处的四分之一指数障碍也改变。
3. 目标 triangle 必须与 torus 相容。若 RA 不包含 Λm，把 torus representatives 任意加 Λm 后一般不再位于同一 t+RA，(17) 就不能这样写。另一种非周期窗口比较问题需要另行定义。
4. 三点论证本身只证明最大误差下界，不能不经另证改写为平均匹配或某种 Wasserstein 下界。后续 §9 给出了所需的独立平均成本论证。
5. 波函数的 global-Hilbert 距离不趋0与零点距离仍趋0完全一致。本例的真实零点位移是 O(1/m)，只是在能量 m⁻⁴ 的标度上比 √δ 大。
6. 所有 boundary phases 是明确选定的兼容 phases。用磁平移转到其他 phases 可进一步讨论，但反驳“对所有相位、所有通量的一致估计”已经只需这组 phases。

本检查认为 holonomy、相位符号、全 b Taylor、Rouché、任意匹配与指数矛盾均闭合；需要在最终命题中保留 (15)–(16) 的精确度量与 §8 的范围。


## 9. 后续加强：normalized RMS / Wasserstein-2 的单独核查

随后读取了另一分支的 [zero_soft_mode.tex](../paper/parts/zero_soft_mode.tex) 中 RMS 加强证明。它补上了 §8 第4点要求的另证，不能仅由三点最大误差论证替代。以下推导核查通过。

当 m=2ᵏ，所有 compatible unit-density triangular lattices 都是 A。理由是 L*=RA*⊂m⁻¹A*，对 k=c_Az/m∈L*，其 s 值为整数，故 m²|Norm(z)。Eisenstein norm 在模2各向异性，逐次除4强迫 z∈m𝒪，故 L*⊂A*；二者 covolume 同为1，于是相等。这里没有使用 pure-state 分类。

写全部 displacement 为 dλ，D_m=max|dλ|=O(m⁻¹)。目标可写为 z₀+t+A，t 选在 A 的闭 Voronoi cell，因此 |t|=dist(t,A)。每个原零点到整个目标格（包含 torus period lifts）的距离满足

\[
\operatorname{dist}(d_\lambda-t,A)
\ge (|t|-D_m)_+.
\]

取 t=0 及同标签匹配已有 RMS cost≤D_m，因此任何最优 translation 必有 |t|≤2D_m。这只控制 translation，不曾假设任意 optimal RMS matching 的最大误差小。

在这个小 translation 区域，|dλ−t|≤3D_m<ℓA/2。于是每个零点的 unique nearest target 恰是同标签点 z₀+λ+t。它们构成一个双射，所以可同时实现全部点态下界；不存在配额冲突。因此完整的 translation 与 matching 优化，确实化为

\[
d_{2,m}^2
=\min_t\frac1{m^2}\sum_\lambda|d_\lambda-t|^2
=\frac1{m^2}\sum_\lambda|d_\lambda|^2
-\left|\frac1{m^2}\sum_\lambda d_\lambda\right|^2.
\tag{21}
\]

最优均值 translation 满足 |mean dλ|≤D_m，在允许区域内。由 (11)，

\[
d_\lambda=\frac{\eta a_2}{m}\sin(2\pi r/m)+O(m^{-2})
\]

一致于所有 r,s。离散 sine 均值为0、均方为1/2；与 remainder 的交叉项为 O(m⁻³)，remainder 平方及均值平方为 O(m⁻⁴)。因此

\[
\boxed{\quad
d_{2,m}^2=\frac{\eta^2|a_2|^2}{2m^2}+O(m^{-3}).
\quad}
\tag{22}
\]

对于两个各含 N 个等权点的 empirical probability measures，平方运输成本的最优双随机矩阵可以在 permutation 极点实现，所以这里的 normalized RMS matching 正是经三角平移/旋转优化的 torus Wasserstein-2 distance。

(22) 与 δm≤Cm⁻⁴ 因而也排除 uniform d₂≤Cδ^θ，θ>1/4。这是正比例数量零点的平均障碍，不仅是三点异常。它仍然是到一个单一全局三角格的距离；§8 第1、2、3、5、6点的范围限制继续适用。


