# 慢相位软模：统一平均零点平方根率的反例

日期：2026-11-04。状态：解析工作证明，待独立复核；能量最小性仍以项目的 sharp certificate 为条件。本文完成 `experiments/stability/phase-counterexample.md` 未讨论的零点部分，不把浮点图像或 Hessian 数值当作证据。

**后续范围更新。** [两晶粒构造](two-grain-obstruction-2026-11-04.md) 已在完整竞争类中排除到单一全局三角格的任何通量一致 RMS 趋零模量。本篇保留更细的单取向软模机制与 1/4 指数障碍，不再把更弱的全局模量列为一般开放目标。允许局部窗口各自选择取向和平移的结论仍待研究。

**结论。** 固定 $\eta>0$，取 $m=2^k\to\infty$。存在 $mA$ 上的纯 LLL 态 $u_m$，其能量亏损满足 $0<\delta_m\le C_\eta m^{-4}$，但其零点集到任一与该胞兼容的单个旋转、平移三角格的最佳归一化 RMS 匹配距离 $d_{2,m}$ 及最大匹配距离 $d_m$ 满足

\[
d_m\ge d_{2,m},\qquad
d_{2,m}^2=\frac{\eta^2\ell^2}{2m^2}+O_\eta(m^{-3}).
\]

这里比较允许所有兼容方向、所有平移及任意零点匹配，甚至不要求比较平移保持给定 holonomy。RMS 使用每个零点权重 $1/N$，等价于两个零点经验概率测度的 Wasserstein-2 距离。因此即使把最大误差改成平均二次误差，也不存在通量一致的 $d_{2,m}\le C\delta_m^\theta$，只要 $\theta>1/4$；特别地统一平方根率失败。本文不证明 $1/4$ 率可达，也不排除在每个固定局部窗口中各自选择平移后的较强估计。

## 1. 磁平移、holonomy 与精确 Bloch 识别

设 $A=\mathbb Za_1+\mathbb Za_2$ 为正向、面积一三角格，选 $a_2=e^{i\pi/3}a_1$，$|a_1|=|a_2|=\ell=\sqrt{2/\sqrt3}$。选择一磁通量态 $u_0$，满足

\[
T_{a_1}u_0=T_{a_2}u_0=u_0,
\qquad \int_{Q_A}|u_0|^2=1.
\]

这些基向量相位是兼容的。其全零点集为 $z_0+A$，零点简单。$|u_0|$ 周期，故全平面有界。没有将这种磁周期态错误地视为平面 $L^2$ 函数。

令 $\Lambda_m=mA$、$N=m^2$，并继承 $u_0$ 的边界相位。置

\[
h_m=-a_2/m,\qquad U=T_{h_m},\qquad V=T_{a_1/m}.
\]

它们保持该固定相位 LLL 空间，满足 $UV=e^{2\pi i/N}VU$、$U^N=V^N=I$。在 clock-and-shift 基中可取 $Ue_j=e^{2\pi ij/N}e_j$、$Ve_j=e_{j+1}$。因为 $U^m u_0=V^m u_0=u_0$，归一化态 $u_0/m$ 的系数恰可取为标准 comb：$c_{mt}=m^{-1/2}$，其余为零。

因此 $(U^b u_0)/m$ 正是相位反例的 Bloch 向量 $b_{0,b}$，而不是仅在极限意义下相近的向量。在这个坐标中 $V^sU^p$ 的物理磁位移是 $(sa_1-pa_2)/m$，与实验的 Weyl 标签差一个共同负号及无关相位；二次型 $Q(p,s)=p^2-ps+s^2$ 和 overlap 模方均不变。

## 2. 无限 Fourier 系数与 DFT aliases 精确相容

取

\[
\varphi(\theta)=\eta\cos(2\pi\theta),\qquad
f(\theta)=e^{i\varphi(\theta)}
=\sum_{b\in\mathbb Z}a_b e^{2\pi ib\theta}.
\]

固定 $\eta$ 时 $f$ 光滑，反复分部积分给
$\sum_b(1+b^2)|a_b|<\infty$。定义

\[
u_m=\sum_{b\in\mathbb Z}a_b T_{b h_m}u_0.
\tag{1}
\]

