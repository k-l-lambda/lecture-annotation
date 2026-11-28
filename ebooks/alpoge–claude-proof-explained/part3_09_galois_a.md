<!-- p.144 -->

Green、matKf_of、unfolding_constant_pos_of_diagonal、TheoremFSharp、RRV_finrank、jEE_basis（D7 的域）以及 CompressTraceSquareBound。最终定理并不依赖 CorBounds、TraceSquareAndDiagBounds 或 MeanBoundSecondForm。档案里有若干声明名为 offDiag。与本节相关的那个是 GlobalTheorem.CarrierGap.offDiag，它从 Siegel–Weil 陈述与 LoopRowS 证明了 (i) 中的非对角界 TheoremSSelected。最终定理依赖它，也依赖 each_unit_bound_statement 以及 Data.SlopeIneq（§2）。

**剩下的工作。** (What remains.)

(i) $\mathcal{H}$、$C_w$ 与 $P_w$ 的经典定义（群、水平、离散级数、Poincaré 级数），以及展开式 (R1) 的各项。

(ii) (III.246) 第一界的证明：带常数 1 的主项（来自 (R2)），以及其他对的界。这是 (S) 的核心。

(iii) (P) 的证明：为什么该链的配对是与 $P_w\varphi$ 的内积。

(iv) 计数 (R3) 及其速率，以及 (R4) 中标签的分布。

(v) 对一批未被查询的名字运行一次依赖关系计算：Win_at、SizeKRel、SizeM、SizeN、SizeK、SizesAt、CompressDiagDefectBound。

(vi) 数 $\operatorname{tr}(Q^2)D/(\operatorname{tr}Q)^2-1$ 对于源族而言是 $x^{-Cn}$ 量级还是更小；目前只知道上界（§2 末尾关于误差项的段落）。

## III.9 伽罗瓦上同调的界（The bound for Galois cohomology）

本节关注第二部 §6.8（第一部 §I.7，"分母"）中的界 (II.46)：对域 $E$ 的某些伽罗瓦上同调群的长度的一个界，公告 [Alp20] 称之为 Vandiver 猜想的一种弱化。这是证明中用到最多解析数论之外数学的部分，此处不给出它的证明。本节精确地陈述它，说明它如何使用，描述其在 Lean 开发中证明的结构以及每一步对应的已发表定理，并演算最简单的情形。

*可直接证明者。* **引理 G1 (Lemma G1)**（长度、阶与指标）；**命题 G2 (Proposition G2)**（在源的 LinkN_at 不等式之下，该界如何给出分母的估计）。

*由我们查阅过的书中的定理证明者。* **命题 G3 (Proposition G3)**：对域 $\mathbb{Q}$，当类群消失时这些群也消失；其偶扭曲（Herbrand 定理）、$(\ell-1)\mid 2c$ 的扭曲，以及 Vandiver 猜想之下的扭曲都有相应推论。所用定理来自 Washington 的书 [Was82]；其陈述与编号已在一份第一版副本中核对过。**引理 G4 (Lemma G4)**：$\mathbb{Q}(\sqrt{\ell})$ 的类数小于 $\ell$；它由 Minkowski 关于格点的定理证明 [Neu99, Ch. I, (4.4)]。§5 的数值陈述是精确计算的。

*由类域论的标准陈述证明者。* §5 末尾 $\operatorname{Sha}_5(\mathbb{Q}(i),4)$ 的消失。这是关于一个域和这一个扭曲的证明。

*取自源而未加证明者。* **定理 G (Theorem G)**（界本身，Lean：VWinAt，针对平凡特征）；不等式 LinkN_at；以及 §4 的每一条陈述。

*引用 (Citations)。* 分三类。(1) 书 [Was82]、[Neu99] 与 [NSW00] 读的是本地副本（[Was82] 与 [NSW00] 读的是第一版）；测试组 G19 把其中引用的每条陈述与其页面逐条对照。(2) 文章 [Sou03]、[Kat04]、[Kur92]、[BC04]、[Car12]、[Car14]、[CH13]、[BS23] 与书 [Rub00] 我们无法获取。当某条陈述或某一节被提及名称时，其措辞已由一位外部评审者与出版物核对，我们只转述其报告。(3) 其余一切均引自记忆，并标注为如此：[Sou79]，Voevodsky 与 Rost 的定理，[MW84]、[FW79]，Harris 与 Taylor 的工作以及 Shin 的工作，以及 §4 表格的最后一列。

<!-- p.145 -->

本节引入的字母：$\ell$（一个素数，如 §III.5），$e$（扭曲；第二部 §6.8 写作 $a$），$t$（扭曲的个数；在构造中它是 §III.5 写作 $t_0$、§III.4 写作 $t$ 的参数；第二部 §6.8 未为它命名，而写作界 $\lfloor x^{400}\rfloor$），$V_0$，$S_\ell$，$G_{E,\ell}$，$G_v$，$W_e$，$\operatorname{Sha}_\ell(E,e)$，$h_{\ell,e}$，$h^\pm_{\ell,e}$，$j$（复共轭），$\psi$（一个 Dirichlet 特征），$\mathfrak{B}$，$\eta_j(w)$，$H_j$，$y=x^\varepsilon$，$V$，$e_O$，$f_O$，$\kappa$，$c_\psi$，$x'$；在 §4：$\mathcal{K}$，$\mathcal{R}$，$R$，$R'$，$c_0$，$\vartheta$，$\varrho$；在 §5：$A$，$A^{(i)}$，$X_\infty$，$H_\infty$，$\Gamma$，$\Pi$，$\omega$，$F$，$h$，$\mathfrak{d}$，$\mathfrak{a}$，$\sigma$，$T$，$L$，$j$，$n$，$c$，$\delta$，$\lambda$，$z$，$\phi$，$a_1$，$a_2$，rec，$u$，$\varepsilon$，$\beta$。字母 $x,\varepsilon,b,m,f,q,d,n$ 沿用第一、二部的含义；特别地 $b=\exp(x^\varepsilon)$。

*这些字母是局部的 (The letters are local)。* 本节的字母只具有本节所给出的含义。最容易混淆的冲突如下。$n$ 是使 $[E:\mathbb{Q}]=4n$ 的 2 的幂；§III.5 的 $n$ 取自构造的记录（ord），而 §1 说明框架的阶与定理 G 的 $n$ 有何关系；Soulé 的扭曲在 §4 中写作 $n'$。$t$ 是扭曲的个数，即 §III.5 的 $t_0$；在 §III.5 中字母 $t$ 是一个指标。$e$ 是扭曲；$e(w)$ 与 $e_O$ 是分歧指数（§III.6 的 $e_w$）；$e$ 在这里绝不是自然对数的底。$L_0$ 是一个塔的基域，仅见 §4；系数域（在 §III.6 中是 $L_0$）在这里称为 $K$，而 $\mathcal{K}$ 是一个虚二次域。$\psi$ 是一个 Dirichlet 特征，$\Psi=\psi\chi_\ell^c$ 是一个特征；在 §III.2 中 $\psi(u,\alpha)$ 是对素数幂的一个和，在 §III.4 与 §III.7 中 $\psi$ 与 $\Psi$ 是秩，在 §III.8 中它们是权重与酉映射。$C$ 是 (III.257) 的常数，或 §4 表格中的一个指数；它不是另一节的 $C$，也不是 $c$（一个同态，见 §5）、$c_0$、$c_\psi$ 之一。在节内，有四个字母有两处或更多用途。$T$ 在引理 G1 中是有限群，在引理 G4 中是实数。$N$ 在 §3、§4 中是水平或导子，是素数或理想的范数 $N(w)$、$N(\mathfrak{a})$，以及推论证明中类群的范数映射。$j$ 既给 §2 中链的各个映射编号，又是 §5 中扩张理想的映射。$e=\pm1$ 是 §5 第 4 步中的一个符号；它不是 $\varepsilon$。

