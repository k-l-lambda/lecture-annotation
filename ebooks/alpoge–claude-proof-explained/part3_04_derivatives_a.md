<!-- p.91 -->

(ii) 带一般行上算子的定理 J，以及关于所有标架的该陈述的推导（ThmA Gauss）；第二部分 §6.3 的同余式的作用。

(iii) 构造的中核（theta kernel）所满足的假设 (B)：一个惰性素数 (inert prime) 处的高度二形式群、级数 $\beta$，以及整性 (B4)。这是整节的算术输入。

(iv) 从定理 J 到 (III.79) 的过渡：上面的条目 (iii) 与 (iv)，连同各项损失。

(v) 对定理 J 之后的例子中的级数 $\beta$ 在所有次数下满足 (B) 的证明，以及一个 $d \ge 4$ 带有例外单项式的例子；据我们所知尚无人知晓。对于 $d \ge 4$，引理 3–4 与定理 J 仅在一个无例外单项式的级数上、以及在组合步骤上被检验过。

(vi) 后续，在源中，最终定理路径上关于单个 Taylor 系数的陈述 lemma_R_log_loss 如何被用来代替命题 5。（文章中的陈述 TopRadius、top_radius_holds、LemmaR 与 ThmA bound 未被它使用。）

## III.6 整除性：从导数到格（Divisibility: from derivatives to lattices）

本节关注从 §III.5 的局部估计到第二部分 (4.1) 的素数和 $P_{u,t,j}$（主不等式 (M) 的左端）的过渡。在 §III.5 中研究的是单个素数处的一个函数。(M) 所需要的，是关于数域上的格 (lattice)、在所有素数处同时成立、并把各项损失加总起来的一个陈述。本节陈述该过渡，证明其初等部分，并命名源中承载算术的那些陈述。对于素数和它做到了这些：它把和拆分，并对其若干项给出界。十一个损失和及其总界 (III.138) 的估计是引用的。仅凭定理 III.3.2 得不到该界。本节并不证明 (M) 的整除性一侧。(周期配对的) 整除性是被假设的，作为 §2 的陈述 (Val)。同样被假设的有：一个关于格的陈述、在两类素数之一处的素数上的不等式 (II.79)、十一个损失和及其总界的估计、以及许多映射的斜率不等式。

*记号 (Notation)。* 沿用 §III.5、§1 的记号：尺度 $x$、$\varepsilon$、$b$、$a$、$b'$、$X'$、$X''$、$p_0$、$\delta_1$；参数 $m$、$k$、$t_0$、$n$、$f$、$N_m$；集合 $\mathcal{T}$；数 $a_t$、gain、$\tau$、wPart、$V(j,t,p)$、$\log_G$、flG、Sc、$\eta$，以及 (III.77) 的常数 $C$。于是 $a$ 就是数 $xb$，如 §III.4 与 §III.5 中那样，且 $a \le a_t$。而 $\tau(w)$ 是 (III.79) 中的那个数；它不是 §III.4 的模 $\tau$。字母 $u$ 是第二部分 §4.2 的平移，如 $P_{u,t,j}$ 中那样。这里引入的字母列于 §1 末尾。

*这些字母是局部的 (The letters are local)。* 本节的字母只在本节中取此处所给的含义。第三部分的其他节对这些字母中的一些有不同用法，且有一些对象在那里另有名字。主要情形如下。$\tau$ 在 §III.7 中是一个权重位。$\mathcal{T}$ 在 §III.4 与 §III.7 中是水平，而 §III.8 中的 $\mathcal{T}(w)$ 是一个词的水平素数，它在此处是 $\mathrm{Lv}_\alpha$。成员 $\alpha$ 就是 §III.8 的词 $w$，此处 $\alpha$ 是一个常数。$U$ 在 §III.5 中是一个幂级数，在 §III.7 中是目标侧的一个空间。$\gamma$ 在 §III.5 中以及 §4 关于 asma_top 的段落中是 $\ell/(\ell^2-1)$，在 §6 中是 Euler 常数。$\mathrm{ka}_j$ 是 §III.4 的数 $\varsigma$，而 $c_{\alpha_d}$ 是 §III.4 与 §III.7 的 $c_d$。$\lambda_w$ 在 §III.7 中写作 $\mathrm{wt}(y)$，而 §III.8 的 $\lambda_w$ 是另一个数。$\mu_{0,\alpha}$ 不是 §III.7 或 §III.9 的 $\mu_0$。$\Xi$ 在 §III.7 与 §III.8 中是一个算子。$L_0$ 是 §III.9 中称为 $K$ 的域，那里 $L_0$ 是另一个域。

*直接证明的 (Proved outright)。* 关于数域整数环上的格的三条引理：子格的斜率（引理 L1）、格乘以分式理想的斜率及其舍入代价（引理 L2）、以及此种乘法之后配对的整性（引理 L3）。秩下降时斜率的界（引理 L5）。二者之间的恒等式

<!-- p.92 -->

即素数和 (4.1) 与单素数上求和之间的恒等式（引理 L6）。三条关于损失的初等比较（引理 L7 至 L9）。在类 signal 的素数处、(II.79) 形状的一个不等式，对源的显式公式且带显式损失项（命题 L10）；当常数满足条件 (III.130) 时它给出 (III.79) 本身。按素数类对素数和的拆分（命题 L11）以及对其各项给出界的三条估计（引理 L12 至 L14；最后一条用到定理 III.3.2 与一个引用的估计）。

*由源的两个陈述证明的 (Proved from two statements of the source)。* 定理 L4。给定 §2 的赋值 (valuation) 陈述 (Val)，粘合格与目标整性地配对。给定 §2 的格陈述 (Lat)，其斜率超过源格的斜率至少总增益，减去显式损失。

*一个模型，而非关于源的陈述 (A model, not a statement about the source)。* 命题 L15 表明当等维空间之间存在一个单射映射时各项如何抵消。该假设在源中不成立。

*取自源而未经证明的 (Taken from the source without proof)。* 陈述 (Val)，即链式映射的周期配对的整除性。在 Lean 中它依托三个假设（adm2、val2A11AtRF 的假设 Tied 与 CutUp，以及域 11b；见 §2）。这正是 §III.5 的定理 J 被使用之处，且它以该处的假设 (B) 为条件。陈述 (Lat)。在类 inertClass 的素数处的不等式 (III.79)。十一个素数上和之损失的估计，及其总界 (III.138)。许多映射的斜率不等式（第二部分 §6.9-6.10）。这些列于 §7。

### 1. 数域上的格：三条引理（Lattices over a number field: three lemmas）

**位与权重 (Places and weights)。** 设 $L_0$ 是一个次数为 $n_0$ 的数域，全复，整数环为 $\mathfrak{o}$。（在源中 $L_0$ 是系数域 LL。）一个位 $w$ 是 $\mathfrak{o}$ 的一个非零素理想 $\mathfrak{p}_w$；$\mathfrak{p}_w$ 是其剩余特征，$e_w$ 是它在 $p_w$ 上的分歧指数，$v_w$ 是满足 $v_w(\mathfrak{p}_w)=1$ 的赋值，而 $\mathfrak{o}_w$ 是 $\mathfrak{o}$ 在 $\mathfrak{p}_w$ 处的局部化，是一个离散赋值环。对于 $L_0$-向量空间的一个 $\mathfrak{o}_w$-子模 $\Lambda_w$ 和一个整数 $z$（可为负），我们记 $\mathfrak{p}_w^z \Lambda_w$ 为 $(\mathfrak{p}_w \mathfrak{o}_w)^z \Lambda_w$。如第二部分 §6.4，置

