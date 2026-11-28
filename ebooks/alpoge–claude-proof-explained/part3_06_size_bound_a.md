<!-- p.111 -->

以及 L13，以及给定定理 III.3.2 与一个被引估计的引理 L14。对于素数上的和式，这归结为如下几点：该节把和式拆开，并对其中的若干项作界。十一条损失和式的估计及其总界 (III.138) 是引用的；单靠定理 III.3.2 得不到那个界。*由源文献中的陈述证明：* 定理 L4：第 (i) 部分来自 (Val)，第 (iii) 部分来自 (Lat)；第 (ii) 部分两者都不需要。*一个模型：* 命题 L15，其假设 (a) 在源文献中并不成立。*假定：* 第 7 节的条目。该节没有证明任何 theta 核可被任何东西整除：那是 (Val)，它依赖定理 J 与假设 (B)。它没有证明 (M) 的素数一侧。

**余下部分。**

(i) 从定理 J 到结论 1 的通道：框架与标号，第 4 节的词典，$m$ 个映射构成的链，以及定义 $\Lambda^{\mathrm{div}}_\alpha$ 的局部格。然后是 $\mathrm{ad}\,m2$ 到 (Val) 的通道：(Val) 的假设 Tied 与 CutUp（来自 val2A11AtRF），以及域 11b，也就是在不同扭（twist）下比较局部配对。

(ii) 不等式 (III.79) 关于 inertClass 素数的服务轨道（served orbits），它们是在 (G1)–(G3) 意义下的好轨道，带有项 $\mathrm{pr}(p)$、$\mathrm{or}(p)$ 与 $\tau$；关于 $\kappa(Q)$ 的均值的界；以及在 signal 素数处对常数 (III.130) 的比较。

(iii) 格的陈述 (Lat)，以及由 (III.111) 引出 (III.117) 的第 2 节 (a)–(d) 四条陈述。

(iv) (III.138) 背后的素数上的十一个和式，及其总界。

(v) 关于一条记录全部成员的均值-斜率论证；在源文献中，这个论证在命题 L15 的假设 (a) 的位置放了一个条件，并在 (M) 中对各平移（translate）取均值。

## III.7 尺寸界：算术输入（The size bound: the arithmetic inputs）

本节关注从 §III.4 的解析估计到 §III.4 末尾的不等式 (III.75) 的过渡，而 (III.75) 是第二部分 (6.5) 的第一行。在源文献中，这个过渡是一条定理（divClausesR_of），带有一长串假设。

*此处证明的内容。* 第一：一个有限的数值输入清单，以下记作 (S1)–(S8)、(W1)、(W2) 与 (G)，蕴含该不等式，且常数显式（定理 III.7.1）。证明包含：一个关于「经过商而分解的映射」的范数的引理，阿基米德位上的界的平均，以及周期的相消。第二：一个关于周期均值的公式，由域 $E$ 的积分线（integral lines）定义（第 4 小节的命题）。它是从椭圆曲线的经典质量公式（§III.4 的输入 (l2)、(l3)）、从四条关于理想的陈述（其中三条已证、一条引用）以及从关于域 $E$ 的一个事实推导出来的。第三：(W1) 与 (W2) 由 §III.4「逐行」一段的结论，加上取自源文献的三个事实（见输入清单之后的附注）推出。

*此处假定的内容，来自源文献。* 全部输入 (S1)–(S8)、(W1)、(W2)、(G)。对每一项我们都给出其陈述，并说明它属于何种定理。特别地，周期输入 (S4) 是被假定的。第 4 小节的命题并不证明它。(S4) 只有连同另外三条陈述 (P1)–(P3) 才能从该命题推出，这三条列在第 4 小节末尾。(P1) 与 (P3) 取自源文献。(P2) 在第 4 小节中被证明。本节没有任何东西证明构造中的格与映射存在，或具有所述的诸性质。

<!-- p.112 -->

### 1. 记号（Notation）

*本节引入的字母：* $k_d$、$P$、$J$、$U$、$U_0$、$\bar{U}$、$Y$、$\iota$、$\Pi$、$\Phi$、$\varkappa_0$、$\lambda_{j,p}(v)$、$L$、$\mathcal{R}$、$\mathcal{R}_0$、$\mu(\cdot)$、$\mu_{\max}(\cdot)$、$\mu_0$、$H$、$\nu_{\tau ri}$、$H_{jr}$、$\Omega_\tau(v)$、$h_\Pi$、$\Sigma_j(v)$、$r_\nu$、$n_{j\tau}$、$p_j$、$w_{j\tau}$、$\varepsilon_{jr}$、$\partial_{jr}$、$S_c$、$\lambda_0$、$C_0$、$c_e$、$C_h$、$\mathfrak{g}$、$E_{\mathrm{loc}}$、$E_3$、$l_{3,j}$、$l_{6,j}$、$\mathrm{de}$、$\mathrm{la}$、$H_{\max}$、$H_*$、$Q_0$、$\mathcal{U}_1$、$\mathcal{U}_2$、$\varkappa$、$E_1,\dots,E_8$、$E_b$、$L_{\mathrm{pass}}$、$\mathcal{T}$、$\mathfrak{g}_j$、$v_h$、$\beta^*_j(v)$、$\Theta_1(v)$、$\mathrm{cl}_j$、$\mathrm{cl}'_j$、$L_g$、$\lambda_{1,\tau}$、$b_\tau$、$m_\tau$、$m'_\tau$、$e_\Pi$，以及常数 $C_2$、$C_{\mathrm{th}}$、$C_3$、$C_4$、$c_5$、$c_6$、$C_T$、$C_8$、$C_e$、$C_\Pi$、$C_H$；还有第 4 小节中的 $\mathfrak{D}$、$\mathfrak{b}$、$a_0$、$l_\tau$、$M$、$\mathcal{M}$、$M_\tau$、$M^*$、$c$。粗体字母（$\mathbf{u}$、$\mathbf{x}$、$\mathbf{y}$、$\mathbf{e}_\tau$、$\mathbf{a}$、$\mathbf{m}$）表示向量。这些清单只收集在多于一个小节里用到的字母。只在某一条证明、某一条附注、或只在第 5 小节某一段中用到的字母，就在其使用处引入，不列入清单。例如：第 1 步中的 $\Xi$、$s_p$；附注 (1) 中的 $\Delta$、$B$、$\varsigma$、$C_1$；第 4 小节中的 $\Omega$、$z$、$\aleph$；第 5 小节中的 $w_E$、$D_0$、$\mathrm{wt}(y)$、$\mathrm{ram}(y)$。

