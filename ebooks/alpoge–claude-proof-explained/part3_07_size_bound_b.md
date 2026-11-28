<!-- p.120 -->

令 $\mathcal{V} = f m b L_{sc}$。由 (G)：$L_{sc}\ge 1$，$b\ge 1$，$L_a\le 3L_{sc}$；$S_c\le kS_c\le w''\le N_m w''\le b$ 且 $S_c N_m\le b$；$m(t_0+1)\eta\le w''\le b$；$b\le\mathcal{V}$；并且

$$
\mathcal{U}_2 \ge m x^s B_0 = m L_{sc}\mathcal{V} \ge m\mathcal{V} \ge \mathcal{V}. \tag{III.194}
$$

有 $m$ 个 $j$ 的取值，至多 $f$ 个 $\tau$ 的取值。于是：

$$
\mathcal{E}_1 \le 1 + C_0 b \le (1+C_0)\mathcal{V}; \tag{III.195}
$$

$$
\mathcal{E}_3 \le C_0 m f\,(b\cdot 3L_{sc} + b) \le 4C_0\mathcal{V}; \tag{III.196}
$$

$$
\mathcal{E}_4 \le C_0 m f N_m^2 L_a \le 3C_0\mathcal{V} \qquad (\text{由 } C_h L \le C_0 L_a,\ \varrho \le N_m); \tag{III.197}
$$

$$
\mathcal{E}_5 \le C_0|T|aL_a + C_0 f(3b+3bL_{sc}+3bL_{sc}) \le C_0\mathcal{U}_1 + 9C_0\mathcal{V} \quad (\text{由 } b'N_m \le a,\ m j N_m L_{sc} \le b); \tag{III.198}
$$

$$
\mathcal{E}_6 \le m f\,C_0(2b+b+b)3L_{sc} = 15C_0\mathcal{V}; \tag{III.199}
$$

$$
\mathcal{E}_7 \le m f\cdot m\cdot 2b\cdot 3L_{sc} = 6m\mathcal{V}; \tag{III.200}
$$

$$
\mathcal{E}_8 \le 15C_0\mathcal{V} + m|T|C_0 kb'L_a \le 15C_0\mathcal{V} + C_0\mathcal{U}_1 \qquad (\text{由 } kN_m \le b,\ kS_c \le b,\ mkb' \le a). \tag{III.201}
$$

最后 $\mathcal{E}_2 \le c_c\mathcal{U}_2$。总和至多为 $2C_0\mathcal{U}_1 + (47C_0+1)\mathcal{V} + 6m\mathcal{V} + c_c\mathcal{U}_2 \le 2C_0\mathcal{U}_1 + (47C_0+7+c_c)\mathcal{U}_2$。

(Lean：`divisor_inequality_explicit`，经由 `divIneqRecord` 和 `RecNums.divIneq` 使用；它就是 `divisor_inequality_assemble`，即精确的重排，其后接 `error_absorption`，即对 $\mathcal{E}_1,\dots,\mathcal{E}_8$ 的估计。源中的常数为 $50C_0+10$ 与 $60c_c$。)

*定理 III.7.1(b) 的证明。*第 3 步与第 4 步。关于定理的最后一处显示：$h(a_t)=a_t\log a_t - a_t$；$2C_0\le C$；$47C_0+7+c_c\le 55c_c\le C$，因为 $1\le C_0\le c_c$；以及 $\mathcal{U}_2 = m x^s(B_0+N_c)\le m x^{2s}(B_0+N_c)$，因为 $x>1$。 □

**每一项的来源。**

| 不等式中的项 | 证明中的来源 |
|---|---|
| $m\,h(a_t)$ | (W1)：在一个指定位置上，钩子乘积消去核的所有行，只留下第一行，对 $m$ 个提升各一次 |
| $-m\,a_t\log\Omega_E$ | (S4) 与 (W2)：次数 $n_{j\tau}$ 中 $|\tau\in T|a_\tau$ 的部分，乘以平均周期，对每个提升一次 |
| $-a_t\log\mathcal{T}$ | (S2)：最后一个映射的水平因子，经由 $\ell_\tau = \lambda_{1,\tau}-d_{0,\tau}$ 以及 $\lambda_{1,\tau}=a_\tau - \frac{N_m-k}{2}$ |
| 被消去的：$k\,w_{j\tau}\log\Omega_E$ | 高度中的 $-k\,w_{j\tau}\log\Omega_E$ 来自 (S4)、(W2)；斜率中的 $+p_j w_{j\tau}\log\Omega_E$ 来自 (S6)；余项 $\mathcal{E}_7$ |
| $C|T|aL_a$ | $\mathcal{E}_5$（末端配对中的 $|T|b'N_m$ 项）与 $\mathcal{E}_8$（指定位置上次数误差的 $kb'$ 项，乘以 $|\log\Omega_E|$） |
| $Cm\,B_0x^{2s}$ | $\mathcal{E}_1$（水平的过渡），$\mathcal{E}_3$（核的常数、类数、参考均方），$\mathcal{E}_4$（特征值界中的损失），$\mathcal{E}_5$ 的其余部分，$\mathcal{E}_6$（行对钩子），$\mathcal{E}_7$（周期只消去到 $|p_j-k|\le m$），$\mathcal{E}_8$ 的其余部分；以及 $\mathcal{E}_2$ 中含 $B_0$ 的部分 |
| $Cm\,N_cx^{2s}$ | 仅 $\mathcal{E}_2$：局部误差 $E_3+E_{loc}$，由 (S8) |

在第二类各项中，$\mathcal{E}_7 \le 6m\mathcal{V}$ 是唯一一个其界带有因子 $m$ 的项；所以它是唯一一个在 $\mathcal{U}_2 \ge m L_{sc}\mathcal{V}$ 中需要完整因子 $m$ 的项。它是 $p_j\ne k$ 的代价。一般而言它的界并不是最大的：$\mathcal{E}_6$ 与 $\mathcal{E}_8$ 的界是 $15C_0\mathcal{V}$，而只有当 $m>2.5C_0$ 时才有 $6m>15C_0$。

<!-- p.121 -->

### 4. 整线周期的均值（The mean of the periods of the integral lines）

本小节证明关于周期的一个均值的一个公式（即下面的命题）。它并不证明 (S4)；缺少什么在末尾列出。*在本小节中，$\rho$ 表示域 $M$ 到 $\mathbb{C}$ 的一个嵌入，如同 §III.4 中"参考均方"一段；而 $\tau$、$\tau'$ 表示权重位置。*

