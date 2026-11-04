---
title: "第二次审阅：项目定位与下一轮方向（Claude，2026-11-03 下午）"
---

> 本文件是两个后续 agent（Fourier/能量、GL）的**共同背景**。各自的任务清单见：
> - Fourier/能量：[fourier_stability_proposal/NEXT_ROUND_TODO.md](fourier_stability_proposal/NEXT_ROUND_TODO.md)
> - GL：[gl_lattice_notes/NEXT_ROUND_TODO.md](gl_lattice_notes/NEXT_ROUND_TODO.md)
>
> 第一次审阅见 [fourier_stability_proposal/REVIEW_claude_2026-11-03.md](fourier_stability_proposal/REVIEW_claude_2026-11-03.md)。

## 0. 对审阅轮新结果的简评

- **`linear-band.md`**：对单位密度 Bravais 格子及有限扇区混合，假壳层频带质量 $\le K_{\alpha,J}\,\delta$，并由 $s=40$ 两相例子达到线性阶。论证（形状紧性 + Montgomery 严格极小 + 能量间隙 + Poisson 求和）干净可信，但只是受限类；一般非周期配置仍开放。
- **`prior-art.md`**：Gruber 定理 13 已给出近最密圆盘填充的**定性**六近邻结论；G. Fejes Tóth (2001) 有定量矩稳定性，但输入量不同，不能直接替换。结论：本项目几何部分的新意只剩"显式指数 + 增长窗口"。
- **`geometry-audit.md` / `certificate-audit.md`**：修正两个端点细节，指数不变。复核者仍是 GPT；独立非 GPT 审阅与作者本人复述均未完成。
- **`meeting.md`**：自检表全部未勾。

## 1. 对现有项目定位的判断

"最优性之后的稳定性"本身有人在乎（Fusco–Maggi–Pratelli 定量等周，Annals 2008；BRR 的 $E_8$/Leech 稳定性，Crelle），但值得发表通常需要至少一条：
(i) **sharp 指数**；(ii) **新方法**；(iii) **作为引擎推出别的定理**。

现状三条都偏弱：指数 $1/12$ 不 sharp；几何部分基本是经典填充（Gruber/Fejes Tóth）；Fourier 侧是恒等式的直接读出。**单独成文属于中等。**

**它真正的价值是作为工具。** 下一轮应当把现有结果降为"保底层"，并以它为输入去攻更大的问题。

## 2. 全局风险（两个 agent 都必须遵守）

1. **依赖未评审的 AI 预印本。** OpenAI 的四篇（2D Cohn–Elkies sharpness、原子证书/普适最优性、Sandier–Serfaty 猜想 + BHS 猜想）均未经同行评审；公开搜索未见独立确认，Callens 的 Lean 仓库明确称其推论为 "conditional"。所有定理陈述必须写成"假设手稿 ①/②/④ 的主定理成立"，并单独登记所依赖的具体编号。
2. **竞争风险。** Serfaty、Leblé、Petrache、Bétermin、Sandier 等会很快写**直接推论**（例如"GL 极小元在平均意义下是 Abrikosov 格"、"低温 Coulomb 气体在 $\beta\to\infty$ 时定性晶化"）。**不要把力气花在显然推论上**；目标是需要真正新输入（定量稳定性、新证书）的结论。
3. **新颖性优先。** 每个方向在投入证明前，先做文献核查（arXiv 2025–2026、Google Scholar 前向引用 Sandier–Serfaty、Leblé–Serfaty、Bétermin–Sandier、Aftalion–Serfaty、Petrache–Serfaty、Cohn–Kumar–Miller–Radchenko–Viazovska、BRR），并写入核查记录；"未找到"要写清搜了什么。
4. **AI 证明状态。** 继续区分：原论文定理 / 本项目推导 / AI 复核 / 独立非 GPT 复核 / 作者本人复述。编译或脚本成功不提高证明状态。

## 3. 方向总图（aim high，逐层保底）

两条线**共用一个核心引理**：

> **核心引理 W（$W$ 的定量稳定性）**：对平面 Coulomb 重整化能量 $W$（以及 Riesz $0<s<2$），平均 $W$ 亏损控制 Gaussian 松弛量的正加权积分（经热核/Gaussian 混合），从而控制短程配对二阶矩，进而给出局部三角序、六近邻比例、窗口定理，指数显式。

- **负责人：Fourier/能量 agent。** GL agent 只消费其接口（陈述、常数依赖、极限顺序），不重复证明；接口变化须在 `STATUS.md` 登记。

### Fourier/能量线