$$
\lambda_w = \frac{\log \mathrm{Norm}(\mathfrak{p}_w)}{n_0}, \qquad \sum_w \lambda_w e_w = \log p, \qquad \mathrm{sz}_w(\sigma) = 2\lambda_w e_w \sigma \quad (\sigma \in \mathbb{R}). \tag{III.99}
$$

中间那个恒等式成立，是因为在 $w \mid p$ 上 $e_w$ 乘以 $w$ 的剩余次数之和为 $n_0$。于是在 $p$ 上的每个位处增益为 $\sigma$（以 $\mathrm{sz}_w$ 为单位度量）的总量为 $2\sigma \log p$。（Lean：1w、SizeData2.sz、FactEtaMean。Lean 对在 $\mathbb{Q}$ 上 Galois 的域陈述 FactEtaMean。该恒等式对每个数域都成立，理由如上。）

**格与斜率 (Lattices and slopes)。** 设 $U$ 是一个有限维、$\dim U \ge 1$ 的 $L_0$-向量空间，并在实向量空间 $U \otimes_{\mathbb{Q}} \mathbb{R}$ 上固定一个 Haar 测度。$U$ 中的一个格 (lattice) 是一个在 $L_0$ 上张成 $U$ 的有限生成 $\mathfrak{o}$-子模 $\Lambda$。其秩为 $\mathrm{rk}\,\Lambda = \dim U$；它是 $U \otimes \mathbb{R}$ 中一个秩为 $n_0 \dim U$ 的离散子群，带一个余体积。斜率要除以秩。因此凡取斜率之处，即在引理 L1、L2 与 L5 以及定理 L4 中，空间具有正维数且格之秩 $\ge 1$。置

$$
\mu(\Lambda) = -\frac{2}{n_0\, \mathrm{rk}\,\Lambda}\log \mathrm{covol}(\Lambda) + \mathrm{cst}_{L_0}, \qquad \mathrm{cst}_{L_0} = -\log 2 + \frac{\log|\mathrm{disc}\, L_0|}{n_0}. \tag{III.100}
$$

这是平方范数归一化下的斜率：即第二部分 §6.8 的斜率的两倍，相差一个常数。（Lean：muDef，测度由复位处的 Hermite 型给出。在引理 L1–L5 中只出现同一空间中的格之差 $\mu(\Lambda)-\mu(\Lambda')$；它们不依赖测度或 $\mathrm{cst}_{L_0}$。）对一个有限 $\mathfrak{o}$-模，记 $\mathrm{lg}_w$ 为

<!-- p.93 -->

其在 $w$ 处局部化的长度：即合成列中因子 $\mathfrak{o}/\mathfrak{p}_w$ 的个数。对一个格 $\Lambda$ 记 $\Lambda_w = \mathfrak{o}_w \Lambda \subset U$。这里 $\Lambda$ 始终指一个格；(III.78) 的数 $\Lambda_G$ 在本节中不使用。

**引理 L1（子格）(Lemma L1 (a sublattice))。** 设 $\Lambda' \subset \Lambda$ 是 $U$ 中的格，$\dim U \ge 1$。则

$$
[\Lambda : \Lambda'] = \prod_w \mathrm{Norm}(\mathfrak{p}_w)^{\mathrm{lg}_w(\Lambda/\Lambda')}, \qquad \mu(\Lambda') = \mu(\Lambda) - \frac{2}{\mathrm{rk}\,\Lambda}\sum_w \lambda_w\, \mathrm{lg}_w(\Lambda/\Lambda'). \tag{III.101}
$$

*证明。* 商 $\Lambda/\Lambda'$ 是一个有限 $\mathfrak{o}$-模。它是其局部化的直和，而每个合成因子 $\mathfrak{o}/\mathfrak{p}_w$ 有 $\mathrm{Norm}(\mathfrak{p}_w)$ 个元素。这给出指数。又 $\mathrm{covol}(\Lambda') = [\Lambda:\Lambda']\,\mathrm{covol}(\Lambda)$，且 $\log \mathrm{Norm}(\mathfrak{p}_w) = n_0 \lambda_w$。$\square$
（Lean：muDef_index、mu_index_sum。）

**引理 L2（乘以理想）(Lemma L2 (multiplication by an ideal))。** 设 $\Lambda$ 是 $U$ 中的格，$\dim U \ge 1$，设 $z_w$ 为整数（对几乎所有 $w$ 为零），并置 $I = \prod_w \mathfrak{p}_w^{-z_w}$，一个分式理想。

(i) $I\Lambda$ 是一个格，且对每个 $w$ 有 $(I\Lambda)_w = \mathfrak{p}_w^{-z_w}\Lambda_w$，并且它是具有这些局部化的唯一格。

(ii) $\mu(I\Lambda) = \mu(\Lambda) + 2\sum_w \lambda_w z_w$。

(iii) 设 $\sigma_w$ 为实数（对几乎所有 $w$ 为零），令 $z_w = \lfloor \sigma_w \rfloor$，并设 $\mathrm{Rd}$ 是包含所有满足 $\sigma_w \notin \mathbb{Z}$ 的 $w$ 对应的 $p_w$ 的有限素数集。则

$$
2\sum_w \lambda_w \sigma_w - 2\sum_{p \in \mathrm{Rd}} \log p \;\le\; \mu(I\Lambda) - \mu(\Lambda) \;\le\; 2\sum_w \lambda_w \sigma_w. \tag{III.102}
$$

*证明。* (i) 局部化与乘法交换，且 $I\mathfrak{o}_w = \mathfrak{p}_w^{-z_w}\mathfrak{o}_w$。一个格由其局部化确定：若 $y \in U$ 对所有 $w$ 都落在 $\Lambda_w$ 中，则理想 $\{\beta \in \mathfrak{o} : \beta y \in \Lambda\}$ 不含于任何 $\mathfrak{p}_w$ 中，故它等于 $\mathfrak{o}$，$y \in \Lambda$。(ii) 先设所有 $z_w \le 0$，从而 $I \subset \mathfrak{o}$ 且 $I\Lambda \subset \Lambda$。模 $\Lambda_w$ 在离散赋值环 $\mathfrak{o}_w$ 上有限生成且无挠，故自由，秩为 $\mathrm{rk}\,\Lambda$。于是 $\Lambda/I\Lambda$ 在 $w$ 处的局部化是 $\mathrm{rk}\,\Lambda$ 个 $\mathfrak{o}_w/\mathfrak{p}_w^{-z_w}\mathfrak{o}_w$ 的直和，长度为 $-z_w \mathrm{rk}\,\Lambda$，由引理 L1 得 (ii)。一般情形写 $I = I_1 I_2^{-1}$，其中 $I_1, I_2 \subset \mathfrak{o}$ 为理想。则 $I_2 \cdot (I\Lambda) = I_1 \Lambda$。对 $(I_2, I\Lambda)$ 与对 $(I_1, \Lambda)$ 应用已证的情形，得 $\mu(I\Lambda) - 2\sum_w \lambda_w v_w(I_2) = \mu(\Lambda) - 2\sum_w \lambda_w v_w(I_1)$，且 $v_w(I_1) - v_w(I_2) = -z_w$。(iii) 由 (ii)，中间项为 $2\sum_w \lambda_w z_w$。现 $0 \le \sigma_w - z_w < 1$，且除非 $p_w \in \mathrm{Rd}$ 有 $\sigma_w - z_w = 0$。最后 $\sum_{w\mid p}\lambda_w \le \sum_{w\mid p}\lambda_w e_w = \log p$。$\square$
（Lean：ShiftFx、ShiftFmu（及其证明 shift_slope_mu）、RoundingCost；理想为 shiftIdeal，格 $I\Lambda$ 为 shiftLat。(ii) 中的因子 2 是平方归一化。）该引理及其证明对任意数域成立。例如在 $\mathbb{Q}$ 上，那里 $\lambda_p = \log p$：对 $\Lambda = \mathbb{Z}^2$ 与 $I = \frac{1}{2}\mathbb{Z}$，$I\Lambda$ 的余体积为 $1/4$，斜率 (III.100) 上升 $2\log 2$。

**引理 L3（乘法之后的整性）(Lemma L3 (integrality after the multiplication))。** 设 $U, U'$ 为 $L_0$-向量空间，$\langle\,,\,\rangle : U \times U' \to L_0$ 为一个双线性映射。设 $\Lambda \subset U$ 与 $\mathcal{R} \subset U'$ 为格。对每个位 $w$ 设 $\mathrm{Gen}_w \subset U'$ 是一个在 $\mathfrak{o}_w$ 上生成 $\mathcal{R}_w$ 的集合，并设 $z_w$ 为整数（对几乎所有 $w$ 为零），使得

$$
\langle y, y'\rangle = 0 \quad \text{或} \quad v_w(\langle y, y'\rangle) \ge z_w \quad \text{对所有 } y \in \Lambda,\; y' \in \mathrm{Gen}_w. \tag{III.103}
$$

