# III.8 一般位置下的像：迹公式估计（The images in general position: the trace-formula estimates）



<!-- p.129 -->

本节关注第二部分 §6.9–6.10 的线性代数所消耗的两条“小性”陈述，以及把它们与提升链的配对联系起来的那个恒等式。在 Lean 开发中这是三条陈述：LinkS（一族映射的 Gram 块的界；迹陈述）、LinkIRR（一个计数；秩陈述）以及 BesselId（链末端的配对是与这样一张映射的像的内积；配对陈述）。标题需要一点解释。源文献并不证明这些映射的像是几乎正交的。这些像不可能两两正交：由迹陈述，它们的维数之和超过目标的维数（第 2 小节的注 (1)）。源文献所界定的是这一点：每个 $w \neq w'$ 的块 $B_w^\dagger B_{w'}$，其大小至多为它在一股位置 (general position) 下所具有的平均大小的 $(1+\eta_0)(1+\eta_1)$ 倍，其中 $\eta_0$ 与 $\eta_1$ 是第 1 小节陈述 (S) 中的那些数，至多为 $\exp(-x^{\varepsilon/8})$。于是算子 $Q = \sum_w B_w B_w^\dagger$ 在 Hilbert–Schmidt 范数下接近其平均特征值（第 2 小节的注 (1)）。算子 $Q$ 不是投影之和。*此处证明的 (Proved here)*：引理 T1 与推论 T2。本节由三条迹、秩与配对陈述以及 T2 中的大小与子空间条件推出维数界，并带显式常数。它还证明引理 T3，一条关于有限集与权重的陈述，它是“二阶矩”在最简单情形下的机制（对扭 (twist) 求和的 $B_\chi^\dagger B_\chi$ 是一个表示的配对数，而其主项是一个质量）。*取自源文献的 (Quoted from the source)*：三条陈述本身（转写于第 1 小节），以及源文献据以推出它们的那些定理（列于第 4 小节，附 Lean 名称）。空间与映射的构造、算术输入以及 (M) 的组装都是引用的。这些在此一律不加证明。第二部分 §6.10 从本节取用的误差项在第 2 小节末尾复述。下文中的 §1、§2 等，不带部分编号时，指本节的各小节。

