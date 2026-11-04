# 两个晶粒经 LLL 投影：全局单晶 RMS 稳定性不存在统一模量

日期：2026-11-04。状态：解析工作证明，待独立复核。只建立全局单晶比较的障碍，不否定局部晶体结构或允许不同晶粒取向的结论。没有使用数值实验。

**结论。** 存在整数磁通量胞 $\Lambda_m$ 及其纯 LLL 态 $u_m$，使

\[
0<\delta_m=\beta_{Q_m}(u_m)-\Theta_\triangle\le C/m\longrightarrow0,
\]

但其零点经验概率测度到任一与该胞兼容的单个旋转、平移单位三角格的归一化 RMS／Wasserstein-2 匹配距离至少为某个固定 $c>0$。因此，全类中不存在任何通量一致的 global one-crystal RMS 模量 $d_2\le\omega(\delta)$、$\omega(t)\to0$。最大匹配距离也同样失败。

亏损的非负性及正性使用现有 certificate 与等号分类。构造、$|\beta-\Theta_\triangle|=O(m^{-1})$、核心零点控制和 RMS 正下界本身不依赖该最小性结论。

## 1. 两个共度但不同向的三角格

令 $A=c\mathbb Z[\omega]$ 为面积一三角格，$\omega=e^{2\pi i/3}$。取

\[
\alpha=3+\omega,\qquad \mathrm N_E(\alpha)=7,\qquad
R_B=\frac{\alpha}{\bar\alpha}=\frac{11+5i\sqrt3}{14},
\qquad \Gamma=\alpha A.
\]

这里 $R_B$ 表示复乘法给出的旋转。$\Gamma$ 面积为 $7$，且

\[
\Gamma\subset A,\qquad
\Gamma=R_B(\bar\alpha A)\subset R_BA.
\]

$R_B$ 不是六次单位根，因为其实部为 $11/14$。选 $A$ 的最短向量 $a_1$，记 $\ell=|a_1|=\sqrt{2/\sqrt3}$，并置

\[
\Delta=\min_{\zeta^6=1}|R_Ba_1-\zeta a_1|=\ell/\sqrt7>0.
\tag{1}
\]

取分别以 $A$、$R_BA$ 为一磁通量周期的态 $u_A,u_B$，将其平均平方模归一化为一。它们的平均四次模均为 $\Theta_\triangle$，模长全平面有界。限制到 $\Gamma$ 后，必要时磁平移 $u_B$ 以匹配 $u_A$ 的两个基向量边界相位。映射 $h\mapsto(\gamma_1\wedge h,\gamma_2\wedge h)$ 可逆，故任何相位差都可实现。这样 $u_A,u_B$ 成为同一个 $\Gamma$-holonomy 的两个固定纯态。磁平移只改变零点平移，不改变方向或周期平均。

## 2. 周期分割及 Gaussian 投影

取偶数 $m\to\infty$，$\Lambda_m=m\Gamma$，磁通量 $N_m=7m^2$，并继承共同的边界相位。选择正向基 $\gamma_1,\gamma_2$，在 $Q_m$ 中按第一格坐标把胞分成两个半胞：$0<s<m/2$ 为 A 区，$m/2<s<m$ 为 B 区。

令 $W_m$ 是这两个区域边界在全平面周期延拓后的平行直线集合。取 $\Lambda_m$-周期 $C^\infty$ cutoff $0\le\chi_m\le1$，在 A 区中离 $W_m$ 至少一个固定宽度处等于一，在 B 区相应处等于零，过渡带的物理宽度固定且不随 $m$ 增长。为记号简洁把此宽度记为一。

定义

\[
v_m=\chi_m u_A+(1-\chi_m)u_B,\qquad u_m=\Pi_{\Lambda_m}v_m.
\tag{2}
\]

$v_m$ 是同一 holonomy 的光滑磁周期 section。原论文的 folded projection/reproduction 结果允许用全平面 Fock 积分表示 $\Pi_{\Lambda_m}$，且

