# G1 文献核查 · 三角格在哪个 LLL 问题上最优？

**2026-11-03，阶段 0.1。** 公开原文支持把三角态给出的 **最小值** 作为研究目标。至少有三种不同的极限问题。Aftalion–Serfaty 讨论增大磁环面时的涡旋位置，Hedenmalm 对每个圆盘重新选一个多项式，Nguyen–Rougerie 则先对固定密度取热力学极限，再取低密度极限。本项目若能证明一个比值下界，不能据此声称已证明所有极小元的零点逐个落在某个三角格上。

## 1. 比值的定义及公开猜想

令 $M_j(u;D)=|D|^{-1}\int_D |u|^j\,dx$，$\beta_D(u)=M_4/M_2^2$。换长度可以把整平面 LLL 写作 $u=e^{-|z|^2/2}f(z)$，$f$ 为整函数。这一 convention 的磁场为 $2$，单通量胞面积为 $\pi$。在单位零点密度坐标中磁场为 $2\pi$、单通量胞面积为 $1$。$M_j$ 用正面积归一，$\beta_D$ 对非零常数倍和一致的坐标伸缩不变。

Hedenmalm 的 Definition 7.1.1、式 (7.1.2) 与 Conjecture 7.1.2 给出一个直接对应的公开猜想。用 $p$ 称原文的指数，以免与 Abrikosov 比值混同。取 $p=2$ 时，
$$
h=\frac{1}{1-\rho_2(\mathbb C)}
 =\liminf_{R\to\infty}\inf_{0\ne f\in\mathbb C[z]}
   \beta_{B_R}(e^{-|z|^2/2}f).