| 层级 | 目标 | 稳定性的作用 | 风险 |
|---|---|---|---|
| **A（主推荐）** | **对数 Fekete 点（Smale 第 7 问题）局部晶化**：球面上对数能量最优/近最优的 $N$ 点，非六边形 Voronoi 胞比例 $\to0$，最好给出速率 | 仅凭最优性只有平均能量；从"下一阶亏损 $o(N)$"推出几何必须用核心引理 W | 中高；新颖性预判较高，需查 Bétermin–Sandier 之后文献 |
| **B（最高）** | **低温二维 Coulomb 气体（OCP）的定量局部晶化**：有限大 $\beta$ 下，尺度 $R(\beta)\to\infty$ 窗口内的局部三角序或 bond-orientational 关联下界 | 每粒子亏损约 $1/\beta$；**稳定性指数直接决定窗口尺度**，$1/12$ 与 $1$ 的差别变成物理内容。与 Mermin–Wagner（无长程位置序）和 KTHNY 图像相容 | 高 |
| 中间 | 核心引理 W 本身（Coulomb/Riesz 定量稳定性），带显式指数 | — | 中 |
| 保底 | 现有 Gaussian 稳定性 + London/Yukawa 推论 + 假壳层线性界问题（一般配置） | — | 低，已基本在手 |

### GL 线

| 层级 | 目标 | 备注 |
|---|---|---|
| **G1（最高）** | **$H_{c2}$ 附近 Abrikosov 问题的非周期版本**：在 LLL 函数上极小化 $\beta(u)=\langle|u|^4\rangle/\langle|u|^2\rangle^2$，证明三角零点格在**所有**（非周期）LLL 态中最优 | 格子类内 $\beta$ = theta 函数，已由 Kleiner–Roth–Autler / Nonnenmacher–Voros 解决（实为 Montgomery）。非周期版本据 Claude 印象仍开放——**须先核实**。难点：$\lvert u\rvert^2=e^{-2\times(\text{零点 Coulomb 势})}$，是零点的非线性泛函，不是对能量，OpenAI 证书不能直接用；需要新的 LP/证书型松弛。同一问题也是快速旋转 BEC 涡旋格问题（Aftalion–Blanc–Dalibard），双重物理意义 |
| **G2（中间）** | **GL 极小元涡旋格的定量晶化**：在 Sandier–Serfaty 场强区间，坏涡旋比例 $\le$ 显式 $\varepsilon$ 速率；接入结构因子/SANS | 即讲义 §4 的 $\delta_{\rm GL}\ge a_\varepsilon\Delta_W-r_\varepsilon$；输入是核心引理 W |
| 保底 G3 | 讲义（中英文）+ 屏蔽/London 推论 + Pearl 薄膜（Riesz $s=1$）涡旋格推论 + 清晰的问题陈述 | 不要把"GL 极小元平均意义下是 Abrikosov 格"当成主结果——别人会写 |

## 4. 给老师（Livshyts）的问题，替换原先三问

1. 方向 A（Fekete 点局部晶化）与 G1（非周期 LLL Abrikosov 问题）的新颖性和分量如何？更值得押注哪一个？
2. 核心引理 W 用"Gaussian 稳定性 + 热核混合"传递是否是自然路线，还是直接从 OpenAI ④ 的 Voronoi 比较提取稳定性更好？
3. 何时、以何种方式联系 Böröczky（平面填充稳定性）以及 Serfaty/Leblé（Coulomb 气体）？

开场仍须声明：这些是 AI 辅助的工作证明，尚未完成人工核对；所依赖的 OpenAI 手稿未经评审。

## 5. 参考

- [Callens, triangular-universal-optimality-lean](https://github.com/xaviercallens/triangular-universal-optimality-lean)
- [Bourne–Cristoferi, Asymptotic optimality of the triangular lattice](https://link.springer.com/article/10.1007/s00220-021-04216-6)
- [Leblé, The hexagonal lattice is universally locally optimal](https://arxiv.org/abs/2511.03353)
- [Petrache–Serfaty, Crystallization as a consequence of Cohn–Kumar](https://arxiv.org/abs/1908.09714)
- [Serfaty, ICMP abstract](https://icmp12.aau.dk/media/15146/abstract-serfaty.pdf)
- [Leblé, Local microscopic behavior for 2D Coulomb gases](https://arxiv.org/abs/1510.01506)
- [Serfaty, Vortex patterns in Ginzburg–Landau minimizers](https://math.nyu.edu/~serfaty/icmp-prague-serfaty.pdf)
