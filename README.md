---
title: "项目 README：调和分析 / 泛函分析课程期末项目 → 论文"
---

> 给人和 AI agent 的交接文档，**只记录现状**。最后更新：2026-11-03。
> 当前结论、核查状态和下一步统一见 **[研究进度 STATUS](fourier_stability_proposal/STATUS.md)**。原始设想见 [idea.md](idea.md)，英文稿保留其历史判断。

---

## 0. 背景

- **我**：Qihao Cheng，Georgia Tech 博士三年级，背景是计算物理/化学（已有 CPC 一篇接收、JCTC 一篇在投，另有两个计算项目和一个多体代码重写）。数学背景还在补，这个项目是**副线**，时间有限。
- **课程**：Harmonic Analysis / Functional Analysis。课程笔记在 `C:\Users\10404\OneDrive\Desktop\Notes\math`（不在本文件夹）。
- **老师的要求**：分组阅读 OpenAI 数学手稿（https://mathematics-by-topic.glivshyts6.chatgpt.site/ ，源仓库 https://github.com/openai/math ），理解并重写，尽量做出新结果。**12 月 15 日前**展示努力即可拿到课程成绩；鼓励进一步写论文（不受截止日期限制）。分组在**周二（2026-11-03）**。
- **老师是 Galyna Livshyts**（已确认）：方向是凸几何、Gaussian 测度、log-Brunn–Minkowski 猜想。她推荐的方向是 Falconer、Kakeya、对称 Mahler。
- **我的偏好**：最好和物理（QFT 等）结合并能出文章；其次是 ML/计算。

## 1. 选题结论

**选定：Problem 090，三角格子的普适最优性（Convex & metric geometry 板块）。**

选它的理由：落在老师推荐的板块里，同时连接物理（GL 超导涡旋格 / 2D Coulomb 气体）和计算（数值证书）。

排除的选项：
- QFT 类题目（282 号，四维 QFT 中尺度→共形；280 号，VOA ↔ 共形网）：太远，老师带不了。
- Falconer、Kakeya：竞争激烈，物理味道弱。

### 090 的四篇手稿（已下载到 `papers/00_openai_090/`）

| # | 内容 | 方法 | 形式化 |
|---|---|---|---|
| ① Atomic certificate（31 页） | 2D Cohn–Kumar 普适最优性：三角格子对所有完全单调势能量最小 | Fourier LP 界 + 插值构造 magic function + 区间算术 | **已在 Lean 中形式化** |
| ② Universal optimality（70 页） | 同上，另含 log/Riesz 重整化能量、jellium | 另一种构造 | 否 |
| ③ Circle packing（49 页） | 2D Cohn–Elkies 界是 sharp 的 | 区间算术 | 已形式化 |
| ④ Coulomb renormalized energy（49 页） | **Sandier–Serfaty 猜想**（GL 的重整化能量 W 在三角格子取最小）+ 球面 log 能量常数 | Voronoi 胞比较（不用 Fourier） | 否 |

## 2. 已经建立的理解（要点）

- **倒格子 = 对偶格子**；$|\sum e^{2\pi i x\cdot\xi}|^2$ 就是结构因子 $S(k)\,N$；Ewald 求和本质上就是 Poisson 求和。
- **能量 LP 界**：若 $f\leq V$ 且 $\widehat f\geq0$，则对任意密度为 1 的配置，$E\geq\widehat f(0)-f(0)$。取等需要 $f$ 在格点处**相切**于 $V$（值和导数都相等），$\widehat f$ 在对偶格点处有**二重零点**，所以是一个"值 + 斜率"的插值问题。
- **三角格子是 isodual 的**（对偶格子 = 自身转 90°），在 2D 中扮演 $E_8$ 的角色，并给出 $\alpha\leftrightarrow1/\alpha$ 对称。
- **为什么 2D 拖了这么久**：格点长度平方 $m^2+mn+n^2$ 不是等差数列，没有模形式可用。手稿 ① 用"模 36 周期化的节点超集 + $\sin^2$ 乘积 + $20\times20$ 有限块 + Neumann 级数 + 区间算术"来代替。完全单调势是 Gaussian 的正混合（Bernstein 定理）。
- **从 BCS 到格子的链条**：BCS →（Gor'kov；FHSS 2012）GL →（Sandier–Serfaty，$\kappa\to\infty$，$H_{c1}$ 附近）重整化能量 $W$ →（假设手稿 ④ 成立）三角格达到 $W$ 的最小值。$H_{c2}$ 附近的非周期 LLL/Abrikosov 最优值在文献中列为猜想。项目有一份依赖手稿 ② 引理 6.2 的条件证明，尚待独立复核；近极小态的零点几何另需研究。[GL 进度](gl_lattice_notes/STATUS.md)
- **$E_8$ 的模形式构造不需要精读**：2D 用不上，稳定性只需要 magic function 的性质。

