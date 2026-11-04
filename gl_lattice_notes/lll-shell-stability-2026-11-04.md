# LLL overlap measures: quantitative shell stability

**同日后续更新：** 本文件保留单参数与全 Gaussian 参数的阶段性推导。使用 atomic 的完整插值逆后，已经得到更强的统一线性真壳层界和径向测试函数误差界，详见 [线性稳定性完整证明](linear-shell-attempt-2026-11-04.md) 与 [交叉审查](interpolation-redteam-2026-11-04.md)。固定胞的正定 Hessian 和状态／零点平方根率亦已在 [环面刚性 §10](torus-rigidity-2026-11-04.md) 补齐。下面历史段落中的“尚未证明”按各段采用的较弱输入理解；最终口径以新补篇为准。

日期：2026-11-04。状态：条件性工作证明；没有独立人工认证。本稿只处理磁环面的纯 LLL 态，不把零点当作相互作用点配置。外部条件是 [atomic certificate 的两项定量余量](../fourier_stability_proposal/certificate.md)，其 [归一化审计](../fourier_stability_proposal/certificate-audit.md) 已逐项核对；基础 LLL 恒等式来自 [当前论文 §§2–3](../paper/abrikosov_gaussian_certificate.tex)。正文的 “Hypothesis 1” 本身只有非负性，**不含**下面使用的零集及二次下界，因此这里确实使用了更强的 atomic 输入。

本稿的已闭合结论是：(i) 纯态的两个 Fourier 余量可以严格合并；(ii) 所有环面上有与通量无关的全节点二阶矩界；(iii) 第一假节点之前，这已是真壳层界；(iv) 任意固定、与三角格共度的环面上，所有有限频带都有真壳层线性界；(v) alias 权重给出一般固定环面的有限维线性判据。**本轮后半的新推进见 §8：利用全 Gaussian 参数的同节点证书及其统一曲率上界，得到任意固定频带、对所有通量一致的真壳层估计 δ exp(O_S(√log(1/δ)))，因而得到每个 θ<1 的 δ^θ 估计。** 它没有证明统一线性率。零点稳定性还需明确接入同轮的等号分类证明。

## 1. 固定记号与精确自对偶

采用论文单位 B=2π。设 Λ=Dℤ²，det D=N∈ℕ，v 是固定边界相位 LLL 空间中的单位向量。记

\[
k_j=D^{-T}j,\qquad U_j=T_{Jk_j},\qquad
q_j=|\langle v,U_jv\rangle|^2,\qquad G=(\mathbb Z/N\mathbb Z)^2.
\]

论文已证明 q 的 N-周期性、q₀=1、0≤q≤1、q₋ⱼ=qⱼ，以及

\[
\sum_{j\in G}q_j=N,\qquad
\mu=\sum_{j\in\mathbb Z^2}q_j\delta_{k_j},\qquad
\widehat\mu=\sum_{h\in\mathbb Z^2}a_h\delta_{Dh/N},
\quad
a_h=\frac1N\sum_{j\in G}q_je^{-2\pi i j\cdot h/N}.
\tag{1}
\]

**命题 1（纯态的精确自对偶）。** 对任意整数通量、任意胞形及边界相位，

\[
a_h=q_{Jh},\qquad \widehat\mu=J_*\mu.
\tag{2}
\]

这里 J(h₁,h₂)=(-h₂,h₁)。J 与 −J 的推前相同，因为 μ 偶对称。

**证明。** 在 Hilbert–Schmidt 空间中，Uₗ/√N 是正交规范基，Rⱼ=Ad(Uⱼ) 满足

\[
R_jU_\ell=e^{2\pi i j\wedge\ell/N}U_\ell
=e^{-2\pi i j\cdot J\ell/N}U_\ell.
\]

令 P=|v⟩⟨v|。纯态给出 qⱼ=⟨P,RⱼP⟩HS。字符 h 的投影 Eₕ 因而是到 U_{Jh} 张成的一维空间的投影，故

\[
\frac1{N^2}\sum_jq_je^{-2\pi i j\cdot h/N}
=\|E_hP\|_{\rm HS}^2
=\frac1N|\operatorname{tr}(U_{Jh}^*P)|^2
=\frac1Nq_{Jh}.
\]

乘 N 得第一个结论。由 NJD^{-T}=DJ，Jk_{-Jh}=Dh/N；结合 q 的偶性得测度恒等式。这个证明不需要奇通量的半相位约定。□

纯态是实质条件：对混态，|tr(PUⱼ)|² 与 tr(PUⱼPUⱼ*) 通常不同，不能沿用上面的等式。

## 2. 两个余量合成一个代价

