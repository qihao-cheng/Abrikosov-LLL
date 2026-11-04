# 局域零点缺陷构造：独立审查

2026-11-04。只读核查 [localized_defect.tex](../paper/parts/localized_defect.tex)、[工作笔记](localized-zero-defect-2026-11-04.md)，并回查 [baseline](../paper/abrikosov_gaussian_certificate.tex) 的磁平移、内积、折叠核、维数与零点计数。未改上述文件，未做新数值计算。

**审查结论：在 baseline 的自足引理与 (H) 下，未发现阻断命题的实质性缺口。** 构造足以否定文中定义的、对所有兼容面积一三角格及其任意平移优化后的 global maximum-zero 距离的任意通量统一模量。它不能否定 RMS 或坏涡旋比例的稳定性。以下给出独立逐项核对及两个可改善表述之处。

## 1. 折叠投影核、相位和归一化

baseline 使用

\[
 K(z,w)=e^{-\pi(|z|^2+|w|^2)/2+\pi z\bar w},\qquad
 u(w+\lambda)=s_\lambda(w)u(w).
\]

将平面积分按胞分解，确实得到 $K_Q(z,w)=\sum_\lambda K(z,w+\lambda)s_\lambda(w)$；这里不应把 $s_\lambda$ 换为其共轭。协变性与重编号使 $K_Q(z,w)=\overline{K_Q(w,z)}$，该列 $k_m(z)=K_m(z,z_0)$ 是同一 holonomy 的 LLL 截面，不是被误当成平面 $L^2$ 函数的周期延拓。

由 $|s_\lambda|=1$ 有逐点 majorant

\[
 |k_m(z)|\le \sum_{\lambda\in mA}e^{-\pi|z-z_0-\lambda|^2/2}.
\]

$mA$ 的最小间距有统一正下界，故该 Gaussian 和的上确界对 $m\ge1$ 一致有界。逐项积分并铺满平面给 $\int_{Q_m}|k_m|\le2$，不依赖 $Q_m$ 或 $z_0$ 位于胞内哪个代表位置。于是 $\int|k_m|^p\le2C^{p-1}$ 成立。

**小的共轭约定修正：** baseline 规定 $\langle u,v\rangle=\int\bar u v$，所以严格地说

\[
 \langle k_m,u_0\rangle=u_0(z_0),\qquad
 \langle u_0,k_m\rangle=\overline{u_0(z_0)}.
\]

工作笔记将后者写成 $u_0(z_0)$；两者在本处都为零，故范数公式及结论完全不受影响。TeX 只写等于零，没有此问题。投影的再生性另给 $\|k_m\|_2^2=K_m(z_0,z_0)$。

$\lambda=0$ 项在 $z=z_0$ 恰为 1；固定中心盘中其他项及其任意固定阶局部导数为 $O(e^{-cm^2})$，因为多项式的 $|\lambda|$ 因子可吸收进 Gaussian 指数。因此 $K_m(z_0,z_0)=1+O(e^{-cm^2})$ 的归一化正确。这是 $m\to\infty$ 的结论；不意味着一通量基态零点处的对角核等于 1。

## 2. 能量估计没有遗漏胞面积因子

记 $a_m=\|k_m\|_2^2=O(1)$，$b_m=\int|u_0+\epsilon k_m|^4-N\Theta_\triangle$。正交性给

\[
 S_m=\int|u_m|^2=N+\epsilon^2a_m.
\]

四次幂差的绝对值由 $4M^3\epsilon|k_m|+6M^2\epsilon^2|k_m|^2+4M\epsilon^3|k_m|^3+\epsilon^4|k_m|^4$ 控制，其中 $M=\|u_0\|_\infty$。故 $|b_m|\le B_\epsilon$ 与 $m$ 无关。按原定义

\[
 \beta(u_m)-\Theta_\triangle
 =\frac{Nb_m-\Theta_\triangle(2N\epsilon^2a_m+\epsilon^4a_m^2)}
 {(N+\epsilon^2a_m)^2}=O_\epsilon(N^{-1}).
\]

这一步只用胞 $L^p$ 范数，不需要 Euler 方程或一阶变分消失。假设 (H) 只用于将绝对误差界升级为非负亏损。归一化 $u_m$ 到胞平均质量一也不改变 $\beta$ 或零点。

## 3. 统一局部规范使 Rouché 与导数界闭合

建议在正文显式加入以下规范，以消除普通导数随大坐标增长的歧义。对任一中心 $\zeta$ 和 LLL 截面 $v$，令

\[
 G_{v,\zeta}(w)
 =e^{\pi|w|^2/2}e^{-i\pi\operatorname{Im}(w\bar\zeta)}v(\zeta+w).
\]