令 $k_d = \mathbb{Q}(\sqrt{-d})$，嵌入到 $\mathbb{C}$ 中。它的判别式为 $-d$，因为 $d$ 无平方因子且 $d\equiv 3\bmod 4$（论文中的 $d$ 是满足 $d\equiv 7\bmod 8$ 的素数）；引理 A 用到这一点。令 $E\supset k_d$ 为构造出的域，次数为 $[E:k_d]=f$。权重位置是 $f$ 个延拓给定的 $k_d$ 嵌入的嵌入 $\tau: E\to\mathbb{C}$。所以在这里 $P$ 恰有 $f$ 个元素；第 3 小节只用到 $|P|\le f$。令 $\mathfrak{D}$ 为 $E$ 在 $k_d$ 上的微分（different），并令上横线表示 $E$ 上的复共轭。

*关于域 $E$ 的一个事实。* 存在 $E$ 的一个整理想 $\mathfrak{b}$，使得 $\mathfrak{D}=\mathfrak{b}\bar{\mathfrak{b}}$。这对论文中的域成立，即 $E=\mathbb{Q}(\zeta_N+\zeta_N^{-1},\sqrt{-q},\sqrt{-d})$，其中 $N=4n$，$n$ 是 2 的幂，$q$ 是满足 $q\equiv 3\bmod 4$ 且整除 $d+1$ 的素数。证明分两步。

*第一步：$E$ 的每个整除 $\mathfrak{D}$ 的素数都落在 2 之上或 $q$ 之上。*（这就是下面的 (P2)。）令 $F=\mathbb{Q}(\zeta_N+\zeta_N^{-1},\sqrt{-q})$。则 $E=k_dF$。由于 $q\equiv 3\bmod 4$，数 $\sqrt{-q}$ 落在 $\mathbb{Q}(\zeta_q)$ 中（二次高斯和）。于是 $F\subseteq\mathbb{Q}(\zeta_{Nq})$，并且 $F$ 在每个不整除 $2q$ 的素数处关于 $\mathbb{Q}$ 非分歧。令 $\mathfrak{Q}$ 为 $E$ 的一个不落在 2 或 $q$ 之上的素数。在一个素数处非分歧的扩张在基域扩大时仍非分歧；所以 $E=k_dF$ 在 $\mathfrak{Q}$ 处关于 $k_d$ 非分歧。非分歧的素数不整除微分。（当 $n=1$ 时域 $F$ 是 $\mathbb{Q}(\sqrt{-q})$，此时只有 $q$ 之上的素数能整除 $\mathfrak{D}$。）Lean 把这一步记作 `diffSupport`。

*第二步：2 与 $q$ 在 $k_d$ 中分裂，因为 $d\equiv 7\bmod 8$ 且 $-d\equiv 1\bmod q$。*复共轭交换 $k_d$ 中 2 之上的两个素数与 $q$ 之上的两个素数。于是 $E$ 的一个整除 $\mathfrak{D}$ 的素数 $\mathfrak{Q}$ 与它的共轭 $\bar{\mathfrak{Q}}$ 落在 $k_d$ 的不同素数之上，并且 $\mathfrak{Q}\ne\bar{\mathfrak{Q}}$。共轭把 $E$ 映到 $E$、把 $k_d$ 映到 $k_d$；所以 $\mathfrak{D}$ 与 $\bar{\mathfrak{D}}$、$\mathfrak{Q}$ 与 $\bar{\mathfrak{Q}}$ 在 $\mathfrak{D}$ 中以相同的指数出现。取每一对中的一个素幂之积作为 $\mathfrak{b}$。（Lean：`KcDiff.lean` 中的 `principal`，由 `diffSupport` 与 `kc_below_ne` 得到；它经由 `Arith.bb_ex` 用来填充记录 `Host` 的字段 `b_spec`。）

这个 $\mathfrak{b}$ 与 $\bar{\mathfrak{b}}$ 互素，正如源中的理想一样。当某个指数 $e$ 大于 1 时，还有其他整性的选择：可以从一对中取 $\mathfrak{Q}^i\bar{\mathfrak{Q}}^{e-i}$，$0\le i\le e$。下面的命题对每个满足 $\mathfrak{D}=\mathfrak{b}\bar{\mathfrak{b}}$ 的 $\mathfrak{b}$ 都成立；其证明没有用到别的。本节没有用到互素性。

2 与 $q$ 在 $k_d$ 中的分裂对于 $\mathfrak{b}$ 的存在性是充分的。它并不必要。对于虚二次域上具有复乘的域 $E$，满足 $\mathfrak{D}=\mathfrak{b}\bar{\mathfrak{b}}$ 的整理想 $\mathfrak{b}$ 存在，当且仅当 $\mathfrak{D}$ 的每个等于其共轭的素数的指数为偶数。（若 $\mathfrak{Q}=\bar{\mathfrak{Q}}$，则 $\mathfrak{Q}$ 在 $\mathfrak{b}\bar{\mathfrak{b}}$ 中的指数是它在 $\mathfrak{b}$ 中指数的两倍。反之，把这些素数的指数减半，其余素数按上面的成对方式处理。）所以该陈述对某些域不成立：对 $\mathbb{Q}(\sqrt{-7})$ 上的 $E=\mathbb{Q}(\sqrt{-7},\sqrt{-3})$，微分是 3 之上的那个素数，指数为 1，而它是自身的共轭。

固定这样一个 $\mathfrak{b}$，并令 $\mathfrak{a}_0=\mathfrak{b}^{-1}$。令 $M\subset\mathbb{C}$ 为一个数域，它包含每个 $\tau$ 下的 $\tau(E)$ 以及 §III.4 中椭圆曲线的一个定义域，其格 $\Lambda$ 由 $g_2^3-27g_3^2=1$ 规范化。对 $M$ 的一个嵌入 $\rho$，$A_\rho$ 是共轭曲线的格的面积，如同 §III.4 中那样。

令 $\mathcal{M}\subset M^f$ 为由向量 $(\tau(\alpha))_\tau$、$\alpha\in\mathfrak{a}_0$ 张成的 $\mathcal{O}_M$-模，并令

$$
\mathfrak{l}_\tau = \{z\in M:\ z\,e_\tau\in\mathcal{M}\}, \tag{III.202}
$$

其中 $e_\tau$ 是第 $\tau$ 个坐标向量。这就是位置 $\tau$ 处的整线（Lean：`ellT`）。对非零的 $z\in\mathfrak{l}_\tau$，$(\tau,\rho)$ 处的局部平方周期为 $A_\rho/(\pi|\rho(z)|^2)$，而其对数之均值为

<!-- p.122 -->

以下定义的量（带一个指标修正）：

$$
\overline{\log\Omega_\tau} = \frac{1}{[M:\mathbb{Q}]}\Big(\sum_\rho \log\frac{A_\rho}{\pi|\rho(z)|^2} + 2\log[\mathfrak{l}_\tau:\mathcal{O}_Mz]\Big). \tag{III.203}
$$

