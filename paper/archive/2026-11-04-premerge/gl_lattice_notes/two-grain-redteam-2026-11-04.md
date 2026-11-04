# 双晶粒 LLL 构造的红队审查

日期：2026-11-04。范围：独立核查“两个固定不同取向的三角晶粒，经固定宽度拼接和 LLL 投影，能量亏损趋0而到任意单个全局三角格的 normalized RMS 零点匹配距离保持正下界”的候选。没有修改构造分支文件。

完成独立推导后，已逐行读取并对照 [英文完整构造](../paper/parts/two_grain.tex) 和其实际参数；未发现差异导致的数学缺口。正文采用更保守的 η=ε=Δ/100、ρ=1/20，同样满足本文的所有几何判据。

**结论。** 候选闭合。共同 holonomy 可以实现；Gaussian projection 的误差沿墙距离可积，给 O(m) 总质量/四次矩误差；两侧均保留正密度的正确取向零点及互不相交的最近邻对。任意低 RMS 匹配将同时产生两个目标最短向量，分别接近两个不相容晶向，造成固定角差矛盾。因此这比单个 slowly varying phase mode 更强：它排除对所有通量一致的、到一个全局三角格的**任何趋零模量**，不仅排除某个幂指数。

这是同系统 AI 的独立分支推导，不是独立人工认证。精确范围是 fixed-cell torus 上的全局单晶匹配；不否定每个局部窗口独立选取向和平移的结晶结论。

## 1. 两个晶格的共同周期与共同 holonomy

采用 Eisenstein 单位 ω=e^{2πi/3}，α=3+ω，Norm(α)=7。令 A 为面积一的三角格，

\[
R_B=\frac{\alpha}{\overline\alpha}
=\frac{11+5i\sqrt3}{14},\qquad
B=R_BA,\qquad \Gamma=\alpha A.
\tag{1}
\]

因为 αA⊂A，且 αA=R_B(\overlineαA)⊂R_BA，

\[
\Gamma\subset A\cap B,\qquad |\mathbb C/\Gamma|=7.
\tag{2}
\]

R_B 不是60°整数倍旋转；两个格确有不同取向。若 |a₁|=ℓ=(2/√3)^{1/2}，可以明确计算方向分离常数

\[
\Delta=\min_{\zeta^6=1}|R_Ba_1-\zeta a_1|
=\frac{\ell}{\sqrt7}>0.
\tag{3}
\]

因为 Re(R_B e^{-ikπ/3}) 的最大值为13/14，出现在 k=1。

在 A 和 B 上分别选择一磁通量 LLL 态 u_A、u_B，并归一化 avg|u_P|²=1。它们的 modulus 都有固定上界，且 avg|u_P|⁴=Θ△。限制到 Γ 后，两套 compatible magnetic multipliers 的比值是 Γ 的 ordinary character。磁平移 T_t 将 multiplier 乘以

\[
e^{2\pi i\gamma\wedge t}\qquad(\gamma\in\Gamma).
\]

对 Γ 的两基向量，t→这两个相位的映射满射到二维 torus。因此可以固定一个 t，把其中一个态平移后，使两态具有**完全相同的 Γ holonomy**。该调整只改变零点平移，不改变取向、平均质量或平均四次矩。Γ 固定，所选两态和全部常数均不依赖 m。

于是对 Λm=mΓ，它们也具有相同的 Λm phases。这是可以相加和投影的共同 line-bundle 结构；若省略它，χu_A+(1−χ)u_B 一般不是同一个磁环面上的 section。

## 2. 固定宽度的周期墙与 LLL 投影

取 Γ 的固定正向基 γ₁,γ₂。m 为偶数，Qm 可写成

\[
Q_m=\{x\gamma_1+y\gamma_2:0\le x,y<m\},\qquad
N=|Q_m|=7m^2.
\]

按 x∈(0,m/2) 和 x∈(m/2,m) 分成两半；torus 上有两条平行墙，x=0 与 x=m/2。选 Λm-periodic smooth cutoff 0≤χm≤1，使其在 A 半胞离墙物理距离≥1时等于1，在 B 半胞相同区域等于0，transition width 至多固定常数1。固定 Γ 的 obliqueness 只改变坐标与物理距离之间的固定常数。

令

\[
v_m=\chi_m u_A+(1-\chi_m)u_B,\qquad
u_m=\Pi_{\Lambda_m}v_m.
\tag{4}
\]

Π 是现有论文的 folded LLL projection；其平面表达对 bounded magnetic-periodic sections 合法，核满足

