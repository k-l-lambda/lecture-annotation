# III.9 伽罗瓦上同调的界（The bound for Galois cohomology）



<!-- p.144 -->

本节关注第二部 §6.8（第一部 §I.7，"分母"）中的界 (II.46)：对域 $E$ 的某些伽罗瓦上同调群的长度的一个界，公告 [Alp20] 称之为 Vandiver 猜想的一种弱化。这是证明中用到最多解析数论之外数学的部分，此处不给出它的证明。本节精确地陈述它，说明它如何使用，描述其在 Lean 开发中证明的结构以及每一步对应的已发表定理，并演算最简单的情形。

*可直接证明者。* **引理 G1 (Lemma G1)**（长度、阶与指标）；**命题 G2 (Proposition G2)**（在源的 LinkN_at 不等式之下，该界如何给出分母的估计）。

*由我们查阅过的书中的定理证明者。* **命题 G3 (Proposition G3)**：对域 $\mathbb{Q}$，当类群消失时这些群也消失；其偶扭曲（Herbrand 定理）、$(\ell-1)\mid 2c$ 的扭曲，以及 Vandiver 猜想之下的扭曲都有相应推论。所用定理来自 Washington 的书 [Was82]；其陈述与编号已在一份第一版副本中核对过。**引理 G4 (Lemma G4)**：$\mathbb{Q}(\sqrt{\ell})$ 的类数小于 $\ell$；它由 Minkowski 关于格点的定理证明 [Neu99, Ch. I, (4.4)]。§5 的数值陈述是精确计算的。

*由类域论的标准陈述证明者。* §5 末尾 $\operatorname{Sha}_5(\mathbb{Q}(i),4)$ 的消失。这是关于一个域和这一个扭曲的证明。

*取自源而未加证明者。* **定理 G (Theorem G)**（界本身，Lean：VWinAt，针对平凡特征）；不等式 LinkN_at；以及 §4 的每一条陈述。

*引用 (Citations)。* 分三类。(1) 书 [Was82]、[Neu99] 与 [NSW00] 读的是本地副本（[Was82] 与 [NSW00] 读的是第一版）；测试组 G19 把其中引用的每条陈述与其页面逐条对照。(2) 文章 [Sou03]、[Kat04]、[Kur92]、[BC04]、[Car12]、[Car14]、[CH13]、[BS23] 与书 [Rub00] 我们无法获取。当某条陈述或某一节被提及名称时，其措辞已由一位外部评审者与出版物核对，我们只转述其报告。(3) 其余一切均引自记忆，并标注为如此：[Sou79]，Voevodsky 与 Rost 的定理，[MW84]、[FW79]，Harris 与 Taylor 的工作以及 Shin 的工作，以及 §4 表格的最后一列。





<!-- p.145 -->

本节引入的字母：$\ell$（一个素数，如 §III.5），$e$（扭曲；第二部 §6.8 写作 $a$），$t$（扭曲的个数；在构造中它是 §III.5 写作 $t_0$、§III.4 写作 $t$ 的参数；第二部 §6.8 未为它命名，而写作界 $\lfloor x^{400}\rfloor$），$V_0$，$S_\ell$，$G_{E,\ell}$，$G_v$，$W_e$，$\operatorname{Sha}_\ell(E,e)$，$h_{\ell,e}$，$h^\pm_{\ell,e}$，$j$（复共轭），$\psi$（一个 Dirichlet 特征），$\mathfrak{B}$，$\eta_j(w)$，$H_j$，$y=x^\varepsilon$，$V$，$e_O$，$f_O$，$\kappa$，$c_\psi$，$x'$；在 §4：$\mathcal{K}$，$\mathcal{R}$，$R$，$R'$，$c_0$，$\vartheta$，$\varrho$；在 §5：$A$，$A^{(i)}$，$X_\infty$，$H_\infty$，$\Gamma$，$\Pi$，$\omega$，$F$，$h$，$\mathfrak{d}$，$\mathfrak{a}$，$\sigma$，$T$，$L$，$j$，$n$，$c$，$\delta$，$\lambda$，$z$，$\phi$，$a_1$，$a_2$，rec，$u$，$\varepsilon$，$\beta$。字母 $x,\varepsilon,b,m,f,q,d,n$ 沿用第一、二部的含义；特别地 $b=\exp(x^\varepsilon)$。

*这些字母是局部的 (The letters are local)。* 本节的字母只具有本节所给出的含义。最容易混淆的冲突如下。$n$ 是使 $[E:\mathbb{Q}]=4n$ 的 2 的幂；§III.5 的 $n$ 取自构造的记录（ord），而 §1 说明框架的阶与定理 G 的 $n$ 有何关系；Soulé 的扭曲在 §4 中写作 $n'$。$t$ 是扭曲的个数，即 §III.5 的 $t_0$；在 §III.5 中字母 $t$ 是一个指标。$e$ 是扭曲；$e(w)$ 与 $e_O$ 是分歧指数（§III.6 的 $e_w$）；$e$ 在这里绝不是自然对数的底。$L_0$ 是一个塔的基域，仅见 §4；系数域（在 §III.6 中是 $L_0$）在这里称为 $K$，而 $\mathcal{K}$ 是一个虚二次域。$\psi$ 是一个 Dirichlet 特征，$\Psi=\psi\chi_\ell^c$ 是一个特征；在 §III.2 中 $\psi(u,\alpha)$ 是对素数幂的一个和，在 §III.4 与 §III.7 中 $\psi$ 与 $\Psi$ 是秩，在 §III.8 中它们是权重与酉映射。$C$ 是 (III.257) 的常数，或 §4 表格中的一个指数；它不是另一节的 $C$，也不是 $c$（一个同态，见 §5）、$c_0$、$c_\psi$ 之一。在节内，有四个字母有两处或更多用途。$T$ 在引理 G1 中是有限群，在引理 G4 中是实数。$N$ 在 §3、§4 中是水平或导子，是素数或理想的范数 $N(w)$、$N(\mathfrak{a})$，以及推论证明中类群的范数映射。$j$ 既给 §2 中链的各个映射编号，又是 §5 中扩张理想的映射。$e=\pm1$ 是 §5 第 4 步中的一个符号；它不是 $\varepsilon$。

