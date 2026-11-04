# G1 优先权补充检索 · 2026-11-04

**问题。** 是否已有人证明（或明确指出可由二维 Gaussian LP 证书推出）：任意磁通量、任意形状环面上的纯 LLL 态，以及逐盘可换的平面整态，Abrikosov 比值都不低于 $\Theta_\triangle=1.15959\ldots$？

**结论。** 在下述覆盖范围内未找到。最近的相邻工作分三类：只处理格子类的经典结果；用同一组工具（自对偶、正性、LP/SDP）但针对别的问题的工作；以及 2026-09 之后批量挖 090 推论、但尚未触及 LLL 的 AI 驱动项目。检索未命中不构成优先权证明，需在投稿前请领域专家确认。

## 1. 检索入口

| 入口 | 用法 | 结果 |
|---|---|---|
| OpenAlex API（含 Zenodo、arXiv、期刊） | 标题/摘要：`Abrikosov`（2026 起，137 条逐条看题名）、`"lowest Landau level"`（2026-06 起，62 条）、`"universal optimality" triangular`（2026-09-15 起，12 条，逐条读摘要）、`"zero packing"`（全时段 14 条）、`kernel-checked`（2026-09 起）；作者：Callens（2026-09 起 177 条）、Cynamon、Kitamura；全文：`"atomic certificate"`、`Abrikosov`+`"universal optimality"` | 无 LLL/Abrikosov 下界工作，见 §2–3 |
| GitHub API | 仓库名/描述含 `abrikosov`；2026-09-20 后更新、含 universal optimality / triangular lattice | 只有模拟与无关仓库 |
| 网页检索（extended） | Abrikosov+Cohn–Kumar/LP/magic function；Hedenmalm 零点 packing 2026；ambiguity function+Cohn–Elkies；QHA+LP；Faulhuber+universal optimality；Bétermin+Abrikosov；Nonnenmacher–Voros 一般态；E_Ab 值；Nguyen–Rougerie 系数；Haldane 自对偶 | 见 §3–4 |
| 原文核读 | Hedenmalm arXiv:1602.03358 全文关键词；Hedenmalm–Xie arXiv:2610.15004 全文关键词；Faulhuber–Strohmer arXiv:2408.08975 §§2、8 | 见 §3 |

未能使用：arXiv 自带搜索与 API、Semantic Scholar、Zenodo API、aiXiv 站内搜索（返回空或被限流）；Google Scholar 前向引用；OpenAI 手稿 DOI（10.83295）在 OpenAlex 中引用数为 0，引用图不可用。

## 2. 2026-09 之后的 090 推论项目

| 来源 | 内容 | 与 G1 的关系 |
|---|---|---|
| Callens 的 Zenodo 系列（2026-10，约 20 篇相关） | Yukawa、偶极激子、Rytova–Keldysh、Riesz 推论；零点能反例；Sandier–Serfaty 证书复算与部分 Lean 化；两本教材，物理部分涉及 BEC 涡旋格 | 未见 LLL、Abrikosov 比值或 GL 近 $H_{c2}$。产出速度极快，是最可能的抢先者 |
| Cynamon, *Sharp mixed-potential Fourier pairs and planar universal optimality*（Zenodo 23827152，2026-10-30） | 点构型；周期构型的过剩恒等式、Voronoi 删除/放回控制坏六邻比例，立方根与九次根速率 | 不涉 LLL。**与 Fourier 线（W/Gaussian 稳定性、坏六邻比例）重叠明显，需另查** |
| Hedenmalm–Xie, arXiv:2610.14990、2610.15004（2026-10-10，后者注明借助 ChatGPT） | 紧 Riemann 面上的指数 Green 能；Problem 6.1 问 $N\to\infty$ 的最优常数；§8 把微观结构列为开放 | 全文无 Abrikosov、Cohn、LP、triangular。归一化是单个指数矩，不是 $M_4/M_2^2$。作者本人在相邻问题上活跃 |

## 3. 已有文献中的最近工作

| 来源 | 做到哪一步 | 差别 |
|---|---|---|
| Hedenmalm, AJM 2020（arXiv:1602.03358） | 定义 $\rho_\beta(\mathbb C)$；原文写明 $\beta=2$ 时 [3] 只证明了"在格子中三角最优" | 一般态为猜想，与本项目所解问题一致 |
| Nonnenmacher–Voros 1998 | 环面纯态 Husimi 密度的 $L^2$ 范数等不变量；只在格子态中证明三角最优，猜想三角值是一般态的最终界 | 本项目的周期定理正好回答其 $L^2$ 不变量的猜想，可作推论引用 |
| Faulhuber–Strohmer, *Quantum paving*（arXiv:2408.08975） | 固定 Gaussian 窗口、优化相空间格子的 Gabor 框架界；定理 8.2 用 CKMRV 推出 $E_8$/Leech 的一个上界常数 | 优化对象是格子，不是态；没有把 LP 用在态生成的测度上。概念最接近，作者最可能注意到本结果 |
| Manin–Marcolli 2023 | 从 Gabor 框架构造 Cohn–Elkies 函数 | 方向相反 |
| Haldane 2011（arXiv:1112.0990） | 多体 LLL 导心结构因子在旋转后等于自身 Fourier 变换 | 物理上的自对偶先例；单粒子环面版即性质 (2)–(3) |
| Gao–Lanzetta–Ledwith–Wang–Khalaf 2024（arXiv:2409.10619） | 以结构因子的正性与 Haldane 自对偶为约束，对 LLL 多体能量作数值 bootstrap 下界 | 方法上最近的物理先例：数值、多体费米子，不涉 Abrikosov，也不用解析 magic function |
| Petrache–Serfaty 2020 | Cohn–Kumar ⇒ $W$、jellium 等最小值 | 不含 LLL/$\beta$；本结果是其 $H_{c2}$ 端的类比 |
| Kachmar 2016；Fournais–Kachmar | $E_{\rm Ab}$ 只知道属于 $[-1/2,0)$ | 本结果给出条件值 $E_{\rm Ab}=-1/(2\Theta_\triangle)\approx-0.4312$ |
| Nguyen–Rougerie 2022（PAA，2025 勘误） | 明确把"$e^{\rm Ab}(1)$ 等于 1.1596"列为主要开放猜想 | 若定义对齐，本结果可解决；需核对热力学与低密度极限的次序 |
| Germain–Schwinte–Thomann 2025、Leblé 2025、Sigal 系列 | 线性稳定、局部最优、格子类最优 | 均非一般态的全局下界 |

## 4. 判断与建议

1. 截至 2026-11-04，未检出"二维 Gaussian LP 证书 ⇒ 一般 LLL 态 Abrikosov 下界"的公开陈述，也未检出该问题的全局解。
2. 抢先风险高：论证短；证书自 9 月底公开且有 Lean 陈述；Callens 一类项目每天产出多篇推论；Hedenmalm 与 Faulhuber 两个组都在相邻问题上。
3. 投稿前向 Faulhuber、Hedenmalm 或 Rougerie 之一确认是否已知，并尽快把短文挂上 arXiv。
4. 正文可把 Nonnenmacher–Voros 的 $L^2$ 猜想、Kachmar 的 $E_{\rm Ab}$、Nguyen–Rougerie 的系数列为推论（后者需先核对定义）。
5. 提醒 Fourier 线：Cynamon 2026-10-30 的工作与坏六邻比例目标重叠，应单独做覆盖比对。
