---
title: "下一轮 TODO：GL 线"
---

> **2026-11-03 本轮结果**见 [STATUS.md](STATUS.md)。勾选表示完成该项研究测试；条件证明、有限数值检验、人工复核三种状态在进度页分别列出。

> **先读**：[../REVIEW_claude_2026-11-03_round2.md](../REVIEW_claude_2026-11-03_round2.md)（定位、全局风险、方向总图）、[AGENT_HANDOFF.md](AGENT_HANDOFF.md)、`sections/04_research_handoff.tex`。
> **核心引理 W（$W$ 的定量稳定性）由 Fourier/能量 agent 负责**，见 [../fourier_stability_proposal/NEXT_ROUND_TODO.md](../fourier_stability_proposal/NEXT_ROUND_TODO.md)。你只消费它在 `../fourier_stability_proposal/STATUS.md` "共享接口"小节中冻结的陈述；需要不同形式时在那里提出需求，不要自己另写一版。
> **规则**：每项先登记问题、判据、预期产出（本文件夹新建 `STATUS.md` 作为 GL 线进度索引），再动手。所有定理写成"假设手稿 ②/④ 的主定理成立"。区分：原文定理 / 本项目推导 / AI 复核 / 独立非 GPT 复核 / 作者本人复述。
> **不要**把"GL 极小元在平均意义下涡旋构成 Abrikosov 格"当主结果——这是 Sandier–Serfaty + OpenAI ④ 的直接推论，别人会写。

## 阶段 0 · 新颖性与可行性闸门（先做，决定主线）

- [x] **0.1 G1 文献核查：非周期 LLL Abrikosov 问题是否开放。** 精确陈述：在最低 Landau 能级（LLL）函数类（含非周期）上极小化 $\beta(u)=\langle|u|^4\rangle/\langle|u|^2\rangle^2$，三角零点格是否最优。重点：Abrikosov (1957)、Kleiner–Roth–Autler (1964)、Nonnenmacher–Voros (1998)、Aftalion–Serfaty (2007, LLL 近 $H_{c2}$)、Aftalion–Blanc–Nier（Bargmann 空间）、Aftalion–Blanc–Dalibard（旋转 BEC）、Sandier–Serfaty 书第 13 章附近、Fournais–Helffer、Kachmar 等；以及 Gabor/时频分析侧：Faulhuber（hexagonal Gabor frame 与 theta 函数）、Strohmer–Beaver 猜想、Nicola–Tilli Faber–Krahn、Lieb 的模糊函数不等式。产出 `prior-art-lll.md`，写清：(a) 已证明的类；(b) 公认开放的精确表述；(c) 2026-09 之后是否有人借 OpenAI 结果推进。
- [x] **0.2 G2 文献核查**：GL 涡旋格的**定量**晶化（速率、坏涡旋比例）是否已有结果；Sandier–Serfaty 场强区间各 regime 下 GL→$W$ 的误差项是否有显式速率（含 Serfaty 后续、Rougerie、Correggi 等）。产出 `prior-art-quant.md`。
- [x] **0.3 竞争检查**：搜引用 OpenAI ④（Sandier–Serfaty 猜想）的新工作，登记已被写出的直接推论。
- [x] **0.4 闸门决定**：一页结论，确定主攻 G1 还是 G2（建议：G1 只要确认开放就作为高风险主攻，G2 并行作为中间层）。

## 阶段 1 · G1（最高目标）：非周期 LLL Abrikosov 问题