置 b=√3/2、s(x)=b|x|²，

\[
\mathcal N=\{n\ge1:n\bmod36\in
\{0,1,3,4,7,9,12,13,16,19,21,25,27,28,31\}\},
\quad d_{\mathcal N}(s)=\operatorname{dist}(s,\mathcal N).
\]

令 f=f₁ 为 atomic 构造的**径向**证书，g=e^{-π|x|²}，并定义

\[
H(x)=g(x)-f(x)+\widehat f(x),\qquad
\delta=\beta_Q(v)-\Theta_\triangle.
\]

记 c(S)=c₁(S)>0 为 certificate.md 式 (1) 的常数。输入为

\[
g-f\ge c(S)d_{\mathcal N}(s)^2,\qquad
\widehat f\ge c(S)d_{\mathcal N}(s)^2
\quad(0\le s\le S).
\tag{3}
\]

因此 H≥0，H 的正半径零集**恰为** s∈𝒩，每个零在 s 坐标为二阶零，并且

\[
H(x)\ge 2c(S)d_{\mathcal N}(s(x))^2.
\tag{4}
\]

论文的 slack 恒等式与 (2) 给出

\[
\boxed{\quad
\delta=\int_{x\ne0}H(x)\,d\mu(x).
\quad}
\tag{5}
\]

径向性只用于把第二积分从 J_*μ 拉回 μ。一般非径向证书的正确合并代价是
g(x)−f(x)+f̂(Jx)，仍非负；不能擅自去掉 J。

原点必须删除。H(0)=1−f(0)+f̂(0)=Θ△，而 μ({0})=1；把原点留在二阶矩里会在 δ=0 时得到错误的正下界。

对任意 Borel 频带 B⊂{0<s≤S}，定义

\[
M_{\mathcal N}(B;\mu)
=\int_Bd_{\mathcal N}(s(x))^2\,d\mu(x).
\]

(3)–(5) 直接给出

\[
M_{\mathcal N}(B;\mu)\le\frac{\delta}{2c(S)}.
\tag{6}
\]

若 B 是径向频带，则 μ 与 μ̂ 的该矩相同，故

\[
M_{\mathcal N}(B;\mu)+M_{\mathcal N}(B;\widehat\mu)
\le\frac{\delta}{c(S)}.
\tag{7}
\]

一般 B 的联合式也成立，但需把两边分别限制在该 B 并直接使用原始两个余量；两个矩不一定相等。上述常数均与 N、胞形、相位和状态无关。对离所有节点至少 η 的带，(6) 给

\[
\mu(B\cap\{d_{\mathcal N}(s)\ge\eta\})
\le\frac{\delta}{2c(S)\eta^2}.
\tag{8}
\]

这些是 overlap 质量的估计，不是涡旋对数或衍射点数。

## 3. 真壳层与第一假节点

定义真正的 Eisenstein 壳层

\[
\mathcal E=\{m^2+mn+n^2:m,n\in\mathbb Z\}\setminus\{0\},
\qquad d_{\mathcal E}(s)=\operatorname{dist}(s,\mathcal E).
\]

𝒠⊂𝒩。40∈𝒩∖𝒠：若 m²+mn+n² 偶，则 m,n 都偶；假定它等于40，除4后等于10，再一次迫使 m,n 都偶，矛盾。不能把 (6) 的 𝒩 直接改成 𝒠。

不过有一个对所有通量一致的真壳层结论。40 以下的节点全为真壳，39 是前一个节点，因此

\[
d_{\mathcal E}(s)=d_{\mathcal N}(s)
\qquad(0\le s\le39.5).
\tag{9}
\]

故此范围内 (6)–(8) 原样给出真壳层稳定性。更一般，若 S<40，定义

\[
K(S)=
\sup_{\substack{0\le s\le S\\s\notin\mathcal N}}
\frac{d_{\mathcal E}(s)^2}{d_{\mathcal N}(s)^2}.
\]

所有区间内的零节点都是真节点，商在这些点连续延拓为1，所以 K(S)<∞，并有

\[
M_{\mathcal E}(\{0<s\le S\};\mu)
\le\frac{K(S)}{2c(S)}\delta.
\tag{10}
\]

当 S≤39.5 时 K(S)=1。任何包含假节点40的实数区间上，这个逐点比较常数都无穷大；这说明的是**该逐点证明失效**，不是反证了纯态的一致稳定性。

平方半径矩还控制到圆周并集的实际欧氏距离。若
Σ𝒠={x:s(x)∈𝒠}，则

