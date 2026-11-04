# LLL 环面刚性与稳定性：先行结果核查

核查日期：2026-11-04。承接 [原补充检索](prior-art-search-2026-11-04.md) 与 [已核原文审计](audit-prior-art-2026-11-04.md)，两份旧文件未改。本轮专查 [整数壳刚性](torus-rigidity-2026-11-04.md)、固定胞 Hessian／态与零点平方根估计，以及 [统一真壳层矩估计](lll-shell-stability-2026-11-04.md)；不重复一般 Abrikosov 标量下界的大范围检索。只以原始论文、作者／维护者自己的发布页面作范围判断。检索与数学证明审核分开。

## 1. 结论与应保留的归属

**最新更新见 §7。** 下列第2项记录 Gaussian-family 方法的阶段性结果；完整插值输入后来把率提高为线性，并扩展为任意 compact radial test 的误差界。§7 单独核查这一更强结论的先例，未据此主张优先权。

**不能把“三角态有正 Hessian、固定周期胞内局部稳定、随通量增大出现软模”笼统称为新结果。** Nier 2007 给出多通量三角胞的完整 Hessian 谱和局部极小性讨论；Germain–Schwinte–Thomann 2025 严格研究 LLL 条带线性稳定及低频二次色散。有限 Weyl 最小支撑态的 stabilizer／chirp 分类亦已有 Nicola 2023 与量子信息文献。

本轮实际核读范围内，**未找到**下列两个完全相同的公开定理：

1. 任意形状、任意整数通量磁环面上，纯态的 overlap 测度只落在整数三角壳层，便强迫其为旋转三角格 comb，并据此在严格零集条件下完成 Abrikosov 等号分类。
2. 由全参数 Gaussian 证书控制纯 LLL overlap 测度，在任意固定频带得到通量、胞形一致的真 Eisenstein 壳层矩界 `δ exp(O_S(√log(1/δ)))`，从而对每个 θ<1 有 δ^θ 界。

“未找到”不是优先权证明。尤其旧报告中的 Cynamon 2026 线索本轮未成功取得原文，不能宣布已排除重叠。固定胞 `distance ≤ C_cell√δ` 的指数本身是非退化极小值的标准 Taylor 后果；其新意只能来自本项目新增的全体等号态分类、严格非退化证明及完整适用范围。

## 2. 与固定胞正 Hessian 最直接重叠的原始来源

### Francis Nier，2007

*À propos des fonctions thêta et des réseaux d’Abrikosov*，Séminaire É. D. P. 2006–2007，Exposé XII。