- [x] **1.1 精确设定**：写出 LLL 函数的非周期类与 $\langle\cdot\rangle$ 的定义（大圆盘平均、liminf，与 OpenAI 手稿的下能量平行）；零点密度归一化；确认在格子类内 $\beta$ 恰为某个 Gaussian theta 和（给出具体 $\alpha$），从而与 Montgomery / 普适最优性对上。
- [x] **1.2 结构分析**：$|u|^2=e^{-2\Phi}$，$\Phi$ 为零点的 Coulomb 势（减背景）。把 $\langle|u|^4\rangle$ 写成 Fourier 侧量（$|u|^2$ 的 Fourier 变换与模糊函数 / Bargmann 变换的关系），判断能否表成零点集或 $|u|^2$ 的"结构因子"的二次型加约束。
- [x] **1.3 寻找证书/LP 松弛**：尝试 Cohn–Elkies 型对偶：找辅助函数 $f$ 使 $\langle|u|^4\rangle\ge\cdots$ 对所有 LLL 态成立、在三角格处取等。可利用的约束：$|u|^2$ 的正定性、LLL 再生核、模糊函数的 Moyal 恒等式、Lieb 型上界。先在数值上做有限维 LP / SDP 试验（Gaussian 或 Laguerre 基），判断 bound 是否可能 sharp。
- [x] **1.4 次级目标（若 1.3 不 sharp）**：(a) 局部最优性：三角格在非周期小扰动下是 $\beta$ 的局部极小（类比 Leblé 2025）；(b) 在"零点是某个周期格子的有限扰动"等中间类中证明最优。
- [x] **1.5 物理**：同一问题即快速旋转 BEC 的涡旋格，写明对应关系，作为文章的第二个动机。

## 阶段 2 · G2（中间层）：GL 极小元涡旋格的定量晶化

- [x] **2.1 选定 regime**：在 Sandier–Serfaty 的场强区间中选一个误差项最可控的 regime（例如 $H_{c1}\ll h_{\rm ex}\ll H_{c2}$ 的某段），写出次阶归一化 $s_\varepsilon$ 与 $\delta_{{\rm GL},\varepsilon}$。
- [ ] **2.2 定量传递**：证明（或给出最小缺失引理）讲义式 $\delta_{{\rm GL},\varepsilon}\ge a_\varepsilon\Delta_{W,\varepsilon}-r_\varepsilon$，显式追踪 $r_\varepsilon/a_\varepsilon\to0$ 的速率；记录涡旋提取误差 $b_\varepsilon$。
- [ ] **2.3 组合**：接入核心引理 W（等 Fourier 线冻结接口），得到"坏涡旋比例 $\le$ 显式 $\varepsilon$ 速率"及局部窗口结论。
- [ ] **2.4 观测量**：把点测度的结构因子结论映射到 SANS 强度（London 形状因子、分辨率、取向平均），只作渐近/定性表述。

## 阶段 3 · G3 保底层

- [ ] **3.1** 讲义（中/英）同步更新：加入 round2 的方向图，标明哪些是直接推论、哪些是本项目目标。
- [ ] **3.2** 推论整理（短）：屏蔽 London / Yukawa、Pearl 薄膜涡旋（Riesz $s=1$，由 OpenAI ② 覆盖）的三角格最优性与 Gaussian 稳定性推论；明确标注"直接推论，不作主结果"。
- [ ] **3.3** 常数改善：前几个真壳层上经认证的 $c_\alpha(S)$ 与 London 混合常数 $c_{L,I}(S)$，给出物理亏损的适用范围（与 Fourier 线协调，避免重复）。

## 阶段 4 · 交付

- [x] **4.1** 一页 GL proposal 草稿（英文）：G1 主问题 + G2 中间结果 + G3 保底，可并入 `../fourier_stability_proposal/proposal.typ` 的 "next directions"。
- [x] **4.2** 为会面准备 G1 的 1 分钟陈述与一个问题："非周期 LLL Abrikosov 问题是否开放、是否值得押注？"
- [x] **4.3** 在本文件夹 `STATUS.md` 记录每项状态与文件链接。

## 完成标准

- G1：要么有确认"开放"的检索记录 + 一个 sharp/非 sharp 的 LP 数值结论 + 至少一个次级定理；要么有"已被解决/不可行"的明确证据并转向 G2。
- G2：完整陈述 + 证明或最小缺失引理，所有速率显式。
- 保底层可独立交付（课程 12/15）。
