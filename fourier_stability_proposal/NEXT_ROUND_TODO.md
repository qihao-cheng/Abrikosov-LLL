---
title: "下一轮 TODO：Fourier / 能量线"
---

> **先读**：[../REVIEW_claude_2026-11-03_round2.md](../REVIEW_claude_2026-11-03_round2.md)（定位、全局风险、方向总图）、[STATUS.md](STATUS.md)（唯一进度索引）。
> **你负责核心引理 W**（$W$ 的定量稳定性）。GL agent 依赖其接口，见 [../gl_lattice_notes/NEXT_ROUND_TODO.md](../gl_lattice_notes/NEXT_ROUND_TODO.md)。接口一旦冻结或改动，写入 `STATUS.md` 的"共享接口"小节。
> **规则**：每项先在 `STATUS.md` 登记问题、判据、预期产出，再动手；结论写入对应文件。所有定理写成"假设手稿 ①/②/④ 的主定理成立"。区分：原文定理 / 本项目推导 / AI 复核 / 独立非 GPT 复核 / 作者本人复述。

> 本页保留任务定义与原始完成标准。本轮逐项结果、未完成项和交付入口见 [STATUS 的本轮索引](STATUS.md#本轮结论与任务索引)。

## 阶段 0 · 新颖性与可行性闸门（先做，决定主线）

- [ ] **0.1 方向 A 文献核查**：Fekete 点 / 对数能量最优点在球面上的**局部结构**（非六边形胞比例、缺陷数、scars）。重点：Bétermin–Sandier 及其前向引用、Sandier–Serfaty（加权 Fekete 点）、Petrache–Serfaty、Leblé–Serfaty、Brauchart–Hardin–Saff、Bowick–Nelson（物理）。问题：是否已有"近最优 ⇒ $o(N)$ 非六边形胞"之类的严格结果（哪怕以 Abrikosov 猜想为条件）？产出 `prior-art-fekete.md`。
- [ ] **0.2 方向 B 文献核查**：二维 OCP / Coulomb 气体在大 $\beta$ 下的局部晶化、取向序、$\beta\to\infty$ 极限。重点：Leblé–Serfaty（LDP，Inventiones 2017）、Armstrong–Serfaty（local laws）、Bauerschmidt–Bourgade–Nikula–Yau、Thoma、Lambert，以及 2D 软势/Gaussian core 的低温结果；Mermin–Wagner 与取向序的严格结果（Richthammer、Gaál 等）。产出 `prior-art-ocp.md`。
- [ ] **0.3 竞争检查**：搜 2026-09 以后引用 OpenAI 四篇手稿的论文、仓库、博客（arXiv、GitHub、MathOverflow）。登记"已有人写的直接推论"清单，避免重复。
- [ ] **0.4 闸门决定**：根据 0.1–0.3，写一页结论，选择主线 A 或 B（默认 A），并写明放弃另一条的理由或保留为长期目标。

## 阶段 1 · 核心引理 W（中间层，两条线共用）

- [ ] **1.1 陈述**：在 Petrache–Serfaty / OpenAI ② 的框架下，写出 $W$（及 Riesz $0<s<2$）的定量稳定性定理草案。明确：配置类（admissible 场、中和背景）、平均方式（周期、平均于平移、或稳态点过程 $\overline W$）、观测量（短程配对二阶矩 → 六近邻比例 → 窗口）、极限顺序、指数。
- [ ] **1.2 传递路线比较**：
  - 路线 (i)：热核表示 $W$ 亏损 $\ge\int(\text{Gaussian 亏损})\,\mathrm d\mu(\alpha)$，再用现有 Gaussian 稳定性。检查重整化常数、IR/UV 截断与 Fatou 的方向是否允许得到**下界**而非只有极小值比较。
  - 路线 (ii)：直接从 OpenAI ④ 的 Voronoi 扇区比较提取逐胞亏损（可能给更好的指数，且与几何部分更契合）。
  - 产出 `W-stability.md`，给出所选路线的完整证明或最小缺失引理。
- [ ] **1.3 稳态点过程的等号刚性**：证明 $\overline W(P)=\min$ 的稳态（遍历）过程只能是随机平移/旋转的三角格子。这是 A 与 B 的必要输入，也是 1.1 的定性版本。注意：单个配置层面不成立（删点不改能量），必须用平稳性排除零密度缺陷。
- [ ] **1.4 指数改进（可选，但对 B 关键）**：当前链条 $q^{1/3}\to q^{1/6}\to q^{1/12}$。评估能否利用 Fourier 松弛的线性部分或更强的局部刚性提高指数。记录哪一步是瓶颈。
- [ ] **1.5 冻结接口**：把 1.1 的最终陈述、常数依赖、适用范围写入 `STATUS.md` 的"共享接口"小节，通知 GL 线。

## 阶段 2A · 主线 A：对数 Fekete 点局部晶化

- [ ] **2A.1 约化**：从 Bétermin–Sandier 的下一阶展开出发，写出"$N$ 点对数能量的下一阶亏损为 $o(N)$" ⇒ "按小块平均的微观 $W$ 亏损 $\to0$"的精确陈述（blow-up 尺度 $\sqrt N$、球面曲率修正、平均方式）。
- [ ] **2A.2 主定理**：结合核心引理 W，证明近最优（含真正最优的 Fekete 点）配置中，非六边形 Voronoi 胞比例 $\to0$；若 1.4 给出指数，写出速率。
- [ ] **2A.3 推广**：Riesz $s$-能量（$0<s<2$）最优点、平面加权 Fekete 点（Sandier–Serfaty 框架）。
- [ ] **2A.4 数值对照**：用已知的球面对数能量最优点表（如 Womersley 数据或自行优化，$N\sim10^3$–$10^4$）测非六边形胞比例随 $N$ 的衰减，与理论速率对照；纯标准库或 numpy/scipy，脚本写入 `experiments/`。

## 阶段 2B · 长期目标 B：低温 OCP 定量局部晶化

- [ ] **2B.1 能量预算**：由 Leblé–Serfaty 的自由能展开 / LDP，估计大 $\beta$ 下典型配置的平均 $W$ 亏损阶（预期 $\sim1/\beta$ 或 $\log\beta/\beta$），写清概率意义（期望、高概率、局部定律尺度）。
- [ ] **2B.2 局部化**：用 Armstrong–Serfaty local laws 把全局亏损落到尺度 $R$ 的窗口；结合核心引理 W 得到窗口内局部三角序，给出 $R(\beta)$。
- [ ] **2B.3 与 Mermin–Wagner 的一致性**：确认结论只是局部或取向序，不与"无长程位置序"矛盾；如可行，陈述 bond-orientational 关联在尺度 $R(\beta)$ 内的下界。
- [ ] 若 2B.1–2B.2 中任一步缺少文献输入，写出"最小缺失引理"并停止，不硬推。

## 阶段 3 · 保底层（继续，但降为次要）

- [ ] **3.1** 冻结 Gaussian 联合矩主定理 + London/Yukawa 推论（`derivations.md`），作为可独立成文的最低交付。
- [ ] **3.2** 假壳层主问题：一般配置下固定频带 $[39.75,40.25]$ 的质量是否为 $O(\delta)$。在 `linear-band.md` 的受限类结果基础上，试多点 motif（卫星峰）类；若做不出，记录精确障碍。
- [ ] **3.3** 独立**非 GPT** 模型红队审查 `local-order.md`、`windows.md`、`certificate.md`（只给证明材料，不给结论），记录模型、输入、发现、处置。
- [ ] **3.4** proposal 引用补全：Gruber Thm 13、G. Fejes Tóth (2001)、BRR 对平面情形的归属；三档频带表写入正文。

## 阶段 4 · 交付与会面

- [ ] **4.1** 更新 `proposal.typ`：把主线改为"核心引理 W → A（或 B）"，现有结果作为 preliminary results；保留 5 页结构。
- [ ] **4.2** 更新 `meeting.md`：采用 round2 审阅 §4 的三个新问题；开场声明 AI 辅助、OpenAI 手稿未评审。
- [ ] **4.3** 在 `STATUS.md` 记录本轮每项的状态与文件链接。

## 完成标准

- 主线定理有完整陈述（所有量词、极限顺序、依赖的手稿编号），证明或明确的最小缺失引理。
- 每个新颖性判断都有可复查的检索记录。
- 若主线失败，保底层 3.1 + 中间层 1.1/1.3 必须可独立成文。