\[
|K(z,w)|=e^{-\pi|z-w|^2/2},\qquad
\int_{\mathbb C}|K(z,w)|\,dw=2.
\tag{5}
\]

没有把 v_m 或 u_A/B 当作 plane L² 函数使用。

记 M=max(||u_A||∞,||u_B||∞)。则 ||v_m||∞≤M，

\[
\|u_m\|_\infty\le2M.
\tag{6}
\]

若 z 位于 A 半胞且到墙的距离为 d，则利用 Πu_A=u_A，

\[
u_m-u_A=\Pi_{\Lambda_m}[(1-\chi_m)(u_B-u_A)].
\]

右端 source 与 z 至少相距 (d−1)₊。对平面 Gaussian 尾积分，直接得到

\[
|u_m(z)-u_A(z)|
\le4M e^{-\pi(d-1)_+^2/2}.
\tag{7}
\]

B 半胞同理。周期复制不产生额外个数因子：在整个 plane 上 source 都位于这个球的外部，而整个球外 Gaussian 质量已一次性计入。

## 3. 必须积分距离尾，才能得到 O(m) 能量误差

令 w_m 为 sharp piecewise reference：A 半胞上等于 u_A，B 半胞上等于 u_B。由 (7)，

\[
|u_m-w_m|\le C e^{-c(d(z,\mathrm{walls})-1)_+^2}.
\]

两条墙长度为 O(m)，Gaussian 距离尾可积，因此

\[
\int_{Q_m}|u_m-w_m|\le C m.
\tag{8}
\]

对于固定的平行条带可直接用法向坐标积分；边界在 torus 中识别，不产生额外端点问题。不能只用“离墙 R₀ 外误差≤小常数”乘 N，那样只得到 O(N) 的误差，不能证明亏损趋0。

由 (6) 及 w_m 的固定上界，对 p=2,4，

\[
\int_{Q_m}\big||u_m|^p-|w_m|^p\big|\le C_pm.
\]

m 偶数时，每个 sharp half 都是整数个 Γ fundamental cells 的并。两态的 Γ-cell 平均分别为1和Θ△，所以 reference integrals 恰为

\[
\int_{Q_m}|w_m|^2=N,\qquad
\int_{Q_m}|w_m|^4=N\Theta_\triangle.
\]

故

\[
M_2=N+O(m),\qquad
M_4=N\Theta_\triangle+O(m),\qquad
\beta_{Q_m}(u_m)=\frac{NM_4}{M_2^2}
=\Theta_\triangle+O(m^{-1}).
\tag{9}
\]

对大 m，M₂>0。sharp Gaussian lower bound 给 δm=β−Θ△≥0，因而 δm→0。全模型 GL 函数未在这里使用。

## 4. 两个 grain cores 中的实际零点

先固定一个小 tolerance η>0，满足 η<ℓ/10。对于每个 reference triangular state，模小三角格周期性和 simple zero 给出统一正圆周下界：

\[
\min_{|z-p|=\eta}|u_P(z)|\ge c_\eta>0
\]

对其所有零点 p、P=A,B 成立。选择固定 R₀ 足够大，使 (7) 在距墙至少 R₀−η 的点上小于 cη。

对每个 reference zero p、且其中心距墙≥R₀，在半径 η 的圆上有 |u_m−u_P|<|u_P|。把二者乘上相同的 Fock factor 后应用 Rouché，得到圆盘中恰有一个简单零点，记为 z(p)，且

\[
|z(p)-p|<\eta.
\tag{10}
\]

也可先作局部 magnetic translation 再用固定原点附近的 holomorphic factor；两种写法等价。不能直接把物理 u 当成 holomorphic function，但这里的共同 Fock factor 保持 Rouché 的模不等式。

这些圆盘在同一晶粒内互不相交；两个 core 之间距离远大于 η。因此 certified zeros 都不同。Γ 是两个 reference zero sets 的共同周期，每 Γ-cell 恰有7个零点。固定宽度的 boundary strip 只穿过 O(m) 个 Γ tiles，故每个 grain core 都有

\[
N/2-O(m)
\tag{11}
\]

个这样的 certified simple zeros。

投影态是非零 LLL 态，整个 torus 有 N 个零点，按重数计。故尚未认证的零点总数为 O(m)。它们可以位于界面附近，也可能有重数；后面的匹配论证不需要控制它们，更不把它们偷偷删去后重新归一化。

## 5. 正密度的互不相交最近邻对

在 A grain 选方向 v_A=a₁，在 B grain 选方向 v_B=R_Ba₁。把 reference centers 再往内限制固定距离 ℓ，可保证 p 与 p+v_P 两端都满足上一节的 core 条件。候选边仍有 N/2−O(m) 条。