设 $I = \prod_w \mathfrak{p}_w^{-z_w}$。则 $\langle y, \tilde{y}'\rangle \in \mathfrak{o}$ 对所有 $\tilde{y} \in I\Lambda$ 与 $\tilde{y}' \in \mathcal{R}$ 成立。此外，若对某位 $w_0$、某 $y \in \Lambda$ 与某 $y' \in \mathrm{Gen}_{w_0}$ 有 $v_{w_0}(\langle y, y'\rangle) = z_{w_0}$，则 $\mathfrak{p}_{w_0}^{-1}I\Lambda$ 不具有这一性质。

*证明。* $L_0$ 的一个元素属于 $\mathfrak{o}$，当且仅当它在每个位处的赋值 $\ge 0$。固定 $w$。元素 $\tilde{y}$ 是有限个乘积 $\beta y$ 之和，$\beta \in I$、$y \in \Lambda$。元素 $\tilde{y}'$ 是有限个乘积 $\beta' y'$ 之和，$\beta' \in \mathfrak{o}_w$、$y' \in \mathrm{Gen}_w$。于是 $\langle \tilde{y}, \tilde{y}'\rangle$ 是诸项 $\beta\beta'\langle y, y'\rangle$ 之和，而每项或在

<!-- p.94 -->

$w$ 处赋值至少 $-z_w + 0 + z_w = 0$，或为零。对第二个断言，取 $\beta \in \mathfrak{p}_w^{-1}I$ 满足 $v_{w_0}(\beta) = -z_{w_0} - 1$，以及 $\beta' \in \mathfrak{o} \setminus \mathfrak{p}_w$ 满足 $\beta\beta'y \in \mathcal{R}$。则 $v_{w_0}(\langle \beta y, \beta' y'\rangle) = -1$。$\square$

引理 L3 中不出现斜率，它对维数为 $0$ 的空间也成立。（Lean：ShiftPairing、DivIntoDualShift。那里假设是用实数与不超过其自身的整数来陈述的，由于赋值是整数这等价；而局部形式与 $\langle\,,\,\rangle$ 在 $w$ 处相差单位，这不改变任何东西。）

**注 (Remarks)。** (1) *各位独立。* 由引理 L2 (i)，$I\Lambda$ 在 $w$ 处的局部化只依赖 $z_w$，由 (ii) 增益在位上加总。这对同一素数上的两个位也成立。它是第二部分 §6.8 中在 $\mathbb{Q}$ 上粘合的数域形式，那里用了中国剩余定理。(2) *映射可复合。* 设存在 $m$ 个映射与 $m+1$ 个格，且对 $1 \le j \le m$，第 $j$ 个映射把其前一个格在 $w$ 处的局部化送入其后一个格在 $w$ 处局部化的 $\mathfrak{p}_w^{z_j}$ 倍之中。则复合把第一个局部化送入最后一个的 $\mathfrak{p}_w^{z_1 + \cdots + z_m}$ 倍。于是链上 $m$ 个映射的指数相加。这是第二部分 §6.2 的整性断言。(3) *子格有代价。* 若 $\Lambda'_w \subset \mathfrak{p}_w^z \Lambda_w$ 且整数 $z \ge 0$，则 $\mathrm{lg}_w(\Lambda/\Lambda') \ge z\,\mathrm{rk}\,\Lambda$，由引理 L1 斜率在 $w$ 处至少下降 $2\lambda_w z$。

*检验 (Checks)。* 三条引理在 $\mathbb{Q}(\sqrt{-5})$ 上以精确算术检验，其类数为 2，取 2 之上的分歧素数、3 之上与 7 之上的两个素数、以及惰性素数 11；格之秩为 1 至 3，并非全部自由。在 60 个例子中引理 L2 (ii) 的两端一致到 $2\cdot 10^{-15}$；以 $\sum \lambda_w z_w$ 代替 $2\sum \lambda_w z_w$ 则不一致。在 25 个例子中引理 L1 的指数公式精确成立，长度逐位计算。在 12 个例子中引理 L3 的配对在 $I\Lambda$ 上整性成立，而在 $\mathfrak{p}_{w_0}^{-1}I\Lambda$ 上不成立。

*本节引入的字母 (Letters introduced in this section)。* 域 $L_0$、$\mathfrak{o}$、$n_0$；一个位 $w$ 连同 $\mathfrak{p}_w$、$p_w$、$e_w$、$v_w$、$\mathfrak{o}_w$；$\lambda_w$、$\mathrm{sz}_w$；空间 $U$、$U'$；一个格 $\Lambda$、$\mathrm{rk}$、$\mu$、$\mathrm{cst}_{L_0}$、$\mathrm{lg}_w$；整数 $z_w$、实数 $\sigma_w$、理想 $I$、素数集 $\mathrm{Rd}$；$U$ 的元素 $y$、$\tilde{y}$ 与 $U'$ 的元素 $y'$、$\tilde{y}'$，以及 $L_0$ 中的标量 $\beta$、$\beta'$；一个成员 $\alpha$，连同 $U_\alpha$、$\Lambda_\alpha^{\mathrm{src}}$、$\Lambda_\alpha^{\mathrm{div}}$、$\Lambda_\alpha^{\mathrm{gl}}$、$I_\alpha$、$\mathrm{Lv}_\alpha$、$\mathrm{rk}_\alpha^*$、$\mathrm{Rd}_\alpha$；格 $\mathcal{R}$、集合 $\mathrm{Gen}_w$；$\mathrm{sg}_\alpha(w)$、$\phi(j,w)$、$\mathrm{err}(\alpha,j,w)$、$\mathrm{io}(w)$；$G_{\mathrm{top}}$、$F_0$、$E_{\mathrm{err}}(\alpha)$、$\mathrm{Lo}(\alpha)$；群 $H$、$h_p$、$n_p$、素数的指数 $i$、cell、$\mathrm{wt}_j$、$V$、轨道 $Q$、$\mathcal{T}(Q)$、$n(Q)$、$\kappa(Q)$、$\mathrm{Srv}(p)$、$\mathrm{ka}_j$、gain_plain、$\mathrm{gain}^{\mathrm{inv}}$、Pr、Ex、dl、$C_1$、$C_2$、$\mathrm{dig}_p$；§2 的常数 $C_{\mathrm{pl}}$、$C_{\mathrm{lv}}$、$C_{\mathrm{den}}$ 以及 §5 的 $C_r$、odd_p、实数 $a$、$c$、$c_i$、$\psi_i$、计数 $n_{\mathrm{var}}$、$n_{\mathrm{st}}$、$n_{\mathrm{top}}$；素数集 $\Xi$、$\Xi_\alpha$、$\Xi_1$、$\Xi_\varepsilon$；$\mathrm{def}(p)$、$T_p$、$\mathrm{Sig}(p)$、lw、$\theta$、$a'$、$Y$；以及 §6 中 $\mathrm{Per}_\alpha$、$\mathrm{ht}_\alpha$ 与误差项 $E_{\mathrm{size}}$、$E_{\mathrm{lv}}$、$E_{\mathrm{ent}}$、$E_{\mathrm{src}}$。整数在基 $p$ 下的位数，在 §III.5 中写作 $\lambda(k)$，此处写作 $\mathrm{dig}_p(k)$，因为 $\lambda_w$ 是一个位的权重。一个成员的水平，在第二部分 §6.7 中写作 $\mathcal{T}$，此处写作 $\mathrm{Lv}_\alpha$，因为 $\mathcal{T}$ 是标号的集合，如 §III.5 中那样。

