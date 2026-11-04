# 条件 Abrikosov 推论的文献与反例核查

核查日：2026-11-04。本轮从 `prior-art-lll.md`、`competition-check.md`、`lll-test.md` 出发，重新打开下列原始论文和作者／维护者页面，并进行关键词及近期前向检索。这是有边界的文献核查，不是穷尽性优先权调查，也不代替主证明的逐式审查。

## 判定

**在实际核读的来源中，未找到将二维 sharp Gaussian Fourier minorant 与磁环面纯态 Weyl 平移重叠模方结合，明确推出所有整数磁通量的 Abrikosov 下界，再推出 Hedenmalm 指数 2 圆盘问题三角值的既有论文或条件推论。** 因而这一组合可作为本项目的条件推论来写，但目前证据不足以使用“首次”“此前无人注意到”等优先权措辞。

组成部分已有清楚先例：Nier 的 Gaussian 加权磁平移展开；纯态平移相关的辛 Fourier 自对偶；Cohn–Kumar 的能量 LP 以及二维 sharp 证书猜想；Hedenmalm 的逐圆盘选多项式的极值问题。新稿应把这些逐项归属，而把贡献集中在接口归一化、所有磁通量的应用及圆盘量词的转移。

本轮没有检出适用于本项目二维、$\alpha=1$、两个原点原子均为 1 的双正测度 LP 的已知反例。这个“没有检出”不是一个证明。现有高维 Cohn–Elkies 非 sharp 结果不涵盖本问题；纯态实现条件也不能用来否定一个已经在更大双正类上成立的条件不等式。

## 1. 四种不同的文献事实

设 $g(x)=e^{-\pi|x|^2}$，$A$ 为协体积一的三角格，$\Theta_A=\sum_{a\in A}g(a)$。

| 层次 | 已核对的原文证据 | 能支持的结论 |
|---|---|---|
| 一通量／格子类全局最优 | Nonnenmacher–Voros 附录 A；Nier §§4–5 对 Montgomery 最小 theta 定理的说明 | 一个零点原胞的三角最优已知；不能据此覆盖任意多零点磁胞的全部态。 |
| 多通量表示或局部结果 | Nier Proposition 5.5、§6、§7(g) | 已有四次矩展开；全局极小值仍明确列为开放。 |
| 一般 sharp Fourier LP | Cohn–Kumar Proposition 9.3、Conjecture 9.4 | 辅助函数产生能量下界的机制已知；二维 sharp 证书本来就是比仅有点配置最优更具体的输入。 |
| 本项目组合 | `lll-test.md` §§2–4 | 需要证明 LLL 产生的梳状测度满足 Fourier 正性与两个原点质量条件，随后应用证书；圆盘问题另需局部化或体能桥梁。所查文献没有写出这一完整接口。 |

这里的条件假设应直接写为：存在实偶 Schwartz 函数 $f$，满足 $f\leq g$ 于非零点、$\widehat f\geq0$、$f=g$ 于 $A\setminus\{0\}$、$\widehat f=0$ 于 $A^*\setminus\{0\}$。只引用“点配置普适最优”本身，不足以把一个非点配置自相关的加权测度纳入比较。另一方面，若已证明 $\mu,\widehat\mu\geq0$ 和 $\mu(\{0\})=\widehat\mu(\{0\})=1$，则对该周期 tempered 测度作 Schwartz 配对后

$$
\int g\,d\mu\geq g(0)-f(0)+\widehat f(0)=\Theta_A
$$

是标准 LP 比较的直接应用。这里的代数推论不应包装成新的一般 LP 原理。

## 2. 最接近的原始来源：已知到哪一步

### Nier：表示公式确实在先，全局推论未在该文出现

Francis Nier, *À propos des fonctions thêta et des réseaux d’Abrikosov*, Séminaire É. D. P. 2006–2007, Exposé XII。Numdam 元数据记正文 25 页；可下载 PDF 含封面共 26 页。原文 Proposition 5.5（正文 XII–17）给出

