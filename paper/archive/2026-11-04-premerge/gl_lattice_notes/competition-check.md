# 手稿公开后的竞争检查

**2026-11-03，纽约。** 对 [GL 待办](NEXT_ROUND_TODO.md) 第 0.3 项，能确认一篇明确引用手稿 ④ 的外部复算。针对非周期 Abrikosov 比值及中间场 GL 坏涡旋比例的检索，未找到利用 ② 或 ④ 给出这两项结论的公开论文。Gaussian 辅助函数、纯态自相关的 Fourier 对称性、LLL 环面与 GL 体能的极限关系，都有各自可定位的原文。下面按贡献区分，不据搜索未命中主张优先权。

## 已经写出的结论与复核

| 来源 | 原文做到哪一步 | 对 GL 线的影响 |
|---|---|---|
| 手稿 ④，署期 9 月 23 日，10 月 6 日随项目公开 | 定理 1.1 声称单位背景平面可容许无旋场的 $W$ 最小值等于三角值。定理 1.2 给面积 $n$ 的正方环面上 $n$ 个点的下界。推论 1.3 已经写出单位球面有序对对数能的线性项。§8 在定理证明后明确指出没有等号分类或缺陷排除。 | 假设手稿 ④ 的主定理成立，G2 可以识别次阶最小**值**。球面线性项已在上游给出。 [手稿 ④](https://github.com/openai/math/tree/main/preprints/Triangular-minimality-for-planar-Coulomb-renormalized-energy-September-23-2026) · [公开说明](https://openai.com/index/sharing-ai-progress-in-mathematics/) |
| 手稿 ②，定理 1.1、引理 6.2、推论 8.1 | 定理 1.1 比较完全单调点对势的中心圆盘下能量。引理 6.2 给各 Gaussian 的 Schwartz 辅助函数及三角壳层接触条件。推论 8.1 单列带背景的对数、Riesz 和 jellium 最小值。 | G1 若用辅助函数，需要核对引理 6.2 的 Fourier 正性和等号归一化。只引用点配置最小值定理无法说明 LLL 态的测度满足所需约束。[手稿 ②](https://github.com/openai/math/tree/main/preprints/Universal-optimality-of-the-triangular-lattice-September-23-2026) |
| Xavier Callens，10 月 26 日 | 直接引用 ④。作者报告在不同工具链上重跑原 C++ 证书，输出的 22 对整数全部一致，并对分析归约做了 AI 辅助审查。原文没有验证全部分析估计或证明 Sandier–Serfaty 猜想。 | 更新项目旧审阅的“未见独立确认”。现有外部有限算术复算，与独立人工验证全证明分列。只核读作者公开摘要，未重放其运行。编号 2610.02749 属于 **aiXiv**。[作者摘要](https://aixiv.online/abs/2610.02749) · [Zenodo 记录](https://doi.org/10.5281/zenodo.23653827) |
| Callens，普适最优性 Lean 项目 | 使用的是 family 090 的 **atomic** 形式化定理（项目 ① 的支线）。列有 Riesz 点对能、密度缩放、去掉一个点的非唯一性和圆盘开闭边界推论。未中和的 Riesz 点对比较另证 $s>2$ 时格能有限。物理导读单列 Yukawa 和薄膜涡旋的条件解释。 | G3 的点模型三角最优及物理应用已有明显重叠。此处的未中和 Riesz 与 ② 推论 8.1 的 $0<s<2$ 带背景模型要分开。该项目只作为外部前例。[作者仓库、D1–D4 与物理导读](https://github.com/xaviercallens/triangular-universal-optimality-lean) |

**GL 的直接推论。** 在 Sandier–Serfaty 定理 4 的假设下，体内均匀抽中心，抽子列得到的微观场分布 $P$ 满足 $P$-几乎处处取到该密度的 $W$ 最小值。假设手稿 ④ 的主定理成立，经密度及旋转场约定换算，便能把三角场的能量代入次阶展开。要进一步断言 $P$ 支持在三角格的刚体运动上，需要平稳极小分布的等号刚性；要给坏涡旋比例还需要定量输入。原文在猜想 1 后已指出单位面积能量容许紧扰动。[Sandier–Serfaty，定理 4、猜想 1 后的说明](https://arxiv.org/abs/1011.4617)

## G1 的精确先例

1. **三角值作为大圆盘问题早已提出。** Hedenmalm 式 (7.1.2)、猜想 7.1.2 中，取指数 2 后的常数是 $1/(1-\rho_2(\mathbb C))$。在每个圆盘上允许重新选择多项式，再对半径取下极限。对应的三角候选约为 $1.1596$。备注 6.2.3 指出指数 1 的平面差异密度为正，命题 7.1.3 给出差异密度随指数单调，因此已有定性严格下界 $1/(1-\rho_2)>1$ 的依据。文中显式的双曲面下界不能移作平面常数。Wennman 的主结果比较普通与 tight 差异密度，并未计算三角极值。[Hedenmalm，§§6–7](https://people.kth.se/~haakanh/publications/hed-AJM2020.pdf) · [Wennman，2017](https://arxiv.org/abs/1605.08674)
2. **环面全态已有明确猜测。** Nonnenmacher–Voros §3.3 将一般纯态 Husimi 密度的平坦性作为极值问题，附录 A 求得格子态的 $L^2$ 最优值。Aftalion–Serfaty 在 “Open problems” 第一条还提出增长环面极小元的零点位置问题。最小值、全部等号态、近极小态的点阵稳定性应分别判定。[Nonnenmacher–Voros](https://arxiv.org/abs/chao-dyn/9711016) · [Aftalion–Serfaty，原文第 7 页](https://math.nyu.edu/~serfaty/glas9.pdf)
3. **Weyl 模方的 Fourier 对称性已有逐式证明。** 离散环面纯态平移重叠的模方等于其辛 Fourier 变换，见 Saraceno–Ozorio de Almeida 的 arXiv PDF 第 15 页式 (65)，该文采用 doubled torus 约定。连续型见 Ozorio de Almeida 等 §IV 式 (29)。本轮所查原文都没有据此推出所有磁通量下的 Abrikosov 最小值。要接入 ②，仍须把 LLL 密度 Fourier 系数的 Gaussian 因子、原点权重、对偶晶格的协体积，与 sharp 证书逐项对应。[离散型 PDF，式 (65)](https://arxiv.org/pdf/1808.00990#page=15) · [连续型 PDF，式 (29)](https://arxiv.org/pdf/quant-ph/0410129#page=5)
4. **圆盘比较可以调用已有体能定理。** Kachmar 式 (1.5)–(1.6) 定义量子化正方环面的 $E_{\rm Ab}$。它与固定场体能密度的关系 $E_{\rm Ab}=\lim_{b\uparrow1}g(b)/(1-b)^2$ 在期刊 PDF 为 (1.8)，在 arXiv PDF 为 (1.9)。两版的引理 2.1 都给出任意边长 $L>1$ 的 Dirichlet 方块下界 $e_D(b,L)\ge L^2g(b)$。完整 GL 模型的能量展开分别编号为期刊 (1.9)、arXiv (1.10)。项目的圆盘裁剪论证只需要环面与体能的关系及方块下界，并需先令观测半径趋于无穷，再令 $b\uparrow1$。这些原文没有给出 $E_{\rm Ab}$ 的三角值。[Kachmar，期刊版](https://doi.org/10.4153/CMB-2016-004-x) · [Kachmar，arXiv PDF 第 3 页](https://arxiv.org/pdf/1507.02775#page=3) · [Fournais–Kachmar，§2.3](https://arxiv.org/abs/0909.5451)

## 检索记录与覆盖范围

| 检索入口 | 本轮实际使用的检索式或范围 | 核验结果 |
|---|---|---|
| 公开网页与 arXiv 定向全文搜索 | 手稿 ④ 的完整英文题名；`"Sandier-Serfaty" "Abrikosov" "OpenAI"`；`site:arxiv.org Coulomb triangular crystallization Abrikosov lattice`，加日期 `after:2026-09-22 before:2026-11-04`；另查球面 Brauchart、Serfaty、Leblé、Petrache 相关组合 | 找到上述 Callens 对 ④ 的明确前向引用，另有上游手稿、导读、索引页。在返回的结果中未发现给定量坏点比例或用 ④ 解决非周期 LLL 的原始工作。 |
| G1 方法组合 | `Abrikosov beta Cohn Elkies ambiguity Wigner self Fourier`、`"Abrikosov" "universal optimality" lowest Landau level`、`Abrikosov conjecture pure state symplectic Fourier transform Delsarte`、`planar zero packing Hedenmalm Abrikosov lower bound`；另补 Weyl 相关、磁周期、Dirichlet bulk 交叉检索 | 定位到上列各自的先例。未找到一篇把 ② 的 Gaussian sharp 辅助函数同有限环面 Weyl 纯态权重合并、据此给出任意磁通量 Abrikosov 下界的原文。 |
| Google Scholar、OpenAlex、Semantic Scholar | 以 ④ 精确题名访问 Scholar 搜索、OpenAlex 标题查询和 Semantic Scholar 搜索 | 工具未能返回可核验的完整引用列表。题名、全文、作者仓库的实际命中只提供不完备的前向线索；此处不报告“零引用”。 |

以上为本轮 AI 检索和原文核对。手稿 ②/④ 为未评审输入，外部算术复算的范围已在表中说明。对本项目推导的独立非 GPT 复核、作者本人复述均待完成。
