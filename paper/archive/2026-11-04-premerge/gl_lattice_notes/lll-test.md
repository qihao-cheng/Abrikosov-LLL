# 大圆盘上的 Abrikosov 比值

**结论与证据状态（2026-11-03）。** 假设手稿 ② 的主定理及其证明中的 sharp Gaussian 辅助函数引理成立，下面的工作证明给出大圆盘 LLL 四次矩比值的下确界 $\Theta_\triangle=1.15959526696\ldots$。具体输入是 ② 定理 2.1 经**引理 6.2** 换成密度一坐标后的 $\alpha=1$ 情形。① 定理 1.2 提供同样的备选输入。④、核心引理 W 和零点的成对能量均未用于证明。这是本项目的条件推导，已经 GPT 复算，待独立非 GPT 复核与作者本人复述。[② 引理 6.2 原文](https://github.com/openai/math/tree/main/preprints/Universal-optimality-of-the-triangular-lattice-September-23-2026) · [文献与优先权边界](prior-art-lll.md)

**2026-11-04 审查后版本。** 任意 holonomy、LLL 维数及非平面 $L^2$ 再生的省略证明已在 [论文初稿](../paper/abrikosov_gaussian_certificate.tex) 补全；以下保留简版推导。量词限定和审查边界见 [审查结论](../paper/REVIEW.md)。上游完整函数证书依然是显式条件。

## 1. 量词、坐标与零点

以每个磁通量子占单位面积的坐标 $z$ 工作，磁场 $B=2\pi$。对称规范的 LLL 态为 $u(z)=e^{-\pi |z|^2/2}F(z)$，$F$ 整。令 $M_j(R,u)=|B_R|^{-1}\int_{B_R}|u|^j$、$\beta_R=M_4/M_2^2$，非零态的分母为正。固定态的目标是 $\liminf_R\beta_R$。可另要求 $0<\liminf_R M_2\le\limsup_R M_2<\infty$ 或零点圆盘密度为一；三角试函数满足两者。下界证明甚至允许每个 $R$ 重新选 $F_R$，不预设范数或零点密度。这也避免对两个独立的下极限作除法。周期胞上的 $\beta_Q$ 同样用胞平均定义。

若 $\Phi=-\log |u|$，则分布意义下 $-\Delta\Phi=2\pi(\sum_{F(p)=0}m_p\delta_p-1)$。零点计重数，调和部分还取决于态的增长及边界条件。$\beta_R$ 涉及 $e^{-4\Phi}$，本轮改用密度 $\rho=|u|^2$ 的 Fourier 系数。令 $A$ 为协体积一的三角格，$Jz=iz$ 为四分之一转动，Fourier 核为 $e^{-2\pi i x\cdot k}$。

## 2. 一个周期胞内的四次矩

取任意定向矩阵 $D$，$\det D=N\in\mathbb N$，$\Lambda=D\mathbb Z^2$。固定任意相容的磁边界相位，在 $Q=\mathbb R^2/\Lambda$ 的 $N$ 维 LLL 空间取非零态。每胞有 $N$ 个零点，计重数。取 $v=u/\|u\|_{L^2(Q)}$。对 $k=D^{-T}j$ 定义
$$
q_j=|\langle v,T_{Jk}v\rangle_Q|^2,\qquad
(T_hu)(z)=e^{i\pi\operatorname{Im}(z\bar h)}u(z-h).
$$
这些平移保持磁边界条件，因为 $k\cdot\Lambda\subset\mathbb Z$。$j$ 增加 $N$ 的整倍向量时 $Jk$ 改变一个胞周期（$NJ D^{-T}=DJ$），相位消失在模方中。因此 $q$ 定义在 $G=(\mathbb Z/N)^2$ 上，$q_0=1$、$q_j=q_{-j}\in[0,1]$。相应的有限 Weyl 表示也见 Nier 命题 5.5；那里以同形放大的周期 $\ell\Lambda_0$、$N=\ell^2$ 写出四次矩公式。[Nier，第 17–18 页](https://www.numdam.org/article/SEDP_2006-2007____A12_0.pdf) · [磁胞的维数与零点数](https://math.nyu.edu/~serfaty/glas9.pdf)

**Gaussian 因子的核对。** LLL 投影的平面核为 $K(z,w)=\exp[-\pi(|z|^2+|w|^2)/2+\pi z\bar w]$。将 $e^{-2\pi i k\cdot w}u(w)$ 投影，Bargmann 再生公式给
$$
P(e^{-2\pi i k\cdot w}u)(z)
=e^{-\pi|z|^2/2}e^{-\pi i\bar k(z-ik)}F(z-ik)
=e^{-\pi |k|^2/2}T_{Jk}u(z).
$$
第一步是把 $e^{-\pi i\bar k w}F(w)$ 在 $z-ik$ 再生。周期态的模有界，Gaussian 积分绝对收敛，再生式亦可由圆周幂级数积分得到。为核对任意边界相位，写 $u(w+\lambda)=s_\lambda(w)u(w)$。将平面积分按胞分解，核为 $K_Q(z,w)=\sum_{\lambda\in\Lambda}K(z,w+\lambda)s_\lambda(w)$。同时平移两变量时 $K$ 乘 $s_\lambda(z)\overline{s_\lambda(w)}$，且 $s_{-\lambda}(z)=\overline{s_\lambda(z-\lambda)}$。将求和变量换为 $-\lambda$，得 $K_Q(z,w)=\overline{K_Q(w,z)}$。这给出胞上的自伴性，平面再生式则给 $Pv=v$。因此在胞内与 $v$ 作内积时可插入投影。于是 $|\rho_k/\rho_0|^2=e^{-\pi|k|^2}q_j$，其中 $\rho_k$ 是胞平均 Fourier 系数。Parseval 给出
$$
\boxed{\ \beta_Q(u)=\sum_{j\in\mathbb Z^2} e^{-\pi|D^{-T}j|^2}q_j.\ }\tag{1}
$$
$N=1$ 时 $q\equiv1$，所以单通量格子态的参数正是 $\Theta_{\Lambda^*}(1)$，即项目 Gaussian $k_\alpha$ 的 $\alpha=1$；格子类内 Montgomery 定理给三角最优。对 $A$，$A^*=JA$，故 $\Theta_\triangle=\sum_{a\in A}e^{-\pi|a|^2}$。这也确定了分子分母中面积、频率和平方的约定。[Nonnenmacher–Voros，附录 A](https://arxiv.org/abs/chao-dyn/9711016)

## 3. 双侧原点质量与任意通量下界

把 $T_{JD^{-T}j}$ 简记为 $U_j$，仅模中心相位取代表。它们的交换子为 $e^{\pm 2\pi i(j\wedge l)/N}$。非零类 $j$ 总有一个 $l$ 使该相位不等于 1；取共轭再取迹就有 $\operatorname{tr}U_j=0$。因此 $N^2$ 个 $U_j/\sqrt N$ 是 $N\times N$ 算子空间的 Hilbert–Schmidt 正交基。取 $P_v=|v\rangle\langle v|$，Parseval 给
$$
\sum_{j\in G}q_j=N\operatorname{tr}(P_v^2)=N. \tag{2}
$$
此外 $q_j=\langle P_v,\operatorname{Ad}(U_j)P_v\rangle_{\rm HS}$。共轭作用消去中心相位，是 $G$ 的普通酉表示。按特征标正交分解 $P_v$，$q_j$ 就是各特征标乘以其分量范数平方之和。故 $q$ 的有限 Fourier 变换逐项非负。此法同样处理偶数 $N$。纯态模方的更强辛 Fourier 对称性在量子环面文献已有证明。[Saraceno–Ozorio de Almeida，PDF 第 15 页](https://arxiv.org/pdf/1808.00990#page=15)

令 $\mu=\sum_{j\in\mathbb Z^2}q_j\delta_{D^{-T}j}$。对周期格 $ND^{-T}\mathbb Z^2$ 分余类作 Poisson 求和，得到正测度 $\widehat\mu$，支撑在 $D\mathbb Z^2/N$ 上：
$$
\widehat\mu(\{Dh/N\})=\frac1N\sum_{j\in G}q_j e^{-2\pi i j\cdot h/N}\ge0 .
$$
前因子是周期格协体积 $N$ 的倒数。于是 $\mu(\{0\})=1$，$\widehat\mu(\{0\})=1$。$\mu$ 是纯态平移重叠的加权梳状测度；将它认作涡旋零点的点对自相关会改变问题。

假设 ② 的 Gaussian 证书成立。写 $g(x)=e^{-\pi|x|^2}$，取 $f\le g$、$\widehat f\ge0$ 的实偶 Schwartz 辅助函数，满足 $f=g$ 于 $A\setminus\{0\}$、$\widehat f=0$ 于 $A^*\setminus\{0\}$。由 Poisson 求和，$\Theta_\triangle=g(0)-f(0)+\widehat f(0)$。对上面两个测度，
$$
\boxed{\quad
\beta_Q-\Theta_\triangle=
\int_{x\ne0}(g-f)\,d\mu+
\int_{k\ne0}\widehat f\,d\widehat\mu\ \ge 0 .
\quad}\tag{3}
$$
逐项理由是 (1)、$\int f\,d\mu=\int\widehat f\,d\widehat\mu$（偶性）及两侧的单位原子。Schwartz 衰减保证在每个固定胞上绝对收敛。这个不等式适用任意通量、形状及纯态；在可容纳三角态的胞上能取等。固定一个任意形状的胞时只主张下界。

## 4. 从周期胞到可以逐盘换函数的大圆盘

用已发表的体能极限定理，可避免假设磁周期延拓一个任意的圆盘 LLL 态。此节换到 $B=1$ 坐标 $x=\sqrt{2\pi}\,z$，$\mathbf A_0=(-x_2,x_1)/2$。面积比值 $\beta_R$ 只改变半径的计量单位。对量子化正方胞 $Q_L$、$L^2\in2\pi\mathbb N$，在 LLL 中极小化 $\int_{Q_L}(\tfrac12|u|^4-|u|^2)$ 得 $e_{\rm Ab}(L)$。固定形状的态优化其振幅，单位面积能量为 $-1/(2\beta_{Q_L})$，包括零态不会降低极小值。由 (3) 得
$$
E_{\rm Ab}=\lim e_{\rm Ab}(L)/L^2\ \ge -1/(2\Theta_\triangle). \tag{4}
$$
固定 $0<b<1$，令 $\mathcal E_b(v)=\int(b|(\nabla-i\mathbf A_0)v|^2-|v|^2+|v|^4/2)$。正方胞上的 Neumann 极小值 $e_N(b,L)$ 满足 $\lim_{L\to\infty}e_N(b,L)/L^2=g_{\rm bulk}(b)$，随后 $\lim_{b\uparrow1}g_{\rm bulk}(b)/(1-b)^2=E_{\rm Ab}$。此处的 $N$ 下标表示 Neumann。下文引用 arXiv 版的式号。[Kachmar，式 (1.5)–(1.9)](https://arxiv.org/pdf/1507.02775#page=3)

令 $R\to\infty$，任取非零圆盘整态 $u_R$，容许随半径改变。取实现下极限的子列，若极限为无穷大则下界已成立。令 $M_2=1$、$q_R=M_4=\beta_R\to q<\infty$。用实径向 cutoff $\chi$，在 $B_{R-\sqrt R}$ 为 1，有紧支撑于 $B_R$，$0\le\chi\le1$，$|\nabla\chi|\le C/\sqrt R$。Cauchy–Schwarz 控制失去的二次质量：
$$
|B_R|^{-1}\int_{B_R}(1-\chi^2)|u_R|^2\le
\left(|B_R\setminus B_{R-\sqrt R}|/|B_R|\right)^{1/2}\sqrt{q_R}=O(R^{-1/4}).
$$
在圆盘内 $-(\nabla-i\mathbf A_0)^2u_R=u_R$。分部积分给出
$$
\int|(\nabla-i\mathbf A_0)(\chi u_R)|^2
=\int(\chi^2+|\nabla\chi|^2)|u_R|^2 .
$$
把 $v=t\chi u_R$ 零延拓，取 $t^2=(1-b)/q_R$。丢弃边层只能减小正的四次项，故
$$
\limsup_{R\to\infty}\mathcal E_b(v)/|B_R|\le -(1-b)^2/(2q).
$$
反向，取固定 $L$ 网格中所有与圆盘相交的正方形。每块上的限制属 $H^1$，磁平移换规范后能量至少 $e_N(b,L)$。这些方块的总面积与 $|B_R|$ 之比趋于 1，且全平面能量恰是各块之和。因此先 $R\to\infty$、再 $L\to\infty$ 得 $g_{\rm bulk}(b)\le -(1-b)^2/(2q)$。最后 $b\uparrow1$，结合 (4) 得
$$
-1/(2\Theta_\triangle)\le E_{\rm Ab}\le-1/(2q),\qquad q\ge\Theta_\triangle .
$$
上界用三角 LLL 态；其周期密度的二、四次矩在圆盘上趋于胞平均。若逐盘仅许多项式，对每个固定圆盘用三角态整因子的 Taylor 多项式一致逼近，分母非零时商连续。两侧合起来，圆盘最优商甚至有极限。在上面对 $g_{\rm bulk}(b)$ 的圆盘估计中取固定三角态，即 $q=\Theta_\triangle$，给出 $E_{\rm Ab}\le-1/(2\Theta_\triangle)$，与 (4) 合起来得等号。没有要求三角晶格与任一正方胞公度。

从而 Hedenmalm 式 (7.1.2) 的**指数 2** 情形给出条件值 $1/(1-\rho_2(\mathbb C))=\Theta_\triangle$。固定**整函数**类也取同一最小值，因为上面的下界对任意逐盘选态成立，而固定三角整态已达上界。这里不能改成固定多项式：任意固定非零多项式 $P$ 对应的 $u_P=e^{-\pi|z|^2/2}P$ 满足 $\beta_{B_R}(u_P)\sim\pi R^2 I_4(P)/I_2(P)^2\to\infty$，其中 $I_j(P)=\int_{\mathbb C}|u_P|^j$。逐盘多项式问题的次数和系数都允许随 $R$ 改变。其他指数、双曲平面以及近极小态的几何不在此推导中。[Hedenmalm，§7.1](https://arxiv.org/pdf/1602.03358#page=22)

用 Fock 投影将圆盘内部的方块逐个送回磁周期 LLL，另可得逐盘最优比值的有限半径估计 $(\Theta_\triangle^{-1}+C R^{-1/3})^{-1}\le b_R^*\le\Theta_\triangle$。右端来自三角试函数关于磁平移的平均；左端是对所有可逐盘选择的态的一致估计。$R$ 用密度一长度单位，未主张指数最佳。[投影核、边层和误差证明](disk-boundary.md)

## 5. 次级结论与等号边界

**有限零点替换（项目推导）。** 将三角态的整因子 $F_\triangle$ 中有限多个零点 $p_j$（不超过原重数）改为同数目的 $p'_j$，具体取
$$
F=F_\triangle\prod_{j=1}^s\frac{z-p'_j}{z-p_j}.
$$
消去极点后 $F$ 整，所得 LLL 态可非周期。圆盘外该有理因子为 $1+O(|z|^{-1})$，三角态模有界；在任一固定紧集，消去奇点后的态也有界。故对 $k=2,4$，$M_k(R,u)-M_k(R,u_\triangle)=O(R^{-1})$，从而 $\lim\beta_R(u)=\Theta_\triangle$。这个等值计算只用显式态；称其为全类极小态时才依赖 (3)–(4)。单独规定零点不固定可能附加的整个无零因子，故这里明确了改动方式。即便条件下界成立，大圆盘最小值也不能唯一确定每个零点。

## 6. 删除约束的对照测试

把 (1) 按 $j\bmod N$ 合并为有限维线性泛函。弱 LP 保留 $q_0=1$、$q_{-j}=q_j$、$0\le q\le1$、$\sum q=N$。强 LP 加入 $\widehat\mu\ge0$ 的全部线性不等式。强 LP 的解析下界正是 (3)，因为其证明只用归一与双侧正性。在相容的三角超胞 $D=[Na_1,a_2]$ 上，三角态取 $q_{(m,j)}=\mathbf1_{m=0\bmod N}$，给出可行上界。

| 通量 $N$ | 弱 LP | 强 LP | 弱最优解的最小对偶质量 |
|---:|---:|---:|---:|
| 1 | 1.159595267 | 1.159595267 | 1 |
| 2 | 1.159595267 | 1.159595267 | 0 |
| 3 | 1.159595267 | 1.159595267 | 约 0 |
| 4 | 1.053261115 | 1.159595267 | −0.500000 |
| 5 | 1.053223322 | 1.159595267 | −0.447214 |
| 8 | 1.053160865 | 1.159595267 | −0.566942 |

另在六个矩形胞上取真实 LLL 态，用 Landau 规范的波函数直接积分，与 (1) 逐项加总的商核对。两条路径的最大差小于 $10^{-14}$。有限数据为浮点证据，解析下界使用上游证书，未在此重跑手稿 ② 的构造。[复现说明](experiments/README.md) · [脚本](experiments/lll_lp.py) · [实际输出](experiments/lll-results.json)

**下一次复核的三个落点。** 从磁周期规范重导 (1)，检查 (2) 中 $N$ 与对偶格协体积倒数相消；再不引用 (3) 的文字、独立推一次 (4) 后的负数不等式。对后续刚性问题，(3) 给的是 Weyl 权重的支撑条件，从这种权重恢复零点的几何还需要新的论证。
