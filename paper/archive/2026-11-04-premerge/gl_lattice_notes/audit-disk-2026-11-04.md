# 圆盘边界论证审查（2026-11-04）

审查对象：[disk-boundary.md](disk-boundary.md) 全文及 [lll-test.md](lll-test.md) §4–5。方法为从定义重算投影核、磁平移、局部化、量词和能量比较，并直接查阅 Kachmar 与 Hedenmalm 原文。此报告是 **GPT 审查**，不是独立非 GPT 复核，也不认证上游 sharp Gaussian 证书。

**结论：把任意整数磁通正方胞的周期下界当作条件输入后，未发现圆盘主论证的致命错误。** 非全平面 $L^2$ 截面的投影、磁通无关的 $L^4$ 估计、允许逐盘改变态的下界、有限半径的精确上界以及 $O(R^{-1/3})$ 均能按下文闭合。Kachmar 备选路线所需定理假设与极限顺序也匹配。需要明确的主要量词限制是：**固定态达到三角值指整函数类，不能指固定多项式类**。后者实际上给出无穷大的渐近比值，见 §5。

## 1. 条件输入与结论的实际范围

以下用 $b=\Theta_\triangle>1$；§7 的 GL 参数另记为 $a\in(0,1)$，避免两个 $b$ 混淆。采用两个输入：

1. 对 $B=2\pi$、任意面积 $L^2=N\in\mathbb N$ 的正方胞和任意相容磁边界相位，每个非零磁周期 LLL 态满足 $\beta_Q\ge b$。本报告不重证此输入，也不把它升级为无条件定理。
2. 存在单通量三角态 $u_\triangle$，其模为有界周期函数，胞比值为 $b$。这是上界所用的显式试函数输入；单独的周期下界并不蕴含这一上界。

在这两个输入下，存在与 $R,F$ 无关的常数，使大 $R$ 时
$$
1-b^{-1}-CR^{-1/3}\le d_R^*\le1-b^{-1},\qquad
(b^{-1}+CR^{-1/3})^{-1}\le b_R^*\le b.
\tag{A1}
$$
这里下确界既可取所有整函数，也可取所有多项式；两类在每个固定圆盘上的下确界其实相等。上界对所有 $R>0$ 成立，下界与误差阶只对充分大的 $R$ 成立。常数不需要控制原函数在圆盘外的增长。

## 2. 磁边界条件与非全平面 $L^2$ 投影

令 $\phi_a(z)=\pi\operatorname{Im}(z\bar a)$。直接计算得到
$$
T_aT_c=e^{-i\pi\operatorname{Im}(a\bar c)}T_{a+c},\qquad
T_aT_c(T_cT_a)^{-1}=e^{2\pi i\det(a,c)}.
\tag{A2}
$$
所以边长 $L$ 的正方胞在 $L^2\in\mathbb N$ 时，两生成磁平移可交换。指定这两个可交换算子的任意酉特征值即可指定相容边界相位。胞边有一个开邻域上恒零的光滑函数，按此规则延拓后跨边与跨角均光滑；不是把非零边界值强行粘接。

又因为
$$
\partial_{\bar z}e^{i\phi_a(z)}=-\frac{\pi a}{2}e^{i\phi_a(z)},
$$
有 $\mathcal DT_a=T_a\mathcal D$。因此延拓截面的 $|v|$、$|\mathcal Dv|$ 普通周期且有界。其普通导数未必有界，但
$$
|\partial_{\bar z}v(z)|\le\|\mathcal Dv\|_\infty+\tfrac\pi2|z|\|v\|_\infty
$$
已经足够进行下述 Gaussian 分部积分。

对这一有界截面定义
$$
\Pi v(z)=\int_{\mathbb C}K(z,\zeta)v(\zeta)\,d^2\zeta,
\quad
K=e^{-\pi(|z|^2+|\zeta|^2)/2+\pi z\bar\zeta}.
$$
由于 $|K|=e^{-\pi|z-\zeta|^2/2}$，积分绝对收敛。对 $z$ 在任意固定紧集上求导仍受多项式乘 Gaussian 控制，故 $\mathcal D_zK=0$ 可以移入积分，得到 $\mathcal D\Pi v=0$。此外
$$
K(z+a,\zeta+a)=e^{i\phi_a(z)-i\phi_a(\zeta)}K(z,\zeta),
\tag{A3}
$$
换元即给出 $\Pi T_a=T_a\Pi$；因此投影结果具有原来的磁边界相位。

