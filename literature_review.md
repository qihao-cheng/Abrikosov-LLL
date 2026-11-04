---
title: "文献调研：三角格子普适最优性的\"稳定性 / Bragg 峰\"方向"
---

调研日期：2026-11-01。只看了摘要、引言和仓库说明，未精读全文；结论需要在精读后复核。

---

## 一、结论先行

| 候选方向 | 现状 | 判断 |
|---|---|---|
| **能量问题的定量稳定性（2D，三角格子）** | 只在**填充问题**、**8/24 维**、**格子/周期配置**中有先例（Böröczky–Radchenko–Ramos 2023）。**能量问题的稳定性在任何维数都没找到。** | **空白，推荐主攻** |
| 球面 Riesz / log 能量的次阶常数（原"推论 B"） | 2026 年 10 月已有人（Kitamura）用 090 的 Gaussian 结果做完了 d=2,8,24，并有 Lean 检查 | **已被做，放弃** |
| 验证手稿 ① 的正确性 | openai/math 已对 ① 的主定理和 Gaussian minorant 做了 **Lean 形式化**；另有第三方仓库在 Lean 里推了推论 | 正确性风险大幅降低；"重写"仍有讲解价值，但不再是"验证" |
| LLL / Abrikosov（H_c2 附近）超出格子的最优性 | 仍开放，没找到 2020 年后的进展 | 长期方向，难 |

---

## 二、关键文献

### A. 最直接的先例：填充问题的稳定性