\[
\operatorname{dist}(x,\Sigma_{\mathcal E})^2
=\frac1b\min_{n\in\mathcal E}
\frac{|s(x)-n|^2}{(\sqrt{s(x)}+\sqrt n)^2}
\le \frac1b d_{\mathcal E}(s(x))^2.
\tag{11}
\]

但径向矩本身没有选出共同角向取向，也没有重建 Fourier 相位。

## 4. 任意固定三角共度胞：所有有限带的真壳层线性界

称 Λ 为三角共度胞，如果存在旋转 R，使 Λ 与 RA 共度，其中 A 是单位面积三角格。它不必是 mA，也不必本身呈三角形。

**算术引理。** 若 z∈ℚ(√−3)，且 z z̄ 是正整数，则 z z̄∈𝒠。因此对于三角共度胞，

\[
x\in\Lambda^*,\quad s(x)\in\mathbb Z_{>0}
\quad\Longrightarrow\quad s(x)\in\mathcal E.
\tag{12}
\]

**证明。** 写 z=(a+bω)/d，ω=e^{iπ/3}，a,b,d∈ℤ。每个 p≡2 mod3 对 Eisenstein 范数的 valuation 都是偶数：Q(a,b)≡0 mod p 时，非零比值会给出不存在的三次单位根，因此 p|a,b；递归得偶性。由 Q(a,b)=nd²，n 中这些素数的 valuation 也是偶数。反过来，正整数具有此素因子条件当且仅当它是 Eisenstein 整数范数：3 是 1+ω 的范数，每个 p≡1 mod3 在 Euclidean 环 ℤ[ω] 分裂，每个 p≡2 mod3 的偶次幂是整数 p^e 的范数。分裂结论可由模 p 的三次单位根和 ℤ[ω] 的 Euclidean gcd 得到。乘法性完成证明。

若 Λ 与 RA 共度，则 Λ*⊂ℚ(RA*)。以单位三角基坐标写 x，s(x) 正是有理 Eisenstein 范数，应用前半即得 (12)。□

这特别说明：**固定三角超胞的 reciprocal grid 根本不会精确落在40或任何其他假整数节点上。** 问题是大通量下可以越来越靠近假节点，不能由此宣称一致间隔。

**定理 2（固定胞、任意有限带）。** 若 Λ 三角共度，则对每个 S<∞ 存在有限 C(Λ,S)，对其任意相位和任意纯 LLL 态有

\[
M_{\mathcal E}(\{0<s\le S\};\mu)
\le C(\Lambda,S)\delta.
\tag{13}
\]

同一界适用于 μ̂。一个显式常数是

\[
C(\Lambda,S)=\frac1{2c(S)}
\max_{\substack{x\in\Lambda^*,\,0<s(x)\le S\\s(x)\notin\mathcal N}}
\frac{d_{\mathcal E}(s(x))^2}{d_{\mathcal N}(s(x))^2},
\tag{14}
\]

空最大值取0。真节点上的两项均为0，可从求和中删除。

**证明。** 有界频带内的 lattice points 有限。(12) 排除了“分母零、分子正”的点。逐点比较并用 (6)。□

若 Λ⊂RA 的指数为 N，则 s(Λ*)⊂N^{-2}ℤ。令
D(S)=max(1,|S−1|)，因为1∈𝒠而有 d𝒠(s)≤D(S)。任何非整数 s 的 d𝒩(s)≥N^{-2}，故可用粗略但完整的

\[
C(\Lambda,S)\le\frac{D(S)^2N^4}{2c(S)}.
\tag{15}
\]

对于 Λ=mRA，N=m²，而 s(Λ*)⊂N^{-1}ℤ，N⁴ 可改为 N²。这些只是保守上界；并不声称真实最优常数随通量这样增长。一般共度胞可用任何使 s(Λ*)⊂d^{-1}ℤ 的整数 d，将右端替换为 D(S)²d²/[2c(S)]。

## 5. Alias 权重：一般固定胞的确切判据

令 L=NΛ*，为 μ 的周期格。对 r∈G 选代表 kᵣ=D^{-T}r，定义

\[
W_r=\sum_{\substack{\ell\in L\\k_r+\ell\ne0}}H(k_r+\ell),
\quad
T_r(S)=\sum_{\substack{\ell\in L\\0<s(k_r+\ell)\le S}}
d_{\mathcal E}(s(k_r+\ell))^2.
\tag{16}
\]

H 为 Schwartz 函数，W 绝对收敛；T 是有限和。由非负性，重排无歧义：

\[
\boxed{\quad
\delta=\sum_{r\in G}W_rq_r,\qquad
M_{\mathcal E}(S;\mu)=\sum_{r\in G}T_r(S)q_r.
\quad}
\tag{17}
\]

特别地，