这里无需把 $v$ 放入全平面 $L^2$，也没有调用一个仅在全平面 $L^2$ 定义的算子而忽略延拓。上式直接定义了所需积分算子，下面的恒等式还证明它在本类 LLL 截面上为恒等映射。应将“$\Pi$ 保持 LLL 态”理解为本节有界磁周期类中的断言；对于任意增长的整 LLL 态，这一积分未必存在。原证明实际只投影裁剪后的延拓截面，故没有使用后一个错误推广。

## 3. 基本核、分部积分与统一 $L^4$ 常数

用普通面积和 $\partial_{\bar z}=\frac12(\partial_x+i\partial_y)$，分布恒等式为
$$
\partial_{\bar\zeta}\frac1{z-\zeta}=-\pi\delta_z,
\qquad
\partial_{\bar\zeta}K=(\pi z-\tfrac\pi2\zeta)K.
$$
所以
$$
\begin{aligned}
\frac1\pi\int\frac{K(z,\zeta)}{z-\zeta}\mathcal Dv(\zeta)\,d^2\zeta
&=v(z)+\frac1\pi\int
\frac{-(\pi z-\pi\zeta/2)+\pi\zeta/2}{z-\zeta}
K(z,\zeta)v(\zeta)\,d^2\zeta\\
&=v(z)-\Pi v(z).
\end{aligned}
\tag{A4}
$$
符号与 $1/\pi$ 因子均正确。严格实现时先插入在 $B_M$ 为一、在 $B_{2M}$ 外为零的光滑 cutoff，再使用分布导数；无穷远误差为
$$
-\frac1\pi\int\frac{K(z,\zeta)}{z-\zeta}
(\partial_{\bar\zeta}\eta_M)v(\zeta)\,d^2\zeta\longrightarrow0.
$$
固定 $z$ 后，环带上的 Gaussian 衰减控制该误差。局部的 $1/|z-\zeta|$ 可积，而点质量由分布导数精确保留，不能以“奇性可积”为由删去该点质量。原文的计算保留了它。

令
$$
H(x)=\frac{e^{-\pi|x|^2/2}}{\pi|x|}.
$$
极坐标积分给出
$$
\|H\|_1=2\int_0^\infty e^{-\pi r^2/2}\,dr=\sqrt2.
$$
设 $f=|\mathcal Dv|$，它是 $\Lambda=L\mathbb Z^2$ 周期函数，则
$$
H*f(z)=\int_Q\Big(\sum_{\lambda\in\Lambda}H(z-\zeta-\lambda)\Big)f(\zeta)\,d^2\zeta.
$$
周期核在胞上以普通面积积分的质量仍为 $\sqrt2$，故 Young 不等式确实给出
$$
\|v-\Pi v\|_{L^4(Q)}\le\sqrt2\,\|\mathcal Dv\|_{L^4(Q)}.
\tag{A5}
$$
没有遗漏 $|Q|$、$N$ 或 $N^{-1}$。奇性只造成核在一个点处取无穷值，不妨碍 $L^1$ 周期核及 Young 不等式。相位在取绝对值后消失，胞位置也不进入常数。

## 4. 圆盘裁剪与 $R^{-1/3}$

若 $\int_{B_R}d(u)>A_R$，所需 discrepancy 下界直接成立。否则
$$
|u|^4\le2d(u)+2,\qquad \int_{B_R}|u|^4\le4A_R.
\tag{A6}
$$
取内部正方胞并集 $U$ 后，$|B_R\setminus U|\le CRL$。每胞边层宽 $w$，cutoff 满足 $|\nabla\chi_Q|\le C/w$，其零延拓再磁周期延拓为 $v_Q$。在原胞内
$$
\mathcal Dv_Q=(\partial_{\bar z}\chi_Q)u.
$$
将 (A5) 的四次方逐胞相加，得到
$$
\|p-v\|_{4,U}\le Cw^{-1}A_R^{1/4},\qquad
\|p\|_{4,U}+\|v\|_{4,U}\le CA_R^{1/4}
\tag{A7}
$$
（使用 $w\ge1$）。四次项的差为 $O(A_R/w)$；二次项的差满足
$$
\int_U\big||p|^2-|v|^2\big|
\le |U|^{1/2}(\|p\|_4+\|v\|_4)\|p-v\|_4
\le CA_R/w.
$$
所以整个 discrepancy 积分差为 $O(A_R/w)$。这里 $|U|^{1/2}$ 正是必需的面积因子，原文有计入。