### 1. 源中的陈述（The statement in the source）

**这些群 (The groups)。** 设 $E$ 是数域，$\ell$ 是素数，$e$ 是整数。设 $S_\ell$ 是 $E$ 中 $\ell$ 之上的素数集合，$G_{E,\ell}$ 是 $E$ 上使 $S_\ell$ 之外无有限素分歧的最大扩张的 $E$-伽罗瓦群。设 $\chi_\ell: G_{E,\ell}\to\mathbb{Z}_\ell^\times$ 是分圆特征，并令 $W_e=\mathbb{Q}_\ell/\mathbb{Z}_\ell(-e)$：即离散群 $\mathbb{Q}_\ell/\mathbb{Z}_\ell$，其上 $\sigma$ 通过乘以 $\chi_\ell(\sigma)^{-e}$ 作用。对 $v\in S_\ell$，设 $G_v\subset G_E$ 是 $v$ 处的分解群，映射到 $G_{E,\ell}$。令

$$
\operatorname{Sha}_\ell(E,e) = \ker\Bigl(H^1(G_{E,\ell},W_e)\longrightarrow \prod_{v\in S_\ell}H^1(G_v,W_e)\Bigr),
$$
$$
h_{\ell,e}=\operatorname{length}_{\mathbb{Z}_\ell}\operatorname{Sha}_\ell(E,e)\ \in\ \{0,1,2,\dots\}\cup\{\infty\}.
\tag{III.251}
$$

上同调指连续上链的上同调：$H^1$ 是满足 $\xi(\sigma\sigma')=\xi(\sigma)+\sigma\cdot\xi(\sigma')$ 的连续映射 $\xi$ 构成的群，模去形如 $\sigma\mapsto\sigma\cdot w-w$ 的映射。于是 $\operatorname{Sha}_\ell(E,e)$ 由在 $\ell$ 之外非分歧、且在每个 $\ell$ 之上的素数处平凡的类组成，如第二部 §6.8。$\mathbb{Z}_\ell$-模的长度是最长子模链的长度；长度为 $h$ 的有限模有 $\ell^h$ 个元素，而若没有有限界则长度为 $\infty$。在 Lean 中：LData（为每个 $v\in S_\ell$ 选取 $\overline{E}$ 的一个位、以及 $G_{E,\ell}$ 上的特征 $\chi_\ell$ 的选取），Sha 与 sha_len（Formalism/GaloisCohomology/Statement.lean，第 54、75、78 行）；值 $\infty$ 写作 ⊤。长度不依赖这些选取；这在源中得到证明（shaLen_eq_shaInv）。

<!-- p.146 -->

**该陈述。** $\mathrm{VVle}(E,t,V_0)$，其中 $t\ge1$ 是整数、$V_0$ 是实数（Lean：VVle，位于命名空间 UpperTheory.Top；ExistsPageNL.lean:12）。对 $E$ 的每个代数闭包与上述数据的每个选取，对每个素数 $\ell$：

$$
h_{\ell,e}<\infty\quad(1\le e<t),\qquad\text{以及}\qquad \sum_{\ell\in S}\log\ell\sum_{1\le\varepsilon<t}h_{\ell,e}\le V_0
$$

对每个有限素数集 $S$ 成立。
$$\tag{III.252}$$

（第一个条件必不可少：在 Lean 中无限长度被计为 0。）若 $\mathrm{VVle}(E,t,V_0)$ 成立，$t'\le t$ 且 $V_0'\le V_0$，则 $\mathrm{VVle}(E,t',V_0')$ 成立（VVle.mono）。

**该域 (The field)。** 对 $n\ge1$ 为 2 的幂以及素数 $q\equiv 3\pmod 8$、$d\equiv 7\pmod{16}$，令 $E=\mathbb{Q}(\zeta_{4n}+\zeta_{4n}^{-1},\sqrt{-q},\sqrt{-d})$。它是分圆域中被自同构 $\zeta\mapsto\zeta^\alpha$ 固定的子域，其中 $\alpha\equiv\pm1\pmod{4n}$ 且 $(\frac{q}{\alpha})=(\frac{d}{\alpha})=1$（Lean：IsChiField，针对平凡特征，第 19 行）。它是一个具有复乘的域，在 $\mathbb{Q}$ 上的次数为 $4n$，其在 $\mathbb{Q}$ 上的伽罗瓦群为 $\mathbb{Z}/n\times(\mathbb{Z}/2)^2$。

**定理 G (Theorem G)** [引用]。 (Lean：VWinAt，针对平凡特征与指数 401，同一文件第 44–49 行；在源中以 vwin_of_row 证明。) 设 $0<\varepsilon<1/52$，且对 $x\ge1$ 令 $n(x)$ 是满足 $x^{2+8\varepsilon}\le n(x)\le 2x^{2+8\varepsilon}$ 的 2 的幂。存在 $J\ge1$ 与 $X_0$，具有如下性质。设 $X\ge X_0$，令 $Y_0=X^{1/J}$，并设 $q\equiv3\pmod 8$ 与 $d\equiv7\pmod{16}$ 是满足

$$
\tfrac12 Y_0^{\varepsilon/5}\le \log q\le Y_0^{\varepsilon/5},\qquad \tfrac12 Y_0^{\varepsilon/5}\log^2 Y_0\le \log d\le Y_0^{\varepsilon/5}\log^2 Y_0,\qquad q\mid d+1
\tag{III.253}
$$

且每个奇素数 $p\le Y_0^{\varepsilon/5}$ 都整除 $d+1$ 的素数。则存在 $Y$，满足 $Y_0\le Y$ 且 $Y^2\le X$，使得对每个 $x\in[Y,Y^2]$ 以及对应 $n=n(x)$ 的域 $E$，

$$
\mathrm{VVle}(E,\lfloor x^{401}\rfloor,\sqrt{b})\ \text{成立},\qquad b=\exp(x^\varepsilon).
\tag{III.254}
$$

对 $(q,d)$ 所要求的同余与大小正是 Estimate B 的素数所要求的（Lean：WinPair）。区间 $[Y,Y^2]$ 就是"窗口 (window)"；其来源在 §4 中解释。

