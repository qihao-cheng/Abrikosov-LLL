# 合并稿 rigidity 部分：重新推导与压缩审查

日期：2026-11-04。输出仅为 `paper/merged/rigidity.tex` 和本审查记录。本分支没有写入 `paper/parts/torus_rigidity.tex`、任何旧主稿或 `paper/archive/2026-11-04-premerge`。

## 结论与条件状态

重新推导后未发现需要修改定理结论或增加数学假设的实质错误。整数壳纯态定理仍是不依赖辅助函数的有限 Weyl／Eisenstein 算术结论。能量等号分类、Hessian 和固定胞平方根率仍明确以外部 (H)+(IZ) 为条件；本分支不评价或宣称 Lean 已经认证这两个条件，来源核查由另一分支承担。

新稿重新组织成三部分：prime components 与统一算子引理；norm cone 与任意胞提升；切向刚性与固定胞 coercivity。把交换子群的 projective-character multiplicity 论证提前集中，供 inert、ramified 及 tangent 情形共用；删除重复背景、Gaussian source 的未经本轮核实肯定句、以及旧补篇对 baseline 的外部引用。目标约 7–8 页，实际页数需由 root 的合并主文件编译确认，本分支未编译。

## 重新核查的数学关节

1. **CRT 不预设纯态因子化。** 重新由本原 clock/shift 的等重数 eigenspaces 构造 `C^d ⊗ K`，剩余素数分量在 commutant 中；总维数强迫末尾重数为一。任意局部禁用标签对应的是 partial Weyl coefficient 算子为零，不能只读取 reduced density matrix。
2. **Split 支撑引理。** `XY=0 mod p^n` 给 outer-product sequence 的周期 `p^{v_p(X)}`。unit shift 非零时，奇循环的模长递推给 character；否则非零系数落同一个 mod p 陪集，严格降到 `p^{n−1}`。辅助向量的 outer product 在两个向量非零时不会消失，因而确实排除纠缠。
3. **压缩陪集的相位澄清。** 旧稿说原 Fourier transform“只依赖 Y mod p^{n−1}”，对非零陪集代表 `a` 的值本身少写了无零相位 `exp(−2πiYa/p^n)`。旧论证使用的是零支撑，所以结论不受影响；新稿明确写出该相位，避免把值的周期性与零支撑的周期性混淆。这是精确性修正，不是新增假设或定理改动。
4. **Projective commuting subgroup。** 共同 eigenvalue function 取消 cocycle 后才作普通 character averaging。每个投影 trace 为 `d/|H|`；因此 inert 奇指数有局部 rank 至少 p 的障碍，偶指数和 ramified 情形有一维 block。新稿消除了旧文用同一 `h` 同时表示元素和子群阶数的记号混淆。
5. **Eisenstein 算术。** 核对 inert norm valuation、ramified `π^n` ideal 的 determinant divisibility、split 根提升及单位 coordinate rescaling。后者只改变 pairing 的单位因子，不改变 `XY=0` 与 valuation。CRT 拼成 norm 为 M 的主理想后，`α/√M` 为旋转，完整周期 overlap measure 恰是 comb。
6. **一般胞提升。** `q=1` 的 aliases 是 `NΛ*=JΛ`，故 period norms 整数。极化给 B 整数，`τ=(B+i√3N)/(2a)`，恒等式 `2Nω=−(N+B)+2aτ` 给 `Λ'=2Nλ₁O⊂Λ`，面积 `4aN²`。换胞时 Fourier 系数的 quotient-character cancellation 与 form factor 给平面 μ 完全不变；不是仅保持 β。
7. **真实零点及 converse。** 新稿直接用 `RA*⊂Λ*` 得 `Λ⊂RA`。从“零点集合是三角格”到 converse 时，明确先用每原胞 N 个不同零点与总重数 N，得到全部简单；再比较 entire-factor quotient。旧稿默认简单性的文字被补齐，数学结论不变。
8. **切向递归。** full-support 局部 character 的 scalar tangent 用 unit shifts 1、2 排除全部非零 Fourier modes；辅助空间 off-diagonal blocks 给常向量。proper-coset 情形依赖 `p>2` 才能选两个支持陪集之外的 residue，继而使 tangent 也落在同一陪集。split primes 都满足该条件。
9. **Hessian。** 保留每个 forbidden label 的单项 positive slack 下界，不微分无穷 alias sum。零 Hessian 给所有 forbidden first amplitudes 为零，再由 tangent rigidity 得零射影 tangent。一般胞的 normalization-adjusted lift 是线性等距且对所有态保持 β，所以正定性确实传回。
10. **Fixed cell、phase、zeros。** 正定 Hessian 给孤立 minima；闭紧 equality set 因而有限。局部二次界加补集 gap 得全局 distance² 界。有限维 norm equivalence 与简单零点在固定 disks 上给明确 Rouché 半径 `2C₀ε/a₀`。磁平移跨 holonomy 空间保持内积、β、匹配距离，故常数可对固定胞的 phase 一致；没有声称通量一致。

## 引用与内部标签

新稿只用文献键 `nier`, `nicola`, `gst`, `garrett`。Nier/GST 的句子限定于既有 Hessian、局部／线性稳定研究；Nicola 的最小支撑定理不被用来跳过 norm-cone 到最小支撑的关键步骤。没有使用旧键 `baseline`、`atomic2026` 或将本论文另一部分当外部文献引用。

需要 root 在合并主稿实际提供的内部标签：

- `sec:torus`：Weyl 与磁周期规范；
- `prop:dimension`：LLL 维数 N；
- `prop:form-factor`：density Fourier coefficient 与 overlap；
- `prop:zero-count`：每胞 N 个零点计重数；
- `thm:torus-bound`：sharp 下界、非负 slack 分解及一磁通量 test/attainment。

以上标签已在同轮实际生成的 `paper/merged/torus.tex` 中逐项核实；`thm:torus-bound` 确实包含 test/attainment，slack identity 的实际标签为 `eq:two-slacks`，新稿已改为精确引用该方程。没有遗留未定 TODO。`prop:projector` 在本部分不需要使用，故没有强行引用。

合并记号校准：新 prelim 用 `g_1` 而不是旧稿的 `g`，Hessian 单项下界已同步；prelim 在单位向量 v 上定义 `μ_v`，新稿开头明写任意非零 u 的 `μ_u` 指其归一化后的 overlap measure，同时定义 `δ(u)`。

保留对其它合并部分可能有用的旧标签：`sec:torus-rigidity`, `thm:rig-integer-shell`, `cor:rig-equality`, `lem:rig-hyperbolic`, `lem:rig-tangent-hyperbolic`, `prop:rig-hessian`, `thm:rig-fixed-stability`, `eq:rig-quadratic-state`, `eq:rig-square-root-zeros`，以及主要 CRT／ideal／lift 方程标签。

## 核查边界

这是同一数学工作链中的重新推导和自审，不冒称独立人工复核或形式化证明。本轮未改变 archive，也未执行新的数值实验。Lean H/IZ 来源、最终参考文献元数据和整篇 PDF 的排版／交叉引用完成度由对应分支及 root 最终统一核查。