## 1. 源中的陈述（The statement in the source）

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

## 2. 从长度到格的指标（From lengths to indices of lattices）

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

## 3. 该陈述为何属于 Vandiver 型（Why the statement is of Vandiver type）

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

## 4. 源中证明的结构（The structure of the proof in the source）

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

## 5. 最简单的情形：域 $\mathbb{Q}$ 与 $\mathbb{Q}(i)$（The simplest case: the field $\mathbb{Q}$, and $\mathbb{Q}(i)$）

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




<!-- p.155 -->

所以我们由正文中的两个陈述 (5.2) 与 (4.4) 给出证明。令 $\mathfrak{a}$ 为一个非零整理想。它在映射 $\alpha \mapsto (\alpha, \alpha')$ 下的像是 $\mathbb{R}^2$ 中的一个格，其余体积为 $\sqrt{\delta}\,N(\mathfrak{a})$ [Neu99, 第 I 章, (5.2)]。对 $T > 0$，集合 $|x| + |y| \le T$ 是凸且对称的，面积为 $2T^2$。Minkowski 格点定理 [Neu99, 第 I 章, (4.4)] 断言：若 $2T^2 > 4\sqrt{\delta}\,N(\mathfrak{a})$，则该集合包含该格的一个非零点。那里的不等式是严格的。（紧集情形的等号情形是同书 §4 习题 2 的最后一句，未加证明；我们不用它。）取 $T^2 = 2\sqrt{\delta}\,N(\mathfrak{a})$。对每个 $T' > T$，该定理给出一个非零格点满足 $|x| + |y| \le T'$。该格中满足 $|x| + |y| \le 2T$ 的点只有有限多个。于是其中某个非零点可服务于一列递减趋于 $T$ 的数 $T'$。我们便得到 $\alpha \in \mathfrak{a}$，$\alpha \neq 0$，满足 $|\alpha| + |\alpha'| \le T$，从而

$$|\alpha\alpha'| \;\le\; \tfrac14\big(|\alpha| + |\alpha'|\big)^2 \;\le\; \tfrac14 T^2 \;=\; \tfrac12\sqrt{\delta}\,N(\mathfrak{a}). \tag{III.265}$$

现在给定一个理想类，并令 $\mathfrak{a}$ 为逆类中的一个整理想。理想 $(\alpha)\mathfrak{a}^{-1}$ 是整的，因为 $\alpha \in \mathfrak{a}$。它落在给定的类中，其范数为 $|\alpha\alpha'|/N(\mathfrak{a}) \le \tfrac12\sqrt{\delta}$。

*计数 (Counting)：* 对 $j \ge 1$，$F$ 的范数为 $j$ 的整理想的个数至多为 $j$。范数为 $j$ 的理想以唯一的方式写成乘积：对整除 $j$ 的每个素数 $\mathfrak{p}$，取范数为 $p$ 在 $j$ 中的幂的那些理想之积。于是令 $j = p^k$。若 $p$ 分裂，$(p) = \mathfrak{p}\mathfrak{p}'$，范数为 $p^k$ 的理想是 $k+1$ 个理想 $\mathfrak{p}^{k_1}\mathfrak{p}'^{k_2}$，其中 $k_1 + k_2 = k$。若 $p$ 是惰性的，$k$ 为偶数时恰有一个这样的理想，$k$ 为奇数时没有。若 $p$ 分歧，$(p) = \mathfrak{p}^2$，恰有一个，即 $\mathfrak{p}^k$。每种情形下个数至多为 $k+1$，即 $p^k$ 的因子个数。因此范数为 $j$ 的理想的个数至多为 $j$ 的正因子个数，而后者至多为 $j$。

*结论 (Conclusion)。* 每个理想类都含有范数 $j \le \tfrac12\sqrt{\delta} \le \sqrt{\ell}$ 的整理想。满足 $1 \le j \le \sqrt{\ell}$ 的整数 $j$ 之和至多为 $\tfrac12\sqrt{\ell}(\sqrt{\ell}+1)$。故

$$h \;\le\; \sum_{1 \le j \le \sqrt{\ell}} j \;\le\; \frac{\sqrt{\ell}(\sqrt{\ell}+1)}{2} \;=\; \frac{\ell+\sqrt{\ell}}{2} \;<\; \ell, \tag{III.266}$$

因为当 $\ell > 1$ 时 $\sqrt{\ell} < \ell$。这对每个素数 $\ell$ 成立，包括 2 与 3。$\square$

*数值检验 (Numerical check)。* 测试组 G12 用既约形式的循环（脚本 `t04_classno.py`，位于 `zeta-paper_tests/displays/G12`）计算了全部 17,984 个素数 $\ell < 2\cdot 10^5$ 对应的 $\mathbb{Q}(\sqrt{\ell})$ 的类数：每种情形都有 $h < \sqrt{\ell}$。测试组 G19 用 PARI 复现了这一点（最大类数为 153，在 $\ell = 176401$ 处；PARI 的值未经认证），并对 9592 个素数 $\ell < 10^5$ 检验了证明中的每一个不等式。

