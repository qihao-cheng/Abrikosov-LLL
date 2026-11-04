# LLL 从磁周期方胞到有限圆盘的边界误差

本页给 [LLL 主笔记 §4](lll-test.md) 的圆盘极限另一条证明，并保留有限半径的误差阶。采用主笔记 §2–3 的条件结论：假设手稿 ② 的主定理及其 sharp Gaussian 辅助函数引理成立，则在密度一坐标、面积为正整数的任一磁周期正方胞上，每个非零 LLL 态的 Abrikosov 比值至少为 $b=\Theta_\triangle$。这里只使用这条周期下界。下面的局部化和误差估计是项目推导，经 GPT 核对，尚待独立非 GPT 复核与作者本人复述。[主笔记式 (3)](lll-test.md) · [手稿 ②，引理 6.2](https://github.com/openai/math/tree/main/preprints/Universal-optimality-of-the-triangular-lattice-September-23-2026)

## 1. 有限半径的命题

取磁场 $B=2\pi$，平面坐标 $z=x+iy$，积分用普通面积 $dx\,dy$。LLL 态 $u=e^{-\pi|z|^2/2}F$ 满足 $\mathcal D u=0$，其中 $\mathcal D=\partial_{\bar z}+\pi z/2$。令 $B_R=B(0,R)$，$A_R=\pi R^2$，$\langle f\rangle_D=|D|^{-1}\int_D f$。记
$$
d(u)=(|u|^2-1)^2,\qquad
\beta_D(u)=\frac{\langle |u|^4\rangle_D}{\langle |u|^2\rangle_D^2},
\qquad d_\triangle=1-\frac1b .
$$
对每个 $R$ 分别取下确界
$$
d_R^*=\inf_F \langle d(u)\rangle_{B_R},
\qquad b_R^*=\inf_{F\ne0}\beta_{B_R}(u).
$$
$F$ 可取所有整函数，也可只取多项式。存在与 $F,R$ 无关的 $C,R_0$，使得
$$
d_\triangle-C R^{-1/3}\ \le d_R^*\le d_\triangle,\qquad
\frac1{b^{-1}+C R^{-1/3}}\ \le b_R^*\le b \qquad(R\ge R_0).
\tag{1}
$$
以下证明中的 $R$ 用单通量面积一的长度单位。换固定磁场单位只改变 $R$ 的常数倍。指数是这次局部化给出的上界，未检验它是否最优。

振幅优化是局部的精确恒等式。若 $u\ne0$，令 $M_j=\langle |u|^j\rangle_D$，则
$$
\min_{t\ge0}\langle d(tu)\rangle_D
=\min_{s\ge0}(s^2M_4-2sM_2+1)
=1-\frac1{\beta_D(u)},\qquad s=t^2=M_2/M_4 .
\tag{2}
$$
因此 $d_R^*=1-1/b_R^*$。零态的 discrepancy 为 $1$。同样，由周期下界，对每个周期 LLL 态 $p$（包括零态），$\int_Q d(p)\ge d_\triangle |Q|$。Hedenmalm 定义的指数 $2$ discrepancy 正是这里的密度，只需常数长度缩放。其原文面积为归一化面积 $dx\,dy/\pi$，故 $R^{-2}\int_{B_R}dA$ 等于这里的圆盘平均。[Hedenmalm，定义 7.1.1、式 (7.1.2)、猜想 7.1.2](https://arxiv.org/pdf/1602.03358#page=22)

## 2. 对所有磁通量一致的投影估计

取边长 $L$ 的方胞 $Q$，$L^2=N\in\mathbb N$。磁平移为
$$
(T_a v)(z)=e^{i\pi\operatorname{Im}(z\bar a)}v(z-a).
$$
在两条胞周期上指定相容的磁边界相位。整数磁通使两生成元的磁平移可交换。胞边附近为零的光滑函数可按这两个条件延拓为全平面的光滑截面 $v$。$\mathcal D$ 与磁平移交换，所以 $|v|,|\mathcal Dv|$ 都是普通周期函数且有界。

在普通平面面积下，Fock 核和所用投影为
$$
K(z,\zeta)=\exp\!\left[-\frac{\pi}{2}(|z|^2+|\zeta|^2)+\pi z\bar\zeta\right],
\qquad (\Pi v)(z)=\int_{\mathbb C} K(z,\zeta)v(\zeta)\,d\zeta .
$$
这里及下式的 $d\zeta$ 表示二维面积。$|K|=e^{-\pi|z-\zeta|^2/2}$。$\mathcal D_zK=0$，而同时平移 $z,\zeta$ 时，$K$ 乘以相应两个规范相位之商。换积分变量即有 $\Pi T_a=T_a\Pi$，故 $\Pi v$ 属于同一磁周期 LLL。[Fock 核与磁周期约定](lll-test.md)

对这样的 $v$，有
$$
v(z)-(\Pi v)(z)=
\frac1\pi\int_{\mathbb C}
\frac{K(z,\zeta)}{z-\zeta}\,(\mathcal Dv)(\zeta)\,d\zeta .
\tag{3}
$$
为核对归一化，用 $\partial_{\bar\zeta}(1/(z-\zeta))=-\pi\delta_z$ 与
$\partial_{\bar\zeta}K=(\pi z-\pi\zeta/2)K$，对 (3) 右边的 $\partial_{\bar\zeta}v$ 分部积分。点质量给 $v(z)$，其余项为 $(-\pi z+\pi\zeta)K/[\pi(z-\zeta)]=-K$。Gaussian 控制无穷远边界，局部奇性 $1/|z-\zeta|$ 可积，以上计算可等价地用分布导数。特别地，$\Pi$ 保持 LLL 态。

由 (3)，$|v-\Pi v|\le H*|\mathcal Dv|$，其中
$$
H(z)=\frac{e^{-\pi|z|^2/2}}{\pi|z|},\qquad
\|H\|_{L^1(\mathbb C)}=\sqrt2.
$$
将 $H$ 按 $L\mathbb Z^2$ 求和，得 $\int_Q H_{\rm per}=\sqrt2$。用胞上普通面积作卷积，Young 不等式给
$$
\|v-\Pi v\|_{L^4(Q)}
\le\sqrt2\,\|\mathcal Dv\|_{L^4(Q)} .
\tag{4}
$$
常数不依赖胞的位置、边界相位或 $N$。计算只在截断后的截面上作投影，原来的圆盘态可以随 $R$ 改变并在圆盘外任意增长。

## 3. 圆盘裁剪

先假设 $\int_{B_R}d(u)\le A_R$。否则 (1) 的 discrepancy 下界对这个态已成立。逐点 $|u|^4\le2d(u)+2$，故 $\int_{B_R}|u|^4\le4A_R$。

用固定网格铺边长 $L$ 的方胞，保留所有闭包在 $B_R$ 内的胞，它们的并记为 $U$（忽略边界零面积）。未覆盖部分在宽度至多 $\sqrt2 L$ 的圆环内，所以 $|B_R\setminus U|\le C R L$，取 $L<R/4$。选 $1\le w<L/4$，在每个保留胞内取实光滑函数 $0\le\chi_Q\le1$，距边界至少 $w$ 时等于 $1$，距边界小于 $w/4$ 时等于 $0$，并有 $|\nabla\chi_Q|\le C/w$。令 $v_Q=\chi_Qu$，按 §2 延拓，取 $p_Q=\Pi v_Q$。用 $v,p$ 表示这些函数在不相交胞上分别作出的限制。由于 $\mathcal Du=0$，在 $Q$ 有 $\mathcal Dv_Q=(\partial_{\bar z}\chi_Q)u$。把 (4) 的四次方求和得
$$
\|p-v\|_{L^4(U)}\le (C/w)\|u\|_{L^4(U)} ,
\qquad \|v\|_{L^4(U)}+\|p\|_{L^4(U)}\le C A_R^{1/4}.
\tag{5}
$$
对四次项用 $\bigl||p|^4-|v|^4\bigr|\le 4(|p|+|v|)^3|p-v|$，对二次项用 $\bigl||p|^2-|v|^2\bigr|\le(|p|+|v|)|p-v|$。后一个 $L^1$ 界用 Hölder 时产生 $|U|^{1/2}$。结合 (5)，
$$
\left|\int_U d(p)-\int_U d(v)\right|\le C A_R/w .
\tag{6}
$$

接缝上的 $L^4$ 质量可以集中。用 $s=\chi_Q^2\in[0,1]$、$t=|u|^2\ge0$ 直接计算
$$
d(\chi_Q u)-d(u)=(1-s)(2t-(1+s)t^2)
\le\frac{1-s}{1+s}\le1.
$$
两者仅在宽度 $w$ 的边层不同。因此所有胞合计 $\int_U d(v)\le \int_{B_R}d(u)+C A_R w/L$。这里也用到外圆环上 $d(u)\ge0$。现在对每个 $p_Q$ 应用周期下界，再用 (6)，得到
$$
d_\triangle(A_R-C R L)
\le \sum_Q\int_Q d(p_Q)
\le \int_{B_R} d(u)+C A_R (w/L+1/w).
\tag{7}
$$
除以 $A_R$ 后，三项误差为 $O(L/R+w/L+1/w)$。取 $N=\lceil R^{4/3}\rceil$，$L=\sqrt N$，$w=R^{1/3}$。当 $R$ 充分大，三个尺度条件都满足，三项均为 $O(R^{-1/3})$。这对每个圆盘和每个整态成立，不必挑选半径或平移网格。由 (2) 的单调性，$1/b_R^*=1-d_R^*\le 1/b+C R^{-1/3}$，即得 (1) 的商下界。尤其 $b_R^*\ge b-C b^2R^{-1/3}$。

## 4. 上界与适用范围

取单位密度三角格的磁周期态 $u_\triangle$，在其原胞上按 (2) 优化振幅，使周期函数 $d(u_\triangle)$ 的胞平均为 $d_\triangle$。对 $a$ 均匀分布于一个原胞、用 $T_a u_\triangle$ 作圆盘试函数。由周期性与 Fubini，$\langle d(T_a u_\triangle)\rangle_{B_R}$ 关于 $a$ 的平均恰等于 $d_\triangle$。故每个 $R>0$ 至少有一个平移给出 (1) 的上界。该平移可随 $R$ 变。若固定平移，整个原胞贡献精确的胞平均，边界原胞的总面积 $O(R)$，两个矩的圆盘平均与胞平均相差 $O(1/R)$。若仅允许多项式，则在每个固定闭盘上用 Taylor 多项式一致逼近该磁平移的整因子，再取下确界。故同一有限盘上界也适用于逐盘多项式问题。[单通量三角态与 theta 值](prior-art-lll.md)

由 (1)，逐盘取最优的 $b_R^*$ 趋于 $b$，每个固定非零整态也有 $\liminf_R\beta_{B_R}\ge b$，三角态取到此渐近值。这里没有对任意固定态给出上界，也没有从最小值识别其所有零点。有限半径界不使用 ④ 或 GL 体能展开。其他 discrepancy 指数的磁周期输入与裁剪估计需另行检查。

**2026-11-04 量词补注。** 同一有限圆盘上，整函数与多项式的下确界相等，不表示可先固定一个多项式再令半径变大。对每个固定非零多项式，$\beta_{B_R}$ 实际按 $R^2$ 发散。完整证明与直接正方环面体能上界已写入 [论文初稿](../paper/abrikosov_gaussian_certificate.tex)；逐步审查见 [圆盘审查报告](audit-disk-2026-11-04.md)。