该级数在全平面一致收敛，因为每项磁平移的模长都不超过 $\|u_0\|_\infty$；局部 holomorphic factors 亦正常收敛，故所得函数仍为 LLL 态。

关键等式是 $T_{m h_m}u_0=T_{-a_2}u_0=u_0$，同向磁平移没有 cocycle。因此

\[
u_m=\sum_{b=0}^{m-1}\widetilde a_{b,m}T_{b h_m}u_0,
\quad
\widetilde a_{b,m}=\sum_{j\in\mathbb Z}a_{b+jm}
=\frac1m\sum_{t=0}^{m-1}f(t/m)e^{-2\pi ibt/m}.
\tag{2}
\]

这保留了全部 DFT aliases，没有将它们舍去。于是 $u_m/m$ 的 clock 基系数正是

\[
c_{mt}=m^{-1/2}e^{i\varphi(t/m)},\qquad c_j=0\ (m\nmid j).
\]

有限 Parseval 给 $\sum_{b\bmod m}|\widetilde a_{b,m}|^2=1$。这些 Bloch 态彼此正交且在 $Q_m$ 上范数为 $m$，故

\[
\int_{Q_m}|u_m|^2=m^2,\qquad \langle|u_m|^2\rangle_{Q_m}=1.
\]

已有相位反例的精确能量计算因此原样适用，给

\[
|\beta_{Q_m}(u_m)-\Theta_\triangle|
\le C\|\varphi''\|_\infty^2 m^{-4}
\le C_\eta m^{-4}.
\tag{3}
\]

这个绝对值估计不依赖 Gaussian certificate；亏损非负性依赖它。

## 3. 各零点附近的宏观相位参数及其符号

令 $\lambda=ra_1+sa_2\in A$。磁交换及边界公式给

\[
(T_{b h_m}u_0)(z+\lambda)
=\tau_\lambda^{-1}e^{i\pi\operatorname{Im}(z\bar\lambda)}
 e^{-2\pi ib\lambda\wedge h_m}(T_{b h_m}u_0)(z).
\]

因 $\lambda\wedge h_m=-r/m$，在零点 $z_\lambda=z_0+\lambda$ 附近，除去一个共同非零 gauge factor 后，$u_m$ 等于

\[
v_{m,\theta}(z)=\sum_b a_b e^{2\pi ib\theta}T_{b h_m}u_0(z),
\qquad \theta=r/m.
\tag{4}
\]

所以相位随 $r/m$ 变化，对另一格坐标 $s$ 不变。这里正号 $e^{+2\pi ib r/m}$ 来自选择 $h_m=-a_2/m$，没有遗漏磁交换相位。

## 4. 对全部 Fourier 模的一致局部值估计

在固定简单零点处写 $D=\partial_z u_0(z_0)\ne0$。LLL 方程和 $u_0(z_0)=0$ 给 $\partial_{\bar z}u_0(z_0)=0$。

存在固定小 $r_0>0$ 与常数 $C$，使对 $|w|\le r_0$、所有整数 $b$ 及所有充分大的 $m$，

\[
\left|(T_{b h_m}u_0)(z_0+w)-D(w-bh_m)\right|
\le C\bigl(|w|^2+b^2|h_m|^2\bigr).
\tag{5}
\]

**小位移部分。** 若 $|bh_m|\le r_1$（$r_1$ 固定），只在一个固定紧集上对 $u_0(z_0+w-bh_m)$ 作二阶 Taylor。磁相位 $e^{i\pi\operatorname{Im}((z_0+w)\overline{bh_m})}$ 与一相差 $O(|bh_m|)$，它乘以一阶零点项的误差亦为 $O(|w|^2+|bh_m|^2)$。

**大位移部分。** 若 $|bh_m|>r_1$，不用任何关于平移参数的二阶导估计。直接使用全平面 $|T_{b h_m}u_0|\le\|u_0\|_\infty$，而 $1+|bh_m|\le C_{r_1}|bh_m|^2$，即得 (5)。因此本论证没有声称普通二阶平移导数在所有 $b$ 上一致有界。

乘上固定局部 Gaussian 去除因子，得到 holomorphic functions