*推论 (Corollaries)。* (a) 设 $e \ge 1$ 为奇数。若 $\ell$ 不整除 $B_{e+1}/(e+1)$ 的分子，则 $\mathrm{Sha}(\mathbb{Q}, e) = 0$。(b) 设 $e \ge 2$ 为偶数且 $(\ell-1) \mid 2e$。则 $\mathrm{Sha}(\mathbb{Q}, e) = 0$。(c) 设 $e \ge 2$ 为偶数。若 $\ell$ 不整除 $\mathbb{Q}(\zeta_\ell + \zeta_\ell^{-1})$ 的类数，则 $\mathrm{Sha}(\mathbb{Q}, e) = 0$。

*证明 (Proof)。* 我们用到如下事实：若 $F \subset \mathbb{Q}(\zeta_\ell)$ 是子域，则 $F$ 的类群的 $\ell$-部分恰是 $A$ 中被 $\mathrm{Gal}(\mathbb{Q}(\zeta_\ell)/F)$ 固定的部分。事实上，本证明中记 $L = \mathbb{Q}(\zeta_\ell)$，令 $j: \mathrm{Cl}(F) \to \mathrm{Cl}(L)$ 为扩张理想所得的映射，$N: \mathrm{Cl}(L) \to \mathrm{Cl}(F)$ 为范映射。则

$$N \circ j = [L : F] \ \text{在 } \mathrm{Cl}(F) \text{ 上}, \qquad j \circ N = \sum_{\sigma \in \mathrm{Gal}(L/F)} \sigma \ \text{在 } \mathrm{Cl}(L) \text{ 上}. \tag{III.267}$$

次数 $[L : F]$ 与 $\ell$ 互素。由第一个恒等式，$j$ 在 $\ell$-部分上是单射。由第二个恒等式，被 $\mathrm{Gal}(L/F)$ 固定的 $A$ 中的类 $z$ 满足 $j(N(z)) = [L:F]\,z$，故它落在 $j$ 的像中；而 $j$ 的像被 $\mathrm{Gal}(L/F)$ 固定。(a) 此处 $i \equiv -e$ 为奇数。若 $(\ell-1) \mid (e+1)$，则 $i \equiv 1$ 且 $A^{(i)} = 0$ [Was82, 命题 6.16]。否则取 $3 \le i \le \ell-2$。由 Herbrand 定理 [Was82, 定理 6.17]，除非 $\ell \mid B_{\ell-i}$，否则 $A^{(i)} = 0$；而由 Kummer 同余 [Was82,





<!-- p.156 -->

推论 5.14]，因为 $\ell - i \equiv e + 1 \neq 0 \pmod{\ell - 1}$。(b) 若 $(\ell-1) \mid e$，则 $i \equiv 0$，而 $A^{(0)}$ 是 $\mathbb{Q}$ 的类群的 $\ell$-部分，由上述事实它为零。否则 $(\ell-1)/2$ 整除 $e$ 且为偶数，于是 $\ell \equiv 1 \pmod 4$ 且 $i \equiv (\ell-1)/2$。被 $\Pi$ 中的平方固定的 $A$ 的那部分为 $A^{(0)} \oplus A^{(\ell-1)/2}$，而被平方固定的域为 $\mathbb{Q}(\sqrt{\ell})$。于是 $A^{(\ell-1)/2}$ 是 $\mathbb{Q}(\sqrt{\ell})$ 的类群的 $\ell$-部分。它为零，因为类数小于 $\ell$（引理 G4）。(c) 对偶数 $e$，$A^{(i)}$ 落在被复共轭固定的 $A$ 的部分中，即实子域的类群的 $\ell$-部分。$\square$