## 3. 研究方向（现状摘要）

研究主线已转为：平面重整化能量亏损如何控制局部晶序，以及球面对数与 Riesz 能量近极小配置中，非六边形 Voronoi 胞是否只占消失比例。Gaussian 衍射界是保底层。工作证明的依赖、数值证据与尚缺的核查统一在 [STATUS.md](fourier_stability_proposal/STATUS.md) 维护。

[英文 proposal](fourier_stability_proposal/proposal.pdf) · [成果导航](fourier_stability_proposal/README.md) · [原始设想](idea.md) · [中文 GL 与涡旋格讲义](gl_lattice_notes/README.md)

**2026-11-04，GL / LLL 线：** 条件推导经从头审查后已写成 [论文初稿](paper/README.md)，包括任意磁通量下界、有限圆盘误差与体能常数；依然明确假定上游 Gaussian 函数证书。详细缺口修补及文献边界见 [审查结论](paper/REVIEW.md)。

**已放弃的方向**：
- 球面 Riesz / log 能量的次阶常数：已被 Kitamura（2026-10，带 Lean 检查）做掉。
- "验证手稿 ① 的正确性"：已有 Lean 形式化，定位改为"讲解型重写"。

## 4. 竞争格局

- **BRR**（Böröczky：Rényi 研究所，凸几何；Radchenko：CKMRV 作者之一；Ramos：调和分析）最危险。截至 2026-11 没看到他们在填充或能量稳定性上的后续工作。Ramos 转向了一般泛函不等式的稳定性（Prékopa–Leindler、Brascamp–Lieb、Minkowski，常附 Lean 验证）。Radchenko 有几篇 2026 年的文章标题未核实。
- **Böröczky 是 log-BM 猜想的提出者之一**（Böröczky–Lutwak–Yang–Zhang 2012），和 Livshyts 的方向重合，她很可能认识 Böröczky 本人，因此他可能是联系人而非对手。请老师判断。
- 其他相关方：
  - Leblé 2025（局部最优，作者称无法推到全局）；
  - Serfaty 学派（严格数学物理）；
  - Bétermin、Faulhuber（格子能量）；
  - Callens、Kitamura（AI 驱动的 Lean 推论）；
  - Torquato（物理，不出定理）。
- 我的独特位置：**严格定理 + 物理可观测量（结构因子）+ 数值/多体模拟**这个交叉点。

## 5. 产出形态与发表

- **12 月 15 日（课程）**：手稿 ① 的讲解型重写，加上 Python 复现几个 α 的数值证书。
- **论文**：本质是**数学（数学物理）文章**，arXiv 投 math.MG / math-ph。
  - 期刊：CMP（数学物理顶刊）、Ann. Henri Poincaré（很好）、J. Stat. Phys. / Lett. Math. Phys.（好，稳）、Crelle / IMRN（纯数强刊）、J. Math. Phys.（中等）。
  - 数学期刊影响因子普遍低，不代表档次低；审稿要半年到两年。
  - 北大核心只收中文期刊，与这些期刊无关。中科院分区中，CMP 在 2025 版为物理大类 2 区、数学物理小类 1 区（第三方转载，未核实官方原表）。