相应最近邻图的最大 degree 为2。对 sufficiently large m 没有周期造成的 self-loop 或 two-cycle 重复问题；greedy matching 每次最多删除3条候选边，因此每个 grain 有至少

\[
N/6-O(m)
\]

对 vertex-disjoint reference neighbors。经 (10) 映到实际零点后，仍是互不相交的 pairs。固定一个保守常数，例如 ρ=1/10，对所有足够大的 m，每个 grain 都有至少 ρN 对，并且实际 pair increment 与 vP 相差至多2η。

这一步需要 disjoint pairs：只有这样，“每一对至少有一个 bad endpoint”才能推出至少 ρN 个 bad points。仅有 O(N) 条高度重叠的边是不够的。

## 6. 任意低 RMS 匹配会造成两个晶向冲突

比较对象为任意单位密度三角格 L=RA 的 translate t+L，要求 Λm⊂L，所以它在原 torus 上有 N 个点。允许所有兼容 R、所有 t、所有 bijective matchings。零点按 multiplicity 枚举，平均平方误差按全部 N 个零点归一化。

设某个 matching 的 RMS 为 D。选择固定 ε>0，将匹配误差>ε的零点标为 bad。Markov 给

\[
\#\mathrm{bad}\le ND^2/\varepsilon^2.
\tag{12}
\]

若 D<ε√ρ，则 bad 少于 ρN。上一节的 disjointness 使每个 grain 至少有一对两端都 good 的 certified neighbors。

对每个这样的 pair，先选 actual zeros 的 plane lifts，分别在 reference p、p+vP 的 η 邻域内。再选相应 target points 的 lifts，使各自距 actual zero≤ε。由于 Λm⊂L，所有这些 lifts 都仍属于同一个 plane lattice translate t+L；两端之差 qP∈L 因而满足

\[
|q_P-v_P|\le2(\eta+\varepsilon)=:r.
\tag{13}
\]

这处理了 arbitrary matching 与 torus wrapping，没有假设匹配尊重晶粒标签。

取

\[
\eta=\varepsilon=\Delta/16=\ell/(16\sqrt7).
\tag{14}
\]

则 r=Δ/4<ℓ/4。三角格的最短非零长度为 ℓ，下一长度为√3ℓ；(13) 因此迫使 qA、qB 都是同一个目标三角格的最短向量。它们必满足 qB=ζqA，ζ⁶=1。于是

\[
\Delta
\le|v_B-\zeta v_A|
\le|v_B-q_B|+|q_A-v_A|
\le2r=\Delta/2,
\]

矛盾。

所以任何 matching 都有 RMS≥ε√ρ；对目标、旋转、平移及 permutations 取 inf，得到

\[
\boxed{\quad
d_{2,m}\ge \varepsilon\sqrt\rho
=\frac{\ell}{16\sqrt{70}}>0
\quad\text{对所有充分大的偶数 }m.
\quad}
\tag{15}
\]

这里的数值只是保守几何阈值；不需要或声称它最优。最大匹配距离当然也有同样正下界。实际上论证还给：对每个单晶目标与每个 matching，都有至少 ρN 个误差>ε的零点。

## 7. 最终反例的正确量词

(9) 与 (15) 给出同一列 pure LLL states，满足

\[
\delta_m\longrightarrow0,\qquad
\inf_{\text{single compatible triangle}}
W_2(\text{empirical zero probabilities})\ge c>0.
\]

因此不存在一个与通量、胞形和状态无关、且 ω(t)→0（t↓0）的全局单晶零点匹配模量 d₂≤ω(δ)。若希望明确写 δm>0，可接入已有 off-integer strictness 和纯态 equality classification：d₂>0 排除等号态。对主文目前的强证书输入，这些条件已具备。

反例只有一个 LLL wave function，不是把 mixed-state density matrix 代入 pure-state定理。χu_A+(1−χ)u_B 本身不在 LLL，但投影后的 u_m 在同一个明确 holonomy 的磁环面 LLL 中；所有零点结论应用于 u_m。

它不与真壳层线性集中冲突：两个晶粒具有相同的径向三角壳，仅角向不同。也不否定局部晶格形状稳定，因为界面只占 O(m)/N 的比例，两个大 cores 各自本来就是近三角晶格。

必须保留的比较条件是：目标在原 torus 上是相容的单个单位密度三角格，距离不按胞直径缩放，RMS 按全部 N 个零点的 probability weights 计算。若允许每个窗口单独选晶向、允许多晶目标或除以胞直径，结论会不同。