Kummer 同余，如 (a) 中所用，同样由测试组 G12 做了数值检验：对素数 $5 \le \ell < 200$、$r$ 与 $r'$ 为偶数、$2 \le r \le \ell-3$、$r < r' \le 220$ 且 $r \equiv r' \pmod{\ell-1}$ 的全部 2543 个三元组 $(\ell, r, r')$，有 $B_r/r \equiv B_{r'}/r' \pmod{\ell}$；其中 14 个情形 $\ell$ 整除 $B_r$（脚本 `t03_bernoulli.py`，第 G 部分，位于 `zeta-paper_tests/displays/G12`）。测试组 G19 去掉了条件 $r \le \ell-3$ 而改为要求 $r \not\equiv 0 \pmod{\ell-1}$：同余对这全部 9738 个三元组成立。

*此处证明了什么，以及 Lean 陈述了什么 (What is proved here, and what the Lean states)。* 本小节中的一切都是关于 (III.251) 中的群 $\mathrm{Sha}_\ell(E, e)$ 的。有两个与 Lean 的认同是假定而未证明的。第一个是 §1 的转写：即 $\mathrm{Sha}$ 与 $\mathrm{ShaLen}$ 是 Lean 中的群，以及 (III.251) 的长度。它在定义层面被比较（同一集合 $S_\ell$、同一扭转 $\chi^{-e}$、离散系数 $\mathbb{Q}_\ell/\mathbb{Z}_\ell$、连续上闭链、把限制作用于分解群的核的映射；`shaLen_eq_shaInv` 去掉了这些选择）。在其之下，正文中证明的 $\mathrm{Sha}_5(\mathbb{Q}(i), 4)$ 的消没表明 $\mathrm{ShaLen}$ 对 $\mathbb{Q}(i)$、$\ell = 5$、$e = 4$ 为零。第二个涉及 PropZ，它断言：对 $\ell \ge 5$ 及满足 $(\ell-1) \mid 2e$ 的偶数 $e \ge 2$，数 $\mathrm{Chr.V}$ 的平凡特征为 0。推论 (b) 对 $\ell \ge 5$ 证明了这一陈述，前提是把 $\mathrm{Chr.V}$ 认同为系数被扩大的 $\mathrm{Sha}_\ell(\mathbb{Q}, e)$。在定义层面这是：$\mathrm{Chr.V}$ 是在分解群上以及在所有惯性群上消没的类群的 $\ell$-部分的长度（`ShaFamMono.lean:30-32`）。Lean 的上同调是连续上同调：H1 由把表示限制到子群来定义（`RestrictionMemInvariantH1.lean:35`），而 H1 群是连续上闭链模上边界所得的商（`SeparatedDvrSecondCohomologyMem.lean:42-66`）。把 Lean 的系数以及 Lean 的局部条件与 (III.251) 的系数及局部条件完全认同，这一点未作核对。所以推论 (b) 是对经典陈述的证明，而只有在这一认同之下它才是 PropZ 的证明。源码独立地证明了 PropZ（`X.propZ`）。推论 (a) 由 Herbrand 定理导出，不使用 PsiBound。如 §4 所述，PsiBound 在 $\psi = 1$ 时需要复乘法，因此它只对某个下界的 $\ell$ 给出关于 $\mathbb{Q}$ 的陈述。对 $\mathbb{Q}$，$v_\ell\big(B_{e+1}/(e+1)\big)$（当 $(\ell-1) \nmid (e+1)$ 时）的精确下界是 Mazur 与 Wiles 的定理（[MW84]，凭记忆）。

*域 $\mathbb{Q}(i)$ (The field $\mathbb{Q}(i)$)。* 对奇 $\ell$，$\mathrm{Sha}_\ell(\mathbb{Q}(i), e)$ 是复共轭 $j$ 作用为 $+1$ 的部分与作用为 $-1$ 的部分之和。第一项是 $\mathrm{Sha}_\ell(\mathbb{Q}, e)$，第二项是模 4 的特征 $\chi_4$ 的部分（限制与余限制：此处未证明）。对奇 $e$，第一项是负部，第二项是正部；对偶 $e$ 则相反。负部由 $B_{e+1}$（$e$ 为奇）以及由 $B_{e+1,\chi_4}$（$e$ 为偶）支配，其中 $B_{r,\chi} = f_\chi^{-1}\sum_{a=1}^{f_\chi} \chi(a) B_r(a/f_\chi)$，$f_\chi$ 是导子，而 $B_r(\chi)$ 是 Bernoulli 多项式（Lean：`genB`）。在此求和范围下 $B_{1,1} = +\tfrac12$，与 Lean 中一致。精确计算给出整除 $B_{e+1,\chi}/(e+1)$ 的分子的奇素数：





<!-- p.157 -->

| $e$ | $\chi$ | 奇素因子 | $e$ | $\chi$ | 奇素因子 |
|---|---|---|---|---|---|
| 1, 3, 5, 7, 9 | 1 | 无 | 2 | $\chi_4$ | 无 |
| 11 | 1 | 691 | 4 | $\chi_4$ | 5 |
| 13 | 1 | 无 | 6 | $\chi_4$ | 61 |
| 15 | 1 | 3617 | 8 | $\chi_4$ | $5\cdot 277$ |
| 17 | 1 | 43867 | 10 | $\chi_4$ | $19\cdot 2659$ |
| 19 | 1 | $283\cdot 617$ | 12 | $\chi_4$ | $5\cdot 13\cdot 43\cdot 967$ |
| 21 | 1 | $131\cdot 593$ | 14 | $\chi_4$ | $47\cdot 4241723$ |
| 23 | 1 | $103\cdot 2294797$ | | | |
| 25 | 1 | 657931 | | | |
| 27 | 1 | $9349\cdot 362903$ | | | |
| 29 | 1 | $1721\cdot 1001259881$ | | | |
| 31 | 1 | $37\cdot 683\cdot 305065927$ | | | |

由推论 (a)，当 $e \in \{1, 3, 5, 7, 9, 13\}$ 时对每个奇 $\ell$ 有 $\mathrm{Sha}_\ell(\mathbb{Q}, e) = 0$，而当 $e = 11$ 时对每个奇 $\ell \ne 691$ 成立。承认上述对两部分的描述。则对 $E = \mathbb{Q}(i)$ 及 $t = 10$，和 (III.252) 中的负部没有来自奇 $c$ 的贡献；对偶数 $e \le 8$ 及奇 $\ell$，源码中的陈述 PsiBound 把该贡献界定为 $v_\ell\big(4\prod_{p \le e+2} p \cdot B_{e+1,\chi_4}\big)$。

*一个整除 Bernoulli 数而群为零的素数 (A prime that divides the Bernoulli number while the group is zero)。* 取 $e = 4$ 及 $\ell = 5$。素数 5 整除 $B_{5,\chi_4}/5 = -\tfrac52$。其理由是 Euler 因子。令 $L_5(s, \chi_4\omega)$ 为 $5$-进 $L$-函数。对 $r \equiv 1 \pmod 4$，它在 $1-r$ 处的值为 $-(1-\chi_4(5)5^{r-1})B_{r,\chi_4}/r$ [Was82, 定理 5.11]。在 $r = 1$ 时它为 0，因为 $\chi_4(5) = 1$。它的一切值都是模 5 的整数 [Was82, 推论 5.13]。故对满足 $e \equiv 0 \pmod 4$ 且 $e \ge 4$ 的每个 $e$，5 整除 $B_{e+1,\chi_4}/(e+1)$。与此一致，计算发现在该范围内对满足 $e \equiv 0 \pmod 4$ 且 $e \le 24$ 的每个 $e$ 都有因子 5，而对 $e \equiv 2 \pmod 4$ 在该范围内没有。

群 $\mathrm{Sha}_5(\mathbb{Q}(i), 4)$ 仍然为 0；特别地，$j$ 作用为 $-1$ 的那部分为 0。我们来证明这一点。证明只针对这一单个域与这一扭转，使用局部与整体类域论的标准形式以及一个模 25 的单项计算。令 $E = \mathbb{Q}(i)$，$G = G_{E,5}$，$W = W_4 = \mathbb{Q}_5/\mathbb{Z}_5(-4)$ 且 $\chi = \chi_5$。对子群 $H$，记 $\mathrm{Hom}(H, \mathbb{F}_5)$ 为连续同态。

*第 1 步：不变量 (Step 1: the invariants)。* 素数 5 在 $E$ 中分裂。故 $S_5 = \{v, v'\}$ 且 $E_v = E_{v'} = \mathbb{Q}_5$。特征 $\chi$ 把 $G$ 映入 $\mathbb{Z}_5^{\times}$，因为 $E$ 只在 2 处分歧，而 5 次单位根域的任何真子域都在 5 处分歧。它把 $G_v$、$G_{v'}$ 的每一个映入 $\mathbb{Z}_5^{\times}$，因为 $\mathbb{Q}_5$ 的分圆特征是全射。元素 $w \in W$ 被固定当且仅当对所有 $u \in \mathbb{Z}_5^{\times}$ 有 $(u^{-4}-1)w = 0$。现在对一切 $u$ 有 $u^4 \equiv 1 \pmod{25}$，且 $2^4 - 1 = 15$ 不被 25 整除。所以对 $H = G$、$G_v$ 或 $G_{v'}$，

$$H^0(H, W) = W[5], \tag{III.268}$$

即 5 阶子群，且 $H$ 在其上平凡地作用。我们通过 $\tfrac15 \mapsto 1$ 把 $W[5]$ 与 $\mathbb{F}_5$ 认同。

*第 2 步：连接同态 (Step 2: the connecting homomorphism)。* 序列 $0 \to W[5] \to W \xrightarrow{5} W \to 0$ 对同一个 $H$ 给出正合序列

$$H^0(H, W) \xrightarrow{5} H^0(H, W) \xrightarrow{\delta} \mathrm{Hom}(H, \mathbb{F}_5) \longrightarrow H^1(H, W). \tag{III.269}$$

第一个映射由第 1 步为 0。故 $\mathrm{Hom}(H, \mathbb{F}_5) \to H^1(H, W)$ 的核是 $\delta(W[5])$，一个 5 阶群，由 $c = \delta(\tfrac15)$ 生成。为计算 $c$，把 $\tfrac15$ 提升到 $\tfrac{1}{25} \in W$：$c(g)$ 是类 $g\cdot\tfrac{1}{25} - \tfrac{1}{25} = (\chi(g)^{-4}-1)/25$，即

$$c(g) = \frac{\chi(g)^{-4}-1}{5} \bmod 5. \tag{III.270}$$





<!-- p.158 -->

同一公式对 $G$ 以及对 $G_v$、$G_{v'}$ 成立，故 $c$ 的限制是生成元。对 $u \in \mathbb{Z}_5^{\times}$ 令 $\lambda(u) = (u^4 - 1)/5 \bmod 5$。它只依赖 $u$ 模 25。它是同态 $\mathbb{Z}_5^{\times} \to \mathbb{F}_5$，因为 $(1+5x)(1+5y) \equiv 1 + 5(x+y) \pmod{25}$。且 $c(g) = -\lambda(\chi(g))$，因为 $u^{-4}-1 = -(u^4-1)u^{-4}$ 且 $u^{-4} \equiv 1 \pmod 5$。

*第 3 步：被 5 除尽的类 (Step 3: a class killed by 5)。* 令 $z \in \mathrm{Sha}_5(E, 4)$ 满足 $5z = 0$。由第 2 步的序列延续一项，$z$ 是某个 $\phi \in \mathrm{Hom}(G, \mathbb{F}_5)$ 的像。$z$ 到 $G_v$ 的限制为 0，故 $\phi$ 到 $G_v$ 的限制落在第 2 步所述 $c$ 的核中。对 $v'$ 同样成立。所以存在 $a_1, a_2 \in \mathbb{F}_5$ 使

$$\phi|_{G_v} = a_1\, c|_{G_v}, \qquad \phi|_{G_{v'}} = a_2\, c|_{G_{v'}}. \tag{III.271}$$

*第 4 步：互反律给出 $a_1 = a_2$ (Step 4: reciprocity gives $a_1 = a_2$)。* 令 $\mathrm{rec}$ 为 $\mathbb{Q}_5$ 的类域论的互反映射，从 $\mathbb{Q}_5^{\times}$ 到最大阿贝尔扩张的伽罗瓦群。在其对 5 次幂阶单位根的作用上，$\mathrm{rec}(5)$ 平凡，而 $\mathrm{rec}(u)$ 对 $u \in \mathbb{Z}_5^{\times}$ 作用为 $u^{\epsilon}$，其中 $\epsilon = \pm 1$ 取决于 $\mathrm{rec}$ 的归一化。故在这两个位点中的每一个上，对 $u \in \mathbb{Z}_5^{\times}$ 及整数 $k$，

$$c(\mathrm{rec}(5^k u)) = -\lambda(u^{\epsilon}) = -\epsilon\,\lambda(u). \tag{III.272}$$

整体类域论说：同态 $\phi$ 通过 $G$ 的最大阿贝尔商分解；且对每个 $\beta \in E^{\times}$，$\phi$ 在 $\beta$ 的局部互反映像上的取值对 $E$ 的所有位点 $w$ 求和为 0。取 $\beta = 2 + i$，范数为 5。在有限位点 $w \nmid 5$，$\beta$ 是单位且 $\phi$ 非分歧，故该项为 0。在无限位点该项为 0，因为 $\mathbb{C}^{\times}$ 连通。剩下 $v$ 与 $v'$。它们对应 $\mathbb{Z}_5$ 中 $-1$ 的两个平方根。令 $v$ 为 $\mathbb{Z}_5$ 中满足 $i \equiv 7 \pmod{25}$ 的位点；确实 $7^2 = 49 \equiv -1$。在 $v$ 处，$\beta \equiv 9 \pmod{25}$ 是单位，且

$$9^4 = 6561 \equiv 11 \pmod{25}, \qquad \lambda(9) = 2. \tag{III.273}$$

在 $v'$ 处，$i \equiv -7$ 且 $\beta \equiv -5 \pmod{25}$ 不是单位。写 $\beta = 5/\bar\beta$，其中 $\bar\beta = 2 - i$。在 $v'$ 处，$\bar\beta \equiv 9 \pmod{25}$，故 $\beta = 5u$ 且 $\lambda(u) = -\lambda(9) = -2$。关系为

$$0 = a_1\cdot(-\epsilon)\cdot 2 + a_2\cdot(-\epsilon)\cdot(-2) = -2\epsilon\,(a_1 - a_2) \quad \text{在 } \mathbb{F}_5 \text{ 中}. \tag{III.274}$$

因此 $a_1 = a_2$。（单位 $i$ 不产生条件，这是必须的：$\lambda(7) = 0$，因为 $7^4 \equiv 1 \pmod{25}$。）

*第 5 步：$z = 0$ (Step 5: $z = 0$)。* 同态 $\phi - a_1 c : G \to \mathbb{F}_5$ 在 $G_v$ 与 $G_{v'}$ 上平凡。故它在 5 之上的素数处非分歧。由 $G$ 的定义，它在所有其他素数处也非分歧。域 $E$ 没有实位点。故由 $\phi - a_1 c$ 截出的 $E$ 的扩张是阿贝尔的且处处非分歧。$\mathbb{Q}(i)$ 的类数为 1，故此扩张就是 $E$，且 $\phi = a_1 c$。由 $c$ 在 $H^1(G, W)$ 中的像为 0 知 $z = 0$。

*第 6 步：整个群 (Step 6: the whole group)。* 连续上闭链 $G \to W$ 具有有限像，因为 $G$ 紧而 $W$ 离散。故其值落在被 5 的某个幂除尽的子群中，而该幂除尽它的类。若 $z \neq 0$ 是 $\mathrm{Sha}_5(E, 4)$ 中 5 阶的类，则 $5^{k-1}z$ 将是 $\mathrm{Sha}_5(E, 4)$ 中被 5 除尽的非零类。第 5 步排除了这一点。故 $\mathrm{Sha}_5(\mathbb{Q}(i), 4) = 0$。$\square$

第 4 步的同余由一个脚本重新计算；用元素 $1 + 2i$ 代替 $2 + i$ 得到相同的关系。结果与推论 (b) 一致：若上述对两部分的描述是已知的，则 $j = +1$ 的部分是 $\mathrm{Sha}_5(\mathbb{Q}, 4)$，它为 0，因为 $(5-1) \mid 2\cdot 4$。

*为什么 Bernoulli 数被 5 整除而群为零（凭记忆；此处未证明也未使用）(Why the Bernoulli number is divisible by 5 and the group is 0)。* 由 Poitou 与 Tate 的对偶性，$\mathrm{Sha}_5(E, 4)$ 与 $H^2(G, \mathbb{Z}_5(5)) = \prod_{v \mid 5} H^2(G_v, \mathbb{Z}_5(5))$ 的核对偶；且由 Tate 的局部对偶性与第 1 步，每个局部群的阶为 5。主猜想 [MW84] 的一个推论应给出阶 $5^{v_5(B_{5,\chi_4}/5)} = 5$，对应于





<!-- p.159 -->

$H^2(G, \mathbb{Z}_5(5))$ 中 $j = -1$ 的那部分。故该 Bernoulli 数将度量一个整体群，它单射映射到局部群。我们未将主猜想的这一特殊化与 [MW84] 相比较。上述证明未用到它。$\mathbb{Q}(\zeta_{20})$ 的类数（凭记忆）为 1，这并不能用命题 G3 的方法给出结果：$\mathbb{Q}(\zeta_{20})$ 中位于 5 之上的两个素数都在分圆 $\mathbb{Z}_5$-塔中分歧，故 [Was82, 命题 13.22] 不适用。

对源码归一化的三项检验，针对特征 1、4、8 及 $r \le 42$ 的导子：$B_{r,\chi} \neq 0$ 当且仅当 $\chi(-1) = (-1)^r$（$\chi = 1$、$r = 1$ 除外，此时 $B_{1,1} = \tfrac12$ 取上述归一化）；数 $N\prod_{p \le r+1} p \cdot B_{r,\chi}$ 对 $N \in \{f_\chi, 8\}$ 为整数（$N B_{r,\chi}$ 单独在 42 个情形中也为整数）；其绝对值至多为 $16N^{r+1}r!$（最大比值为 1/32）。对 $1 \le e \le 40$，和 $\sum_\ell v_\ell \log \ell$ 在分子上所有素数上的取值至多为 $2\log\big(16\cdot 4^{e+2}(e+1)!\big)$，即 PrimeBound 对 $\mathbb{Q}(i)$ 给出的界。

*尺度 (Sizes)。* 对定理 G 的域，表中负部之界为 $3\cdot 4n\cdot t^2\log(tN)$，其中 $n \le 2x^{2+8\varepsilon}$ 且 $t \le x^{401}$；$x$ 的一个幂，约为 $x^{401}$。该上界低于 $\sqrt{b} = \exp(x^{\varepsilon}/2)$ 只在 $x$ 很大时成立：对 $\varepsilon = 1/53$，当 $\log x = 742$ 时（脚本中）。这一交叉说明了一个充分尺度，它由一个上界得到。它给出了上同调真正满足定理 G 的尺度上的下界。

## 6. 此处假定，取自源码（Assumed here, from the source）

(i) *定理 G (Theorem G)。* 陈述 `VWin`（`ExistsPageN.lean:49`）。它由 `vwin_of_row` 从 `Row0b` 证明，而 `Row0b` 由 `galoisLocalGlobalStrong_recParamter` 证明。两者都是最终定理所依赖的声明，而 `vwin_of_row` 只依赖三条标准公理。

(ii) *不等式 (III.257) (The inequality (III.257))。* 陈述 `LinkN`。其在源码中的证明位于定理 `final_alt_alt` 与 `linkN_of_twGood_galoisPreconditions` 中。这里只读了陈述。该证明提到了在素数 2 与 3 处的界（`boundAtTwoThree_linked_of_recT`）以及一族"Galois 前置条件"。

(iii) *$d_j = D_0$ 这一事实 (The fact that $d_j = D_0$)（`SmallLevelRankEq`）。* 此处取自源码的清单中*不*包含 $\eta_j(w)$ 的*含义*，因为它未被建立：格定义（`etaW`、`locLen`、`eta_units`）针对的是一族的个数；而声明 `TieEta` 与 `etaN_eq_etaJ` 早先是为该记录的域 `etaJ` 引用的，它们不在最终定理所依赖的声明之中（§2）。$\eta_j(w)$ 与第二部分 §6.8 中格指标之亏格的认同是未决的。此处证明的任何东西都不使用它。

(iv) *数据的认同 (The identification of the data)。* 构造记录中的数 `shaLen` 就是域 $E$ 的 $h_{\ell,e}$（`nd.sha_eq`）；从定理 G 到 `HypV` 的过渡在 §1 中描述：扭转尺度的变换（`winPairs`）、扭转个数的界（`RankVa1` 以及定理 `eventually_rank_le_rpow_of_lt_one_div_fiftytwo`）以及 `supplyOfAdmOf`。读了 `winPairs` 的陈述与证明；其他证明未读。

(v) *§4 表格的每一行 (Every row of the table of §4)*，情形 I 该行的假设，以及其后列出的输入。

**本小节证明了什么，以及它假定了什么 (What this section proves, and what it assumes)。** *此处完全证明：* 引理 G1 与命题 G2。*此处由 [Was82] 的定理证明，并在第一版中核对（命题 6.16 与 13.22，引理 13.16，定理 6.17，推论 5.14）：* 命题 G3 与推论 (a)、(b)、(c)；推论 (b) 还用到引理 G4。命题 13.22 未陈述与 II 的相容性；命题 G3 的证明提供了它。当 $e \equiv 0 \pmod 4$ 时 $B_{e+1,\chi_4}/(e+1)$ 被 5 整除，这





<!-- p.160 -->

由同一本书的定理 5.11 与推论 5.13 得出。*此处由 Minkowski 格点定理证明（[Neu99]，第 I 章，(4.4) 及其严格不等式，以及 (5.2)；副本中已核对）：* 引理 G4。*此处由局部与整体类域论的标准陈述证明（主理想的互反律，$\mathbb{Q}_5$ 上局部互反映射对单位根的作用，以及 $\mathbb{Q}(i)$ 的 Hilbert 类域的平凡性），针对这一单个域与这一扭转：* $\mathrm{Sha}_5(\mathbb{Q}(i), 4) = 0$。*此处未证明：* 按特征对 $\mathrm{Sha}_\ell(\mathbb{Q}(i), e)$ 两部分的描述；关于 $H^2(G_{E,5}, \mathbb{Z}_5(5))$ 的注记，它位于 $\mathbb{Q}(i)$ 的证明之后；§5 中对 Lean 陈述的两个认同；以及 $\eta_j(w)$ 作为一个格商的长度（§2）的含义。*精确计算：* §5 的表格与三项检验。*取自源码：* 定理 G、(III.257)、条目 (i)–(v)。*作为已发表定理引用：* §4 表格最后一列的对应关系，以及 §3 中引用的 Soulé、Voevodsky 与 Rost、Mazur 与 Wiles、Kurihara 的定理。它们凭记忆引用，除非指名了定理或小节；文章中被指名的地方是由一位审稿人比较过的，而不是我们（见本节开头的"引用"）。

**文献中有什么，没有什么 (What is in the literature and what is not)。** 我们把本节中指名取自源码的陈述分为三张表。源码独立地重新证明了它们中的每一个。

(A) *已发表，并注明了出处 (Published, and cited with the place)。* FerreroWashington：[FW79]（凭记忆），以 [Was82, 命题 13.23] 所界的形式。LitCoh 中的对偶定理：Poitou 与 Tate [NSW00, §8.6]；对 Tate 的局部定理，Greenberg 与 Wiles 的公式，以及对 Bloch 与 Kato 局部定理的归属，凭记忆。BhattScholzeIntegral：[BS23, 定理 1.2 与 5.6]（由一位审稿人比较过）。我们未逐字比较 Lean 陈述与已发表的陈述。PropZ 不属于这张表：文中未从任何已发表文献引用它。其经典形式是推论 (b)，在 §5 中由类数证明；而推论 (b) 作为 PropZ 依赖于 §5 中对 $\mathrm{Chr.V}$ 的认同，这一点未完全核对。

(B) *存在已发表的对应物，但它覆盖得更少或未被匹配 (A published counterpart exists, but it covers less or has not been matched)。* PsiBound：以 Bernoulli 数的赋值并带明确整数因子给出的一个上同调长度上界。它对应于 [MW84] 的一个推论（凭记忆）；Euler 系统中的一般界见 [Rub00, §2.2]，而其特殊化未给出。Row0b：一个连续的半单表示，带有预测的权重以及与文献中相应物的局部比较（Probsp；比较 [CH13]、[Car12]、[Car14, 定理 1.1]，其归一化与假设尚待匹配）。KatoTwq：Bloch 与 Kato 的两个有理 Selmer 空间在附着下的消没，使用了 `WitAQ` 假设；Kato [Kat04, §14.1, 定理 14.2(1)] 证明了离散 Selmer 群在临界扭转处除中心那个以外的有限性。LemmaK：Soulé 给出有限性（[Sou79]，凭记忆）以及来自小素数的定量界（[Sou03, 定理 2 与 3]，由一位审稿人比较过）。我们未在 LemmaK 的整个小素数范围内找到已发表的估计。OneCharU_s：同余方法由 [BC04, 定理 1.1] 说明，它构造了一个 Selmer 延拓；其上部界在列表 (C) 中。

(C) *似乎是新的，或未在文献中识别 (Appears to be new, or not identified in the literature)。* 定理 G 本身（Win）；正部的界 CountA、OneCharU_s、PropGK、CountII、CountIII、CountV、SumIn、SumOut；带窗口的一致陈述 ABound、ThmBab；LinkN；GSp$_4$ 上的陈述 SymplecticFourImageDense；以及 LemmaK 在其小素数范围内。它们中的每一个都是最终定理所依赖的档案中的一个定理。其中三个名称在正文中没有解释。SumOut 说：对奇素数 $\ell \notin \mathfrak{B}$ 合在一起，加号部分之和在 $E$ 上以 $\log \ell$ 加权，对满足 $e < t$ 的扭转，至多为 $(Nt)^C$，其层级 $N$ 取自源码。PropGK 说：存在一个非零整数，其对数被 $N(e+1)$ 乘以某个辅助素数 $p$ 的 $\log p$ 所界定（还有一个依赖于轨道的因子），使得对每个 $\ell \ne p$，$\ell$-进赋值之和的两倍在轨道上的特征上界定归一化长度之和。CountV 在 §4 的表格之后描述。对 ThmBab 与 SumIn，§4 表格中与相关工作的条目（Ferrero





<!-- p.161 -->

与 Washington、Iwasawa、Soulé）；那项工作不是这些陈述的对应物。群 $\mathrm{Sha}_\ell(E, e)$、$e \ge 1$（扭伽罗瓦上同调群；它们不是理想类群）的正部之和的上界，按自守形式的一致同余数，在该域与扭转上一致，据我们所知不是一个已发表的定理。本清单中关于新颖性的每个陈述都是初步的：它是在未检索文献的情况下做出的判断，且未经检验。

**尚待完成的事项 (What remains)。**

(i) 完整阅读表格某一行的证明。负部（PsiBound）是自然的第一选择：它只涉及阿贝尔域与 Bernoulli 数。

(ii) 用 $\rho$ 上的假设（`Adm3U_s`、`Adm2A`）以经典术语陈述 OneCharU_s，以将其与 `Adm3` 和 `Adm2` 比较，并找出 PropGK 所产生的非消没整数。

(iii) 识别 GSp$_4$ 各行已发表的对应物。

(iv) 建立 $\eta_j(w)$ 的含义：在 LinkN 的证明（`linkN_of_twGood_galoisPreconditions`）中找到把该域 `etaJ` 的记录与扭转素数处格长度 `etaW` 联系起来的那条陈述，并检查最终定理是否依赖它。声明 `TieEta` 与 `etaN_eq_etaJ` 不起作用：最终定理不依赖它们。在做到这一步之前，$\eta_j(w)$ 与第二部分 §6.8 的格指标之亏格的认同尚未建立。

(v) 核对从三部分到 $\sqrt{b}$（`vwin_of_joint`）的过渡中的常数，并对平凡特征计算 §1 的常数 $c_\psi$。

(vi) 证明按特征对 $\mathrm{Sha}_\ell(\mathbb{Q}(i), e)$ 各部分的描述，并比较 §5 中关于 $H^2(G_{E,5}, \mathbb{Z}_5(5))$ 的注记与 [MW84]。

(vii) 通过下降对 $\mathbb{Q}$ 陈述 PsiBound，并将 Row0b 的归一化与 [CH13, Car12, Car14] 匹配。
