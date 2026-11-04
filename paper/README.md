# LLL / Abrikosov 条件论文初稿

2026-11-04。题目：*A sharp Gaussian certificate and the Abrikosov ratio in the lowest Landau level*。

[完整 PDF](abrikosov_gaussian_certificate.pdf) · [LaTeX 源文件](abrikosov_gaussian_certificate.tex) · [审查结论与范围](REVIEW.md)

## 稳定性与刚性补篇

[补篇 PDF](stability_and_rigidity.pdf) · [主源文件](stability_and_rigidity.tex) · [新一轮审查记录](STABILITY_REVIEW.md)

当前补篇为32页；已完成两遍编译、全部页面的渲染检查、交叉引用与文件链接检查。数值结果与解析证明分开保存，详见审查记录。

补篇在更强、明确区分的 atomic 输入下证明：有限频带内真三角壳层的统一线性矩界、径向光滑观测量的线性误差、纯态环面等号的三角分类，以及固定胞状态与零点的平方根稳定性。近线性滤波路线作为使用较弱输入的独立证明保留。

同时给出三类解析反例，划清固定胞结论的边界：慢相位态排除通量一致的全局 Hilbert 距离模量，并排除零点 RMS 的大于 1/4 次幂统一率；局部投影核缺陷排除全局最大零点距离模量；两晶粒拼接再投影排除到单一全局三角格的任何通量一致 RMS／Wasserstein-2 趋零模量。后者允许比较格的任意相容取向、任意平移及任意匹配。局部窗口分别选择取向和平移的稳定性仍待研究。

完整插值与刚性论证分别位于 [linear_shell.tex](parts/linear_shell.tex) 和 [torus_rigidity.tex](parts/torus_rigidity.tex)；零点反例位于 [zero_soft_mode.tex](parts/zero_soft_mode.tex)、[localized_defect.tex](parts/localized_defect.tex)、[two_grain.tex](parts/two_grain.tex)。这些结果不是原稿 Hypothesis 1.1 单独的推论；补篇逐项列出 (IZ)、(AF)、(AI)。作者名单、上游条件性及独立人工复核状态仍与原稿相同。

这份初稿把 Gaussian Fourier 证书作为显式 Hypothesis 1.1，并从头证明它如何推出任意整数通量磁环面上的纯 LLL 态下界，再转到允许每个圆盘重新选择多项式的极限问题。没有声称本轮认证了上游证书，也没有把 GPT 审查称作独立人工复核。作者名单尚未填写，交由实际合作者商定。

## 正文内容

- 任意胞形、任意相容边界相位下的维数、磁平移与投影证明。
- Gaussian 四次矩展开、纯态 Fourier 正性、两个单位原子的归一化及精确 LP 余项恒等式。
- 磁通无关的投影误差、允许边层质量集中的局部化、圆盘 $O(R^{-1/3})$ 误差。
- 直接正方环面试函数给出的 $E_{\rm Ab}=-1/(2\Theta_\triangle)$，并注明它与已有 GL 体能公式的关系。
- Hedenmalm 指数 2 问题、固定多项式量词的区别、有限零点改动对几何刚性结论的限制。

## 文献与引用

已纳入用户指定的 [prior-art-search-2026-11-04.md](../gl_lattice_notes/prior-art-search-2026-11-04.md)。该文件保留原样；其中的新线索另查原始论文，核查结果在 [文献审查 §7](../gl_lattice_notes/audit-prior-art-2026-11-04.md)。正文引用 Nier、Nonnenmacher–Voros、Cohn–Kumar、量子相空间纯态相关、Hedenmalm、Kachmar，以及补充报告提到的 Faulhuber–Strohmer、Haldane、Gao 等和 Manin–Marcolli。

两项范围修正已进入正文：Haldane 的多体结构函数不直接等于本稿任意纯态重叠测度；Quantum paving 的 Theorem 8.2 优化 $\widetilde B_\Lambda$，不能扩张为所有纯态的四次范数定理。补充报告的 OpenAlex/GitHub 检索覆盖作为其报告的工作记录引用，没有伪称本轮全部重跑。

当前只能说“实际检索和原文核查范围内未找到同一完整条件推论”；不能由此确认首次。没有联系任何作者或公开发布。

## 编译

安装有 LaTeX 的环境中，从任意目录运行：

~~~powershell
pwsh -File E:\Projects\functional_analysis\paper\build.ps1
pwsh -File E:\Projects\functional_analysis\paper\build.ps1 -Document stability
~~~

脚本运行两遍 pdflatex 以解析交叉引用；中间文件放在 .build，最终 PDF 放在本目录。参考文献已内嵌，无需 BibTeX。本次使用 MiKTeX / pdfLaTeX 编译，并用 Poppler 渲染逐页检查。

## 外部输入版本

实际核读的本地上游 PDF 为 papers/00_openai_090/2_universal_optimality.pdf；其 SHA-256：

~~~text
50daa477c52b1f3e179764794506f0037d26c2ec130d1d6e817626f4e0b689f3
~~~

所需输入为该文 Lemma 6.2 的 $\alpha=1$ 情形。正文独立列出全部函数假设，避免网页后续版本变化使依赖不清。社区报告的 Lean comparator 检查及未核验范围另见文献审查，不作为本稿删除条件假设的理由。

补篇另核读了 atomic 源文件 build/main.tex，其 SHA-256 为

~~~text
BFA619A454D49596B65F310F0BFDCE3AE3F5ED6545BD9058D0C6316843DED2A6
~~~

它使用全 Banach 插值逆、任意可和系数的 Schwartz 收敛和全半轴曲率界；不能仅用原 Gaussian 命题标题替代这些证明步骤。先例和近期检索边界见 [新增文献审计](../gl_lattice_notes/prior-art-stability-rigidity-2026-11-04.md)。