**Böröczky, Radchenko, Ramos, *A quantitative stability result for the sphere packing problem in dimensions 8 and 24*** — arXiv [2303.07908](https://arxiv.org/abs/2303.07908)，Crelle 2024。

- 格子情形：密度离最优 ε 的格子，在合适意义下离 E8 / Leech 为 O(ε^{1/2})。
- 周期情形：存在一个很大的"窗口"，在窗口里填充局部看起来就是 E8 / Leech。
- 方法：**直接利用 Viazovska / CKMRV 的 magic function**，再加上关于 E8 和 Leech 的抽象稳定性结果。
- 引言提到 2D 圆填充的稳定性有 G. Fejes Tóth 的经典结果。

**对我们的意义**：这正是"用 magic function 的松弛量控制结构"的思路，但它针对的是**填充、8/24 维、周期配置**。把它搬到**能量问题、2D、一般（非周期）配置**，并用**结构因子**来表述，有三处明显的差异。这是方向成立的最重要依据，同时也意味着创新点必须讲清楚相对它的区别。

相关：Böröczky 等，*Stability of optimal spherical codes*，arXiv [1711.06012](https://arxiv.org/abs/1711.06012)，球面码版本的 LP 稳定性框架。

### B. 090 本身及其周边（2025–2026）

1. **OpenAI 090 手稿 ①–④**（见 [reading_list.md](<reading_list.md>)）。
   - openai/math 的 [lean/docs/090.md](https://github.com/openai/math/blob/main/lean/docs/090.md)：①（普适能量最小、Gaussian minorant 构造）和 ③（圆填充证书）已在 Lean 中形式化。④（Coulomb / Sandier–Serfaty）**不在形式化范围内**。
2. **Leblé, *The hexagonal lattice is universally locally optimal***，arXiv [2511.03353](https://arxiv.org/abs/2511.03353)（2025-11）。
   - 对完全单调势，三角格子在**小的有界扰动下**是局部极小（针对非周期配置）。作者说该方法给不出全局结果。
   - 这是"局部稳定性"的人类工作，与我们想做的"全局、定量、Fourier 型"稳定性是互补的，必须引用并比较。
3. **Callens, triangular-universal-optimality-lean**（[GitHub](https://github.com/xaviercallens/triangular-universal-optimality-lean)，AI 辅助，未经同行评审）。
   - 在 Lean 中推出了 Riesz、任意密度等推论。
   - **重要观察（D3）**：去掉一个点的三角格子同样达到最小值，所以"最小值 ⇒ 三角格子"作为唯一性命题是**错**的。稳定性必须用**平均意义**来表述，比如结构因子、经验场、窗口平均，而不能逐点表述。这和我们的 Bragg 峰表述正好吻合。
   - 还拿实验 skyrmion 晶格数据与下界做了对比，可以作为物理应用的参考。
4. **Kitamura, riesz-energy-spheres**（[GitHub](https://github.com/KitaKen1/riesz-energy-spheres)，2026-10）。
   - 用 090 和 CKMRV 的 Gaussian 结果，声称证明了 Brauchart–Hardin–Saff 猜想 3 和 4 在 d=2,8,24 的情形，以及球冠离散度猜想，并有 Lean 检查。
   - ⇒ 原"推论 B"已被做，放弃。
5. **Faulhuber, Shafkulovska, Zlotnikov, *A note on energy minimization in dimension 2***，arXiv [2306.16266](https://arxiv.org/abs/2306.16266)：三角格子与 honeycomb 及若干周期类的比较。

### C. GL / Coulomb 一侧

1. **Sandier–Serfaty, *From the Ginzburg–Landau model to vortex lattice problems***，arXiv [1011.4617](https://arxiv.org/abs/1011.4617)：W 的定义；在格子范围内三角格子唯一最优；全局问题列为 Conjecture 1。
2. **Petrache–Serfaty, *Crystallization for Coulomb and Riesz interactions as a consequence of the Cohn–Kumar conjecture***，arXiv [1908.09714](https://arxiv.org/abs/1908.09714)：从普适最优性推出 Coulomb 和 Riesz 情形。稳定性能否沿这座桥传递，是我们的第二阶段问题。
3. **Petrache–Serfaty, *Next order asymptotics and renormalized energy for Riesz interactions***，arXiv [1409.7534](https://arxiv.org/abs/1409.7534)。
4. **Armstrong–Serfaty, *Local laws and rigidity for Coulomb gases at any temperature***，arXiv [1906.09848](https://arxiv.org/abs/1906.09848)：局部律和刚性（rigidity），包括零温极小元。这是"把能量控制转化为点计数控制"的现成工具。
5. **Serfaty, *Lectures on Coulomb and Riesz gases***，arXiv [2407.21194](https://arxiv.org/abs/2407.21194)：最新的系统综述，适合作为背景教材。
6. **Bétermin–Sandier**，arXiv [1404.4485](https://arxiv.org/abs/1404.4485)：W 与球面 log 能量的等价。
7. LLL / Abrikosov：Aftalion–Blanc 等，[cond-mat/0508521](https://arxiv.org/abs/cond-mat/0508521)。没找到超出格子范围的新进展。

### D. 物理一侧（结构因子语言）

- **Torquato 等关于 stealthy hyperuniform 基态的工作**（如 Torquato–Zhang–Stillinger, PRX 2015, arXiv [1503.06436](https://arxiv.org/abs/1503.06436)）：直接在 S(k) 上做约束。关键区别在于，那里的势是"k 空间里有紧支撑"，基态可以是无序的。
  - 对比价值：说明"结构因子在某区域为零"本身不足以推出晶体序；我们的结论需要 f̂ 在**倒格点以外处处为正**，这是三角格子特有的刚性。
- **Cohn–de Courcy-Ireland, *The Gaussian core model in high dimensions***，arXiv [1603.09684](https://arxiv.org/abs/1603.09684)；**Cohn–Kumar–Schürmann, *Ground states and formal duality relations in the Gaussian core model***，arXiv [0911.2169](https://arxiv.org/abs/0911.2169)：Gaussian core 模型、能量的 LP 界，以及 ρ ↔ 1/ρ 对偶（即 090 中 α ↔ 1/α 的来源）。

---

## 三、空白在哪里，项目怎么定位

**没有找到的东西**（这正是机会）：

1. 能量问题（而非填充问题）的 LP 型**定量稳定性**，在任何维数都没有。
2. 用**结构因子 / 衍射测度**来表述的稳定性，即"能量接近最小 ⇒ S(k) 的质量集中在倒格点附近"。
3. ~~对一般非周期配置的全局稳定性~~。**更正（精读 BRR 后）**：BRR §5 已通过 bin packing 处理了一般填充，这一点不算新意。新意应收窄为：能量问题、2D、Fourier 侧（径向结构因子，即粉末衍射环）。详见 [00_必读/BRR_2023_阅读要点.md](<00_必读/BRR_2023_阅读要点.md>)，其中还记录了 2D 证书"多余插值节点"（s = 40, 45, 55, …）带来的技术障碍。

**建议的定理形态（草案）**：

> 设 C 是密度为 1 的局部有限配置，g(r²) = e^{-πα r²}（或任一完全单调势）。若 E_g(C) ≤ E_g(A) + ε，则对任意远离倒格子 A* 的 k 区域 U，C 的（窗口平均）结构因子满足 ∫_U S_C ≤ c(U,α)^{-1} · ε；同时实空间的配对分布函数集中在格点距离附近。

推导骨架已经在手稿 ① 的第 2 节里（能量恒等式中两个非负的"松弛项"），需要补上的是：

- (a) 从证书中提取**定量的正性下界**：f̂_α 在远离 A* 处的下界，以及 k_α − f_α 在远离格点处的下界。这一步可以先数值估计，再严格化。
- (b) 处理 k→0 附近的项和 liminf 的技术细节。
- (c) 把"S(k) 的质量集中"翻译成几何结论：与 BRR 的"窗口"结论比较，或用 Armstrong–Serfaty 型局部律。

**第二阶段**：通过 Petrache–Serfaty 的桥或手稿 ④ 的 Voronoi 方法推到 Coulomb / GL，结论是"GL 涡旋的结构因子必然出现三角 Bragg 峰"。

---

## 四、风险与待核事项

1. **BRR 2023 必须精读**：确认他们的方法是否已经隐含了能量版本，或者有后续工作做了能量版本。目前搜索没有找到。
2. **Leblé 2025 必须精读**：了解其方法及"为什么不能全局"的说明。
3. 手稿 ① 的证书是**存在性加区间算术**，f̂_α 在远离 A* 处的定量下界不一定容易提取。需要先做数值实验，看下界有多大。
4. AI 辅助的推论正在快速出现（Callens、Kitamura 都是 2026 年 10 月）。做之前和做的过程中都要定期查 arXiv 和 GitHub，确认没有被抢先。
5. 建议周二向老师说明：方向是"能量 LP 界的 Fourier 型稳定性"，并以 BRR 2023 作为先例来定位创新点。

---

## 五、精读优先级（更新）

1. BRR 2023（arXiv 2303.07908）：**最重要**，看它怎么用 magic function 的松弛量。
2. 手稿 ① 第 1–2 节：能量恒等式。
3. Leblé 2025（arXiv 2511.03353）的引言。
4. Sandier–Serfaty 2012 和 Petrache–Serfaty 2019 的引言。
5. Callens 仓库的 `LIMITATIONS.md` 和 physicist guide。