本节引入的字母：$\mathrm{W}$、$\mathrm{w}$（词 (word)）；$\mathcal{H}$、$\mathcal{C}_{\mathrm{w}}$、$\mathcal{M}_{\mathrm{w}}$、$\mathcal{E}_0$、$\mathcal{E}$、$\mathcal{U}_{\mathrm{w}}$（空间），连同 $\mathcal{M}_{\mathrm{w},L}$、$\mathcal{E}_L$（数域 $L$ 上的空间）；$P_{\mathrm{w}}$、$B_{\mathrm{w}}$、$K_{\mathrm{ww}'}$、$\mathrm{s}$、$\mathfrak{B}_{\mathrm{w}}$、$\beta_{\mathrm{w}}$、$\Psi$、$\Psi_{\mathrm{w}}$、$\Lambda$、$\pi_\Sigma$（映射与配对）；$d_{\mathrm{w}}$、$d_{\mathrm{w}}^{\mathrm{ram}}$、$D_*$、$D_r$（维数）；$\eta_0$、$\eta_1$、$\varepsilon_0$、$\delta_p$、$\delta_\varepsilon$、$\varkappa$、$\alpha_{\mathrm{ram}}$、$\alpha'$、$\varepsilon_z$、$\varepsilon_C$（小数）；$G$、$C_G$、$C_0$、$C_H$、$J$、$c_0(\mathrm{w})$、$\lambda_{\mathrm{w}}$（常数）；$\mathrm{Wg}$、$\mathcal{T}(\mathrm{w})$、$\xi_i$、$\psi_i$、$\theta_j$、$e_j'$、$\Delta$（在 §2、§4、§5 中）；以及仅在 §3 中出现的 $\mathcal{I}$、$\mathcal{I}'$、$\omega$、$\omega'$、$G_i$、$\mathrm{Rep}$、$A$、$\mathrm{inv}$、$\Theta_\chi$、$B_\chi$、$\mathcal{N}$、$\mathcal{N}^\circ$、$\mathrm{m}$、$\sigma$、$\ell_0$、$s_i$。字母 $Q$、$D$、$S$、$\varepsilon$、$\eta$、$\alpha$、$u$、$H$ 取第二部分 §6.9–6.10 的含义：$Q$ 是算子 $B_{\mathrm{w}}B_{\mathrm{w}}^\dagger$ 之和，$D$ 是





<!-- p.130 -->

目标的维数，$S$ 是各源空间的总维数，$\varepsilon$、$\eta$、$\alpha$ 是 §6.9 的引理的三个常数，而 $u$、$H$ 是 §6.10 的展度 (spread) 与高度界。自推论 T2 起，在水平素数 (level prime) 处损失的方向所占的份额记作 $\alpha_{\mathrm{ram}}$；它是该引理常数 $\alpha$ 的一部分，在推论 T2 中该常数为 $\alpha_{\mathrm{ram}} + \alpha'$，它不是 §6.10 的 $\alpha = u/(u+t)$。目标空间在 §6.9 中称为 $\mathcal{H}$，此处写作 $\mathcal{H}$。字母 $k$、$m$、$t_0$、$f$、$r$、$g_0$、$g_1$、$q$、$d$、$b$ 取 §III.4 与 §III.5 的含义；$k$ 是初始秩，$m$ 是提升的个数，$t_0$ 是在 §III.4 中写作 $t$、在 §III.5 中写作 $t_0$ 的那个整数参数（即秩的 Lean 记录中的字段 t），$f = 2n$ 是权重位的个数，$r = k + m - 1$，$g_0$、$g_1$ 是两个水平素数，$q$、$d$ 是辅助素数，而 $b = \exp(x^\varepsilon)$ 且 $0 < \varepsilon < 1/52$。$\|A\|_{\mathrm{HS}}^2 = \operatorname{tr}(A^\dagger A)$ 是平方 Hilbert–Schmidt 范数，$A^\dagger$ 是伴随。内积在第一变量上共轭线性、在第二变量上线性。$V^\vee$ 是复空间 $V$ 上 $\mathbb{C}$-线性形式构成的空间。字母 $\nu$ 在出现之处表示一个维数，而 $j$、$j'$、$l$、$t$ 是下标。指数函数在本节写作 $\exp$，因为 $e$ 是 §6.9 的引理中的一个常数。

*其他字母 (Other letters)。* 在不止一处使用的：$\varphi$ 与 $F$（$\mathcal{M}_{\mathrm{w}}$ 或 $\mathcal{M}_{\mathrm{w},L}$ 的元素，以及 $\mathcal{E}_0$ 或 $\mathcal{E}_L$ 的元素）；$x_0$（关于 $x$ 的阈值）以及 $c$、$c'$、$C$、$C'$（正常数），它们在各处出现时并不相同；$y$（引理 T3 证明中的一个实数，以及 §4 中的 $x^{\varepsilon/8}$）；$i$（$c_i$、$\xi_i$、$\psi_i$ 中的下标，§3 中 $\mathcal{I}$ 的一个元素，以及 §1 中 $iF$ 里的虚数单位）；$v$（(R1) 与 (R2) 中的一个有限位，以及 (R3) 中的一个正实数）；$X$（(R2) 中一族向量，以及 (R4) 中一个多项式的变量）；$g$（(R2) 中一个群元素，以及 (R4) 中一个素数）；$A$（一个秩，在 (R2) 与 (R3) 中）。仅在一处使用并在该处解释的：$\mathrm{s}$（§2 的内均值，一个实数；它不是映射 $\mathrm{s}$）；$\mathcal{X}$、$\mathcal{Z}$、$\mathcal{Y}$、$h$（引理 T1(d) 与推论 T2 的证明中）；$\Xi$、$\zeta$、$\zeta'$、$p$（注中）；$Y$、$\rho$、$\chi$（§3）；$\tau$、$K(\tau)$、$K''$、$s_0$（(R1)）；$E/E^+$、$J$、$Z$、$\Phi$、$\varrho_v$（(R2)）。§5 的数 $e_0'$ 是诸 $e_j'$ 中的第一个；它不是 (S) 的 $\varepsilon_0$。

*这些字母是局部的 (The letters are local)。* 本节没有任何字母被改动以与第三部分其他节保持一致，而其中若干在其他节另有含义。最可能造成混淆的冲突如下。$C_0$ 在此为 3；在 §III.7 中它是一个满足 $C_0 \ge 28$ 的常数。$\mathcal{H}$ 在此是目标空间；在 §III.7 中它是一个高度。$G$ 在此以及在第二部分 §6.10 中是数 $\exp(C_G m^5 f x^\varepsilon)$；在 §III.7 中它是一个群。$\mathcal{T}(\mathrm{w})$ 在此是一个水平素数，正如 $\mathcal{T}$ 在第二部分 §6.7 中那样；在 §III.6 中 $\mathcal{T}$ 是一个集合。$\varsigma_i$ 在此是子式 (minor)（§3）；在 §III.4 与 §III.7 中 $\varsigma$ 是由秩构成的一个数。$\Lambda$ 在此是一张映射；在 §III.6 中 $\Lambda_w$ 是格，而在别处 $\Lambda$ 是 von Mangoldt 函数。$\Xi$ 在此是一张随机酉映射；在 §III.6 中它是一个素数集合，在 §III.7 中它是一个算子。$\Psi$、$\Psi_{\mathrm{w}}$ 在此是酉映射，$\psi_i$ 是权重；在 §III.4 中 $\Psi = \psi + 1$，而 $\psi$ 是秩；在 §III.9 中 $\Psi$ 是一个特征。$\Delta$ 在此是权重的步长（§5）；在 §III.4 中它是权重区间的宽度。另：$\alpha$ 在此是一个常数，而在 §III.6 中是族的一个成员（本节的“词”；见 §1）；$\mathfrak{B}$ 与 $c_0$ 出现于 §III.9，$\varkappa_v$ 出现于 §III.7，$\mathcal{Y}$ 出现于 §III.5，含义各不相同。

## 1. 源文献中的三条陈述（The three statements in the source）

*数据 (The data)。* 在尺度 $x$ 上，源文献处理一个记录（Lean：D7），它在许多其他东西之外还含有以下内容。它们是该记录的字段。它们与自守形式空间的等同是在源文献中由进一步的假设作出的，那些假设未被阅读（见 §6）。

- 词的有限集 $\mathrm{W}$。每个词 $\mathrm{w}$ 有 $\{0,1\}^{k-2}$ 中的一个字母序列，且不同的词有不同的序列（letter、letter_inj）。一个词在 $f$ 个权重位中的每一处固定一个 $k$ 个变量的酉群的权重 $\xi = (\xi_0 > \cdots > \xi_{k-1})$；见 §5。

- 一个维数为 $D$ 的复内积空间 $\mathcal{H}$（HH、Da11），以及一个实数 $D_* > 0$（Dstar）。$D_*$ 的正性不是该记录的一个字段。它由其他记录的两个字段推出：Dstar_eq 与 Dstar_pos。

- 对每个词，一个维数为 $d_{\mathrm{w}}$ 的复内积空间 $\mathcal{C}_{\mathrm{w}}$（Cu、duS），一个子空间





<!-- p.131 -->

$\mathcal{M}_{\mathrm{w}} \subset \mathcal{C}_{\mathrm{w}}$，其维数为 $d_{\mathrm{w}}^{\mathrm{ram}}$（Mram、du），一张线性映射 $P_{\mathrm{w}} : \mathcal{C}_{\mathrm{w}} \to \mathcal{H}$（Pu），以及一个数 $c_0(\mathrm{w}) \ge 0$（c0，两个体积之积除以一个维数）。当 $c_0(\mathrm{w}) > 0$ 时置

$$
B_{\mathrm{w}} = c_0(\mathrm{w})^{-1/2}P_{\mathrm{w}}, \qquad K_{\mathrm{ww}'} = B_{\mathrm{w}}^\dagger B_{\mathrm{w}'} : \mathcal{C}_{\mathrm{w}'} \to \mathcal{C}_{\mathrm{w}}. \tag{III.214}
$$

当 $c_0(\mathrm{w}) = 0$ 时，源文献的定义给出 $K_{\mathrm{ww}'} = 0$。用第二部分 §6.9 的记号，映射 $B_i$ 即 $P_{\mathrm{w}}$，空间 $V_i$ 即 $\mathcal{C}_{\mathrm{w}}$，而权重为 $c_i = 1/c_0(\mathrm{w})$（字母 $c_i$ 是 §6.9 的那个；记录中的数 $c_0(\mathrm{w})$ 不是诸 $c_i$ 之一）；于是 $K_i = K_{\mathrm{ww}}$，且 $Q = \sum_{\mathrm{w}} B_{\mathrm{w}}B_{\mathrm{w}}^\dagger$。

- 一个维数为 $D_t$ 的复内积空间 $\mathcal{E}_0$（EE），以及一张保持范数的共轭线性映射 $\mathrm{s} : \mathcal{E}_0 \to \mathcal{H}$（sEE）。于是对 $c \in \mathbb{C}$ 有 $\mathrm{s}(cF) = \bar{c}\,\mathrm{s}(F)$，且 $\mathrm{s}$ 是单射。其像 $\mathcal{E} = \mathrm{s}(\mathcal{E}_0)$ 是 $\mathcal{H}$ 的一个维数为 $D_t$ 的复子空间。存在一个数 $\delta_p \le 1$ 使 $D_t = (1-\delta_p)D$（Drows、delp、D_eq）。空间 $\mathcal{E}_0$ 与 $\mathcal{E}$ 的元素在 $\mathrm{s}$ 之下相同，标量作用互为共轭。下文将它们分开看待。

- 对每个词，一个配对 $\mathfrak{B}_{\mathrm{w}} : \mathcal{M}_{\mathrm{w}} \times \mathcal{E}_0 \to \mathbb{C}$，在每个变量上对 $\mathbb{C}$ 线性（Bu、Bu_linL、Bu_linR）。在源文献中它代表第二部分 §6.2 的 $m$ 个提升之链末端的配对，即链的起点空间与终点空间之间的配对（它通过字段 perCo1 与 Pt1lCo1 与链相连，这两个字段未被阅读）。两个空间都带有数域 $L \subset \mathbb{C}$ 上的结构：有 $L$-向量空间 $\mathcal{M}_{\mathrm{w},L}$ 与 $\mathcal{E}_L$，其中含格，以及映射 $\mathcal{M}_{\mathrm{w},L} \to \mathcal{M}_{\mathrm{w}}$ 与 $\mathcal{E}_L \to \mathcal{E}_0$，它们在 $L$ 上线性（jN、jEE），并且在此之下 $\mathcal{M}_{\mathrm{w},L}$ 的一个 $L$-基是 $\mathcal{M}_{\mathrm{w}}$ 的一个 $\mathbb{C}$-基，$\mathcal{E}_L$ 的一个 $L$-基是 $\mathcal{E}_0$ 的一个 $\mathbb{C}$-基（jN_basis、jEE_basis；线性无关与张成）。第二张映射到 $\mathcal{E}_0$ 而不映到 $\mathcal{E}$：与 $\mathrm{s}$ 复合后它在 $L$ 上共轭半线性，故仅当 $L \subset \mathbb{R}$ 时才是 $L$-线性的。特别地

$$
\dim_L \mathcal{E}_L = D_t. \tag{III.215}
$$

（RRV_finrank）。存在一张 $L$-双线性的配对 $\mathfrak{B}_{\mathrm{w}}^{\mathrm{alg}} : \mathcal{M}_{\mathrm{w},L} \times \mathcal{E}_L \to L$（Bk）。第二部分 §6.8–6.10 的斜率就是这些格的斜率。

*与 §III.6 的字母的比较 (Comparison with the letters of §III.6)。* 以下内容是在 Lean 记录的类型中被核对的。字段 $L$ 就是 §III.6 的系数域 $L_0$（LL，以及嵌入 embLL）。各词就是 §III.6 的成员 $\alpha$（Word）。空间 $\mathcal{M}_{\mathrm{w},L}$ 就是承载粘合格 (glued lattice) $\Lambda_\alpha^0$ 的空间 $U_\alpha$（Nu），而 $\mathcal{E}_L$ 就是带格 $\mathcal{R}$ 的空间 $U'$（RR）：映射 jN 与 jEE 的源是 (div_Nu u).V 与 div_RR.V，在 Lean 中未作核对；$\mathfrak{B}_{\mathrm{w}}^{\mathrm{alg}}$（BK）就是 §III.6 的配对 $\langle,\rangle_\alpha$（perCo1），而 §2 的水平素数 $\mathcal{T}(\mathrm{w})$ 就是 §III.6 的素数 $\mathrm{Lv}_\alpha$；两节用同样的话描述它们。§III.7 的字母未被比较。族的指标 (index) 是词。它不是赫克特征 (Hecke character)：在源文献中，按赫克特征作的扭构成另一个指标（Tup），每个位附加一个扭（muAt）。按我们的理解，它用于粘合格（第二部分 §6.8）。空间 $\mathcal{E}_0$ 与配对 $\mathfrak{B}_{\mathrm{w}}$ 不依赖它：Tup 不出现在 EE 与 Bu 的类型中，也不出现在 LinkS_at、Frame_at 与 frame_at_of 中。

*平移 (Translates)。* 第二部分 §4.2 的每个平移对应一个记录，且每个记录有自己的一套词（Lean：QuadraticLogDerivCongr.lean 中的定义 data，其指标集族为 fun u0 => (Fin.D x (M.pt u0)).what2_word；其中 u0 是平移而 u 是词）。第二部分 §4.2 的表格中的权重依赖于平移而不依赖于词（w u0 j）。水平素数、高度与秩同时依赖于平移与词（T u0 u、h u0 u、d u0 u）。

**陈述 (S) (Statement (S))**（Lean：LinkS_at、LinkS，取 $C_0 = 3$）。置 $G = \exp(C_G m^5 f x^\varepsilon)$，其中 $C_G > 0$ 是该族的一个常数。存在 $x_0$，使得对每个 $x \ge x_0$ 以及族在尺度 $x$ 上的每个记录，





<!-- p.132 -->

都有实数 $\eta_0$、$\eta_1$ 与 $\varepsilon_0 \ge 0$ 满足

$$
\eta_0 \le \exp(-x^{\varepsilon/8}), \qquad \eta_1 \le \exp(-x^{\varepsilon/8}), \qquad \sqrt{\varepsilon_0} \le \exp(-x^{\varepsilon/8}), \tag{III.216}
$$

使得，若

$$
C_0^{-1} \le \frac{d_{\mathrm{w}} G^2}{D_*} \le C_0 \quad \text{对每个词 } \mathrm{w}, \tag{III.217}
$$

则

$$
\|K_{\mathrm{ww}'}\|_{\mathrm{HS}}^2 \le (1+\eta_0)\frac{d_{\mathrm{w}}d_{\mathrm{w}'}}{D_*} \quad (\mathrm{w} \neq \mathrm{w}'), \tag{III.218}
$$
$$
\|K_{\mathrm{ww}} - 1\|_{\mathrm{HS}}^2 \le \varepsilon_0 d_{\mathrm{w}}, \tag{III.219}
$$
$$
D \le (1+\eta_1)D_*. \tag{III.220}
$$

在源文献的证明中，这三个数取 $\eta_0 = b^{-6}$、$\varepsilon_0 = 2C_0/G + 2\exp(-kf\log k)$ 与 $\eta_1 = \exp(-crf\log r)$，其中 $c > 0$ 是常数（linkS_concl）。所以它们的大小为 $\exp(-c'x^\varepsilon)$，而 (III.216) 是对此的一个较弱、一致的记录方式。当 (III.217) 对某个记录不成立时，该证明取 $\eta_0 = \eta_1 = \varepsilon_0 = 0$，蕴含便为空（linkS_of_standing_hypotheses）。源文献对满足关于词的各水平素数的进一步条件的族证明 (S)（TuSize）。

**陈述 (I) (Statement (I))**（Lean：LinkIRR）。存在 $x_0$，使得对 $x \ge x_0$ 以及族在尺度 $x$ 上的每个记录，

$$
0 \le \delta_p \le \exp(-x^{\varepsilon_z/7}), \qquad \varepsilon_z = \varepsilon/J_z, \tag{III.221}
$$

其中 $J_z \ge 1$ 是该族的一个常数。于是 $\mathcal{E}$ 几乎就是整个 $\mathcal{H}$。

**陈述 (P) (Statement (P))**（Lean：BesselId）。对每个记录：(P1) 对 $\varphi \in \mathcal{M}_{\mathrm{w},L}$ 与 $F \in \mathcal{E}_L$，有 $\mathfrak{B}_{\mathrm{w}}(\varphi,F) = \mathfrak{B}_{\mathrm{w}}^{\mathrm{alg}}(\mathrm{s}\varphi,F)$，右端经由 $L$ 的固定嵌入在 $\mathbb{C}$ 中被读取，而左端的 $\varphi$、$F$ 取它们在 $\mathcal{M}_{\mathrm{w}}$ 与 $\mathcal{E}_0$ 中的像；(P2) 存在 $\mathcal{E}_0$ 的一张酉映射 $\Psi$，并且对每个词存在一个复数 $\lambda_{\mathrm{w}} \neq 0$ 与 $\mathcal{M}_{\mathrm{w}}$ 的一张酉映射 $\Psi_{\mathrm{w}}$，使得

$$
\mathfrak{B}_{\mathrm{w}}(\varphi,F) = \lambda_{\mathrm{w}}\,\langle \mathrm{s}\Psi F, P_{\mathrm{w}}\Psi_{\mathrm{w}}\varphi\rangle_{\mathcal{H}} \qquad (\varphi \in \mathcal{M}_{\mathrm{w}},\ F \in \mathcal{E}_0). \tag{III.222}
$$

两端对 $\varphi$ 与对 $F$ 都是线性的。对右端与 $F$：把 $F$ 换成 $iF$。则 $\Psi F$ 乘以 $i$，因为 $\Psi$ 是线性的；$\mathrm{s}\Psi F$ 乘以 $-i$，因为 $\mathrm{s}$ 是共轭线性的；而内积乘以 $i$，因为它在其第一变量上共轭线性。映射 $\mathrm{s}$ 不能省去：对 $\mathcal{H}$ 的一个复子空间 $\mathcal{E}$，在 $\mathcal{M}_{\mathrm{w}} \times \mathcal{E}$ 上线性、且等于 $\lambda_{\mathrm{w}}\langle\Psi F, P_{\mathrm{w}}\Psi_{\mathrm{w}}\varphi\rangle$（其中 $\Psi$ 在 $\mathcal{E}$ 上酉）的配对，除非为零，否则不存在：左端会乘以 $i$ 而右端乘以 $-i$。在 Lean 中，sEE 具有从 EE 到目标的共轭线性等距映射的类型，配对 besS 是 inner (sEE F) (Pu . . .)，而 BesselId 断言 Bu u phi F = a * besS u (U phi) (V F)，其中 V 是 EE 的、U 是 $\varphi$ 所在空间的线性等距等价。在源文献中 (P) 是陈述 LinkDIV_at 的一个条款。该名称指的是源文献中 $\langle \mathrm{s}F, P_{\mathrm{w}}\varphi\rangle$ 被实现为 $F$ 的一个 Bessel 周期；在 (III.222) 的形式中不出现任何积分。

## 2. 从三条陈述到第二部分的假设，§6.9（From the three statements to the hypotheses of Part II, §6.9）

第二部分 §6.9 的引理有三个假设，常数分别为 $\varepsilon$、$\eta$、$\alpha$：对角块的一个界 $\sum_i \|K_i - 1\|_{\mathrm{HS}}^2 \le \varepsilon S$；算子 $Q$ 的一个界 $\operatorname{tr}(Q^2) \le (1+\eta)(\operatorname{tr} Q)^2/D$；以及总余维数至多为 $\alpha S$ 的一些子空间。其结论是：这些像张成整个目标，至多除开一个维数不超过 $(\eta + 4\alpha + 4\sqrt{\varepsilon})D$ 的部分。这就是 §6.9 中证明所给出的形式。§6.9 的式子中以 $2\eta$ 代替 $\eta$，那更弱。本节处处使用带 $\eta$ 的形式，且





<!-- p.133 -->

源文献也是如此（FrameLA1；见下）。下一条引理由 (III.218)–(III.220) 得到前两个假设。

**引理 T1 (Lemma T1)。** 设 $\mathcal{H}$ 是一个维数 $D \ge 1$ 的复内积空间，$\mathrm{W}$ 是一个有限非空集，并且对 $\mathrm{w} \in \mathrm{W}$ 设 $B_{\mathrm{w}} : \mathcal{C}_{\mathrm{w}} \to \mathcal{H}$ 是从一个维数 $d_{\mathrm{w}} \ge 1$ 的内积空间出发的线性映射。置 $K_{\mathrm{ww}'} = B_{\mathrm{w}}^\dagger B_{\mathrm{w}'}$、$Q = \sum_{\mathrm{w}} B_{\mathrm{w}}B_{\mathrm{w}}^\dagger$ 以及 $S = \sum_{\mathrm{w}} d_{\mathrm{w}}$。

(a) $\operatorname{tr} Q = \sum_{\mathrm{w}} \operatorname{tr} K_{\mathrm{ww}}$，且 $\operatorname{tr}(Q^2) = \sum_{\mathrm{w},\mathrm{w}'}\|K_{\mathrm{ww}'}\|_{\mathrm{HS}}^2$。

(b) 设 $D_* > 0$、$\eta_0 \ge -1$、$\varepsilon_0 \ge 0$，并假定 (III.218) 与 (III.219)。则

$$
\operatorname{tr}(Q^2) \le (1+\eta_0)\frac{S^2}{D_*} + (1+\sqrt{\varepsilon_0})^2 S, \qquad \operatorname{tr} Q \ge (1-\sqrt{\varepsilon_0})S, \qquad \sum_{\mathrm{w}}\|K_{\mathrm{ww}} - 1\|_{\mathrm{HS}}^2 \le \varepsilon_0 S. \tag{III.223}
$$

(c) 另外假定 (III.220)，并设 $0 < \varkappa \le \tfrac14$ 使得

$$
D_* \le \varkappa S, \qquad \eta_0 \le \varkappa/2, \qquad \eta_1 \le \varkappa/2, \qquad \sqrt{\varepsilon_0} \le \varkappa/2. \tag{III.224}
$$

则

$$
\operatorname{tr}(Q^2) \le (1+5\varkappa)\frac{(\operatorname{tr} Q)^2}{D}, \qquad \varepsilon_0 \le \tfrac{1}{64}. \tag{III.225}
$$

(d) 在 (c) 的假设下，设 $\mathcal{U}_{\mathrm{w}} \subset \mathcal{C}_{\mathrm{w}}$ 是满足 $\sum_{\mathrm{w}}(d_{\mathrm{w}} - \dim \mathcal{U}_{\mathrm{w}}) \le \alpha S$ 的子空间，设 $\mathcal{E} \subset \mathcal{H}$ 是一个维数为 $(1-\delta_\varepsilon)D$、其中 $0 \le \delta_\varepsilon < 1$ 的复子空间，并设 $\pi_{\mathcal{E}}$ 是到 $\mathcal{E}$ 的正交投影。则

$$
\dim \mathcal{E} - \dim \sum_{\mathrm{w}} \pi_{\mathcal{E}} B_{\mathrm{w}}\mathcal{U}_{\mathrm{w}} \le \frac{5\varkappa + 4\alpha + 4\sqrt{\varepsilon_0}}{1-\delta_\varepsilon}\dim \mathcal{E}. \tag{III.226}
$$

*证明 (Proof)。* (a) 第一个恒等式是 $\operatorname{tr}(BB^\dagger) = \operatorname{tr}(B^\dagger B)$。对第二个，$K_{\mathrm{ww}'}^\dagger = K_{\mathrm{w}'\mathrm{w}}$，故

$$
\operatorname{tr}(B_{\mathrm{w}}B_{\mathrm{w}}^\dagger B_{\mathrm{w}'}B_{\mathrm{w}'}^\dagger) = \operatorname{tr}(B_{\mathrm{w}}^\dagger B_{\mathrm{w}} B_{\mathrm{w}'}^\dagger B_{\mathrm{w}'}) = \operatorname{tr}(K_{\mathrm{ww}'}^\dagger K_{\mathrm{ww}'}) = \|K_{\mathrm{ww}'}\|_{\mathrm{HS}}^2, \tag{III.227}
$$

而 $\operatorname{tr}(Q^2)$ 就是这些量对所有配对之和。

(b) 设 $K$ 是维数为 $\nu$ 的空间上的一个算子。由 Hilbert–Schmidt 内积的 Cauchy–Schwarz 不等式，$|\operatorname{tr}(K-1)| \le \sqrt{\nu}\,\|K-1\|_{\mathrm{HS}}$，故 $\operatorname{Re}\operatorname{tr} K \ge \nu - \sqrt{\nu}\,\|K-1\|_{\mathrm{HS}}$；并且 $\|K\|_{\mathrm{HS}} \le \sqrt{\nu} + \|K-1\|_{\mathrm{HS}}$。与 (III.219) 合用，这给出 $\operatorname{tr} K_{\mathrm{ww}} \ge (1-\sqrt{\varepsilon_0})d_{\mathrm{w}}$（迹为实数）以及 $\|K_{\mathrm{ww}}\|_{\mathrm{HS}}^2 \le (1+\sqrt{\varepsilon_0})^2 d_{\mathrm{w}}$。对 $\mathrm{w}$ 求和并用 (a)。对配对 $\mathrm{w} \neq \mathrm{w}'$ 用 (III.218) 以及 $\sum_{\mathrm{w}\neq\mathrm{w}'} d_{\mathrm{w}} d_{\mathrm{w}'} \le S^2$；这里用到 $1+\eta_0 \ge 0$。

(c) 由 (III.220)，$1+\eta_1 \ge D/D_* > 0$，且 $1/D \ge 1/((1+\varkappa/2)D_*)$。由 (b) 与 (III.224)，$\operatorname{tr} Q \ge (1-\varkappa/2)S \ge 0$，且由于 $S \le \varkappa S^2/D_*$，

$$
\operatorname{tr}(Q^2) \le \Big((1+\tfrac{\varkappa}{2}) + (1+\tfrac{\varkappa}{2})^2\varkappa\Big)\frac{S^2}{D_*}, \tag{III.228}
$$
$$
(1+5\varkappa)\frac{(\operatorname{tr} Q)^2}{D} \ge (1+5\varkappa)\frac{(1-\tfrac{\varkappa}{2})^2}{1+\tfrac{\varkappa}{2}}\cdot\frac{S^2}{D_*}. \tag{III.229}
$$

故只需 $(1+\tfrac{\varkappa}{2})^2 + (1+\tfrac{\varkappa}{2})^3\varkappa \le (1+5\varkappa)(1-\tfrac{\varkappa}{2})^2$。把两端展开，右端与左端之差为

$$
\varkappa\Big(2 - \tfrac{13}{2}\varkappa + \tfrac12\varkappa^2 - \tfrac18\varkappa^3\Big), \tag{III.230}
$$





<!-- p.134 -->

当 $0 < \varkappa \le \tfrac14$ 时它为正，因为此时括号至少为 $2 - \tfrac{13}{8} - \tfrac{1}{512} > 0$。最后 $\varepsilon_0 \le \varkappa^2/4 \le 1/64$。

(d) 由 (b) 与 (c)，第二部分 §6.9 的引理的假设对映射 $B_{\mathrm{w}}$ 成立，其中所有权重 $c_i$ 都等于 $1$，$e = \varepsilon_0 \le \tfrac14$，$\eta = 5\varkappa$，$\alpha$ 如所给。于是，由该引理的、其证明所给出的带 $\eta$ 的形式，$\mathcal{X} = \sum_{\mathrm{w}} B_{\mathrm{w}}\mathcal{U}_{\mathrm{w}}$ 在 $\mathcal{H}$ 中的正交补 $\mathcal{Z}$ 的维数至多为 $(5\varkappa + 4\alpha + 4\sqrt{\varepsilon_0})D$。现在 $\pi_{\mathcal{E}}(\mathcal{X}) = (\mathcal{X} + \mathcal{E}^\perp)\cap\mathcal{E}$，而这个空间在 $\mathcal{E}$ 中的余维数等于 $\mathcal{X} + \mathcal{E}^\perp$ 在 $\mathcal{H}$ 中的余维数，因为 $\mathcal{X} + \mathcal{E}^\perp = \pi_{\mathcal{E}}(\mathcal{X}) \oplus \mathcal{E}^\perp$ 且 $\mathcal{H} = \mathcal{E}\oplus\mathcal{E}^\perp$。该余维数至多为 $\mathcal{X}$ 的余维数，即 $\dim \mathcal{Z}$。最后 $D = \dim \mathcal{E}/(1-\delta_\varepsilon)$。$\square$

**注 (Remarks)。** (1) *块并不小，像也并不近乎正交 (The blocks are not small, and the images are not nearly orthogonal)。* 对每个族，由关于 $Q$ 的特征值的 Cauchy–Schwarz 不等式有 $\operatorname{tr}(Q^2) \ge (\operatorname{tr} Q)^2/D$。若所有 $B_{\mathrm{w}}$ 都是等距映射，则 $K_{\mathrm{ww}} = 1$，而这一点与 (a) 给出

$$
\sum_{\mathrm{w}\neq\mathrm{w}'}\|K_{\mathrm{ww}'}\|_{\mathrm{HS}}^2 \ge \frac{S^2}{D} - S. \tag{III.231}
$$

对同样这些配对，诸界 $d_{\mathrm{w}}d_{\mathrm{w}'}/D$ 之和为 $(S^2 - \sum_{\mathrm{w}} d_{\mathrm{w}}^2)/D$，它超过右端至多 $S$，即至多相对量 $D/S$。由 (III.220)，$1/D_* \le (1+\eta_1)/D$。于是 (III.218) 与 (III.220) 断言：每个非对角块的平方范数至多为 $d_{\mathrm{w}}d_{\mathrm{w}'}/D$ 的 $(1+\eta_0)(1+\eta_1)$ 倍。除这个因子与相对误差 $D/S$ 之外，这就是各块平均而言所能具有的最小大小。陈述 (S) 只从上方用 $D_*$ 界定 $D$；另一方向的界在 §4 的 (R3) 中，本节不使用。数 $d_{\mathrm{w}}d_{\mathrm{w}'}/D$ 也是子空间处于一般位置时的平均大小：若 $\Xi$ 是 $\mathcal{H}$ 的一张关于 Haar 测度的随机酉映射，$\zeta$、$\zeta'$ 是单位向量，则 $|\langle\zeta,\Xi\zeta'\rangle|^2$ 的均值为 $1/D$，故对秩为 $\nu$、$\nu'$ 的等距映射 $B$、$B'$，$\|B^\dagger \Xi B'\|_{\mathrm{HS}}^2$ 的均值为 $\nu\nu'/D$。正交的像意味着 $K_{\mathrm{ww}'} = 0$。两两正交的像的维数之和至多为 $D$。对单射而言当 $S > D$ 时这不可能。源文献的映射并不已知是单射，但 (III.219) 从下方界定它们的秩。算子 $K_{\mathrm{ww}} - 1$ 在 $B_{\mathrm{w}}$ 的核上等于 $-1$，故 $\|K_{\mathrm{ww}} - 1\|_{\mathrm{HS}}^2 \ge d_{\mathrm{w}} - \operatorname{rank} B_{\mathrm{w}}$，而 (III.219) 给出 $\operatorname{rank} B_{\mathrm{w}} \ge (1-\varepsilon_0)d_{\mathrm{w}}$。在下文推论 T2 的假设下，$\varepsilon_0 \le 1/64$，$S \ge x^{C_H}D_{\ast}$，$\ge 4D_*$，且 $D \le \tfrac12 D_*$。于是这些秩之和至少为 $\tfrac{63}{64}S > D$，这超过了目标的维数，故这些像不可能两两正交。Gram 块的估计控制它们的总平方重叠，并使 $Q$ 在 Hilbert–Schmidt 范数下接近其平均特征值。确切地说，对 $\mathcal{H}$ 上的 Hermite 算子 $Q$ 有 $\operatorname{tr}(Q^2) - (\operatorname{tr} Q)^2/D = \|Q - (\operatorname{tr} Q/D)\cdot 1\|_{\mathrm{HS}}^2$，故在引理 T1(c) 的假设下界 (III.225) 即

$$
\Big\|Q - \frac{\operatorname{tr} Q}{D}\cdot 1\Big\|_{\mathrm{HS}}^2 \le 5\varkappa\,\frac{(\operatorname{tr} Q)^2}{D}. \tag{III.232}
$$

算子 $Q = \sum_{\mathrm{w}} B_{\mathrm{w}}B_{\mathrm{w}}^\dagger$（其中对源文献的映射 $B_{\mathrm{w}} = c_0(\mathrm{w})^{-1/2}P_{\mathrm{w}}$）不是到各像上的投影之和：$B_{\mathrm{w}}B_{\mathrm{w}}^\dagger$ 是投影仅当 $B_{\mathrm{w}}$ 是部分等距映射。(2) *常数 5 (The constant 5)。* (III.223) 中的项 $(1+\sqrt{\varepsilon_0})^2 S$ 来自对角块。它正是 (III.225) 需要 $D_* \le \varkappa S$ 的原因：各源空间的总维数 $S$ 必须以因子 $1/\varkappa$ 超过目标的维数。对于处于一般位置的映射，这种量级的项平均而言是存在的：对由 $\mathcal{H}$ 的独立随机酉映射复合而成的等距映射 $B_{\mathrm{w}}$，$\operatorname{tr}(Q^2)$ 的均值为 $(S + (S^2 - \sum_{\mathrm{w}} d_{\mathrm{w}}^2)/D)$（由注 (1)），而 $\operatorname{tr} Q = S$；因此 $\operatorname{tr}(Q^2)D/(\operatorname{tr} Q)^2 - 1$ 的均值约为 $D/S$。这是关于均值的陈述。引理 T1(c) 是一个上界，而 (III.218)–(III.220) 并不从下方界定 $\operatorname{tr}(Q^2)D/(\operatorname{tr} Q)^2 - 1$。例如，若每个 $B_{\mathrm{w}}$ 都是 $\mathcal{H}$ 的酉映射，则 (III.218)–(III.220) 以 $D_* = D$ 与 $\eta_0 = \varepsilon_0 = \eta_1 = 0$ 成立，且 $Q = |\mathrm{W}|\cdot 1$，故此和为 $0$，而 $D_*/S = 1/|\mathrm{W}|$。（另一个例子，取 $d_{\mathrm{w}} = 1$：$\mathbb{C}^p$ 的 $p+1$ 个两两无偏基的向量所张成的 $p(p+1)$ 条直线，此处这样的一些基存在。这里 $Q = (p+1)\cdot 1$ 且





<!-- p.135 -->

$D_*/S = 1/(p+1)$。）(3) 档案中含有以这些名称命名的陈述。CorBounds 对应 (b)，TraceSquareAndDiagBounds 对应 (c)，其中 $\varepsilon_0 \le 1/64$、$c$ 取 $\tfrac{1}{64}$，而 CompressTraceSquareBound 是 (c) 而非 (d) 的一个变体：映射先被限制到总余维数至多为 $\alpha S$ 的子空间，结论是对受限映射的二阶矩界，其中 $\eta = 5\varkappa + 3\sqrt{\alpha}$（对 $\varkappa \le \tfrac{1}{20}$、$0 \le \alpha \le \tfrac14$）。受限映射对角块的界（取 $e = 2\varepsilon_0$）是另一条陈述 CompressDiagDefectBound（对 $\alpha \le \tfrac12$）的结论。上面的证明是我们给出的。这些陈述的 Lean 证明未被阅读。按依赖计算，最终定理依赖 CompressTraceSquareBound，而不依赖 CorBounds 或 TraceSquareAndDiagBounds。名称 CompressDiagDefectBound 不在被查询的名称之列。

**推论 T2 (Corollary T2)**（第二部分 §6.9 的假设，对源文献的映射，以及任意子空间）。对某一个记录，假定 (S) 连同 (III.217)、(1) 且 $\delta_p < 1$，以及 (P)。设 $C_H > 0$ 并置 $\varkappa = x^{-C_H}$。设 $\alpha_{\mathrm{ram}}$、$\alpha' \ge 0$，并对每个词设 $\mathcal{U}_{\mathrm{w}} \subset \mathcal{M}_{\mathrm{w}}$ 是一个复子空间。进一步假定

$$
|\mathrm{W}| \ge C_0 G^2 x^{C_H}, \qquad d_{\mathrm{w}} - d_{\mathrm{w}}^{\mathrm{ram}} \le \alpha_{\mathrm{ram}}d_{\mathrm{w}}\ (\mathrm{w} \in \mathrm{W}), \qquad \varkappa \le \tfrac14, \qquad \exp(-x^{\varepsilon/8}) \le \varkappa/2, \tag{III.233}
$$
$$
\sum_{\mathrm{w}} (d_{\mathrm{w}}^{\mathrm{ram}} - \dim \mathcal{U}_{\mathrm{w}}) \le \alpha'\sum_{\mathrm{w}} d_{\mathrm{w}}. \tag{III.234}
$$

对每个词，设 $\beta_{\mathrm{w}} : \mathcal{M}_{\mathrm{w}} \to \operatorname{Hom}_L(\mathcal{E}_L, L)\otimes_L \mathbb{C}$ 是映射 $\varphi \mapsto \mathfrak{B}_{\mathrm{w}}^{\mathrm{alg}}(\varphi,\cdot)$ 在 $\mathcal{M}_{\mathrm{w},L}$ 上的复化；这里按 §1 把 $\mathcal{M}_{\mathrm{w},L}\otimes_L\mathbb{C}$ 与 $\mathcal{M}_{\mathrm{w}}$ 等同起来。目标经由 §1 的映射 $\mathcal{E}_L \to \mathcal{E}_0$ 与 $\mathcal{E}_0$ 的对偶 $\mathcal{E}_0^\vee$ 等同。于是各空间 $\beta_{\mathrm{w}}(\mathcal{U}_{\mathrm{w}})$ 之和的余维数在 $\mathcal{E}_0^\vee$ 中至多为

$$
\frac{5x^{-C_H} + 4(\alpha_{\mathrm{ram}} + \alpha') + 4\sqrt{\varepsilon_0}}{1-\delta_p}D_t, \tag{III.235}
$$

而由 (III.215)，$\mathcal{E}_0^\vee$ 的维数为 $D_t$。特别地，当 $\mathcal{U}_{\mathrm{w}} = \mathcal{M}_{\mathrm{w}}$ 且 $\alpha' = 0$ 时，各 $\beta_{\mathrm{w}}$ 的像之和的余维数至多为 $(5x^{-C_H} + 4\alpha_{\mathrm{ram}} + 4\sqrt{\varepsilon_0})D_t/(1-\delta_p)$。

*证明。* 首先，对每个词都有 $c_0(\mathrm{w}) > 0$，从而 $B_{\mathrm{w}}$ 有定义。确实，由 (III.217) 的下界有 $d_{\mathrm{w}} \ge 1$，且由 (III.216) 有 $\varepsilon_0 < 1$；若 $c_0(\mathrm{w}) = 0$，则 $K_{\mathrm{ww}} = 0$，而 (III.219) 将读作 $d_{\mathrm{w}} \le \varepsilon_0 d_{\mathrm{w}}$。（这就是展开源文献中的 constant_pos_of_diagonal。）由 (III.217) 的下界，$d_{\mathrm{w}} \ge D_*/(C_0G^2)$，故 $S \ge |\mathrm{W}|D_*/(C_0G^2) \ge D_*/\varkappa$。由 (III.216) 与 (III.233) 的最后一个条件，(III.224) 成立；又 $D \ge 1$，因为 (III.219) 与 $\varepsilon_0 < 1$ 给出 $B_{\mathrm{w}} \neq 0$。（若 $\eta_0 < -1$，(III.218) 迫使 $|\mathrm{W}| = 1$，而 (III.233) 的第一个条件排除了这一点。）由 (III.233) 的第二个条件以及 (III.234)，$\sum_{\mathrm{w}}(d_{\mathrm{w}} - \dim\mathcal{U}_{\mathrm{w}}) \le (\alpha_{\mathrm{ram}} + \alpha')S$。

*在 $\mathcal{H}$ 中的估计。* 空间 $\mathcal{E} = \mathrm{s}(\mathcal{E}_0)$ 是 $\mathcal{H}$ 的复子空间，因为 $c\,\mathrm{s}(F) = \mathrm{s}(\bar{c}F)$。其维数为 $D_t = (1-\delta_p)D$，因为 $\mathrm{s}$ 是单射并把 $\mathcal{E}_0$ 的一组基映为 $\mathcal{E}$ 的一组基。设 $\pi_{\mathcal{E}}$ 是 $\mathcal{H}$ 到 $\mathcal{E}$ 的正交投影。对子空间 $\Psi_{\mathrm{w}}\mathcal{U}_{\mathrm{w}} \subset \mathcal{M}_{\mathrm{w}} \subset \mathcal{C}_{\mathrm{w}}$ 应用引理 T1(d)，它们具有诸 $\mathcal{U}_{\mathrm{w}}$ 的维数，以 $\alpha_{\mathrm{ram}} + \alpha'$ 代替 $\alpha$，并取 $\delta_\varepsilon = \delta_p$。由于 $P_{\mathrm{w}}$ 与 $B_{\mathrm{w}}$ 相差一个正因子，空间 $\mathcal{Y} = \sum_{\mathrm{w}} \pi_{\mathcal{E}}P_{\mathrm{w}}\Psi_{\mathrm{w}}\mathcal{U}_{\mathrm{w}}$ 在 $\mathcal{E}$ 中的余维数至多为 (III.235)。这一步只用到 $\mathcal{H}$ 的子空间 $\mathcal{E}$，既不涉及 $\mathrm{s}$ 也不涉及 $\mathcal{E}_0$ 的标量。

*过渡到对偶。* 设 $\Lambda : \mathcal{H} \to \mathcal{E}_0^\vee$ 把 $h$ 送到形式

$$
\Lambda(h) : F \mapsto \langle \mathrm{s}\Psi F, h\rangle_{\mathcal{H}} \qquad (F \in \mathcal{E}_0). \tag{III.236}
$$

形式 $\Lambda(h)$ 对 $F$ 是 $\mathbb{C}$-线性的，由 (III.222) 之后的计算可知；故它属于 $\mathcal{E}_0^\vee$。映射 $\Lambda$ 对 $h$ 是 $\mathbb{C}$-线性的。其核是与 $\mathrm{s}\Psi(\mathcal{E}_0) = \mathrm{s}(\mathcal{E}_0) = \mathcal{E}$ 正交的 $h$ 的集合，即 $\mathcal{E}^\perp$。故 $\Lambda = \Lambda_0 \circ \pi_{\mathcal{E}}$，$\Lambda$ 在 $\mathcal{E}$ 上的限制是单射，并且由于 $\dim\mathcal{E} = D_t = \dim\mathcal{E}_0^\vee$，它把 $\mathcal{E}$ 同构地映到 $\mathcal{E}_0^\vee$ 上。因此 $\Lambda$ 把 $\mathcal{H}$ 映到 $\mathcal{E}_0^\vee$ 上，而 $\Lambda(\mathcal{Y})$ 在 $\mathcal{E}_0^\vee$ 中的余维数等于 $\mathcal{Y}$ 在 $\mathcal{E}$ 中的余维数。由 (III.222)，





<!-- p.136 -->

从 $\mathcal{M}_{\mathrm{w}}$ 到 $\mathcal{E}_0^\vee$ 的映射 $\varphi \mapsto \mathfrak{B}_{\mathrm{w}}(\varphi,\cdot)$ 是 $\lambda_{\mathrm{w}}\Lambda P_{\mathrm{w}}\Psi_{\mathrm{w}}$，一张 $\mathbb{C}$-线性映射。$\mathcal{U}_{\mathrm{w}}$ 在其下的像是 $\Lambda\pi_{\mathcal{E}}P_{\mathrm{w}}\Psi_{\mathrm{w}}\mathcal{U}_{\mathrm{w}}$，因为 $\lambda_{\mathrm{w}} \neq 0$ 且该像是复子空间。于是这些像之和为 $\Lambda(\mathcal{Y})$。

*代数模型 (The algebraic model)。* 映射 $\mathcal{E}_L \to \mathcal{E}_0$ 在 $L$ 上线性并把一个 $L$-基映为一个 $\mathbb{C}$-基。故沿它作形式限制给出 $\mathcal{E}_0^\vee$ 与 $\operatorname{Hom}_L(\mathcal{E}_L, L)\otimes_L\mathbb{C}$ 之间的一个 $\mathbb{C}$-线性同构。在此同构下以及在 $\mathcal{M}_{\mathrm{w},L}\otimes_L\mathbb{C} = \mathcal{M}_{\mathrm{w}}$ 之下，映射 $\varphi \mapsto \mathfrak{B}_{\mathrm{w}}^{\mathrm{alg}}(\varphi,\cdot)$ 就是 $\beta_{\mathrm{w}}$：两者都是 $\mathbb{C}$-线性的，且由 (P1) 它们在 $\mathcal{M}_{\mathrm{w},L}$ 的像上一致，而该像张成 $\mathcal{M}_{\mathrm{w}}$。$\square$

*关于两种标量作用 (On the two scalar actions)。* 本证明中的每个空间都是复空间，其中每张映射都是 $\mathbb{C}$-线性的，$\mathrm{s}$ 除外。共轭线性映射 $\mathrm{s}$ 只出现在内积内部，在其共轭线性的变量上。常数是引理 T1(d) 的那些。

推论之陈述对任意子空间给出，是因为第二部分 §6.10 有此需要：在那里，秩界是在舍弃一些方向之后、对斜率滤链的每一层施加的。所出现的子空间是 $\mathcal{M}_{\mathrm{w},L}$ 的 $L$-子空间的复化。

*源文献中的附带条件 (The side conditions in the source)。* 关于 (III.233) 的第二个条件：每个词有一个水平素数 $\mathcal{T}(\mathrm{w}) \ge b^{m/2}$，且 $d_{\mathrm{w}}^{\mathrm{ram}} = d_{\mathrm{w}}(1 - 1/(\mathcal{T}(\mathrm{w}) - 1))^f$（RamRank_at）；由 Bernoulli 不等式，对 $b \ge 3$ 这给出 $\alpha_{\mathrm{ram}} = 2f/b$（ramShare_at_of）。数 $\mathcal{T}(\mathrm{w})$ 就是第二部分 §6.7 的水平 $\mathcal{T}$，那里说它依附于格数据的一种选择。在源文献中它依赖于平移与词（T u0 u）。(III.233) 的第一个条件是 ChCode_at。在源文献中词的个数固定为该大小：取 $C_0 = 3$，

$$
|\mathrm{W}| = \lfloor 3G^2x^{C_H}\rfloor, \quad \text{于是由 (III.217)},\quad x^{C_H} \le \frac{S}{D_*} \le 9x^{C_H} + 3 \tag{III.237}
$$

（该等式是 DesignS.lean 中的一个条款，其中指数就是传给 ChCode_at 的那个；两个界是我们给出的，来自 $D_*/(3G^2) \le d_{\mathrm{w}} \le 3D_*/G^2$）。由于各词有 $k-2$ 个字母，这要求 $2^{k-2} \ge |\mathrm{W}|$。源文献有 $\log|\mathrm{W}| \le (k-3)\log 2$（Win_at 的一个条款）以及大小条件 $8C_Gm^5fx^\varepsilon \le k$（SizeReAl 的一个条款），其中 $m \approx x^{1/2-\varepsilon/10}$、$n \approx x^{2+8\varepsilon}$、$k \approx x^{9/2+10\varepsilon}$，各差一个因子 $x^{\varepsilon/100}$（SizeM、SizeN、SizeK）。§1.8 中取整后的大小 $m \approx \sqrt{x}$、$n \approx x^2$、$k \approx x^{9/2}$ 不满足此条件：它们给出 $m^5fx^\varepsilon = 2x^{9/2+\varepsilon}$。按依赖计算，最终定理依赖 RamRank_at、ramShare_at_of 与 ChCode_at。名称 Win_at、SizeReAl、SizeM、SizeN 与 SizeK 不在被查询的名称之列。

**源文献如何使用该推论 (How the source uses the corollary)。** 源文献并不陈述推论 T2。它应用一条关于格的定理（TheoremF）。按各声明的名称，其证明以形式 FrameLA1 使用第二部分 §6.9 的引理，该形式对任意子空间陈述且写 $\eta$ 而非 $2\eta$（从 frame_at_of 到 frame_linear_algebra_first 的名称链被跟踪过；证明项未被阅读）。结论是第二部分 §6.10 的平均斜率不等式，对每个平移，带误差项

$$
\frac{1}{1-\delta_p}\Big(4u\log\Big(1 + \frac{H}{u}\Big) + (\eta + 4\sqrt{\varepsilon})H\Big), \qquad \eta = 5x^{-C_H} + 3\sqrt{\alpha_{\mathrm{ram}}}, \qquad \varepsilon = 2\varepsilon_0, \tag{III.238}
$$

并把 $-\log|\mathrm{W}|$ 作为下界的一个单独项，置于括号之外且不乘以 $(1-\delta_p)^{-1}$（Frame_at、frame_at_of）。这里 $u$ 与 $H$ 是第二部分 §6.10 的展度与高度界，而 $\alpha_{\mathrm{ram}}$ 是任一满足 (III.233) 第二个条件的 $\alpha_{\mathrm{ram}} \le \tfrac14$（Lean 中的 de）；该陈述还要求 $x^{-C_H} \le \tfrac14$。(III.238) 中 $\eta$ 与 $\varepsilon$ 的取值正是 frame_at_of 的证明所提供的那些。源文献随后取 $\alpha_{\mathrm{ram}} = e^{-2x^{\varepsilon/8}}$，于是 $\sqrt{\alpha_{\mathrm{ram}}} = \exp(-x^{\varepsilon/8})$，并使用来自 (III.216) 的 $\sqrt{\varepsilon_0} \le \exp(-x^{\varepsilon/8})$（matRealF_of）。对所有充分大的 $x$，$(3+4\sqrt2)\exp(-x^{\varepsilon/8})x^{C_H} \le 1$。由于 $\eta = 5x^{-C_H} + 3\sqrt{\alpha_{\mathrm{ram}}}$ 且 $\varepsilon = 2\varepsilon_0$，这给出

$$
(\eta + 4\sqrt{\varepsilon})x^{C_H} \le 6, \qquad \text{于是}\qquad (\eta + 4\sqrt{\varepsilon})H \le 6b \quad \text{当 } H = x^{C_H}b, \tag{III.239}
$$





<!-- p.137 -->

（FrameF、frameF_of）。确实 $(\eta + 4\sqrt\varepsilon)x^{C_H} = 5 + (3\sqrt{\alpha_{\mathrm{ram}}} + 4\sqrt{2\varepsilon_0})x^{C_H}$，而括号至多为 $(3+4\sqrt2)\exp(-x^{\varepsilon/8})$。较弱的界 $\exp(-x^{\varepsilon/8}) \le x^{-C_H}/2$（即 (III.233) 的最后一个条件）将不够：它给超出 5 的各项留下 $(3+4\sqrt2)/2 > 1$。在 Lean 中，frameF_of 的假设是 $(3\sqrt{\mathrm{de}} + 4\sqrt{\mathrm{eB}})x^{C_H} \le 1$，其中 $0 \le \mathrm{de} \le \tfrac14$、$0 \le \mathrm{eB} \le \tfrac14$（FrameReAlF），de 即 $\alpha_{\mathrm{ram}}$，eB 是 $\varepsilon$ 的一个上界；matRealF_of 对 $x \ge 18 + |a_0| + |a_1|$ 证明它。这里 $a_0$ 是其假设中的阈值（MatSF），$a_1$ 是一个数，使得对所有 $x \ge \max(a_1, 1)$ 有 $x^{C_H+1} \le \exp(x^{\varepsilon/8})$。对这样的 $x$，该证明推出 $\exp(-x^{\varepsilon/8})x^{C_H} \le 1/8$，并且它用较粗的常数 11 代替 $3+4\sqrt2$。故阈值不是 18；它依赖于 $\varepsilon$ 与 $C_H$。指数 $C_H$ 就是源文献界 $H \le x^{C_H}b$ 中的那一个（LinkDIV_at 的一个条款）。

*关于这些声明之使用的已知情况 (What is known about the use of these declarations)。* blockReal_at_of 在依赖表中被列为最终定理所依赖的一个声明。frame_at_of 与 matRealF_of 最初是通过从 blockReal_at_of 读取证明项而到达的，后来的依赖计算确认最终定理同时依赖二者。证明项的链条如下。blockReal_at_of 只在 matKF_of 的证明中使用。matKF_of 在四处使用。在每一处，其取值都是 frameReALF_of 的一个参数，而 frameReALF_of 的取值又是 frameF_of 的一个参数。frameReALF_of 通过 frameReALF_of' 使用 matRealF_of，而 frameF_of 使用 frame_at_of。同一计算表明，最终定理依赖 LinkIRR、TheoremF、FrameLA1、frame_linear_algebra_first、Frame_at、FrameF、matSF_of、ChCode_at 与 CodeUpF，而不依赖 MeanBoundSecondForm。陈述 FrameLA 及其证明 frame_linear_algebra_bound 在表中被列为最终定理不使用，正如第二部分 §6.9 所指出的。最终定理还依赖 matKF_of、unfolding_constant_pos_of_diagonal 与 TheoremFSharp。

**误差项与两种均值 (The error term and the two means)。** 第二部分 §6.9–6.10 陈述了这些要点；这里用源文献的名称给出。*误差。* 对每个平移，源文献的平均斜率不等式具有形式

$$
(\text{目标的平均斜率}) \ \ge\ s - \log|\mathrm{W}| - \frac{1}{1-\delta_p}\Big(4u\log\Big(1+\frac{H}{u}\Big) + (\eta + 4\sqrt\varepsilon)H\Big), \tag{III.240}
$$

其中 $\eta = 5x^{-C_H} + 3\sqrt{\alpha_{\mathrm{ram}}}$，$\varepsilon = 2\varepsilon_0$，与 (III.238) 中相同。这里 $s$ 是各源空间的斜率减去其高度、按秩加权、对各词取的均值（sFrame），目标是其对偶格（muDual）；这就是陈述 Frame_at。因子 $(1-\delta_p)^{-1}$ 只乘在误差括号上。它之所以在那里，是因为目标的格张成一个维数为 $D_t$ 而非 $D$ 的空间，而二阶矩是在 $\mathcal{H}$ 中取的；这正是用到 (I) 之处，如引理 T1(d) 中那样。项 $-\log|\mathrm{W}|$ 是单独的。其绝对值至多为 $(k-3)\log 2$（Win_at），相对于 $b$ 可忽略。档案中有一条具有相同假设而无此项的陈述（TheoremFSharp）。在 $\eta$ 中只有 $\sqrt{\alpha_{\mathrm{ram}}}$ 是指数级小的。$x$ 的幂来自词的个数 (III.237)：由引理 T1(c)，为得到 $\eta$ 的界 $5\varkappa$ 需要 $D_* \le \varkappa S$，而 $D_*/S \ge 1/(9x^{C_H}+3)$。故由引理 T1，(S) 推不出比 $x$ 的负幂更好的 $\eta$ 的界。由 (III.239)，这已足够。我们并不断言该族的数 $\operatorname{tr}(Q^2)D/(\operatorname{tr} Q)^2 - 1$ 就是这个大小：它没有被从下方界定（注 (2)）。*两种均值 (The two means)。* 第二部分 §4.2 的每个平移有自己的记录，有自己的一套词（§1）。对词的均值是一个内均值，按秩加权，位于 (III.240) 中、对一个平移而言：该数 $s$ 在文件 MeanBoundSecondForm.lean 中（第二部分源文献 [7]），

```lean
def s (u0 : U0) : ℝ := wmean (D.d u0) (fun u => D.muN u0 u - D.h u0 u).
```

该文件定义该记录及其假设，其中包含对每个平移的斜率不等式 (III.240)（Data.SlopeIneq；最终定理依赖它）。它还陈述对均值的界，





<!-- p.138 -->

该均值是对各平移取的，带一个误差 ErrX，其中含有 $\log|\mathrm{W}|$ 的均值（MeanBoundSecondForm）。最终定理不依赖那条陈述。最终定理的路径保持平移固定：文件 LevelOfCongruence.lean 中的 each_unit_bound_statement（第二部分源文献 [28]）具有结论

```lean
D.ASK u0 ≤ D.Main u0 + ErrX5at D C Xpp u0  for every u0,
```

而 $\log|\mathrm{W}|$（对该平移 u0 的词集）是 ErrX5at 的一项。最终定理依赖 each_unit_bound_statement；它的两处使用都在档案中，分别在文件 ChTop.lean（源文献 [5]）与 PChain.lean 里，又都是对一个平移。故源文献的界对每个平移成立，而 (M) 中对各平移的均值是一个外均值，事后才取。内均值在 (M) 中不可见。第二部分 §6.9–6.10 的“两个矩”正是那里的引理所需之物。源文献所假定的是 Gram 块的界 (III.218)–(III.220)；两个矩由引理 T1(b)、(c) 从它们推出。

## 3. 有限模型中的机制（The mechanism in a finite model）

陈述 (S) 在源文献中被证明的办法是：把每个块 $K_{\mathrm{ww}'}$ 展开为若干项之和，并把其平方范数计算为对这些项之配对求和（见 §4）。这类计算的最简单实例是下面这个，对应第二部分 §6.1–6.2 中两个定 (definite) 群之间的 theta 提升。它是关于有限集的陈述。

*设定 (The setting)。* 设 $\mathcal{I}$ 与 $\mathcal{I}'$ 是非空有限集，带正权重 $\omega$ 与 $\omega'$（格 $L_i$ 与 $L'_{i'}$ 的类，其中 $\omega(i) = 1/|\mathrm{Aut}\,L_i|$）。对 $i \in \mathcal{I}$ 设 $G_i$ 是阶为 $1/\omega(i)$ 的有限群。对 $i \in \mathcal{I}$、$i' \in \mathcal{I}'$ 设 $\mathrm{Rep}(i, i')$ 是 $G_i$ 在其上自由作用的有限集（即等距嵌入 $\rho : L_i \to L'_{i'}$，其中 $\sigma \in \mathrm{Aut}\,L_i$ 按 $\rho \mapsto \rho\sigma$ 作用）。设 $A$ 是一个有限阿贝尔群，$\mathrm{inv} : \mathrm{Rep}(i, i') \to A$ 是一张满足 $\mathrm{inv}(\rho\sigma) = \mathrm{inv}(\rho)$（$\sigma \in G_i$）的映射。对 $A$ 的一个特征 $\chi$，置

$$
\Theta_\chi(i, i') = \sum_{\rho \in \mathrm{Rep}(i,i')}\chi(\mathrm{inv}(\rho)), \qquad (B_\chi f)(i') = \sum_{i \in \mathcal{I}}\omega(i)\Theta_\chi(i, i')f(i). \tag{III.241}
$$

于是 $\Theta_1(i, i')$ 是 $L'_{i'}$ 对 $L_i$ 的表示的个数，而 $\Theta_\chi$ 是被一个特征扭过的表示数。映射 $B_\chi$ 从 $L^2(\mathcal{I}, \omega)$ 到 $L^2(\mathcal{I}', \omega')$，其中 $\langle f, g\rangle = \sum_i \omega(i)\bar{f}(i)g(i)$，如本节处处那样在第一变量上共轭线性。$L^2(\mathcal{I}, \omega)$ 上的一个算子 $Y$ 有一个核，也记作 $Y$，满足 $(Yf)(i') = \sum_{i_2}\omega(i_2)Y(i_1, i_2)f(i_2)$；恒等算子的核在 $i_1 = i_2$ 时为 $1/\omega(i_1)$，否则为 $0$，且 $\|Y\|_{\mathrm{HS}}^2 = \sum_{i_1,i_2}\omega(i_1)\omega(i_2)|Y(i_1, i_2)|^2$。对 $i_1, i_2 \in \mathcal{I}$ 置

$$
\mathcal{N}(i_1, i_2) = \sum_{i' \in \mathcal{I}'}\omega'(i')\,\#\big\langle(\rho_1, \rho_2) \in \mathrm{Rep}(i_1, i')\times\mathrm{Rep}(i_2, i') : \mathrm{inv}(\rho_1) = \mathrm{inv}(\rho_2)\big\rangle, \tag{III.242}
$$

并设 $\mathcal{N}^\circ(i_1, i_2)$ 为同一求和在那些*不*具有 $(\rho, \rho\sigma)$ 形式（其中 $i_1 = i_2$ 且 $\sigma \in G_{i_1}$）的配对上所受的限制。

**引理 T3 (Lemma T3)。** (a) 算子 $\sum_\chi B_\chi^\dagger B_\chi$（求和遍及 $A$ 的所有特征）在 $L^2(\mathcal{I}, \omega)$ 上的核为 $|A|\,\mathcal{N}$。

(b) 假定存在一个数 $\mathrm{m}$ 使得

$$
\sum_{i' \in \mathcal{I}'}\omega'(i')|\mathrm{Rep}(i, i')| = \mathrm{m} \qquad \text{对每个 } i \in \mathcal{I}. \tag{III.243}
$$

则 $\sum_\chi B_\chi^\dagger B_\chi = |A|(\mathrm{m}\cdot 1 + \mathcal{N}^\circ)$，其中 $\mathcal{N}^\circ$ 是以 $\mathcal{N}^\circ \ge 0$ 为核的算子，并且

$$
\Big\|\sum_\chi B_\chi^\dagger B_\chi - |A|\,\mathrm{m}\cdot 1\Big\|_{\mathrm{HS}}^2 = |A|^2\sum_{i_1,i_2 \in \mathcal{I}}\omega(i_1)\omega(i_2)\mathcal{N}^\circ(i_1, i_2)^2. \tag{III.244}
$$





<!-- p.139 -->

(c) 在 (III.243) 与 $\mathrm{m} > 0$ 之下，伴随映射族 $B_\chi^\dagger : L^2(\mathcal{I}', \omega') \to L^2(\mathcal{I}, \omega)$ 满足第二部分 §6.9 的二阶矩假设：记 $Q = \sum_\chi B_\chi^\dagger B_\chi$，

$$
\operatorname{tr}(Q^2) \le (1+\eta)\frac{(\operatorname{tr} Q)^2}{|\mathcal{I}|}, \qquad \eta = \frac{1}{\mathrm{m}^2|\mathcal{I}|}\sum_{i_1,i_2}\omega(i_1)\omega(i_2)\mathcal{N}^\circ(i_1, i_2)^2. \tag{III.245}
$$

*证明。* (a) $B_\chi$ 的伴随是 $(B_\chi^\dagger g)(i) = \sum_{i'}\omega'(i')\overline{\Theta_\chi(i, i')}g(i')$，把 $\langle B_\chi f, g\rangle = \langle f, B_\chi^\dagger g\rangle$ 写开即可看出。故 $B_\chi^\dagger B_\chi$ 的核为 $\sum_{i'}\omega'(i')\overline{\Theta_\chi(i_1, i')}\Theta_\chi(i_2, i')$。代入 (III.241) 并对 $\chi$ 求和：由 $A$ 的特征的正交性，若 $\mathrm{inv}(\rho_1) = \mathrm{inv}(\rho_2)$ 则 $\sum_\chi \overline{\chi(\mathrm{inv}(\rho_1))}\chi(\mathrm{inv}(\rho_2))$ 为 $|A|$，否则为 $0$。这给出 $|A|\mathcal{N}(i_1, i_2)$。

(b) 设 $i_1 = i_2 = i$。配 $(\rho, \rho\sigma)$（$\rho \in \mathrm{Rep}(i, i')$、$\sigma \in G_i$）对不同的 $(\rho, \sigma)$ 互不相同，因为作用是自由的；它们满足 $\mathrm{inv}(\rho) = \mathrm{inv}(\rho\sigma)$；其个数为 $|\mathrm{Rep}(i, i')|/\omega(i)$。由 (III.243)，它们对 $\mathcal{N}(i, i)$ 的贡献为 $\mathrm{m}/\omega(i)$，即 $\mathrm{m}\cdot 1$ 的核。其余部分按定义为 $\mathcal{N}^\circ$，且 $\mathcal{N}^\circ \ge 0$，因为它是一个加权计数。(III.244) 是一个有核算子的 Hilbert–Schmidt 范数公式。

(c) 对维数为 $\nu$ 的空间上的 Hermite 算子 $Q$ 与任意实数 $y$，$\operatorname{tr}(Q^2) - (\operatorname{tr} Q)^2/\nu = \|Q - (\operatorname{tr} Q/\nu)\cdot 1\|_{\mathrm{HS}}^2 \le \|Q - y\|_{\mathrm{HS}}^2$。取 $\nu = |\mathcal{I}|$、$y = |A|\mathrm{m}$ 并利用 (III.244)。另有 $\operatorname{tr} Q = |A|(\mathrm{m}|\mathcal{I}| + \operatorname{tr}\mathcal{N}^\circ) \ge |A|\mathrm{m}|\mathcal{I}|$，因为 $\operatorname{tr}\mathcal{N}^\circ = \sum_i \omega(i)\mathcal{N}^\circ(i, i) \ge 0$。相除即得。$\square$

*该引理说明了什么 (What the lemma shows)。* 对扭的求和是受一个条件 $\mathrm{inv}(\rho_1) = \mathrm{inv}(\rho_2)$ 约束的表示的配对数：这正是当两个群都是定的 (definite) 时相对迹公式所取的形式。那些被强制的配对 $(\rho, \rho\sigma)$ 给出恒等算子的一个倍数，而这个倍数就是表示的平均个数 (III.243)。其他配对是“巧合”，$\eta$ 是它们规范化后的均方。部分 (b) 用了三个假设，每一个都是必需的。第一是 $G_i$ 的作用自由：若有阶为 2 的稳定子，(b) 的恒等式就失效。第二是 $\mathrm{inv}(\rho\sigma) = \mathrm{inv}(\rho)$ 的不变性：没有它，被强制的配对不全满足该条件，(b) 的恒等式与 (III.244) 都失效。（数 $\mathcal{N}^\circ$ 是一个受限计数，保持非负；会变成负的是对角线上的核 $\mathcal{N} - \mathrm{m}/\omega$。）第三是 (III.243)，它不是形式的。对格而言它是 Siegel 定理：若 $\mathcal{I}'$ 是一个完整亏格 (genus) 且诸 $L_i$ 属于同一个亏格，则 (III.243) 的左端是亏格 $\mathcal{I}'$ 的质量乘以一族局部密度之积，而这些密度只依赖于 $L_i$ 的亏格（C. L. Siegel，*Über die analytische Theorie der quadratischen Formen*，Ann. of Math. 36 (1935)；在阿代尔形式下，A. Weil，*Sur la formule de Siegel dans la théorie des groupes classiques*，Acta Math. 113 (1965)；二者皆凭记忆引用）。

*一个例子 (An example)。* 设 $L_1$、$L_2$ 是 Gram 矩阵为 $\begin{pmatrix}2&1\\1&2\end{pmatrix}$ 与 $\begin{pmatrix}1&1\\1&6\end{pmatrix}$ 的二元格（即判别式为 $-23$ 的形式 $X_1^2 + X_1X_2 + 6X_2^2$ 与 $2X_1^2 + X_1X_2 + 3X_2^2$ 的两倍，它们构成一个亏格并在 $\mathrm{GL}_2(\mathbb{Z})$ 下代表两个类），自同构群的阶分别为 4 与 2；设 $\mathcal{I}'$ 由格 $\mathbb{Z}^5$ 组成，它在其亏格中孤立，$\omega' = 1/(2^5 5!)$。一个计数给出 $|\mathrm{Rep}(L_1, \mathbb{Z}^5)| = |\mathrm{Rep}(L_2, \mathbb{Z}^5)| = 1920$，故 (III.243) 以 $\mathrm{m} = \tfrac{1}{24}$ 成立；对 $\mathbb{Z}^6$ 两个数都是 19200。（对两个判别式为 60、处于不同亏格的形式 $\begin{pmatrix}2&0\\0&30\end{pmatrix}$ 与 $\begin{pmatrix}6&0\\0&10\end{pmatrix}$，对 $\mathbb{Z}^5$ 的这两个数为 4480 与 13440。）设 $\varsigma_0, \dots, \varsigma_9$ 是按字典序排列的向量对 $\rho$ 的十个 $2\times 2$ 子式。取 $\mathrm{inv}(\rho)$ 为这 55 个乘积 $\varsigma_i\varsigma_j$ 模一个素数 $\ell_0$；它们在 $G_i$ 下不变，且 $A = (\mathbb{Z}/\ell_0)^{55}$。对 $\ell_0 = 3$ 得 $\mathcal{N}^\circ = \begin{pmatrix}2&0\\0&3\end{pmatrix}$。则 $\operatorname{tr}(Q^2)/|\mathcal{I}|/(\operatorname{tr} Q)^2 - 1$ 的真值为 $\tfrac16$，而界 (III.245) 给出 $\eta = 5$。对 $\ell_0 = 5$ 与 $\ell_0 = 11$ 没有巧合，$\mathcal{N}^\circ = 0$，且 $\sum_\chi B_\chi^\dagger B_\chi = |A|\mathrm{m}$ 精确成立。若改用单一不变量 $\mathrm{inv}(\rho) = \varsigma_0^2 + 2\varsigma_0^2 + 3\varsigma_1\varsigma_4$ 模 5（故 $|A| = 5$），则巧合占主导：$\mathcal{N}^\circ \approx \begin{pmatrix}172&193\\193&203\end{pmatrix}$。故扭的族必须相对于表示的个数足够大，$\mathcal{N}^\circ$ 才会小。恒等式 (III.244)、(III.245) 也在随机有限模型上作了数值核对。





<!-- p.140 -->

## 4. 源文献中 (S)、(I) 与 (P) 背后的陈述（The statements behind (S), (I) and (P) in the source）

这些在此被假定。对每一条我们给出所读到的陈述、其 Lean 名称、它所属的定理类型，以及产生节省的那个参数。文献引用皆凭记忆。

**(R1) 一个块的展开及其四个部分 (The expansion of a block and its four parts)**（ClKppOff、ClKppDiag、ClOff、ClDiag；它们经 linkS_concl 给出 (S)）。每个块是一个绝对收敛的和 $K_{\mathrm{ww}'} = \sum_\tau K_{\mathrm{ww}'}^{(\tau)}$，求和遍及一个项集 $\tau$（Term、aTerm）。一个项在全实域中有一个不变量（Gterm），并且可能是恒等项，或者是一般项。记 $K_{\mathrm{ww}'}^{\mathrm{inv}}$ 为不变量为 $0$ 的、除恒等项外各项之和。四条陈述是：对 $\mathrm{w} \neq \mathrm{w}'$ 有 $K_{\mathrm{ww}'}^{\mathrm{inv}} = 0$；$\|K_{\mathrm{ww}'}^{\mathrm{inv}}\|_{\mathrm{HS}}^2 \le d_{\mathrm{w}}\exp(-kf\log k)$；

$$
\|K_{\mathrm{ww}'} - K_{\mathrm{ww}'}^{\mathrm{inv}}\|_{\mathrm{HS}}^2 \le (1+b^{-6})\frac{d_{\mathrm{w}}d_{\mathrm{w}'}}{D_*}\ (\mathrm{w}\neq\mathrm{w}'), \qquad \|K_{\mathrm{ww}} - K_{\mathrm{ww}}^{\mathrm{inv}} - 1\|_{\mathrm{HS}}^2 \le G\frac{d_{\mathrm{w}}^2}{D_*}. \tag{III.246}
$$

由 (III.217) 中的上界，$G d_{\mathrm{w}}^2/D_* \le (C_0/G)d_{\mathrm{w}}$：这就是 (III.219)，它显示了 $\varepsilon_0$ 从何而来。*对角界之所以小，是因为每个 $\mathcal{C}_{\mathrm{w}}$ 都是 $\mathcal{H}$ 的一小部分*，相对维数约为 $G^{-2}$，而 (III.246) 第二个界中的常数只是 $G$。这是 Petersson 公式那类展开，这里针对的是一个 $2(m/2-1)+k+1$ 个变量的酉群沿着一个 $k$ 个变量的酉群的 Bessel 周期；这个数是 $k+m-1$，即 §III.4 的 $r$（W. T. Gan、B. Gross 与 D. Prasad 的工作，Astérisque 346 (2012)）；它是 Jacquet 意义下的相对迹公式。在源文献中，和的一部分的平方范数被表示为对这些项之配对的内积之和（pairSum；与 (III.242) 比较），而配对按一个秩 $s_0 \ge 1$ 以及是否“标量”来划分。$s_0 = 1$ 且标量且一般的配对给出主项。所读到的陈述是对于配对的类的界：RowNGP（非一般项：至多 $2^{-(k-m-3)}\exp(Cm^5f\log b)d_{\mathrm{w}}d_{\mathrm{w}'}/D_*$）与 RowMainEqP（对角块的主配对：至多 $\exp(Cm^5f\log b)d_{\mathrm{w}}^2/D_*$）。二者都在源文献中由 (R2) 推出。$\eta_0 = b^{-6}$ 中的节省来自 $k$ 以及各水平素数：非一般的配对与较高秩的配对带有因子 $2^{-k}$ 与 $\exp(-ckf\log k)$，其中 $k \ge C'm^5fx^\varepsilon$；而在 $g_0$、$g_1$ 之上的各位处的因子 $\prod_\ell(1 + 3/|\mathbb{F}_\ell|)$，当 $g_0, g_1 \ge (kb)^8$ 时为 $1 + O(b^{-\tau})$（NumPrice）。(III.246) 第一个界的证明中这些是如何组合的，未被阅读。

**(R2) 收敛范围内的 Siegel–Weil 公式 (The Siegel–Weil formula in the convergent range)**（SiegelWeilUnitaryConvergent；定理 siegelWeilUnitaryConvergent 在最终定理所依赖的声明之列）。设 $E/E^+$ 是一个 CM 扩张，$J$ 是 $E$ 上一个大小为 $M$ 的非退化 Hermite 矩阵，$\nu$ 是一个满足 $2\nu < M$ 的整数。$J$ 的酉群的阿代尔点按其有理点之商具有有限体积；并且对每个大小为 $\nu$ 的非退化 Hermite 矩阵 $Z$ 与每个可分解的 Schwartz 函数 $\Phi = \Phi_\infty\otimes\bigotimes_v\Phi_v$，$\sum_X\Phi(gX)$ 在此商上的均值（求和遍及 Gram 矩阵为 $Z$ 的 $\nu$ 元有向量组 $X$）等于 $\varrho_\infty(Z)\prod_v\varrho_v(Z)$，其中 $\varrho_v$ 是测度 $\Phi_v\,dX$ 在 Gram 映射下的像在 $Z$ 处的密度。（关于 theta 和的描述是我们对各名称的解读；其定义未被阅读。）这是 Weil 形式的 Siegel 定理，针对酉群，处于绝对收敛的范围内；关于超出该范围的酉群，见 A. Ichino，*A regularized Siegel–Weil formula for unitary groups*，Math. Z. 247 (2004)，以及 S. Yamana，*On the Siegel–Weil formula: the case of singular forms*，Compos. Math. 147 (2011)。它扮演 (III.243) 的角色：它用局部密度计算表示的平均个数，从而计算主配对。它本身不含任何节省。

**(R3) $\mathcal{H}$ 的计数 (The count of $\mathcal{H}$)**（CountAllPointsClass；它给出 (III.220)）。$|D - D_*| \le \exp(-crf\log r)D_*$，其中 $D$ 是一个离散序列表示的（在固定水平上、在 $r$ 个变量的酉群的自守谱中的）重数，而 $D_*$ 是其





<!-- p.141 -->

形式次数、商之体积以及定义该水平的幂等元在 $1$ 处的取值（当 Harish-Chandra 参数的所有间隙至少为 $Cr^{19}f^3\log(brdE)$ 时，且在关于 $f$ 与 $b$ 的大小两个条件下）三者的乘积。（关于 $D$ 与 $D_*$ 的描述是我们对定义 Dcount 与 Dstar 的解读。）这是一个带速率的极限重数陈述（承 D. L. de George 与 N. R. Wallach，Ann. of Math. 107 (1978)，以及 L. Clozel，Invent. Math. 83 (1986) 的传统）；$D_*$ 是迹公式的恒等项。节省来自权重的间隙。$D_*$ 中的体积是一个质量。源文献的质量公式是 siegel_mass_ratio：秩 $M$ 与 $M-1$ 中质量之商为 $((M-1)!/(v/\pi)^M)f(2v)^{-f/2}$ 乘以一个进一步的因子（这里 $v$ 是一个正实数，不是一个位，$\pi$ 是那个数），这就是第二部分 §6.6 中 (6.4) 之前所列的递推（H. Braun，Abh. Math. Sem. Hamburg 14 (1941)；W. T. Gan、J. Hanke 与 J.-K. Yu，Duke Math. J. 107 (2001)）。这里我们把源文献的 vInv、fDeg、lValEta 读作 $v$、$f$ 与那个因子；它们的定义，以及该公式被施加于 $D_*$ 之处，未被阅读。

**(R4) (I) 背后的计数 (The count behind (I))**（closed_linkIRR_of_join_count、delp_of_allRows）。空间 $\mathcal{H}$ 有一组基，其 $D$ 个元素中的每一个在 $g_0$ 之上与 $g_1$ 之上的每个位处都带一个标号 (label)：一个在 $\mathbb{F}_{g_\ell}$ 上次数为 $r$、常数项非零的首一多项式（$\ell = 0, 1$）。在一个 $g_\ell$ 之上的各位处的一族标号是*好的 (good)*，如果这些多项式是平方自由的、它们的根满足两个不重合条件、对每个 $1 \le j \le r/2$ 某个位处有一个不含 $j$ 次因子的标号、并且某个位处有一个标号带一个次数为素数 $j'$、满足 $r/2 < j' \le r-3$ 的不可约因子（IsGood）。$D_t$ 是在两个素数处标号族都是好的基元素的个数。delp_of_allRows 的证明包含这一步

$$
\delta_p \le \frac{1+\varepsilon_C}{1-\varepsilon_C}\big(\mathrm{Wg}(g_0) + \mathrm{Wg}(g_1)\big), \qquad \varepsilon_C = \exp(-crf\log r), \tag{III.247}
$$

$$
\mathrm{Wg}(g) = \frac{3f}{g} + \frac{23f\log g}{\sqrt{g}} + 2fm\Big(\frac{1}{4\min(q,d)} + \frac{1+\log r}{g-1}\Big) + \frac{r}{2}\Big(\frac{7}{8}\Big)^f + \exp\Big(-\frac{f}{5\log r}\Big), \tag{III.248}
$$

其中 $q$、$d$ 是 §III.1 的辅助素数。陈述 delp_of_allRows 以“(III.247) 的右端至多为源文献中的一个数（E7）”为假设，并以其为结论 $0 \le \delta_p \le \exp(-x^{\varepsilon_z/7})$；(III.247) 本身并不是源文献中的一条陈述。该证明的两个输入：计数 (R3)，施加于 $\mathcal{H}$ 中带指定标号的那部分，其期望维数为 $D_*$ 乘以各位处局部权重之积；以及“一个平方自由标号的局部权重为 $g^{-r}(1+O(r/g))$，而非平方自由的标号总权重至多 $3/g$”（admLq、lawAt），于是各位处的标号在这些误差范围内，其分布如同次数为 $r$、常数项非零的一致随机首一多项式。后者立足于 J. A. Green 对 $\mathrm{GL}_r(\mathbb{F}_g)$ 的不可约特征所给出的参数化，*The characters of the finite general linear groups*，Trans. Amer. Math. Soc. 80 (1955)，源文献把它作为假设 Green 取用（$\mathrm{GL}_j(\mathbb{F}_g)$ 的尖点 (cuspidal) 特征对应次数为 $j$、常数项非零的首一不可约多项式，其次数为 $|\prod_{i=1}^{j-1}(g^i - 1)|$；对 $j = 1$ 这些就是 $g-1$ 个多项式 $X - a$（$a \neq 0$），而多项式 $X$ 被排除；Lean：IsPrimeLab）。$\mathrm{Wg}(g)$ 的各项于是成为关于“次数为 $r$、常数项非零的一致随机首一多项式的分解”的陈述，取在 $f$ 个独立位处。界 (III.221) 由 (III.247) 以及大小 $g_0, g_1 \ge \exp(8x^\varepsilon)$、$f \ge x^2$、$f, m, r \le x^C$ 与 $\min(q,d) \ge \exp(x^{\varepsilon_z/6})$（SizesAt）推出。限制该界的项是 $fm/(2\min(q,d))$；其他项小得多。好的标号族是那些源文献能证明所附的剩余伽罗瓦表示不可约的族；这一用途未被阅读。按依赖计算，最终定理依赖 delp_of_allRows 与 Green。

**(R5) Bessel 模型的唯一性，以及衰减 (Uniqueness of Bessel models, and decay)**（besselMapUniqGap、wuDecayOfGap、adm13_of_kernel_join）。对一个 $r$ 个变量的实酉群的离散序列表示，





<!-- p.142 -->

当其 Harish-Chandra 参数的所有间隙至少为 $120r^3$ 时，对一个给定类型的 $k$ 个变量的酉群的一个表示与一个一般特征，光滑向量上的任意两张 Bessel 映射成比例。（源文献对 $k+2j+1$ 个变量、任意 $j \ge 0$ 陈述此事；这里 $j = m/2 - 1$，给出 $r$ 个变量。）与 D. Jiang、B. Sun 与 C.-B. Zhu 的定理 A 比较，*Uniqueness of Bessel models: the archimedean case*，Geom. Funct. Anal. 20 (2010)：它给出阿基米德位处 Bessel 模型的重数至多为一。源文献的陈述另外还有关于间隙的假设。定理 A 并不给出此处所用的定量衰减。衰减是源文献的一条进一步陈述：由唯一性，它推出附着于一个词的某个函数的一个可积性陈述（WuDecay；该名称指的就是这个函数），条件为 $r \ge 1801$ 且 §5 的相邻权重 $\theta_j$ 相差至少 $16r^{19}$（GapHyp）；按我们的解读，这服务于 (R1) 中展开的收敛性。陈述 (P2) 由 adm13_of_kernel_join 证明，所用假设未被阅读。

**指数的来源 (Where the exponents come from)。**

| 数 | 源文献中的取值 | 大参数 |
|---|---|---|
| $\eta_0$ | $b^{-6}$ | $k$，以及 $g_0, g_1 \ge (kb)^8$ |
| $\varepsilon_0$ | $2C_0/G + 2\exp(-kf\log k)$ | $G = \exp(C_Gm^5fx^\varepsilon)$；比值 $D_*/d_{\mathrm{w}} \approx G^2$ |
| $\eta_1$ | $\exp(-crf\log r)$ | 秩 $r \ge k$ 与次数 $f$ |
| $\alpha_{\mathrm{ram}}$ | $2f/b$ | 水平素数 $\mathcal{T}(\mathrm{w}) \ge b^{m/2}$ |
| $\delta_p$ | $fm/(2\min(q,d))$：上界中的首项 | 辅助素数 $q, d \ge \exp(x^{\varepsilon_z/6})$ |
| $\eta$ 的界 | $5x^{-C_H} + 3\sqrt{\alpha_{\mathrm{ram}}}$ | 词的个数，$|\mathrm{W}| = \lfloor 3G^2x^{C_H}\rfloor$ |

(III.216) 中的指数 $x^{\varepsilon/8}$ 并不是这些数中任何一个的真实大小。它在源文献中被选得使一个界 $\exp(-y)$（其中 $y = x^{\varepsilon/8}$、$x^\varepsilon = y^8$）同时覆盖 $\eta_0$、$\eta_1$ 与 $\sqrt{\varepsilon_0}$（eF_nonneg_and_le_exp_neg）。(III.221) 中的指数 $\varepsilon_z/7$ 略低于辅助素数的 $\varepsilon_z/6$。最后一行是源文献中所证明的、第二部分 §6.9 的常数 $\eta$ 的界（frame_at_of）；关于它对 $\eta$ 说了什么、没说什么，见 §2 末尾关于误差项的段落。

## 5. 权重的交织（The interlacing of the weights）

在每个权重位处，源文献固定一些有理数

$$
\xi_0 > \psi_0 > \xi_1 > \psi_1 > \cdots > \psi_{k-2} > \xi_{k-1} > -\theta_0, \qquad \theta_0 < e_0' < \theta_1 < e_1' < \cdots < \theta_{m-1} < e_{m-1}', \tag{III.249}
$$

其中 $\xi_i \in \mathbb{Z} + \tfrac12$，而 $\psi_i$、$\theta_j$、$e_j' \in \mathbb{Z}$（HCParam；该条件名为 Interlace；我们把那里称作 u、v、b、e 的数写作 $\xi_i$、$\psi_i$、$\theta_j$、$e_j'$；$e_0'$ 不是 (S) 的 $\varepsilon_0$）。第一条链是如下条件：参数为 $\psi$ 的 $k-1$ 个变量的酉群的表示出现在参数为 $\xi$ 的 $k$ 个变量者的限制中——经典的 branching 规则，这里针对由正根之和之半平移过的参数。在本节中它只用在一处，即族的定义：*各词就是与一个固定 $\psi$ 交织的那些权重 $\xi$*。确切地说，相邻的 $\psi_i$ 相差一个固定的 $4\Delta$，$\xi_0$ 与 $\xi_{k-1}$ 对所有词都相同，且对 $0 \le l \le k-3$

$$
\xi_{l+1} = \psi_l - \tfrac12 - \Delta\cdot(\text{词的第 } l \text{ 个字母}), \tag{III.250}
$$

并且对字母的两个取值，这个数都介于 $\psi_{l+1}$ 与 $\psi_l$ 之间，因为 (III.249) 是每个词的数据的一部分（cloud_gap、u_letter、hcw_v、hcw_first、hcw_last）。于是两个词在





<!-- p.143 -->

其字母不同之处其权重 $\xi$ 也不同。$\mathrm{w} \neq \mathrm{w}'$ 时的界 (III.246) 是否用到这一点（经由各项的阿基米德因子），是我们的解读；其证明未被阅读。(III.249) 的第二条链，间隙至少为 $(t_0+3)/2$（gap_be、gap_eb），涉及沿提升链的权重，属于整除性与大小估计（§III.4、§III.5）。

## 6. 此处从源文献假定的内容（Assumed here, from the source）

(i) 陈述 (S)：LinkS，取 $C_0 = 3$，由 link_alt_alt_bis 从 theoremS_transport_link_zero 证明，适用于带 TuSize 的族。其输入，作为 link_alt_alt_bis 的假设：衰减 wuDecayOfGap；一条有限性陈述 RowsFinDim；诸界 TypeP、RowNGP、RowMainEqP、LoopRows；非对角界 TheoremSSelected；计数 CountAllPointsClass；以及一些相容性条件。只读了这些陈述，并对 RowNGP、RowMainEqP 按名称读了其由 (R2) 的推出。

(ii) 陈述 (I)：LinkIRR，由 closed_linkIRR_of_join_count 从 Green 与一个计数假设（CountAllIRows）证明。

(iii) 陈述 (P)：BesselId，即 BuRational 与 adm13 的合取；后者由 adm13_of_kernel_join 给出。

(iv) 推论 T2 的附带条件：条件 (III.217)（ChProviso_at）与词的个数（ChCode_at），它们是关于族的条件；$d_{\mathrm{w}}^{\mathrm{ram}}$ 的公式（RamRank_at）与 $\mathcal{T}(\mathrm{w}) \ge b^{m/2}$（TuGe）。$c_0(\mathrm{w}) > 0$ 未被假定：它由 (S) 推出，见推论 T2 的证明。

(v) §1 的数据与自守形式空间、与 Poincaré 级数、以及与提升链之配对的等同；以及从推论 T2 到平均斜率不等式的过渡（TheoremF、frame_at_of），后者用到第二部分 §6.10 的斜率滤链。关于最终定理对这两条声明的依赖的已知情况，见 §2 末尾。

(vi) §4 的 (R1)–(R5)。

**本节证明了什么，假定什么 (What this section proves, and what it assumes)。** 本节由三条迹、秩与配对陈述 (S)、(I)、(P) 以及 T2 中的大小与子空间条件 (III.233)、(III.234) 推出维数界。*直接证明的 (Proved outright)*：引理 T1，包括那个多项式不等式 (III.230)；推论 T2（对任意子空间，作为上述推导）；引理 T3；以及 §3 例子的算术（用计算核对）。*取自源文献而未经证明的 (Quoted from the source without proof)*：(S)、(I)、(P)，以及 §4 与 §6 中的一切。故空间与映射的构造、算术输入与 (M) 的组装都是引用的。引理 T3 是一个模型。它不是源文献证明的一步：那里族是词的集合，各项附着于一个 Bessel 子群，而按我们的解读，较大的群不是定的（源文献的参数 sigY0 是签名 $(k + m/2 - 1, M/2)$；由字段 baseSpace_signature_eq，它对每个嵌入都是记录中空间 $Y_0$ 的签名）。档案中的陈述 FrameLA、frame_linear_algebra_bound、ThmSFree 与 KernelFree 不被最终定理使用；而声明 LinkS、LinkS_at、BesselId、blockReal_at_of、link_alt_alt_bis、theoremS_transport_link_zero、closed_linkIRR_of_join_count、rowNGP_of_siegelWeil、rowMainEqP_of_siegelWeil、siegelWeilUnitaryConvergent、adm13_of_kernel_join、wuDecayOfGap、besselMapUniqGap 与 siegel_mass_ratio 都被使用。同样被使用的（由同一计算后来的又一次运行）有：LinkIRR、TheoremF、FrameLA1、frame_linear_algebra_first、Frame_at、FrameF、frameF_of、frame_at_of、matRealF_of、matSF_of、ChCode_at、CodeUpF、RamRank_at、ramShare_at_of、delp_of_allRows。




<!-- p.144 -->

Green、matKf_of、unfolding_constant_pos_of_diagonal、TheoremFSharp、RRV_finrank、jEE_basis（D7 的域）以及 CompressTraceSquareBound。最终定理并不依赖 CorBounds、TraceSquareAndDiagBounds 或 MeanBoundSecondForm。档案里有若干声明名为 offDiag。与本节相关的那个是 GlobalTheorem.CarrierGap.offDiag，它从 Siegel–Weil 陈述与 LoopRowS 证明了 (i) 中的非对角界 TheoremSSelected。最终定理依赖它，也依赖 each_unit_bound_statement 以及 Data.SlopeIneq（§2）。

**剩下的工作。** (What remains.)

(i) $\mathcal{H}$、$C_w$ 与 $P_w$ 的经典定义（群、水平、离散级数、Poincaré 级数），以及展开式 (R1) 的各项。

(ii) (III.246) 第一界的证明：带常数 1 的主项（来自 (R2)），以及其他对的界。这是 (S) 的核心。

(iii) (P) 的证明：为什么该链的配对是与 $P_w\varphi$ 的内积。

(iv) 计数 (R3) 及其速率，以及 (R4) 中标签的分布。

(v) 对一批未被查询的名字运行一次依赖关系计算：Win_at、SizeKRel、SizeM、SizeN、SizeK、SizesAt、CompressDiagDefectBound。

(vi) 数 $\operatorname{tr}(Q^2)D/(\operatorname{tr}Q)^2-1$ 对于源族而言是 $x^{-Cn}$ 量级还是更小；目前只知道上界（§2 末尾关于误差项的段落）。