本轮重新核读 [PDF 正文 XII–19，Proposition 6.1 与 Corollaire 6.2](https://www.numdam.org/article/SEDP_2006-2007____A12_0.pdf#page=20)，以及 [XII–23–24，§7(c)–(g)](https://www.numdam.org/article/SEDP_2006-2007____A12_0.pdf#page=24)。设 τ=e^(2πi/3)，放大参数 ℓ>1，Hilbert 空间维数为 ℓ²。Proposition 6.1 给单位球上三角 theta 态的 Hessian 特征值公式；Corollaire 6.2 陈述局部极小。正性 (6.1) 在文中借助数值检查，§7(e) 解释如何用导数、Taylor 展开和细网格使检查严格化，不能误写为该文已提供所有这些认证细节。§7(c) 明确讨论非退化以及涡旋增多时鲁棒性降低；§7(g) 仍将全局最小化列为开放。

**对本项目的影响。** 应引用此谱公式与局部结论。本轮若给任意兼容胞、纯解析的严格正性和全局到等号集合的定量估计，可以写为不同证明或范围扩展；不能说“首次发现正 Hessian”。本次数值 Bloch 分块也有直接先例。

### Pierre Germain、Valentin Schwinte、Laurent Thomann，2025

*On the stability of the Abrikosov lattice in the lowest Landau level*，J. Éc. polytech. Math. 12 (2025)，585–640，DOI [10.5802/jep.298](https://doi.org/10.5802/jep.298)。本轮期刊 PDF 直开返回 403，实际核读作者 [arXiv:2404.06085v2 原文](https://arxiv.org/html/2404.06085v2)。

定位：§1.5–1.6、Theorem 1.2、§5.3 Proposition 5.4／Lemmas 5.5–5.6，以及 Theorems 5.10–5.11。其主要稳定性对象为保留一个磁周期的条带扰动和 LLL 演化线性化；定理给带低频权的 L² 稳定与 t^(−1/3) 衰减，色散 μ(ξ)∼cξ²。矩阵参数满足 a>b>0；§2 另建立双周期胞的有限维 Hamilton 系统。§1.6 仍区分待解决的一般及非线性稳定问题。

**边界。** 这不是任意通量环面所有态的全局等号分类，也不是本项目真壳层矩定理；但本轮的软模、长波退化不能不加归属地包装成首次发现。由色散与 Hessian 的关系推断相邻结论时，必须核对范数和周期约束，不能直接混称两个稳定性定理。[原文 Theorem 1.2 与讨论](https://arxiv.org/html/2404.06085v2#S1.SS5)。

### Israel Michael Sigal、Tim Tzaneteas，2011／2016

[Stability of Abrikosov lattices under gauge-periodic perturbations](https://arxiv.org/abs/1110.5988)，Nonlinearity 25 (2012)，1187–1210，研究接近 Hc2 的完整时间依赖 GL 模型，扰动保留给定格的规范周期；稳定阈值依赖 κ 与 β(τ)。[On stability of Abrikosov vortex lattices，v2](https://arxiv.org/abs/1308.5446v2) 则处理有限能量扰动及明确的奇偶条件。本轮对这两项核读摘要与元数据，未逐式复审全部 Hessian 推导。

**边界。** 已有严格 Abrikosov 动力学稳定定理；模型包含磁势和 GL 参数，不能直接充当固定磁场纯 LLL 四次比值的等号分类，也不能因本项目有新局部估计就概括称“此前没有 Abrikosov 稳定性定理”。

## 3. 纯态支撑刚性的已有部分与本轮较特殊的部分

### Fabio Nicola，2023：最小 STFT 支撑的完整分类

*The uncertainty principle for the short-time Fourier transform on finite cyclic groups: Cases of equality*，J. Funct. Anal. 284(12) (2023)，109924；[DOI](https://doi.org/10.1016/j.jfa.2023.109924)，本轮核读 [arXiv:2204.14176v1，Theorem 1.2](https://arxiv.org/pdf/2204.14176#page=3) 及 §3。

对非零 f,g∈ℓ²(Z_N)，`|supp V_g f|≥N`。等号当且仅当 STFT 支撑为阶 N 子群的陪集；定理同时给出相应平移、调制及 chirp 型极值函数，适用一般正整数 N。§4 Proposition 4.1 给有限 Abelian 群的部分推广。

**不能声称新。** 一旦已经知道纯态 Weyl 支撑恰有 N 点，从最小支撑得到 subgroup／stabilizer 的思路与分类已有先例。**尚未由该定理覆盖的步骤**是本轮从整数 Eisenstein 壳条件推出最小支撑：允许零集可以大于 N，例如 N=49 有 133 个类；尤其 split 素数上的算子值 `XY=0 mod p^n` 支撑引理与排除辅助因子纠缠，并非 Nicola 的最小支撑假设本身。本轮未在所查文献定位到这个特定算术升级，但应继续查该引理能否从更一般时频支撑结果推出。

### Discrete Hudson 与 robust stabilizer 文献

David Gross，[Hudson’s Theorem for finite-dimensional quantum systems](https://arxiv.org/abs/quant-ph/0602001)，J. Math. Phys. 47 (2006)，122107：奇数维纯态的非负 Wigner 函数刻画 stabilizer；并非只要 Weyl 模方非负便能应用。项目的 q≥0 是自动成立的，不能拿来替代 Wigner 非负性。

David Gross、Sepehr Nezami、Michael Walter，*Schur–Weyl Duality for the Clifford Group with Applications: Property Testing, a Robust Hudson Theorem, and de Finetti Representations*，Commun. Math. Phys. 385 (2021)，1325–1393。本轮核读 [期刊 Theorem 8.4](https://link.springer.com/article/10.1007/s00220-021-04118-7)：奇数局部维数 d 的纯态存在 stabilizer，fidelity ≥1−9d² sn(ψ)，其中 sn 是 Wigner sum-negativity；[作者版本](https://arxiv.org/html/1712.08628v3#S8)。

**边界。** 定量“接近 stabilizer”已经是成熟主题，平方根态距离也并非新的形式。其亏损是 Wigner negativity／测试失败率，未给 Abrikosov Gaussian 亏损到特定三角 stabilizer 的比较，亦不直接解决偶数、任意复合循环通量上的 Eisenstein 支撑问题。

## 4. 任意胞等号分类与固定胞平方根后果

旧审计已经核过 Nonnenmacher–Voros 1998 的 lattice-state 最优与一般纯态猜想、Nier 多通量表示及 Aftalion–Serfaty 的问题表述。本轮沿该线核对，未发现可直接替代 `torus-rigidity-2026-11-04.md` 的任意胞整数壳定理。应避免从旧文“全局问题开放”的历史陈述推断 2026 年仍无人解决；当前判断只来自本次定向检索范围。

本轮 fixed-cell `C_cell√δ` 的适当表述是：在外部证书严格性、全部等号态分类以及相位商后的正 Hessian 都闭合后，用有限维紧性把小亏损限制到等号态邻域，再以 Taylor 得态距离平方根界；固定胞范数等价与简单零点的局部稳定性给零点匹配估计。这是**本项目的逻辑定位判断**，不是声称某一原文已经完整陈述该推论。不要把惯常有限维机制或指数 1/2 本身单独包装成新技术。

## 5. 通量统一的真壳层矩与 Gaussian 稳定性先例

Böröczky–Radchenko–Ramos，[A quantitative stability result for the sphere packing problem in dimensions 8 and 24](https://arxiv.org/abs/2303.07908v2)，J. Reine Angew. Math. 808 (2024)，241–270：使用 magic functions 得 E8／Leech 的定量稳定；格子情形有密度亏损 ε 对应 O(√ε) 近似，周期情形给大窗口局部结晶。它是“辅助函数余量→结构稳定”的明确先例，维数、目标能量和对象都不同，不能直接代替二维 LLL overlap 的真壳层矩。[作者摘要及版本](https://arxiv.org/abs/2303.07908)。

上游 OpenAI 二维 Gaussian 论文的 [作者源文件导言及定理范围](https://raw.githubusercontent.com/openai/math/main/preprints/Universal-optimality-of-the-triangular-lattice-September-23-2026/build/sections/01-uniform-gaussian-theorem.tex) 针对密度一的平面点配置及完全单调对势。已有 [前轮审计 §3](audit-prior-art-2026-11-04.md) 核过 sharp 证书及 LLL 关键词范围；本轮不重新把上游数值／Lean 验证计为完成。

本轮未检出项目 §8 所述“一个 α=1 的 Abrikosov 亏损，配合所有 α 的 Gaussian 比较，排除假插值壳层并得到 `δ exp(O_S(√log(1/δ)))` 真壳层矩”的相同结论。它的可区分部分是：测度为纯态 Weyl overlap 梳状测度，结论对所有通量和胞形一致，且区分插值节点集与真正 Eisenstein norm 集。单个固定频带的“余量≥c·距离² ⇒矩≤δ/c”本身是直接积分，不能作为新的普遍稳定性原理。

### 必须保留的未决近期线索

旧报告称 Cynamon，*Sharp mixed-potential Fourier pairs and planar universal optimality*，Zenodo 23827152（2026-10-30）含点配置定量结论。本轮尝试 [记录页](https://zenodo.org/records/23827152)、[记录 API](https://zenodo.org/api/records/23827152) 及精确题名／作者搜索；网页工具不可访问，独立 HTTP 读取因本环境 DNS 失败，搜索未取得原文。因此这里**没有独立确认作者、日期、定理或覆盖范围**，更不能确认“不重叠”。同样，旧报告只有“Leblé 2025”而无准确篇名，本轮未定位到对应的直接 LLL 稳定性原文，故不把这条模糊线索列为已核结论。

### 一个已排除的标题误报

MColbrook/AIM 当前目录将 #234 标为 *Global optimality of the Abrikosov triangular lattice* 已解决。本轮打开维护者 [问题原文](https://github.com/MColbrook/AIM/blob/main/problems/234-abrikosov-global-crystallization.md)，其目标是 Sandier–Serfaty 的平面 Coulomb 重整化能，链接 OpenAI 对应 companion；页面注明审查日期 2026-10-13，属陈述范围比对，未宣称完整 Lean 认证。**这不是新的 LLL 多通量等号分类或本项目壳层估计。** 不应仅凭题名据此判定本项目已被覆盖。

## 6. 实际检索覆盖与可用措辞

本轮主要实际查询如下；题名和原文 URL 的直接打开另见各节。

| 目的 | 实际查询示例 | 所得边界 |
|---|---|---|
| 任意通量／等号 | `Abrikosov parameter minimizers arbitrary flux torus equality triangular lattice stability`；`Abrikosov torus minimizer equality classification stabilizer`；`lowest Landau level crystallization equality minimizers torus`；`Abrikosov rigidity torus minimizers` | 未检出同一整数壳分类；大量 Coulomb/Wigner/toric 异模型命中已排除。 |
| Hessian 与态／零点率 | `Abrikosov lattice lowest Landau level stability Germain Schwinte Thomann Hessian`；`Abrikosov Hessian Nier local minimum`；`Abrikosov stability square root zeros`；`Abrikosov quantitative stability torus Hessian` | 原文定位 Nier 与 GST；未找到同一全局 fixed-cell 零点匹配定理。 |
| 有限纯态支撑 | `ambiguity function minimal support stabilizer finite`；`ambiguity function support equality finite groups`；`short-time Fourier support stabilizer`；`Eisenstein Weyl pure support` | 找到 Nicola 最小支撑分类与 Gross 系列；Eisenstein 查询大量误中 Eisenstein series，不计为相关先例。 |
| Gaussian 真壳层 | `quantitative Gaussian universal optimality triangular stability Cynamon`；`Gaussian true shells stability triangular`；`quantitative stability Gaussian energy lattice`；`lowest Landau level shell stability Fourier`；`Gaussian near-linear triangular stability` | 未检出同一 near-linear overlap 矩定理；BRR 是方法先例，Cynamon 未取到原文。 |

没有完整查询 MathSciNet／zbMATH／Google Scholar 前向引用图，没有核读所有未索引讲义、博士论文与近期 Zenodo 项目，没有联系作者。不能使用“首次”“此前无人知道”等措辞。

建议正文口径：**“我们在明确的严格／定量 Gaussian 证书假设下，证明任意磁环面的整数壳纯态刚性及其等号分类，并得到固定胞的定量后果与通量统一的有限频带真壳层矩估计。Hessian 及 LLL 线性稳定的先行研究见 Nier、Germain–Schwinte–Thomann；有限最小 Weyl 支撑的结构见 Nicola 和 stabilizer 文献。”** 此处“证明”仍以前述本项目数学审查通过为前提，本文献报告本身不认证证明。

## 7. 补充审计：任意径向测试插值与统一线性估计

本节在同日追加，取代 §5 将 near-linear 视为当前最强候选的定位。新候选是：对每个紧支撑光滑径向测试函数 φ，以及满足 Fourier 对偶、正性和两侧原点质量归一化的测度 μ，有

\[
 \left|\int\varphi\,d\mu-\sum_{a\in A}\varphi(a)\right|
 \le C_\varphi\delta_1(\mu).
\]

若该推导闭合，选择在真正 Eisenstein 壳层为零的非负 φ，可得固定频带的真壳层二阶矩 `M_E(S)≤C_Sδ`。这比依赖多个 Gaussian 参数并优化尺度的 near-linear 路线更强；本文献审计不代替该新推导的数学审查。

### 7.1 原子证书原文支持到哪一步

核读本地 [atomic source](../papers/00_openai_090/An-atomic-certificate-for-triangular-lattice-universal-optimality-September-26-2026/build/main.tex) 的 §3.3、§5.2、§6.2，并打开对应 [作者公开源文件](https://raw.githubusercontent.com/openai/math/main/preprints/An-atomic-certificate-for-triangular-lattice-universal-optimality-September-26-2026/build/main.tex)。可复查标签为 `prop:exact-interpolation`、`analytic:schur-tail`、`analytic:tail-inverse-bound` 以及 `lem:curvature-envelopes`。

原文命名命题以 Gaussian 目标及指定固定列为输入；它没有陈述上述 linear observable 定理。但证明中的 Schur 逆作用于完整的有限维加 ℓ¹ 尾空间，算子与目标数据无关。曲率引理同样按系数范数估计，并不要求系数来自 Gaussian 数据。唯一性仅限于指定列族的系数解，不能扩大为整个径向 Schwartz 类的唯一性。

**由原文提取的推论，而非原文定理原句：** 将固定输入列取零，给第一侧指定 φ 的正节点值和导数、给 Fourier 侧指定零 jets；φ 紧支撑，故目标序列有限支撑。沿同一逆求解并使用 Schwartz 收敛与曲率界，应能构造相应插值对。这一来源归属必须写清：逆和列估计属于上游，测试数据的选取及其稳定性应用属于本项目的推导。

从插值到线性稳定还需本项目核实：阻尼归一化后的残差在所有正节点二阶消失；全半轴的二阶导界与基准证书两侧余量有一致的衰减尺度；原点项按两侧质量准确相消；所有测度配对合法。这里不能把 Gaussian 命题的“正性”自动转给任意 φ 的插值函数；所需的是**绝对值残差受基准余量支配**。当前检索未在该 source 发现此应用的明确陈述。

### 7.2 已存在的方法先例及实际区别

| 原始来源 | 本轮核查的准确范围 | 对新颖性措辞的限制 |
|---|---|---|
| Cohn–Kumar–Miller–Radchenko–Viazovska，[Universal optimality of the E8 and Leech lattices and interpolation formulas](https://arxiv.org/html/1902.05438v3)，Ann. Math. 196 (2022)，983–1082，Theorems 1.7、1.9 | 在维数 8、24，径向 Schwartz 函数与相应半径处的函数／Fourier 值及一阶导的四组快速衰减序列同构。§1.5 由势的节点数据构造 sharp auxiliary。已同时核读本地 `paper.md`。 | 任意数据插值、用插值构造非 Gaussian 势的辅助函数，均已有明确先例。不能称这些抽象步骤首次出现；该定理未直接给二维统一线性观测量估计。 |
| N. T. Sardari，[Higher Fourier interpolation on the plane](https://arxiv.org/pdf/2102.08753)，v2 (2021)，Theorems 1.7、1.8、§6 | 平面 Fourier 插值；Theorem 1.7 构造无穷多个在全部三角真壳层两侧二阶消失的径向 Schwartz 函数，证明全类不唯一；§6 用周期稀疏超集处理真壳层。 | 二维、周期节点超集、双侧二阶消失已有先例。此处不可声称得到整个径向 Schwartz 类的唯一插值；本轮未见该文给 Gaussian 亏损的线性稳定结论。 |
| J. P. G. Ramos–M. Sousa，[Perturbed interpolation formulae and applications](https://arxiv.org/abs/2005.10337)，Analysis & PDE 16 (2023)，2327–2384，[期刊全文](https://msp.org/apde/2023/16-10/apde-v16-n10-p03-s.pdf) | 已核摘要和期刊导言：用泛函分析研究节点扰动后的插值，包括 Radchenko–Viazovska 与 8／24 维 Fourier 导数插值。 | 算子可逆性及其扰动稳定也不是新的一般机制。该文的“稳定”是插值节点扰动，不能据此认定其已证明能量亏损稳定；本轮未逐条审查全篇应用。 |
| T. Leblé，[The hexagonal lattice is universally locally optimal](https://arxiv.org/html/2511.03353v1)，2025，Theorems 1–2、Proposition 3.1 | 本轮已定位并核读此前模糊的 Leblé 线索。小的有界点位移下，Gaussian 及完全单调势局部最优；Prop. 3.1 将 Gaussian 亏损下界为第一邻壳位移二阶量或频谱二阶量，常数与周期大小无关。 | “二维、周期统一、二阶结构量线性受亏损控制”已有局部点配置先例。其前提是已知小的有界位移，量是位移／谱量；没有直接覆盖所有归一化双正测度或 LLL overlap 的任意径向测试值。 |

Leblé 本地来源为 [已下载原文转写](../papers/04_related/leble_hexagonal_lattice_locally_optimal/paper.md)，下载日志确认 arXiv `2511.03353`。此条补充并修正 §5“未定位准确篇名”的检索状态，不将点配置命题误记成 LLL 定理。Böröczky–Radchenko–Ramos 的辅助函数余量稳定先例仍按 §5 保留。

### 7.3 Cynamon 与检索边界

优先检查了 `papers/`、`fourier_stability_proposal/`、`gl_lattice_notes/` 的文件名及 `.md/.tex/.json/.txt` 内容，检索 `Cynamon`、`23827152`、`Sharp mixed-potential` 及题名片段；没有找到原文文件或独立书目记录，命中仅是旧报告及本报告的转述。追加检索没有重试 Zenodo API，也没有尝试绕过访问限制。公开网页的精确题名／作者搜索仍未得到可核读原文。因此不能确认该条存在何种定量定理，更不能以“未找到”论证本项目不与之重叠。

实际新增查询包括：`"radial" "interpolation" "linear stability" "Gaussian" lattice`；`"universal optimality" "test functions" stability`；`"Fourier interpolation" "stability" "universal optimality"`；`"interpolation" "slack" "universal optimality"`；`"Cynamon" "Sharp mixed-potential Fourier pairs"`；`"Gaussian" "universal optimality" "linear stability"`。大量径向基数值分析及异模型命中未计入先例。

**当前可用定位：** 在明确引用上游二维插值逆与余量界的前提下，本项目拟推出对所有适用双正测度的、单个 Gaussian 亏损控制的径向光滑观测量线性估计，再应用于通量／胞形统一的真壳层矩。这个完整陈述在本次有限检索中未见现成来源。不能将它缩写成“首次线性 Gaussian 稳定性”，也不能将“任意测试插值＋余量积分”整体描述成新的一般原理。证明闭合后，应将旧 near-linear 定理降为另一条路线或较弱推论，而不作为最强结果。