（Lean：`meanLogOm`、`logMet`。）若 $\mathfrak{l}_\tau=\mathcal{O}_Mz_\tau$ 是主理想，这就是对 $\rho$ 取 $\log(A_\rho/(\pi|\rho(z_\tau)|^2))$ 的普通均值。

**命题（平均周期，Proposition (the mean period)）。** *数 (III.203) 不依赖于 $z$、不依赖于 $\tau$、也不依赖于 $M$，并且*

$$
\overline{\log\Omega_\tau} = \frac{1}{[M:\mathbb{Q}]}\sum_\rho\log\frac{A_\rho}{\pi} - \log\frac{\operatorname{rd}_E}{\sqrt{d}}. \tag{III.204}
$$

*在 §III.4 的输入 (12)、(13) 之下，它等于 $\gamma + \log(2\pi/\operatorname{rd}_E) - c_d = \log\Omega_E$。*

证明用到关于理想的四个陈述。$N$ 是 $E$ 的理想的绝对范数。

**引理 A（塔公式，Lemma A (the tower formula)）。** $|\operatorname{disc}E| = d^f N(\mathfrak{D})$。*从而 $\frac{1}{[E:\mathbb{Q}]}\log N(\mathfrak{D}) = \log\operatorname{rd}_E - \log\sqrt{d}$。*

*证明。*引证：微分在塔中可乘，$\mathfrak{D}_{E/\mathbb{Q}} = \mathfrak{D}\cdot\mathfrak{D}_{k_d/\mathbb{Q}}\mathcal{O}_E$，而数域微分的绝对范数等于其判别式的绝对值（J. Neukirch，*Algebraic Number Theory*，1999，Ch. III，(2.2)(i) 与 (2.9)）。$\mathfrak{D}_{k_d/\mathbb{Q}}\mathcal{O}_E$ 的范数为 $N(\mathfrak{D}_{k_d/\mathbb{Q}})^{[E:k_d]} = d^f$，因为 $k_d$ 的判别式为 $-d$。对第二个断言，把对数除以 $[E:\mathbb{Q}] = 2f$。 □

**引理 B（整线，Lemma B (the integral line)）。** *对 $E$ 的非零分式理想 $\mathfrak{c}$，令 $\mathcal{M}_\mathfrak{c}$ 为由向量 $(\tau(\alpha))_\tau$、$\alpha\in\mathfrak{c}$ 张成的 $\mathcal{O}_M$-模。则直线 $\{z\in M: ze_\tau\in\mathcal{M}_\mathfrak{c}\}$ 是由 $\tau(\mathfrak{c}\mathfrak{D})$ 生成的 $\mathcal{O}_M$-模。特别地 $\mathfrak{l}_\tau = \tau(\mathfrak{a}_0\mathfrak{D})\mathcal{O}_M = \tau(\mathfrak{b})\mathcal{O}_M$。*

