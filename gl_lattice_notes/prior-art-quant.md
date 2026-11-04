# G2 · GL 次阶亏损能否给出坏涡旋比例？

核查于 2026-11-03。选定二维凸样品、常外场、零温全局极小元。已有一个显式的涡量提取误差。另一个同阶检验表明，宏观涡量的收敛速率无法单独判定六邻几何。在下列原文中尚未找到把 GL 次阶亏损定量传给有限窗口晶序的定理。

## 1. 选场强与归一化（对应 2.1）

取光滑有界凸域 $\Omega$，固定 $\lambda_\Omega<\lambda<\infty$，令 $h=h_{\rm ex}=\lambda|\log\varepsilon|$，$\varepsilon'= \varepsilon\sqrt h$。这取自 Sandier–Serfaty 的定理 4。在该区间涡旋占据的重合区 $\omega_\lambda$ 有正面积，内部背景常数为 $m_\lambda=1-1/(2\lambda)$。微观坐标 $z=\sqrt h\,(x-x_0)$ 下点密度 $\rho=m_\lambda/(2\pi)$。再令 $y=\sqrt\rho\,z$ 才是讲义 Fourier 章的密度一。$\omega_\lambda$ 外部不使用该密度。定理 5 的有限 $\varepsilon$ 抽样区是经障碍问题确定的 $\omega_{\varepsilon,N}$，$N\in\{\lfloor N_0\rfloor,\lceil N_0\rceil\}$，$N/(h|\omega_\lambda|)\to\rho$。[原论文 §§1.6–1.9，定理 4、5](https://arxiv.org/pdf/1011.4617) · [项目原文转录](../papers/01_physics_GL/sandier_serfaty_2012_GL_to_vortex_lattice/paper.md)

取 $s_\varepsilon=h|\omega_\lambda|$ 及
$$
\delta_{{\rm GL},\varepsilon}
=\frac{G_\varepsilon(u,\mathbf a)-\inf G_\varepsilon}{s_\varepsilon}.
$$
定理 4 的极小值写为 $G_\varepsilon^{N_0}+s_\varepsilon(\min_{\mathcal A_{m_\lambda}} W+\rho\gamma)+o(s_\varepsilon)$，其中 $\gamma$ 是原文 (1.52) 的每涡旋核常数。基线 $G_\varepsilon^{N_0}$ 含 $\pi N_0|\log\varepsilon'|$ 和障碍场能。将该对数直接换成 $|\log\varepsilon|$ 会改变本轮所研究的尺度。上述 $W$ 按原文微观单位面积计。换成密度一后，同密度的单位面积亏损多出因子 $\rho$，自能缩放的加性常数在差中抵消。[原论文 (1.9)、(1.33)–(1.41)、(1.49)–(1.52)](https://arxiv.org/pdf/1011.4617)