\[
|K(z,w)|=e^{-\pi|z-w|^2/2}.
\]

因 $u_A,u_B$ 均有界，积分绝对收敛，结果是同一胞及相位的纯 LLL 态。若 $M=\max(\|u_A\|_\infty,\|u_B\|_\infty)$，则

\[
\|v_m\|_\infty\le M,\qquad \|u_m\|_\infty\le2M.
\tag{3}
\]

设 $z$ 位于 A 区且 $r=\operatorname{dist}(z,W_m)>1$。在 $B_{r-1}(z)$ 中 $v_m=u_A$，而 $\Pi u_A=u_A$。因此

\[
|u_m(z)-u_A(z)|
\le2M\int_{|w-z|\ge r-1}e^{-\pi|z-w|^2/2}\,dw
=4M e^{-\pi(r-1)^2/2}.
\tag{4}
\]

B 区相同。用 (3) 补齐过渡带，得到对所有 $z$ 的统一估计

\[
|u_m(z)-w_m(z)|\le C e^{-c(\operatorname{dist}(z,W_m)-1)_+^2},
\tag{5}
\]

其中 $w_m$ 是按两个半胞分别等于 $u_A,u_B$ 的不连续比较函数。这里没有使用粗糙的全局 $L^2$ Cauchy 估计；点态 Gaussian 尾是获得 $O(m)$ 积分误差的关键。

## 3. 质量与四次积分：界面仅贡献 $O(m)$

每个半胞由 $m^2/2$ 个 $\Gamma$ 胞组成，故

\[
\int_{Q_m}|w_m|^2=N_m,
\qquad \int_{Q_m}|w_m|^4=N_m\Theta_\triangle.
\]

两个周期界面的总长度为 $O(m)$。沿其法向积分 (5)，并使用统一模长界，得到

\[
\int_{Q_m}\bigl||u_m|^p-|w_m|^p\bigr|=O(m),\qquad p=2,4.
\]

因此

\[
M_2=N_m+O(m),\qquad M_4=N_m\Theta_\triangle+O(m),
\]

\[
\beta_{Q_m}(u_m)=\frac{N_mM_4}{M_2^2}
=\Theta_\triangle+O(m^{-1}).
\tag{6}
\]

特别地 $u_m\ne0$ 对充分大的 $m$ 成立。虽然 (2) 在投影前是分区组合，投影后始终是一个波函数，不是混态或概率混合。

## 4. 每个晶粒核心包含约一半真实零点

固定一个小位移容限 $\eta>0$。一磁通量态的零点简单。通过各自晶格的磁平移把每个零点拉回一个固定零点邻域，局部 holomorphic factor 的简单根导数下界和 Rouché 常数都可以统一选择。

这是必要的 gauge 步骤：不能直接在离原点距离 $O(m)$ 的位置使用未经归一的 $e^{\pi|z|^2/2}$ 因子并声称其常数一致。磁平移保持模长误差及 LLL 方程，因此 (4) 拉回后仍是同一 Gaussian 小量。

选固定 $R_0=R_0(\eta)$ 充分大。每个属于 A 区、离界面至少 $R_0$ 的 $u_A$ 零点，其 $\eta$ 圆盘中恰有一个简单 $u_m$ 零点；B 区相同。取 $\eta<\ell/10$ 后，所有这些圆盘互不相交。用公共 $\Gamma$ 胞计数，删除固定宽界面带只损失 $O_\eta(m)$ 个胞及零点，故两侧各给

\[
N_m/2-O_\eta(m)
\tag{7}
\]

个已认证的真实零点。剩余零点至多 $O_\eta(m)$ 个；它们的位置和重数无需控制。

## 5. 正比例的互不相交最近邻对

将 A 区深核心中的格零点与其 $+a_1$ 邻居配对；将 B 区深核心中的格零点与其 $+R_Ba_1$ 邻居配对。把核心边缘再加宽 $\ell$，只损失 $O_\eta(m)$ 个起点。因此每侧可用边数为 $N_m/2-O_\eta(m)$。