边层不能假定仅占 $O(w/L)$ 的 $L^4$ 质量。正确做法是原文使用的逐点单侧界。对 $s=\chi^2\in[0,1]$、$t=|u|^2$，
$$
d(\chi u)-d(u)=(1-s)\{2t-(1+s)t^2\}
\le\frac{1-s}{1+s}\le1.
\tag{A8}
$$
因此只需边层的面积 $O(A_Rw/L)$。结合各胞周期下界和外圆环上 $d(u)\ge0$，有
$$
\int_{B_R}d(u)\ge d_\triangle A_R
-C\{RL+A_Rw/L+A_R/w\}.
\tag{A9}
$$
取 $N=\lceil R^{4/3}\rceil$、$L=\sqrt N$、$w=R^{1/3}$，满足整数磁通并使
$$
L/R+w/L+1/w=O(R^{-1/3}).
$$
充分大的 $R$ 下同时有 $1\le w<L/4$ 和 $L<R/4$。这不是选择好半径或好网格的平均结论，而是对每个大圆盘、每个竞争态的统一估计；三个误差常数均不依赖 $F$。只需要原态在被保留的胞上取值，圆盘外增长不会进入任何一步。

在目前这三个误差项的估计方式内，平衡 $L/R,w/L,1/w$ 给出此指数。它不是最优误差阶的证明，也没有给出近极小元的零点几何信息。

## 5. 振幅优化、多项式与量词

任何非零整态在固定圆盘上都有 $0<M_2,M_4<\infty$，并且 $\beta\ge1$。对振幅 $t\ge0$，
$$
\min_t\langle d(tu)\rangle
=\min_{s\ge0}(M_4s^2-2M_2s+1)
=1-M_2^2/M_4=1-\beta^{-1}.
\tag{A10}
$$
整函数类和多项式类都对常数倍封闭，且 $x\mapsto1-x^{-1}$ 在 $[1,\infty)$ 连续递增，所以无需极小元存在即可推出
$$
d_R^*=1-(b_R^*)^{-1}.
\tag{A11}
$$
零态的值为 $1$，不会改变该下确界。由 (A9) 和 (A11) 得到商下界时，不等号方向也正确。

对每个**固定** $R$，Taylor 多项式在 $\overline{B_R}$ 一致逼近任意整因子；乘上 Gaussian 后仍一致收敛，二、四次矩及 discrepancy 积分均收敛。若目标非零，则商的分母正且最终远离零。因此
$$
b_R^{\rm poly}=b_R^{\rm entire},\qquad
d_R^{\rm poly}=d_R^{\rm entire}
\quad\text{对每个 }R>0.
\tag{A12}
$$
多项式次数可依赖于 $R$ 及目标逼近误差。这一步没有要求同一多项式逼近所有增长的圆盘。

必须区分下列两个问题。对任意固定非零多项式 $P$，令 $u_P=e^{-\pi|z|^2/2}P$，并记
$$
I_j(P)=\int_{\mathbb C}|u_P|^j\in(0,\infty),\quad j=2,4.
$$
则
$$
\beta_{B_R}(u_P)
=\pi R^2\frac{\int_{B_R}|u_P|^4}{(\int_{B_R}|u_P|^2)^2}
\sim\pi R^2\frac{I_4(P)}{I_2(P)^2}\longrightarrow\infty.
\tag{A13}
$$
故在当前条件下
$$
\lim_{R\to\infty}\inf_{P\ne0}\beta_{B_R}(u_P)=b,
\qquad
\inf_{P\ne0}\liminf_{R\to\infty}\beta_{B_R}(u_P)=+\infty.
\tag{A14}
$$
两者绝不能互换。对固定多项式的 discrepancy，相应极限为 $1$；逐盘下确界的极限则为 $1-b^{-1}$。

**建议对 lll-test.md §4 的具体澄清：** 将“固定态版本也取同一最小值”改为：

> 在包含三角态的固定整函数类中，$\inf_{F\ne0}\liminf_R\beta_{B_R}(e^{-\pi|z|^2/2}F)=b$。逐盘多项式问题同样趋于 $b$，但这里多项式可随 $R$ 改变；固定多项式类的对应下确界为 $+\infty$。