对满足原文 (1.47) 与次阶能量上界的序列，将定理 5 的下界与极小值展开相减，沿实现下极限且经验场收敛于 $P$ 的子列得到
$$
\liminf_{\varepsilon\to0}\delta_{{\rm GL},\varepsilon}
\ \geq\ \int W\,dP-\min_{\mathcal A_{m_\lambda}}W .
$$
取相同方窗定义 $W$。这是项目从原文直接推出的**极限**比较。原文的 $P_\varepsilon$ 从重合区按面积选中心，再取吹起电流。只有极限 $P$ 支撑于 admissible 场。在有限样品把电流零延拓，并未构造同背景的中性无限点场。有限 $\varepsilon$ 的 $\int W\,dP_\varepsilon$ 不能直接代入上述公式。[原论文定理 5](https://arxiv.org/pdf/1011.4617) · [讲义的有限窗接口](sections/04_research_handoff.tex)

## 2. 哪些误差已有速率（对应 0.2、2.2）

| 原文 | 实际控制量 | 对这条 GL 线的限制 |
|---|---|---|
| Sandier–Serfaty，定理 5，(1.50) | $1<p<2$，$h\leq\varepsilon^{-\beta}$（$\beta>0$ 充分小）时，$\lVert\mu(u,\mathbf a)-\mu_{\varepsilon,N}\rVert_{W^{-1,p}(\Omega)}\le C_p\sqrt N$。选定的对数场满足条件。除以 $N$ 得宏观误差 $O(N^{-1/2})$。 | (1.49) 与 (1.51) 的次阶余项是每涡旋 $o(1)$，没有给定控制有限窗口 $W$ 的 $\varepsilon$ 模量。[定理和备注 1.8](https://arxiv.org/pdf/1011.4617) |
| Sandier–Serfaty，质量位移论文，定理 1(1)，(1.2) | 无外场项的能量在其假设范围内时，存在有整数权的中心，$\lVert\mu-2\pi\sum d_i\delta_{a_i}\rVert_{(C^{0,1}_0)^*}\le C\sqrt\varepsilon\,G^{(0)}_\varepsilon$。 | 得到下述具体光滑测试误差。符号、重数及匹配仍需处理。[定理 1](https://arxiv.org/pdf/1011.4616) |
| Contreras–Jerrard，定理 1.1、命题 2.1，(2.9)–(2.10) | 在其 (1.2)、(1.3) 条件下，给定 $N$ 的约束类中构造局部极小元，并以离散相互作用 $H_\varepsilon^N$ 定位。其受限近极小点的相互距离至少为 $c h^{-1/2}$。 | 假设包含先验定位与固定涡数。论文第 6 页明确把全局极小元的推广留待研究。间距下界距离六个格邻的匹配还有一步。[原论文](https://arxiv.org/pdf/1911.06914) |
| Rota Nodari–Serfaty，定理 3、4 及 §1.4 | 给二维 Coulomb 点能量极小元的内部均布、数目偏差及分离估计。 | §1.4 将 GL 上的类似均布列为可能的推广。该文的有限点哈密顿量与有限 $\varepsilon$ 的 GL 场能有别。[原论文，第 11 页](https://arxiv.org/pdf/1307.3363#page=11) |
| Correggi–Kachmar，定理 1.5、备注 1.6、1.9 | 外场 $b\varepsilon^{-2}$，$b$ 在充分小的正区间内，先取 $\varepsilon\to0$，再考察 $b\downarrow0$。对正度数涡旋球的加权测度，Lipschitz 对偶误差为 $r(b)+o_\varepsilon(1)$。$r(b)$ 明列于 (1.16)，包括有效体能项。 | 场强不同。舍弃了坏胞，单球内可有多个零点。坏胞的提取判据不是六邻几何。[arXiv v1 定理与备注](https://arxiv.org/html/2508.11299v1#S1.SS4) · [2026 年期刊版](https://doi.org/10.4171/AIHPC/181) |
| Correggi–Rougerie，旋转 BEC | 在强耦合 Thomas–Fermi 极限中得到非匀质涡密度。 | 外势、能量及抽样背景都不同于这里的定密度 GL 体区。[原论文](https://arxiv.org/abs/1205.2346) |

**光滑涡量测试的显式误差（项目推导）。** 记 $G^{(0)}_\varepsilon$ 为质量位移论文的无外场项能量。用 $|\operatorname{curl}\mathbf a|^2\le 2|\operatorname{curl}\mathbf a-h|^2+2h^2$ 得 $G^{(0)}_\varepsilon\le 2G_\varepsilon+|\Omega|h^2$。比较态 $(u,\mathbf a)=(1,0)$ 给出 $\inf G_\varepsilon\le|\Omega|h^2/2$，故 $\delta_{{\rm GL},\varepsilon}=O(1)$ 时 $G^{(0)}_\varepsilon=O(h^2)$，也就满足定理 1 的小幂能量上界。令 $\varphi\in C_c^1(B_R)$ 固定，$\operatorname{dist}(x,\partial\Omega)>R/\sqrt h$。以 $\varphi(\sqrt h(\cdot-x))$ 测试 (1.2) 得
$$
\left|\int_\Omega\varphi(\sqrt h(t-x))\,
 d\!\left(\mu-2\pi\sum_i d_i\delta_{a_i}\right)(t)\right|
\le C_\varphi \sqrt\varepsilon\,h^{5/2}.
$$
右端在所选场强下趋零，对这些中心一致。这里连同整数绕数一起测试，若将指标换为“六个邻居”，Lipschitz 对偶估计没有相应结论。[质量位移论文 (1.1)–(1.2)](https://arxiv.org/pdf/1011.4616)

**同阶反例（项目推导）。** 在单位平坦环面把每个边长 $\ell=1/m$ 的方格中心放一点，$N=m^2$，$\nu=N^{-1}\sum_i\delta_{a_i}$。对 $1<p<2$ 令 $q=p/(p-1)>2$。逐胞 Morrey 不等式给
$$
|\varphi(a_i)-\bar\varphi_{Q_i}|
\le C_q\ell^{1-2/q}\|\nabla\varphi\|_{L^q(Q_i)} .
$$
乘 $\ell^2$ 后求和，用 Hölder 及 $N=\ell^{-2}$ 得 $\|\nu-dx\|_{W^{-1,p}}\le C_p\ell=C_pN^{-1/2}$。每点恰有四个最近邻。故与 (1.50) 同阶的宏观收敛容许全体点都不呈局部六角序。该点集检验的是对弱估计的推理。没有主张它来自 GL 极小元。

## 3. 留给下一步的有限窗引理（对应 2.2–2.3）

固定光滑体区 $D\Subset\operatorname{int}\omega_\lambda$ 和容差 $0<\tau<0.04$。在密度一坐标，将正单位涡旋中心 $p$ 的六个候选邻居与某一共同转角的六个理想向量匹配，容许误差 $\tau\ell_\triangle$。还要求 $B_{1.3\ell_\triangle}(p)$ 内没有其余中心。失败记坏。观察中心在 $D$，邻域可超过 $D$，但须留在样品内。若有非单位或丢失的绕数，须按绝对度数计入异常分子与分母，不能以删点缩小坏比例。以下只登记要证的估计。

1. **单元能量比较。** 取整数 $n_\varepsilon$ 使 $1\ll n_\varepsilon\ll\sqrt h$，在 $y$ 坐标以 $n_\varepsilon\Lambda_\triangle$ 的基本胞铺入 $D$。每胞经边层修正成恰 $n_\varepsilon^2$ 个互异点的中性周期配置。记 $\bar\Delta$ 为这些胞相对同胞三角阵列的 $W$ 单位面积差按面积加权的均值。所需下界是原始 $G_\varepsilon$ 对障碍基线、涡旋核、全重合区的最低 $W$ 和保留胞的额外 $W$ 的同时比较，误差不超过 $s_\varepsilon e_\varepsilon^-$。还需同一基线的试探态上界，误差不超过 $s_\varepsilon e_\varepsilon^+$。二者相减将给出
   $$
   \delta_{{\rm GL},\varepsilon}\ge
   a_\varepsilon\bar\Delta-(e_\varepsilon^-+e_\varepsilon^+),
   \qquad a_\varepsilon=\rho\,|D_{\rm cells}|/|\omega_\lambda|,
   $$
   其中 $D_{\rm cells}$ 是覆盖胞在原坐标的并。目标是 $|D_{\rm cells}|\to |D|$，并给 $e^\pm_\varepsilon$ 显式趋零速率。真实有限背景与 $\rho$ 的差、边界屏蔽、未覆盖区域的最低能量都要在同一误差中支付。目前仅有第 1 节对子列极限的比较。
2. **粒子匹配。** 需用显式 $b_\varepsilon$ 控制加权异常涡数（度数、多重核心、未覆盖中心及筛选边层），以及保留中心在容差 $\tau$ 内的双向匹配。这样按面积加权的完整胞才能还原 $D$ 内按涡旋抽样的比例。光滑测试的 $\sqrt\varepsilon\,h^{5/2}$ 可用于平滑读出，不能作为整个 $b_\varepsilon$。若比较增长窗口，还须匹配半径、方胞边层厚度和容差的依赖。
### 3.1 接入已冻结的 W-v1

**条件与单位。** 假设手稿 ②/④ 的主定理成立，并按 W-v1 使用 ① 定理 1.2、命题 6.4 的符号余量、② 引理 8.2 及附录 B 的相关引理、④ 定理 1.1。对密度一的规范周期场，或 W-v1 指定的简单、平稳、强度一且平均能量有限的容许场律，取方窗、先挖孔的半 Dirichlet 对数能量 $W_K$。同规范三角值的单位面积亏损满足
$$
\Delta W_K\ge C_{\rm GL} M,\qquad
C_{\rm GL}=\tfrac{\pi}{2}\int_1^2 c_\alpha(1)\,d\alpha/\alpha,\qquad
M=\mathbb E^0\!\sum_{y\ne0}(1-|y|^2/a^2)_+^2,\quad a=\ell_\triangle .
$$
$\mathbb E^0$ 按 Palm 分布抽取粒子根。一个规范周期胞先作均匀随机平移，Palm 根就在胞内粒子中等概率选取。这里的半场能系数为 ② 完整场规范的一半，密度 $\rho$ 的换算已在 $a_\varepsilon$ 中支付。GL 的有限样品或面积抽样的原始 $P_\varepsilon$ 均不能直接代入。零亏损的合格平稳场律，其点配置是三角格 Haar 随机平移与取向混合。这个识别发生在极限点律上。[冻结接口 W-v1](../fourier_stability_proposal/STATUS.md#共享接口) · [假设与极限次序](../fourier_stability_proposal/W-stability.md)

**从一组筛选胞到一个 Palm 根。** 假设上述第 1、2 步能完成。以胞面积为权混合各规范周期场的均匀平移律，得到一个简单平稳律。各胞均为密度一，其能量均值为 $\bar\Delta$，Palm 混合权重也正好是各胞粒数占比。给整组胞选同一个 $q$，使得
$$
0<q<q_0,\qquad
q\ \ge\ \frac{\delta_{{\rm GL},\varepsilon}+r_\varepsilon}
                 {a_\varepsilon C_{\rm GL}},\qquad r_\varepsilon=e_\varepsilon^-+e_\varepsilon^+ .
$$
从比较得到 $\bar\Delta/C_{\rm GL}\le q$。W-v1 对这个混合律直接给失败比例，无需把每个胞的亏损都假设为 $O(q)$，也无需把不同半径的胞窗用 Jensen 换成一个公共窗。若只保留一个子集的胞，对其余部分必须按粒子权补入异常比例。面积小本身不足以控制原样品丢失的涡数。

**六近邻。** 对周期混合的 Palm 根，半径 $a\sqrt{1-q^{1/3}}(1+q^{1/6})$ 内恰有六邻，六个相对向量的位置误差至多 $Ka q^{1/6}$，失败比例至多 $Kq^{1/6}$。本节预先登记的固定排除半径 $1.3a$ 比该半径大，需再查环带。对通过此六邻测试的根，任一额外点若位于测试半径与 $1.4a$ 之间，取与其方向最接近的理想六邻，角距至多 $\pi/6$。余弦定理给它与对应实际邻居的距离小于 $0.8a$（取 $q$ 足够小，测试半径大于 $0.9a$，且 $Ka q^{1/6}<0.04a$）。每个这样的短对在 $M$ 中有至少 $(1-0.8^2)^2$ 的贡献，故单位面积短对的期望数为 $O(q)$。通过测试的根与所有其他点距离至少 $0.9a$，从而每一短对只可能影响 $O(1)$ 个这样的根（在固定半径圆盘内作填充计数）。根据 Campbell 公式，单位密度下这也只增加 $O(q)$ 的 Palm 失败比例。这样给 $1.3a$ 留出了 $0.1a$ 的匹配余量。

假如第 2 步已控制原样品与筛选胞之间双向、保重数的匹配，微观坐标中单点误差至多 $s_{\rm match}$，再要求 $Ka q^{1/6}+2s_{\rm match}\le\tau a$ 并将跨界或匹配失败的粒子权计入 $b_\varepsilon$。则原 GL 的固定容差六邻失败比例至多 $K' q^{1/6}+b_\varepsilon$。$q$ 的小量阈值和匹配误差均应与所选 $\tau$ 比较。

**增长窗。** 在同一周期混合律上，W-v1 的半径为
$$
L(q)=a\sqrt{\lfloor q^{-1/12}\rfloor+1/2}.
$$
相对某一旋转三角片的双向 Hausdorff 误差至多 $Ka q^{1/12}$，Palm 失败比例至多 $Kq^{1/12}$。在样品 $x$ 坐标中的半径是 $L(q)/\sqrt{\rho h}$，长度误差亦须除以 $\sqrt{\rho h}$。恢复 SI 长度单位时，两者再乘 London 穿透深度 $\lambda_{\rm L}$。接回有限样品时应令 $L(q)\ll n_\varepsilon$，并用 $b_\varepsilon(L)$ 控制距样品或屏蔽边层太近、整窗匹配失败或窗沿点跨越的**粒子**比例。内部匹配须覆盖整个窗及边缘余量，位置误差要小于所报容差。若要保留 $O(aq^{1/12})$ 的窗误差，要求 $s_{\rm match}=O(aq^{1/12})$。这里 $L(q)$ 量级是 $q^{-1/24}$。允许把 $q$ 取大，例如同时要求 $q\ge n_\varepsilon^{-12}$ 可保证 $L(q)=O(a\sqrt{n_\varepsilon})$。具备这些控制时原样品的失败比例才有 $Kq^{1/12}+b_\varepsilon(L)$ 的界。[W-v1 §4](../fourier_stability_proposal/W-stability.md)

本轮已得到周期或合格平稳输入上的两种指数。第 1 步的 $r_\varepsilon$ 和第 2 步的 $b_\varepsilon(L)$ 尚无显式趋零速率，即使对 $\delta_{{\rm GL},\varepsilon}=0$ 的精确 GL 极小元，也仍未给出关于 $\varepsilon$ 的坏点幂率。

## 4. 搜索范围与证明状态

实际检索了原论文题名及其“quantitative crystallization”“vortex lattice”“equidistribution/local charge balance”“intervortex distance”“bad vortices”“error estimates”等组合，并以“after:2026-09-01”配合“OpenAI / Sandier Serfaty / bad vortex”检索新稿。逐条复核了上表与问题最接近的原文。本轮没有找到对选定全局极小元给出显式六邻坏比例的结果。公开索引、近期引文的覆盖有限。

已发表定理及出处列在前两节。极限比较、光滑测试与正方格反例是项目推导，由 GPT 核对。其论证不调用手稿 ②/④。G2 的有限窗引理、坏比例和增长窗口仍待证明，独立非 GPT 复核与作者本人复述均未完成。
