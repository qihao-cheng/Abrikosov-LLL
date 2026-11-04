---
title: "Problem 090 文献库"
---

依据 [../reading_list.md](<../reading_list.md>) 收集：22 篇（包含 3 篇可选文献），共 949 页。

PDF：22/22；Markdown：22/22；LaTeX：22/22；通过文件完整性检查：22/22。

## 文件说明

- 各分类目录的 PDF 文件名与阅读清单一致；对应子目录保存 `source.pdf`、`paper.md`、`paper.tex.zip`、`latex/`、`ingest.json` 和可取得的 `paper.bib`。
- 长文的 Mathpix LaTeX 按顺序分段导出，见 `latex/export_parts.json`；摄入时，各段 Markdown 拼接已逐字节比对原始 `paper.md`。当前 `paper.md` 已整理为 Quartz 阅读版，原始 Markdown 备份在项目的 `.quartz/markdown-backup/` 中。分段 TeX 不代表已经合并或编译。
- OpenAI 四篇手稿固定到 commit `4eaee87548250b2682affda7d05d947c05554bae`。`build/` 是仓库原始 TeX，`latex/` 是 Mathpix 转换结果；建议编辑原始 TeX。
- 已逐篇核对 PDF 首页题名，记录页数与校验值。机器转换未进行逐公式人工校订，也未将论文证明视为已验证。
- 来源见 [source_inventory.json](source_inventory.json)，PDF 核查见 [pdf_audit.json](pdf_audit.json)，转换检查见 [conversion_audit.json](conversion_audit.json)。

- 已取得的书目条目汇总在 [references.bib](references.bib)。末页连续三词重合比例仅用于发现可能的截断，不是 OCR 数学准确率。

## 清单补全

- 清单中的待核 arXiv ID 均与下载 PDF 题名相符。
- Aftalion–Serfaty：采用作者官网 `https://math.nyu.edu/~serfaty/glas9.pdf`；DOI `10.1007/s00029-007-0043-7`，书目信息由摄入技能查询。
- Cohn 的入门综述：arXiv `1611.01685`。
- Faulhuber–Shafkulovska–Zlotnikov：*A note on energy minimization in dimension 2*，arXiv `2306.16266`。
- Leblé：*The hexagonal lattice is universally locally optimal*，arXiv `2511.03353`。
- Lennard–Jones 条目 arXiv `2104.09795` 的作者是 Laurent Bétermin 一人。

