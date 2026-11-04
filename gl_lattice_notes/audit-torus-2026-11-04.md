# 任意磁环面上的 LLL—双正测度推导审查（2026-11-04）

本报告逐式审查 [lll-test.md](lll-test.md) §§1–3，即原文件第 5–54 行。审查所读文件的 SHA-256 为 `ED371C21B99B57C3218CC04B1A063462CED9BF070DE0EFEBDB20DC2CEC58AA46`。以下论证从定义重新推导；既有“已复算”的记录不作为依据。这里只检查有限磁环面部分，不检查圆盘极限、有限半径估计或上游证书的构造。

**结论。** 在下文明确写出的 Schwartz Gaussian 证书假设下，任意正整数通量、任意形状和任意相容磁边界相位的纯态下界成立。没有发现使公式 (1)–(3) 失效的反例或符号错误。原稿在磁边界相位、一般情形的维数以及非平面 $L^2$ 态的再生上写得过简；本报告给出可直接补入正文的自包含证明。该结论是 GPT 的内容审查，不是独立非 GPT 复核，也不认证上游证书。

## 1. 逐项问题表

| 原稿定位 | 潜在缺口或易错点 | 本轮判定与补法 |
|---|---|---|
| 第 7、9 行 | 磁场、零点密度与 Laplacian 的 $2\pi$ 因子 | 正确；见 §2。有限胞结论不需要预设非周期零点密度。 |
| 第 13、18 行 | “任意相容相位”未明确写出 cocycle；引用 Nier 的特殊胞不能独自证明所有 $N$、所有形状 | 补写边界乘子及任意两生成元相位的相容规则，见 §3。 |
| 第 13 行 | LLL 维数 $N$ 是后面 HS Parseval 的关键前提，仅一句断言不够自包含 | §4 用整个周期函数的 Fourier 递推证明维数恰为 $N$，同时证明空间对每个 holonomy 非空。 |
| 第 18 行 | $NJ D^{-T}=DJ$、平移是否保持原 holonomy、模 $N$ 是否只差中心相位 | 均正确；见 §3。无须假设 $N$ 是平方数或素数。 |
| 第 20–26 行 | 周期态不在平面 $L^2$，直接调用平面正交投影有定义域风险；绝对收敛本身不等于再生恒等式 | 可修补而不改变公式。§5 用径向缩放及支配收敛建立再生，再以折叠核定义胞上自伴算子。 |
| 第 22–28 行 | Gaussian 因子、频率、平方后指数和胞面积的混用 | 原式正确：振幅因子为 $e^{-\pi|k|^2/2}$，模方因子为 $e^{-\pi|k|^2}$；见 §6。 |
| 第 34–38 行 | 有限 Weyl 代表一般不是普通群表示；复合 $N$、偶数 $N$ 是否漏掉类 | 只有共轭作用需要是普通表示。迹消失与 HS 基在所有 $N$ 成立；见 §7。 |
| 第 40–44 行 | Fourier 梳状测度前因子可能误成 $1/N^2$；无限测度的 Fourier 变换需说明意义 | 正确因子是 $1/N$；用缓增分布解释，结果是正的局部有限纯点测度，见 §8。 |
| 第 46–54 行 | 原点值、两侧原子和偶性可能漏项；“Gaussian 最优”是否足以提供所需证书 | 恒等式正确，但必须显式假定完整的函数证书，不能只假定格子类的 theta 最优性。见 §9。 |
| 第 54 行 | 固定任意 holonomy 时“三角相容胞取等”是否仍成立 | 成立：磁平移可将相容三角态的边界相位调整到任意给定 holonomy，见 §10。 |

## 2. 约定与零点数

用复坐标 $z=x_1+ix_2$，$Jz=iz$，并定义
\[
a\wedge b=a_1b_2-a_2b_1=-\operatorname{Im}(a\bar b).
\]
设 $D$ 为实可逆 $2\times2$ 矩阵，$\det D=N>0$ 为整数，$\Lambda=D\mathbb Z^2$。胞面积为 $N$，磁场为 $2\pi$。内积采用 $\langle u,v\rangle_Q=\int_Q\bar u v$。

