---
title: "研究想法：三角格子能量 LP 界的 Fourier 型稳定性（粉末衍射环）"
---

> 本文件只讲**想法本身**：数学表述、证明路线、技术障碍、物理推论、数值计划。项目现状、文件导航和待办见 [README.md](<README.md>)。
> 状态标记：**[已核实]** 已对照原文或程序检查；**[推测]** 合理但未检查；**[待证]** 需要证明的命题。
> 最后更新：2026-11-03。

---

## 1. 一句话

OpenAI 手稿 ① 用一个 Fourier 证书 $f_\alpha$ 证明了：三角格子 $A$ 对所有完全单调势是能量最小的。证明里的能量恒等式是**精确的**，它把"能量超出最小值的部分"写成**两个非负松弛项之和**：一项在实空间（配对分布），一项在 $k$ 空间（结构因子）。因此，**能量接近最小 ⇒ 配对距离集中在格点壳层附近，且径向结构因子集中在倒格子壳层附近**。后者在物理上就是**粉末衍射（Debye–Scherrer）环**。我们要把这句话变成定量定理，并推到 GL 涡旋、Yukawa 系统等物理模型上。

## 2. 记号与已知结果

- $b=\sqrt3/2$；$A=b^{-1/2}\{m(1,0)+n(1/2,b)\}$ 是 covolume 为 1 的三角格子。$A^*$ 是 $A$ 旋转 $90^\circ$，所以两者的长度集合相同。**[已核实，手稿 ①]**
- 壳层坐标 $s(x)=b|x|^2$。格点的 $s$ 值恰好是 $\{m^2+mn+n^2\}=\{0,1,3,4,7,9,12,13,\dots\}$。**[已核实]**
- Gaussian 核 $k_\alpha(x)=e^{-\pi\alpha|x|^2}$。
- **证书**（手稿 ① 的 Thm 1.2）：对每个 $\alpha>0$，存在径向 Schwartz 函数 $f_\alpha$，满足
  $$f_\alpha\le k_\alpha,\qquad \widehat f_\alpha\ge0,\qquad f_\alpha=k_\alpha\ \text{on }A\setminus\{0\},\qquad \widehat f_\alpha=0\ \text{on }A^*\setminus\{0\}.$$
- 配置 $C\subset\mathbb R^2$ 局部有限，且中心圆盘密度为 1。记 $C_R=C\cap B_R$，$N_R=\#C_R$，$M_R(\xi)=\sum_{x\in C_R}e^{2\pi i x\cdot\xi}$。
- **两个经验测度**（物理对应写在括号里）：
  $$\nu_R=\frac1{N_R}\sum_{x\neq y\in C_R}\delta_{x-y}\quad(\approx\rho\,g(r)\,\mathrm d^2r，\text{配对分布}),\qquad
  \sigma_R(\mathrm d\xi)=\frac1{N_R}|M_R(\xi)|^2\,\mathrm d\xi\quad(\approx S(\xi)\,\mathrm d\xi，\text{结构因子}).$$
- 下能量 $E_\alpha(C)=\liminf_R\frac1{N_R}\sum_{x\ne y\in C_R}k_\alpha(x-y)$。格子的值为 $E_\alpha(A)=\widehat f_\alpha(0)-f_\alpha(0)$（Poisson 求和）。

## 3. 核心恒等式与松弛不等式

**有限恒等式**（只用到 Fourier 反演；对角项贡献 $N_Rf(0)$）：
$$\frac1{N_R}\sum_{x\ne y\in C_R}k_\alpha(x-y)=\int(k_\alpha-f_\alpha)\,\mathrm d\nu_R+\int\widehat f_\alpha\,\mathrm d\sigma_R-f_\alpha(0).$$

把 $k$ 空间的积分在 $|\xi|=\varepsilon$ 处切开，并用手稿 ① 第 2 节的密度引理 $\liminf_R\sigma_R(B_\varepsilon)\ge1$，令 $\omega_\alpha(\varepsilon)=\widehat f_\alpha(0)-\min_{|\xi|\le\varepsilon}\widehat f_\alpha=O(\varepsilon^2)$。