$$
\|g\|_4^4=\sum_{k_1,k_2\in\ell^{-1}\mathbb Z}
 e^{-\pi|k_1\tau+k_2|^2/\operatorname{Im}\tau}
 |\langle g,S_{k_2}T_{k_1}g\rangle|^2.
$$

此处 $V_\ell$ 的基由 $\ell^2$ 个指标组成，是同形放大磁胞的设定。§7(g)（正文 XII–24）仍明说全局最小化开放，并指出应充分利用六角格的自对偶性。§7(e) 解释 §6 局部 Hessian 正性所用数值检查怎样可严格化。**据此不能把该文说成已证明所有磁通量的全局极小值，也不能把磁平移模方展开作为本项目新公式。** [Numdam 元数据](https://www.numdam.org/item/SEDP_2006-2007____A12_0/)；[原文，Proposition 5.5 与 §7](https://www.numdam.org/article/SEDP_2006-2007____A12_0.pdf)。

### Nonnenmacher–Voros：格子态最优与一般态猜想分开

Stéphane Nonnenmacher and André Voros, *Chaotic eigenfunctions in phase space*, J. Stat. Phys. 92 (1998), 431–518。本轮核读 arXiv `chao-dyn/9711016v2`；v1 为 1997-11-15，v2 为 2006-02-22。下载 PDF 首页面上另有自动排版日期 “November 21, 2018”，不应误当成 arXiv 新修订日期。

§3.3.1 从晶格零点态定义 Husimi 密度，§3.3 随后将三角态的不变量作为一般纯态的预期极限界，明确使用 conjecture；附录 A 的 $L^2$ 绝对极小值是对晶格模参数的比较。方环面不能精确实现等边三角晶格，而可在 $N\to\infty$ 时逼近，也是该文明确指出的区别。本轮未在该文定位到 Cohn–Kumar 型条件蕴含。 [版本与期刊信息](https://arxiv.org/abs/chao-dyn/9711016)；[原文 §§3.3、A](https://arxiv.org/pdf/chao-dyn/9711016v2)。

### 纯态平移相关的 Fourier 正性在量子相空间文献中已知

Alfredo M. Ozorio de Almeida, Raul O. Vallejos and Marcos Saraceno, *Pure State Correlations: Chords in Phase Space*, arXiv `quant-ph/0410129v1`，2004-10-17；J. Phys. A 38 (2005)。其摘要已经明确说，纯态与全部相空间平移的重叠强度在 Fourier 变换下不变。 [原始记录](https://arxiv.org/abs/quant-ph/0410129)。

Marcos Saraceno and Alfredo M. Ozorio de Almeida, *Translations and reflections on the torus: Identities for discrete Wigner functions and transforms*, arXiv `1808.00990v1`，2018-08-02。本轮重新核读 §5 式 (65)：平移 chord 模方与自身的辛 Fourier 表达相连。原文紧接着说明这一节适用于偶数和奇数维数，所用 $2d\times2d$ doubled torus 有四重冗余，可限制为一个 $d\times d$ 象限并去掉分母因子 4。**这条原文足以消除“只有奇数通量才有该类恒等式”的疑虑，但不能不换约定就把其 $1/(4d)$ 直接复制成项目的 $1/N$。** 该文未给 Gaussian 加权的 Abrikosov sharp 下界。 [原文，式 (65) 及其后的偶／奇说明，PDF 第 15 页](https://arxiv.org/pdf/1808.00990v1#page=15)。

### Cohn–Kumar：sharp 辅助函数猜想本来就是旧命题

Henry Cohn and Abhinav Kumar, *Universally optimal distribution of points on spheres*, JAMS 20 (2007), 99–148。原稿在线发表日期 2006-09-05；本轮核读 arXiv `math/0607446v2`，2006-10-19。Proposition 9.3 对周期点配置给 Fourier 能量界；Conjecture 9.4 在维数 $2,8,24$ 直接猜测可取 sharp 辅助函数。PDF 文本搜索 `Husimi` 未命中；核读 §9 未发现 LLL／Abrikosov 应用。**不能把“sharp Gaussian 辅助函数假设”说成本项目首次提出。** [原文 Proposition 9.3、Conjecture 9.4](https://arxiv.org/pdf/math/0607446v2#page=39)。

### Hedenmalm：本项目圆盘目标的直接公开先例

Haakan Hedenmalm, *Bloch functions, asymptotic variance, and geometric zero packing*, Amer. J. Math. 142 (2020), 267–321；arXiv `1602.03358v3`，2020-03-01（v1 为 2016-02-10）。Definition 7.1.1、(7.1.2) 的顺序是先在每个圆盘对多项式取下确界、再取半径下极限；Conjecture 7.1.2 对每个正指数猜三角最优。指数 2 的候选 discrepancy 为约 $0.13763$，对应商约 $1.1596$。这是已知猜想，不是新问题；本项目如果闭合，只可声称在明确 Fourier 假设下得到其指数 2 情形。 [版本信息](https://arxiv.org/abs/1602.03358)；[原文 §7.1](https://arxiv.org/pdf/1602.03358v3#page=22)。

### 两个容易造成误报的“Abrikosov”先例

1. Aftalion–Serfaty, *Lowest Landau level approach in superconductivity for the Abrikosov lattice close to $H_{c2}$*，作者稿 2007-02-12，Selecta Math. 13 (2007), 183–202。Lemma 4.1 的上界用一通量 theta 试函数；第 7 页 “Open problems” 另问一般极小元的零点。它不能填补本项目任意态下界。 [作者原文](https://math.nyu.edu/~serfaty/glas9.pdf)。
2. Petrache–Serfaty, *Crystallization for Coulomb and Riesz Interactions as a Consequence of the Cohn–Kumar Conjecture*，arXiv `1908.09714v3`，2019-09-09，Proc. AMS 148 (2020), 3047–3057。Theorem 2 与 Corollary 4 **已经证明一个 Cohn–Kumar 条件蕴含**，但其对象是 renormalized Coulomb／Riesz、jellium 和球面对数能。第 6 页说的 GL Abrikosov 应用属于这个 $W$ 极限，未把一般 LLL 四次比值识别为三角值。 [原文 Theorem 2、Corollary 4](https://arxiv.org/pdf/1908.09714v3#page=6)。

Germain–Schwinte–Thomann 的 2024 预印本／2025 JEP 论文题名也容易误读：其主要结论是 LLL 演化的线性稳定性，三角稳定、矩形不稳定，不是所有态的能量全局最小值。[作者预印本记录](https://arxiv.org/abs/2404.06085)；[期刊 PDF](https://jep.centre-mersenne.org/item/10.5802/jep.298.pdf)。

## 3. 2026 年上游及跟进：新增核查信息

### 上游手稿 ①／②的 scope

本地藏本 ① *An atomic certificate for triangular-lattice universal optimality* 的 Theorem 1.2 与 ② *Universal optimality of the triangular lattice* 的 Lemma 6.2 是本项目所需 sharp Gaussian 输入。本轮对这两份藏本全文作 `Husimi|Abrikosov|Landau|Weyl` 搜索均未命中；这支持“LLL 不是该两篇明述应用”的有限判断。其证明正确性、归一化和确切使用版本须另由上游审查承担。网页 raw PDF 被工具以 `application/octet-stream` 拒绝读取，因此本轮这一条依赖已在项目保存的论文正文，不声称重新下载并比对了其哈希。 [①作者发布目录](https://github.com/openai/math/tree/main/preprints/An-atomic-certificate-for-triangular-lattice-universal-optimality-September-26-2026)；[②作者发布目录](https://github.com/openai/math/tree/main/preprints/Universal-optimality-of-the-triangular-lattice-September-23-2026)。

### 社区 Lean comparator 审查已比旧笔记记载更进一步

`oai-math-revised` 的 ①／②／④页面当前 “Notes” 区均显示无人工条目；自动收集区标明未由人核查。**不过它另外列出了实际 comparator 检查的报告**：2026-10-26，`AtomicGaussian`、`TriangularEnergy`、`TriangularGaussian` 为 accepted；`PlanarPacking` 在该次运行中超时。维护者的 `docs/LEAN_CHECKS.md` 说明被检查的 `lean/` 对应 OpenAI `fd4aeeb`（2026-10-08），并明确区分 kernel 接受与“形式化定义／陈述对应论文”的专业审阅；090 不在其列出的九个 definition-body 比较缺口之列。运行由 Claude Code 为维护者设置并监控，先编译模块再作 comparator，亦有说明。

本轮读到了维护者本人的方法与范围报告，但单个 `AtomicGaussian.log`、`TriangularGaussian.log` 及相应 statement 链接经 GitHub 和 raw 两种入口都返回 cache miss，未逐行复读日志，亦未本地重跑。因此正确表述是“维护者报告了指定版本 comparator accepted”；不能写“本轮独立认证了 Gaussian 证书”。这比旧笔记只有外部有限算术重算的记录更完整，同时仍不支持直接删去条件假设。 [②社区页及逐项链接](https://mathcommunity.github.io/oai-math-revised/papers/Universal-optimality-of-the-triangular-lattice-September-23-2026/)；[维护者的运行说明](https://github.com/mathcommunity/oai-math-revised/blob/main/docs/LEAN_CHECKS.md)。

维护者报告另链接 MathVet 的更完整运行；本轮没有继续核读该运行，故不计入已经验证的证据。社区页面的 “Existing issues” 检索 URL 返回 cache miss，不能据 “Notes: none” 宣称 GitHub 无相关评论。上游 `history.md` 被重新打开，最新可见条目为 2026-10-29；本轮没有逐 commit 审核 090 的所有源码变化。[上游历史](https://raw.githubusercontent.com/openai/math/main/history.md)。

### 近期论文与导读未给同一 LLL 推论

- Hedenmalm–Xie 的 `2610.14990v1`、`2610.15004v1`：arXiv 页面记提交日 2026-10-10。后一篇 §8 明确把 rescaled cell 的控制、recovery sequence、尖锐胞能及三角图样识别留作待做工作。模型为紧曲面 Green 势的指数能；它不提供本项目的两个矩比值 sharp 下界。[Uniform Green packing](https://arxiv.org/abs/2610.14990)；[Exponential Green energies §8](https://arxiv.org/html/2610.15004v1#S8)。
- Bétermin–Faulhuber–Steinerberger 的 *A variational principle for Gaussian lattice sums* 期刊页上线日期 2026-10-26，但其优化变量为晶格及平移 Gaussian 和，是 lattice polarization；不能把其 Gabor 推论当成全部 LLL 纯态的四次比值下界。[期刊原文](https://www.cambridge.org/core/journals/forum-of-mathematics-pi/article/variational-principle-for-gaussian-lattice-sums/32BFCFF6F2378F378ECCB25388A7C060)。
- 090 社区页链接的 *Latent Seminar* 导读（2026-10-06）范围仅为点配置、sharp Fourier packing 和 Coulomb；其自己明确只核读陈述、导言及部分证明机制。没有在其全文中看到 LLL/Husimi 推论。它可作为前向线索，不作数学正确性依据。[作者导读](https://lowrank.github.io/latent-seminar/OpenAI-Math/090-triangular-lattice-optimality)。

## 4. 双正 LP 的反例／阻碍核查

本轮针对 `double positive`、`doubly positive`、`positive definite`、`Delsarte`、`linear programming`、`Gaussian`、`Husimi`、`Abrikosov` 作组合检索，没有找到满足项目归一化而击穿 $\Theta_A$ 的原始反例。

确实存在证明 Cohn–Elkies LP 不 sharp 的原始工作：Cohn–Triantafillou 的 modular-form dual bounds 涉及维数 12、16、20、28、32；Rupert Li 的 discrete reductions 涉及 $3\leq d\leq13$、除去 8。它们讨论 sphere packing，也没有给出二维 $\alpha=1$ Gaussian 能量反例。不能把“LP 在别的维数有局限”移作本项目反证。[Cohn–Triantafillou，v2，2021-04-19](https://arxiv.org/abs/1909.04772v2)；[Li，v3，2022-11-06；Adv. Math. 2024](https://arxiv.org/abs/2206.09876v3)。

以下是本轮的逻辑边界判断，不是文献中另一个已知定理：

- 仅有 $q_j\geq0$、$q_0=1$、$\sum q_j=N$ 并不等于双正性；旧实验中的弱 LP 更小值不反驳 strong LP。
- 双正测度不一定能由纯态实现。但若 sharp 辅助函数成立，它已经给所有满足该配对及归一化的双正测度下界，额外纯态约束只会缩小竞争类。
- 若有人给出严格认证的双正测度，保持两个原点质量为 1 且 Gaussian 能量小于 $\Theta_A$，那会直接反驳所假设的 sharp 辅助函数或所用 Fourier／归一化条件。这不需要该测度来自 LLL 纯态。
- 固定任意胞的下界与三角值必能取到是不同命题。方形胞不与三角晶格公度不是下界反例。
- Fourier 权重等号条件与零点几何刚性不是同一结果；本次文献核查不能为后者提供缺失论证。

## 5. 本轮实际检索式与覆盖边界

下表记录本轮实际输入的主要检索式；精确题名与原文 URL 的直接打开另在上述来源中给出。所有检索在 2026-11-04 执行，近期搜索的截止参数取 `before:2026-11-05` 以包含当日可见材料。搜索引擎时间筛选与索引本身不保证完整。

| 目的 | 实际查询（同一格内多条） | 结果及限制 |
|---|---|---|
| 直接找同一条件蕴含 | `Abrikosov Husimi "Cohn" Fourier universal optimality`；`"Husimi" "universal optimality"`；`"universal optimality" "Abrikosov"`；`"Husimi" "Cohn-Kumar"`；`"Cohn" "Husimi" Abrikosov` | 找到 LP／Coulomb 先例，未找到目标 LLL 组合。 |
| 找早期表示与后续使用 | `"Nier" "2007" "Abrikosov" global minimum`；`"Husimi" "triangular" "bound" Fourier`；`"Husimi" "minimum" "1.1596"`；`"Nonnenmacher" "Cohn" optimality` | 定位 Nier、Nonnenmacher–Voros；原文核读结果见 §2。 |
| 找 LP 与相空间应用 | `"Abrikosov" "linear programming"`；`"Abrikosov" "Delsarte"`；`"Husimi" "linear programming" bound`；`Abrikosov linear programming bound triangular lowest Landau Cohn`；`"Abrikosov" "Fourier minorant"`；`"Abrikosov" "sharp" "minorant"` | 未找到直接应用；命中 sphere-spin anticoherence 等异模型，未作目标证据。 |
| 找反例与松弛障碍 | `"Abrikosov" "positive definite" lower bound`；`"double positive" "Gaussian" lattice energy counterexample`；`"Gaussian" "doubly positive" measure lattice`；`"doubly positive" measure "energy" Cohn`；`"double positivity" "linear programming" Gaussian lattice` | 检出高维 dual LP 线索，未检出二维目标反例。 |
| 查近期同一命题 | `"Abrikosov" "OpenAI" after:2026-09-22 before:2026-11-05`；`"Abrikosov" "Husimi" "optimality" after:2026-09-22 before:2026-11-05`；`"zero packing" "triangular" after:2026-09-22 before:2026-11-05`；`"Hedenmalm" "Abrikosov" "2026" proof` | 检出 Green packing 和近期格子论文；未定位同一推论。 |
| 查 090 社区跟进 | `"090" "OpenAI" "triangular" comments`；`"universal optimality" triangular counterexample 2026 OpenAI`；`site:github.com/mathcommunity/oai-math-revised "triangular"`；`site:github.com "Universal-optimality-of-the-triangular" "issue"` | 找到社区网页及 comparator 报告；单独日志与 issue 搜索入口读取失败，不能声称评论已穷尽。 |

未完成的核验：没有完整查遍 MathSciNet／zbMATH／Scholar 引用图；没有联系上述作者；没有全量审查未索引讲义、会议视频、个人通信及所有 fork；没有重跑上游 Lean 或有限证书；没有从源头复核整个 sharp 函数构造。故本报告的最终优先权用语限于：**“这一具体条件推论在本次检索和原文核查范围内未见。”**

## 6. 对论文初稿的建议口径

可写：我们证明一个条件性转移定理；在二维 Gaussian 的 sharp Fourier minorant 假设下，任意磁环面 LLL 纯态的 Abrikosov 比值至少为三角值，并经已证明的局部化论证得到逐圆盘可变多项式的指数 2 zero-packing 极值。假设可由上游 ① Theorem 1.2 或 ② Lemma 6.2 的陈述提供。

应紧随其后注明：四次矩的磁平移表示已有 Nier 先例；纯态相关的 Fourier 自对偶已有量子相空间文献；能量 LP 框架与 sharp 二维猜想来自 Cohn–Kumar；本稿不在条件推论中重新证明上游证书，不把热力学最小值等同于所有极小态的零点刚性。不要声称首次，也不要把 090 的 Coulomb 结论当作这条 LLL 证明的必要输入。

## 7. 用户指定补充检索跟踪

本节按用户新指定的 [补充检索报告](prior-art-search-2026-11-04.md) 追踪四条原始来源；该报告保留原样。本节实际重新核读原文，不能将其 OpenAlex／GitHub API 检索覆盖自动计为本轮独立重复的覆盖。Callens、Cynamon 在这里仅作本地检索线索；没有展开 G2 稳定性审查。

### 7.1 核实后的书目信息

| 建议引用键 | 作者、准确题名 | 本轮核读版本和正式出版信息 |
|---|---|---|
| `FaulhuberStrohmer2024` | Markus Faulhuber and Thomas Strohmer, *Quantum paving: When sphere packings meet Gabor frames* | [arXiv:2408.08975v1](https://arxiv.org/abs/2408.08975v1)，2024-08-16；本轮定理编号按此 21 页版本，尤其 §8、Theorem 8.2。可用 [arXiv DOI](https://doi.org/10.48550/arXiv.2408.08975)，不在本节推定某个期刊版本。 |
| `Haldane2011` | F. D. M. Haldane, *Self-duality and long-wavelength behavior of the Landau-level guiding-center structure function, and the shear modulus of fractional quantum Hall fluids* | [arXiv:1112.0990v2](https://arxiv.org/abs/1112.0990v2)，2011-12-06；v1 为 2011-12-05。4 页；[arXiv DOI](https://doi.org/10.48550/arXiv.1112.0990)。记录没有列正式期刊 DOI。 |
| `GaoEtAl2025` | Qiang Gao, Ryan A. Lanzetta, Patrick Ledwith, Jie Wang and Eslam Khalaf, *Bootstrapping the Quantum Hall Problem* | 正式刊于 **Phys. Rev. X 15, 031034 (2025)**，2025-07-31；[DOI:10.1103/csnn-vjhn](https://doi.org/10.1103/csnn-vjhn)。原文细节本轮核读 [arXiv:2409.10619v2](https://arxiv.org/abs/2409.10619v2)，历史日期 2025-04-18；v1 为 2024-09-16。引用年份宜用正式刊物的 2025，或明说 2024 预印本。 |
| `ManinMarcolli2023` | Yuri I. Manin and Matilde Marcolli, *Cohn–Elkies Functions from Gabor Frames* | **Complex Analysis and Operator Theory 17, article 93 (2023)**，出版商记上线日 **2023-08-03**；[DOI:10.1007/s11785-023-01398-w](https://link.springer.com/article/10.1007/s11785-023-01398-w)。正文核读 [arXiv:2212.06778v1](https://arxiv.org/abs/2212.06778v1)，2022-12-13，27 页。 |

Gao 等人的在线 HTML 首部另显示 2026-08-24；这里以 arXiv submission history 和正式 PRX 记录区分版本时间，不把渲染页日期当作 v3。Manin–Marcolli 的出版日期采用出版商页面，而不是二手索引的 8 月 8 日。

### 7.2 Faulhuber–Strohmer 的 Theorem 8.2 究竟最小化什么

§2 的 $A_\Lambda,B_\Lambda$ 是固定 Gaussian 窗口 $\varphi$ 的 Gabor 框界，随后在固定相空间采样密度下改变 $\Lambda$。Theorem 8.2 前一行定义

$$
B_\Lambda\leq\widetilde B_\Lambda
:=\frac{1}{\operatorname{vol}(\mathbb R^{2d}/\Lambda)}
\sum_{\lambda^\circ\in\Lambda^\circ}|V_\varphi\varphi(\lambda^\circ)|.
$$

定理用 CKMRV 普适最优性证明：$d=4,12$ 时，$E_8$ 和 Leech 格在相应相空间维数最小化 **$\widetilde B_\Lambda$**。它没有把任意维数、任意密度下真实的最优框界 $B_\Lambda$ 都识别为该估计。§8 的二维已知框界结果另受**偶整数采样密度及格子类**限制。这里的采样密度不是本项目磁环面通量整数 $N$，不能互换。[原文 §§2、8，PDF 第 16–17 页](https://arxiv.org/pdf/2408.08975v1#page=16)。

**正文归属：** 可以称它为“Gaussian 相空间算子与晶格能量最优性的相邻联系”，并准确提到其 Theorem 8.2 优化一个 Gaussian 上框界估计。不能写成该文已经由普适最优性得到所有态的 Husimi $L^2$／LLL $L^4$ 下界。其全文 `Abrikosov` 文本搜索未命中，所核读定理也不含本项目结论。

### 7.3 Haldane 的自对偶不是任意纯态公式的直接同义表述

Haldane 式 (10) 对 **$s(q)-s_\infty$** 给出辛 Fourier 自对偶，其中 $s_\infty=\nu+\xi\nu^2$，$\xi=+1$ 为玻色子、$-1$ 为费米子。原文明确假设无额外内部自由度、密度矩阵平移不变；不要求旋转不变。有限磁环面的式 (26) 使用 $1/N_\Phi$ 的有限辛 Fourier 求和。[原文式 (10)、(26)](https://arxiv.org/pdf/1112.0990v2)。

**需要收窄补充报告中的一句话：** “单粒子环面版即性质 (2)–(3)”不能不作进一步归约就作为引用断言。Haldane 的对象是平移不变的多体导心结构函数，带背景扣除及统计符号；本项目对象是任意纯态的非负平移重叠模方。两者有关联，但假设与归一化不同。正文应把 Haldane 放在多体相关的背景段；任意纯态 Weyl 模方的直接先例仍主引 Ozorio de Almeida–Vallejos–Saraceno (2004/2005) 与 Saraceno–Ozorio de Almeida (2018)，并在本稿自证有限群恒等式。

### 7.4 Gao 等人是相关的 positivity bootstrap 先例

§III.2 式 (12) 给 Haldane 对偶，正文随后明确只研究费米子。§III.4 式 (23) 的优化问题是最小化结构因子的能量泛函，同时施加 Haldane 对偶与 2RDM 正性约束；正性实现为线性矩阵不等式，数值部分用 SDP。它不是仅在采样点观测正性的试验：必要约束给能量下界的机制有分析依据，实际数值精度和全 sharp 定理仍是另外的问题。§IV 应用于相互作用 LLL 电子，包含 screened Coulomb；没有识别本项目的 Abrikosov 常数。[原文 §§III.2–III.4，式 (12)、(23)](https://arxiv.org/html/2409.10619v2#S3)；[正式 PRX 原文记录](https://journals.aps.org/prx/abstract/10.1103/csnn-vjhn)。

**正文归属：** 应引用为“在 LLL 中以对偶与正性约束作能量凸松弛”的明确前例，承认该思想并非本项目首创。随后说明本稿的区别是单态四次比值、有限 Weyl 重叠测度和解析 sharp Fourier 证书。不要把他们使用的 2RDM 半正定约束等同于本项目仅需的标量双正 LP，也不要用“只有数值”抹去其下界原理。

### 7.5 Manin–Marcolli：从 Gabor 双窗构造 packing 辅助函数

本轮核读 Definition 1.1、Theorem 2.8 及 Proposition 2.9。Theorem 2.8 在其临界格、框条件、参数范围与近似 Wexler–Raz 双窗假设下构造 sphere-packing 的 Cohn–Elkies 函数；要求是截断半径外 $f\leq0$、$\widehat f\geq0$。Proposition 2.9 将 sharp 的原点比值另列为附加条件。因此“它从 Gabor 框架构造 Fourier 证书”是准确归属，“它已经提供二维 $\alpha=1$ sharp Gaussian energy minorant”则没有这份原文支持。[原文 Theorem 2.8、Proposition 2.9，PDF 第 20–23 页](https://arxiv.org/pdf/2212.06778v1#page=20)。

**正文归属：** 放在与时频分析的联系中，用一句话说明 Gabor 框架也被用于构造 sphere-packing LP 辅助函数；不把该文列为主证明依赖。本次仅核对陈述和所需区分，未重新证明其全部构造或声称期刊版与预印本逐式相同。

### 7.6 可直接纳入英文引言的归属段落

下面是本项目拟用措辞，不是上述来源的逐字引文；引用键对应 §7.1。

> Related uses of phase-space duality and positivity appear in quantum Hall theory. Haldane derived a self-duality for the guiding-center structure function of translation-invariant many-body states, and Gao et al. combined this constraint with reduced-density-matrix positivity to obtain energy bounds by semidefinite programming. Our argument instead uses the overlap measure of a single magnetic-periodic lowest-Landau-level state and a sharp Fourier minorant for the Gaussian. Connections between Gaussian Gabor systems and lattice optimization were developed by Faulhuber and Strohmer, while Manin and Marcolli constructed sphere-packing auxiliary functions from Gabor-frame duality.

建议将 Haldane、Gao 的引用紧贴前两句，将 Faulhuber–Strohmer、Manin–Marcolli 紧贴末句。另在介绍纯态重叠表示时引用本报告 §2 的 Nier 和量子相空间论文，不用这四篇代替更直接的来源。若要具体写 Theorem 8.2，必须保留 $\widetilde B_\Lambda$ 这个限定。

本节新增实际操作：直接打开四个 arXiv abs/PDF/HTML；在原文查 Theorem 8.2、Theorem 2.8、Haldane duality、式 (10)/(26)、N-representability；搜索精确题名配 DOI；打开 Manin–Marcolli 出版商页与 Gao 等人的 PRX 页。部分 PDF screenshot 返回 cache miss，但同一 PDF 的全文文本和定理定位读取成功。本节没有联系作者或发布任何内容。