若 $u=e^{-\pi|z|^2/2}F(z)$，$F$ 整且不恒为零，则
\[
\Delta\log|u|=2\pi\sum_p m_p\delta_p-2\pi.
\]
所以 $\Phi=-\log|u|$ 满足原稿第 9 行的恒等式。对磁周期态，$|u|$ 周期，$\log|u|$ 是环面上的局部可积函数；其分布 Laplacian 在环面上的积分为零。因此每胞零点数（计重数、按环面识别）恰为 $N$。若用闭平行四边形计数，须避免将边界零点重复计算；可选不经过零点的平移胞。

## 3. 磁平移和任意 holonomy

定义与原稿相同的
\[
(T_hu)(z)=e^{i\pi\operatorname{Im}(z\bar h)}u(z-h).
\]
直接计算得到
\[
T_aT_b=e^{i\pi(a\wedge b)}T_{a+b},\qquad
T_aT_b=e^{2\pi i(a\wedge b)}T_bT_a,\qquad T_h^{-1}=T_{-h}.
\tag{A}
\]
而且
\[
T_hu=e^{-\pi|z|^2/2}
 e^{\pi z\bar h-\pi|h|^2/2}F(z-h),
\]
故磁平移保持 LLL。

把磁边界条件写成 $T_\lambda u=\tau_\lambda u$，其中 $|\tau_\lambda|=1$。相容性准确地是
\[
\tau_{\lambda+\eta}=e^{-i\pi(\lambda\wedge\eta)}
 \tau_\lambda\tau_\eta.
\tag{B}
\]
对任意格子基 $a,b$，$a\wedge b=N$，所以 $T_a,T_b$ 交换；两生成元的单位相位可以任取，由 (B) 唯一确定全部相位。边界函数形式为
\[
u(z+\lambda)=s_\lambda(z)u(z),\qquad
s_\lambda(z)=\tau_\lambda^{-1}e^{i\pi\operatorname{Im}(z\bar\lambda)}.
\tag{C}
\]
这尤其给出 $s_{-\lambda}(z)=\overline{s_\lambda(z-\lambda)}$。

令 $k\in\Lambda^*=D^{-T}\mathbb Z^2$，$h=Jk$。因为
\[
\lambda\wedge Jk=\lambda\cdot k\in\mathbb Z,
\]
(A) 表明 $T_h$ 与所有 $T_\lambda$ 交换，从而保持既定 holonomy。$|T_hu(z)|=|u(z-h)|$，周期积分平移不变，故它在该胞的 LLL 空间上酉。

二维矩阵恒等式 $D J D^T=N J$ 给出
\[
N J D^{-T}=D J.
\tag{D}
\]
因此 $j$ 换成 $j+Nm$ 时，$JD^{-T}j$ 增加格子向量 $DJm$；(A)、(B) 表明对应算子只差单位标量。故重叠模方 $q_j$ 确实定义在 $G=(\mathbb Z/N)^2$ 上，且 $q_0=1$、$q_{-j}=q_j\in[0,1]$。

## 4. 任意形状及 holonomy 下维数恰为 $N$ 的自包含证明