\[
G_{b,m}(w)=e^{\pi|z_0+w|^2/2}(T_{b h_m}u_0)(z_0+w)
=D_0(w-bh_m)+O(|w|^2+b^2|h_m|^2),
\]

其中 $D_0=e^{\pi|z_0|^2/2}D\ne0$。相乘增加的交叉项仍由同一二次量控制。利用 $\sum_b(1+b^2)|a_b|<\infty$ 在 (4) 求和，得一致于 $\theta$ 的展开

\[
G_{m,\theta}(w)
=D_0\left[f(\theta)w-h_m\frac{f'(\theta)}{2\pi i}\right]
 +O(|w|^2+|h_m|^2)
\]

\[
=D_0 f(\theta)
\left[w-\frac{h_m\varphi'(\theta)}{2\pi}\right]
 +O(|w|^2+|h_m|^2).
\tag{6}
\]

因为 $|f(\theta)|=1$，在预测中心 $w_*(\theta)=h_m\varphi'(\theta)/(2\pi)$ 周围取半径 $K|h_m|^2$，选择固定充分大的 $K$ 后，Rouché 定理给圆内恰有一个简单零点，且

\[
z_{r,s}^{(m)}=z_0+ra_1+sa_2
 +\frac{h_m\varphi'(r/m)}{2\pi}+O(m^{-2}).
\tag{7}
\]

余项对 $0\le r,s<m$ 一致。各圆盘对大 $m$ 互不相交，已有 $m^2=N$ 个零点；LLL 零点计数说明它们穷尽全胞，没有被遗漏的其它零点。

对于余弦相位，(7) 是

\[
z_{r,s}^{(m)}=z_0+ra_1+sa_2
 +\frac{\eta a_2}{m}\sin(2\pi r/m)+O(m^{-2}).
\tag{8}
\]

## 5. 所有方向和任意匹配下的下界

定义 $d_m$ 为如下 infimum：取任意面积一三角格 $L=RA$，要求 $\Lambda_m\subset L$，再取任意平移 $t+L$；将 $u_m$ 的 $N$ 个环面零点与 $(t+L)/\Lambda_m$ 的 $N$ 个点任意双射匹配，取最大环面距离，最后对所有选择取 infimum。这个比较族包含所有同相位三角态的零点，并额外允许其它平移。

设一个这样的匹配误差为 $e$。每个匹配点可提升为整个平面格 $t+L$ 中一个点，距 (8) 所选的零点提升不超过 $e$。这是因为 $\Lambda_m\subset L$；环面 wrap 不会破坏“所有提升属于同一个格”的性质。

若 $e\ge\ell/8$，所需 $c_\eta/m$ 下界对充分大的 $m$ 自动成立。否则看 $s=0$ 的一行 $r=0,\ldots,m/2$，记其提升后的匹配点为 $y_r\in t+L$。由 (8)，

\[
z_{r+1,0}^{(m)}-z_{r,0}^{(m)}=a_1+O(m^{-2}),
\]

所以每个 $y_{r+1}-y_r\in L$ 都在 $a_1$ 的 $2e+O(m^{-2})$ 邻域内。三角格 $L$ 的两个不同格向量距离至少为 $\ell$。当 $e<\ell/8$ 且 $m$ 充分大，此邻域内最多只有一个格向量。因此所有这些增量相同，$y_r$ 沿这一行是严格的等差数列。

令 $q=m/4$（$m=2^k,k\ge2$）。于是 $y_0-2y_q+y_{2q}=0$。另一方面，(8) 给

\[
z_{0,0}^{(m)}-2z_{q,0}^{(m)}+z_{2q,0}^{(m)}
=-\frac{2\eta a_2}{m}+O(m^{-2}).
\]

三点匹配误差的三角不等式因此给

\[
4e\ge\frac{2\eta\ell}{m}-C_\eta m^{-2},
\qquad
d_m\ge\frac{\eta\ell}{4m}
\quad\text{对充分大的 }m.
\tag{9}
\]

这个论证没有固定方向、没有假定最近邻式的原始匹配，也没有把匹配预设为同标签对应。方向任意性由格向量的最小间隔处理。对二的幂，既有算术分类也说明兼容方向本来唯一，但本段不需要调用该结论。

## 6. 归一化 RMS / Wasserstein-2 的加强

定义 $d_{2,m}$ 与 $d_m$ 使用相同的比较格及匹配，但对误差取

\[
\left(\frac1{m^2}\sum_{\lambda\bmod mA}
\operatorname{dist}_{\mathbb C/(mA)}(z_\lambda,y_\lambda)^2\right)^{1/2}.
\]

等权离散运输的最优线性规划可在一个排列上取极小值，因此这也是对应零点经验概率测度之间的 $W_2$ 距离。

首先，$m=2^k$ 时全部兼容方向实际上相同。若 $L=RA$ 且 $mA\subset L$，则 $L^*\subset m^{-1}A^*$。写 $k\in L^*$ 为 $k=c_Az/m$，其中 $A^*=c_A\mathcal O$。因为 $L^*$ 为旋转单位三角格，$\mathcal N(z)/m^2$ 是整数。Eisenstein norm 模 $2$ 各向异性，反复使用“偶 norm 强迫两个坐标皆偶”得到 $z\in m\mathcal O$。所以 $L^*\subset A^*$；双方面积都为一，故 $L^*=A^*$，$L=A$。

写真实零点为 $z_0+\lambda+d_\lambda$。由 (8)，$D_m:=\max|d_\lambda|=O_\eta(m^{-1})$。比较格可写成 $z_0+t+A$，取 $t$ 为 $A$ 的闭 Voronoi 胞中的代表。每个零点到比较格中任意点的距离至少为

\[
\operatorname{dist}(d_\lambda-t,A)
\ge\operatorname{dist}(t,A)-|d_\lambda|
\ge |t|-D_m.
\]

取正部后此下界也适用于 RMS。原格 $t=0$ 已给 RMS 至多 $D_m$，所以最优平移必满足 $|t|\le2D_m$。这一步不要求原始匹配的最大误差很小。

当 $m$ 足够大时，对每个这样的 $t$ 都有 $|d_\lambda-t|\le3D_m<\ell/2$。因此每个零点唯一最近的比较点就是同标签 $z_0+\lambda+t$。这些最近点构成一个双射，故它们同时实现所有逐点下界，任何其它匹配都不能降低总二次代价。最优问题严格化为

\[
d_{2,m}^2
=\min_t\frac1{m^2}\sum_\lambda|d_\lambda-t|^2
=\frac1{m^2}\sum_\lambda|d_\lambda|^2
-\left|\frac1{m^2}\sum_\lambda d_\lambda\right|^2.
\]

均值平移位于上述小邻域内，故没有隐藏的平移约束。$\sin(2\pi r/m)$ 在离散周期上的均值为零、均方为 $1/2$，而 (8) 的余项为一致 $O(m^{-2})$。于是

\[
\boxed{\quad
d_{2,m}^2=\frac{\eta^2\ell^2}{2m^2}+O_\eta(m^{-3}).
\quad}
\tag{10}
\]

这说明软模障碍不仅来自少数坏零点；它影响增长胞中一个正比例的零点。

## 7. 能量率与准确边界

原格 $z_0+A$ 给 $d_m=O_\eta(m^{-1})$ 的上界，(9) 给相同尺度的下界。结合 (3)，在证书下有

\[
\frac{d_{2,m}}{\delta_m^\theta}
\ge c_\eta m^{4\theta-1}\longrightarrow\infty
\qquad(\theta>1/4).
\]

零亏损严格三角性保证充分大 $m$ 的 $\delta_m>0$；若只用非负性而出现零亏损，统一距离界本身已更直接地失败。

不能把 $\delta_m=O(m^{-4})$ 写成双边等价，也不能由本文宣称四分之一次率最优或已可达到。本例的 $d_m,d_{2,m}\to0$，故它不排除更弱的统一零点模量；它排除的是给整个增长胞选取同一个三角格后的最大或 RMS 匹配幂次 $\theta>1/4$。允许每个固定窗口独立选取平移是另一种量，不能据此否定其平方根率。

磁平移可把该族运送到同一个 $mA$ 上的任意其它兼容边界相位，保持能量及匹配距离，因此上述障碍不是某个特殊 holonomy 选择的人工效应。

完整英文版本见 `paper/parts/zero_soft_mode.tex`；该文件是独立补篇部件，不修改主文件。
