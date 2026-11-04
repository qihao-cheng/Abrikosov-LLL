# 与 Livshyts 讨论的提纲与本人复述清单

本页供作者准备会面。研究状态统一看 [STATUS.md](STATUS.md)。下列复选框只有作者本人能勾选；空框表示尚未记录自我确认。组会前只选已经勾选、能脱稿重建的部分。

## A short opening in English

> I am studying the positive-length Voronoi edges of spherical logarithmic near-minimizers. I found a short conditional deduction from Kitamura’s Gaussian profile comparison and Gruber’s packing theorem. The step connecting them shows that an energy gap of $o(N)$ allows only $o(N)$ pairs below any fixed subcontact distance. After discarding their endpoints one also has to check what happens to the original cells when the sites are restored. This is an AI-assisted argument, and the sharp Gaussian input has not been independently verified here. I would like your view on whether a quantitative version of this corollary is attainable.

可按三步选讲。先说明短点对为何会让补偿对数积分严格超出格子值，再给出删点后达到 Gruber 填充密度的计算，最后说明放回删点为何只会破坏少量好胞。原来的场论证明另需区分面积抽样和粒子抽样。$N=1024$ 的两组驻点只能作示例，其极小性未经认证。[原文与假设](prior-art-fekete.md)

## 三个讨论问题

1. *How would you compare the novelty and potential impact of local crystallization for spherical logarithmic Fekete near-minimizers (A) with the nonperiodic lowest-Landau-level Abrikosov problem (G1)? Which deserves priority?* [方向 A](sphere-fekete.md) · [GL 线的独立研究记录](../gl_lattice_notes/lll-test.md)
2. *For quantitative stability of the renormalized energy, would you pursue the Gaussian heat comparison and law-preserving screening, or try to extract a stronger cellwise deficit from the Voronoi argument of manuscript ④?* 针对球面对数势还可以比较直接 Gaussian 补偿路线，它对场能接口依赖较少。[W 接口](W-stability.md)
3. *When would it be appropriate to contact Böröczky about packing stability and Serfaty or Leblé about stationary Coulomb fields? Would a short statement of the exact near-minimizer and Palm hypotheses be a good first contact?*

## 我已读懂，能够复述

勾选标准：合上笔记，说明假设、关键一步和不能推出什么，并讲清证据出处。“已做 AI 复算”不能替作者勾选。

- [ ] **W 的规范。** 我能从热核变量推出完整场、GL 半场、标量有序对三个系数，解释为什么只逼近最小值不够。[W 证明](W-stability.md)
- [ ] **平稳等号。** 我能从 Palm 意义下的零短距代价推出随机平移的旋转三角格子，并说明为何允许不同遍历分量有不同取向。
- [ ] **球面桥梁。** 我能说明删去北极点后为何取 $n=N-1$、如何由面积标签转为按点计数，以及六个 Voronoi 边的保护间隙。[球面推导](sphere-fekete.md)
- [ ] **球面直接证明。** 我能写出 $b_N(\alpha)$、对数自项、端点下界，以及从对数精确极小点到 Riesz 上界需要用到的额外分离定理。
- [ ] **数值与低温范围。** 我能区分数值驻点与全局 Fekete 点，及均匀环面的热预算与有限陷阱内指定位置的概率界。[实验](experiments/sphere/README.md) · [OCP](prior-art-ocp.md)
- [ ] **松弛恒等式与双截断。** 我能解释为何要保留前向峰、先固定 \(r\) 再让较小的 \(\eta\downarrow0\)，以及为何只取实现下能量的序列。[推导 §§1–3](derivations.md)
- [ ] **能量到填充。** 我能从有序近点对数推出最多删去多少点，并算出保留圆盘的相对密度。[推导 §5](derivations.md)
- [ ] **三档频带。** 我能区分远离 \(\mathcal N\) 的线性上界、真壳层的总强度与 RMS，以及假壳层的一般上界。也能解释卫星峰的单点强度为什么要乘二才是整个频带质量。[证书复核 §4](certificate-audit.md) · [真壳层结果](true-shells.md)
- [ ] **第 40 壳层的反例。** 我能解释为什么有限窗对单个圆周的质量为零，但极限测度可以有质量 \(2p\)，以及界面为何不贡献体能量。[反例](experiments/false-shell-example.md)
- [ ] **截断 Voronoi 胞元。** 我能画出两个闭圆帽相切的等边构型，从面积差推导 \(D(\eta)\ge c_0\eta\)。[几何复核](geometry-audit.md)
- [ ] **增长窗口。** 我能解释共享边怎样比较两个局部坐标系、误差为何累积到 \(l^2\eta\)、反向覆盖怎样使用半整数窗口半径。[窗口证明](windows.md)
- [ ] **证书归一化。** 我能从 \(F_i,J_i,G,D\) 算出两个物理松弛，从二维 Fourier 变换重建 \(\alpha^{-1}\) 因子。[归一化复核](certificate-audit.md)
- [ ] **经典结果覆盖面。** 我能分别陈述 Gruber 的定性填充结果、Fejes Tóth 二次矩版本的输入，以及 Caglioti–Golse–Iacobelli 的小形变假设。[文献核查](prior-art.md)
- [ ] **受限类的线性上界。** 我能解释击中固定假壳层的 Bravais 格子为何付出正能量间隙，以及为何不能用同一论证覆盖一般点集。[受限类证明](linear-band.md)

物理表述只谈固定尺度的点中心散射渐近估计。取向分布、磁形状因子、仪器分辨率与可用的有限尺寸常数都关系到 SANS 的定量比较。