旋转坐标，将格子基写成 $a=L>0$、$b=L\omega$，其中 $\operatorname{Im}\omega>0$，$L^2\operatorname{Im}\omega=N$。将两生成元的边界条件记为
\[
F(z+L)=e^{i\theta_1}e^{\pi Lz+\pi L^2/2}F(z),
\]
\[
F(z+L\omega)=e^{i\theta_2}
 e^{\pi L\bar\omega z+\pi L^2|\omega|^2/2}F(z),
\]
其中 $\theta_1,\theta_2\in\mathbb R$ 任意。设
\[
H(\zeta)=e^{-i\theta_1\zeta}e^{-\pi L^2\zeta^2/2}F(L\zeta).
\]
则
\[
H(\zeta+1)=H(\zeta),\qquad
H(\zeta+\omega)=e^{i\theta_2-i\theta_1\omega}
 e^{-2\pi iN\zeta-\pi iN\omega}H(\zeta).
\tag{E}
\]
任何整个 $1$-周期函数均有在紧集上正规收敛的 Fourier 展开
$H(\zeta)=\sum_{n\in\mathbb Z}c_n e^{2\pi in\zeta}$；这是将其看作 $e^{2\pi i\zeta}\in\mathbb C^*$ 上的全纯函数后的 Laurent 展开。由 (E) 比较 Fourier 系数，
\[
c_{n+N}=e^{-i\theta_2+i\theta_1\omega}
 e^{\pi i(2n+N)\omega}c_n.
\tag{F}
\]
故全部系数由 $c_0,\ldots,c_{N-1}$ 唯一决定。反过来，对 $0\le r<N$、$m\in\mathbb Z$ 定义
\[
c_{r+mN}=c_r\exp\!\left[-im\theta_2+im\theta_1\omega
 +\pi i\omega(2rm+Nm^2)\right].
\tag{G}
\]
其绝对值含有 $e^{-\pi N\operatorname{Im}\omega\,m^2+O(|m|)}$。乘上 $e^{2\pi i(r+mN)\zeta}$ 后仍在每个紧集上绝对正规收敛，故任意 $N$ 个初值都给出满足 (E) 的整个 $H$，进而给出满足边界条件的 $F$。这证明该 LLL 空间的复维数恰为 $N$，无需正方形胞、平方数通量或特定 holonomy。

## 5. 非平面 $L^2$ 周期态的再生及自伴折叠

### 5.1 再生恒等式的定义域

周期态模有界，故对某个 $M$，$|F(w)|\le M e^{\pi|w|^2/2}$。更一般地，若整个 $H$ 满足
\[
|H(w)|\le C e^{\pi|w|^2/2+C_1|w|},
\tag{H}
\]
则对每个 $a\in\mathbb C$，
\[
\int_{\mathbb C}e^{-\pi|w|^2+\pi a\bar w}H(w)\,d^2w=H(a).
\tag{I}
\]
一个避免形式换序的证明是：对 $0<r<1$，$H_r(w)=H(rw)$ 属于标准 Fock $L^2(e^{-\pi|w|^2}d^2w)$，因此由正交单项式的再生公式，左侧把 $H$ 换为 $H_r$ 后等于 $H(ra)$。当 $r\uparrow1$ 时，被积函数一致受
\[
C\exp[-\pi|w|^2/2+(C_1+\pi|a|)|w|]
\]
控制，这是可积函数；支配收敛给出 (I)。标准 Fock 再生常数为 $1$，因为 $\int_{\mathbb C}e^{-\pi|w|^2}d^2w=1$。

因此既可取 $H=F$，也可取 $H(w)=e^{-\pi i\bar k w}F(w)$。原稿的计算在这里有严格意义，但在折叠之前，宜将 $P$ 称为由核定义的再生算子，避免直接把非 $L^2(\mathbb R^2)$ 态当作平面正交投影的定义域元素。

### 5.2 折叠与自伴性

设
\[
K(z,w)=e^{-\pi(|z|^2+|w|^2)/2+\pi z\bar w}.
\]
对满足 (C) 的函数，按胞分解平面积分得到
\[
K_Q(z,w)=\sum_{\lambda\in\Lambda}K(z,w+\lambda)s_\lambda(w).
\tag{J}
\]
由于 $|K(z,w)|=e^{-\pi|z-w|^2/2}$，上述级数在 $z,w$ 的紧集上一致绝对收敛。它给出胞上有界积分算子。直接计算，
\[
K(z+\lambda,w+\lambda)
 =s_\lambda(z)\overline{s_\lambda(w)}K(z,w).
\tag{K}
\]
holonomy 的常数相位在右端正好相消。于是
\[
K(z,w+\lambda)s_\lambda(w)
 =s_\lambda(z-\lambda)K(z-\lambda,w)
 =\overline{K(w,z-\lambda)s_{-\lambda}(z)}.
\]
在 (J) 中将 $\lambda$ 换为 $-\lambda$，得到
$K_Q(z,w)=\overline{K_Q(w,z)}$，故胞上算子 $P_Q$ 自伴。