**从定理 G 到第二部的界 (From Theorem G to the bound of Part II)。** 第二部的界 (II.46) 中是 $\lfloor x^{400}\rfloor$，而 (III.254) 中是 $\lfloor x^{401}\rfloor$。源通过一次尺度变换从一个过渡到另一个（Lean：winPairs，WinPairs.lean:5 81）。设 $c_\psi\ge1$ 是源的常数，使得构造的框架的阶等于定理 G 的 2 的幂乘以 $c_\psi$（即 fieldChi 的常数；我们未对平凡特征求值）。设 $\kappa\ge1$ 是满足 $\kappa^{2+8\varepsilon}=c_\psi$ 的数。定理 G 在点 $x'$ 处应用，而构造在尺度 $x=\kappa x'$ 下进行。于是 $x^{2+8\varepsilon}=c_\psi\,x'^{2+8\varepsilon}$，从而对 $n(x')$ 的界变为 $x^{2+8\varepsilon}\le c_\psi\,n(x')\le 2x^{2+8\varepsilon}$。证明取 $x'$ 充分大，使 $\kappa^{400}\le x'$。因此

$$
\lfloor x^{400}\rfloor=\lfloor\kappa^{400}x'^{400}\rfloor\le\lfloor x'^{401}\rfloor,\qquad \exp(x'^\varepsilon)\le\exp(x^\varepsilon),
\tag{III.255}
$$

于是 (III.254) 在 $x'$ 处给出 $\mathrm{VVle}(E,\lfloor x^{400}\rfloor,\sqrt{b})$，其中 $b=\exp(x^\varepsilon)$，这由 VVle.mono 得到。这就是记录 WinDatum 的域界（TwistForm.lean:25）。对 $x'$ 的窗口 $[Y,Y^2]$ 变成对 $x$ 的窗口 $[Z,Z^2]$，其中 $Z=\kappa Y$；这里用到 $\kappa^3\le Y$。所以第二部 §6.8 的评注——源在略有不同的尺度下陈述了 $x^{401}$ 以下扭曲的界——是准确的。

构造中扭曲的个数（Lean：R.t）并非自由参数。条件 RankVal（PairRowIffQdRows.lean:28–32）由其余参数的一个方程确定它，而 eventually_rank_le_row_of_lt_one_div_fiftytwo 证明对 $x\ge2^{100}$ 它至多为 $x^{400}$。定理 supplyQfAdm0f 于是再次应用 VVle.mono。构造的族以形式 HypV 接收结果：对大的 $x$，$\mathrm{VVle}(E,t,\sqrt{b})$ 对其域 $E$ 与扭曲数 $t$ 成立（DivInNOfHypV.lean:10）。本段与前一段所提及的声明，都在最终定理所依赖之列。

<!-- p.147 -->

### 2. 从长度到格的指标（From lengths to indices of lattices）

**引理 G1 (Lemma G1)。** (i) 设 $T$ 是有限阿贝尔群，$h_\ell$ 是其 $\ell$ 准素部分作为 $\mathbb{Z}_\ell$-模的长度。则 $\log|T|=\sum_\ell h_\ell\log\ell$。(ii) 设 $O$ 是 $\mathbb{Q}_\ell$ 的有限扩张的整数环，分歧指数为 $e_O$、剩余次数为 $f_O$。若 $T$ 是有限长的 $O$-模，则 $\operatorname{length}_{\mathbb{Z}_\ell}T=f_O\operatorname{length}_O T$ 且 $|T|=\ell^{f_O\operatorname{length}_O T}$。若 $T_0$ 是有限 $\mathbb{Z}_\ell$-模，则 $\operatorname{length}_O(O\otimes_{\mathbb{Z}_\ell}T_0)=e_O\operatorname{length}_{\mathbb{Z}_\ell}T_0$。(iii) 设 $M'\subset M$ 是数域 $K$ 的整数环 $O_K$ 上同秩的格。则 $\log[M:M']=\sum_w \operatorname{length}_{O_{K,w}}((M/M')_w)\log N(w)$，其中和取遍 $K$ 的素数 $w$；这里 $N(w)$ 是范数，下标 $w$ 表示完备化。

*证明。* (i) 长度为 $h$ 的有限 $\mathbb{Z}_\ell$-模有一条子模链，其相邻商为 $\mathbb{Z}/\ell$ 共 $h$ 个，故有 $\ell^h$ 个元素；而 $T$ 是其准素部分之积。(ii) 单 $O$-模是剩余域，有 $\ell^{f_O}$ 个元素，在 $\mathbb{Z}_\ell$ 上的长度为 $f_O$。对 $T_0=\mathbb{Z}/\ell^\epsilon$，模 $O/\ell^\epsilon O$ 的长度为 $e_O\epsilon$，因为 $\ell$ 是极大理想的 $e_O$ 次幂；一般的 $T_0$ 是这类群之积。(iii) 由中国剩余定理，$M/M'$ 是其完备化之积，而 $O_{K,w}$ 上长度为 $h$ 的模有 $N(w)^h$ 个元素。☐

由 (ii)，$\operatorname{length}_O(O\otimes T_0)/e_O$ 不依赖 $O$。Lean 在扩大系数以逐特征处理群特征时使用这一正规化（Chr.nrm：长度除以 $O/\ell O$ 的长度，即 $e_O$；Lean：e0）。

**源中的不等式 (The inequality of the source)。** 该构造有一个系数域，即一个我们此处称为 $K$ 的数域（Lean：LL），并且对链中每个编号为 $j=1,\dots,m$ 的映射、以及 $K$ 的每个素数 $w$，有一个有理数 $\eta_j(w)\ge0$（Lean：etaJ）。若在 $w$ 处选定的特征扭曲不是基础那个，则称素数 $w$ 是*扭曲的 (twisted)*（Lean：$\mu_w\ne\mu_0$）。令

$$
H_j=\sum_{w\ \text{twisted}}\frac{\log N(w)}{[K:\mathbb{Q}]}\,e(w)\,\eta_j(w),
\tag{III.256}
$$

其中 $e(w)$ 是 $w$ 在 $\mathbb{Q}$ 上的分歧指数，而和取遍一个有限集（Lean：etaSum，GlobalTheoremInputs.lean:36）。和只对扭曲的 $w$ 求和。

**关于 $\eta_j(w)$ 的含义已知的部分 (What is known about the meaning of $\eta_j(w)$)。** (III.256) 中的数 $\eta_j(w)$ 是最终定理的数据记录的字段 etaJ（DataRows.lean:162）。源中还有一个同名的数，用于一族格（DefFam.etaJ，LiftLat.lean:147）。对那个数，其含义是清楚的。乘以 $e(w)$，它是在 $w$ 处两个格的商的一个长度：定义是 BlockDat.etaW（LiftLat.lean:116），即两个格 $A$、$A'$ 的 $A/(A\cap A')$ 在 $w$ 处局部化的长度（locLen），而关系 $\eta\cdot e(w)=\texttt{etaW}$ 即 eta_units（LiftLatLemmas.lean:46）。最终定理依赖 etaW、locLen 与 eta_units。此处并未确立：记录的字段 etaJ 在扭曲素数处等于该族的那个数。本节较早的版本为此引用了声明 TieEta（Statement.lean:90）与 etaN_eq_etaJ（CoverAct.lean:108）。根据测试组 G19 的依赖关系计算，两者都在档案中，而最终定理并不依赖二者。所以关于最终定理所用的 $\eta_j(w)$，它们什么也没有确立。缺失的陈述是：对最终定理的数据记录以及每个扭曲的 $w$，$e(w)\eta_j(w)$ 等于 $w$ 处的 etaW，即 $A/(A\cap A')$ 的一个长度。档案中有这种形式的陈述（记录 NumTie 的字段 etaJ，RowSideTie.lean:244，以及定理 etaJ_join）；但最终定理是否依赖它们尚未计算。记录本身只说 $\eta_j(w)$ 是局部数之和（其字段 etaJ_tie）。要决定这个问题，必须阅读 LinkN 的证明（linkN_of_twGood_galoisPreconditions，最终定理依赖它）。在完成之前，下列内容是期望而非本文的陈述：$e(w)\eta_j(w)$ 是 $O_K$ 上两个格之商 $M/M'$ 在 $w$ 处的长度；由引理 G1(iii)，$[K:\mathbb{Q}]H_j$ 是 $\log[M:M']$ 中来自扭曲素数的部分；而 $\eta_j(w)$ 是

<!-- p.148 -->

第二部 §6.8 的格指标的亏量 (defect)。本文没有任何证明用到它。命题 G2 与链只用不等式 LinkN_at。

**LinkN_at**（第 40 行）[引用]。*若 $\sum_\ell\log\ell\sum_{1\le\varepsilon<t}h_{\ell,\varepsilon}$ 收敛，则

$$
H_j\le d_j\Bigl(C(f\,m\,b\,x^{2\varepsilon}+(\log x)^2N_c)+\sum_\ell\log\ell\sum_{1\le\varepsilon<t}h_{\ell,\varepsilon}\Bigr).
\tag{III.257}
$$*

这里 $C$ 是常数，$d_j$ 是一个维数（Lean：dZ0；陈述 SmallLevelRankEq 说 $d_j$ 等于不依赖 $j$ 的数 $D_0$），$f\ge1$ 与 $m\ge1$ 是构造的整数（$m$ 是映射的个数），$N_c\ge0$（Lean：budgetNc）。陈述 LinkN 断言：对族中的所有成员、对大 $x$、以同一个 $C$，(III.257) 成立，并假设 (III.252) 的第一个条件。它在源中得到证明；见 §6(ii)。

**命题 G2 (Proposition G2)**（Lean：divINN_at，DivINNOfHypV.lean:76）。*设 $x>1$，$y=x^\varepsilon$，$b=\exp(y)$，$f,m\ge1$，$N_c\ge0$，$D_0\ge0$，$C$ 为实数，$B_0=f\,m\,b\,y$。假设 $(\log x)^2\le y$，(III.257) 在 $d_j=D_0$ 下成立，且 $V=\sum_\ell\log\ell\sum_{1\le\varepsilon<t}h_{\ell,\varepsilon}\le b$。则

$$
H_j\le D_0\,(|C|+1)\,x^{\varepsilon}\,(B_0+N_c).
\tag{III.258}
$$*

*证明。* 由于 $f\,m\,b\,y^2=yB_0$ 且 $(\log x)^2N_c\le yN_c$，(III.257) 括号中的第一项至多为 $|C|\,y(B_0+N_c)$。由于 $f,m,y\ge1$，有 $V\le b\le B_0\le y(B_0+N_c)$。☐

(III.258) 就是陈述 DivINN_at；它是链的其余部分所用的关于分母的界。定理 G 给出 $V\le\sqrt{b}$，而 $\sqrt{b}\le b$。所以在此步，用 $b$ 作界即可。平方根在其他任何地方都未被用到。在源中，陈述 HypV 只被一个定理使用，即 divINN_of_hypV（其唯一使用在 DesWin.lean:29），而该定理立即由 $\sqrt{b}\le b$（$b\ge1$）把 $\sqrt{b}$ 替换为 $b$。除了这个界，它还从 HypV 取长度的有限性与和的收敛性（vvRecord）。所以定理 G 中若用 $b$ 作界，就足以完成这一步推理。

### 3. 该陈述为何属于 Vandiver 型（Why the statement is of Vandiver type）

设 $\ell$ 为奇数，$j$ 是 $E$ 上的复共轭。它作为对合作用于 $\operatorname{Sha}_\ell(E,e)$，而 Lean 把该群分成 $j=(-1)^\varepsilon$ 的部分与 $j=(-1)^{\varepsilon+1}$ 的部分，长度分别为 $h^+_{\ell,e}$ 与 $h^-_{\ell,e}$；$h_{\ell,e}=h^+_{\ell,e}+h^-_{\ell,e}$（shaLen_eq_add，在那里由线性代数证明）。设 $E$ 在 $\mathbb{Q}$ 上阿贝尔且 $\ell\nmid[E:\mathbb{Q}]$。在经典理论中，该群在把系数扩大到环 $O$ 之后分裂为若干部分，以 $\operatorname{Gal}(E/\mathbb{Q})$ 的 Dirichlet 特征 $\psi$ 为指标；$\psi$ 的部分落在加号部分中，若 $\psi(-1)=(-1)^\varepsilon$，否则落在减号部分中。源并未陈述一个分解。它证明一个不等式（HV.redPrime）：对 $\ell\ne2$ 且 $\ell\nmid[E:\mathbb{Q}]$，

$$
e_O\,h^+_{\ell,e}\le\sum_{\psi(-1)=(-1)^\varepsilon}\operatorname{length}_O(\psi\ \text{对应的群}),
\tag{III.259}
$$

和取遍取值于 $O$ 的 $\operatorname{Gal}(E/\mathbb{Q})$ 的特征 $\psi$。$\psi$ 对应的群定义在 $\mathbb{Q}$ 上，系数被 $\psi$ 扭曲（Lean：Vlen，即 Chr.V' 在水平 $\ell^N$ 处的长度，$N$ 是 $E$ 的导子）。对其他 $\ell$ 有一个带损失项的类似不等式（HV.redAlt1）。对定理 G 的域 $E$，每个奇素数 $\ell$ 都与 $[E:\mathbb{Q}]=4n$ 互素。

由 Poitou 与 Tate 的对偶定理，$\operatorname{Sha}_\ell(E,e)$ 的长度等于 $H^2(G_{E,\ell},\mathbb{Z}_\ell(e+1))\to\prod_{v\in S_\ell}H^2(G_v,\mathbb{Z}_\ell(e+1))$ 的核的长度。该对偶即 [NSW00, §8.6, Thm. 8.6.8]，而包含它的长正合序列是那里的定理 8.6.13；这些编号来自

<!-- p.149 -->

我们读过的那一版（第一版）。定理 8.6.8 在那里是对有限生成模陈述的，定理 8.6.13 是对有限模陈述的。对于此处所用的陈述，系数为 $\mathbb{Q}_\ell/\mathbb{Z}_\ell(-e)$ 与 $\mathbb{Z}_\ell(e+1)$，需要取极限，而这一点我们没有写出。在 Lean 中，这个长度相等就是陈述 PTshaAt（Statement.lean:101）；它在"$\ell\ne2$ 或 $E$ 没有实位"的条件下陈述。对 $e\ge1$，群 $H^2(G_{E,\ell},\mathbb{Z}_\ell(e+1))$ 有限（Soulé [Sou79]，据记忆），而对奇 $\ell$ 同构于 $K_{2e}(O_E)\otimes\mathbb{Z}_\ell$，其中 $K_{2e}$ 是 Quillen 的 $K$-群（Quillen 与 Lichtenbaum 的猜想，是 Voevodsky 与 Rost 定理的推论；据记忆）。取 $E=\mathbb{Q}$。对奇 $e$，$K_{2e}(\mathbb{Z})\otimes\mathbb{Z}_\ell$ 的阶是 $B_{e+1}/(e+1)$ 分子中 $\ell$ 的幂：这是减号部分，由 $\zeta$ 的一个值支配（Mazur 与 Wiles [MW84]，据记忆）。对偶 $e$，该群是加号部分。Vandiver 猜想说 $\ell$ 不整除 $\mathbb{Q}(\zeta_\ell+\zeta_\ell^{-1})$ 的类数。Kurihara [Kur92] 把它与群 $K_{4s}(\mathbb{Z})$（$s\ge1$）的消失联系起来：其命题 3.7 证明了一个方向，其注记 3.11 在彼处所用的 $K$-理论与上同调的比较之下给出了逆命题（比较是由评审者、而非我们做的）。对整群的一个等价还需该比较以及对 2 准素部分的处理。我们不使用等价。§5 的推论 (c) 证明了此处所用的充分蕴含：在 Vandiver 猜想之下，对所有奇 $\ell$ 与所有偶 $e\ge2$，$h_{\ell,e}(\mathbb{Q})=0$。

定理 G 在两个意义上比一个消失性陈述弱：它界的是一个以 $\log\ell$ 加权的和，且界 $\sqrt{b}=\exp(x^\varepsilon/2)$ 非常大。它在一个意义上更强：域是 $E$，次数约为 $4x^{2+8\varepsilon}$，而扭曲可达 $x^{401}$。定理 G 对 $E$ 的加号部分没有断言消失。对域 $\mathbb{Q}$，某些加号部分确实消失：即满足 $(\ell-1)\mid 2e$ 的那些（§5 推论 (b)；这就是源中在 §5 所讨论的识别之下的陈述 PropZ；例如 $\ell=5$，$e=2$），而在 Vandiver 猜想之下则全都消失（推论 (c)）。

### 4. 源中证明的结构（The structure of the proof in the source）

下文是通过从 vwin_of_row 向下阅读陈述与连接它们的证明项所得。未阅读那些长证明。文献来源按节首"引用"一段所述来处理：据记忆，除非某定理或某节被点名。

本节的两次依赖关系计算由测试组 G12 与 G19 完成（文件 outputs/depcheckG12.out 与 outputs/depcheckG19.out，位于 zeta-paper_tests/displays/G12 与 G19）。它们给出最终定理所依赖的声明数相同（1 478 198），三条公理也相同。被测试的本节版本印出 133 个 Lean 名字。G12 的运行覆盖其中 89 个：84 个在最终定理所依赖的声明之中，5 个不在。G19 的运行覆盖其余 44 个中的 35 个：33 个在依赖之中，2 个不在。剩下 9 个不是声明名（局部名、记录字段与三条公理）。这 7 个例外是：OneChar、Adm3、Adm2、Sp4In 与 KatoUse 在档案中，但最终定理不依赖它们。它使用变体：用 OneCharU_s（NumberU3US.lean:49）代替 OneChar，并用条件 Adm3U_s 与 Adm2A 代替 Adm3 与 Adm2；以及用 SymplecticFourImageDense 代替 Sp4In。这些变体在 G19 的运行与作者的一次运行中被使用，在 G12 中没有。另两个例外是 TieEta 与 etaN_eq_etaJ；见 §2。本版本首次印出的名字（NumTie、etaJ_join、etaJ_tie、DefFam.etaJ）未被测试。

**顶层 (The top)。** vwin_of_row 接受一个假设 Row0b（WeightsConjBis.lean:69）：*对每个具有复乘的域 $E$，每个 $s\ge1$，每个在 $E$ 上、在相差一个扭曲的意义下共轭自对偶的 $\mathrm{GL}_s$ 的正则代数尖点自守表示 $\pi$，每个 $\ell$ 以及每个

<!-- p.150 -->

同构 $\iota:\overline{\mathbb{Q}}_\ell\simeq\mathbb{C}$，在 $\overline{\mathbb{Q}}_\ell^s$ 上存在 $\operatorname{Gal}(\overline{E}/E)$ 的一个连续半单表示，具有预测的权重以及记录 PropsB（第 54–67 行）中的局部比较。* 该记录这样说。表示是连续且半单的。在非 $\ell$ 之上的素数处，它在一种弱化的意义下（AwayB）与 $\pi$ 比较。对 $E$ 的每个嵌入 $\tau$ 给出一个整数多重集，它等于由 $\pi$ 的无穷小特征算出的多重集；这个相等性，以及在复共轭下的一个对称性，是无条件陈述的。它们规定了该多重集。它们并不断言它就是表示的跳变 (jumps) 的多重集。关于真实跳变的断言在部分 AboveB（第 39–52 行）中。它们是相对于一个局部比较数据（Lean：LocBridge，Pst.Induces）作出的，且只在两种情形下：$\pi$ 的局部分量是球形的（此时表示在该处是晶体且 de Rham 的，跳变即所预测者），以及一个特定的局部情形（条件 TmW 与 Sqf 连同 IsQpBig，或 Tor，连同 mono0；我们没有转录它们）。经典的比较是与 Chenevier 与 Harris [CH13] 引言中陈述的定理，以及与 Caraiani 的局部—整体对应相容性 [Car12]、[Car14, Thm. 1.1]（这些依评审者的报告）；它们建立在 Harris 与 Taylor 以及 Shin 的工作之上（据记忆）。在能声称有一个精确字典之前，必须把两侧的正规化与假设都明确列出。我们没有这样做。在 Lean 中 Row0b 是档案中被证明的一个定理（galoisLocalGlobalStrong_recParameter）。根据依赖关系计算，定理 vwin_of_row 只依赖 Lean 的三条标准公理（propext、Classical.choice、Quot.sound）。所以在此路线上，除 Row0b 外没有任何陈述被留作假设。

此路线上所有其他名为"文献"的输入，都是档案中被证明的定理。它们经由八个结构传递，这些结构的字段是假设。每个结构由一个项构造，如下。

(1) OpenImageCondition：一个字段 Row0b，在 vwin_of_row 中填充。该字段从未被读取：最终定理所依赖的声明不含对此结构的投影，也不含对它的分情形讨论。在其文件中有 62 个定理把它作为参数并忽略它。

(2) LiteratureRankNHypothesis：四个字段（局部、自守、上同调、复乘），由接下来的四个结构填充。最后一个字段未被读取。

(3) LitLocAlt：18 个字段，由项 local_inputs_from_literature 填充，每个字段由档案的一个定理填充；其中 11 个被读取。

(4) LiteratureAutomorphyHypothesis：15 个字段；13 个由档案的定理填充，一个由定理 baseChangeN 填充，一个由假设 Row0b 填充；其中 10 个被读取。

(5) LitCoh：12 个字段，由 galois_cohomology_from_literature 填充；全部被读取。

(6) LiteratureCMHypothesis：11 个字段，由 cm_abelian_inputs_from_literature 填充；一个也不被读取。

(7) HypothesesH'：15 个字段，与其父结构的字段之并；除一个外全部被读取。它由项 published_hypotheses_from_patching_alt 填充。

(8) U3.CohInp：5 个字段，由 Core0.cohInp_alt 填充；全部被读取。

更下方作为参数传入的命题（LemmaK、CountI 至 CountV、CountZ、KatoTwoW、ThmBab、ThmBcFree、PsiBound、FerreroWashington、SymplecticFourImageDense 等），每一个都由最终定理所依赖的一个定理提供。

结构 OpenLiteratureStatements 不在此路线上。它属于最终定理的另一半，那一半证明 LinkN。它有三个字段，三个全部被读取。其中两个由假设 Row0b 填充；它们的名字是 caraianiLocalGlobalDual 与

<!-- p.151 -->

galoisRepOfPolarizedPairLit。第三个由定理 recTExists 填充；其名字是 localLanglandsExists。

**分解 (The decomposition)**（vvle_of_parts，wvin_of_counts）。 (III.252) 中的和被分解为素数 2、对奇 $\ell$ 的减号部分与加号部分。设 $\mathfrak{B}$ 是只依赖特征的一个有限奇素数集（Lean：Bchi）；对 $\zeta$，这些定义给出 $\mathfrak{B}=\{3,7\}$。表中 $N$ 是 $E$ 的导子。

| 情形 | Lean 中的陈述（用经典术语） | 相关已发表工作（据记忆） |
|---|---|---|
| $\ell=2$；以及 $\ell\in\mathfrak{B}$、加号部分 | ThmBab：在窗口上，对 $E$ 上方的 $\ell=2$、以及对 $\ell\in\mathfrak{B}$ 在某个固定域上方的有界层上（层见下文"The window"），$\sum_{\varepsilon<t}h_{\ell,\epsilon}\le\exp(x^{4\varepsilon/5})$ | Ferrero 与 Washington [FW79]（$\mu=0$）；$\mathbb{Z}_\ell$-扩张的 Iwasawa 理论；Soulé [Sou03] |
| 减号部分，$\ell$ 为奇数 | ThmBcFree，对 $n\ge4$ 且 $t\ge2$：$\sum_\ell\log\ell\sum_{\varepsilon<t}h^-_{\ell,\epsilon}\le3\,[E:\mathbb{Q}]\,t^2\log(tN)$，外加一项，对应整除源中特征 $\psi$ 的域的次数的奇素数（Lean：M.deg；对 $\zeta$ 无此项）。由 PsiBound：若 $\ell\nmid[E:\mathbb{Q}]$ 且 $\psi(-1)=(-1)^{\epsilon+1}$，则 $\psi$ 的部分的长度至多为 $N\prod_{p\le\varepsilon+2}p\cdot B_{\epsilon+1,\psi}$ 的赋值；假设陈述于表后 | Stickelberger；Mazur 与 Wiles [MW84]；Gauss 和的 Euler 系统（Kolyvagin；Rubin [Rub00, §2.2]） |
| 加号部分，$\ell\notin\mathfrak{B}$，$(\ell-1)\nmid 2e$（情形 I） | CountI，由 OneCharU_s 得到：在表后所述假设下，长度至多为 $2\sum_{\rho\in\mathcal{R}}v_\ell(\operatorname{tr}\rho(\sigma)-\Psi(\sigma)-1-\Psi(\sigma)^{-1})$，$\Psi=\psi\chi_\ell^c$，其中 $\mathcal{R}$ 是某个虚二次域伽罗瓦群的三维表示 $\rho$ 的有限集 | 与 Eisenstein 级的同余（Ribet；Mazur 与 Wiles；Bellaïche 与 Chenevier [BC04]）；模性提升（Taylor 与 Wiles）；Kato [Kat04] |
| 加号部分，$\ell\notin\mathfrak{B}$，$(\ell-1)\nmid 2e$，$\psi=1$（情形 Z） | PropZ：对 $\ell\ge5$ 与偶 $e\ge2$，$\mathbb{Q}$ 上的群消失 | $\mathbb{Q}$ 与 $\mathbb{Q}(\sqrt{\ell})$ 的类数；见 §5 推论 (b) 以及彼处所讨论的识别 |
| 加号部分，其余的、$(\ell-1)\nmid 2e$ 的 $\psi$（情形 II、III） | CountII、CountIII：长度乘以 $\log\ell$ 至多为 $(\ell Ne)^e$；来自关于 $\mathrm{GSp}_4$ 上自守形式的一个陈述（SymplecticFourImageDense）。对 $\zeta$，情形 III 为空 | 未识别 |
| 加号部分，$\ell\in\mathfrak{B}$（情形 II、IV、V） | SumIn：归约到第一行的各层 | 如第一行 |

最后一列列出相关工作。它并不断言 Lean 的陈述是一个已发表的定理；关于那个问题见本节末尾的三张清单。CountV 具有 CountII 的形状，针对情形 V，附加一个我们未转录的条件。

**减号部分那一行，及其假设**（PsiBound，ZeroMemUnrHom.lean:97）[引用]。*设 $E$ 是一个具有复乘的阿贝尔域，$N\ge1$ 是一个水平，带有一个与在单位根上的作用相容的同态 $(\mathbb{Z}/N)^\times\to\operatorname{Gal}(E/\mathbb{Q})$（Lean：IsCycAct）。设 $\ell$ 是满足 $\ell\nmid[E:\mathbb{Q}]$ 的奇素数。设 $O$ 是 $\mathbb{Z}_\ell$ 上的有限离散赋值环，位于 $\mathbb{Q}_\ell$ 的一个代数闭包中，$v_O$ 是其加法赋值，在极大理想的一个生成元上取 1。设 $e\ge1$，$\psi$ 是 $\operatorname{Gal}(E/\mathbb{Q})$ 的一个在 $O^\times$ 中取值、且 $\psi(-1)=(-1)^{\epsilon+1}$ 的特征。*

<!-- p.152 -->

则

$$
\operatorname{length}_O(\psi\ \text{对应的群})\le v_O\Bigl(N\prod_{p\le\varepsilon+2}p\cdot B_{\epsilon+1,\psi}\Bigr),
\tag{III.260}
$$

其中 $B$ 是本原特征的 Bernoulli 数。两侧都以 $O$ 上的长度为单位；在 $\mathbb{Z}_\ell$ 上我们有 $v_O=e_O v_\ell$。所以 PsiBound 是用一个带显式整因子的 Bernoulli 数的赋值来给出一个上同调长度的上界。它并不是对该赋值的界。对 $\psi=1$，域 $E$ 仍是具有复乘的域，故该陈述不适用于 $E=\mathbb{Q}$。要把它用在 $\mathbb{Q}$ 上，需要一次下降，例如从 $\mathbb{Q}(i)$ 上平凡特征的那一部分下降；我们没有这样做。Rubin [Rub00, §2.2] 在显式假设下由 Euler 系统给出一般的界（依评审者的报告）。而专门化成由一个 Bernoulli 数给出的界，此处并未提供。

**情形 I 那一行，及其假设**（OneCharU_s，NumberU3US.lean:49）[引用]。*设 $\mathcal{K}$ 是虚二次域，$\ell$ 是素数，$e$ 是整数，$N$ 是水平，$\psi$ 是模 $N$、取值于系数环的 Dirichlet 特征。假设记录 GD（Counts.lean:9）中的十二条条件；其中有：$\ell\ne2$；$e\ge1$；$N$ 为偶；$\ell$ 不整除 $\psi$ 的阶；$\ell$ 不整除 $\mathcal{K}$ 的判别式与其类数之积；$\mathcal{K}$ 的判别式与 $N$ 互素；$\psi(-1)=(-1)^\epsilon$；以及 $(\ell-1)\nmid 2e$。固定一个同构 $\iota:\overline{\mathbb{Q}}_\ell\simeq\mathbb{C}$。称 $\operatorname{Gal}(\overline{\mathcal{K}}/\mathcal{K})$ 在 $\overline{\mathbb{Q}}_\ell$ 上的一个三维表示 $\rho$ 为可容许的 (admissible)，若它满足

$$
\texttt{Adm3U\_s}(\iota,e,N,\rho)\qquad\text{或}\qquad \texttt{Adm2A}(\iota,e,N\mid\operatorname{disc}\mathcal{K}|,\rho).
\tag{III.261}
$$

假设与结论中使用同一个 $\iota$、$e$ 与水平。设 $\sigma\in\operatorname{Gal}(\overline{\mathcal{K}}/\mathcal{K})$ 使得对每个可容许的 $\rho$ 都有 $\operatorname{tr}\rho(\sigma)\ne\Psi(\sigma)+1+\Psi(\sigma)^{-1}$。则 $\psi$ 对应的群的长度有限，且存在可容许表示的有限集 $\mathcal{R}$，其中任意两个都不同构，使得正规化长度至多为 $2\sum_{\rho\in\mathcal{R}}v_\ell(\operatorname{tr}\rho(\sigma)-\Psi(\sigma)-1-\Psi(\sigma)^{-1})$。对 $\sigma$ 的条件使和的每一项都有限。对于形状相同的陈述 OneChar，条件 Adm3 与 Adm2 在经典术语下表示：$\rho$ 不可约、自守、共轭自对偶，权重为 $(e,0,-e)$；或 $\rho=W\oplus1$，其中 $W$ 对应一个权为 $2e+1$ 的新形式。Adm3U_s 与 Adm2A 是否在实质上有别于它们，未经考察。Bellaïche 与 Chenevier [BC04, Thm. 1.1] 对其特征在一个 Selmer 群中构造了一个扩张（依评审者的报告）。这体现了同余方法。而关于长度的一个一致上界则是进一步的事情。

**进一步的输入，全都在档案中得到证明。** LemmaK（LemmaK.lean:13）：*对每个素数 $\ell$，每个含 $\ell$ 次单位根（若 $\ell=2$ 则为四次单位根）的全复域 $L$，以及每个 $e\ge1$，群 $H^2(G_{L,\ell},\mathbb{Z}_\ell(e+1))$ 有限，且其阶的对数至多为 $\exp\bigl((2[L:\mathbb{Q}])^C\log(2|\operatorname{disc}L|)\bigr)$。* 所以 LemmaK 界住了整个群，对每个 $\ell$ 都成立，而且包括 $\ell=2$。有限性归功于 Soulé（[Sou79]，据记忆）。远离小素数的一个定量界在 [Sou03] 中：其定理 2 丢弃小素数处的挠，定理 3 只在乘积中对素数 $p\ge4n'-1$、$p\ge[L:\mathbb{Q}]+2$ 界住群 $H^2(O_L[1/p],\mathbb{Z}_p(n'))$。这里 $n'$ 是扭曲，Soulé 把它写作 $n$；它不是本节的 $n$。[Sou03] 的这两条陈述是由评审者、而非我们与文章核对的。我们未能确认 LemmaK 在其完整小素数范围内有已发表的估计。Lean 中 LemmaK 的证明引用了关于 $\mathrm{GL}_4(O_L)$ 同调秩的一个陈述（B0dd；Borel 定理）。FerreroWashington：对含那些单位根的阿贝尔域 $L$，$L(\zeta_{\ell^r})$ 的类群的 $\ell$-秩独立于 $r$ 而有界；它在档案中得到证明。在分圆 $\mathbb{Z}_\ell$-塔中，类群的有界 $\ell$-秩等价于 $\mu=0$ [Was82, Prop. 13.23]（第一版，第 284 页）；所以这就是 [FW79] 的定理（据记忆）中带有界秩的形式。Poitou 与 Tate 的定理、Tate 的局部对偶与 Euler 特征、Greenberg 与 Wiles 的公式，以及局部定理

<!-- p.153 -->

（Bloch 与 Kato 的）都汇集在结构 LitCoh 中。KatoTwoW（KatoTwoW.lean:10–14):*设 $W$ 是 $\operatorname{Gal}(\overline{\mathbb{Q}}/\mathbb{Q})$ 在 $\overline{\mathbb{Q}}_\ell$ 上的一个二维表示，$\theta$ 是一个特征，使得 $W$ 被 $\chi_\ell^c$ 扭曲后对应一个权为 $2e+1$ 的新形式（附着假设），并假设源的假设 Used 与 WitAQ，我们未转录它们。则 Bloch 与 Kato 的两个有理 Selmer 空间——$W$ 的与 $W\otimes\theta$ 的——消失：取值于 $\overline{\mathbb{Q}}_\ell$ 上的向量空间、满足局部条件的每个上闭链都是上边缘。* Kato [Kat04, §14.1 与 Thm. 14.2(1)] 证明：除中心临界点外，在这些临界扭曲处离散 Selmer 群有限（依评审者的报告）。这两条陈述属于不同种类：Lean 的陈述是关于向量空间的，它界不住任何整长度。在我们的理解中，相关的点是 $s=e+1$，位于临界带边缘。

**窗口 (The window)。** 陈述 ABound（SecondBound.lean:19–25；第 25 行是其第二个条件）对此作了解释。设 $\ell=2$ 或 $\ell\in\mathfrak{B}$，设 $L_0$ 是一个固定基域，$R\ge0$ 是整数。令

$$
j_0=3+\lfloor\log_2\max(1,R)\rfloor.
\tag{III.262}
$$

（Lean：jZero；Lean 的对数在 $R=0$ 处为 0。）ABound 的第一个条件说：存在整数 $c_0\ge0$，使得 $L_0$ 含一个 $\ell^{c_0}$ 阶本原单位根；存在整数 $R'$，$0\le R'\le R$；以及一个含 $\mathbb{Q}_\ell$ 的域中的点 $s_1,\dots,s_{R'}$，该域带有一个延拓 $\mathbb{Q}_\ell$ 上绝对值的非阿基米德绝对值 $|\cdot|_\ell$；并具有如下性质。我们称这些 $s_i$ 为*例外中心 (exceptional centres)*。设 $e\ge1$，$\vartheta\ge0$ 为整数，且 $L_1$ 是 Lean 意义下（IsLayer，StmtFields.lean:47）$L_0$ 上次数为 $\ell^\vartheta$ 的一个层：即对某个 $k\ge0$ 有数域 $L_1=L_0(\zeta_{p^k})$，且 $[L_1:L_0]=\ell^\vartheta$。设 $h_{\ell,e}$ 是域 $L_1$ 的长度 (III.251)。则对每个整数 $\varrho\ge0$，

$$
h_{\ell,e}\le R'\bigl(\max(\vartheta,j_0)+c_0+\varrho\bigr)\qquad\text{只要 } |s_i-e|_\ell\ge\ell^{-\varrho}\ \text{对所有 } i \text{ 成立}.
\tag{III.263}
$$

若 $L_0$ 含 $\ell$ 次单位根（若 $\ell=2$ 则为四次单位根），则此意义下的一个层就是 $L_0$ 在其分圆 $\mathbb{Z}_\ell$-扩张中的次数为 $\ell^\vartheta$ 的域；在所用的 TwoIn 与 FixedIn 中就是这种情形。陈述 ABound 本身并不假设它，因为 $c_0$ 可能为 0。没有它，一个层未必落在分圆 $\mathbb{Z}_\ell$-扩张中：对 $\ell=2$ 与 $L_0=\mathbb{Q}$，域 $\mathbb{Q}(i)$ 是一个 $\vartheta=1$ 的层，而它不在 $\mathbb{Q}$ 的分圆 $\mathbb{Z}_2$-扩张中。第二个条件（SecondBound）把一个次数为 $\ell^\vartheta$ 的层与一个次数为 $\ell^{\vartheta'}$ 的层作比较，带有一个损失 $R\cdot\max(\vartheta-j_0,0)$；我们不转录它。由 (III.263)，除非 $e$ 在 $\ell$-进意义下非常接近至多 $R$ 个例外中心之一，长度都很小。该陈述由 $e$ 到各中心的距离来定义其结论。它并不说明这些中心是什么。Iwasawa 理论在 $\mu=0$ 时给出这种形状的陈述：一个 $\lambda\le R$ 的模，以其特征幂级数的零点充当中心。Lean 的陈述不把这些中心与坐标 $e$ 中的此类零点等同起来，我们在证明中也未核对这一点。对例外的 $e$ 只有 LemmaK 可用，而它只在 $e$ 至多是 $x$ 的一个小幂时有用。窗口是 $x$ 的一个区间，使其中没有例外的 $e$ 落在此小幂与 $x^{401}$ 之间；定理 G 中的数 $J$ 随 $R$ 增长。这一段是我们对陈述 ABound、FirstBound 与 ThmBab 的理解；证明未被阅读。

**此前笔记中的三个断言，与 Lean 陈述相比较。** (1)"减号部分是一个 Stickelberger 指标界。"该陈述是用一个广义 Bernoulli 数的赋值给出的长度界，如表所示；对 $\ell$ 求和后它被 $[E:\mathbb{Q}]\log(16N^{e+2}(e+1)!)$ 界住（PrimeBound）。其证明经由一个互反陈述 (Rec)，由 Poitou 与 Tate 的对偶推出，证明它的文件以 Kolyvagin 的导数构造与 Jacobi 和命名。一个更粗的 Stickelberger 型界（StickBound）只用于 $\ell\nmid[E:\mathbb{Q}]$。(2)"加号部分以 Ribet 的方式使用 $U(3)$ 上的同余。"在陈述 OneCharU_s 的层面，对情形 I 得到确认。该不等式用一个同余数从上界住一个上同调群。Ribet 的方法产生类；这种上界还需要

<!-- p.154 -->

把形变环与一个 Hecke 代数作比较，而 Lean 点出了这类输入（adjoint_lifting_of_cohomology、published_hypotheses_from_patching_alt）。(3)"需要棱柱 $F$-晶体，是因为 2 处的局部域次数无界。"档案含陈述 BhattScholzeIntegral：*$\mathbb{Q}_\ell$ 的任何有限扩张的伽罗瓦群的晶体表示中的每个格，都来自一个棱柱 $F$-晶体。* Bhatt 与 Scholze [BS23, Thms. 1.2 与 5.6] 给出棱柱 $F$-晶体与有理化为晶体的有限自由 $\mathbb{Z}_p$-格之间的等价（依评审者的报告）。根据依赖关系计算，它属于证明 LinkN 的那一半，而不属于定理 G 的证明。$E$ 在 2 之上的一个素数处的完备化有分歧指数 $n$ 与剩余次数 2，故其次数 $2n$ 无界；Fontaine 与 Laffaille 的理论需要非分歧域与小权重。所以该断言与这些陈述一致。而该结果是否*必需*，无法从陈述中直接读出。

### 5. 最简单的情形：域 $\mathbb{Q}$ 与 $\mathbb{Q}(i)$（The simplest case: the field $\mathbb{Q}$, and $\mathbb{Q}(i)$）

本小节是一个例示。源并未使用它。设 $\ell$ 是奇素数。设 $A$ 是 $\mathbb{Q}(\zeta_\ell)$ 的类群的 $\ell$ 准素部分，$\Pi=\operatorname{Gal}(\mathbb{Q}(\zeta_\ell)/\mathbb{Q})$，$\omega:\Pi\to\mathbb{Z}_\ell^\times$ 是满足：当 $\sigma\zeta_\ell=\zeta_\ell^\alpha$ 时 $\omega(\sigma)\equiv\alpha\pmod\ell$ 的特征，$A^{(i)}$ 是 $A$ 中使 $\Pi$ 通过 $\omega^i$ 作用的子群。对 [Was82] 的引用指我们查阅过的第一版；在那里 $A^{(i)}$ 写作 $A_i$。

**命题 G3 (Proposition G3)。** *设 $e\ne0$。若对 $i\equiv-e\pmod{\ell-1}$ 有 $A^{(i)}=0$，则 $\operatorname{Sha}_\ell(\mathbb{Q},e)=0$。*

*证明。* 设 $F_\infty$ 是 $\mathbb{Q}$ 上由所有 $\ell$ 幂次单位根生成的域，$H_\infty\subset G_{\mathbb{Q},\ell}$ 是固定 $F_\infty$ 的子群；则 $\chi_\ell$ 把 $G_{\mathbb{Q},\ell}/H_\infty$ 与 $\mathbb{Z}_\ell^\times$ 等同，且 $H_\infty$ 平凡地作用在 $W_e$ 上。膨胀与限制的序列读作

$$
0\to H^1(\mathbb{Z}_\ell^\times,W_e)\to H^1(G_{\mathbb{Q},\ell},W_e)\to\operatorname{Hom}(H_\infty,W_e).
\tag{III.264}
$$

群 $\mathbb{Z}_\ell^\times$ 有拓扑生成元 $\gamma_0$，故 $H^1(\mathbb{Z}_\ell^\times,W_e)=W_e/(\gamma_0^\epsilon-1)W_e$。它为 0：$\gamma_0^\epsilon-1$ 是 $\mathbb{Z}_\ell$ 的非零元，而 $\mathbb{Q}_\ell/\mathbb{Z}_\ell$ 可除。所以 $\operatorname{Sha}_\ell(\mathbb{Q},e)$ 中的一个类 $z$ 由其限制 $\phi:H_\infty\to W_e$ 确定，$\phi$ 是连续同态，满足对 $\sigma\in G_{\mathbb{Q},\ell}$、$\sigma'\in H_\infty$ 有 $\phi(\sigma\sigma'^{-1})=\chi_\ell(\sigma)^{-\epsilon}\phi(\sigma')$。由于 $z$ 在 $\ell$ 处的一个分解群 $G_\ell$ 上平凡，$\phi$ 在 $G_\ell\cap H_\infty$ 上为零，并由最后的公式在其共轭上为零。特别地 $\phi$ 在 $\ell$ 之上的素数处非分歧；由 $G_{\mathbb{Q},\ell}$ 的定义它在其他地方也非分歧。所以 $\phi$ 通过 $X_\infty$ 分解，$X_\infty$ 是 $F_\infty$ 上使 $F_\infty$ 的 $\ell$ 幂次非分歧阿贝尔扩张最大者的伽罗瓦群。限制到 $\Pi\subset\mathbb{Z}_\ell^\times$，该公式说 $\phi(\varpi\cdot z')=\omega(\varpi)^{-\epsilon}\phi(z')$，所以 $\phi$ 通过 $X_\infty^{(i)}$ 分解，其中 $\Pi$ 通过 $\omega^i$、$i\equiv-e$ 作用。设 $\Gamma=\operatorname{Gal}(F_\infty/\mathbb{Q}(\zeta_\ell))$，生成元为 $\gamma$。$\mathbb{Q}(\zeta_\ell)$ 的一个素数在 $F_\infty$ 中分歧，且完全分歧；因此 $X_\infty/(\gamma-1)X_\infty\cong A$ [Was82, Prop. 13.22，在最底层]。命题并未断言该同构与 $\Pi$ 交换。设 $H$ 是 $\mathbb{Q}(\zeta_\ell)$ 的 $\ell$ 幂次最大非分歧阿贝尔扩张。该同构是限制映射 $X_\infty\to\operatorname{Gal}(H/\mathbb{Q}(\zeta_\ell))$（其核为 $(\gamma-1)X_\infty$）与 Artin 映射 $A\to\operatorname{Gal}(H/\mathbb{Q}(\zeta_\ell))$ 之逆的复合。$\operatorname{Gal}(F_\infty/\mathbb{Q})=\mathbb{Z}_\ell^\times$ 的一个元素 $\varpi$ 通过用 $\varpi$ 的一个提升作共轭来作用在两个伽罗瓦群上，而限制与之交换。Artin 映射把 $\varpi\mathfrak{a}$ 送到 $\mathfrak{a}$ 的像经 $\varpi$ 共轭之后的元素。所以 $X_\infty^{(i)}/(\gamma-1)=A^{(i)}=0$，且由紧 $\mathbb{Z}_\ell[[\Gamma]]$-模上的 Nakayama 引理有 $X_\infty^{(i)}=0$ [Was82, Lemma 13.16]。于是 $\phi=0$。☐

**引理 G4 (Lemma G4)。** *对每个素数 $\ell$，$\mathbb{Q}(\sqrt{\ell})$ 的类数小于 $\ell$。*

*证明。* 令 $F=\mathbb{Q}(\sqrt{\ell})$，$h$ 为其类数。设 $\mathfrak{d}$ 是 $F$ 的判别式：若 $\ell\equiv1\pmod 4$ 则 $\mathfrak{d}=\ell$，若 $\ell\equiv3\pmod 4$ 则 $\mathfrak{d}=4\ell$，若 $\ell=2$ 则 $\mathfrak{d}=8$。在每种情形下 $\tfrac12\sqrt{\mathfrak{d}}\le\sqrt{\ell}$。对 $\alpha\in F$ 记 $\alpha'$ 为其共轭，$N(\mathfrak{a})$ 为一个理想的范数。

*Minkowski 界：$F$ 的每个理想类都含一个范数至多为 $\tfrac12\sqrt{\mathfrak{d}}$ 的整理想。* 这就是 [Neu99, Ch. I, §6, Exercise 3] 中关于两个实位的二次域的情形。它在彼处是一道习题，