**松弛不等式** **[待证，但应是直接推论]**：设 $\delta=E_\alpha(C)-E_\alpha(A)\ge0$，取一列 $R_j\to\infty$ 实现 $E_\alpha(C)$ 的 liminf，则
$$\limsup_j\Big[\underbrace{\int(k_\alpha-f_\alpha)\,\mathrm d\nu_{R_j}}_{\text{实空间松弛}}+\underbrace{\int_{|\xi|>\varepsilon}\widehat f_\alpha\,\mathrm d\sigma_{R_j}}_{k\text{ 空间松弛}}\Big]\le\delta+\omega_\alpha(\varepsilon).$$

两个被积函数都非负，所以**每一项都被 $\delta$ 控制**。手稿 ① 只用"$\ge0$"得到了最优性；我们要用的是"能量接近最优 ⇒ 松弛项小"。

**对一般完全单调势 $g$ 的推广**：由 Bernstein 定理，$g(t)=\int e^{-\pi\alpha t}\,\mathrm d\mu(\alpha)$，于是 $E_g(C)-E_g(A)\ge\int\big(E_\alpha(C)-E_\alpha(A)\big)\mathrm d\mu(\alpha)$（用 Fatou 引理）。因此对 $g$ 接近最优 ⇒ 对 $\mu$-大多数的 $\alpha$ 接近最优。**[推测，需要处理 liminf 序列依赖 $\alpha$ 的问题]**

## 4. 目标定理

### 定理 A（粉末衍射环，定量版）**[待证]**

需要先证明两个关于证书的引理。

- **引理 P（严格正性）**：$\widehat f_\alpha>0$ 且 $k_\alpha-f_\alpha>0$ 在节点壳层以外处处成立，即在 $s\notin N\cup\{0\}$ 处（$N$ 的定义见 §5）。
- **引理 Q（零点处的定量非退化性，即 BRR Lemma 2.2 的 2D 能量版）**：对 $s\le S$，
  $$\widehat f_\alpha(\xi)\ \ge\ c_\alpha(S)\,\operatorname{dist}(s(\xi),N)^2,\qquad (k_\alpha-f_\alpha)(x)\ \ge\ c'_\alpha(S)\,\operatorname{dist}(s(x),N)^2 .$$

结论：若 $E_\alpha(C)\le E_\alpha(A)+\delta$，则
$$\limsup_j\int_{\varepsilon<|\xi|,\ s(\xi)\le S}\operatorname{dist}(s(\xi),N)^2\,\mathrm d\sigma_{R_j}\ \le\ \frac{\delta+\omega_\alpha(\varepsilon)}{c_\alpha(S)},$$
实空间的 $\nu$ 也有同样形式的界。直观地说，在 $s\le S$ 的范围内，衍射强度集中在宽度为 $O(\sqrt\delta)$ 的环上，配对距离集中在宽度为 $O(\sqrt\delta)$ 的壳层上。

**坦白评估**：有了引理 P 和 Q，定理 A 几乎立即成立。**真正的工作量在三处**：(i) 引理 Q 的显式常数要从数值证书中提取（区间算术，或手稿的 Bernstein 系数界）；(ii) 处理假壳层（§5）；(iii) 推到定理 B 和定理 C。单独一个定理 A 可能不够撑起一篇强文章，要和 B 或 C 组合。

### 定理 B（局部三角序，对应 BRR 的"窗口"定理）**[待证]**

若 $\delta$ 很小，那么在尺度为 $R_\delta\to\infty$ 的窗口里，除去比例为 $o(1)$ 的点之外，大多数点的邻域在 Hausdorff 距离 $O(\delta^{\beta})$ 内接近一块旋转过的三角格子。

证明路线仿照 BRR §3–4：
1. 由 $\nu$ 的界得知，短程（$s<40$）落在"错误距离"上的点对很少；
2. 去掉少数坏点后，剩下的点的近邻距离都接近 $s\in\{1,3,4,7,\dots\}$；
3. 用 2D 初等几何的刚性论证（比 $E_8$ 简单得多），推出局部接近三角格子。

注意：Gaussian 是有界势，点可以重叠，所以要单独排除近距离点对。好在 $s$ 接近 0 的区域不在 $N$ 里，$k-f$ 在那里严格为正，近距离点对会受到惩罚。

**必须接受的限制**：BRR 的 Example 1.8 说明近最优配置可以是**多晶**，所以只能得到"局部单晶、整体可能多晶"的结论。这正好和 $k$ 空间里"环而不是点"的结论一致。