用 (I) 得到 $P_Qu=u$。核的全纯性、Gaussian 收敛及 (K) 又表明其像仍属同一 holonomy 的 LLL，因此它确实是胞上的正交投影。对于后面的 Fourier 计算，其实只需要自伴性与 $P_Qu=u$。频率 $k\in\Lambda^*$ 时，$e^{-2\pi ik\cdot z}u(z)$ 保持同一边界条件，故可合法插入该投影。

## 6. Gaussian form factor 与面积归一

把 $k$ 也视为复数，则
\[
e^{-2\pi ik\cdot w}=e^{-\pi i(\bar k w+k\bar w)}.
\]
对 $H(w)=e^{-\pi i\bar k w}F(w)$，在 $a=z-ik$ 使用 (I)，得到
\[
P_Q(e^{-2\pi ik\cdot w}u)(z)
 =e^{-\pi|z|^2/2}e^{-\pi i\bar k(z-ik)}F(z-ik)
 =e^{-\pi|k|^2/2}T_{Jk}u(z).
\tag{L}
\]
没有额外 holonomy 因子；它们已包含在正确折叠的 $P_Q$ 中。

写 $\rho=|u|^2$，用胞平均 Fourier 系数
\[
\rho_k=\frac1N\int_Q\rho(z)e^{-2\pi ik\cdot z}\,d^2z,
\qquad \rho_0=\frac{\|u\|_Q^2}{N}.
\]
因此 $v=u/\|u\|_Q$ 时，
\[
\frac{\rho_k}{\rho_0}
 =\langle v,e^{-2\pi ik\cdot z}v\rangle_Q
 =e^{-\pi|k|^2/2}\langle v,T_{Jk}v\rangle_Q.
\]
按胞平均归一的 Parseval 是 $N^{-1}\int_Q\rho^2=\sum_{k\in\Lambda^*}|\rho_k|^2$，故
\[
\beta_Q=\frac{N^{-1}\int_Q\rho^2}{(N^{-1}\int_Q\rho)^2}
 =\sum_{j\in\mathbb Z^2}e^{-\pi|D^{-T}j|^2}q_j.
\tag{M}
\]
原稿公式 (1) 的面积与指数全部正确。

## 7. Weyl 的 HS 基、纯态求和及有限 Fourier 正性

记 $U_j=T_{JD^{-T}j}$，按 $j\bmod N$ 选代表。由 (A) 及 $\det(JD^{-T})=1/N$，
\[
U_jU_l=e^{2\pi i(j\wedge l)/N}U_lU_j.
\tag{N}
\]
若 $j\ne0$ 于 $G$，取与它的一个非零坐标相配的标准基向量 $l$，即可使该相位不等于 $1$；共轭不改变迹，故 $\operatorname{tr}U_j=0$。这一步不要求 $N$ 为素数。

对不同类 $j,l$，$U_j^*U_l$ 是非零类 $U_{l-j}$ 的单位标量倍，故 $\operatorname{tr}(U_j^*U_l)=0$；对相同类，该值为 $N$。结合 §4 的维数，$N^2$ 个 $U_j/\sqrt N$ 正好构成 $\operatorname{End}(\mathcal H_N)$ 的 HS 正交归一基。

令 $P_v=|v\rangle\langle v|$。HS Parseval 给出
\[
\operatorname{tr}(P_v^2)=\frac1N\sum_{j\in G}
 |\operatorname{tr}(U_j^*P_v)|^2=\frac1N\sum_{j\in G}q_j=1.
\tag{O}
\]
纯态性在最后一个等号被使用。若改成混合态密度矩阵，此处为纯度 $\operatorname{tr}(P^2)$，不能照抄“双侧单位原子”。