$$
原文在这里所猜的是 $h=\beta_\triangle\simeq1.1596$。其 §6 中常见的 $0.061203$ 是指数 $1$ 的 discrepancy 三角试值。指数 $2$ 的 discrepancy 三角试值是 $1-1/\beta_\triangle\simeq 0.13763$。[Hedenmalm，AJM，§7.1](https://people.kth.se/~haakanh/publications/hed-AJM2020.pdf)

取任一含三角态的整平面可容许类 $\mathcal A$，定义 $m_{\mathcal A}=\inf_{u\in\mathcal A}\liminf_R\beta_{B_R}(u)$。固定 $R$ 时用泰勒多项式在闭盘上一致逼近 $f$，两个矩连续，非零态分母为正。于是 $h\le m_{\mathcal A}\le\beta_\triangle$。**这是本项目对量词的推导**。结论 $h=\beta_\triangle$ 足以给出固定整态下界。仅知固定整态下界时，反向推理还需控制依赖于 $R$ 的竞争函数。有限总质量的平面 Fock 空间不含周期三角态，故不能用其全空间 $L^2$ 归一化来定义这里的竞争类。

## 2. 环面、超导与旋转气体

| 来源 | 原文结论以及与 G1 的关系 |
|---|---|
| Abrikosov 1957，Kleiner–Roth–Autler 1964 | 前者建立近上临界场的周期涡旋解，后者给出三角周期解的 $\beta\simeq1.16$，优于方格。二者提供物理比较。[Abrikosov](https://jetp.ras.ru/cgi-bin/e/index/e/5/6/p1174?a=list) · [Kleiner–Roth–Autler](https://doi.org/10.1103/PhysRev.133.A1226) |
| Nonnenmacher–Voros；Aftalion–Blanc–Nier；Nier | Nonnenmacher–Voros §3.3.1、Appendix A 在格子态比较 Husimi 密度的 $L^2$ 范数。ABN Theorem 1.4 给 LLL 的一通量 theta 表达与格子最优性。Nier 指出它归于 Montgomery 的最小 theta 函数定理。把一通量胞缩放到面积一，$\beta_\Lambda=\sum_{k\in\Lambda^*} e^{-\pi|k|^2}$。[Nonnenmacher–Voros](https://arxiv.org/abs/chao-dyn/9711016) · [ABN](https://doi.org/10.1016/j.jfa.2006.04.027) · [Nier §§4–5](https://www.numdam.org/article/SEDP_2006-2007____A12_0.pdf) |
| Aftalion–Serfaty 2007 | 单位磁场下大环面面积 $2\pi N$，LLL 维数 $N$、每胞 $N$ 个零点（按重数）。当 $N>1$ 时，一个胞中还可调节内部零点。原文 pp. 6–7、Lemma 4.1、Remark 4.2 把三角试值与一般态最小值的等号留作开放问题，同时另问极小元零点是否几何上渐近三角。在要求格子精确嵌入时，须允许胞与微观格相容。[作者原文](https://math.nyu.edu/~serfaty/glas9.pdf) · [项目藏本](../papers/01_physics_GL/aftalion_serfaty_LLL_abrikosov/paper.md) |
| Sandier–Serfaty；Fournais–Helffer；Fournais–Kachmar | Sandier–Serfaty 的强场研究给出体超导密度渐近。Fournais–Helffer 所解决的 Aftalion–Serfaty 问题是内部 $L^\infty$ 界。Fournais–Kachmar 把体能量主项与 Abrikosov 常数联系起来；常数的存在和它等于三角试值是两件事。书中第 13 章是 *Asymptotics for Solutions*，文献综述与开放问题在其后。[原书目录](https://link.springer.com/book/10.1007/978-0-8176-4550-2) · [Sandier–Serfaty](https://doi.org/10.1137/S0036141002406084) · [Fournais–Helffer](https://arxiv.org/abs/0802.1979) · [Fournais–Kachmar](https://arxiv.org/abs/0909.5451) |
| Kachmar | §1.3–1.4 的 (1.5)–(1.9) 给出可用于本项目的热力学桥梁。在量化磁周期方胞的 LLL 上，极小化 $\int_{Q_R}(\frac12|v|^4-|v|^2)$ 后的单位面积极限为 $E_{\rm Ab}$。固定 $0<b<1$ 的非线性体能量，Neumann、Dirichlet 与磁周期大方胞有共同密度 $g(b)$，且 $g(b)/(1-b)^2\to E_{\rm Ab}$。在任何固定非零 LLL 方向上先优化振幅，单位面积能量恰是 $-1/(2\beta_{Q_R})$。[Kachmar §§1.3–1.4](https://arxiv.org/abs/1507.02775) |
| Aftalion–Blanc–Dalibard；Nguyen–Rougerie | 有陷阱的快速旋转 BEC 具有非均匀包络，边缘格可形变。Nguyen–Rougerie 以均匀气体的热力学、低密度极限定义 Thomas–Fermi 有效系数，式 (1.12) 后明确将它与三角值相等列为开放猜想；Theorem 1.1 给出带该隐式系数的宏观能量和密度。这解释了 BEC 的动机，也规定了恢复物理结论时还要对齐的模型和尺度。[Aftalion–Blanc–Dalibard](https://doi.org/10.1103/PhysRevA.71.023611) · [Nguyen–Rougerie，式 (1.12)](https://arxiv.org/pdf/2201.04418#page=3) |


### Kachmar 公式如何用于圆盘平均（项目推导）

这里给出从已有热力学定理往 G1 走的一步，以说明大环面结果能否控制 Hedenmalm 的量词。换到单位磁场，固定 $0<b<1$。取任意递增半径 $R$ 和相应的整 LLL 态 $u_R$，允许每个盘选不同的函数。缩放幅度使盘上 $M_2=1$，记 $q_R=M_4=\beta_{B_R}$。只需考虑 $q_R$ 沿子列趋于有限 $q$ 的情形。取 $0\le\chi\le1$ 紧支撑于盘，在 $B_{R-\sqrt R}$ 上等于一，$|\nabla\chi|=O(R^{-1/2})$。Cauchy–Schwarz 给出 $M_2$ 在边层的损失至多 $O(\sqrt{q_R}\,R^{-1/4})$。因为 $(-i\nabla-A)^2u_R=u_R$，分部积分给精确的动能恒等式
$$
\int |(-i\nabla-A)(\chi u_R)|^2
=\int \big(\chi^2+|\nabla\chi|^2\big)|u_R|^2.
$$
以 $t_R^2=(1-b)/q_R$ 试探 Kachmar (1.7) 中的非线性能量。负的二次项用前述边层估计，正的四次项用 $\chi^4\le1$。于是 $t_R\chi u_R$ 的单位盘面积能量至多 $-(1-b)^2/(2q_R)+o_b(1)$。

将试探函数零延拓到平面，用边长 $L$ 的方块划分。每个与盘相交的方块均给下界 $e^N(b,L)$（这里上标 $N$ 指 Neumann），平移方块只差一次磁规范变换。固定 $L$ 时相交方块个数为 $|B_R|/L^2+O(R/L+1)$。先令 $R\to\infty$、再令 $L\to\infty$ 并用 (1.8)，得到 $g(b)\le-(1-b)^2/(2q)$。最后令 $b\uparrow1$，应用 (1.9)，得到 $E_{\rm Ab}\le-1/(2q)$。因此，只要有限通量方胞的**一致下界**能推出 $E_{\rm Ab}\ge-1/(2\beta_\triangle)$，所有这些圆盘序列都满足 $q\ge\beta_\triangle$。反过来，取三角态并以多项式在每个闭盘上任意精度逼近，给出 $h\le\beta_\triangle$。上述论证不要求每个方胞可由完整三角原胞铺满。所用已知输入仅为 Kachmar (1.6)、(1.8)、(1.9)，这是本项目对这些定理的应用，不是原文已识别了常数。[Kachmar 原文](https://arxiv.org/pdf/1507.02775)

## 3. 与候选证明最接近的既有工作

- **有限环面的四次范数已有精确展开。** Nier Proposition 5.5 在 $N=\ell^2$ 个通量的超胞把四次范数展开为 Gaussian 加权的磁平移自相关模方。Proposition 6.1 计算三角态的约束 Hessian，Corollaire 6.2 陈述固定三角形状的局部极小性。该文对符号 (6.1) 诉诸数值，§7(e) 说明怎样使验证严格化，§7(g) 仍把全局最小值列为开放。重新使用有限 Weyl 算子时须注明这个来源。[Nier，Propositions 5.5、6.1 与 §7(e,g)](https://www.numdam.org/article/SEDP_2006-2007____A12_0.pdf)
- Germain–Schwinte–Thomann 的 Proposition 2.1 给磁周期空间及零点数；§5 的稳定性分析针对 LLL 演化及单周期扰动。应区分动力学线性稳定、能量局部极小、全局最小值三个结论。Leblé 的局部最优性针对三角晶体的点间作用，改变 LLL 零点时的四次范数还需通过函数密度计算。[Germain–Schwinte–Thomann，JEP 2025](https://jep.centre-mersenne.org/articles/10.5802/jep.298/) · [Leblé](https://arxiv.org/abs/2511.03353)
- Bétermin–Faulhuber–Steinerberger 的格子极化定理及 Appendix A.1 用偶整数抽样密度处的 Gaussian theta 和给出 Gabor frame 谱界。Strohmer–Beaver 比较一个固定窗口在不同格上的采样条件数。Nicola–Tilli 优化指定面积观测集捕获的 Gaussian-STFT 能量。Lieb 在 $p>2$ 控制有限 $L^2$ 信号的模糊函数 $L^p$ **上**界。这些结论可提供 Fourier 表示或必要条件，均不直接给出体平均 $\beta$ 的下界。[Bétermin–Faulhuber–Steinerberger，Appendix A.1](https://www.cambridge.org/core/journals/forum-of-mathematics-pi/article/variational-principle-for-gaussian-lattice-sums/32BFCFF6F2378F378ECCB25388A7C060) · [Nicola–Tilli](https://arxiv.org/abs/2106.03423) · [Lieb](https://collaborate.princeton.edu/en/publications/integral-bounds-for-radar-ambiguity-functions-and-wigner-distribu/)
- Wennman 给出 planar/tight planar discrepancy 的相等性（以及双曲版本）。其平面 $\rho_{\mathbb C}$ 用模的一次幂，讨论的是两种边界惩罚的差异。Hedenmalm 的物理指数为 $2$，此处需要识别三角最小值。[Wennman](https://arxiv.org/abs/1605.08674)

## 4. 检索范围与用于项目的判断

2026-11-03 复查作者原文、arXiv、期刊站点，并用学术索引补充。使用过的可复查词组包括：

- §1 的量词检索用了 “Abrikosov constant”, “triangular lattice”, “lowest Landau level”, “thermodynamic limit”, “β-exponent planar zero packing”。
- 稳定性与受限类检索用了 “multi-flux cell”, “two flux quanta”, “Nier Hessienne”, “Abrikosov lattice stability”, “Husimi” 与 “Gabor frame bounds”。
- **实际命中的 2026 年 10 月工作。** 10 月 10 日 Hedenmalm–Xie 的两篇预印本研究紧曲面 Green 势的指数矩。他们建立构型的均匀上界、均匀分布及极小元的一阶条件。第二篇 §8 明确把微观三角结构和尖锐胞问题留待以后。这里优化单个 Green 指数矩，Abrikosov 比值则是两个矩之比；两篇均未给本项目的三角值等式。[Uniform Green packing](https://arxiv.org/abs/2610.14990) · [Exponential Green energies，§8](https://arxiv.org/html/2610.15004v1#S8)
- 新文检索使用了 `after:2026-09-01 before:2026-11-04` 与 “Abrikosov” 配 “lowest Landau level” / “universal optimality” / “OpenAI”。提到 universal optimality 的结果须区分 $W$ 与 LLL。已核对的命中里未见 2026-09 后作者发表把平面 $p=2$ 大盘或任意多通量 $\beta$ 识别为三角值的证明。检索记录并非完整引用数据库。10 月上线的 Gabor 论文有 2021 年 arXiv 版本，其模型和时间线都可据原文区分。[Bétermin–Faulhuber–Steinerberger 预印本](https://arxiv.org/abs/2110.06008)

**闸门判定。** 作为截至检索日的前人成果，已核实名义相近的猜想、格子定理、局部结果与热力学常数；未发现一般最小值的公开证明。作为本项目的新增尝试，可以把 Nier 的磁平移展开与手稿 ①/② 的 sharp Gaussian 辅助函数相接。所需假设是该辅助函数的实侧上界、Fourier 正性与三角格插值；只引用点配置普适最优性的结论本身不足以处理一般正测度。手稿 ④ 的 Coulomb 最小值不参与这一推导。证明与证据状态由 [进度页](STATUS.md) 记录。