每个方向上的图是路径或周期链，最大度为二。贪心选一条边并删除所有接触它的边，每次至多删除三条。因此对充分大的 $m$，每侧都有至少 $\rho N_m$ 个顶点互不相交的配对，可固定取 $\rho=1/20$。A、B 两侧核心也彼此不相交。

把每个格端点换成 (7) 中对应的真实 $u_m$ 零点后，A 侧每条有向边与 $a_1$ 相差至多 $2\eta$，B 侧与 $R_Ba_1$ 相差至多 $2\eta$。每一端点对应的零点都是简单且互异的。

## 6. RMS 小会强迫不相容的两种最短向量

取任何兼容的单位三角格 $L=RA$，$\Lambda_m\subset L$，任意平移 $t+L$，以及与全部 $N_m$ 个零点（计重数）的任意双射匹配。设其归一化 RMS 为 $D$，即每个零点权重 $1/N_m$。

固定匹配误差阈值 $\varepsilon>0$。误差超过 $\varepsilon$ 的坏零点数至多

\[
N_m D^2/\varepsilon^2.
\]

若 $D<\varepsilon\sqrt\rho$，坏点数小于 $\rho N_m$。因每侧有 $\rho N_m$ 个不相交配对，每侧必有至少一对的两个端点都是好匹配点。

将这两对匹配目标提升到平面。兼容性 $\Lambda_m\subset L$ 保证每次调整 torus lift 后仍在同一个 $t+L$ 中，没有 wrap 问题。得到两个非零 $L$-格向量 $v_A,v_B$，满足

\[
|v_A-a_1|\le2\eta+2\varepsilon,
\qquad |v_B-R_Ba_1|\le2\eta+2\varepsilon.
\tag{8}
\]

取

\[
\eta=\varepsilon=\frac{\min(\ell,\Delta)}{100}.
\]

则误差半径 $r=2\eta+2\varepsilon<\ell/4$，所以这两个向量的长度都位于 $(3\ell/4,5\ell/4)$。单位三角格的非零最短长度是 $\ell$，第二长度是 $\sqrt3\ell$，故 $v_A,v_B$ 都必须是最短向量。因此 $v_B=\zeta v_A$ 对某个 $\zeta^6=1$。于是

\[
\Delta\le|R_Ba_1-\zeta a_1|
\le |R_Ba_1-v_B|+|v_A-a_1|
\le4(\eta+\varepsilon)<\Delta,
\]

矛盾。故对每个候选方向、平移及匹配，

\[
D\ge\varepsilon\sqrt\rho=:c>0.
\tag{9}
\]

对这些候选取 infimum，便得到所需 RMS／Wasserstein-2 下界。没有把“小平均误差”偷换成“所有点都好”；Chebyshev 计数和大量互不相交配对正是补齐该步骤的机制。

## 7. 适用范围与最终核查意见

由 (6) 及 sharp lower bound，$\delta_m\to0$。由 (9)，态不可能是单一三角态；若使用同轮的严格等号分类，进一步有 $\delta_m>0$。因此任何趋零的全局单晶 RMS 模量都失败。这个结论比慢相位序列仅排除 $\theta>1/4$ 更强，但慢相位序列仍说明单一取向、缓慢变形的族内存在速率障碍。

本构造与局部晶体性相容：除去 $O(m)$ 的界面层，两个区域都逐点非常接近某个三角态。它只否定用一个共同取向、共同平移的单晶去拟合整个增长胞，不能用于否定多晶、局部旋转、晶粒分解或窗口依赖取向的定理。

独立审查时应保留四个明确关节：公共 holonomy 后才能相加；投影使用有界磁周期函数的 reproduction；Rouché 用磁平移归一 local gauge；RMS 反证先找大量不相交边，再控制坏点比例。以上已给出实际论证，不依赖启发式“界面可忽略”。

英文补篇部件：`paper/parts/two_grain.tex`。本轮仅创建这两个新文件，没有编辑主稿。