定义 $R_j=\operatorname{Ad}(U_j)$。虽然 $U_j$ 一般只是射影表示，中心相位在共轭中消去，故 $R$ 是 $G$ 的普通酉表示，且
\[
q_j=\langle P_v,R_jP_v\rangle_{\rm HS}.
\]
对每个 $h\in G$，
\[
\Pi_h=\frac1{N^2}\sum_{j\in G}e^{-2\pi ij\cdot h/N}R_j
\]
是一个正交特征空间投影。因此
\[
\sum_{j\in G}q_j e^{-2\pi ij\cdot h/N}
 =N^2\|\Pi_hP_v\|_{\rm HS}^2\ge0.
\tag{P}
\]
这同时证明了有限 Fourier 正性，并避免偶数 $N$ 时为 Weyl 代表选取“半相位”的困难。

## 8. Fourier 梳状测度及两个原点原子

令 $\mu=\sum_{j\in\mathbb Z^2}q_j\delta_{D^{-T}j}$。它不是有限总质量的概率测度，而是正的局部有限缓增测度。周期格为
\[
L=ND^{-T}\mathbb Z^2,\qquad \operatorname{covol}L=N,\qquad
L^*=\frac DN\mathbb Z^2.
\]
将 $\mu$ 按 $j\bmod N$ 分余类，并对每个平移梳使用 Poisson 求和，得到缓增分布意义下
\[
\widehat\mu=\sum_{h\in\mathbb Z^2}a_h\delta_{Dh/N},\qquad
a_h=\frac1N\sum_{j\in G}q_j e^{-2\pi ij\cdot h/N}.
\tag{Q}
\]
这里的 $1/N$ 来自周期格的协体积，不能替换为有限群平均的 $1/N^2$。(P) 证明 $a_h\ge0$。又有
\[
\mu(\{0\})=q_0=1,\qquad
\widehat\mu(\{0\})=a_0=\frac1N\sum_{j\in G}q_j=1.
\tag{R}
\]
并且 $|a_h|\le N^{-1}\sum q_j=1$。所以两个测度均可与任意 Schwartz 函数绝对配对；此事实只需对每个固定格子成立，无须假设对退化胞形的一致格点计数界。

采用 $\widehat f(k)=\int f(x)e^{-2\pi ix\cdot k}\,dx$ 的约定，$\widehat{\widehat f}(x)=f(-x)$。所以对偶配对准确地给出
\[
\int\widehat f\,d\widehat\mu=\int f(-x)\,d\mu(x).
\]
当 $f$ 偶时即为原稿所用的 $\int f\,d\mu=\int\widehat f\,d\widehat\mu$。这里原稿没有遗漏 Fourier 反射。

## 9. 条件证书与 LP 原点分离

本报告使用且只使用以下上游假设：存在实偶 $f\in\mathcal S(\mathbb R^2)$，使
\[
f\le g=e^{-\pi|x|^2},\qquad \widehat f\ge0,
\]
以及对某个协体积一的三角格 $A$，
\[
f(a)=g(a)\quad(a\in A\setminus\{0\}),\qquad
\widehat f(a^*)=0\quad(a^*\in A^*\setminus\{0\}).
\tag{S}
\]
没有独立核查该函数的构造、来源引理或其正性证明。实际 LP 步骤只需要 $f\le g$ 在非零点成立；原稿的全空间版本更强而足够。仅有 Montgomery 的格子 theta 最优定理，或仅有一个标量的最小能量值，都不能替代 (S)。

由协体积一的 Poisson 求和，
\[
\Theta_\triangle:=\sum_{a\in A}g(a)
 =g(0)-f(0)+\widehat f(0).
\tag{T}
\]
用 (M)、(R) 逐步展开，不省略两个原点项：
\[
\begin{aligned}
\beta_Q
 &=\int g\,d\mu\\
 &=g(0)-f(0)+\int_{x\ne0}(g-f)\,d\mu+\int f\,d\mu\\
 &=g(0)-f(0)+\widehat f(0)
   +\int_{x\ne0}(g-f)\,d\mu
   +\int_{k\ne0}\widehat f\,d\widehat\mu.
\end{aligned}
\]
代入 (T) 就是原稿公式 (3)。两个余项均非负且绝对收敛，因此
\[
\beta_Q(u)\ge\Theta_\triangle
\]
对任意 $N$、$D$、相容 holonomy 和非零纯态成立。这里的 $\mu$ 是磁平移重叠的测度，整个证明没有将其识别为零点点对测度，也没有从等号推导零点几何刚性。