*保持其在 §III.4 中含义的字母：* $x$、$\varepsilon$、$b$、$a$、$m$、$k$、$f=2n$、$\eta$、$T$、$a_t$、$T$、$\Omega_E$、$\mathrm{rd}_E$、$L_a$、$B_0$、$N_c$、$L_{\mathrm{sc}}$、$h(\cdot)$、$H(\cdot)$、$h_A$、$h_{B,j}$、$h_{X,j}$、$g_0$、$g_1$、$r=k+m-1$、$\varrho$、$L$、$M$、$A_p$、$\Lambda$、$\gamma$、$c_d$、各项 $\mu_{\mathrm{CC}}$、$F_0$，以及 (III.75) 中的常数 $C$；还有 (S2) 中的 $\ell$、$d_0$、$d_1$、$\lambda_1$（各带该位的下标 $\tau$）。*取自 §III.5 的字母：* $N_m$、$t_0$、$w''$、$b'$。

**需要说明的字母。**

- $K$ 是映射的矩阵所定义于其上的数域，如 §III.4「类和上的求和」一段所述。在「参考均方」一段中 §III.4 把 $K$ 也写作 $\mathbb{Q}(\sqrt{-d})$；这里该域是 $k_d$。
- $K_j$（$1\le j\le m$）是链的映射。诸步骤从 1 开始编号，如「逐行」一段与源文献中那样；「类和上的求和」一段则从 0 开始编号。
- $T$ 是**被区分的位**（distinguished places）的集合，$\mathcal{T}$ 是水平（level），如 (III.75) 中那样。$T$ 在 §III.4 中的其它用法（对 $[\theta|0]$ 与对 theta 提升）在此不出现。在 §III.5 中字母 $T$ 是一个指标集。
- $\tau$ 始终表示一个重量位（weight place），即 $\mathcal{P}$ 的一个元素；$t$ 表示 $T$ 的一个元素；$\rho$ 表示域 $M$ 到 $\mathbb{C}$ 的一个嵌入，如「参考均方」一段中那样。字母 $\rho$ 只在第 4 小节与引自 §III.4 的引文中出现。§III.4 在「若干分块」中把 $\tau$ 写作重量位，在「一次提升的特征值」中写作 $\rho$，在「逐行」与「链的末尾处的配对」中写作 $\psi$；此处 $A_p^\pm$、$J_\rho$、$d_\rho$ 对应 $A_\tau^\pm$、$J_\tau$、$d_\tau$。
- $h$ 是函数 $h(u)=u\log u-u$，而在定理 III.7.1 的最后一个显示式中，只有 (III.75) 中的项 $h$ 属于后者；§III.4 也是一样。映射的高度写作 $\mathrm{ht}$。数 $h_{B,j}$ 不是第二部分 §6.7 中的 $h_B$。
- $N_m$ 是链的最后一个空间的秩；在源文献中 $N_m=k+m(t_0+1)$。字母 $N$、$N'$ 留在 §III.4 中，那里它们是配对（pair）的秩。$t_0$ 在 §III.4 中的参数名为 $t$。$\varrho$ 与 $L$ 是「一次提升的特征值」中的那些（Lean：nV、Lp）。
- $\eta$ 是附加行（additional rows）的界，即「逐行」中输入 (e) 的界；它不是 Dedekind 的 $\zeta$ 函数。$\pi$ 是数 $\pi$。$\varkappa_v$ 不是 §III.4 的比值 $\kappa$。$\Theta_1(v)$ 不是 §III.4 的 $\Theta_0$；见 (S1) 与第 5 小节。
- 标号 (W1)、(W2) 不是 §III.5 的规则 (W1)–(W4)，而 (G) 是一个标号，不是字母。定理 III.7.1 的 (a)、(b) 部分不是「逐行」的输入 (a)–(e)。
- §III.5 以它自己的一套含义使用 $x$、$a$、$\varepsilon$、$\lambda$、$p$、$d$、$\beta$ 与 $N$，它自己也这么说。此处它们遵从 §III.4。
- 有些字母在本节内部具有多重角色。索引清单把它们区分开来。
  - $\lambda$：$\lambda_0$ 是 (S7) 中 $\mathrm{la}$ 的界。$\lambda_{1,\tau}$ 是 (S2) 中的第一个重量，与 §III.4 的 $\lambda_1$ 无关。$\lambda_{j,p}(v)$ 是 (S3) 的特征值因子。不带下标的 $\lambda$ 是源文献的求值中的标量，只在第 5 小节中出现。

<!-- p.113 -->

- $p$：$p_j$ 是一个数。不带下标的 $p$ 是子空间 $\bar{U}_p$ 的指标，只在 (S3) 与第 1 步中出现。
- $l$：$\ell_\tau$ 是 (S2) 中水平的指数。$l_{3,j}$ 与 $l_{6,j}$ 是 (S5)、(S6) 以及 (S3) 中的实数。$l_r$ 是第 4 小节的积分线。
- $H$：$H(\cdot)$ 是一个图的钩积（hook product），$\log H_{j\tau}$ 是记录中的一个数。$H_{\max}$ 与 $H_*$ 是 (S7) 中斜率的界；它们不是钩积。$H_\rho$ 只出现一次，在第 5 小节的一处引自 §III.4 的引文中。
- $E$：$E$ 是域。$E_3$、$E_b$、$E_K$、$E_X$、$E_{\mathrm{loc}}$ 与 $E_1,\dots,E_8$ 是误差项。$E_0$ 只在第 5 小节中，是 §III.4 的欧拉乘积。
- $d$：$d$ 是素数。$d_{0,\tau}$、$d_{1,\tau}$ 是 (S2) 中的次数。$d_\tau$ 只在第 5 小节中，是 §III.4 的 $d_\rho$。$\partial_{j\tau}$ 是 (W2) 的误差项，$\mathrm{de}$ 是一个符号。
- $w$：$w_{j\tau}$ 是重量位移（weight shift）；对于固定的 $j,\tau$，在附注 (1) 中写作 $w$。$w''$ 是一个参数。$w_E$ 只在第 5 小节中，是 $E$ 的单位根个数。
- $S_c$ 是一个参数。在 $D_{S^c}$（第 5 小节）中，指标 $S^c$ 是素数的一个有限集 $S$ 的补集。
- $\varphi$ 是 $V_0$ 的一个元素；$\phi$ 是第 5 小节的有限检验函数。$\rho$ 是一个嵌入；$\varrho$ 是一个秩。$r=k+m-1$；$r_\nu$ 是核次数的个数。$B_0$ 是上面的尺度；$B$ 只在附注 (1) 中出现。$\Sigma_j(v)$ 是一个数，不是求和符号。

