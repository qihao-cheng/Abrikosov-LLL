# 后续 agent 接续入口

本文件夹的目标是解释并连接 GL、London 点模型、Coulomb 重整化能量 W、Gaussian 普适最优性和能量稳定性。正文第一节是符号与归一化的唯一主表；不要用 A 同时表示磁矢势与三角格子。

## 先读什么

**Fourier 线通知（2026-11-03）。** W-v1 的适用构型、半 Dirichlet 系数、Palm 窗口尺度与有限 GL 样品还缺的误差项已冻结，见[共享接口](../fourier_stability_proposal/STATUS.md#共享接口)与[证明](../fourier_stability_proposal/W-stability.md)。G2 接入时先核对归一化和平均方式。

1. `sections/00_scope_notation.tex`：共同约定。
2. `sections/04_research_handoff.tex`：当前目标、依赖关系与任务完成标准。
3. 按具体问题读物理章、重整化章或 Fourier 章；参考文献在 `main.tex` 末尾。

## 核心归一化

- 物理量：`A_em`、`B`、`mu_0`；物理密度 `rho_phys`。
- 长度：`xi_coh`、`lambda_L`；GL 参数 `kappa_GL = lambda_L / xi_coh`。
- 数学 GL：`x = r / lambda_L`，`epsilon = 1 / kappa_GL`，无量纲矢势 `a`；背景涡量 `mu_bg` 不是真空磁导率。
- 密度一：`y = sqrt(rho_phys) r`，`L = lambda_L sqrt(rho_phys)`。
- 数学 Fourier 核：`exp(-2 pi i x dot xi)`；物理波矢 `k = 2 pi sqrt(rho_phys) xi`。
- Gaussian：`k_alpha(x) = exp(-pi alpha |x|^2)`；能量采用有序配对、每点归一化。
- W：`-Delta U = 2 pi (sum delta_p - rho)`，场能含 `1/2`，W 按单位面积归一化。每点能还要除以 rho。
- 单位绕数自能反项：`+pi N log eta`。正的发散是 `pi N log(1/eta)`。
- 物理 London 无序对系数：`C_L = Phi_0^2 / (2 pi mu_0 lambda_L^2)`。物理每点亏损为数学有序对亏损乘 `C_L/2`。
- 核常数：重整化章的 `gamma_core = pi c_core`，后者见物理章。

## 不可省略的接口

重整化必须记录：截断半径、参考长度、UV 自能扣除、IR 中和背景、外边界或零模项，以及先后取极限的顺序。比较不同正则化需要匹配有限常数。

稳定性必须记录：配置条件、能量实现序列、固定观测频带、前向峰处理、证书零点集合、非退化常数。指定真壳层的 RMS 结论还需要频带完全处在该节点最近胞内，以及质量下界。

## 继续工作的优先级

1. 审查并冻结 Fourier 联合矩主定理及 London 推论。
2. 独立检查项目已有几何窗口、异常点计数与衍射尾估计；相关旧文件见 `SOURCE_MAP.md`。
3. 改善首几个壳层上的证书常数，补 London 势数值和有限窗对照。
4. 利用固定周期胞的 W 差值积分，研究周期稳定性；再检查屏蔽是否保留所需可观测量。
5. 最后研究 GL 次阶能量与平均 W 亏损的定量比较、涡旋提取误差和散射观测误差。

修改一个输入后，追踪其依赖结论。区分原论文的定理、本文直接推导、项目待审查结果和新的研究目标。编译成功不改变数学证明状态。