上下文原本以整函数为竞争态，故这是需要排除的歧义，而非已经发生的非法极限交换。统一下界先给出所有逐盘序列的下界，再由一个固定三角整态给出固定整函数问题的上界；不需要交换 $\inf$ 与 $\liminf$。

Hedenmalm 的原文定义确实是先对多项式取下确界，再取大半径下极限；指数为 $2$。取 $w=\sqrt\pi z$ 即把其 $e^{-|w|^2}|f(w)|^2$ 变为这里的 $|u(z)|^2$；归一化面积与圆盘面积因子同时消去，故数值对应正确。[Hedenmalm，Definition 7.1.1、(7.1.2)，PDF pp. 22–23](https://arxiv.org/pdf/1602.03358#page=22)

## 6. 有限半径上界为何可以是精确的 $b$

先在三角原胞优化 $u_\triangle$ 的振幅，使周期函数 $f=d(u_\triangle)$ 的胞平均等于 $d_\triangle=1-b^{-1}$。若 $a$ 在三角原胞 $Q_\triangle$ 上均匀变化，则对每个 $R>0$，
$$
\frac1{|Q_\triangle|}\int_{Q_\triangle}
\frac1{A_R}\int_{B_R}f(z-a)\,d^2z\,d^2a=d_\triangle.
\tag{A15}
$$
因此至少一个 $a=a_R$ 的圆盘 discrepancy 不超过 $d_\triangle$。磁平移保持整 LLL 类，且其模就是相应普通平移。对这个态再作圆盘振幅优化，有
$$
1-\beta_{B_R}(T_{a_R}u_\triangle)^{-1}
\le\langle d(T_{a_R}u_\triangle)\rangle_{B_R}
\le1-b^{-1},
$$
所以该整态的圆盘比值已经不超过 $b$。注意这里平均的是 discrepancy，不是直接平均非线性商 $\beta$。

对多项式类，一致逼近得到的是下确界 $b_R^{\rm poly}\le b$；未声称有限次数多项式必能精确达到它。对固定平移的三角态，完整原胞给精确胞积分，边界原胞只占 $O(R)$ 面积，二、四次平均均有 $O(R^{-1})$ 误差，故固定态的渐近商为 $b$。两种上界各有适当量词，无需三角晶格与某个大正方胞公度。

## 7. Kachmar 备选路线：所用定理及其假设

直接核对的来源是 Kachmar, *A New Formula for the Energy of Bulk Superconductivity*, arXiv:1507.02775。PDF 第 3 页的 (1.6)、(1.8)、(1.9) 分别给量子化正方环面 LLL 能量极限、固定 $a\in(0,1]$ 的方块体能极限、以及 $a\uparrow1$ 的联系；Neumann 变分域是 $H^1(Q_L)$。第 5 页 Lemma 2.1 还给出方块体能密度的 $O(L^{-1})$ 误差。以下只使用这三个极限，不使用完整 GL 极小元的能量展开，也不使用 Theorem 1.1 的新线性变分公式。[Kachmar，§§1.3–1.4](https://arxiv.org/pdf/1507.02775#page=3) · [Lemma 2.1](https://arxiv.org/pdf/1507.02775#page=5)

应用中的假设对应如下：

| 对象 | 本项目取法与必须保留的条件 |
|---|---|
| 磁场与规范 | 用 $B=1$、$A_0(x)=(-x_2,x_1)/2$；$x=\sqrt{2\pi}\,z$ 保持所有矩比值。相反磁场约定由复共轭对应，不改变能量常数。 |
| LLL 环面能量 | 正方胞满足 $L^2\in2\pi\mathbb N$，极小化域为最低本征值 $1$ 的空间。这里用的是已条件给定的任意整数通量下界。 |
| Neumann 方块能量 | 限制函数只须属于 $H^1(Q_L)$，不须事先满足 Neumann 导数条件；该条件是极小元的自然边界条件。此处的 $L$ 不须磁通量化。 |
| 热力学参数 | 先固定 $a\in(0,1)$，取得大圆盘和大方胞极限，最后才令 $a\uparrow1$。不要求任何 $a,R$ 联合极限估计。 |

对每个周期态先作振幅优化，单位胞面积能量为 $-1/(2\beta_Q)$；因此 $\beta_Q\ge b$ 给
$$
E_{\rm Ab}\ge-\frac1{2b}.
\tag{A16}
$$
这是负数不等式的正确方向。

下面重算圆盘比较。在 $B=1$ 坐标下，给定任意序列 $R\to\infty$ 和非零 LLL 整态 $u_R$。若比值下极限无穷大则结束；否则取子列并按圆盘幅度归一化，使
$$
M_2(R,u_R)=1,\qquad q_R=M_4(R,u_R)=\beta_R\longrightarrow q\in[1,\infty).
$$
令 $\chi_R\in C_c^\infty(B_R)$ 在 $B_{R-\sqrt R}$ 上为一，$|\nabla\chi_R|\le CR^{-1/2}$。写
$$
\varepsilon_R=\frac1{A_R}\int(1-\chi_R^2)|u_R|^2,
\qquad
\gamma_R=\frac1{A_R}\int|\nabla\chi_R|^2|u_R|^2.
$$
边层面积为 $O(R^{3/2})$，故
$$
0\le\varepsilon_R\le C\sqrt{q_R}R^{-1/4},\qquad
0\le\gamma_R\le CR^{-1}.
\tag{A17}
$$
由局部方程 $-(\nabla-iA_0)^2u_R=u_R$ 和 $\chi_R$ 的紧支撑，磁性分部积分给精确恒等式
$$
\int|\nabla_{A_0}(\chi_Ru_R)|^2
=\int\chi_R^2|u_R|^2+\int|\nabla\chi_R|^2|u_R|^2.
\tag{A18}
$$
这是局部恒等式，不要求 $u_R\in L^2(\mathbb C)$，也没有圆盘边界项。

取 $t_R^2=(1-a)/q_R$、$v_R=t_R\chi_Ru_R$，零延拓到平面。由于 $\chi_R^4\le1$，
$$
\frac{\mathcal E_a(v_R)}{A_R}
\le-\frac{(1-a)^2}{2q_R}
+\frac{(1-a)^2}{q_R}\varepsilon_R
+\frac{a(1-a)}{q_R}\gamma_R.
\tag{A19}
$$
固定 $a$ 后，后两项趋于零，故原文的能量上界成立。$t_R$ 不是宣称截断态的精确最优幅度；它只是一个足够好的合法试探幅度。

固定边长 $L$，用所有与圆盘相交的方块覆盖支撑，个数为 $n_R$。有
$$
\frac{n_RL^2}{A_R}\longrightarrow1.
$$
在位移为 $c$ 的方块，设 $w(y)=e^{-iA_0(c)\cdot y}v_R(y+c)$；利用 $A_0(y+c)=A_0(y)+A_0(c)$，其能量等于参考方块上的能量。因此每块至少为 $e_N(a,L)$，不需要裁剪函数在内部网格边界消失。积分具有可加性，得到
$$
\frac{e_N(a,L)}{L^2}
\le\liminf_{R\to\infty}\frac{\mathcal E_a(v_R)}{A_R}
\le\limsup_{R\to\infty}\frac{\mathcal E_a(v_R)}{A_R}
\le-\frac{(1-a)^2}{2q}.
\tag{A20}
$$
依次令 $L\to\infty$、$a\uparrow1$，得到
$$
E_{\rm Ab}\le-\frac1{2q}.
$$
和 (A16) 合并后
$$
-\frac1{2b}\le-\frac1{2q}
\quad\Longleftrightarrow\quad q\ge b.
\tag{A21}
$$
两次负号处理均正确。零延拓在每个 $R$ 上是紧支撑 $H^1$ 函数，故即便原整态在圆盘外迅速增长，变分比较仍合法。

要从“所有逐盘序列下界”推出 $\liminf b_R^*\ge b$，可显式反证：若一列半径的下确界低于 $b-\epsilon$，在每个半径选取误差小于 $\epsilon/2$ 的近极小态，便违反刚证明的序列下界。无需假定下确界取到。固定三角态可用于同一比较，给 $E_{\rm Ab}\le-1/(2b)$，与 (A16) 拼成等号；未要求三角态本身满足任意给定正方胞边界条件。

## 8. 有限零点替换

设移除的零点按重数列为 $p_1,\ldots,p_s$，总重数不超过 $F_\triangle$ 的原重数。则
$$
F(z)=F_\triangle(z)\prod_{j=1}^s\frac{z-p'_j}{z-p_j}
$$
的极点可去，因而为整函数。所有点固定后，在充分大的 $|z|$ 上有
$$
Q(z):=\prod_{j=1}^s\frac{z-p'_j}{z-p_j}=1+O(|z|^{-1}),
\qquad ||Q(z)|^k-1|\le C|z|^{-1},\quad k=2,4.
$$
三角态的模有界，所以外部差的绝对积分为
$$
\int_{r_0<|z|<R}\big||u(z)|^k-|u_\triangle(z)|^k\big|\,d^2z
\le C\int_{r_0}^R r^{-1}r\,dr=O(R).
$$
固定内部紧集上消去奇点后的态有界，只贡献 $O(1)$。除以 $A_R$ 即得 $M_k(R,u)-M_k(R,u_\triangle)=O(R^{-1})$。三角态的二次平均趋于正数，因此商连续，极限仍为 $b$。

该结论不要求周期下界；只有将这些态称为全类渐近极小态才需要条件下界。非平凡的有限零点改动可以破坏周期性，所以它足以排除“达到体平均最小值就逐点为三角格”的结论。这里的常数可以依赖所改零点及其目标位置；未证明随 $R$ 改动越来越多零点时的统一误差。任意额外无零整因子也不包含在此证明内。

## 9. 可简化的推论：直接把三角态送入大正方环面

如果后续只需要识别 $E_{\rm Ab}$，可以完全省去 §7 的 $g_{\rm bulk}(a)$ 反向比较。周期下界已给有限量子化正方胞能量下界；匹配上界可直接使用本报告的 cutoff 和投影。

仍先用密度一坐标。对每个 $L^2\in\mathbb N$ 的正方胞 $Q_L$，取胞平均幅度已优化的三角态。其 discrepancy 胞平均为 $d_\triangle$。如 §6 那样对磁平移平均，可为每个 $L$ 选择 $a_L$，使
$$
\int_{Q_L}d(T_{a_L}u_\triangle)\le d_\triangle L^2.
\tag{A22}
$$
若不作这一平移选择，固定三角态也只有额外的 $O(L)$ 边界误差，最终结论不变。

取 $1\le w<L/4$ 的胞边 cutoff，令 $v=\chi T_{a_L}u_\triangle$，将它磁周期延拓后取 $p=\Pi v$。三角态有统一有界模，故
$$
\|v\|_{4,Q_L}+\|p\|_{4,Q_L}\le CL^{1/2},\qquad
\|p-v\|_{4,Q_L}\le Cw^{-1}L^{1/2}.
$$
与 §4 完全相同的 discrepancy 比较给
$$
\int_{Q_L}d(p)\le\int_{Q_L}d(v)+CL^2/w
\le d_\triangle L^2+CLw+CL^2/w.
\tag{A23}
$$
利用恒等式
$$
\frac1{L^2}\int_{Q_L}\bigl(\tfrac12|p|^4-|p|^2\bigr)
=\tfrac12\langle d(p)\rangle_{Q_L}-\tfrac12,
$$
得到同一个磁周期 LLL 空间内的试函数上界
$$
-\frac1{2b}\le\frac{e_{\rm Ab}(L)}{L^2}
\le-\frac1{2b}+C(w/L+1/w).
\tag{A24}
$$
取 $w=\sqrt L$，误差为 $O(L^{-1/2})$。左右夹逼已经证明该量化正方胞序列的极限是 $-1/(2b)$；如果沿用文献的 $E_{\rm Ab}$ 名称，只需对齐其定义及存在定理。换为 $B=1$ 时令 $\ell=\sqrt{2\pi}L$，磁通条件成为 $\ell^2\in2\pi\mathbb N$，单位面积极小能量与上述比值不变。

这条直接路线不需要三角晶格嵌入正方环面，不需要 GL bulk 渐近式，也不需要对任意整态施加平面 $L^2$ 条件。它可作为后续初稿中识别 Abrikosov 常数的更短论证；§7 则保留为独立方法的交叉核对。

## 10. 建议保留的证据边界

当前两页中的圆盘解析主链可以作为条件工作证明保留。建议补充 §5 的固定多项式限定，并将“投影保持 LLL”明确限定在本节可积核能够作用的截面类。其余关键环节已有正确机制，无需为了回避疑点删去有限半径结论。

这份审查没有重证周期 sharp 下界，没有重演 Kachmar 所引用热力学定理的原证明，也没有证明误差指数最优、最小元存在、所有近极小态的刚性或量化缺陷比例。报告的作用是记录圆盘桥梁的逐式检查及其适用边界；它不替代独立非 GPT 复核。
