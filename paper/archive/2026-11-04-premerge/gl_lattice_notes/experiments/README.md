# 复算周期 LLL 下界

本实验比较 [LLL 测试](../lll-test.md) 式 (1) 的两种求值方法，并在同一组相容三角超胞上比较两个有限维 LP。对于 $N=1,2,3,4,5,8$，将原胞第一基向量乘 $N$，第二基向量保持原值；三角原胞协体积为一。固定随机种子 20261103，直接积分时改用长宽比 1.3 的矩形胞，取一个一般的复纯态。所有结果是双精度数值。

在已具备 NumPy 与 SciPy 的 Python 环境运行以下命令。脚本检查所有断言后，在同目录生成 [lll-results.json](lll-results.json)。

~~~powershell
python gl_lattice_notes/experiments/lll_lp.py
~~~

本轮运行环境是 Windows CPython 3.12.7、NumPy 1.26.4、SciPy 1.13.1，使用 HiGHS 求 LP。会话里没有 Wolfram MCP，默认 Python 没有 SciPy，已用本机 Anaconda 的解释器完成一次 HiGHS 冒烟测试再正式运行。可以检查以下三项。

1. Gaussian 倒格和按原胞余类合并，截断 $\max(|m|,|j|)\le 12N$。数学截断误差上界为 $\sum_{s>12N}8s\exp[-\pi s^2/\|D\|_{\rm op}^2]$，因为方形第 $s$ 圈有 $8s$ 个整数向量、每个 LP 权重至多 1。三角超胞可用 $\|D\|_{\rm op}^2\le(2/\sqrt3)(N^2+1)$ 代入；直接积分另截掉距胞至少 8 的 Gaussian 中心。浮点与积分网格误差未作区间认证。
2. 弱 LP 和强 LP 分开求解。有限 DFT 以 $1/N$ 归一化，对称约束保证取实部即可。程序检查 LP 退出状态、总量与对称残差、强 LP 的对偶非负性，并与独立的三角支撑权重比较。非 sharp 的弱 LP 给出允许负 Fourier 质量的伪态。
3. 独立空间求值使用 $u(x,y)=\sum_j c_{j\bmod N}e^{2\pi i j y/L_y}e^{-\pi(x-j/L_y)^2}$，$L_xL_y=N$。在 $48^2$ 和 $96^2$ 中点网格直接求二、四次矩，另由 Weyl 重叠和 Gaussian 倒格和求同一个态的商。程序检查两网格和 Weyl 值的一致性、模方的有限 DFT 对称性以及 Moyal 总和 $N$。

严格的条件下界由 (3) 给出。脚本用于发现和检查归一化及必要约束，不能验证上游辅助函数的构造。[运行记录](computation-record.json)