*证明。*令 $\mathfrak{c}^* = \{\alpha^*\in E: \operatorname{Tr}_{E/k_d}(\alpha\alpha^*)\in\mathcal{O}_{k_d}\} = \mathfrak{c}^{-1}\mathfrak{D}^{-1}$（微分的定义），并令 $\mathcal{M}^*$ 为由向量 $(\tau(\alpha^*))_{\tau'}$、$\alpha^*\in\mathfrak{c}^*$ 张成的 $\mathcal{O}_M$-模。在 $M^f$ 上使用双线性型 $\langle\mathbf{m},\mathbf{m}'\rangle = \sum_{\tau'}m_{\tau'}m'_{\tau'}$。对 $\alpha\in\mathfrak{c}$ 与 $\alpha^*\in\mathfrak{c}^*$，它们向量之配对为 $\sum_{\tau'}\tau'(\alpha\alpha^*) = \operatorname{Tr}_{E/k_d}(\alpha\alpha^*)\in\mathcal{O}_{k_d}\subseteq\mathcal{O}_M$。（每个 $\tau'$ 都限制为 $k_d$ 的给定嵌入，所以映射 $\alpha\mapsto(\tau'(\alpha))_{\tau'}$ 是 $k_d$-线性的，而关于 $\tau'$ 的求和即到 $k_d$ 的迹。）我们断言：$\mathcal{M}_\mathfrak{c}$ 恰为所有满足"对一切 $\mathbf{m}'\in\mathcal{M}^*$ 有 $\langle\mathbf{m},\mathbf{m}'\rangle\in\mathcal{O}_M$"的 $\mathbf{m}$ 之集合。只需在 $\mathcal{O}_M$ 的每个素数处局部化之后验证即可。在 $k_d$ 的一个素数 $\mathfrak{p}$ 之上，模 $\mathfrak{c}_\mathfrak{p}$ 在 $k_d$ 的局部环上是自由的，具有基 $\alpha_1,\dots,\alpha_f$，而 $\mathfrak{c}^*_\mathfrak{p}$ 具有对迹型的对偶基 $\alpha_1^*,\dots,\alpha_f^*$。$M^f$ 中相应的向量 $\mathbf{a}_i$、$\mathbf{a}^*_i$ 满足 $\langle\mathbf{a}_i,\mathbf{a}^*_{i'}\rangle = \delta_{ii'}$，所以它们是 $M^f$ 的两组基，彼此对偶，并且它们生成 $\mathcal{M}_\mathfrak{c}$ 与 $\mathcal{M}^*$ 的局部化。这就证明了断言。现在 $ze_\tau$ 与 $\alpha^*$ 的向量配对为 $z\tau(\alpha^*)$。所以 $ze_\tau\in\mathcal{M}_\mathfrak{c}$ 当且仅当对一切 $\alpha^*\in\mathfrak{c}^*$ 有 $z\tau(\alpha^*)\in\mathcal{O}_M$，亦即当且仅当 $z$ 落在理想 $\tau(\mathfrak{c}^*)\mathcal{O}_M$ 的逆中，而该逆为 $\tau(\mathfrak{c}\mathfrak{D})\mathcal{O}_M$。 □

**引理 C（指标，Lemma C (the index)）。** *对非零的 $z\in\mathfrak{l}_\tau$，$[\mathfrak{l}_\tau:\mathcal{O}_Mz] = |N_{M/\mathbb{Q}}(z)|\cdot N(\mathfrak{b})^{-[M:\mathbb{Q}]/[E:\mathbb{Q}]}$。*

*证明。*对 $\mathcal{O}_M$ 的非零理想 $\mathfrak{A}$ 与 $z\in\mathfrak{A}$，有 $[\mathfrak{A}:z\mathcal{O}_M] = |N_{M/\mathbb{Q}}(z)|/N_{M/\mathbb{Q}}(\mathfrak{A})$，这由范数的可乘性得到。由引理 B，$\mathfrak{A}=\mathfrak{l}_\tau$ 是 $\tau(E)$ 的理想 $\tau(\mathfrak{b})$ 到 $M$ 的扩张，而扩张理想的范数是范数的 $[M:\tau(E)]$ 次幂。 □

**引理 D（乘积公式，Lemma D (the product formula)）。** *对非零的 $z\in M$，$\sum_\rho\log|\rho(z)|^2 = 2\log|N_{M/\mathbb{Q}}(z)|$。*

*证明。*$N_{M/\mathbb{Q}}(z) = \prod_\rho \rho(z)$，即对所有嵌入取乘积。 □

*命题的证明。*由引理 C 与 D，含 $z$ 的项相消：

$$
2\log[\mathfrak{l}_\tau:\mathcal{O}_Mz] - \sum_\rho\log|\rho(z)|^2 = -\frac{2[M:\mathbb{Q}]}{[E:\mathbb{Q}]}\log N(\mathfrak{b}). \tag{III.205}
$$

<!-- p.123 -->

特别地，一个单位，或对 $z$ 的任何其他改变，都不改变 (III.203)。由于 $N(\mathfrak{b}) = N(\bar{\mathfrak{b}})$ 且 $\mathfrak{D}=\mathfrak{b}\bar{\mathfrak{b}}$，有 $2\log N(\mathfrak{b}) = \log N(\mathfrak{D})$。由引理 A，

$$
\overline{\log\Omega_\tau} = \frac{1}{[M:\mathbb{Q}]}\sum_\rho\log\frac{A_\rho}{\pi} - \frac{1}{[E:\mathbb{Q}]}\log N(\mathfrak{D}) = \frac{1}{[M:\mathbb{Q}]}\sum_\rho\log\frac{A_\rho}{\pi} - \log\frac{\operatorname{rd}_E}{\sqrt{d}}. \tag{III.206}
$$

第一项不依赖于 $M$。事实上，令 $M_0\subseteq M$ 为包含曲线的系数 $g_2,g_3$ 的域。数 $A_\rho$ 只依赖于 $\rho$ 在 $M_0$ 上的限制，而 $M_0$ 的每个嵌入恰好延拓为 $M$ 的 $[M:M_0]$ 个嵌入。所以对 $M$ 的嵌入取均值，就是对 $M_0$ 的嵌入取均值，而两个域 $M$ 是通过它们的合成域来比较的。这就证明第一个断言。由 §III.4 的 (12) 与 (13)，$\log A_\rho$ 的均值为 $\log\pi + \gamma + \log(2\pi/\sqrt{d}) - c_d$。相减得 $\overline{\log\Omega_\tau} = \gamma + \log(2\pi/\operatorname{rd}_E) - c_d$，而由 §I.7 中它的定义，这正是 $\log\Omega_E$。 □

所以常数 $\Omega_E$ 与椭圆的 $\Omega$ 相差一个因子 $N(\mathfrak{D})^{1/[E:\mathbb{Q}]} = \operatorname{rd}_E/\sqrt{d}$。有两件事给出这个因子。第一是引理 B：权重位置处的整线由 $\tau(\mathfrak{a}_0\mathfrak{D})$ 生成，而不是由 $\tau(\mathfrak{a}_0)$ 生成。第二是选择 $\mathfrak{a}_0 = \mathfrak{b}^{-1}$，对它有 $N(\mathfrak{a}_0\mathfrak{D})^2 = N(\mathfrak{D})$。对任意的非零分式理想 $\mathfrak{a}_0$，同样的证明给出

$$
\overline{\log\Omega_\tau} = \frac{1}{[M:\mathbb{Q}]}\sum_\rho\log\frac{A_\rho}{\pi} - \frac{2}{[E:\mathbb{Q}]}\log N(\mathfrak{a}_0\mathfrak{D}); \tag{III.207}
$$

当 $\mathfrak{a}_0 = \mathcal{O}_E$ 时，该因子将是 $(\operatorname{rd}_E/\sqrt{d})^2$。（Lean：`meanPeriodAt`，来自 `mean_log_period`、`br_meanLogOm_eq` 与 `two_log_brN`；引理 B 是 `lineR_eq`，引理 C 是 `index_lineR`，引理 D 是 `br_sum_log_norm_sq`，引理 A 是 `natAbs_discr_eq`。源由同样的两个事实证明引理 A。）

*该命题证明了什么、又没有证明什么。*它证明了：由理想 $\mathfrak{a}_0$ 与面积 $A_\rho$ 定义的数 (III.203)，在 (12)、(13) 以及关于 $E$ 的那个事实之下，等于 $\log\Omega_E$。输入 (S4) 是另一个陈述。它涉及 (S1) 中的数 $\Omega_\tau(v)$，是在 $K$ 的所有阿基米德位置 $v$ 上取平均。要从该命题推出 (S4)，还需要三个进一步的陈述。(P1) 与 (P3) 是从源中假设的，不在此处证明。(P2) 已在上文证明：

(P1) 在 §III.4 的块估计中出现的、对由 $\rho$ 共轭的核而言、在权重位置 $\tau$ 处的那个周期，是 $A_\rho/(\pi|\rho(z_\tau)|^2)$，其中 $z_\tau$ 是 $\mathfrak{l}_\tau$ 的一个生成元（Lean：`logOmAt`、`extraTie_om_eq`）。在给定的 $M$ 上生成元未必存在。举例：$M=E$，$q=3$，$d=23$，$N=4$、8 或 16（$E$ 的类数为 3、6、60）。此时引理 B 中的理想 $\tau(\mathfrak{b})\mathcal{O}_E$ 对于任何与 $\bar{\mathfrak{b}}$ 互素的 $\mathfrak{b}$ 之选择都不是主理想。这是用 Sage 10.9 计算的，类群在其 `proof=False` 模式下计算；所以该例在 GRH 下正确，而未在不用 GRH 的情况下验证。本节没有任何东西依赖这个例子。它依赖 $\mathfrak{b}$ 的选择：对 $N=8$，八个整理想 $\mathfrak{b}$ 中有两个（它们与其共轭不互素）给出主理想直线。在合适的更大域上生成元的存在性，就是 `mean_logMet_eq` 的假设 `IsBgen`；

(P2) $E$ 的每个整除 $\mathfrak{D}$ 的素数都落在 2 之上或 $q$ 之上（Lean：`diffSupport`）。这是上文关于 $E$ 的那个事实的第一步；在那里对论文中的域 $E$ 作了证明。有了它，理想 $\mathfrak{b}$ 存在；

(P3) 对 $M$ 的嵌入 $\rho$ 取的均值可以替换为对 $K$ 的位置 $v$ 取的均值：源取 $M\supseteq K$，并对 $\log\Omega_\tau(v)$ 取数 $\log(A_\rho/(\pi|\rho(z_\tau)|^2))$ 的一个加权平均（权重之和为 1），且这些权重对每个 $\rho$ 具有相同的总和（Lean：`kerSide_of_meansS`、`exists_weights`）。

<!-- p.124 -->

### 5. 其余输入：陈述与状态（The remaining inputs: statements and status）

下文的每个陈述在本节中都被假设。我们给出它在源中的形式，并说明一个证明需要什么。Lean 名字在第 6 小节中汇集。

**(S1)，链的界。** 解析内容在 §III.4 中已证：一个带周期的块的界（"若干块与周期"），一个映射的界（"各类上的求和"），以及用均方给出的高斯常数的界。与那里 $\log b_j(v)$ 的公式以及 (III.51) 中的常数 $S$ 相比较。$|\mathcal{P}|\mathfrak{g}_j$ 是变量个数 $g = 2nNN'$，其中 $N$、$N'$ 是如 §III.4 中的对的秩。$\beta_j^*(v)$ 是前因子 $\beta\,e^{2iE/\mathbb{Q}/NN'}$，而 $\mathrm{cl}_j, \mathrm{cl}'_j$ 计数类。$\Theta_1(v)$ 是每个变量的均方。在 §III.4 中，嵌入 $\rho$ 处的参考均方是 $\Theta_{0,\rho} = H_\rho^{JNN'}$，其中 $H_\rho$ 是一个椭圆 theta 函数的均方。它进入 $S^2$ 一次，带有 $\langle\log\Theta_{0,\rho}\rangle \le fNN'L_{sc}$。在 (S1) 中，同一项写成 $|\mathcal{P}|\mathfrak{g}_j\log\Theta_1(v)$，带有 $\langle\log\Theta_1\rangle \le C_\dagger L_{sc}$。所以 $\Theta_1$ 对应于 $H_\rho$，而不是 $\Theta_{0,\rho}$。所假设的是：构造中的那些映射是实例（§III.4 所列第 (vi) 项），以及 (S1) 下所列的八个数值界。其中，$\langle\log\Theta_1\rangle$ 的界是 §III.4 的"参考均方"一段的结论（以 (11)-(15) 为条件）除以变量个数；关于 $\beta_j^*$ 的界与关于类数的界，是关于构造的有限数据的陈述（系数、模、有界水平的埃尔米特格的类数）。一个证明需要以质量与水平表示的有定埃尔米特格的类数的界。为写本节，源的陈述没有被阅读，只有一个例外，即 $v_\mathrm{h}$ 的符号。在源的记录中，$v_\mathrm{h}$ 是一个实数值，对其符号没有任何条件（Lean：`HtNums` 的字段 `vv`，`kerSide` 中同样如此）；Lean 的对数对每个实数都有定义，所以该记录不需要这样的条件。在源构造该记录之处，$v_\mathrm{h} = \operatorname{rd}_E/2$（Lean：`NumDatum.v`），而 $v_\mathrm{h}\ge 0$ 是在带 $c_5$ 的那个界的证明内部由 $\operatorname{rd}_E\ge 1$ 证明的（`log_eight_leS`）。源中关于一个映射的解析界（`LiftedMapEmbeddingLogBound`）的陈述，把 $v_\mathrm{h}>0$ 列为其假设之一。所以 $v_\mathrm{h}\ge 0$ 不是该记录的假设，而是构造的一个推论。

**(S2)，末端的配对。** 不等式 $\|\Pi\|_v^2 \le e^{h_\Pi}$，其中 $h_\Pi$ 按 (S2) 的第一行被界住且 $c_\Pi = 0$，是 §III.4 的"末端的配对"一段的结论，带有它自己的输入；在那里这两项由 $\log|\vartheta| \le \psi d_1\log\Gamma$ 与 $\log\kappa \le \frac{\psi(\Psi-1)}{2}\log\Gamma$ 界住。源没有命名 $\log|\vartheta|$ 与 $\log\kappa$：它的数 $\mathfrak{m}_\tau$、$\mathfrak{m}'_\tau$ 就是这两个上界函数，其中 $\psi = N_m-1$、$\Psi = N_m$，并用 $2a$ 代替 $\Gamma$。$d_{0,\tau}$、$d_{1,\tau}$、$\ell_\tau$、$\lambda_{1,\tau}$、$b_\tau$ 与 §III.4 中的 $d_0$、$d_1$、$\ell$、$\lambda_1$、$b_\ell$ 的等同已在 Lean 中确认（`lastSide_of_logT_le`）。(S2) 的其余条件通过构造的权重来表达指数 $\ell_\tau = \lambda_{1,\tau}-d_{0,\tau}$ 与次数 $d_{0,\tau}$、$d_{1,\tau}$：在一个指定位置上，第一个权重是 $a_\tau$，相差一个平移 $(N_m-k)/2$。它们只是关于权重的陈述；这就是 §III.4 所列第 (ii) 项的"实际权重的代入"。一个证明需要把链的最后两个空间的权重表示成数据的显函数。在源中 $\epsilon_\Pi = 0$ 且 $C_\Pi = 0$。

**(S3)，特征值。** 这是 §III.4 的"一个提升的特征值"一段，带有其假设 (E1)-(E7)。源对标量的计算是以下陈述（Lean：`scalar_bound_lowC`；在最终定理所依赖的声明之中）。令

$$
\lambda = D_0\cdot\operatorname{vol}(\mathcal{F})\cdot\prod_\tau H(A_\tau^+)H(A_\tau^-)\cdot\frac{|\phi|^2}{D_{S^c}}\cdot\prod_\tau J_\tau\cdot|E_0|, \tag{III.208}
$$

其中 $D_0\ge 1$ 是表示维数之积；$\operatorname{vol}(\mathcal{F})$ 是有定群的水平的子群的基本集的体积；$|\phi|^2$ 是有限检验函数在有理格余体积为 1 的测度下的 $L^2$-范数平方；$J_\tau$ 是在 $\tau$ 处的实酉群上，某个单位向量的矩阵系数的绝对值的平方的积分，该单位向量取

<!-- p.125 -->

最大紧子群的最低型；$E_0$ 是 $E$ 的一批素理想 $\mathfrak{P}$（在一个有限集之外）上的欧拉乘积，其参数的绝对值至多为 $(N\mathfrak{P})^{(r-1)/2-(1+t_0)/2}$，如同 (E5) 中那样；而 $D_{S^c}$ 是该集之外的规范化因子。假设水平-指标恒等式（水平子群的指标乘以 $\|\phi\|^2$ 等于 $1/D_g$）、质量的下界 $(w_E^g\varrho)^{-1}$（其中 $w_E$ 是 $E$ 的单位根个数）、以及界 $-\log J_\tau \le 2+r^2\log(2\sqrt{2}\,r^2\varrho(d_\tau+2))$。则 $\lambda>0$ 并且

$$
\log\lambda \ge \sum_\tau\big(\log H(A_\tau^+)+\log H(A_\tau^-)\big) - 8f\varrho^2 L, \qquad L = \log(b\,\operatorname{rd}_E\,g_0g_1\,\varrho). \tag{III.209}
$$

这就是 §III.4 中所写的推导，只有一处不同。(III.63) 中的质量界是 $((8f^2)^g\varrho)^{-1}$；此处以及 Lean 中是 $(w_E^g\varrho)^{-1}$。后者蕴含前者，因为 $w_E \le 8f^2$。理由：以 $\operatorname{eul}(u)$ 表示整数 $u\ge 1$ 的欧拉函数。域 $E$ 包含 $\mathbb{Q}(\zeta_{w_E})$，它在 $\mathbb{Q}$ 上的次数为 $\operatorname{eul}(w_E)$。所以 $\operatorname{eul}(w_E)$ 整除 $[E:\mathbb{Q}] = 2f$，且 $\operatorname{eul}(w_E)\le 2f$。其次，对每个 $u\ge 1$ 有 $u\le 2\operatorname{eul}(u)^2$：商 $\operatorname{eul}(u)^2/u$ 是数 $p^{e-2}(p-1)^2$ 对恰好整除 $u$ 的素幂 $p^e$ 的乘积，而这样的数对 $p\ge 3$ 至少为 $\frac{1}{3}$，对 $p=2$ 至少为 $\frac{1}{2}$。于是 $w_E \le 2(2f)^2 = 8f^2$。Lean 把这个不等式作为其记录 `Host` 的域 $E$ 的一个定理，即 `host_torsionOrder_le`，它陈述 `Units.torsionOrder H.E ≤ 8f^2`。内积公式本身按以下形式使用（Lean：`term_eval_lowC` 的假设 `InnerProductFormulaC`；对 theta 提升 $\theta(\phi_i,f_i)$，到有定群，来自群 $G$ 上的形式 $f_i$ 的提升，

$$
\langle\theta(\phi_1,f_1),\theta(\phi_2,f_2)\rangle = \operatorname{vol}(\mathcal{F})\int_{G(k)}\langle\omega(g)\phi_1,\phi_2\rangle\,\overline{\langle g^{-1}f_1,f_2\rangle}\,dg, \tag{III.210}
$$

该积分写成有限个有限位置上的陪集之和与实点上的一个积分，绝对收敛。这是收敛范围内的内积公式，作为矩阵系数之积分；它不是带 $L$-函数特殊值的形式，且陈述中不出现任何 Siegel-Weil 公式。关于经典陈述，参见 S. Rallis，*L-functions and the oscillator representation*，Lecture Notes in Math. 1245 (1987) [Ral87] 与 *Injectivity properties of liftings associated to Weil representations*，Compositio Math. 52 (1984)；J.-S. Li，*Non-vanishing theorems for the cohomology of certain arithmetic quotients*，J. reine angew. Math. 428 (1992)（该公式作为矩阵系数之积分，在稳定范围内）；W. T. Gan、Y. Qiu、S. Takeda，*The regularized Siegel-Weil formula (the second term identity) and the Rallis inner product formula*，Invent. Math. 198 (2014)；S. Yamana，*L-functions and theta correspondence for classical groups*，Invent. Math. 196 (2014)。全部凭记忆；没有查阅任何一篇。(S3) 的一个证明需要：对实际检验函数的这一公式；局部积分（$E_0$ 的各因子）的非分歧计算；有定酉群的质量公式（例如 [GHY01]；其公式针对极大格，而此处所用的水平还需局部比较）；实位置处离散序列的正式次数（Harish-Chandra）；到其他嵌入的搬运（E7）；以及用赫克分量对目标的刻画（E6）。源有一个定理，从四个假设导出该内积公式（`innerProductFormula_of_hypotheses`）。其中三个是名为 `Published.CuspRapidDecay`、`WeilSiegelFormulaUnitary` 与 `SiegelEisensteinContinuation` 的陈述。第四个是参数选择的存在性（Lean：对某个 `SizeData2` 存在 `ParameterChoice`）。这三个具名陈述中的每一个在源中都有一个封闭的定理。它们的证明没有被阅读。依赖计算表明，最终定理依赖于 `innerProductFormula_of_hypotheses`；那三个具名陈述没有被纳入该计算。

**(S5)，较低水平处的斜率。** 在源中这是一个定理（`IndefSide.boundsMu`，来自 `slope_bounds`）。它的结论是 (S5) 的显示，带有 $l_{3,j}$ 之和。它的假设

<!-- p.126 -->

如下。第一个是余体积界：第 $j$ 个提升的格的规范化对数余体积，除以 $\dim Y$，至多为 $l_{3,j}$（Lean：`IndefSide` 的字段 `l3`；在源中余体积是负的规范化斜率）。其余都在有限位置处。对 $K$ 的一个有限位置 $y$，记 $\operatorname{wt}(y) = \log N(y)/[K:\mathbb{Q}]$，$\operatorname{ram}(y)$ 为其分歧指数，$\operatorname{rc}(y)$ 为其剩余特征。存在一个包含扭转位置集 $S_\mathrm{tw}$ 的有限位置集 $S_\mathrm{fin}$，以及实数 $\operatorname{gd}(y)$、$\operatorname{ix}(y,j)$、$\operatorname{err}(y,j)$、$\operatorname{jx}(y,j)$、$\operatorname{et}(y,j)\ge 0$，使得：商格的 Gram 行列式在 $y$ 处的赋值在 $S_\mathrm{fin}$ 之外为 $0$，在 $S_\mathrm{fin}$ 上至多为 $\dim Y\cdot\operatorname{gd}(y)$；在 $S_\mathrm{tw}$ 上，第 $j$ 个提升的格的两个局部指标（在 $y$ 处与在 $\bar{y}$ 处）关于 $j$ 的和，至多为 $(\sum_j(2\operatorname{ram}(y)\operatorname{ix}(y,j)+\operatorname{ram}(y)\operatorname{err}(y,j))+2\operatorname{ram}(y)/\operatorname{rc}(y)^2)\dim Y$；还有一个局部指标至多为 $\operatorname{ram}(y)\operatorname{jx}(y,j)\dim Y+\operatorname{et}(y,j)$；在 $S_\mathrm{tw}$ 之外，对每个 $j$，这三个局部指标之和（$y$ 处与 $\bar{y}$ 处的两个，以及那个进一步的指标）为零，并且 $\operatorname{ix}(y,j)$ 也为零（Lean：`IndefData.Untwisted`；它要求的是和为零，而非每个指标为零）。则 (S5) 成立，其中 $\mathfrak{F}$ 如下，并且每个 $E_\mathrm{loc}$ 至少为下面写出的和：

$$
\mathfrak{F} = \sum_j\sum_{y\in S_\mathrm{tw}}\operatorname{wt}(y)\operatorname{ram}(y)\operatorname{ix}(y,j), \tag{III.211}
$$

$$
\begin{aligned}
E_\mathrm{loc} &= \sum_{y\in S_\mathrm{fin}}\operatorname{wt}(y)\operatorname{gd}(y) + \sum_j\sum_{y\in S_\mathrm{tw}}\operatorname{wt}(y)\Big(\operatorname{ram}(y)(\operatorname{err}(y,j)+\operatorname{jx}(y,j))+\frac{\operatorname{et}(y,j)}{\dim Y}\Big) \tag{III.212}\\[2pt]
&\quad + \sum_{y\in S_\mathrm{fin}}\frac{2\operatorname{wt}(y)\operatorname{ram}(y)}{\operatorname{rc}(y)^2}. \tag{III.213}
\end{aligned}
$$

该显示给出等号情形的 $E_\mathrm{loc}$。在源中 $E_\mathrm{loc}$ 的四个和没有被计算：每一个由一个自由的实数界住（Lean：`LG`、`E1`、`E2`、`E3`），而结论含有这些上界函数之和。Lean 的 `E3` 是 $E_\mathrm{loc}$ 的最后一个和。它不是 (S6) 中的 $E_3$，后者在 Lean 中叫作 `E13`。它是 $K$ 上一个数的几何的陈述：由局部格粘合而成的格的余体积，与通过 (S3) 的标量关系（$\langle\log\varkappa\rangle$ 正是在此进入）以及通过局部指标得到的提升的格的余体积相比较。其中不出现周期。项 $\mathfrak{F}$ 是第二部分 §6.7 的项 $F_0/2$。局部指标界是分开的输入；$S_\mathrm{tw}$ 的位置处那些属于 §III.5 中处理的那一类。源中的证明没有被阅读。

**(S6)，余体积。** 在源中 $l_{3,j} = \sum_\tau p_jw_{j\tau}\log\Omega_E + C_3B_0\log\log x$ 按定义成立，带常数 $C_3$（Lean：`ClosedScale3.l3m`、`l3u`）以及 $p_j = k+2j-1-m$。所以 (S6) 成立，其中 $E_3 = m\,C_3B_0\log\log x$（`levelThree_bound_closed`）。因此内容就在 (S5) 下所引定理的第一个假设，即余体积界（`IndefSide.l3`）：第 $j$ 个提升的格的规范化对数余体积，除以 $\dim Y$，至多为 $\sum_\tau p_jw_{j\tau}\log\Omega_E$，相差 $C_3B_0\log\log x$。这就是第二部分 §6.6 的形式的计数在算术形式下的表述：该格是一个代数自守形式的空间，其权重由 $w_{j\tau}$ 支配，其度量为 Petersson 范数，而周期之所以出现，是因为整形式由代数微分规范化，具有与第 4 小节相同的整线 $\mathfrak{l}_\tau$。*此处的常数与 (S4) 中的是同一个 $\Omega_E$，这正是第 4 步中相消得以可能的原因；本节中它是被假设的，而非被证明的。* 一个证明需要在有定酉群上、对 Petersson 度量、整形式格的余体积（质量公式与维数公式，如同第二部分 (6.4)），带有第 4 小节的周期规范化。源从一个名为 `CovolumeBoundThirdPlaceSeries`（`linked_bundles_l3_of_open_alt`）的陈述导出它，其假设包括关于离散序列与 Harish-Chandra 模的陈述；除了其标题之外没有被阅读。它的一个假设是一个名为 `CovolumeBoundOfX` 的余体积界。源从代数几何与 Arakelov 几何的陈述证明后者（`topCovol3lm2_use_alt_alt`），并把它们当作假设：其中包括特征零下的奇点消解与主化、一个 Poincaré–Lelong 公式、一个算术 Hilbert–Samuel 陈述、一个以 Moriwaki 命名的丰性（bigness）陈述、环面

<!-- p.127 -->

紧化，以及一个名为 `PublishedHodgeBundleTheorems` 的列表。这两个定理只读了标题。

**(S7)，水平之间的过渡。** 两个陈述：界 $\mu_\max(\mathcal{R}_0)\le H_\max - \langle\log\varkappa\rangle$，其中 $H_\max = x^{C_H}b$，$C_H$ 为常数（Lean：`IndefExtraR.fun0`）；以及 (S7) 中显示的 $\mu(\mathcal{R}')$ 与 $\mu(\mathcal{R}_0')$ 的比较（`IndefExtraR.passage`）。在源中 $l$ 是一个有限群的阶的对数，而 $d\epsilon = 8fr/\min(g_0,g_1)$，其中 $r = k+m-1$。数 $Q_0$ 是其定义不等式左端的一个上界函数的 $\max(1,\cdot)$：即 $\sum_j l_{3,j}+2\mathfrak{F}+E_\mathrm{loc}$ 的任一上界，再加上 $H_\max+28l$。条件 $3d\epsilon Q_0\le 1$ 于是表明水平素数 $g_0,g_1$ 至少为 $24\,frQ_0$。（源证明了这种形式的不等式：对其数 `QQfR` 有 $24\,frQ\le\min(g_0,g_1)$，由 $g_0,g_1\ge (kb)^8$ 以及进一步的大小条件得出：`hg_of_sizeG`、`SizeG`。只读了陈述。）所以这一过渡花费一个有界的量，因为水平素数是大的。该比较是关于不同水平的两组形式格以及它们之间的迹映射的一个陈述；第一个界是形式格的最大斜率的一个界。证明没有被阅读；源通过对傅里叶系数的陈述（`fittedFunction_at_zero_close_alt`）来达到它们。

**(S8)，局部误差的大小，以及 (G)。** 这些是参数之间的不等式。(S8) 含有 $N_c$ 的唯一一次出现。以 $E_3 = m\,C_3B_0\log\log x$ 如上，并在局部陈述提供 $\operatorname{wt}(y)\operatorname{gd}(y)$、$\operatorname{err}$、$\operatorname{jx}$、$\operatorname{et}$ 的界的情况下，它对大的 $x$ 成立。$E_\mathrm{loc}$ 中含 $\operatorname{et}(y,j)$ 的部分，正是用到第二部分 §6.8 的伽罗瓦上同调的界之处（Lean：`divInN_of_hypV`）；这一点是在另一位读者的笔记中读到的，未在此处核对。(G) 是关于链的参数的一组大小条件，在源中对 $x\ge x_0$ 成立；其中 $|\log\Omega_E|\le L_a$ 由 $|c_d|\le 4\log x$（定理 III.1.1(d)）对大的 $x$ 推出。

**(W1)，(W2)。** 见输入列表之后的注 (1)：它们由"逐行"的结论推出，而后者以那里的输入 (o)、(a)-(e) 为条件，并由源的三个事实推出。

### 6. 此处从源假设的内容（Assumed here, from the source）

与各输入对应的 Lean 陈述。"Dependency: yes"表示：按依赖计算，该名字在最终定理所依赖的声明之中；"reached"表示：该名字不在已计算的列表中，但在证明中用到，或在某个其本身在列表中的名字的定义中用到，无论是直接地还是通过不在列表中的进一步声明。"路线"每次都会给出。

- `divClausesR_of`（dependency: yes）：组装；其第三个子句是定理 III.7.1(b)，误差为 $(50C_0+10)\mathcal{U}_1 + 60c_c\mathcal{U}_2$，其第二个子句是定理 III.7.1(a) 的每个位置上的上界函数形式。
- (S1)：`DivInputsOR` 的字段 `cb`、`Nkcb`，以及 `HtNums` 的 `l2`-`l10`、`k2`、`k3`：链的每个矩阵都是若干块（其平方范数至多有一个界，而该界的对数至多为 $\sum_j(v)$）按类求和。`chain_coupled_bound`（yes）把它变成 $\log\|K_j\|_v^2\le\sum_j(v)$。
- (S2)：`DivInputsOR` 的字段 `nP`，以及 `HtNums` 的 `t1`-`t11`、`k1`。
- (S3)：`IndefColsR` 的字段 `l1b`、`l1c`、`l6`，以及 `DivInputsOR` 的 `eig6`；`scalar_bound_lowC`（yes）。源有一个名为 `lamLow_of_classicalTheorems` 的定理：在其假设中有酉群的 Siegel–Weil 公式及其收敛性、加倍方法，以及 GL 的非分歧加倍计算（`weilSiegelFormulaUnitary`、`siegelWeilUnitaryConvergent`、`doublingMethod`、`unramifiedDoublingGL`）。就其名字而言，它给出标量的下界。它是否就是填充字段 `l6` 的东西，未经验证。

<!-- p.128 -->

- (S4)：`HtNums` 的字段 `l1`；`meanPeriod`（yes）、`mean_log_period`（yes）、`chowla_selberg_eta`（yes）。Reached：`two_log_brN` 与 `br_meanLogOm_eq`，经由 `meanPeriodAt`（它是 `meanPeriod` 的体，且不在列表中）；`index_lineR`，经由 `br_meanLogOm_eq`；`lineR_eq`，经由 `index_lineR`。理想 $\mathfrak{b}$：`principal`、`Arith.bb_ex`、`Host` 的字段 `b_spec`（dependency：未查询；该计算是针对名字 `KcDiff.principal` 询问的。它只比较一个名字的最后一个组成部分，所以这个名字无法匹配，而空答案什么也不能说明）。
- (S5)：`IndefSide.boundsMu`（yes）、`slope_bounds`（yes），带有 `DivInputsOR` 的字段 `bi`、`bLG`、`biv`、`borderedMinorImage`、`twisted_third_sum_l`，以及在 `IndefSide` 的 `l3` 与 `l3u`、`IndefExtraR` 的 `unTw` 之上。
- (S6)：`DivInputsOR` 的字段 `l3main`。
- (S7)：`IndefExtraR` 的字段 `level`、`passage`、`fun0`；`DivInputsOR` 的字段 `de0`、`deQ`、`Q1`、`Qb`、`la_le`、`constant_ge_twenty_eight`。
- (S8)：`DivInputsOR` 的字段 `errB`。
- (W1)、(W2)、(G)：`RecNums` 的字段 `height_height_sum_le`、`height_sum_eq`、`sE`、`sδ`、`p1`-`p38`、`c1`-`c5`；对注 (1)，为 `NumFacts`、`stepE_num`、`RecNums.of_num`。
- 第 1 步：`height_chain_atR`（yes）；`height_constant_bound`（直接 reached：它在 `height_chain_atR` 的证明中被使用）。第 2 步：`height_bound_at_set`（yes）。第 4 步：`divisor_inequality_explicit`（yes）、`divIneqRecord`（yes）、`error_absorption`（yes）；`divisor_inequality_assemble`（经由 `divisor_inequality` 到达，后者不在列表中，且被 `divisor_inequality_explicit` 所应用）。
- 等同 $h = \mathcal{H} - \langle\log\varkappa\rangle$、$F_0 = 2\mathfrak{F}$、$\mu_{CC} = \mu(\mathcal{R}')$ 与源的最终陈述中的诸量：`hTie_of`（yes）以及 `wordFacts_of_clauses` 的假设 `tMu`、`tF0`、`tR`。在源中，最终陈述中的函数 $h(u)$ 由 $\mathcal{H}-\langle\log\varkappa\rangle$ 的公式定义（`hExp16`）；所以它已经含有 $-\langle\log\varkappa\rangle$。

### 7. 本节证明了什么、又假设了什么（What this section proves, and what it assumes）

*已证：*定理 III.7.1：§III.4 末尾的不等式 (III.75) 由 (S1)-(S8)、(W1)、(W2)、(G) 推出，常数 $C = \max(50C_0+10, 60c_c)$；下降引理；关于实数的两个引理，带有每一个常数；每一项来源的表。第 4 小节的命题：整线周期的对数之均值 (III.203) 等于 $\log\Omega_E$，给定 §III.4 的类均值公式 (12)、(13)、微分的可乘性及其范数公式（引证）、以及理想 $\mathfrak{b}$：引理 B、C、D 已证。对论文中的域 $E$，$\mathfrak{b}$ 的存在性，连同它所依赖的 (P2)。输入列表之后的注 (1)：由"逐行"的结论与源的三个事实得到 (W1)、(W2)。

*已假设：*(S1)-(S8)、(W1)、(W2)、(G)。输入 (S4) 未被证明：它可由该命题与 (P1)-(P3) 推出，而 (P1)、(P3) 是从源中假设的。在各输入中，(S1)、(S2)、(S3)、(W1)、(W2) 对应于 §III.4 中若干条件性段落的结论，每一个都带有它自己在其中被命名的输入。对 (S1) 与 (S2)，数值形式（(S1) 的常数、(S2) 中的权重）的精确匹配属于所假设的内容之一。对 (W1)、(W2)，匹配在注 (1) 中完成，给定那里所引的三个事实。