### 2. 粘合格：陈述与证明（The glued lattice: statement and proof）

**数据 (The data)。** 固定 $x$ 与构造数据的一个选取（源的一个“记录”）。该记录包含一个平移 $u \in H$（Lean：域 Host.u0）。它是第二部分 §4.2 的平移 $u$，而记录的权重是就此 $u$ 的权重（见下文 §4）。记录的映射由一个有限集索引。其元素 $\alpha$ 是成员（Lean：Word）。成员不是平移。一个记录的所有成员具有相同的平移，而素数和 $P_{u,t,j}$ 不依赖成员（Lean 陈述 Loss_at 不含成员）。成员通过其格、其水平与误差项进入。对每个成员 $\alpha$，源给出：

- 一个 $\dim \ge 1$ 的 $L_0$-向量空间 $U_\alpha$，带一个格 $\Lambda_\alpha^{\mathrm{src}}$，即源格 (Lean：MramL；它是链式映射首格的像原；正维数是 divClausesR_of 输入中域 a_pos，§3)；

- 一个格 $\Lambda_\alpha^{\mathrm{div}} \subset \Lambda_\alpha^{\mathrm{src}}$ (Lean：NuLat)；

<!-- p.95 -->

- 一个空间 $U'$ 与一个格 $\mathcal{R} \subset U'$，对所有 $\alpha$ 相同 (Lean：RR)，以及一个双线性配对 $\langle\,,\,\rangle_\alpha : U_\alpha \times U' \to L_0$，即整条链的周期配对 (Lean：perCol；双线性形式为 col_B)；

- 一个素数 $\mathrm{Lv}_\alpha$，即该成员的水平（第二部分 §6.7 的水平 $\mathcal{T}$），以及一个整数 $\mathrm{rk}_\alpha^* \ge \mathrm{rk}\,\Lambda_\alpha^{\mathrm{src}}$ (Lean：duS)。

与 $\alpha$ 无关（除特别注明处），存在实数，在一个有限位集之外为零：$\mathrm{gain}(j,w) \ge 0$、$\phi(j,w)$、$\mathrm{err}(\alpha,j,w)$、$\tau(w) \ge 0$、$\mathrm{io}(w) \ge 0$，$1 \le j \le m$ (Lean：SizeData2 的域 gain、F、E、tau、io)。这里 gain 与 $\tau$ 是 (III.79) 的数。置

$$
\mathrm{sg}_\alpha(w) = \sum_{j=1}^m \big(\mathrm{gain}(j,w) + \phi(j,w) - \mathrm{err}(\alpha,j,w)\big), \tag{III.104}
$$

$$
G_{\mathrm{top}} = \sum_w \mathrm{sz}_w\Big(\sum_j \mathrm{gain}(j,w) - \tau(w)\Big), \quad F_0 = \sum_{j,w}\mathrm{sz}_w(\phi(j,w)), \quad E_{\mathrm{err}}(\alpha) = \sum_{j,w}\mathrm{sz}_w(\mathrm{err}(\alpha,j,w)). \tag{III.105}
$$

(Lean：sg、Ga、Fo、Ee。在 Lean 中 gain 先在一个“被丢弃”素数集的各位处置零，见 §5；我们假定这已做。) 于是

$$
\sum_w \mathrm{sz}_w(\mathrm{sg}_\alpha(w) - \tau(w)) = G_{\mathrm{top}} + F_0 - E_{\mathrm{err}}(\alpha). \tag{III.106}
$$

数 $F_0$ 是第二部分 §6.7 的 $F_0$。粘合格为

$$
\Lambda_\alpha^{\mathrm{gl}} = I_\alpha \Lambda_\alpha^{\mathrm{div}}, \qquad I_\alpha = \prod_w \mathfrak{p}_w^{-\lfloor e_w \mathrm{sg}_\alpha(w)\rfloor}. \tag{III.107}
$$

(Lean：Nu、Iu，以及陈述 NprimeDef，即 (III.107)。) 因子 $e_w$ 把 $p_w$ 的指数转为 $\mathfrak{p}_w$ 的指数。

**取自源的两个陈述 (The two statements taken from the source)。**

(Val) 赋值 (Valuation)。 对每个成员 $\alpha$ 与每个位 $w$，存在一个集合 $\mathrm{Gen}_w \subset U'$，在 $\mathfrak{o}_w$ 上生成 $\mathcal{R}_w$，使得