### 定理 C（物理推论）

- **C1：London 涡旋与 2D Yukawa 系统（不需要 Coulomb 极限）。**
  - $K_0(\sqrt t)=\int_0^\infty e^{-\sqrt t\cosh u}\,\mathrm du$。由于 $e^{-a\sqrt t}$ 是完全单调的（完全单调函数复合 Bernstein 函数），$K_0(\sqrt t)$ 也是完全单调的；同理 Yukawa 势 $e^{-\kappa\sqrt t}/\sqrt t$ 也是。**[推测，标准事实，需写出证明]**
  - 所以 London 模型下的涡旋相互作用 $\propto K_0(r/\lambda)$，以及胶体、尘埃等离子体中的 Yukawa 相互作用，都在手稿 ① 的定理范围内。
  - **"它们的最优构型是三角格子"这一点可能已有人指出**（Callens 的仓库把 Yukawa 和薄膜涡旋列为 Tier C），但**稳定性版本是新的**。物理含义：近最优的涡旋物质，其小角中子散射（SANS）图样必为三角格子的衍射环，且环宽由能量超出量控制。这是可以直接和实验对照的预言。
- **C2：Coulomb / GL 重整化能量 $W$（$\kappa\to\infty$，$H_{c1}$ 附近）。** 要把稳定性沿 Petrache–Serfaty 2019 的极限论证传递过去，或者用手稿 ④ 的 Voronoi 方法另做。难度较高，放在第二阶段。
- **C3（推测）：长波涨落。** 松弛不等式里还有一个低频项 $\int_{|\xi|\le\varepsilon}\widehat f\,\mathrm d\sigma_R-\widehat f(0)$。它是否能推出"近最优 ⇒ 近似超均匀（hyperuniform）"？目前不清楚，需要细看前向散射峰怎样处理。**[推测]**

## 5. 关键技术障碍：假壳层 **[已核实]**

- 手稿 ① 的插值节点是
  $$N=\{n>0:\ n\bmod 36\in I\},\qquad I=\{0,1,3,4,7,9,12,13,16,19,21,25,27,28,31\},$$
  它的插值方程（原文 (10)）对**所有** $n\in N$ 规定 $f_\alpha$ 与 $k_\alpha$ 的值和导数都相等，并规定 $\widehat f_\alpha$ 的值和导数都为零。
- $N$ 严格包含格子壳层。程序验证的多余节点是 $s=$ **40, 45, 55, 72, 85, 88, 99, 115, 120, 135, 136, 145, 153, 160, 165, …**。
- 后果：在假壳层上 $k_\alpha-f_\alpha$ 和 $\widehat f_\alpha$ 都有二重零点，LP 完全不惩罚落在假壳层上的配对距离或波矢。所有 $\alpha$ 共用同一个 $N$，所以混合 $\alpha$ 也消除不了。
- **这是方法本身的问题，不是这一篇手稿的偶然缺陷**：表示数 $m^2+mn+n^2$ 的集合不是周期的（素数 $p\equiv2\pmod 3$ 必须以偶次幂出现），而任何"周期化超集"的构造都会引入假节点。另一个构造（模 12，见手稿 ① 引用的 companion）同样包含 40 等假节点。**[推测，基于 Sardari 关于"值和导数不唯一决定函数"的结果]**
- **应对策略**（按优先级）：
  1. **用局部刚性绕开**：第一个假壳层 $s=40$ 对应约 6.3 个最近邻距离。定理 B 的局部论证只需要 $s<40$ 的真壳层（1, 3, 4, 7, …）。一旦局部是三角格子，假壳层在晶粒内部自然不会被占据，只可能出现在晶界附近，其贡献由晶界比例控制。
  2. **在定理 A 中如实陈述**：先证明"集中在 $N$ 壳层上"，再结合定理 B 把它细化为"集中在真壳层上，误差由缺陷密度控制"。
  3. **数值检查**：在多晶和含晶界的构型里，测量假壳层上实际有多少权重（见 §7）。
  4. **（难，可能不必要）**：构造一个没有假节点的证书。这需要非周期的插值理论。

## 6. 和已有工作的关系

