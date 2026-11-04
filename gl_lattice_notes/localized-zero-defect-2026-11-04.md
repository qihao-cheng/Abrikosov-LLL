# 局域 LLL 扰动：大通量全局最大零点距离没有统一模量

2026-11-04。条件性解析工作证明，尚待独立人工认证。完整可编译证明见 [补篇分节](../paper/parts/localized_defect.tex)。这里的否定对象是与一个全局三角格匹配后的**最大**零点位移，不是坏涡旋比例或平均局部晶体结构。

## 构造与能量

令 A 面积一，u₀ 为三角一通量态，归一化 ∫_A|u₀|²=1，取其简单零点 z₀。在 Λ_m=mA、m=2^k、N=m² 上使用 u₀ 诱导的固定 holonomy。

令 K_m 是该胞的 LLL reproducing kernel，k_m(z)=K_m(z,z₀)。原稿已严格证明其为 Fock Gaussian kernel 的磁周期折叠。由 Gaussian 和有

\[
\|k_m\|_\infty\le C,\qquad \|k_m\|_{L^1(Q_m)}\le2,\qquad
\int_{Q_m}|k_m|^p\le 2C^{p-1}.
\]

这些常数与 m 无关。局部非零周期像的贡献连同有限阶导数都是 O(e^{-cm²})，故 k_m(z₀)=1+O(e^{-cm²})。再生性给

\[
\langle u_0,k_m\rangle=\overline{u_0(z_0)}=0,\qquad
\|k_m\|_2^2=K_m(z_0,z_0)=1+O(e^{-cm^2}).
\]

固定充分小的 ε>0，设 u_m=u₀+εk_m。则

\[
\int|u_m|^2=N+O_\varepsilon(1),\qquad
\int|u_m|^4=N\Theta_\triangle+O_\varepsilon(1),
\]

所以 |β(u_m)−Θ△|≤C_ε/N。在原 sharp certificate 假设 (H) 下，亏损非负，因此这是真正的近极小序列。这个能量估计只用 L¹/L∞ Gaussian 界，不需要先证明四次能量的一阶变分消失。

## 零点不会一致靠近一个三角格

磁平移到每个原三角零点附近后，基态的局部 holomorphic factor 相同到一个相位。统一边界下界与 k_m 的上界给 Rouché：固定小 ε 时每个原零点盘恰有一个零点，

\[
z_{\lambda,m}=z_0+\lambda+d_{\lambda,m},\quad
|d_{\lambda,m}|\le C\varepsilon.
\]

中心处由简单零点隐函数展开，

\[
d_{0,m}=-\frac{\varepsilon}{\partial_z u_0(z_0)}
 +O(\varepsilon^2+\varepsilon e^{-cm^2}),
\]

故固定小 ε 后 |d₀,m|≥cε。取远处 λ_m=(m/2)a₁，其到 kernel 各周期像的距离为 cm 量级，于是 |d_{λ_m,m}|≤Cεe^{-cm²}。

m=2^k 时，任何与 mA 兼容的面积一旋转三角格事实上与 A 同向：其 reciprocal vectors 在 m⁻¹A* 中，整数 Eisenstein norm 条件强迫两坐标都为 m 的倍数；两个 reciprocal 格 covolume 相同，所以相等。故比较族包括全部 A 的平移即可，允许任意平移甚至比固定 holonomy 的三角态族更大。

若到 A+t 的最大匹配误差小于固定的晶格间隔，晶格最短距离强迫匹配是同一个平移下的自然匹配；不能用任意 permutation 隐去局域缺陷。中心和远处两点由三角不等式给

\[
\inf_{t,\ \mathrm{matching}}
\max_\lambda \operatorname{dist}_{\mathbb C/(mA)}
(z_{\lambda,m},z_0+t+A)
\ge c_\varepsilon>0.
\]

与 δ_m≤C_ε/N→0 合并，排除了任何对 N 一致的 global maximum-zero 模量 ω(δ)→0。这比只排除 √δ 率更强，但它允许缺陷数占比趋零，所以没有否定典型涡旋或平均局部结构稳定性。

## 与慢变相位例的区别

指数相位例让整个大胞的位移缓慢变化，用于检验去掉共同平移后**平均**零点距离的最佳幂率；本例的扰动只局域在 O(1) 面积内，用于否定全局最大距离的任意模量。两者的观测量和意义应分开。

本构造不需要新增上游 atomic 插值假设；只在把 Θ 认作下界时使用原 (H)。Gaussian kernel、零点数与简单性均来自原稿的自足证明。实际浮点零点计算不是此证明输入。