\[
W_r=0
\iff s(k_r+\ell)\in\mathcal N
\quad\text{对所有非零的 }k_r+\ell.
\tag{18}
\]

若 Tᵣ>0 蕴含 Wᵣ>0，则

\[
C_{\rm alias}(\Lambda,S)
=\max_{T_r>0}\frac{T_r}{W_r}<\infty
\tag{19}
\]

直接给出 (13)。这个常数能利用带外 aliases，可能远好于 (14)。任何一个发现的离节点 alias 即可给可认证的下界

\[
W_r\ge2c(S')d_{\mathcal N}(s(k_r+\ell))^2>0
\tag{20}
\]

其中 S'≥s(kᵣ+ℓ)。不必数值近似整个 Schwartz 尾。若需多 alias，下界可相加。

### 一般胞中逐项 alias 去假壳层确实失败

取 Λ=√40 A，N=40。其 L=NΛ*=√40 A*，故 r=0 的所有非零 aliases 满足 s=40Q，Q∈𝒠。由于40≡4 mod36，4I mod36⊂I，所有这些数都在𝒩。因此

\[
W_0=0,\qquad T_0(S)>0\quad(S\ge40).
\tag{21}
\]

而 q₀=1 是每个态必须有的。这个例子只反驳“每个坏 coset 都有正 alias 代价”；它**没有**构造 δ=0 的纯态。要排除这种胞上的等号，必须使用不同 qᵣ 之间的 Moyal、自对偶或 rank-one 约束。

### 可复核的有限线性规划准则

把所有必要线性约束收集成紧多面体

\[
\mathcal P_N=\{q:\ q_0=1,\ 0\le q_r\le1,\ q_{-r}=q_r,\
\sum q_r=N,\ {\cal F}_\sigma q=q\}.
\]

纯态的 q 属于它；反向不成立。令零代价面
F={q∈𝒫N:W·q=0}。

若 F 为空，或 T·q=0 对所有 q∈F 成立，则存在有限 C，使

\[
T\cdot q\le C\,W\cdot q\qquad(q\in\mathcal P_N).
\tag{22}
\]

严格证明只需把 q 写成有限个顶点的凸组合：对 W·v>0 的顶点取最大比值 (T·v)/(W·v)；零代价顶点的 T 值为0。若某个零代价面顶点有 T·v>0，则该 LP 松弛不能证明此界，但仍不能断言纯态反例。

实现时只需知道 W 的零集，并以有限 aliases 的正下界替代其余 W；证书常数依然严格。这个判据没有把数值求解器的浮点“零”当作证明。

## 6. 固定胞上的紧性、状态稳定性与后续依赖

固定 Λ、相位和 N 后，纯态空间为紧的复射影空间 CP^{N−1}。

以下状态距离取投影矩阵的 Hilbert–Schmidt 距离
\(d([v],[w])=\||v\rangle\langle v|-|w\rangle\langle w|\|_{\rm HS}\)；这是半代数度量，且与通常局部射影距离等价。

令

\[
\mathcal Z_{\Lambda,\tau}
=\{[v]:\beta_Q(v)=\Theta_\triangle\}.
\]

β 是单位球面上的实四次多项式。由 (17)，𝒵 亦是有限个二次振幅方程

\[
\langle v,U_rv\rangle=0
\qquad\text{对所有 }W_r>0
\tag{23}
\]

的共同零集。这包括 r=0：若 W₀>0，等号集为空。

**不需任何三角分类的紧性结论。** 若 𝒵 非空，则对每个 ε>0，紧集
{dist([v],𝒵)≥ε} 上 δ 有严格正最小值。故 δ→0 强迫 dist([v],𝒵)→0。若 𝒵 为空，则该胞有正能隙

\[
\varepsilon_{\Lambda,\tau}
=\min_{[v]}\{\beta_Q(v)-\Theta_\triangle\}>0.
\tag{24}
\]

这一证明真实但不产生显式幂次；它也未识别 𝒵。

可进一步接入通常的实半代数误差界：因 δ≥0 是多项式、零集紧，存在 C,p>0，使

\[
\operatorname{dist}([v],\mathcal Z)^p\le C\,\delta(v).
\tag{25}
\]

该步骤的标准输入是“一变量正半代数函数在端点有幂次下界”。具体应用是对 t>0 取
m(t)=min{δ(v):dist([v],𝒵)≥t}；量词消去使 m 为半代数函数，m(t)>0，其 Puiseux 首项给 m(t)≥ct^p。这里没有计算 p，更没有证明 p=2 或对 N 一致。(25) 是对**完整等号集**的估计；只有另有等号分类，才是到三角态的估计。

### 若接入环面等号分类，可以得到什么

同轮的 [环面刚性工作证明](torus-rigidity-2026-11-04.md) 证明路线为：“任意纯态等号态是单位密度三角态”；其 rank-one 算术证明仍待独立复核。将它作为另一项明确输入，可得如下推论。

1. 存在等号态的胞必须与某个旋转单位三角格共度。因其零点集为三角格且 Λ 周期平移保持零点集，实际上 Λ 是该三角格的子格。因此该胞已由定理2覆盖，任意有限带真壳层矩都线性受控。
2. 对不存在等号态的固定胞，(24) 给正能隙。由于 g≥e^{-πS/b} 于带内，

\[
M_{\mathcal E}(S;\mu)
\le D(S)^2e^{\pi S/b}\,\beta_Q(v)
\le D(S)^2e^{\pi S/b}
\left(1+\frac{\Theta_\triangle}{\varepsilon_{\Lambda,\tau}}\right)\delta.
\tag{26}
\]

因此**等号分类一旦成立，任意固定胞都有某个真壳层线性常数**。不相容胞的这个结论可能只是正能隙造成的空泛近极小陈述；它不是通量一致估计。
3. 将 (25) 与等号分类合并，得到固定胞到三角态集合的 Hölder 稳定性。若能另证三角态的横向 Hessian 正定，则可把指数提升为通常的 dist≤C√δ。没有 Hessian 证明时不得这样写。
4. 在固定有限维 LLL 空间，系数范数控制 C^r 局部范数。等号三角态的零点均简单；有限覆盖、零点处非零导数和 Rouché 定理给出：足够接近时，每个三角零点小圆盘内恰有一个零点，零点位移≤C·状态距离。因此 (25) 可传给匹配后涡旋位移，但常数仍依赖固定胞；它没有导出 GL 极限中的统一坏涡旋比例。

本节的半代数论证只使用标准误差界机制；尚未为其指数寻求有效最佳值。它不替代独立的 rank-one 等号分类，也不替代 GL→LLL 投影误差估计。

## 7. 当前能交给 Target 3 的内容与不能省略的缺口

可以直接引用 (6)–(10)、定理2、alias 恒等式 (17) 及其有限 LP 判据。它们把原 proposal 的 “joint moment applies verbatim” 精确化了：要先删两个原点，纯态自对偶使径向两矩相同，二次常数多出因子2；全节点不能默认为真壳层。

**阶段性失败与修正。** §§1–6 的单参数/alias 路线不能给跨入40后的通量一致常数：固定三角胞的最小离节点间隔可随胞增大消失，带外 aliases 可移到远端。这个障碍在本轮后半由 §8 的全参数多项式滤波绕过，得到一致的每个 θ<1 幂次；一致线性率 θ=1 以及一致状态/零点稳定性仍未证明。

点配置项目的短对删点、Voronoi 面积和六近邻计数不适用于 μ：μ 是非整数权的 overlap comb，不是零点差分测度。μ 的径向质量估计本身既不恢复复 overlap 的相位，也不把峰位直接对应到零点。任何引用点配置的真壳层或晶粒定理，必须另补连接这些对象的证明。

**复核边界。** 本稿的符号与 Fourier 因子已对照论文 (qdef)、(finiteweyl)、(muhat)、(slack)。有限频带和共度算术部分是本轮推导；没有重复执行 atomic 原证书的整数 checker。等号分类和数值 Hessian 的状态应分别读它们的独立工作记录，不能把同轮计算成功当作本稿未证部分的认证。


## 8. 新推进：全参数证书给出通量一致的真壳层近线性率

本节使用比 §2 的单参数下界更多的源材料。新增输入来自 atomic 原文 [build/main.tex](../papers/00_openai_090/An-atomic-certificate-for-triangular-lattice-universal-optimality-September-26-2026/build/main.tex)：全参数共同节点与 jets（约1692–1718行），统一 coefficient bounds 和 curvature envelopes（约1756–1833、2085–2148行）。下面给出从这些输入到所需上界的推导，不把“都是 Schwartz 函数”误当作参数一致估计。

### 8.1 同一零集对所有 Gaussian 参数成立

对 α>0 写 gα(x)=e^{-πα|x|²}、fα 为 atomic 证书，

\[
H_\alpha=g_\alpha-f_\alpha+\widehat f_\alpha,\quad
\Theta_\alpha=\sum_{a\in A}e^{-\pi\alpha|a|^2},\quad
\delta_\alpha=\int g_\alpha\,d\mu-\Theta_\alpha.
\]

由于两个 origin atoms 都是1，Poisson 联系和纯态径向自对偶给出

\[
\delta_\alpha=\int_{x\ne0}H_\alpha(x)\,d\mu(x)\ge0.
\tag{27}
\]

对**每个** α，两个 slack 在每个正节点 n∈𝒩 同时取零（也包括40），并非只在真实三角格点取零。这从 source Eq. (39) 的 J₁=G、J₁'=G'、J₂=J₂'=0，以及 α<1 的 Fourier complement 精确推出。

因此 δ₁=0 使 μ 支撑在原点和这些整数节点，并使所有 δα=0。这已经能排除假壳并恢复壳层重数。具体地，令 aₙ=μ({s=n})，n∈𝒩，其他正整数置0。其生成函数

\[
F(t)=\sum_{n\ge1}a_nt^n
\]

在 |t|<e^{-κ} 内解析，其中 κ=π/b；因为 ∑aₙe^{-κn}<∞。对 α=2,3,…，(27) 给
F(e^{-κα})=∑_{n≥1}rₙe^{-καn}，其中 rₙ 是 Eisenstein 范数 n 的表示数。这些参数点在解析域内积聚于0，解析唯一性给 aₙ=rₙ。因此

\[
\delta_1=0\quad\Longrightarrow\quad
s_*(\mu-\delta_0)=\sum_{n\in\mathcal E}r_n\delta_n.
\tag{28}
\]

同一论证甚至适用于任意双正 tempered 测度 μ、μ̂，二者 origin atoms 均为1：从 α=1 的两项零 slack 分别得到两测度的节点支撑，然后对每个 α 应用原始双测度 slack 恒等式即可。不需要把 μ 解释为纯态或点配置。

(28) 只确定径向推前；它不是角向格子分类。§6 的纯态等号分类依然有实际内容。

### 8.2 源材料蕴含对 α≥1 的统一 slack 比较

记 z=zα=[π(α/b−h)]^{-1}、h=17/50，

\[
D_\alpha=Q_1ze^{1/z},\qquad
G_\alpha(s)=Q_1ze^{(1-s)/z}.
\]

因为 0<z≤z₁<1，Dα≥D₁。原文在 α≥1 的整个参数范围内控制 finite pole lists 的 norm <3.01，tail lists 的 ℓ¹ norm <3·10⁻⁹，direct constant columns 为 C₁=−.006、C₂=.006。其波表示中，除 e^{-πhs} 后的 direct/transformed waves 都具有非正实指数；尾列的频率及总变差有固定界。故存在一个**与 α 无关的有限常数** KJ，使

\[
\frac12|J_{\alpha,i}''(s)|\le K_J
\qquad(s\ge0,\ i=1,2,\ \alpha\ge1).
\tag{29}
\]

这是可从有限源数据计算的常数，不是新假设。一个保守定义是

\[
K_J=
3.01(1510)+(3\cdot10^{-9})(26500)
+.006\,C_{\rm tr}(0)
+.003\|P''\|_\infty.
\tag{30}
\]

这里 1510、26500 是 curvature envelope 表 s₀=0 的两项；Ctr(0) 是 transformed constant column 在 s≥0 上半绝对二阶导的固定有限上界，可按 source 的固定有限 spectral row 直接取
(1/2)∑ⱼ|Vⱼ|·|λⱼ|·|wⱼ|²。最后一项是 direct constant ±.006P 的半曲率。P 是有限三角多项式，故其二阶导有可计算的有限上界。无需用原文只在 s≥14.5 给出的 .002 去冒充 s≥0 的上界。

补充：source 约1339行的 raw curvature 表已给出 Ctr(0)<13530。又因 P 是15个因子 2−2cos(π(s−i)/18) 的乘积，直接两次求导给

\[
\|P''\|_\infty
\le15\frac{\pi^2}{162}4^{14}
+15\cdot14\frac{\pi^2}{81}4^{13}
=\frac{80\pi^2}{27}4^{13}.
\]

故 (30) 可以完全取上述显式数值/表达式；常数很大，但没有待拟合参数。

令

\[
U_\alpha(s)=
\frac{G_\alpha(s)-J_{\alpha,1}(s)+J_{\alpha,2}(s)}{D_\alpha},
\qquad H_\alpha(x)=e^{-\pi hs(x)}U_\alpha(s(x)).
\]

在每个节点，Uα 与 Uα' 都为0。若 s≥1/2，最近正节点与 s 之间整段仍在 [1/2,∞)。而

\[
\frac{G_\alpha''(s)}{D_\alpha}=z^{-2}e^{-s/z}
\le\sup_{t>0}t^2e^{-t/2}=\frac{16}{e^2}.
\]

Taylor 余项及 (29) 给

\[
0\le U_\alpha(s)
\le \left(\frac8{e^2}+\frac{2K_J}{D_1}\right)
d_{\mathcal N}(s)^2\qquad(s\ge1/2).
\]

若 0≤s<1/2，最近节点为1，d𝒩(s)=1−s≥1/2。从节点1展开 J₁、J₂，使用
Gα(1)/Dα=e^{-1/z}≤1、
|Gα'(1)|/Dα=z^{-1}e^{-1/z}≤1/e，以及 Gα(s)/Dα≤1，得

\[
0\le U_\alpha(s)
\le 2+\frac1e+\frac{2K_J}{D_1}
\le 4\left(2+\frac1e+\frac{2K_J}{D_1}\right)d_{\mathcal N}(s)^2.
\]

于是可固定

\[
U_*=8+\frac4e+\frac{8K_J}{D_1},\qquad
C_*=\frac{D_1U_*}{0.00048},
\]

并由单参数 pointwise lower bound H₁≥(0.00048/D₁)e^{-πhs}d𝒩² 得

\[
\boxed{\quad
0\le H_\alpha(x)\le C_*H_1(x)
\quad(\alpha\ge1,\ x\in\mathbb R^2).
\quad}
\tag{31}
\]

零节点处按连续性理解。因而对所有胞、所有通量、相位和纯态，

\[
0\le\delta_\alpha\le C_*\delta_1
\qquad(\alpha\ge1).
\tag{32}
\]

对于 0<α<1，Fourier complement 给 Hα=α⁻¹H1/α，故 δα≤(C*/α)δ₁。统一公式为

\[
\delta_\alpha\le C_*\max(1,\alpha^{-1})\delta_1.
\tag{33}
\]

后面的滤波只用 α 为正整数，故 (32) 已经足够。常数 C* 很保守，但有限且不依赖通量。这一步需要完整源 construction 的参数一致 coefficient/curvature 信息；单有每个 fα 分别 Schwartz 不足以推出它。

### 8.3 非负多项式滤波，不做整数取整

按递增顺序枚举真壳 1=e₁<e₂<…，令

\[
t(s)=e^{-\kappa s},\quad t_n=e^{-\kappa n},\quad
P_K(t)=t\prod_{j=1}^K(t-t_{e_j})^2
=\sum_{\ell=1}^{2K+1}c_{\ell,K}t^\ell.
\tag{34}
\]

Pₖ(t)≥0 对 t≥0 成立，并且在前 K 个真壳恰有二重零。它直接作用于实际的连续 s；没有把 s snap 到整数，因此不会产生 O(√δ) 的取整误差。

其系数的绝对和满足

\[
\sum_\ell|c_{\ell,K}|
=\prod_{j=1}^K(1+t_{e_j})^2
\le\exp\left(2\sum_{n\ge1}e^{-\kappa n}\right)
=:B_*<\infty.
\tag{35}
\]

这里未归一多项式的 coefficient norm **不随 K 增长**。由 (32)，

\[
\left|\int P_K(t(s(x)))\,d\mu(x)
-\sum_{a\in A}P_K(t(s(a)))\right|
\le B_*C_*\delta.
\]

两边原点贡献都是 Pₖ(1)，精确相消。其余三角格贡献来自 e>eK。对每个这样的壳 n，所有因子满足
|tₙ−t_{eⱼ}|≤t_{eⱼ}。因此

\[
\begin{aligned}
\int_{x\ne0}P_K(t(s(x)))\,d\mu(x)
&\le B_*C_*\delta
+\sum_{n>e_K}r_nt_n\prod_{j\le K}(t_n-t_{e_j})^2\\
&\le B_*C_*\delta
+(\Theta_\triangle-1)\exp\left(-2\kappa\sum_{j\le K}e_j\right)\\
&\le B_*C_*\delta
+(\Theta_\triangle-1)e^{-\kappa K(K+1)}.
\end{aligned}
\tag{36}
\]

最后只用了 eⱼ≥j；不需要真实 Eisenstein 壳层的渐近密度。每个积分均有限，因为 Pₖ 没有常数项；如果省去 (34) 最前的 t，就会因 μ 的总质量无限而失去这一点。

固定 S>0，选 K₀ 使 eK₀>S+1，并令

\[
a_S=e^{-\kappa S}(1-e^{-\kappa})\in(0,1),\qquad
m_S=\min_{0\le s\le S}
\frac{P_{K_0}(t(s))}{d_{\mathcal E}(s)^2}>0.
\tag{37}
\]

真壳零点处用正的二阶极限延拓此比值。其余点分子、分母均正，故 mS 是明确的正有限区间最小值。对 j>K₀、s≤S，有 |t(s)−t_{eⱼ}|≥aS。因而对 K≥K₀，

\[
P_K(t(s))\ge
m_Sa_S^{2(K-K_0)}d_{\mathcal E}(s)^2
\quad(0\le s\le S).
\]

合并 (36) 得到可以直接检验的整族界

\[
\boxed{\quad
M_{\mathcal E}(S;\mu)
\le
\frac{a_S^{-2(K-K_0)}}{m_S}
\left[B_*C_*\delta+
(\Theta_\triangle-1)e^{-\kappa K(K+1)}\right]
\qquad(K\ge K_0).
\quad}
\tag{38}
\]

所有常数与 Λ、N、相位和状态无关。带内归一化只损失 exp(O_S(K))，三角尾项衰减 exp(−κK²)；这两项的量级不能混淆。

**定理 3（一致的真壳层近线性率）。** 在上述 atomic 全参数输入下，对每个有限 S>0，存在 CS、AS、δS>0，使任意整数通量环面上的纯 LLL 态满足

\[
\boxed{\quad
M_{\mathcal E}(S;\mu)
\le C_S\delta
\exp\!\left(A_S\sqrt{\log(1/\delta)}\right),
\qquad 0<\delta\le\delta_S.
\quad}
\tag{39}
\]

例如可取 δS=e^{-κK₀²}，
AS=2log(1/aS)/√κ，并取
CS=aS⁻²mS⁻¹[B_*C_*+Θ△−1]。
证明是在 (38) 中取 K=⌈√(log(1/δ)/κ)⌉。此时 tail≤δ，K≤√(log(1/δ)/κ)+1。

因此对每个 θ∈(0,1)，存在 CS,θ，使

\[
M_{\mathcal E}(S;\mu)\le C_{S,\theta}\delta^\theta
\qquad(0\le\delta\le1).
\tag{40}
\]

小 δ 的换算用
AS√L≤(1−θ)L+AS²/[4(1−θ)]；中间区间 δS≤δ≤1 用
M𝒠≤D(S)²e^{κS}(Θ△+1) 即可补齐。δ=0 时由 (38) 令 K→∞，也直接得 M𝒠=0。由于 μ̂=J_*μ，径向矩对 μ̂ 同样成立，联合矩只多一个因子2。

对任意固定带内的壳外区域 d𝒠≥η，质量界是 (39) 或 (40) 的右端除 η²。若带围住40且与真实壳保持正距离，这就定量控制假壳40附近的总 overlap 质量，常数对通量一致。

### 8.4 结果的准确边界

这是一个**真壳层、固定频带、与通量无关**的定量结论，超出了单参数证书能够直接看到的全节点结论。它完全使用 Gaussian 证书族及 Fourier positivity/selfduality；没有使用点配置几何，也没有把 q 当成零点相关函数。

**可复用的推广。** 事实上，(39)–(40) 适用于任意 tempered 双正测度 μ、μ̂，只要两个 origin atoms 都为1，并将 C* 换成 2C*。理由是各单独 slack Sα,1=gα−fα、Sα,2=f̂α 满足

\[
0\le S_{\alpha,i}\le H_\alpha
\le U_*e^{-\pi hs}d_{\mathcal N}(s)^2
\le2C_*S_{1,i}\qquad(\alpha\ge1).
\]

把两个对应不等式分别对 μ、μ̂ 积分，得到 δα≤2C*δ₁，再原样使用滤波。对偶测度具有相同 δ₁，因为 g₁ 自 Fourier 对偶，故两者都有同样的真壳层界。这个推广只说明 Gaussian Fourier-stability 框架可复用本节的证明，不在本轮改写点配置项目的结论或证明记录。

尚未得到 (39) 中指数修正因子的统一常数替代，所以没有证明 M𝒠≤CSδ。固定共度胞仍保留 §4 的精确线性率。由壳层质量走向共同取向、状态距离和涡旋位置，仍需独立结构论证；本节不补出这些缺失信息。

本节的新颖性未经文献排查。它是基于未评审 atomic 手稿的条件性工作推导；统一曲率输入、滤波系数及尾界应在对外声称定理前另做独立逐项复核。

**同轮交叉检查。** 另一个协作分支逐项检查了 §8 的参数一致曲率、s<1/2 分支、原点抵消、多项式系数绝对和、带内正下界、三角尾和及 K 的选择，未发现缺口，并指出 raw curvature 表中的13530可直接使用。本分支也逐节读取了环面刚性稿，未发现 split 算子值归纳、projective commuting subgroup 重数或换胞保持 μ 的断点。这是同系统 AI 交叉检查，不是独立人工认证。