| 工作 | 做了什么 | 我们的差别 |
|---|---|---|
| BRR 2023（arXiv 2303.07908） | 8 维和 24 维的**填充**稳定性；格子、周期、bin packing 三种情形；只用实空间松弛 | **能量**问题；**2D**；**Fourier 侧**的结构因子；需要处理假壳层 |
| Leblé 2025（arXiv 2511.03353） | 三角格子在**小扰动**下是局部最优的；作者说无法推到全局 | 我们是全局、定量、平均意义下的结论 |
| G. Fejes Tóth | 2D 圆**填充**的稳定性（经典结果） | 能量问题，而且基于 LP 方法 |
| Callens 仓库 | D3：去掉一个点的格子也是最优 ⇒ 逐点唯一性不成立 | 恰好说明必须用平均意义（测度）来表述 |
| Torquato（stealthy hyperuniform） | $S(k)$ 在某区域为零的基态可以是无序的 | 我们的 $\widehat f>0$ 在壳层外**处处**成立，所以能推出晶体序；这是很好的对照 |

## 7. 数值计划（发挥计算背景）

1. **复现证书（课程交付物的一部分）**：
   - 简化版：在 Gaussian 或 Laguerre 基上解 Cohn–Elkies 型的线性规划，在网格上施加约束 $f\le k_\alpha$、$\widehat f\ge0$，对 $\alpha=1,2,4$ 得到近似的 $f_\alpha$。
   - 画出 $k_\alpha-f_\alpha$ 和 $\widehat f_\alpha$ 关于 $s$ 的曲线，**目测假壳层处的二重零点**，估计引理 Q 中的常数 $c_\alpha(S)$。
2. **模拟近最优构型**：
   - 在 2D 周期盒子里对 Gaussian core、Yukawa、$K_0$ 势做低温 MC 或 MD，加退火，得到单晶、多晶和含缺陷的构型。
   - 对每个构型计算 $\delta$、径向 $S(|k|)$、$g(r)$。**数值检验恒等式**：两项松弛之和应当等于 $\delta$。这是一个很强的代码自检。
3. **测量**：环宽与 $\sqrt\delta$ 的标度关系；假壳层上的权重与晶界比例的关系；常数是否远比理论界好（判断理论界是否保守）。
4. **（可选）ML**：用可微优化寻找更好的证书，或寻找使松弛项最小的"对抗"构型，以检验定理的紧性。

## 8. 分阶段计划

| 阶段 | 时间 | 内容 | 产出 |
|---|---|---|---|
| 0 | 至 11 月中 | 精读手稿 ① §1–2、BRR §1–3；写出 §3 恒等式的完整证明 | 讲义初稿 |
| 1 | 至 12/15 | 数值计划第 1 项和第 2 项的初步结果；讲义 = 手稿 ① 的讲解 + 松弛不等式 + 数值图 | **课程交付** |
| 2 | 2027 年 1–3 月 | 引理 P/Q（显式常数），定理 A，定理 C1 | 论文主体 |
| 3 | 之后 | 定理 B（局部刚性 + 假壳层），定理 C2（Coulomb/GL） | 完整论文；可能另写一篇物理文章 |

## 9. 想请老师判断的问题

1. 把实空间松弛和 Fourier 侧松弛结合起来，在凸几何和稳定性文献里是否已有现成框架（例如 Prékopa–Leindler 稳定性里的类似做法）？
2. 假壳层：走"局部刚性"路线是否足够，还是审稿人会要求一个没有假节点的证书？
3. 仅有定理 A + C1，是否够一篇文章？还是必须做出定理 B？
4. 是否、以及何时联系 Böröczky？

## 10. 可以交给其他 agent 的具体任务

- 从手稿 ① 的第 2 节（Energy from Gaussian minorants）完整抄出密度引理和恒等式，核对 §3 的松弛不等式是否严格成立，并写成 LaTeX 证明。
- 在手稿 ① 的第 6 节（sign 证明）里寻找引理 P（严格正性）是否已经隐含，以及有没有可直接用于引理 Q 的显式下界（例如原文中 "$Q_m>.157$" 之类的半格点界）。
- 检查手稿 ②（Universal optimality）的构造是否也有假节点。
- 写一个文献监控清单，定期搜索 arXiv 和 GitHub。
- 实现数值计划第 1 项（Python + mpmath）。