$$
\langle y, y'\rangle_\alpha = 0 \quad \text{或} \quad v_w(\langle y, y'\rangle_\alpha) \ge \lfloor e_w \mathrm{sg}_\alpha(w)\rfloor \quad (y \in \Lambda_\alpha^{\mathrm{div}},\; y' \in \mathrm{Gen}_w). \tag{III.108}
$$

(Lat) 格 (Lattices)。 对每个成员 $\alpha$ 与每个满足 $p_w \ne \mathrm{Lv}_\alpha$ 的位 $w$：$\tau(w)$ 是整数，$(\Lambda_\alpha^{\mathrm{div}})_w \subset \mathfrak{p}_w^{e_w \tau(w)}(\Lambda_\alpha^{\mathrm{src}})_w$，且

$$
\mathrm{lg}_w(\Lambda_\alpha^{\mathrm{src}}/\Lambda_\alpha^{\mathrm{div}}) \le \mathrm{rk}_\alpha^*\, e_w(\tau(w) + \mathrm{io}(w)). \tag{III.109}
$$

注意 (Lat) 并不给出什么。它在 (III.109) 右端是 $\mathrm{rk}_\alpha^*$，而非 $\mathrm{rk}\,\Lambda_\alpha^{\mathrm{src}}$。并且在 $\mathrm{Lv}_\alpha$ 之上的位处它什么也不说。

**Lean 中的陈述 (Val)。** 它不是单个 Lean 陈述。这里它是被假设的；在 Lean 中它由三个假设得到。

(1) LocalQuadraticParts.adm2。设 $\mu_w$ 是在 $w$ 处所选的扭 (muAt)。本条目的字母是 Lean 的那些：$\mu_w$（以位为下标）是一个扭而非斜率；下面的元素 $F$ 与数 $F_0$ 无关；而 $\tilde{M}$、$V_0$ 与 $M_{u,t,j}$、$V$ 无关。陈述是：对每个成员 $\alpha$、每个位 $w$、每个 $y \in \Lambda_\alpha^{\mathrm{div}}$、以及每个同时落在格 $\tilde{M}(\mu_w)$ (MtIlde) 与空间 $V_0(\mu_w)$ (V0) 中的 $F$，此处 $V_0(\mu_w)$ 是扭的环绕空间的子空间，

<!-- p.96 -->

存在 $L_0$ 的一个元素，其在固定嵌入 $L_0 \hookrightarrow \mathbb{C}$ (embL) 下的像等于 $y$ 对 $F$ 的周期；且该元素为零，或在 $w$ 处赋值至少 $\lfloor e_w \mathrm{sg}_\alpha(w)\rfloor$。$F$ 上的两个限制都是陈述的一部分。它对 $V_0(\mu_w)$ 之外的格元素什么也不说，对格之外的 $V_0(\mu_w)$ 元素也什么也不说。周期是 $L_0$ 某元素之嵌入值这一点也是陈述的一部分；(Val) 预设了它。

(2) 定理 val2A11AtRF 的假设。该定理把 (1) 转成关于配对矩阵形式、在一个以坐标给出的格 Nu 上的相同界。除 (1) 外它还有三个假设。两个由结构承载。ColBrF. Tied 说矩阵形式与周期绑定：$w$ 处的扭就是矩阵形式的那个扭，矩阵形式格的每个元素映到 $V_0$ 中且是 $\tilde{M}$ 生成元的整系数组合，且矩阵配对以周期为其嵌入值。CutUp（对所用每个扭）说：$V_0$ 中一个为 $\tilde{M}$ 生成元整系数组合的元素，是 $\tilde{M} \cap V_0$ 中元素的整系数组合。这正是 (1) 中两个限制所需。第三个假设是与源 (1) 的相容性：Nu 的每个元素经坐标映射 eNu 映入 NuLat，即映入 $\Lambda_\alpha^{\mathrm{div}}$。这不是假设。在应用 val2A11AtRF 之处（文件 RecBridge.lean 与 RecBridgeTied.lean 中）它由定理 nu_into 提供，来自定义 (III.107) (NprimeDef) 和两个格恒等式：shift（包的域）与 lat（结构 HLattice 的域，包对每个成员携带其为域 hNu）。

(3) 结构域 11b（类型 PairingFactorsThroughPeriods）。它说：$w$ 处的局部形式等于 $w$ 处的一个单位乘以 $\langle y, y'\rangle_\alpha$，其中 $y'$ 是局部格之元素在一个固定线性映射下的像。

集合 $\mathrm{Gen}_w$ 生成 $\mathcal{R}_w$ 不是假设。集合 $\mathrm{Gen}_w$ 是 (1) 之局部格的像。格 $\mathcal{R}$ 被*定义*为由这些像粘合出来的格 (RR，通过 glueLat)，而定理 latticeGlue 证明它是具有这些局部化的格（引理 L2 (i) 是理想的情形）。过渡到单个双线性配对是忠实的：Lean 定理 intoDual 用一个 $L_0$-双线性形式应用 DivIntoDualShift（引理 L3）。(Val) 的量词就是 Lean 的那些：所有成员、所有位、所有 $y \in \Lambda_\alpha^{\mathrm{div}}$。最终定理依赖 adm2（依赖计算证实这一点）。它还依赖 val2A11AtRF 与 latticeGlue：在依赖计算的第七次运行中两者都被标记为使用。至于 (2) 的假设 Tied 与 CutUp 以及 (3) 的域，在最终定理路径上对构造是否被消解，未作判定。依赖计算不说明假设如何消解，而证明项未被追踪到那么远。

**Lean 中的陈述 (Lat)。** 它此处用到的是 LinkG_at 第一子句的一部分，与 NuDef 一并读。该子句针对满足 $p_w \ne \mathrm{Lv}_\alpha$ 的位 $w$，有三部分。第一部分是包含，指数为 $\lfloor e_w \tau(w)\rfloor$。第二部分是 $\mathrm{lenMN}(\alpha,w) \le \mathrm{rk}_\alpha^*(\tau(w) + \mathrm{io}(w))$。第三部分说：若 Lean 在素数 $p_w$ 处的集合 VV 为空，则 $\tau(w) = 0$、$\mathrm{io}(w) = 0$ 且 $\mathrm{lenMN}(\alpha,w) = 0$。第三部分在定理 L4 中不使用。数 lenMN 不是局部长度。NuDef 的最后一个子句说 $\mathrm{lg}_w(\Lambda_\alpha^{\mathrm{src}}/\Lambda_\alpha^{\mathrm{div}}) = \mathrm{lenMN}(\alpha,w)\cdot e_w$。与第二部分合起来这给出 (III.109)，也就是那里的因子 $e_w$ 之来源。关于 $\tau(w)$ 的整性需要两个陈述。定理 exists_tau_eq_natCast 说，由公式 tauP 给出的数是自然数。它不涉及记录的 $\tau$。$\tau(w)$ 在 $p_w$ 处等于 tauP 是 §3 的假设 fills 的一部分。

**定理 L4（粘合格）(Theorem L4 (the glued lattice))。** 设 $\alpha$ 是一个成员。记 $\mathrm{rk} = \mathrm{rk}\,\Lambda_\alpha^{\mathrm{src}}$、$\mathrm{rk}^* = \mathrm{rk}_\alpha^*$；于是 $\mathrm{rk}^* \ge \mathrm{rk} \ge 1$。

<!-- p.97 -->

(i) 假设 (Val)。则 $\langle y, y'\rangle_\alpha \in \mathfrak{o}$ 对所有 $y \in \Lambda_\alpha^{\mathrm{gl}}$ 与 $y' \in \mathcal{R}$ 成立。即配对把 $\Lambda_\alpha^{\mathrm{gl}}$ 映入对偶格 $\mathcal{R}^\vee = \{\xi \in \mathrm{Hom}_{L_0}(U', L_0) : \xi(\mathcal{R}) \subset \mathfrak{o}\}$。

(ii) 不作任何假设，

$$
\mu(\Lambda_\alpha^{\mathrm{gl}}) = \mu(\Lambda_\alpha^{\mathrm{src}}) + \sum_w 2\lambda_w \lfloor e_w \mathrm{sg}_\alpha(w)\rfloor - \frac{2}{\mathrm{rk}}\sum_w \lambda_w\, \mathrm{lg}_w(\Lambda_\alpha^{\mathrm{src}}/\Lambda_\alpha^{\mathrm{div}}). \tag{III.110}
$$

(iii) 假设 (Lat)。设 $\mathrm{Rd}_\alpha$ 是满足 $e_w \mathrm{sg}_\alpha(w) \notin \mathbb{Z}$ 的素数 $p_w$ 的集合。则

$$
\mu(\Lambda_\alpha^{\mathrm{gl}}) \ge \mu(\Lambda_\alpha^{\mathrm{src}}) + G_{\mathrm{top}} + F_0 - E_{\mathrm{err}}(\alpha) - \mathrm{Lo}(\alpha), \tag{III.111}
$$

其中

$$
\mathrm{Lo}(\alpha) = \sum_{w:\, p_w \ne \mathrm{Lv}_\alpha} \mathrm{sz}_w\!\left(\frac{\mathrm{rk}^*\, \mathrm{io}(w) + (\mathrm{rk}^* - \mathrm{rk})\tau(w)}{\mathrm{rk}}\right) + \sum_{w:\, p_w = \mathrm{Lv}_\alpha}\!\left(\frac{2}{\mathrm{rk}}\lambda_w\, \mathrm{lg}_w(\Lambda_\alpha^{\mathrm{src}}/\Lambda_\alpha^{\mathrm{div}}) - \mathrm{sz}_w(\tau(w))\right) + 2\sum_{p \in \mathrm{Rd}_\alpha}\log p. \tag{III.112}
$$

$\mathrm{Lo}(\alpha)$ 的三项是：格 $\Lambda_\alpha^{\mathrm{div}}$ 超出 $\tau$ 的损失，代价为秩 $\mathrm{rk}^* \ge \mathrm{rk}$；水平之上的各位，那里 (Lat) 不给界，长度按原样保留；以及舍入。若 $\mathrm{rk}^* = \mathrm{rk}$，第一项就是 $\mathrm{sz}_w(\mathrm{io}(w))$ 在满足 $p_w \ne \mathrm{Lv}_\alpha$ 的位 $w$ 上的和。

*证明。* (i) 这是引理 L3，取 $\Lambda = \Lambda_\alpha^{\mathrm{div}}$、$z_w = \lfloor e_w \mathrm{sg}_\alpha(w)\rfloor$；假设 (III.103) 即 (III.108)。

(ii) 对偶 $(I_\alpha, \Lambda_\alpha^{\mathrm{div}})$ 用引理 L2 (ii) 得 $\mu(\Lambda_\alpha^{\mathrm{gl}}) = \mu(\Lambda_\alpha^{\mathrm{div}}) + \sum_w 2\lambda_w \lfloor e_w \mathrm{sg}_\alpha(w)\rfloor$。对 $\Lambda_\alpha^{\mathrm{div}} \subset \Lambda_\alpha^{\mathrm{src}}$ 用引理 L1 得 $\mu(\Lambda_\alpha^{\mathrm{div}}) = \mu(\Lambda_\alpha^{\mathrm{src}}) - \frac{2}{\mathrm{rk}}\sum_w \lambda_w\, \mathrm{lg}_w(\Lambda_\alpha^{\mathrm{src}}/\Lambda_\alpha^{\mathrm{div}})$。

(iii) 我们对 (III.110) 中的两个和给出界。第一个和。以 $\sigma_w = e_w \mathrm{sg}_\alpha(w)$、$\mathrm{Rd} = \mathrm{Rd}_\alpha$ 应用引理 L2 (iii)。这些数在一个有限位集之外为零，且 $2\lambda_w \sigma_w = \mathrm{sz}_w(\mathrm{sg}_\alpha(w))$。故

$$
\sum_w 2\lambda_w \lfloor e_w \mathrm{sg}_\alpha(w)\rfloor \ge \sum_w \mathrm{sz}_w(\mathrm{sg}_\alpha(w)) - 2\sum_{p \in \mathrm{Rd}_\alpha}\log p. \tag{III.113}
$$

第二个和，在满足 $p_w \ne \mathrm{Lv}_\alpha$ 的位 $w$ 处。由 (III.109) 与下面的引理 L5（其证明只有一行，不用本定理任何东西），

$$
\frac{2}{\mathrm{rk}}\lambda_w\, \mathrm{lg}_w(\Lambda_\alpha^{\mathrm{src}}/\Lambda_\alpha^{\mathrm{div}}) \le \mathrm{sz}_w(\tau(w)) + \mathrm{sz}_w\!\left(\frac{\mathrm{rk}^*\, \mathrm{io}(w) + (\mathrm{rk}^* - \mathrm{rk})\tau(w)}{\mathrm{rk}}\right). \tag{III.114}
$$

第二个和，在满足 $p_w = \mathrm{Lv}_\alpha$ 的位 $w$ 处。此处不作任何假设。我们把这一项写为 $\mathrm{sz}_w(\tau(w))$ 加上差 $\frac{2}{\mathrm{rk}}\lambda_w \mathrm{lg}_w(\Lambda_\alpha^{\mathrm{src}}/\Lambda_\alpha^{\mathrm{div}}) - \mathrm{sz}_w(\tau(w))$。*结论。* 把 (III.113)、(III.114) 与最后的恒等式代入 (III.110)。所有和有限。结果为

$$
\mu(\Lambda_\alpha^{\mathrm{gl}}) \ge \mu(\Lambda_\alpha^{\mathrm{src}}) + \sum_w \mathrm{sz}_w(\mathrm{sg}_\alpha(w) - \tau(w)) - \mathrm{Lo}(\alpha), \tag{III.115}
$$

其中 $\mathrm{Lo}(\alpha)$ 如 (III.112)。由 (III.106) 这就是 (III.111)。$\square$

在 (Lat) 中，(iii) 的证明只用 (III.109)。包含 $(\Lambda_\alpha^{\mathrm{div}})_w \subset \mathfrak{p}_w^{e_w \tau(w)}(\Lambda_\alpha^{\mathrm{src}})_w$ 解释了符号。增益 $\mathrm{gain}(j,w)$ 以正号进入 $\Lambda_\alpha^{\mathrm{gl}}$，而 $\tau(w)$ 以负号进入，理由如下。整除性 (III.108) 在 $\Lambda_\alpha^{\mathrm{div}}$ 上成立，而非在 $\Lambda_\alpha^{\mathrm{src}}$ 上。由该包含与注 (3)，在 $w$ 处（以 $\mathrm{sz}_w$ 为单位）$\Lambda_\alpha^{\mathrm{div}}$ 比 $\Lambda_\alpha^{\mathrm{src}}$ 小至少 $\tau(w)$。$w$ 处的净指数为 $\sum_j \mathrm{gain}(j,w) - \tau(w)$：(III.79) 的右端。

<!-- p.98 -->

**引理 L5（当秩下降时）(Lemma L5 (when the rank drops))。** 设 $\Lambda' \subset \Lambda$ 为格，$w$ 为位，$\mathrm{rk} = \mathrm{rk}\,\Lambda \ge 1$，并设 $\mathrm{rk}^* \ge \mathrm{rk}$、$\tau(w) \ge 0$、$\mathrm{io}(w) \ge 0$ 为实数，且 $\mathrm{lg}_w(\Lambda/\Lambda') \le \mathrm{rk}^* e_w(\tau(w) + \mathrm{io}(w))$。则

$$
\frac{2}{\mathrm{rk}}\lambda_w\, \mathrm{lg}_w(\Lambda/\Lambda') - \mathrm{sz}_w(\tau(w)) \le \mathrm{sz}_w\!\left(\frac{\mathrm{rk}^*\, \mathrm{io}(w) + (\mathrm{rk}^* - \mathrm{rk})\tau(w)}{\mathrm{rk}}\right). \tag{III.116}
$$

*证明。* 左端至多为 $2\lambda_w e_w\big(\frac{\mathrm{rk}^*}{\mathrm{rk}}(\tau(w) + \mathrm{io}(w)) - \tau(w)\big)$，而 $\frac{\mathrm{rk}^*}{\mathrm{rk}}(\tau(w) + \mathrm{io}(w)) - \tau(w) = \frac{\mathrm{rk}^*\,\mathrm{io}(w) + (\mathrm{rk}^* - \mathrm{rk})\tau(w)}{\mathrm{rk}}$。$\square$
（Lean：ClaimLow。那里秩亏是一个数 de，${\mathrm{rk}} = (1 - \mathrm{de})\mathrm{rk}^*$，而 (III.116) 的右端读作 $\mathrm{sz}_w\big(\frac{\mathrm{io}(w) + \mathrm{de}\,\tau(w)}{1 - \mathrm{de}}\big)$，即同一个数。）

*检验 (Checks)。* 定理 L4 在 $\mathbb{Q}(\sqrt{-5})$ 上以精确算术在 200 个秩为 2 的格上检验，$\mathrm{rk}^*$ 取 2 至 5，水平素数取 2、3、7 或 11，子格在某个水平之上的位处更小，且 (Lat) 的每个假设都在数据上验证。恒等式 (III.110) 在所有情形精确成立，(III.111) 在所有情形成立。在 60 个例子中数据取为 (III.109) 取等且 $e_w \mathrm{sg}_\alpha(w)$ 为整数；此时 (III.111) 在全部 60 例中精确取等。在这 60 例上试了 $\mathrm{Lo}(\alpha)$ 的三种较弱形式。以 $\sum_w \mathrm{sz}_w(\mathrm{io}(w))$ 代替前两项（即在所有位处用 $\mathrm{rk}$ 而非 $\mathrm{rk}^*$ 从 (III.109) 得到的损失）不等式在 48 例中失效。去掉水平处的项它在 15 例中失效，而这正是该项为正的全部情形。去掉关于秩的因子它在 46 例中失效，而这正是 $\mathrm{rk}^* > \mathrm{rk}$ 且 $\tau + \mathrm{io}$ 非零的全部情形。在其余 140 例中，去掉舍入项它在 15 例中失效。引理 L5 还在 20000 个随机数据上以 Lean 陈述 ClaimLow 的形式检验；去掉关于秩的因子不等式在其中三例中失效。

**Lean 陈述，及其比较对象 (The Lean statement, and what it compares with)。** 斜率界的 Lean 陈述（SlopesN_at，由 Places_at 经 lower_bound_simplified 证明）并非逐字等于 (III.111)。它读作

$$
\mu(\Lambda_\alpha^{\mathrm{gl}}) \ge \mu_{0,\alpha} + G_{\mathrm{top}} + F_0 - E_{\mathrm{err}}(\alpha) - \Big(C_{\mathrm{pl}}\sum_w \lambda_w e_w \mathrm{io}(w) + C_{\mathrm{pl}}|\mathcal{T}|\, m\,(a/k + b')\log \mathrm{Lv}_\alpha + C_{\mathrm{pl}}X'' + 1\Big), \tag{III.117}
$$

其中 $C_{\mathrm{pl}}$ 是源的一个常数（它不是 (III.77) 的常数 $C$），而 $\mu_{0,\alpha}$ 是链之首格的斜率，不是 $\Lambda_\alpha^{\mathrm{src}}$ 的斜率——后者是其像原。它还伴随一个同形状的上界，用于 $\Lambda_\alpha^{\mathrm{gl}}$ 之子格的最大斜率。从 (III.111) 到 (III.117) 的过渡用到源的四个陈述，此处被假设 (Lean：adm26、HypLow2、places_at_of)。

(a) *秩。* $\mathrm{rk} = (1 - 1/(\mathrm{Lv}_\alpha - 1))f\,\mathrm{rk}^*$ (adm26)。因此 $\frac{\mathrm{rk}^* - \mathrm{rk}}{\mathrm{rk}^*} \le 2f/\mathrm{Lv}_\alpha$，源将其界为 $1/2$。故 $\mathrm{rk}^*/\mathrm{rk} \le 2$，而 (III.112) 第一项中含 io 的部分至多为 $4\sum_w \lambda_w e_w \mathrm{io}(w)$。该因子被并入 (III.117) 的常数 $C_{\mathrm{pl}}$；它不是“$+1$”的一部分。

(b) *水平之上的各位。* 那里 $\tau(w) = 0$；这是 places_at_of 的假设 htauT，而非 adm26 的子句。(III.112) 的第二项于是至多为 $C_{\mathrm{pl}}|\mathcal{T}|\, m(a/k + b')\log \mathrm{Lv}_\alpha$ (adm26 的最后一个子句)。这就是 (III.117) 的第二项。

(c) *舍入。* $2\sum_{p \in \mathrm{Rd}_\alpha}\log p \le C_{\mathrm{pl}}X''$。定理 places_at_of 并不证明这一点：它把该界作为一个假设 (NprimeMu，即陈述 $\mu(\Lambda_\alpha^{\mathrm{gl}}) - \mu(\Lambda_\alpha^{\mathrm{div}})$ 与 $\sum_w \mathrm{sz}_w(\mathrm{sg}_\alpha(w))$ 相差至多 $C_{\mathrm{pl}}X''$)。源在别处证明该假设（round_le、nprimeMu_at、nprimeMuR_at、linkMu）。那里舍入在满足 $\mathrm{sg}_\alpha(w) \ne 0$ 的每个位处计数；这些位之下的素数包含 $\mathrm{Rd}_\alpha$。集合 $\mathrm{Rd}_\alpha$ 不含于 $[1, X'']$ 中。由源的两个陈述（gain 与 err 用 ZeroAbove，$\phi$ 用域 F_above；合起来 sg_eq_zero），若 $p_w > X''$ 则 $\mathrm{sg}_\alpha(w) = 0$，除非 $p_w$ 是 $\mathrm{Lv}_\alpha$、$g_0$、$g_1$、$d$ 或下述分母的一个素因子

<!-- p.99 -->

$D_\alpha$ (§3)。故

$$
\sum_{p \in \mathrm{Rd}_\alpha}\log p \le X''\log 4 + \log \mathrm{Lv}_\alpha + \log g_0 + \log g_1 + \log d + \log D_\alpha, \tag{III.118}
$$

这是由 Chebyshev 对至 $X''$ 的素数的界 (sum_log_primes_le)，以及 $D_\alpha$ 的素因子上的 $\log p$ 之和至多为 $\log D_\alpha$ (sum_log_primeFactors_le) 得到。此式即陈述 nprimeMu_at。源接着用 $\log g_0$、$\log g_1$、$\log d$ 各至多 $X''$（来自尺寸条件 SizeG、SizeQD），以及关于族的两个进一步假设：$\log \mathrm{Lv}_\alpha \le C_{\mathrm{lv}}X''$ 与 $\log D_\alpha \le C_{\mathrm{den}}X''$ (MuTu、MuDGam)。这给出 NprimeMuR 中的常数 $2(\log 4 + 3 + C_{\mathrm{lv}} + C_{\mathrm{den}})$ (nprimeMuR_at、linkMu)。它还假设粘合格有限生成且具有正秩 (MuFG、MuRank)。这些假设此处被假设。本条目之名未提交给依赖计算。

(d) *链之首格，以及“$+1$”。* 源精确地有 $\mu(\Lambda_\alpha^{\mathrm{src}}) = \mu_{0,\alpha} - f\log(\mathrm{Lv}_\alpha - 1)/(\mathrm{Lv}_\alpha - 2)$ (adm26)，且 $\sum_w \mathrm{sz}_w(\tau(w)) \le b^2$（places_at_of 的一个假设；源将其证明为 ta_le）。结合 (a)，(III.112) 第一项中含 $\tau$ 的部分至多为 $4fb^2/\mathrm{Lv}_\alpha$。源要求 $4fb^2/\mathrm{Lv}_\alpha + f\log(\mathrm{Lv}_\alpha - 1)/(\mathrm{Lv}_\alpha - 2) \le 1$ (HypLow2)。故在 $\tau$ 上秩的代价、以及从 $\mu(\Lambda_\alpha^{\mathrm{src}})$ 到 $\mu_{0,\alpha}$ 的变化，合起来至多为 1。这就是 (III.117) 的单个“$+1$”。这样的项只有一个，而非两个。

### 3. LinkG 是什么，以及赋值陈述位于何处（What LinkG is, and where the valuation statement lives）

源的陈述 LinkG 有五个子句 (LinkG_at)。它们是：(1) 格子句，其中 (Lat) 是 §2 用到的部分；(2) 对辅助数 Sv 的界；(3) §III.5 的不等式 (II.79)，带有在类 signal 或 inertClass 且 $p_w \le X''$ 的位处 $0 \le \mathrm{gain}(j,w) \le 4T/a\, p_w$；(4) 一个按定义成立的子句；(5) 对 §5 中用到的某些数 $\kappa(Q)$ 之均值的界。它们没有一个提到 theta 函数、一个 Taylor 系数或一个配对。如 §III.5 已说，(II.79) 是数 gain、$\tau$、wPart 之间的一个不等式。关于族的一个假设（域 fills，类型 ParametersFill）说这些数由显式公式给出 (gainP、tauP、fill、partner、TTP)；它们在 §4 回顾。在该假设下，子句 (3) 是关于公式的算术。下面的命题 L10 在类 signal 的素数处实现这一点，带其自身的损失项。

*零链 (The zero chain)。* 源中 LinkG 的证明 (linkG_without_kernels) 经过一个中介陈述 admG1，其一部分确实谈及一条局部格上映射链的赋值 (vKge)。在通向最终定理的路径上，该部分被应用于其中每个映射都为零的链 (zeroCh)。0 的赋值为无穷，故该部分因一个平凡理由成立 (vKge_zero)。所以 LinkG 在没有任何关于 theta 核的信息下得到证明。这是一致的：LinkG 是记账，以及格子句 (1)。

*整除性断言于何处 (Where the divisibility is asserted)。* 它就是陈述 (Val)。最终定理依赖 LocalQuadraticParts.adm2。路径，从它被消耗之处向下读，是这些。

(a) divClausesR_of 取一个输入结构 DivInputsR，产生四个子句。DivInputsR 的一个域是 val2，即 (III.108)。其他域与它无关。来自 val2 的只有第一子句：定理 L4 (i) 的整性，由 intoDual 与 divIntoDualShift（引理 L3）得出，它们用到域 11b。第二子句用其平均对数为记录高度减一个常数的数，来界定配对在复位处算子范数的平方。它来自高度输入（域 ch、hn、nP、nKcb、eig6）。第三子句是尺寸不等式，即第二部分

<!-- p.100 -->

(6.5) 的第一行，带其项 $-F_0$。它来自尺寸输入（其中包括 L3main、Qb、deQ、errB，以及不等式常数 ge_twenty_eight）。第四子句是引理 L2 (ii) 的斜率恒等式，由 shiftMu 得；它用到 Nu 是正秩格 (Nu_lat、a_pos)。所以赋值陈述并不蕴含高度界或尺寸不等式。尺寸不等式是 §III.4 的主题。

(b) val2A11AtRF 由 adm2 经线性性、在 §2 所述假设下推出 val2。在依赖计算的第七次运行中 val2A11AtRF 被标记为由最终定理使用。档案中还有第二个名字 DivisionPackage.val2。对它的查询返回一个空列表。这是不确定的：它既未表明意图是哪个完全限定名，也未表明该声明未被使用。

(c) admissible_level_two 逐位证明 adm2。在 $\mathrm{Lv}_\alpha$ 之上以及第二部分 §6.7 的两个辅助水平素数 $g_0$、$g_1$ 之上的各位，它用单独的输入。在所有其他位处，它用到文件 WeilJacquetShalikaLaw.lean 的陈述 Conclusion1：对定义 $\Lambda_\alpha^{\mathrm{div}}$ 的 $w$ 处局部格中的每个 $y$，$y$ 在链上 $m$ 个映射之复合下的像，在链的末格中，被 $\mathfrak{p}_w$ 的 $e_w\big(\sum_j(\mathrm{gain}(j,w) + \phi(j,w)) - \mathrm{err}(\alpha,j,w) + \mathrm{sp}\, v_{p_w}(D_\alpha)\big)$ 次幂整除。这里 $D_\alpha$ 是该成员的一个整分母，$v_{p_w}$ 是 $p_w$-adic 赋值，sp 是 Lean 陈述的一个实参数。路径上 sp 为 1；陈述 Srv 以该值包含 Conclusion1。含 $D_\alpha$ 的项不会到 (III.108)。定理 period_geTU 从链过渡到周期，把指数恰好降低 $v_{p_w}(D_\alpha)$ (vDG)，二者相消。这是关于核的陈述。

(d) Conclusion1 是 SrvF 的一部分，而 sum_over_primes_service 从结构 SumOverPrimesHypotheses 证明 SrvF，该结构有域 twU 与 pdw、一个对分母 $D_\alpha$ 的界 (DGamSize)，以及定理 split_bound_eleven_one。后者是局部估计：它依托 thmA0p，即 §III.5 定理 J 的 Lean 形式。假设 pdw 包含 §III.5 中关于构造之核的假设 (B)。

于是有两个分支。一个 (LinkG) 说明数 gain 与 $\tau$ 是什么，以及它们支配和 $V$；它不需要核。另一个 (SrvF，然后 (Val)) 说核被这些数整除；它需要定理 J 与假设 (B)，并在此处被假设。它们在定理 L4 与 §5 中会合。

### 4. 从定理 J 到某位处的增益（From Theorem J to a gain at a place）

**胞腔，以及关于一个素数的和 (Cells, and sums over one prime)。** 设 $H$ 为第二部分 §4.1 的群，阶为 $n$。它是 §III.3 的群，此处以及那里以及 Lean 中一样加法地书写；$\mathcal{T} \subset H$。一个胞腔 (cell) 是一对 $(0, t)$ 或 $(1, t)$，$t \in H$；第一个分量是行。共有 $f = 2n$ 个胞腔。对一个奇素数 $p$，设 $h_p \in H$ 为其类，阶为 $n_p$。素数的类是 Lean 的那些 (primeClass)：一个素数 $p \nmid 2qd$ 若 $\chi_d(p) = 1$ 则为 splitK；若 $\chi_d(p) = -1$，则当 $\chi_q(p) = 1$ 时为 signal，当 $\chi_q(p) = -1$ 时为 inertClass。对一个奇素数 $p \ne q$、$t \in H$ 与整数 $i \ge 1$，置

$$
\mathrm{cell}(p,t,i) = \left(\frac{1 + \chi_q(p)^i}{2},\; t + i\, h_p\right). \tag{III.119}
$$

这是第二部分 §4.1 的表中素数幂 $p^i$ 在列 $t$ 的胞腔。对奇 $i$，若 $p$ 为 signal 则行为 1，若为 inertClass 则为 0。（对奇 $i$，Lean：partner。）对每个 $j$，在胞腔上有权重 $\mathrm{wt}_j > 0$ (Lean：fill1)；这些是第二部分 §4.2 对平移 $u$ 的权重