*字母与其它小节。* 本节引入的字母是本节的局部记号。第三部分的各节并不共用一套记号，我们也没有跨节改名。每一节都声明自己的字母。最容易混淆的冲突如下。$C_0$ 与 $C_H$ 是 §III.8 中的其它常数。$\mathcal{R}$ 是 §III.6 与 §III.9 中的另一个对象。$\mathcal{M}$、$\mathcal{H}$、$\mathcal{I}$、$m$、$\varkappa$ 与 $\Theta_1$ 在 §III.8 中有其它含义。$U$ 在 §III.4 中是一个酉矩阵，在 §III.6 中是另一个空间。$Y$ 在 §III.4、III.6、III.8 与 III.9 中有其它含义。$\Phi$ 在 §III.8 中是一个检验函数。$\iota$ 在 §III.5 中是一个指标集，在 §III.9 中是一个同构。$\Pi$ 与 $\varrho$ 在 §III.9 中有其它含义。$C_2$ 是 §III.6 中的另一个常数，$\mu_0$ 是 §III.9 中的另一个数。本节没有任何陈述按另一节的含义使用某个字母，除了上面列为取自 §III.4 与 §III.5 的那些字母。

*尺度。* $x>1$ 与 $\varepsilon>0$ 是实数；$L_{\mathrm{sc}}=x^\varepsilon$，$b=e^{L_{\mathrm{sc}}}$，$a=xb$，$L_a=\log(a\,\mathrm{rd}_E)$，$B_0=fmbx^\varepsilon$，且 $N_c\ge 0$。（在应用中 $f=2n$ 且 $N_c=|T|kbx^{2\varepsilon}/n^2$；以下诸证明只用到 $N_c\ge 0$。）与 §III.4 一样，$h(u)=u\log u-u$（$u>0$）且 $h(0)=0$。于是当 $a_t=0$ 时 $a_t\log a_t-a_t$ 意为 $0$（约定 $0\cdot\log 0=0$）。

*指标集。* $\mathcal{J}=\{1,\dots,m\}$ 为诸提升编指标。$\mathcal{P}$ 是重量位的集合；它至多有 $f$ 个元素。$\mathcal{T}\subseteq\mathcal{P}$ 是被区分位的集合，对每个 $\tau\in\mathcal{T}$ 带一个实数 $a_\tau\ge 0$。当称 $\mathcal{T}$ 的一个元素为 $\tau$ 时，这个数写作 $a_\tau$。对一条陈述 $S$，符号 $[S]$ 在 $S$ 成立时为 1，否则为 0。

*域及其位。* $K$ 是上面第一条附注中的数域。在源文献中它是全复的。$v$ 取遍其阿基米德位，$s$ 是它们的个数，且对 $v$ 的实函数 $u$ 有 $\langle u\rangle=s^{-1}\sum_v u(v)$。

*链及其末端。* 在 $K$-向量空间 $W$ 上、于 $v$ 处的一个 Hermite 范数，指的是复空间 $W\otimes_{K,v}\mathbb{C}$ 上的一个正定 Hermite 范数。$V_0,\dots,V_m$ 是有限维 $K$-向量空间，每个都在每个 $v$ 处带一个 Hermite 范数，而 $K_j:V_{j-1}\to V_j$（$j\in\mathcal{J}$）是 $K$-线性映射。$U$ 是一个有限维 $K$-向量空间，每个 $v$ 处带一个正定 Hermite 范数，$U_0\subseteq U$ 是一个 $K$-子空间。$\bar{U}=U/U_0$，$\bar{\mathbf{u}}\in\bar{U}$ 是 $\mathbf{u}\in U$ 的类。$\bar{U}$ 在每个 $v$ 处带商范数 $\|\bar{x}\|=\min\{\|u\|:\bar{u}=\bar{x}\}$，其中 $x$ 属于 $U\otimes_{K,v}\mathbb{C}$，$u$ 取遍 $U\otimes_{K,v}\mathbb{C}$（最小值在该处取到）。$Y$ 是一个 $K$-向量空间，每个 $v$ 处带一个 Hermite 范数，而 $\iota:\bar{U}\to Y$ 是一个 $K$-线性双射。$\Pi:V_m\to U^*$ 是到对偶空间的 $K$-线性映射（配对在链的末端处）

<!-- p.114 -->

（续上）。对偶空间带对偶范数。不等式中的映射是由

$$
\Phi(\varphi)(\iota\bar{\mathbf{u}})=\Pi(K_m\cdots K_1\varphi)(\mathbf{u})\qquad(\varphi\in V_0,\ \mathbf{u}\in U)\tag{III.141}
$$

确定的 $K$-线性映射 $\Phi:V_0\to Y^*$。只要右侧对 $\mathbf{u}\in U_0$ 为零它就存在；这是输入 (S3) 的一部分。若 $\Phi\ne 0$，其高度为 $\mathrm{ht}(\Phi)=\langle\log|\Phi|^2\rangle_v$；§III.4 用 $h(P)$ 表示映射 $P$ 的高度。在源文献中，链是矩阵步骤构成的链，而一个步骤可能包含若干提升（Lean：从提升到步骤的映射 $\iota f$）；这时界 (S1) 是该步骤矩阵的界。我们在每个步骤中对一个提升陈述一切。论证是相同的。

*格与斜率。* 一个格 $\mathcal{L}$ 是一个有限生成的 $\mathcal{O}_K$-模，它张成某个在每个 $v$ 处都带范数的 $K$-向量空间。$\mu(\mathcal{L})$ 记源文献的归一化斜率（muDef）：$\mathcal{L}$ 对这些范数的斜率的两倍，加上一个只依赖 $K$ 的常数。它是针对平方范数的归一化。$\mathcal{L}^\vee$ 是对偶空间中的对偶格，带对偶范数，而 $\mu_{\max}(\mathcal{L})$ 是某个子格的最大归一化斜率。$\mathcal{R}\subseteq V$ 是其对偶接收 $\Phi$ 的取值的那个格，且 $\mu_{\mathrm{CC}}=\mu(\mathcal{R}^\vee)$。还有第二个格 $\mathcal{R}_0$，位于一个同类的空间 $Y_0$ 中，由同一批数据在更低水平上构造；$\mu_0=\mu(\mathcal{R}_0^\vee)$。

*记录。* 给定以下实数：$\log\mathcal{T}\ge 0$；$\log\Omega_E$；对 $j\in\mathcal{J}$ 与 $\tau\in\mathcal{P}$，非负核次数 $\nu_{j\tau i}$（$1\le i\le r_\nu$），其和 $n_{j\tau}=\sum_i\nu_{j\tau i}$，一个数 $\log H_{j\tau}$（在应用中即第 $j$ 步的钩积 $H(A_\tau^+)$ 的对数），一个数 $w_{j\tau}$（重量位移），以及两个误差项 $\varepsilon_{j\tau}$、$\partial_{j\tau}$；对 $j\in\mathcal{J}$，一个数 $p_j$；以及参数 $k$、$N_m$、$S_c$、$t_0$、$\eta$、$w''$、$b'$、$\lambda_0$、$\varrho$、$L$ 与常数 $C_0$、$c_e$、$C_h$。（在源文献中，核次数被补零到 $r_\nu=N_m$。）令