- BHS 的 arXiv 元数据给出了整卷 DOI；已用[作者所在大学记录](https://tugraz.elsevierpure.com/en/publications/the-next-order-term-for-optimal-riesz-and-logarithmic-energy-asym/)核实并改用章节 DOI `10.1090/conm/578/11483`，由摄入技能重新取得书目。
- Serfaty 讲义补全[正式出版信息](https://ems.press/books/zlam/208/contents)：DOI `10.4171/152`。这两项的原 arXiv 记录另存为 `ingest.arxiv-original.json`。

## 阅读顺序

Cohn 综述 → Sandier–Serfaty 引言 → Petrache–Serfaty 引言 → OpenAI 原子证书第 1–2 节 → Cohn–Kumar §9、CKMRV 引言 → OpenAI Coulomb 手稿。

## 00_openai_090

| 文献 | 页数 | 文件 | 状态 |
|---|---:|---|---|
| An atomic certificate for triangular-lattice universal optimality | 31 | [PDF](<00_openai_090/1_atomic_certificate.pdf>) · [Markdown](<00_openai_090/An-atomic-certificate-for-triangular-lattice-universal-optimality-September-26-2026/paper.md>) · [LaTeX ZIP](<00_openai_090/An-atomic-certificate-for-triangular-lattice-universal-optimality-September-26-2026/paper.tex.zip>) · [TeX 第 1 段](<00_openai_090/An-atomic-certificate-for-triangular-lattice-universal-optimality-September-26-2026/latex/parts/part-0001/part-0001/part-0001.tex>) · [原始 TeX](<00_openai_090/An-atomic-certificate-for-triangular-lattice-universal-optimality-September-26-2026/build/main.tex>) | 完成；TeX 2 段 |
| Universal optimality of the triangular lattice | 70 | [PDF](<00_openai_090/2_universal_optimality.pdf>) · [Markdown](<00_openai_090/Universal-optimality-of-the-triangular-lattice-September-23-2026/paper.md>) · [LaTeX ZIP](<00_openai_090/Universal-optimality-of-the-triangular-lattice-September-23-2026/paper.tex.zip>) · [TeX 第 1 段](<00_openai_090/Universal-optimality-of-the-triangular-lattice-September-23-2026/latex/parts/part-0001/part-0001/part-0001.tex>) · [原始 TeX](<00_openai_090/Universal-optimality-of-the-triangular-lattice-September-23-2026/build/main.tex>) | 完成；TeX 4 段 |
| A sharp Fourier certificate for planar circle packing | 49 | [PDF](<00_openai_090/3_circle_packing_certificate.pdf>) · [Markdown](<00_openai_090/A-sharp-Fourier-certificate-for-planar-circle-packing-September-23-2026/paper.md>) · [LaTeX ZIP](<00_openai_090/A-sharp-Fourier-certificate-for-planar-circle-packing-September-23-2026/paper.tex.zip>) · [TeX 第 1 段](<00_openai_090/A-sharp-Fourier-certificate-for-planar-circle-packing-September-23-2026/latex/parts/part-0001/part-0001/part-0001.tex>) · [原始 TeX](<00_openai_090/A-sharp-Fourier-certificate-for-planar-circle-packing-September-23-2026/build/main.tex>) | 完成；TeX 3 段 |
| Triangular minimality for planar Coulomb renormalized energy | 49 | [PDF](<00_openai_090/4_coulomb_renormalized_energy.pdf>) · [Markdown](<00_openai_090/Triangular-minimality-for-planar-Coulomb-renormalized-energy-September-23-2026/paper.md>) · [LaTeX ZIP](<00_openai_090/Triangular-minimality-for-planar-Coulomb-renormalized-energy-September-23-2026/paper.tex.zip>) · [TeX 第 1 段](<00_openai_090/Triangular-minimality-for-planar-Coulomb-renormalized-energy-September-23-2026/latex/parts/part-0001/part-0001/part-0001.tex>) · [原始 TeX](<00_openai_090/Triangular-minimality-for-planar-Coulomb-renormalized-energy-September-23-2026/build/main.tex>) | 完成；TeX 3 段 |

## 01_physics_GL

| 文献 | 页数 | 文件 | 状态 |
|---|---:|---|---|
| From the Ginzburg-Landau model to vortex lattice problems | 109 | [PDF](<01_physics_GL/sandier_serfaty_2012_GL_to_vortex_lattice.pdf>) · [Markdown](<01_physics_GL/sandier_serfaty_2012_GL_to_vortex_lattice/paper.md>) · [LaTeX ZIP](<01_physics_GL/sandier_serfaty_2012_GL_to_vortex_lattice/paper.tex.zip>) · [TeX 第 1 段](<01_physics_GL/sandier_serfaty_2012_GL_to_vortex_lattice/latex/parts/part-0001/part-0001/part-0001.tex>) · [BibTeX](<01_physics_GL/sandier_serfaty_2012_GL_to_vortex_lattice/paper.bib>) | 完成；TeX 6 段 |
| Coulomb Gases and Ginzburg-Landau Vortices | 155 | [PDF](<01_physics_GL/serfaty_coulomb_gases_GL_lectures.pdf>) · [Markdown](<01_physics_GL/serfaty_coulomb_gases_GL_lectures/paper.md>) · [LaTeX ZIP](<01_physics_GL/serfaty_coulomb_gases_GL_lectures/paper.tex.zip>) · [TeX 第 1 段](<01_physics_GL/serfaty_coulomb_gases_GL_lectures/latex/parts/part-0001/part-0001/part-0001.tex>) · [BibTeX](<01_physics_GL/serfaty_coulomb_gases_GL_lectures/paper.bib>) | 完成；TeX 6 段 |
| Microscopic Derivation of Ginzburg-Landau Theory | 44 | [PDF](<01_physics_GL/FHSS_2012_microscopic_derivation_GL.pdf>) · [Markdown](<01_physics_GL/FHSS_2012_microscopic_derivation_GL/paper.md>) · [LaTeX ZIP](<01_physics_GL/FHSS_2012_microscopic_derivation_GL/paper.tex.zip>) · [TeX 第 1 段](<01_physics_GL/FHSS_2012_microscopic_derivation_GL/latex/parts/part-0001/part-0001/part-0001.tex>) · [BibTeX](<01_physics_GL/FHSS_2012_microscopic_derivation_GL/paper.bib>) | 完成；TeX 2 段 |
| Vortex distribution in the Lowest Landau Level | 5 | [PDF](<01_physics_GL/aftalion_blanc_LLL_vortex_distribution.pdf>) · [Markdown](<01_physics_GL/aftalion_blanc_LLL_vortex_distribution/paper.md>) · [LaTeX ZIP](<01_physics_GL/aftalion_blanc_LLL_vortex_distribution/paper.tex.zip>) · [TeX](<01_physics_GL/aftalion_blanc_LLL_vortex_distribution/latex/paper/paper.tex>) · [BibTeX](<01_physics_GL/aftalion_blanc_LLL_vortex_distribution/paper.bib>) | 完成 |
| Lowest Landau level approach in superconductivity for the Abrikosov lattice close to Hc2 | 20 | [PDF](<01_physics_GL/aftalion_serfaty_LLL_abrikosov.pdf>) · [Markdown](<01_physics_GL/aftalion_serfaty_LLL_abrikosov/paper.md>) · [LaTeX ZIP](<01_physics_GL/aftalion_serfaty_LLL_abrikosov/paper.tex.zip>) · [TeX](<01_physics_GL/aftalion_serfaty_LLL_abrikosov/latex/paper/paper.tex>) · [BibTeX](<01_physics_GL/aftalion_serfaty_LLL_abrikosov/paper.bib>) | 完成 |

## 02_bridge

| 文献 | 页数 | 文件 | 状态 |
|---|---:|---|---|
| Crystallization for Coulomb and Riesz Interactions as a Consequence of the Cohn-Kumar Conjecture | 10 | [PDF](<02_bridge/petrache_serfaty_2019_crystallization_from_cohn_kumar.pdf>) · [Markdown](<02_bridge/petrache_serfaty_2019_crystallization_from_cohn_kumar/paper.md>) · [LaTeX ZIP](<02_bridge/petrache_serfaty_2019_crystallization_from_cohn_kumar/paper.tex.zip>) · [TeX](<02_bridge/petrache_serfaty_2019_crystallization_from_cohn_kumar/latex/paper/paper.tex>) · [BibTeX](<02_bridge/petrache_serfaty_2019_crystallization_from_cohn_kumar/paper.bib>) | 完成 |
| Renormalized Energy and Asymptotic Expansion of Optimal Logarithmic Energy on the Sphere | 29 | [PDF](<02_bridge/betermin_sandier_renormalized_energy_sphere.pdf>) · [Markdown](<02_bridge/betermin_sandier_renormalized_energy_sphere/paper.md>) · [LaTeX ZIP](<02_bridge/betermin_sandier_renormalized_energy_sphere/paper.tex.zip>) · [TeX 第 1 段](<02_bridge/betermin_sandier_renormalized_energy_sphere/latex/parts/part-0001/part-0001/part-0001.tex>) · [BibTeX](<02_bridge/betermin_sandier_renormalized_energy_sphere/paper.bib>) | 完成；TeX 2 段 |
| The next-order term for optimal Riesz and logarithmic energy asymptotics on the sphere | 31 | [PDF](<02_bridge/BHS_next_order_term_sphere.pdf>) · [Markdown](<02_bridge/BHS_next_order_term_sphere/paper.md>) · [LaTeX ZIP](<02_bridge/BHS_next_order_term_sphere/paper.tex.zip>) · [TeX 第 1 段](<02_bridge/BHS_next_order_term_sphere/latex/parts/part-0001/part-0001/part-0001.tex>) · [BibTeX](<02_bridge/BHS_next_order_term_sphere/paper.bib>) | 完成；TeX 2 段 |

## 03_fourier_LP

| 文献 | 页数 | 文件 | 状态 |
|---|---:|---|---|
| New upper bounds on sphere packings I | 26 | [PDF](<03_fourier_LP/cohn_elkies_2003_sphere_packing_bounds.pdf>) · [Markdown](<03_fourier_LP/cohn_elkies_2003_sphere_packing_bounds/paper.md>) · [LaTeX ZIP](<03_fourier_LP/cohn_elkies_2003_sphere_packing_bounds/paper.tex.zip>) · [TeX](<03_fourier_LP/cohn_elkies_2003_sphere_packing_bounds/latex/paper/paper.tex>) · [BibTeX](<03_fourier_LP/cohn_elkies_2003_sphere_packing_bounds/paper.bib>) | 完成 |
| Universally optimal distribution of points on spheres | 50 | [PDF](<03_fourier_LP/cohn_kumar_2007_universally_optimal.pdf>) · [Markdown](<03_fourier_LP/cohn_kumar_2007_universally_optimal/paper.md>) · [LaTeX ZIP](<03_fourier_LP/cohn_kumar_2007_universally_optimal/paper.tex.zip>) · [TeX 第 1 段](<03_fourier_LP/cohn_kumar_2007_universally_optimal/latex/parts/part-0001/part-0001/part-0001.tex>) · [BibTeX](<03_fourier_LP/cohn_kumar_2007_universally_optimal/paper.bib>) | 完成；TeX 3 段 |
| The sphere packing problem in dimension 8 | 24 | [PDF](<03_fourier_LP/viazovska_2016_E8.pdf>) · [Markdown](<03_fourier_LP/viazovska_2016_E8/paper.md>) · [LaTeX ZIP](<03_fourier_LP/viazovska_2016_E8/paper.tex.zip>) · [TeX](<03_fourier_LP/viazovska_2016_E8/latex/paper/paper.tex>) · [BibTeX](<03_fourier_LP/viazovska_2016_E8/paper.bib>) | 完成 |
| Universal optimality of the E8 and Leech lattices and interpolation formulas | 100 | [PDF](<03_fourier_LP/CKMRV_2019_universal_optimality_E8_Leech.pdf>) · [Markdown](<03_fourier_LP/CKMRV_2019_universal_optimality_E8_Leech/paper.md>) · [LaTeX ZIP](<03_fourier_LP/CKMRV_2019_universal_optimality_E8_Leech/paper.tex.zip>) · [TeX 第 1 段](<03_fourier_LP/CKMRV_2019_universal_optimality_E8_Leech/latex/parts/part-0001/part-0001/part-0001.tex>) · [BibTeX](<03_fourier_LP/CKMRV_2019_universal_optimality_E8_Leech/paper.bib>) | 完成；TeX 5 段 |
| Fourier interpolation on the real line | 24 | [PDF](<03_fourier_LP/radchenko_viazovska_fourier_interpolation.pdf>) · [Markdown](<03_fourier_LP/radchenko_viazovska_fourier_interpolation/paper.md>) · [LaTeX ZIP](<03_fourier_LP/radchenko_viazovska_fourier_interpolation/paper.tex.zip>) · [TeX 第 1 段](<03_fourier_LP/radchenko_viazovska_fourier_interpolation/latex/parts/part-0001/part-0001/part-0001.tex>) · [BibTeX](<03_fourier_LP/radchenko_viazovska_fourier_interpolation/paper.bib>) | 完成；TeX 2 段 |
| The Gaussian core model in high dimensions | 30 | [PDF](<03_fourier_LP/cohn_deCourcyIreland_gaussian_core.pdf>) · [Markdown](<03_fourier_LP/cohn_deCourcyIreland_gaussian_core/paper.md>) · [LaTeX ZIP](<03_fourier_LP/cohn_deCourcyIreland_gaussian_core/paper.tex.zip>) · [TeX 第 1 段](<03_fourier_LP/cohn_deCourcyIreland_gaussian_core/latex/parts/part-0001/part-0001/part-0001.tex>) · [BibTeX](<03_fourier_LP/cohn_deCourcyIreland_gaussian_core/paper.bib>) | 完成；TeX 2 段 |
| A conceptual breakthrough in sphere packing | 24 | [PDF](<03_fourier_LP/cohn_conceptual_breakthrough.pdf>) · [Markdown](<03_fourier_LP/cohn_conceptual_breakthrough/paper.md>) · [LaTeX ZIP](<03_fourier_LP/cohn_conceptual_breakthrough/paper.tex.zip>) · [TeX](<03_fourier_LP/cohn_conceptual_breakthrough/latex/paper/paper.tex>) · [BibTeX](<03_fourier_LP/cohn_conceptual_breakthrough/paper.bib>) | 完成 |

## 04_related

| 文献 | 页数 | 文件 | 状态 |
|---|---:|---|---|
| A note on energy minimization in dimension 2 | 13 | [PDF](<04_related/faulhuber_shafkulovska_zlotnikov_energy_dimension_2.pdf>) · [Markdown](<04_related/faulhuber_shafkulovska_zlotnikov_energy_dimension_2/paper.md>) · [LaTeX ZIP](<04_related/faulhuber_shafkulovska_zlotnikov_energy_dimension_2/paper.tex.zip>) · [TeX](<04_related/faulhuber_shafkulovska_zlotnikov_energy_dimension_2/latex/paper/paper.tex>) · [BibTeX](<04_related/faulhuber_shafkulovska_zlotnikov_energy_dimension_2/paper.bib>) | 完成 |
| Optimality of the triangular lattice for Lennard-Jones type lattice energies: a computer-assisted method | 17 | [PDF](<04_related/betermin_lennard_jones_computer_assisted.pdf>) · [Markdown](<04_related/betermin_lennard_jones_computer_assisted/paper.md>) · [LaTeX ZIP](<04_related/betermin_lennard_jones_computer_assisted/paper.tex.zip>) · [TeX](<04_related/betermin_lennard_jones_computer_assisted/latex/paper/paper.tex>) · [BibTeX](<04_related/betermin_lennard_jones_computer_assisted/paper.bib>) | 完成 |
| The hexagonal lattice is universally locally optimal | 39 | [PDF](<04_related/leble_hexagonal_lattice_locally_optimal.pdf>) · [Markdown](<04_related/leble_hexagonal_lattice_locally_optimal/paper.md>) · [LaTeX ZIP](<04_related/leble_hexagonal_lattice_locally_optimal/paper.tex.zip>) · [TeX 第 1 段](<04_related/leble_hexagonal_lattice_locally_optimal/latex/parts/part-0001/part-0001/part-0001.tex>) | 完成；TeX 3 段 |