## 10. 三角态取等与本轮结论的边界

在 $N=1$ 时，§4 给出任意 holonomy 的非零态，$q\equiv1$，所以 (M) 直接给出 $\beta_Q=\sum_{k\in\Lambda^*}g(k)$。二维协体积一格子满足 $A^*=JA$，Gaussian 对旋转不变，故三角态的比值为 $\Theta_\triangle$。

若 $\Lambda\subset A$ 为指标 $N$ 的子格，三角态也是 $\Lambda$ 磁周期态，胞平均比值不变。它的原 holonomy 若为 $\tau_\lambda$，则由 (A)，磁平移 $T_h$ 后变为
\[
\tau'_\lambda=e^{2\pi i(\lambda\wedge h)}\tau_\lambda.
\]
给定格子基 $a,b$，线性映射 $h\mapsto(a\wedge h,b\wedge h)$ 可逆，故模整数后遍历所有两生成元相位。于是三角相容胞在任意给定 holonomy 下仍能取等。

以上修补足以闭合 §§1–3 的条件有限环面结论。它不单独证明原稿 §1 所陈述的大圆盘量词、不证明上游 (S)、不证明任意固定形状磁胞有三角等号态，也不证明近等号态或零点的刚性。建议正文优先补入 §3 的边界乘子、§4 的维数引理，以及 §5 的定义域与折叠论证；后面的 Fourier/LP 常数无需修改。

## 11. 初稿准备阶段的两项补充检查

**证书假设不构成循环，但不能称为已证明的必要条件。** (S) 仅涉及 Euclidean Gaussian、Schwartz 函数及三角格，不包含 LLL 态、Abrikosov 比值或待证下界。用显式三角态的 theta 值确定目标常数也不使用全体态的下界。因此，将 (S) 作为独立前提再推出有限环面结论是有效的条件证明。这里“独立前提”是依赖结构上的说法，不宣称逻辑独立性定理；我们也没有证明 (S) 是 Abrikosov 结论的必要条件。准确措辞是“本证明使用的充分证书假设”。

**一般光滑磁周期截面的 Cauchy–Gaussian 误差恒等式。** 若另一路证明使用
\[
\overline{\mathcal D}v(w)=\partial_{\bar w}v(w)+\frac\pi2wv(w),
\]
则对每个光滑磁周期截面 $v$，有
\[
v(z)-Pv(z)=\frac1\pi\int_{\mathbb C}
 \frac{K(z,w)}{z-w}\overline{\mathcal D}v(w)\,d^2w.
\tag{U}
\]
这里 $P$ 是由平面核作用于磁周期扩张的积分算子。(C) 直接给出 $\overline{\mathcal D}v(w+\lambda)=s_\lambda(w)\overline{\mathcal D}v(w)$，所以 $v$ 与 $\overline{\mathcal D}v$ 的模都有界，而普通导数 $\partial_{\bar w}v=\overline{\mathcal D}v-\pi wv/2$ 至多线性增长。

分布恒等式为
\[
\partial_{\bar w}\frac{K(z,w)}{z-w}
 =\frac{\pi(z-w/2)K(z,w)}{z-w}-\pi\delta_z(w).
\]
对其积分分部，再加上 $\pi wv/2$ 项，两个 $w/2$ 项相消，得到 (U)。在去掉 $z$ 附近小圆的有限圆盘上先计算即可严格化：外圆边界由 Gaussian 衰减趋于零，内圆产生 $v(z)$；$1/|z-w|$ 在二维局部可积。普通导数的线性增长与积分分部所需的 Gaussian 可积性相容。因此该恒等式可用于所有光滑磁周期截面，不需要将普通导数误当作周期有界函数；取 $\overline{\mathcal D}v=0$ 即直接得到 LLL 再生。