$$
\begin{align}
h_A &= -\sum_{t\in T}a_t\log\mathcal{T}+C_h\big(|T|b'N_m+f(m\eta+S_c)N_m+fN_m^2\big)L_a,\tag{III.142}\\
h_{B,j} &= \sum_{\tau\in\mathcal{P}}\Big(\sum_i h(\nu_{j\tau i})-n_{j\tau}\log\Omega_E\Big)+C_hfN_m^2\big(L_a+m^3L_{\mathrm{sc}}\big),\tag{III.143}\\
h_{X,j} &= \sum_{\tau\in\mathcal{P}}\log H_{j\tau}-C_hf\varrho^2L,\tag{III.144}\\
\mathcal{H} &= h_A+\sum_{j\in\mathcal{J}}\big(h_{B,j}-h_{X,j}\big).\tag{III.145}
\end{align}
$$

这些就是 §III.4「与 Lean 证明的关系」一段中的量 $h_A$、$h_{B,j}$、$h_{X,j}$（Lean：RecNums. hA、hB、hX、hu）。

### 2. 输入（The inputs）

**(S1) 链的界。** 对 $j\in\mathcal{J}$ 与每个 $v$，有 $\log\|K_j\|_v^2\le\Sigma_j(v)$，其中

$$
\begin{align}
\Sigma_j(v) &= \sum_{\tau\in\mathcal{P}}\Big(\sum_i h(\nu_{j\tau i})-n_{j\tau}\log\Omega_\tau(v)\Big)+|\mathcal{P}|\,\mathfrak{g}_j\log\Theta_1(v)\tag{III.146}\\
&\qquad+|\mathcal{P}|\,\mathfrak{g}_j\log\big(8+32|\mathcal{P}|\,\mathfrak{g}_jv_h\big)+2\log\beta^*_j(v)\tag{III.147}\\
&\qquad+\sum_{\tau\in\mathcal{P}}\big(1+2\mathfrak{g}_j\log(2n_{j\tau}+2)\big)+\log\mathrm{cl}_j+\log\mathrm{cl}'_j.\tag{III.148}
\end{align}
$$

此处 $\Omega_\tau(v)>0$（局部平方周期），$\Theta_1(v)>0$（参考 theta 函数逐变量的均方），$\beta^*_j(v)>0$（核的常数），$\mathrm{cl}_j,\mathrm{cl}'_j>0$（类数），

<!-- p.115 -->

$\mathfrak{g}_j$ 与 $v_h$ 是实数，$v_h\ge 0$，并且对常数 $C_2,C_{\mathrm{th}},C_4,c_5,c_6,C_T,C_8,C_e\ge 0$ 与一个实数 $L_g$（在应用中为 $\log(g_0g_1)$）有

$$
\begin{align}
\log\beta^*_j(v) &\le C_2fm^2N_m^2\big(L_g+\log\mathcal{T}\big)+C_efN_m^2L_g, & \langle\log\Theta_1\rangle &\le C_{\mathrm{th}}L_{\mathrm{sc}},\tag{III.149}\\
\log\mathrm{cl}_j,\ \log\mathrm{cl}'_j &\le C_4fN_m^2\big(L_{\mathrm{sc}}+\log\mathcal{T}+L_g\big), & 0\le\mathfrak{g}_j &\le N_m^2,\tag{III.150}\\
\log\big(8+32|\mathcal{P}|\mathfrak{g}_jv_h\big) &\le c_5L_a, & \log(2n_{j\tau}+2) &\le c_6L_a,\tag{III.151}\\
L_g &\le C_8L_{\mathrm{sc}}, & \log\mathcal{T} &\le C_TmL_{\mathrm{sc}},\tag{III.152}
\end{align}
$$

并且 $C_{\mathrm{th}}+c_5+2c_6+1+2C_4+2C_eC_8\le C_h$，$2(C_2+C_4)(C_T+C_8)\le C_h$。由于 $\mathfrak{g}_j\ge 0$ 且 $v_h\ge 0$，数 $8+32|\mathcal{P}|\mathfrak{g}_jv_h$ 至少为 $8$；所以它的对数有定义。条件 $v_h\ge 0$ 只是因为这个原因才在此假定。源文献的记录里并不含它；在源文献的构造中 $v_h=\mathrm{rd}_E/2>0$（见第 5 小节）。

**(S2) 末端的配对。** 存在一个实数 $h_\Pi$，使每个 $v$ 有 $\|\Pi\|_v^2\le e^{h_\Pi}$；并存在实数 $\ell_\tau$、$\lambda_{1,\tau}$、$d_{0,\tau}$、$d_{1,\tau}$、$b_\tau$、$m_\tau$、$m'_\tau$（$\tau\in\mathcal{P}$）以及 $e_\Pi,C_\Pi\ge 0$，使

$$
\begin{align}
h_\Pi &\le -\sum_{\tau\in\mathcal{P}}\ell_\tau\log\mathcal{T}+\sum_{\tau\in\mathcal{P}}\big(2m_\tau+m'_\tau\big)+e_\Pi, & \ell_\tau &= \lambda_{1,\tau}-d_{0,\tau},\tag{III.153}\\
\lambda_{1,\tau} &= a_\tau-\tfrac{N_m-k}{2}\ (\tau\in\mathcal{T}), & \lambda_{1,\tau} &\ge S_c-\tfrac{N_m-1}{2}\ (\tau\notin\mathcal{T}),\tag{III.154}\\
d_{0,\tau} &\le S_c+m\eta+[\tau\in T]b_\tau, & b_\tau &\le 2b'\ (\tau\in\mathcal{T}),\quad d_{1,\tau}\le 3d_{0,\tau}+S_c+\eta,\tag{III.155}\\
m_\tau &\le (N_m-1)d_{1,\tau}\log(2a), & m'_\tau &\le \tfrac{N_m(N_m-1)}{2}\log(2a),\quad e_\Pi\le C_\Pi fN_m^2L_a,\tag{III.156}
\end{align}
$$

且 $2(16+C_T+C_\Pi)\le C_h$。数 $e_\Pi$ 是一个实数；它不依赖于 $v$。我们把第一行读作 §III.4「链的末尾处的配对」一段在位置 $\tau$ 处的界，其中 $\psi\le N_m-1$、$\Psi\le N_m$、$\Gamma\le 2a$，并以 $m_\tau,m'_\tau$ 代替该处的 $\log|\psi|,\log\kappa$。这一读法是我们给出的：在源文献中 $m_\tau$ 与 $m'_\tau$ 按定义就是两个强项（majorant）$(N_m-1)d_{1,\tau}\log(2a)$ 与 $\tfrac{N_m(N_m-1)}{2}\log(2a)$（Lean：lastSide_of_logT_1e 中的 logc、logxi）。

**(S3) 一次提升的特征值。** (III.141) 的右侧对 $\mathbf{u}\in U_0$ 为零。存在一个有限非空指标集 $\mathcal{I}$、$K$-子空间 $\bar{U}_p\subseteq\bar{U}$（$p\in\mathcal{I}$）满足 $\sum_p\bar{U}_p=\bar{U}$，以及正数 $\varkappa_v$ 与 $\lambda_{j,p}(v)$，使得在每个 $v$ 处

$$
\langle\iota x,\iota x'\rangle_{Y,v}=\varkappa_v\prod_{j\in\mathcal{J}}\lambda_{j,p}(v)\,\langle x,x'\rangle_{\bar{U},v}\qquad(x\in\bar{U}_p,\ x'\in\bar{U}).\tag{III.157}
$$

存在实数 $l_{6,j}$，使对所有 $j,p,v$ 有 $l_{6,j}\le\log\lambda_{j,p}(v)$，且 $\sum_j h_{X,j}\le\sum_j l_{6,j}$。

**(S4) 周期。** 对每个 $\tau\in\mathcal{P}$，$\langle\log\Omega_\tau\rangle=\log\Omega_E$。

**(S5) 更低水平处的斜率。** 存在实数 $l_{3,j}$（$j\in\mathcal{J}$）、$\mathfrak{F}$ 与 $E_{\mathrm{loc}}$，使

$$
\mu_0-\langle\log\varkappa\rangle\le\sum_{j\in\mathcal{J}}l_{3,j}+2\mathfrak{F}+E_{\mathrm{loc}}.\tag{III.158}
$$

此处 $l_{3,j}$ 是附于第 $j$ 次提升的格的归一化对数余体积（除以 $\dim Y$）的一个上界；$\mathfrak{F}$ 是局部指标项之和；$E_{\mathrm{loc}}$ 是局部误差之和。这是源文献的形式：它的定理把由 $l_{3,j}$ 给出的界列为假设之一，并以该显示式作为结论（第 5 小节）。

**(S6) 余体积。** 存在一个实数 $E_3$，使

$$
\sum_{j\in\mathcal{J}}l_{3,j}\le\sum_{j\in\mathcal{J}}\sum_{\tau\in\mathcal{P}}p_jw_{j\tau}\log\Omega_E+E_3.\tag{III.159}
$$

<!-- p.116 -->

**(S7) 水平之间的过渡。** 存在实数 $\mathrm{de}\ge 0$、$\mathrm{la}$、$H_{\max}$、$Q_0\ge 1$，满足 $\mu_{\max}(\mathcal{R}_0)\le H_{\max}-\langle\log\varkappa\rangle$，并且使得：若 $\mathrm{de}\le\tfrac13$ 且 $H_*$ 是满足 $\mu_{\max}(\mathcal{R}_0)\le H_*$ 的实数，则

$$
\mu_{\mathrm{CC}}\le\mu_0+3\,\mathrm{de}\,(\mu_0+H_*+28\,\mathrm{la})+28\,\mathrm{la}.\tag{III.160}
$$

此外还有 $3\,\mathrm{de}\,Q_0\le 1$，$\sum_j l_{3,j}+2\mathfrak{F}+E_{\mathrm{loc}}+H_{\max}+28\,\mathrm{la}\le Q_0$，$\mathrm{la}\le\lambda_0$ 以及 $C_0\ge 28$。此处 $\langle\log\varkappa\rangle$ 是 (S3) 中诸数 $\log\varkappa_v$ 的均值，如 (S5) 中那样。（源文献对 $\mathcal{R}_0$ 与对 $\mathcal{R}$ 使用同一组标量 $\varkappa_v$；这解释了为何同一个数在两个水平上都出现。这是一条评注，不是假设。）

**(S8) 局部误差的尺寸。** $E_3+E_{\mathrm{loc}}\le c_emx^\varepsilon(B_0+N_c)$。

**(W1) 行对钩。** 对所有 $j,\tau$：$\sum_i h(\nu_{j\tau i})-\log H_{j\tau}\le[\tau\in T]h(a_\tau)+\varepsilon_{j\tau}$，其中 $\varepsilon_{j\tau}\le C_0\big(w_{j\tau}+S_c+N_m^2+m(t_0+1)\eta\big)L_a$。

**(W2) 总次数。** 对所有 $j,\tau$：$n_{j\tau}=[\tau\in T]a_\tau+kw_{j\tau}+\partial_{j\tau}$，其中 $|\partial_{j\tau}|\le C_0\big(w_{j\tau}+k(N_m+S_c)+m(t_0+1)\eta+[\tau\in T]kb'\big)$。

**(G) 参数的尺寸。** $\mathrm{rd}_E\ge 1$，$\log\mathrm{rd}_E\le L_{\mathrm{sc}}$，$\log x\le L_{\mathrm{sc}}$；$m,f,k\ge 1$，$k+m\le N_m$；$S_c,t_0,\eta,b',\lambda_0,\varrho,L\ge 0$，$\varrho\le N_m$；$0\le w_{j\tau}\le 2b$；$|p_j-k|\le m$；$|\log\Omega_E|\le L_a$；以及

$$
\begin{align}
m\lambda_0 &\le b,\quad N_m^2\le b,\quad m^3N_m^2L_{\mathrm{sc}}\le b,\quad m\eta N_mL_{\mathrm{sc}}\le b,\quad kN_m\le b,\tag{III.161}\\
kS_c &\le w'',\quad m(t_0+1)\eta\le w'',\quad N_mw''\le b,\quad b'N_m\le a,\quad mkb'\le a,\tag{III.162}\\
1 &\le C_0\le c_e,\quad 0\le C_h\le C_0,\quad C_hL\le C_0L_a.\tag{III.163}
\end{align}
$$

*关于清单的附注。* (1) (W1) 与 (W2) 由「逐行」推出。在源文献中，$\varepsilon_{j\tau}$ 与 $\partial_{j\tau}$ 通过 (W1) 和 (W2) 前半部分的等式来定义（Lean：eEN、dN）。固定 $j$ 与 $\tau$，并记 $w=w_{j\tau}$。由它的输入 (o)、(a)–(e)，§III.4 的「逐行」一段推出

$$
\varepsilon_{j\tau}\le(w+\Delta+B)L_a,\qquad|\partial_{j\tau}|\le k(\varsigma+\Delta)+w+B,\qquad\varsigma=\frac{k+(2j-1)(t_0+1)}{2},\tag{III.164}
$$

其中 $\Delta\ge 0$ 是重量区间的宽度，$B$ 是额外次数的界。（在一个被区分位，它给出第一个量的 $(w+B)L_a$。）三个事实取自源文献（Lean：字段 constant_weight_sum_bound、constant_succ_le、NumFacts 的 blk，以及 Nm_cast）：对某常数 $C_1$ 有 $2\Delta\le C_1S_c$，其中 $C_1+1\le C_0$；$B=m(t_0+1)\eta$；且 $N_m=k+m(t_0+1)$。于是 $\Delta\le C_0S_c$，因为 $S_c\ge 0$；且 $\varsigma\le N_m$，因为 $2j-1\le 2m$。由 (G) 的 $w\ge 0$、$B\ge 0$、$k\ge 1$ 与 $C_0\ge 1$，

$$
w+\Delta+B\le w+C_0S_c+B\le C_0\big(w+S_c+N_m^2+m(t_0+1)\eta\big),\tag{III.165}
$$
$$
k(\varsigma+\Delta)+w+B\le kN_m+C_0kS_c+w+B\le C_0\big(w+k(N_m+S_c)+m(t_0+1)\eta\big).\tag{III.166}
$$

把第一行乘以 $L_a\ge 0$。这些就是 (W1) 与 (W2) 的界：(W2) 中的项 $[\tau\in T]kb'$ 并不需要。于是 (W1) 与 (W2) 在「逐行」的输入 (o)、(a)–(e) 与这三个事实之下成立。在源文献中这就是 stepE_num，用于 RecNums.ofNum。下面的定理按所述形式假定 (W1) 与 (W2)。

(2) 在源文献中 $p_j=k+(2j-1-m)$（Lean：ClosedScale3.13m），于是 $|p_j-k|\le m-1$。

(3) 条件 $C_0\ge 28$ 之所以立在那里 (S7) 中，是因为源文献在那里就有它（Lean：字段 constant_ge_twenty_eight）。证明只在第 3 步中用它一次，用于 $28\,\mathrm{la}\le C_0m\lambda_0$。它不是额外条件：(S2) 的 $2(16+C_T+C_\Pi)\le C_h$ 与 (G) 的 $C_h\le C_0$ 给出 $C_0\ge 32$。另有两条条件也各只用一次：(G) 的 $k+m\le N_m$ 只在第 2 步中通过 $m\le N_m$ 使用，而 $C_0\le c_e$ 只用于定理的最后一个显示式。

<!-- p.117 -->

### 3. 组装（The assembly）

**定理 III.7.1 (Theorem III.7.1)。** 假定 (S1)–(S8)、(W1)、(W2) 与 (G)。则：

(a) 若 $\Phi\ne 0$，则 $\mathrm{ht}(\Phi)\le\mathcal{H}-\langle\log\varkappa\rangle$；

(b) 取 $\mathcal{U}_1=|T|aL_a$ 与 $\mathcal{U}_2=mx^\varepsilon(B_0+N_c)$，有

$$
\begin{align}
\mu_{\mathrm{CC}}-\langle\log\varkappa\rangle+\mathcal{H}-2\mathfrak{F}\le{}&\sum_{t\in T}\Big(m\big(h(a_t)-a_t\log\Omega_E\big)-a_t\log\mathcal{T}\Big)\tag{III.167}\\
&+2C_0\mathcal{U}_1+(47C_0+7+c_e)\mathcal{U}_2.
\end{align}
$$

特别地，取 $h=\mathcal{H}-\langle\log\varkappa\rangle$、$F_0=2\mathfrak{F}$ 与 $C=\max(50C_0+10,\,60c_e)$，有

$$
\begin{align}
\mu_{\mathrm{CC}}+h-F_0\le{}&\sum_{t\in T}\Big(m\big(a_t\log a_t-a_t-a_t\log\Omega_E\big)-a_t\log\mathcal{T}\Big)\tag{III.168}\\
&+C|T|aL_a+CmB_0x^{2\varepsilon}+CmN_cx^{2\varepsilon}.
\end{align}
$$

最后这个显示式就是 §III.4 末尾的不等式 (III.75)。其中当 $a_t=0$ 时 $a_t\log a_t$ 意为 $0$，因为 $h(0)=0$；(b) 部分是用 $h(a_t)$ 写出的。常数 $C$ 至少为 $1610$，因为 $C_0\ge 32$。所以只有当 $m$ 与 $C$ 相比很大时该不等式才有内容：否则误差项 $C|T|aL_a$ 可能超过主项。源文献陈述 (b) 时用的误差是 $(50C_0+10)\mathcal{U}_1+60c_e\mathcal{U}_2$（Lean：RecNums.rns）；这比 (b) 弱，因为 $47C_0+7+c_e\le 55c_e$。最终不等式中的项 $h$ 与 $F_0$ 因此就是 $\mathcal{H}-\langle\log\varkappa\rangle$ 与 $2\mathfrak{F}$。项 $F_0$ 出现在两处。在 (S5) 中它被加进斜率的界，而在左侧它被减去。它也出现在 (S7) 中从下方界定 $Q_0$ 的条件里。证明占据本小节余下的部分。它分四步：一个位处 $\|\Phi\|_v$ 的界；各位上的平均；斜率；相消。

**第 1 步：一个经过商而分解的映射。**

**引理（下降，Lemma (descent)）。** 固定一个位 $v$，并通过 $v$ 处的嵌入把所有空间扩到 $\mathbb{C}$。假定 (S3) 的前两句话。则

$$
\|\Phi\|_v^2\le\frac{\|\Pi\|_v^2\prod_{j\in\mathcal{J}}\|K_j\|_v^2}{\varkappa_v\min_{p\in\mathcal{I}}\prod_{j\in\mathcal{J}}\lambda_{j,p}(v)}.\tag{III.169}
$$

*证明。* 记 $s_p=\varkappa_v\prod_j\lambda_{j,p}(v)$，$s_{\min}=\min_p s_p$。设 $\Xi$ 是 $\bar{U}\otimes\mathbb{C}$ 上的算子，使得对所有 $x,x'$ 有 $\langle\iota x,\iota x'\rangle_Y=\langle\Xi x,x'\rangle_{\bar{U}}$。它是 Hermite 的。假设说，对 $x\in\bar{U}_p$ 与所有 $x'$ 有 $\langle\Xi x,x'\rangle=s_p\langle x,x'\rangle$，即 $\Xi x=s_px$ 在 $\bar{U}_p$ 上成立。空间 $\bar{U}_p\otimes\mathbb{C}$ 张成 $\bar{U}\otimes\mathbb{C}$，故 $\Xi$ 可对角化，且所有特征值都在诸 $s_p$ 之中。Hermite 算子对应于不同特征值的特征空间互相正交。于是对每个 $x$ 有 $\|\iota x\|_Y^2=\langle\Xi x,x\rangle\ge s_{\min}\|x\|_{\bar{U}}^2$。现在令 $y\in Y\otimes\mathbb{C}$，置 $x=\iota^{-1}y$。选 $\mathbf{u}$ 使 $\bar{u}=x$ 且 $\|\mathbf{u}\|_U=\|x\|_{\bar{U}}$；由商范数的定义这是可行的。由 (III.141)，

$$
|\Phi(\varphi)(y)|=|\Pi(K_m\cdots K_1\varphi)(\mathbf{u})|\le\|\Pi\|\prod_j\|K_j\|\,\|\varphi\|\,\|\mathbf{u}\|\le\|\Pi\|\prod_j\|K_j\|\,\|\varphi\|\,\frac{\|y\|_Y}{\sqrt{s_{\min}}}.\tag{III.170}
$$

$\Phi(\varphi)$ 在 $Y$ 的对偶中的范数是 $|\Phi(\varphi)(y)|/\|y\|_Y$ 的上确界。$\square$
（Lean：HeightBoundConstant，证明为 height_constant_bound，用于 height_chain_atR；那里是针对矩阵步骤构成的链，如第 1 小节所述。）

<!-- p.118 -->

现在假定 (S1)、(S2) 与 (S3) 且 $\Phi\ne 0$。则每个 $v$ 处 $\|\Phi\|_v>0$，因为 $\Phi$ 的矩阵的一个非零元素在 $K$ 的一个嵌入下仍非零。在引理中取对数，并用 $l_{6,j}\le\log\lambda_{j,p}(v)$，得

$$
\log\|\Phi\|_v^2\le h_\Pi+\sum_{j\in\mathcal{J}}\Sigma_j(v)-\log\varkappa_v-\sum_{j\in\mathcal{J}}l_{6,j}\qquad\text{对每个 }v.\tag{III.171}
$$

**第 2 步：各位上的平均。**

**引理（高度记录，Lemma (the height record)）。** 假定 (S1) 与 (S2) 的数值部分、恒等式 (S4) 以及 (G)。则

$$
h_\Pi\le h_A\qquad\text{且}\qquad\langle\Sigma_j\rangle\le h_{B,j}\quad(j\in\mathcal{J}).\tag{III.172}
$$

*证明。* 由 (G)：$L_{\mathrm{sc}}\ge 1$（因 $x>1$）；$L_a=\log x+L_{\mathrm{sc}}+\log\mathrm{rd}_E$，故 $1\le L_{\mathrm{sc}}\le L_a\le 3L_{\mathrm{sc}}$；$0\le\log(2a)\le 2L_a$；且 $m\le N_m$。

*第一个不等式。* 对 $\tau\in T$ 置 $\bar{D}_\tau=S_c+m\eta+2b'$，对 $\tau\notin T$ 置 $\bar{D}_\tau=S_c+m\eta$；则 $d_{0,\tau}\le\bar{D}_\tau$ 且 $d_{1,\tau}\le 3\bar{D}_\tau+S_c+\eta\le 4S_c+4m\eta+[\tau\in T]6b'$。由于 $(N_m-1)\log(2a)\ge 0$，最后这个界非负，

$$
2m_\tau\le\big(16N_m(S_c+m\eta)+[\tau\in T]24b'N_m\big)L_a,\qquad m'_\tau\le N_m^2L_a.\tag{III.173}
$$

其次，$-\ell_\tau\log\mathcal{T}=(d_{0,\tau}-\lambda_{1,\tau})\log\mathcal{T}$，且 $0\le\log\mathcal{T}\le C_TmL_a$。对 $\tau\in T$ 系数为 $-a_\tau+\tfrac{N_m-k}{2}+d_{0,\tau}\le-a_\tau+\tfrac{N_m}{2}+S_c+m\eta+2b'$；对 $\tau\notin T$ 它至多为 $\tfrac{N_m-1}{2}-S_c+S_c+m\eta\le\tfrac{N_m}{2}+m\eta$。由 $m\le N_m$ 得到

$$
-\ell_\tau\log\mathcal{T}\le-[\tau\in T]a_\tau\log\mathcal{T}+C_T\Big(\tfrac{N_m}{2}+N_m(S_c+m\eta)+[\tau\in T]2b'N_m\Big)L_a.\tag{III.174}
$$

对至多 $f$ 个位 $\tau$（其中 $[T]$ 个属于 $T$）求和，并加上 $e_\Pi\le C_\Pi fN_m^2L_a$：

$$
h_\Pi\le-\sum_{t\in T}a_t\log\mathcal{T}+\Big((24+2C_T)|T|b'N_m+(16+C_T)f(m\eta+S_c)N_m+\big(1+\tfrac{C_T}{2}+C_\Pi\big)fN_m^2\Big)L_a.\tag{III.175}
$$

三个系数各至多为 $2(16+C_T+C_\Pi)\le C_h$。这就得到 $h_\Pi\le h_A$。

*第二个不等式。* 把 $\Sigma_j(v)$ 对 $v$ 取平均。由 (S4)，第一个和恰好变成 $\sum_\tau\big(\sum_i h(\nu_{j\tau i})-n_{j\tau}\log\Omega_E\big)$。对其余各项，利用 $|\mathcal{P}|\le f$、$0\le\mathfrak{g}_j\le N_m^2$、$1\le L_{\mathrm{sc}}\le L_a$ 与 $L_g+\log\mathcal{T}\le(C_8+C_T)mL_{\mathrm{sc}}$：

$$
|\mathcal{P}|\,\mathfrak{g}_j\langle\log\Theta_1\rangle\le C_{\mathrm{th}}fN_m^2L_a,\tag{III.176}
$$
$$
|\mathcal{P}|\,\mathfrak{g}_j\log\big(8+32|\mathcal{P}|\mathfrak{g}_jv_h\big)\le c_5fN_m^2L_a,\tag{III.177}
$$
$$
\sum_\tau\big(1+2\mathfrak{g}_j\log(2n_{j\tau}+2)\big)\le(1+2c_6)fN_m^2L_a,\tag{III.178}
$$
$$
2\langle\log\beta^*_j\rangle\le 2C_2(C_T+C_8)fm^3N_m^2L_{\mathrm{sc}}+2C_eC_8fN_m^2L_a,\tag{III.179}
$$
$$
\log\mathrm{cl}_j+\log\mathrm{cl}'_j\le 2C_4fN_m^2L_a+2C_4(C_T+C_8)fm^3N_m^2L_{\mathrm{sc}}.\tag{III.180}
$$

$fN_m^2L_a$ 的系数之和为 $C_{\mathrm{th}}+c_5+2c_6+1+2C_4+2C_eC_8\le C_h$，$fm^3N_m^2L_{\mathrm{sc}}$ 的系数之和为 $2(C_2+C_4)(C_T+C_8)\le C_h$。
（Lean：height_bound_at_set，经 HtNums.le_hu 应用。关于第一个不等式的平行陈述 stepDiiiRecord 在档案中，但最终定理并不使用它。）

*定理 III.7.1(a) 的证明。* 把 (III.171) 对 $v$ 取平均，并应用引理与 (S3) 的最后一个不等式：

$$
\mathrm{ht}(\Phi)\le h_\Pi+\sum_j\langle\Sigma_j\rangle-\sum_j l_{6,j}-\langle\log\varkappa\rangle\le h_A+\sum_jh_{B,j}-\sum_jh_{X,j}-\langle\log\varkappa\rangle=\mathcal{H}-\langle\log\varkappa\rangle.\tag{III.181}
$$

<!-- p.119 -->

这是 $\log\Omega_E$ 进入的第一个地方：通过 (S4)，每个 $h_{B,j}$ 都含有 $-\sum_\tau n_{j\tau}\log\Omega_E$。钩积通过 (S3) 进入，即作为被减去的项 $h_{X,j}$。$\square$

**第 3 步：斜率。** 置 $\mu'_0=\mu_0-\langle\log\varkappa\rangle$ 与 $\mu_C=\mu_{\mathrm{CC}}-\langle\log\varkappa\rangle$。由 (S5)，

$$
\mu'_0\le\sum_jl_{3,j}+2\mathfrak{F}+E_{\mathrm{loc}},\tag{III.182}
$$

然后由 (S6) 与 (S8)，

$$
\mu'_0\le\sum_{j\in\mathcal{J}}\sum_{\tau\in\mathcal{P}}p_jw_{j\tau}\log\Omega_E+2\mathfrak{F}+E_b,\qquad E_b=E_3+E_{\mathrm{loc}}\le c_emx^\varepsilon(B_0+N_c).\tag{III.183}
$$

这是 $\log\Omega_E$ 进入的第二个地方。为做过渡，$3\,\mathrm{de}\,Q_0\le 1$ 与 $Q_0\ge 1$ 给出 $\mathrm{de}\le\tfrac13$。取 $H_*=H_{\max}-\langle\log\varkappa\rangle$ 应用 (S7)，并从两边减去数 $\langle\log\varkappa\rangle$：

$$
\mu_C\le\mu'_0+3\,\mathrm{de}\,\big(\mu'_0+H_{\max}+28\,\mathrm{la}\big)+28\,\mathrm{la}.\tag{III.184}
$$

由 (III.182) 与 (S7)，$\mu'_0+H_{\max}+28\,\mathrm{la}\le Q_0$；因 $\mathrm{de}\ge 0$，中间项至多为 $3\,\mathrm{de}\,Q_0\le 1$。又有 $28\,\mathrm{la}\le 28\lambda_0\le C_0m\lambda_0$。于是

$$
\mu_C\le\mu'_0+L_{\mathrm{pass}},\qquad L_{\mathrm{pass}}\le 1+C_0m\lambda_0.\tag{III.185}
$$

**第 4 步：相消。**

**引理（相消，Lemma (cancellation)）。** 假定 (W1)、(W2)、(G)，并设 $\mu_C,\mu'_0,\mathfrak{F},E_b,L_{\mathrm{pass}}$ 是满足 (III.183) 与 (III.185) 的实数。则

$$
\mu_C+\mathcal{H}-2\mathfrak{F}\le\sum_{t\in T}\Big(m\big(h(a_t)-a_t\log\Omega_E\big)-a_t\log\mathcal{T}\Big)+2C_0\mathcal{U}_1+(47C_0+7+c_e)\mathcal{U}_2.\tag{III.186}
$$

*证明。* 把 (III.185)、(III.183) 与 $\mathcal{H}$ 的定义相加：

$$
\mu_C+\mathcal{H}-2\mathfrak{F}\le L_{\mathrm{pass}}+E_b+h_A+E_K+E_X\tag{III.187}
$$
$$
+\sum_{j,\tau}\Big(p_jw_{j\tau}\log\Omega_E+\sum_i h(\nu_{j\tau i})-n_{j\tau}\log\Omega_E-\log H_{j\tau}\Big),\tag{III.188}
$$

其中 $E_K=mC_hfN_m^2(L_a+m^3L_{\mathrm{sc}})$，$E_X=mC_hf\varrho^2L$。由 (W1) 与 (W2)，被加项至多为

$$
[\tau\in T]\big(h(a_\tau)-a_\tau\log\Omega_E\big)+\varepsilon_{j\tau}+(p_j-k)w_{j\tau}\log\Omega_E-\partial_{j\tau}\log\Omega_E.\tag{III.189}
$$

此处周期的两次出现相消：来自斜率的 $+p_jw_{j\tau}\log\Omega_E$ 与来自高度的 $-kw_{j\tau}\log\Omega_E$ 相抵。它们剩下的部分是 $(p_j-k)w_{j\tau}\log\Omega_E$。第一个括号对 $j\in\mathcal{J}$ 与 $\tau\in\mathcal{P}$ 求和得到 $m\sum_{t\in T}\big(h(a_t)-a_t\log\Omega_E\big)$，而 $h_A$ 贡献 $-\sum_ta_t\log\mathcal{T}$。于是左侧至多为主项加上

$$
\mathcal{E}_1+\cdots+\mathcal{E}_8,\tag{III.190}
$$

其中

$$
\mathcal{E}_1=L_{\mathrm{pass}},\quad\mathcal{E}_2=E_b,\quad\mathcal{E}_3=E_K,\quad\mathcal{E}_4=E_X,\tag{III.191}
$$
$$
\mathcal{E}_5=C_h\big(|T|b'N_m+f(m\eta+S_c)N_m+fN_m^2\big)L_a,\quad\mathcal{E}_6=\sum_{j,\tau}\varepsilon_{j\tau},\tag{III.192}
$$
$$
\mathcal{E}_7=\sum_{j,\tau}|p_j-k|\,w_{j\tau}\,|\log\Omega_E|,\quad\mathcal{E}_8=\sum_{j,\tau}|\partial_{j\tau}|\,|\log\Omega_E|.\tag{III.193}
$$
