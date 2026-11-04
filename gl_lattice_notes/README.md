# GL 涡旋与三角格子稳定性讲义

本文件夹是可独立编译的中文介绍性讲义。读者只需熟悉 Maxwell 方程和基本量子场论；GL、涡旋点模型和经典场能的重整化从头说明。论文中的重要比较原理和重整化计算在正文中展开。

最新工作在[研究进度](STATUS.md)。本轮给出了大圆盘 LLL 最优比值的条件推导、有限半径误差和可复算的 LP 对照。讲义与研究工作稿的复核状态分别登记。[LLL 证明](lll-test.md) · [英文会面稿](meeting-proposal.pdf)

## 阅读与编译

- 阅读：`gl_lattice_notes.pdf`。
- 可独立携带的单文件源码：`gl_lattice_notes.tex`，无需其他 TeX 文件即可编译。
- 维护入口：`main.tex`，通过 `\input` 组织 `sections/` 下的五个源文件；构建脚本自动展开成上述单文件并编译。
- Windows：双击 `build.cmd`；或在 PowerShell 中运行 `./build.ps1`。
- 依赖：XeLaTeX、ctex、常用 AMS 数学包、Windows 宋体和黑体。本机已用 MiKTeX 编译。
- 编译过程输出到 `build/`；生成的正式 PDF 位于本文件夹根目录。修改内容时编辑 `main.tex` 或分章源文件，再运行构建脚本；单文件源码是自动生成的交付副本。

## 内容

1. `sections/00_scope_notation.tex`：模型范围、证明状态、共同符号与归一化。
2. `sections/01_gl_london.tex`：GL 变分、长度尺度、涡旋绕数、London PDE、K0 核、两体能系数、核内外匹配、SI 与密度一坐标。
3. `sections/02_renormalized_bridge.tex`：GL 能量分裂、挖洞自能扣除、背景与边界、无限体积极限、密度缩放、周期 Green 函数、热核与 Ewald、Gaussian 比较通向 W。
4. `sections/03_fourier_stability.tex`：Poisson 求和、堆积与能量 LP、8/24 维插值机制、二维证书、前向峰、亏损松弛量、同序列混合势、真假壳层与稳定性。
5. `sections/04_research_handoff.tex`：主定理模板、GL 定量传递目标、证明依赖和逐项任务标准。

`TODO.md` 是可打勾的后续清单，`AGENT_HANDOFF.md` 给出继续工作的入口，`SOURCE_MAP.md` 给出原始资料位置。统一符号以正文第一节为准。

## 证明边界

正文展开的是模型推导、重整化主要计算和比较原理。特殊 Fourier 辅助函数的完整构造及算术证书、屏蔽构造、GL 紧性与 Gamma 收敛作为明确列出的文献输入。现有项目的增长窗口和几何到衍射结论继续标为待独立审查输入；完整 GL 的定量稳定性是后续目标。

本次进行了源公式与关键常数核对、跨章节审查、LaTeX 编译和 PDF 视觉检查。这不等价于对全部引用定理、原始算术证书或项目几何证明进行全量重验。
