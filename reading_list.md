---
title: "文献下载清单：三角格子普适最优性 / GL 涡旋格（Problem 090）"
---

给下载者的说明：
- 按下面的目录结构保存到 `E:\Projects\functional_analysis\papers\`。
- arXiv 链接统一用 `https://arxiv.org/pdf/<ID>` 下载。**下载后核对 PDF 标题与清单一致**；标注"(ID 待核)"的条目若不一致，请按标题在 arXiv 搜索。
- 只有标题、没有链接的条目：在 arXiv / Google Scholar 按标题搜索，找不到开放版本就跳过并记录。

## 00_openai_090 —— 主角（OpenAI 手稿，固定在 commit 4eaee87）

Base: `https://raw.githubusercontent.com/openai/math/4eaee87548250b2682affda7d05d947c05554bae/preprints/`

| 文件名 | 路径（接在 Base 后） |
|---|---|
| 1_atomic_certificate.pdf | `An-atomic-certificate-for-triangular-lattice-universal-optimality-September-26-2026/paper.pdf` |
| 2_universal_optimality.pdf | `Universal-optimality-of-the-triangular-lattice-September-23-2026/paper.pdf` |
| 3_circle_packing_certificate.pdf | `A-sharp-Fourier-certificate-for-planar-circle-packing-September-23-2026/paper.pdf` |
| 4_coulomb_renormalized_energy.pdf | `Triangular-minimality-for-planar-Coulomb-renormalized-energy-September-23-2026/paper.pdf` |

同时把这四个目录下的 [README.md](<README.md>)，以及 `verification/`、`build/` 子目录（如有文件）一并下载，保持原目录结构。

## 01_physics_GL —— 物理与 GL 背景

| 文件名 | 文献 | arXiv |
|---|---|---|
| sandier_serfaty_2012_GL_to_vortex_lattice.pdf | Sandier–Serfaty, *From the Ginzburg–Landau model to vortex lattice problems* | 1011.4617 |
| serfaty_coulomb_gases_GL_lectures.pdf | Serfaty, *Coulomb gases and Ginzburg–Landau vortices* (Zurich lectures) | 1403.6860 (ID 待核) |
| FHSS_2012_microscopic_derivation_GL.pdf | Frank–Hainzl–Seiringer–Solovej, *Microscopic derivation of Ginzburg–Landau theory* | 1102.4001 (ID 待核) |
| aftalion_blanc_LLL_vortex_distribution.pdf | Aftalion–Blanc et al., *Vortex distribution in the Lowest Landau Level* | cond-mat/0508521 |
| aftalion_serfaty_LLL_abrikosov.pdf | Aftalion–Serfaty, *Lowest Landau level approach in superconductivity for the Abrikosov lattice close to H_c2* | 按标题搜索 |

## 02_bridge —— 连接 GL 与普适最优性的桥

| 文件名 | 文献 | arXiv |
|---|---|---|
| petrache_serfaty_2019_crystallization_from_cohn_kumar.pdf | Petrache–Serfaty, *Crystallization for Coulomb and Riesz interactions as a consequence of the Cohn–Kumar conjecture* | 1908.09714 |
| betermin_sandier_renormalized_energy_sphere.pdf | Bétermin–Sandier, *Renormalized energy and asymptotic expansion of optimal logarithmic energy on the sphere* | 1404.4485 (ID 待核) |
| BHS_next_order_term_sphere.pdf | Brauchart–Hardin–Saff, *The next-order term for optimal Riesz and logarithmic energy asymptotics on the sphere* | 1202.4037 (ID 待核) |

## 03_fourier_LP —— Fourier 线性规划方法（调和分析主线）

| 文件名 | 文献 | arXiv |
|---|---|---|
| cohn_elkies_2003_sphere_packing_bounds.pdf | Cohn–Elkies, *New upper bounds on sphere packings I* | math/0110009 |
| cohn_kumar_2007_universally_optimal.pdf | Cohn–Kumar, *Universally optimal distribution of points on spheres* | math/0607446 |
| viazovska_2016_E8.pdf | Viazovska, *The sphere packing problem in dimension 8* | 1603.04246 |
| CKMRV_2019_universal_optimality_E8_Leech.pdf | Cohn–Kumar–Miller–Radchenko–Viazovska, *Universal optimality of the E8 and Leech lattices and interpolation formulas* | 1902.05438 |
| radchenko_viazovska_fourier_interpolation.pdf | Radchenko–Viazovska, *Fourier interpolation on the real line* | 1701.00265 |
| cohn_deCourcyIreland_gaussian_core.pdf | Cohn–de Courcy-Ireland, *The Gaussian core model in high dimensions* | 1603.09684 (ID 待核) |
| cohn_conceptual_breakthrough.pdf | Cohn, *A conceptual breakthrough in sphere packing* (Notices AMS 64 (2017)，入门首选) | 1611.01685 |

## 05_stability —— 稳定性方向（文献调研后新增，优先级高）

| 文件名 | 文献 | arXiv |
|---|---|---|
| BRR_2023_stability_sphere_packing_8_24.pdf | Böröczky–Radchenko–Ramos, *A quantitative stability result for the sphere packing problem in dimensions 8 and 24* | 2303.07908 |
| leble_2025_hexagonal_universally_locally_optimal.pdf | Leblé, *The hexagonal lattice is universally locally optimal* | 2511.03353 |
| boroczky_stability_spherical_codes.pdf | *Stability of optimal spherical codes* | 1711.06012 |
| armstrong_serfaty_local_laws_coulomb.pdf | Armstrong–Serfaty, *Local laws and rigidity for Coulomb gases at any temperature* | 1906.09848 |
| serfaty_2024_lectures_coulomb_riesz.pdf | Serfaty, *Lectures on Coulomb and Riesz gases* | 2407.21194 |
| faulhuber_et_al_energy_min_dim2.pdf | Faulhuber–Shafkulovska–Zlotnikov, *A note on energy minimization in dimension 2* | 2306.16266 |
| cohn_kumar_schurmann_gaussian_core_duality.pdf | Cohn–Kumar–Schürmann, *Ground states and formal duality relations in the Gaussian core model* | 0911.2169 |

另外 clone（只读参考）：`https://github.com/xaviercallens/triangular-universal-optimality-lean`、`https://github.com/KitaKen1/riesz-energy-spheres`

## 04_related —— 相关近期工作（可选）

| 文献 | 说明 |
|---|---|
| Faulhuber–Shafkulovska–Zlotnikov, triangular lattice vs. honeycomb / periodic classes | 按标题关键词搜索 |
| Bétermin et al., *Optimality of the triangular lattice for Lennard-Jones type lattice energies: a computer-assisted method* (arXiv 2104.09795) | 计算机辅助方向参考 |
| Leblé, local optimality of the triangular lattice under bounded perturbations | 按作者+关键词搜索 |

## 阅读顺序建议

1. Cohn 的 Notices 综述 → 2. Sandier–Serfaty 2012 引言 → 3. Petrache–Serfaty 引言 → 4. OpenAI 手稿 ① 第 1–2 节 → 5. Cohn–Kumar §9、CKMRV 引言 → 6. 手稿 ④