- **可选的物理副产品**：用数值研究近最优配置的衍射环、检验假壳层、对照实验数据（skyrmion、胶体、涡旋成像），投 PRE / PRB / Soft Matter。等数学部分站稳了再做。
- **署名**：数学界按姓氏字母顺序，无一作二作之分。贡献主要靠推荐信体现。OpenAI 手稿必须明确引用。

## 6. 与老师的合作方式

- 每次见面前写一页更新：读懂了什么、卡在哪个引理、下一步做什么。
- 分工：我负责阅读、验证、计算（含 AI 工具）；老师负责判断新颖性、可发表性和文献脉络。
- 坦诚说明背景和 AI 的使用情况；说明每周的投入时间。
- 与 Livshyts 讨论前，使用[会面提纲与本人复述清单](fourier_stability_proposal/meeting.md)，分别核查已有填充定理的覆盖范围、假壳层问题的研究价值，以及联系 Böröczky 的时机。

## 7. 文件导航

| 路径 | 内容 |
|---|---|
| `README.md` | 本文件，进度总览 |
| [idea.md](idea.md) | 研究的最初设想，保留原有推测。当前状态以研究进度为准。 |
| [fourier_stability_proposal/STATUS.md](fourier_stability_proposal/STATUS.md) | 研究结果、审阅和下一步的统一入口；同目录保存英文 proposal 和实验。 |
| [gl_lattice_notes/](gl_lattice_notes/README.md) | 独立的 GL 中文讲义，含 London、重整化能量与 Fourier 稳定性。 |
| [00_必读/](<00_必读/README.md>) | 三篇必读 PDF + `README.md`（阅读顺序）+ `BRR_2023_阅读要点.md` |
| [literature_review.md](<literature_review.md>) | 完整文献调研（含已被做掉、空白在哪、精读优先级） |
| [reading_list.md](<reading_list.md>) | 全部文献的下载清单（给 codex 用，含 `05_stability` 组） |
| [papers/](<papers/README.md>) | 已下载的文献，按 00–05 分组；`05_stability` 的 7 篇已下载并转换为 Markdown / LaTeX，见该目录的 `README.md` |
| `1611.01685v1.pdf` | Cohn 的 Notices 综述（已读） |
| `2303.07908v2.pdf` | BRR 2023 原件（副本在 [00_必读/](<00_必读/README.md>)） |

## 8. 下一步待办

- [ ] 精读手稿 ① 第 1–2 节（能量恒等式和两个松弛项）
- [ ] 精读 BRR：§1、§2.2 Lemma 2.2、Prop 3.1 的证明
- [ ] 读 Petrache–Serfaty 2019 的引言
- [ ] 按[会面清单](fourier_stability_proposal/meeting.md)亲自复述需要讨论的推导。
- [ ] 向老师核对现有填充定理的覆盖范围、固定假壳层线性率是否值得主攻、何时联系 Böröczky。
- [x] 下载 [reading_list.md](<reading_list.md>) 中的 `05_stability` 组，并转换为 Markdown / LaTeX
- [ ] 如要改善常数，针对前三个壳层细化 Bernstein 估计。已有实验和复现说明见[实验目录](fourier_stability_proposal/experiments/README.md)。
- [ ] 定期查 arXiv / GitHub，看是否被抢先（关键词：triangular lattice stability energy, universal optimality stability, Böröczky / Radchenko / Ramos 的新文章）

## 9. 本地阅读与编辑

双击 `启动Quartz.cmd` 或 `Open-Quartz.cmd`，打开[本地阅读首页](http://127.0.0.1:8096/)。论文题名直接进入正文，顶部保留原版 PDF 链接；点击 **Proof** 展开证明。保存 Markdown 后，预览会自动重建。

编辑本目录及 `papers/`、`00_必读/` 下的 Markdown 源文件。`.quartz/content/` 与 `.quartz/public/` 是自动生成的副本，不在其中修改正文。

本次排版前的 Markdown 已备份到 `.quartz/markdown-backup/`。原 PDF、LaTeX 导出和摄入元数据保留不变。