这是 $T_{-\zeta}v$ 的全纯因子。对 $|w|\le r$，有 $|G_{v,\zeta}(w)|\le e^{\pi r^2/2}\sup_{B(\zeta,r)}|v|$，常数不含 $|\zeta|$。在稍大固定盘上用 Cauchy 即得到所有所需统一局部导数界。

由于 $T_\lambda u_0$ 只是标量相位倍数，$G_{u_0,z_0+\lambda}$ 与 $G_{u_0,z_0}$ 仅差标量相位。简单零点允许固定 $r_0$ 与 $c>0$，使每个盘上 $|G_{u_0,z_0+\lambda}(w)|\ge c|w|$。核的一致 $L^\infty$ 界遂给固定小 $\epsilon$ 时每盘恰好一个零点；$N$ 个盘互不相交，torus 零点计数保证没有遗漏。零点方程还直接给 $|d_{\lambda,m}|\le C\epsilon$。因此这一步所需的一致性不依赖普通坐标导数的全局界。

在中心 $\zeta=z_0$，因为 $u_0(z_0)=0$，有 $G'_{u_0,z_0}(0)=\partial_z u_0(z_0)=D\ne0$，且 $G_{k_m,z_0}(0)=1+O(e^{-cm^2})$。Taylor 方程与 $d=O(\epsilon)$ 给

\[
 d_{0,m}=-\epsilon/D+O(\epsilon^2+\epsilon e^{-cm^2}).
\]

故文中的中心位移符号、系数和 Gaussian 因子的相消都正确。固定足够小的 $\epsilon$ 后再令 $m$ 增大，可得 $|d_{0,m}|\ge c_1\epsilon$。

远处 $\lambda_m=(m/2)a_1$ 满足 $\operatorname{dist}(\lambda_m,mA)=c_A m$，其中 $c_A=\operatorname{dist}(a_1/2,A)>0$；原始 $a_1$ 为固定 primitive 向量，故该常数为正。核在该固定盘上的 majorant 为 $Ce^{-cm^2}$，同一规范和零点方程给 $|d_{\lambda_m,m}|\le C\epsilon e^{-cm^2}$。不存在因远处坐标增大而损失这个指数界的问题。

## 4. orientation 与 permutation 的边界

设面积一三角格 $L$ 与 $mA$ 兼容，即 $mA\subset L$，则 $L^*\subset m^{-1}A^*$。任意 $v=a^*(j)/m\in L^*$ 的标准三角平方半径参数为整数，故 $m^2\mid Q(j)$，其中 $Q(j)=j_1^2-j_1j_2+j_2^2$。当 $m=2^k$，$Q$ 在 $\mathbb F_2$ 上各非零向量都取 1；因此 $j$ 为偶向量，再利用 $Q(2j)=4Q(j)$ 递推 $k$ 次，得 $m\mid j_1,j_2$。所以 $L^*\subset A^*$；相等 covolume 强迫相等。该论证不需要等号态分类假设 (IZ)，也不遗漏三角格反射：其反射同样属于旋转后三角格的几何类型。

匹配部分可以逐对选择 torus 最近距离的 lift。若误差 $E<\ell/20$ 且所有 $|d_{\lambda,m}|<\ell/20$，任一对给出 $\operatorname{dist}(t,A)\le E+C\epsilon$。将 $t$ 模 $A$ 化为长度不超过该值的代表，不改变比较点集。每对的两个格指标之差（包括所选 torus 周期 lift）仍是 $\nu\in A$，且

\[
 |\nu|\le E+|t|+|d_{\lambda,m}|\le2E+2C\epsilon<\ell.
\]

因此每对都只能取 $\nu=0$，不是仅能给个别点重新编号。这排除了利用 permutation 或跨边界 lift 隐藏缺陷。随后 $2E\ge|d_{0,m}-d_{\lambda_m,m}|\ge c_1\epsilon/2$；若 $E\ge\ell/20$，固定正下界更直接。对任意平移、任意匹配都成立，因而取下确界合法。

## 5. 结论的准确范围

局域缺陷确实比长波 soft mode 更强地排除 **maximum** 距离的所有统一模量：固定 $\epsilon$，亏损趋零而该距离下限不趋零。这里无需证明每个亏损严格大于零；标准模量满足 $\omega(0)=0$，零亏损时也必须给零距离。

比较族必须保持正文中“与胞兼容的面积一三角格”的定义；本证明没有单独处理将任意不兼容旋转格裁切后再修改边界点数的不同比较问题。对当前定义，无缺口。

该例允许仅有局域、占比趋零的显著缺陷，因此不推翻平均零点距离或典型窗口稳定性。将它与 soft mode 的 RMS 幂率障碍 $\vartheta>1/4$ 分开是正确的。建议仅修正文献笔记中的内积共轭，并补显式局部规范；均不改变命题或构造。
