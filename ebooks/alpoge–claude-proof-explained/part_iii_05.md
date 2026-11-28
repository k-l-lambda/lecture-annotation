# III.5 惰性素数处的整除性（Divisibility at inert primes）



<!-- p.80 -->

本节关注惰性素数（inert prime）指数的下界：§I.4.3 的不等式 (I.19)。它在单一整性假设下，为幂级数证明了该界背后的局部估计，该假设在下文称为 (B)。在本节中，与 Lean 文件中一样，该素数记为 $\ell$；它是第一部分的惰性素数 $p$。此处使用的若干字母在本文其他位置具有其他含义，其中包括 $\beta$、$\lambda$、$\varepsilon$、$a$、$p$、$d$、$x$、$N$、$D$、$q$、$k$、$m$、$n$、$f$、$c$、$\sigma$、$e$ 与 $\psi$；在本节中，每个字母取其引入处所赋予的含义。

*直接证明。* 多变量下高度为二的对数之逆的系数的赋值（引理 1）；整性引理（引理 2）；顶行的最优化（引理 6），它产生和式 $\sum_{h\ \text{odd}}(A/\ell^h - w_h)_+$；§5 线性规划的弱对偶性；以及该规划在长度为二的轨道上的闭式。

*在假设 (B) 下有条件证明。* 引理 3 与引理 4：从 (B) 到指数中一个级数 $\beta$ 的界的过渡，增益从 $1/(\ell^2-1)$ 提升到 $1/(\ell-1)$。命题 5：变量带权时函数 $U\cdot\exp(\pm\beta)$ 的单个 Taylor 系数的界。定理 J，针对长度为二的轨道：应用于此类函数的子式（minors）乘积的界。

*以 (B) 以及引自源码的强对偶性为条件。* 长度为四或更多的轨道的定理 J。所引用的陈述是线性规划与其对偶规划的相等性（Lean：`strongDuality`）。此情形未经端到端测试。

*不加证明地取自源码。* 顶层不等式 `LinkG_at` 的转写（下文 §1）；构造的 theta 核具有 $U\cdot\exp(\pm\beta)$ 的形式并满足 (B)；位点（sites）与位（places）之间的词典；定理 J 所需的标架（frames）与标签；从 Taylor 系数（射流，jets）到格、以及到最终定理所使用的不等式的过渡；以及其余素数。这些列于末尾。

## 1. 源码中的陈述（The statement in the source）

**顶层不等式。** 最终定理依赖于文件 `GlobalTheoremInputs.lean` 中的 Lean 陈述 `LinkG`。该依赖通过定理 `closed_linkG_of_duty` 与 `linkG_concrete5` 实现。它的第三个子句是第二部分 §6.4 最后一段的不等式。我们将其陈述如下。尺度为 $x > 1$，$0 < \varepsilon < 1/52$，$b = \exp(x^\varepsilon)$，$a = xb$，$X' = \exp(x^{\varepsilon/3})$，$b' = a/X'$，$w'' = b'/(xn)$，$X'' = a/w''$，$p_0 = k^2x^{26}$，$\delta_1 = x^{-\varepsilon/8}$。此处 $m$（提升的个数）、$k$ 与 $t_0$ 是构造的整数参数（`D.R` 的字段 `m`、`k`、`t`）；$n$ 是父结构体（`ord`）的一个字段；而 $f = 2n$ 与 $N_m = k + m(t_0+1)$ 是定义出来的量，不是字段。$\mathcal{T}$ 是一个有限指标集（`D.host.TT`）。以下是*给定数据*（结构体 `SizeData₂` 的字段）：对 $t\in\mathcal{T}$ 的整数 $a_t$，满足 $a \le a_t \le a + a/(kx^{13})$；对 $1\le j\le m$ 与系数域的一个位 $w$ 的实数 $\mathrm{gain}(j,w)$ 与 $\tau(w)$；实数 $\mathrm{wPart}(j,t,p,i)\ge 1$；子集 $\mathcal{T}_w\subset\mathcal{T}$；以及实数 $\mathrm{Sc}$、$\eta$、$\Lambda_G$。令

$$
V(j,t,p) = \sum_{\substack{i\ \text{odd}\\ i < \lfloor\log_p a_t\rfloor + 2}} \left(\frac{a_t}{p^i} - \mathrm{wPart}(j,t,p,i)\right)_+ . \tag{III.76}
$$

这就是 Lean 的 `vonMangoldtClassSum`。对常数 $C$ 与 $b_o$，令

$$
\mathrm{fl}_G(p) = C f N_m^2 \log_p a + C f (\log_p a)^2 , \qquad \mathrm{lo}_G(p) = C(\mathrm{Sc}+k+\eta)\log_p(2a) + \mathrm{pr}(p) + \mathrm{or}(p), \tag{III.77}
$$





<!-- p.81 -->

其中 $\mathrm{pr}(p)$ 与 $\mathrm{or}(p)$ 为零，除非 $p$ 属于类 `inertClass`（下文定义），并且对这样的 $p$，取 $r_G = \lceil 8(4+8\varepsilon)/\varepsilon\rceil + 1$ 与 $e_p = \lceil\log_p(k^2x^{78})\rceil + 1$，

$$
\mathrm{pr}(p) = \begin{cases}
C\, r_G\, b'\log x, & p < p_0,\\[2pt]
C\!\left(b'/x + \eta + \mathrm{Sc} + (w''+t_0)\,\delta_1^{-1}\log x\right) + b_o, & p_0 \le p < X',\\[2pt]
0, & p \ge X',
\end{cases} \tag{III.78}
$$

$$
\mathrm{or}(p) = C\log x\left(\frac{\Lambda_G\, a}{p^k} + \begin{cases} a\,p^{-e_p}, & p < p_0\\ a/p^2, & p \ge p_0\end{cases}\right)\ \ (p < X'), \qquad \mathrm{or}(p) = 0 \ \ (p \ge X').
$$

在 $\mathrm{pr}(p)$ 的定义中，三个分支按此顺序取用，并使用第一个适用者，如同 Lean 中（一个 if … else if … else）。这仅在 $X' \le p_0$ 时有影响。

`LinkG_at` 的第三个子句说：对每个剩余特征 $p$ 满足 $p \le X''$ 且属于类 `signal` 或 `inertClass` 的位 $w$，有 $0 \le \mathrm{gain}(j,w) \le 4|\mathcal{T}|a/p$ 对 $1\le j\le m$ 成立，并且

$$
\sum_{j=1}^{m}\sum_{t\in\mathcal{T}_w}\left(V(j,t,p) - \mathrm{lo}_G(p)\right) - m\,\mathrm{fl}_G(p) \;\le\; \sum_{j=1}^{m}\mathrm{gain}(j,w) - \tau(w). \tag{III.79}
$$

陈述 `LinkG` 断言这一点，连同另外四个子句，对一切充分大的 $x$ 成立，其中 $C$ 为常数，且 $b_o = b^{\delta(x)}$ 对某个函数 $\delta(x)\to 0$。（这些类：一个不整除导子的素数，若在第一部分的域 $\mathbb{Q}(\sqrt{-d})$ 中惰性（此处的 $d$ 是第一部分的那个素数；在本节其余各处 $d$ 是轨道的长度），则按另一个符号取 $+1$ 或 $-1$ 而属于类 `signal` 或 `inertClass`；`DataHost.lean`。）

**这个陈述是什么。** 不等式 (III.79) 是数 $\mathrm{gain}$、$\tau$、$\mathrm{wPart}$ 之间的一个不等式。在 Lean 中它不是关于赋值的陈述。该族的另一个字段（`fills`，类型 `ParametersFill`）用显式公式（`gainP`、`tauP`）辨识这些数，而 (III.79) 的证明（`linkG_at_core`）用 `ParametersFill` 重写，并由假设 `AuxBlock8.Conclusion1`（它已经是公式的不等式）连同 `Conclusion0`、`lo_le_lo_G` 与 `fl_le_fl_G`，通过线性算术得出结论。公式的计算在 `stmtF` 中。把 $\mathrm{gain}$ 与 theta 核的赋值相等同的陈述是本发展的其他假设与其他定理。关于 (III.79) 我们不声称更多。其中 Taylor 系数的赋值被形如 (III.76) 的和式从下方界住的 Lean 定理是 `ThmAOp`（`StatementI.lean`，在 `ThmAOp.lean` 中证明）；最终定理依赖于它的证明 `thmAOp`：这由依赖计算确认（见 §6 (iii)）。本节的其余部分是关于该定理的。

**一个函数，多个位。** 设 $K$ 是特征为零的域，带一个非阿基米德赋值 $v$，由 $v(\ell)=1$ 规范化。设 $d\ge 2$ 为偶数。$\mathbb{Z}/d$ 的元素称为位点（sites）；它们代表 $\ell$ 的 Frobenius 的一条轨道中的位，从 $s$ 经 Frobenius 再经复共轭到达位点 $s+1$（这个等同在源码中作出，此处予以采用）。设 $N_0,N_1\ge 1$。变量是 $Z_{s,q,c}$ 与 $X_{s,i,c}$，其中 $s$ 是位点，$q,i<N_0$，$c<N_1$。一个标架（frame）是一族 $\xi(s,i,q)\in K$，满足 $v\ge 0$；它给出代换 $Z_{s,q,c} = \sum_i \xi(s,i,q)X_{s,i,c}$。函数为

$$
\Theta = U(g(Z))\cdot \exp\Big(\pm\sum_{q,c}\beta\big((Z_{s,q,c})_s\big)\Big), \tag{III.80}
$$

其中 $U$ 是变量 $Z$ 的幂级数，系数赋值 $\ge 0$；其中 $g$ 是下文对数 (III.84) 之逆，取以下数据（Lean：`entLog`）：(III.84) 的指标集 $\mathcal{Y}$ 是变量 $Z_{s,q,c}$ 的集合，且 $\pi(s,q,c) = (s-2,q,c)$（当 $d=2$ 时此 $\pi$ 是恒等，而对数是各变量中的一元对数）；并且其中 $\beta$ 是幂级数





<!-- p.82 -->

在 $d$ 个变量中（每个位点一个），服从 §3 的假设 (B)。一个形状（shape）是：对每个位点 $s$，一个列长列表 $\mathrm{len}(s,1),\dots,\mathrm{len}(s,\nu_1(s))$，取值于 $[1,N_0]$。令 $\nu_2(s) = \#\{c : \mathrm{len}(s,c)\ge 2\}$ 与 $\mathrm{size}(s) = \sum_c \mathrm{len}(s,c)$。设 $TT$ 是位点的一个集合（顶部位点；Lean 中字母 $TT$ 既用于此集合也用于上文的指标集 $\mathcal{T}$）。多项式为 $P = \prod_s \prod_c \det\big(X_{s,i,I_{s,c}(k)}\big)_{i,k<\mathrm{len}(s,c)}$，对选定的列 $I_{s,c}(k) < N_1$。顶部位点处行 $i=0$ 是一顶行（top row）；它在 $P$ 的每个单项式中的次数为 $\nu_1(s)$。令

$$
\mathrm{cap}(s) = \begin{cases} \nu_2(s), & s\in TT\\ \nu_1(s), & s\notin TT,\end{cases} \qquad
D(s) = \begin{cases} \mathrm{size}(s)-\nu_1(s), & s\in TT\\ \mathrm{size}(s), & s\notin TT.\end{cases} \tag{III.81}
$$

令 $d_{\mathrm{top}}(s)$ 为最小的奇 $e\ge 1$ 使 $s+e\in TT$，或为 $\infty$。令 $W(s)$ 为在满足 $\ell^i \le \mathrm{size}(s-i)$ 的奇 $i\ge 1$ 上 $\mathrm{cap}(s-i)$ 的最大者（若不存在则为零）；此处 $i$ 取遍一切奇整数 $\ge 1$，而不只是 $i<d$（Lean：`Wcap`）。令 $\gamma = \ell/(\ell^2-1)$，$\rho = 1/(\ell^2-1)$，于是 $\gamma = \sum_{h\ \mathrm{odd}}\ell^{-h}$ 且 $\gamma+\rho = 1/(\ell-1)$。Lean 定理的指数为

$$
B = \sum_{s\in TT}\big(\mathrm{top}(s) - \gamma W(s)\big) + F(D) - dN_0N_1(\log_\ell \bar a + 1), \tag{III.82}
$$

$$
\mathrm{top}(s) = \sum_{\substack{h\ \mathrm{odd}\\ h<d_{\mathrm{top}}(s)}}\left(\frac{\nu_1(s)}{\ell^h} - \mathrm{cap}(s+h)\right)_+ \;+\; \sum_{\substack{h\ \mathrm{odd}\\ h>d_{\mathrm{top}}(s)}}\frac{\nu_1(s)}{\ell^h},
$$

其中 $\bar a\ge 1$ 是整数，满足对一切 $s$ 有 $\mathrm{size}(s)\le \bar a$；而 $F(D)\ge 0$ 是 §5 中定义的某个线性规划的值。`ThmAOp` 在定理 J 所述关于标架的假设下断言 $v(P(\partial)\Theta(0))\ge B$；此处 $P(\partial)\Theta(0) = \sum_\kappa P_\kappa\,\kappa!\,\Theta_\kappa$，如同第二部分 (6.2) 中那样，$\Theta$ 按变量 $X$ 展开。

**一个顶部位点。** 若 $TT = \{s_0\}$，则 $d_{\mathrm{top}}(s_0) = \infty$，因为 $d$ 为偶数。取 $A = \nu_1(s_0)$ 与 $w_h = \nu_1(s_0+h)$，该界读作

$$
v(P(\partial)\Theta(0)) \;\ge\; \sum_{h\ \mathrm{odd}}\left(\frac{A}{\ell^h} - w_h\right)_+ - \gamma W(s_0) + F(D) - dN_0N_1(\log_\ell \bar a + 1). \tag{III.83}
$$

这就是 (I.19)：$A$ 是所选位处第一行的长度，而 $w_h$ 是在由 Frobenius 的 $h$ 次幂再复合共轭所到达的位处的子式个数。

## 2. 权，以及对数之逆（Weights, and the inverse of the logarithm）

**权。** 设 $f = \sum_n f_n X^n$ 是有限多个变量 $X_i$ 的幂级数，系数在 $K$ 中。设 $r = (r_i)$ 是实数 $\ge 0$，$w$ 是实数。记 $n\cdot r = \sum_i n_i r_i$ 与 $|n| = \sum_i n_i$。我们说 $f$ 在半径 $r$ 处具有权 $w$，并记 $f\in\mathcal{W}(r,w)$，是指 $v(f_n)\ge w - n\cdot r$ 对一切 $n$ 成立。这表示 $f$ 在多圆盘 $v(X_i)\ge r_i$ 上的 Gauss 范数至多为 $\ell^{-w}$。（Lean：`WtGe`。）以下规则直接由 $v(x+y)\ge \min(v(x),v(y))$ 得到。

(W1) 若 $f\in\mathcal{W}(r,w)$ 且 $h\in\mathcal{W}(r,w')$，则 $fh\in\mathcal{W}(r,w+w')$。若 $r\le r'$，则 $\mathcal{W}(r,w)\subset\mathcal{W}(r',w)$。

(W2) 若 $f\in\mathcal{W}(r,w)$，且级数 $a_i$ 无常数项并满足 $a_i\in\mathcal{W}(r',r_i)$，则 $f(a)\in\mathcal{W}(r',w)$。（一个单项式 $f_n a^n$ 落在 $\mathcal{W}(r',\,w-n\cdot r+n\cdot r)$ 中。）

(W3) 若 $Y$ 无常数项且 $Y\in\mathcal{W}\big(r,\,1/(\ell-1)\big)$，则 $\exp(Y)-1$ 与 $\log(1+Y)$ 落在 $\mathcal{W}\big(r,\,1/(\ell-1)\big)$ 中。

(W4) $fh$、$\exp(Y)$ 与 $\log(1+Y)$ 中 $X^\kappa$ 的系数只依赖于 $X^n$（$n\le\kappa$）的系数；故 (W1) 与 (W3) 在把"对一切 $n$"换成"对一切 $n\le\kappa$"后仍成立。





<!-- p.83 -->

关于 (W3)：$Y^k\in\mathcal{W}\big(r,\,k/(\ell-1)\big)$，且 $v(k)\le v(k!) = (k-\sigma_\ell(k))/(\ell-1)\le (k-1)/(\ell-1)$，其中 $\sigma_\ell(k)\ge 1$ 是 $k$ 的 $\ell$ 进制各位数字之和。故 $Y^k/k!$ 与 $Y^k/k$ 落在 $\mathcal{W}\big(r,\,1/(\ell-1)\big)$ 中。（Lean：`MulWtLe`、`RadMono`、`SubstWt`、`LogStep`。Lean 陈述 `ExpWtLe` 不是 (W3)；它给出级数之指数在 $\kappa$ 处截断时的权 $0$，这正是命题 5 所用的。）

**引理 1 (Lemma 1)**（对数之逆）。设 $\mathcal{Y}$ 是有限集，$\pi:\mathcal{Y}\to\mathcal{Y}$ 是映射。对 $y\in\mathcal{Y}$ 令

$$
L_y(X) = \sum_{e\ge 0}\ell^{-e}X^{\ell^e}_{\pi^e(y)}. \tag{III.84}
$$

存在唯一一族无常数项的幂级数 $g = (g_y)$，满足对一切 $y$ 有 $L_y(g) = X_y$。它满足 $g_y\in\mathcal{W}(\rho,\rho)$，其中每个变量的半径都是 $\rho$：

$$
v\big(g_y\text{ 中 }X^n\text{ 的系数}\big) \;\ge\; -(|n|-1)\rho. \tag{III.85}
$$

*证明。* 方程为 $g_y = X_y - \sum_{e\ge 1}\ell^{-e}g^{\ell^e}_{\pi^e(y)}$。它按 $|n|$ 归纳地确定各系数，因为 $e\ge 1$ 的项只涉及较低次数的系数。界对 $|n|=1$ 成立。设 $|n|\ge 2$ 且 $r = \ell^{2e}$，$e\ge 1$。一个 $r$ 次幂中 $X^n$ 的系数是 $r$ 个系数的乘积之和，这些乘积的次数 $|n_1|,\dots,|n_r|\ge 1$ 且和为 $|n|$。由归纳，这样的乘积赋值至少为 $- (|n|-r)\rho$。除以 $\ell^e$ 的代价为 $e$，而 $e\le 1+\ell^2+\dots+\ell^{2(e-1)} = (r-1)\rho$。$\square$

这就是第二部分 §2 在多变量情形下的版本。（Lean：`GenLogWeight`、`generalized_log_weight`；级数 (III.84) 是 `genLog`。又有 $g(L(X)) = X$：`GenLogInverse`。）在一元情形（$\pi$ 为恒等），一个计算对 $\ell = 3,5,7$ 与直到 $801,1201,1201$ 的一切次数确认了 (III.85)：$v(g_n)+(n-1)\rho$ 的最小值为 $0$，恰在 $n = \ell^{2e}$ 处取得。该界无法改进。

## 3. 从整性到 $\beta$ 的界（From integrality to a bound for $\beta$）

在 (III.80) 中，因子 $U(g(Z))$ 落在 $\mathcal{W}(\rho,0)$ 中，由引理 1 与 (W2)。乘以 $\kappa!$ 之后，这给出 §I.3 的指数 $|\kappa|\big(1/(\ell-1)-\rho\big) = |\kappa|\gamma$。为使指数因子也能同样好，由 (W3)，级数 $\beta$ 应在半径 $\rho$ 处具有权 $1/(\ell-1)$。整性直接只给出权 $\rho$。从 $\rho$ 到 $1/(\ell-1)$ 的增益正是本段的内容。它用到单项式的次数被 $\ell+1$ 整除。下面给出的证明还用到系数落在一个值群为 $\mathbb{Z}$ 的域中（一个非分歧域）；源码带有此假设（`Unram`，在 `BHyp` 中），此处把它保留为 (B1)。这些陈述并不需要它：见定理 J 之后的附注。

**假设 (B)。** 设 $K_0\subset K$ 是子域，满足 $v(K_0^\times) = \mathbb{Z}$。设 $\zeta\in K$ 是 $\ell^d-1$ 次本原单位根。对由 $0\le s<d$ 表示的位点 $s$，令 $\mathrm{lw}(s) = (-1)^s\ell^s$（这些字母取自 Lean）。级数 $\beta$（变量为 $X_s$，$s\in\mathbb{Z}/d$）满足：(B1) 其系数落在 $K_0$ 中；(B2) $\beta\big((\zeta^{\mathrm{lw}(s)}X_s)_s\big) = \beta(X)$；(B3) $\beta$ 的每个单项式在偶数位点的变量中次数 $\ge 1$、在奇数位点的变量中次数 $\ge 1$，且总次数 $\ge 3$；(B4) 对两个级数

$$
\begin{aligned}
\Delta_1\beta &= \beta(x_{\mathrm{ev}}+y_{\mathrm{ev}},\,x_{\mathrm{od}}) - \beta(x_{\mathrm{ev}},x_{\mathrm{od}}) - \beta(y_{\mathrm{ev}},x_{\mathrm{od}}),\\
\Delta_2\beta &= \beta(x_{\mathrm{ev}},\,x_{\mathrm{od}}+y_{\mathrm{od}}) - \beta(x_{\mathrm{ev}},x_{\mathrm{od}}) - \beta(x_{\mathrm{ev}},y_{\mathrm{od}}),
\end{aligned} \tag{III.86}
$$

其中偶数（相应地奇数）位点处的变量被加倍，级数 $\exp(\Delta_i\beta)\circ L$ 的一切系数赋值 $\ge 0$。此处 $L$ 是加倍变量集上的 (III.84)，$\pi$ 为位点的平移 $s\mapsto s-2$。（Lean：`BHyp`；$\Delta_1,\Delta_2$ 是 `de1`、`de2`；$L$ 是 `letterLog`。）假设 (B4) 说，$\exp(\Delta_i\beta)$ 在写成形式群坐标 $T = g(X)$ 后变为整的。此处从源码予以采用。

**引理 2 (Lemma 2)**（量子化）。设 $c\in K_0$，$N$ 是被 $\ell+1$ 整除的整数。若 $v(c)\ge\rho - N\rho$，则 $v(c)\ge 1/(\ell-1)-N\rho$。





<!-- p.84 -->

*证明。* 设 $c\ne 0$，$k = v(c)\in\mathbb{Z}$，$N = (\ell+1)m$。把 $k\ge \rho - (\ell+1)m\rho$ 乘以 $\ell^2-1$：

$$
(\ell+1)\big(k(\ell-1)+m\big) \;\ge\; 1. \tag{III.87}
$$

数 $z = k(\ell-1)+m$ 是整数，且 $(\ell+1)z\ge 1$；故 $z\ge 1$。把 $z\ge 1$ 除以 $\ell-1$：$k\ge 1/(\ell-1)-m/(\ell-1) = 1/(\ell-1)-N\rho$。$\square$

此处 $k$ 是系数的赋值，$m$ 是其次数除以 $\ell+1$。该假设失去了因子 $\ell+1$，因为 $N\rho = m/(\ell-1)$ 的分母只有 $\ell-1$。（Lean：`Quant`、`weightQuantization`；步骤 $(\ell+1)z\ge 1\Rightarrow z\ge 1$ 位于 `OneLetterRadiusIdentity.lean` 第 83–91 行。Lean 陈述 `Quant` 以环面的同余为假设，即在引理 3 证明的记号下 $\ell^d-1$ 整除 $\sum_x n_x\,\mathrm{lw}(s_x)$；它没有 $\ell+1$ 整除 $N$ 这一假设。）没有整除性时结论不成立：对 $N=1$，值 $k=0$ 被允许，而 $1/(\ell-1)-\rho>0$。

**引理 3 (Lemma 3)。** 设 (B) 成立。则 $\Delta_1\beta$ 与 $\Delta_2\beta$ 落在 $\mathcal{W}\big(\rho,\,1/(\ell-1)\big)$ 中。

*证明。* 设 $\Delta$ 是其中之一，$E = \exp(\Delta)\circ L$。由 (B3)，$\Delta$ 无常数项，故 $E$ 的常数项为 $1$。由于 $L\circ g$ 是恒等，$\exp(\Delta)-1 = (E-1)\circ g$。由 (B4)、引理 1 与 (W2)，$E-1$ 的一个次数 $j\ge 1$ 的单项式贡献一个落在 $\mathcal{W}(\rho,j\rho)\subset\mathcal{W}(\rho,\rho)$ 中的级数。故 $\exp(\Delta)-1\in\mathcal{W}(\rho,\rho)$。由 (B1)，其系数落在 $K_0$ 中。由 (B2)，当位于位点 $s$ 的每个变量乘以 $\zeta^{\mathrm{lw}(s)}$ 时，$\Delta$ 与 $\exp(\Delta)$ 不变。于是系数非零的单项式 $X^n$ 满足 $\sum_x n_x\,\mathrm{lw}(s_x)\equiv 0$ 模 $\ell^d-1$，其中 $s_x$ 是变量 $x$ 的位点。现在 $\ell+1$ 整除 $\ell^d-1$，因为 $d$ 为偶数，且 $\mathrm{lw}(s)\equiv(-1)^s(-1)^s = 1$ 模 $\ell+1$。故 $\ell+1$ 整除 $|n|$。引理 2 给出 $\exp(\Delta)-1\in\mathcal{W}\big(\rho,\,1/(\ell-1)\big)$，而 (W3) 对 $\Delta = \log\big(1+(\exp(\Delta)-1)\big)$ 给出同样结论。$\square$

（Lean：`asmS_diff`，在 `ConstantCoeffEvenDerivativeEqZero.lean` 中，其中 `ExpDeInv` 用于整除性。）一个计算在一元情形检验了引理 1–3 的链条：对 $Y = \varphi(g(X))$，其中 $\varphi$ 是 $T^{\ell+1}$ 中的整级数，且 $\Delta = \log(1+Y)$，在 $n\le 240$ 上 $v(\Delta_n)-\big(1/(\ell-1)-n\rho\big)$ 的最小值对 $\ell = 3,5,7$ 为 $0$，在 $n = \ell+1$ 处取得。对 $\varphi(T) = T$，该界不成立（最小值为 $-11/8$、$-29/24$、$-55/48$）。

**引理 4 (Lemma 4)**（从差分到 $\beta$）。设 (B) 成立。称一个单项式为例外（exceptional），若它是 $X_s^{\ell^\alpha}X_{s'}^{\ell^{\alpha'}}$，其中 $s$ 偶、$s'$ 奇、$(\alpha,\alpha')\ne(0,0)$，且 $s+\alpha = s'+\alpha'$ 于 $\mathbb{Z}/d$ 中。则 $\beta$ 的每个系数 $c_n$ 满足

$$
v(c_n) \;\ge\; \frac{1}{\ell-1} - |n|\rho - \mathrm{ex}(n), \qquad \mathrm{ex}(n) = 1 \text{ 若 } X^n \text{ 例外，}\ \mathrm{ex}(n) = 0 \text{ 否则}. \tag{III.88}
$$

*证明。* 写 $X^n = X_{\mathrm{ev}}^{u}X_{\mathrm{od}}^{u'}$，其中多指标 $u,u'$ 分别在偶数位点与奇数位点上。由 (III.86)，$\Delta_1\beta$ 中 $x_{\mathrm{ev}}^{u-j}y_{\mathrm{ev}}^{j}x_{\mathrm{od}}^{u'}$ 的系数是 $c_n\prod\binom{u_s}{j_s}$，对每个满足 $0\le j\le u$、$j\ne 0$、$j\ne u$ 的 $j$。由引理 3，$v(c_n)\ge 1/(\ell-1)-|n|\rho-\mu(u)$，其中 $\mu(u)$ 是这种二项式系数乘积的最小赋值；此式在 $|u|\ge 2$ 时成立。若 $u$ 涉及两个位点，取 $j$ 在一个位点等于 $u$、其余为零：$\mu(u)=0$。设 $u$ 支撑在一个位点上，且 $u_s$ 不是 $\ell$ 的幂。若 $u_s$ 在 $\ell$ 进制下至少有两个非零数字，令 $j$ 为其首位数字乘以相应的 $\ell$ 的幂；若 $u_s$ 是 $\ell^k$ 乘以 $2$ 与 $\ell-1$ 之间的一个数字，令 $j = \ell^k$。由 Lucas 同余，$\binom{u_s}{j}$ 与 $\ell$ 互素，故 $\mu(u)=0$。若 $u_s = \ell^\alpha$ 且 $\alpha\ge 1$，则 $\mu(u)=1$，在 $j = \ell^{\alpha-1}$ 处取得。对 $u'$ 与 $\Delta_2\beta$ 同样成立。由 (B3)，$|u|\ge 2$ 或 $|u'|\ge 2$。故 $\mathrm{ex}(n)=0$，除非 $u$ 与 $u'$ 各自是一个位点处 $\ell$ 的幂，且二者不同时为 $1$。在那个情形 $X^n = X_s^{\ell^\alpha}X_{s'}^{\ell^{\alpha'}}$，而若 $c_n\ne 0$，则 (B2) 给出 $\ell^{s+\alpha}\equiv\ell^{s'+\alpha'}$ 模 $\ell^d-1$，即 $s+\alpha = s'+\alpha'$ 于 $\mathbb{Z}/d$ 中。$\square$

（Lean：该陈述是 `LemmaS`，证明为 `lemmaS`；引理 4 的那一步是 `BinomExtract`。上述引理 4 的证明是我们的；没有阅读 `BinomExtract` 的 Lean 证明。关于二项式系数的事实对 $u_s\le 1500$ 做过检验。）于是 $\beta$ 具有所需的权 $1/(\ell-1)$，除了





<!-- p.85 -->

在例外单项式处，那里缺少一个单位。例外单项式把一个位点 $s$ 与位点 $s' = s+(\alpha-\alpha')$ 配对，位于一个奇数距离上。它们正是下一段中各权的来由。

## 4. 一个 Taylor 系数，带变量上的权（One Taylor coefficient, with weights on the variables）

**命题 5 (Proposition 5)。** 设 (B) 成立。设 $X_i$（$i\in\iota$）是有限多个变量。设 $Z_y = \sum_i M_{y,i}X_i$ 是线性形式，满足 $v(M_{y,i})\ge 0$，对 (III.80) 的每个变量 $Z_y$ 各一个；并设 $\Theta$ 是 (III.80) 按变量 $X$ 写出的形式。令 $\mathcal{B} = \sum_{s,q,c}\beta\big((Z_{s,q,c})_s\big) = \sum_n \mathcal{B}_n X^n$。设 $\kappa$ 是一个多指标，$r_i\ge 0$ 是实数，使

$$
\ell^\alpha r_i + \ell^{\alpha'} r_j \;\ge\; 1 \qquad \text{每当 } X_i^{\ell^\alpha}X_j^{\ell^{\alpha'}} \text{ 整除 } X^\kappa \text{ 且 } v\big(\mathcal{B}_{\ell^\alpha e_i + \ell^{\alpha'}e_j}\big) < \frac{1}{\ell-1} - (\ell^\alpha+\ell^{\alpha'})\rho. \tag{III.89}
$$

$i=j$ 的情形包含在内；此时单项式为 $X_i^{\ell^\alpha+\ell^{\alpha'}}$。于是，以 $\lambda(k) = \lfloor\log_\ell k\rfloor+1$（$k\ge 1$）且 $\lambda(0)=0$，

$$
v(\kappa!\,\Theta_\kappa) \;\ge\; \sum_i \kappa_i(\gamma - r_i) - \sum_i \lambda(\kappa_i). \tag{III.90}
$$

*证明。* 首先，$\mathcal{B}_n$ 的赋值 $\ge 1/(\ell-1)-|n|\rho$，除非 $n = \ell^\alpha e_i + \ell^{\alpha'}e_j$ 对某组 $i,j,\alpha,\alpha'$（允许 $i\ne j$）；而总有 $\ge 1/(\ell-1)-1-|n|\rho$。确实，由 (III.88) 与 (W2)，只有 $\beta$ 的例外单项式 $c\,X_s^{\ell^\alpha}X_{s'}^{\ell^{\alpha'}}$ 起作用。对线性形式 $Z = \sum_i M_iX_i$，有 $Z^{\ell^\alpha} = \sum_i M_i^{\ell^\alpha}X_i^{\ell^\alpha} + \ell R$，其中 $R$ 是系数赋值 $\ge 0$ 的多项式。故 $Z^{\ell^\alpha}Z^{\ell^{\alpha'}}$ 中除 $X_i^{\ell^\alpha}X_j^{\ell^{\alpha'}}$ 以外的所有单项式都带一个因子 $\ell$。现在令 $r_i' = \rho + r_i$。对 $n\le\kappa$ 我们得到 $v(\mathcal{B}_n)\ge 1/(\ell-1)-n\cdot r'$：若 $v(\mathcal{B}_n)\ge 1/(\ell-1)-|n|\rho$ 则显然；否则 $n = \ell^\alpha e_i + \ell^{\alpha'}e_j$，且由 (III.89) 有 $n\cdot r' = |n|\rho + \ell^\alpha r_i + \ell^{\alpha'}r_j \ge |n|\rho + 1$。由 (W3) 与 (W4)，$\exp(\pm\mathcal{B})$ 中 $X^n$（$n\le\kappa$）的系数赋值 $\ge -n\cdot r'$。由引理 1 与 (W2)、(W1)，因子 $U(g(Z))$ 落在 $\mathcal{W}(\rho,0)\subset\mathcal{W}(r',0)$ 中。由 (W1)，$v(\Theta_\kappa)\ge -\kappa\cdot r'$。最后 $v(k!) = (k-\sigma_\ell(k))/(\ell-1)\ge k/(\ell-1)-\lambda(k)$，且 $1/(\ell-1)-\rho = \gamma$。$\square$

（Lean：`LemmaR`，第一步用 `PureCross`，最后一步用 `FactVal`；Lean 的损失为 $|\iota|(\log_\ell|\kappa|+1)$。`LemmaR` 比命题 5 多一个假设：每个变量 $X_i$ 属于一个位点。命题 5 不需要它。陈述 `LemmaR` 在档案中，证明为 `lemmaR_of`，但依赖计算表明 `LemmaR` 不在最终定理所依赖的声明之中。命题 5 在此独立证明。按名称的出现情况，该链条使用 `LemmaRA`。）每个变量都从增益 $\gamma$ 中支付其半径 $r_i$。只有在存在一个例外单项式、其系数不能被多一个 $\ell$ 的幂整除时，才需要这些半径。

**一个变量。** 取一个变量 $X$ 与 $\Theta = U(g(X))\exp(\mathcal{B}(X))$，其中对 $n\notin S$ 有 $v(\mathcal{B}_n)\ge 1/(\ell-1)-n\rho$，对 $n\in S = \{\ell^\alpha+\ell^{\alpha'} : \alpha+\alpha'\ \text{奇}\}$ 有 $v(\mathcal{B}_n)\ge 1/(\ell-1)-1-n\rho$。命题 5 证明的后半部分适用于这样的级数：所需的是对 $n\in S$、$n\le\kappa$ 有 $nr\ge 1$。$S$ 的最小元素是 $\ell+1$，故 $r = 1/(\ell+1)$ 即可，而 $\gamma - 1/(\ell+1) = \rho$。于是

$$
v(\kappa!\,\Theta_\kappa) \ge \kappa\gamma - \lambda(\kappa)\ \text{若 } \mathcal{B} \text{ 在 } S \text{ 中无项}, \qquad v(\kappa!\,\Theta_\kappa) \ge \kappa\rho - \lambda(\kappa)\ \text{一般情形}. \tag{III.91}
$$

在第一种情形，阶乘贡献 $\kappa/(\ell-1) = \kappa(\gamma+\rho)$，而函数耗费 $\kappa\rho$。在第二种情形，例外项可额外耗费 $\kappa/(\ell+1)$。（Lean，对第二种：`OneLetterRadius`。Lean 陈述 `OneLetterR` 通过一个整矩阵处理多变量，指数为 $(\mathrm{sgn}/2)\sum\beta(Z,ep\cdot Z)$。）一个计算以精确有理算术对 $\ell = 3,5,7$ 与一切 $\kappa\le 240$ 检验 (III.91)，其中 $U$ 是随机级数，其整系数在 $\ell$ 处为单位，且 $\mathcal{B}_n$ 取所允许的最小赋值。左边减右边在 $\kappa$ 上的最小值，在第一种情形为 $1/4$、$1/6$、$1/8$，在





<!-- p.86 -->

第二种情形为 $3/4$、$5/6$、$7/8$。在第二种情形第一个界失效：在 $\kappa = 240$ 处，左边比 $\kappa\gamma-\lambda(\kappa)$ 低 $57$、$37$、$28$。所以代价 $\kappa/(\ell+1)$ 在此模型中确实存在（$240/(\ell+1) = 60,40,30$）。

## 5. 权的选择（The choice of the weights）

在命题 5 中界为 $\sum_i\kappa_i(\gamma-r_i)$，而半径在 (III.89) 的约束下可自由选取。指数 (III.82) 来自一种半径的选取。其中涉及两个初等的最优化。

**引理 6 (Lemma 6)**（顶部半径）。设 $A\ge 0$，对奇 $j\ge 1$ 设 $c_j\ge 0$，并设 $J\ge 1$ 为奇。存在 $\omega\ge\ell^{-J}$ 使

$$
A\omega + \sum_{\substack{j\ \mathrm{odd}\\ j<J}} c_j\,(1-\ell^j\omega)_+ \;\le\; \sum_{\substack{j\ \mathrm{odd}\\ j<J}} \min\left(c_j,\frac{A}{\ell^j}\right) + \frac{A}{\ell^J}. \tag{III.92}
$$

从而

$$
A(\gamma-\omega) - \sum_{\substack{j\ \mathrm{odd}\\ j<J}} c_j\,(1-\ell^j\omega)_+ \;\ge\; \sum_{\substack{j\ \mathrm{odd}\\ j<J}}\left(\frac{A}{\ell^j}-c_j\right)_+ + \sum_{\substack{j\ \mathrm{odd}\\ j>J}}\frac{A}{\ell^j}. \tag{III.93}
$$

*证明。* 设 $j_0$ 是最小的奇 $j<J$ 满足 $c_j\ge A/\ell^j$；若不存在则 $j_0 = J$。取 $\omega = \ell^{-j_0}$。在 (III.92) 左边，$j\ge j_0$ 的项消失，而每个 $j<j_0$ 的项至多为 $c_j = \min(c_j,A/\ell^j)$。项 $A\omega = A/\ell^{j_0}$ 在 $j_0<J$ 时等于 $\min(c_{j_0},A/\ell^{j_0})$，在 $j_0 = J$ 时是右边的最后一项。对 (III.93) 用 $\gamma A = \sum_{j\ \mathrm{odd}}A/\ell^j$ 与 $x-\min(c,x) = (x-c)_+$。$\square$

（档案把此陈述收为 `TopRadius`，以相同的 $\omega$ 选取证明为 `top_radius_holds`。依赖计算表明二者都不在最终定理所依赖的声明之中。引理 6 在此独立证明。最终定理用于顶行项的声明已通过阅读证明项确定：它是 `asmA_top`，`thmAOp` 的证明经由 `thmAJetA` 与 `rowRadiusAssembly` 到达它；该路线上单个 Taylor 系数的界是 `lemma_R_log_loss`。该引理在 20000 个随机情形上做过检验。）此处 $\omega$ 是长度为 $A$ 的顶行的变量的半径，而 $c_j$ 界住位点 $s+j$ 处那些经一个例外单项式与顶行链接的各变量中的次数。由 (III.89)，这样的变量需要半径 $(1-\ell^j\omega)_+$。(III.93) 的右边，连同它的两个和，在 $A = \nu_1(s)$、$c_j = \mathrm{cap}(s+j)$、$J = d_{\mathrm{top}}(s)$ 时就是 (III.82) 的 $\mathrm{top}(s)$：(III.93) 的第二个和（对奇 $j>J$）就是 $\mathrm{top}(s)$ 定义中的第二个和。该引理断言存在合适的 $\omega$，而非对每个 $\omega\ge\ell^{-J}$ 都有 (III.93)。若 $d_{\mathrm{top}}(s) = \infty$ 且左边只出现满足 $\ell^j\le A$ 的 $j$，同样的选取（若无 $j_0$ 则取 $\omega = 0$）在右边给出 $\sum_{j\ \mathrm{odd}}(A/\ell^j-c_j)_+$。

**线性规划。** 设 $D:\mathbb{Z}/d\to\mathbb{R}_{\ge 0}$。一个流（flow）是一族 $\psi(s,i)\ge 0$，对位点 $s$ 与奇 $i<d$，满足

$$
\sum_i \ell^i\psi(s,i) + \sum_i \psi(s-i,i) \;\le\; D(s) \qquad \text{对一切 } s. \tag{III.94}
$$

令 $\mathrm{maxFlow}(D)$ 为 $\sum_{s,i}\psi(s,i)$ 在一切流上的上确界，$F(D) = \gamma\sum_s D(s) - \mathrm{maxFlow}(D)$。一个对偶（dual）是一族 $0\le\sigma(s)\le 1$，满足 $\ell^i\sigma(s)+\sigma(s+i)\ge 1$ 对一切 $s$ 与一切奇 $i<d$。（Lean：`IsFlow`、`Fnum`、`IsDual`；以及用于别处所用形式的 `lpF_eq_Fnum`。）

**弱对偶性，在此证明。** 对流 $\psi$ 与对偶 $\sigma$，

$$
\sum_{s,i}\psi(s,i) \;\le\; \sum_{s,i}\psi(s,i)\big(\ell^i\sigma(s)+\sigma(s+i)\big) = \sum_s \sigma(s)\left(\sum_i\ell^i\psi(s,i)+\sum_i\psi(s-i,i)\right) \;\le\; \sum_s \sigma(s)D(s). \tag{III.95}
$$

于是对每个对偶 $\sigma$ 有 $\sum_s D(s)(\gamma-\sigma(s))\le F(D)$。





<!-- p.87 -->

**强对偶性，引用。** 对 $\ell\ge 3$ 与偶 $d$，存在对偶 $\sigma$ 使 $\sum_s D(s)(\gamma-\sigma(s)) = F(D)$，且 $\ell^j\sigma(s)+\sigma(s+j)\ge 1$ 对一切奇 $j\ge 1$ 成立（Lean：`strongDuality`，类型 `LemmaFa`）。对具有最后一条性质的对偶，若 $s+\alpha = s'+\alpha'$ 且 $\alpha+\alpha'$ 为奇，则

$$
\ell^\alpha\sigma(s) + \ell^{\alpha'}\sigma(s') \;\ge\; 1: \tag{III.96}
$$

若 $\alpha>\alpha'$，这是 $\ell^{\alpha'}$ 乘以 $\ell^{\alpha-\alpha'}\sigma(s)+\sigma(s+(\alpha-\alpha'))\ge 1$；若 $\alpha'>\alpha$，交换 $(s,\alpha)$ 与 $(s',\alpha')$ 的角色（且 $\alpha\ne\alpha'$，因为 $\alpha+\alpha'$ 为奇）。故这样的 $\sigma$，用作位点 $s$ 处一切变量的半径，满足 (III.89)。

**长度为二的轨道，在此证明。** 设 $d=2$。则

$$
\mathrm{maxFlow}(D) = \min\left(D_0,\ D_1,\ \frac{D_0+D_1}{\ell+1}\right), \quad
F(D) = \begin{cases} \rho(D_0+D_1), & D_1/\ell \le D_0 \le \ell D_1,\\ \gamma D_0 - (1-\gamma)D_1, & \ell D_1 \le D_0,\\ \gamma D_1 - (1-\gamma)D_0, & \ell D_0 \le D_1. \end{cases} \tag{III.97}
$$

确实，在第一种情形 $\psi = \big((\ell D_0-D_1)/(\ell^2-1),\,(\ell D_1-D_0)/(\ell^2-1)\big)$ 是流，而 $\sigma = (1/(\ell+1),\,1/(\ell+1))$ 是对偶，二者之值均为 $(D_0+D_1)/(\ell+1)$；在第二种情形 $\psi = (D_1,0)$ 而 $\sigma = (0,1)$，值为 $D_1$；第三种情形是对称的。由 (III.95)，这些是最优的。这些对偶对一切奇 $i$ 满足不等式。（在 20000 个情形上精确检验过，并对 $d=2,4,6$ 数值检验了强对偶性。）注意 $F(D)$ 不是 $\sum_{h\ \mathrm{odd}}(D_0/\ell^h-D_1)_+$：对 $\ell=5$ 与 $D=(1000,10)$，二者为 $200.42$ 与 $190$；对 $D=(1000,250)$，二者为 $52.08$ 与 $0$。有 $F(D)\ge\sum_{h\ \mathrm{odd}}(D_0/\ell^h-D_1)_+$，等号仅当 $D_1=0$。在源码中，形如 (III.76) 的和式就是项 $\mathrm{top}(s)$。此处它来自引理 6；在最终定理的路线上它是陈述 `asmA_top`。该线性规划支配顶行以外的各行。

**定理 J (Theorem J)。** 设 (B) 成立，$\ell$ 为奇素数，$d\ge 2$ 为偶。设形状、集合 $TT$、多项式 $P$ 与整数 $\bar a$ 如 §1。称一行 $(s,i)$ 为普通行（ordinary），若它不是顶行。称一个顶部位点 $s_0$、一个奇整数 $j$ 与一个普通行 $(s,i)$ 为链接的（linked），若 $s = s_0+j$，且当 $j>0$ 时 $\ell^j\le\nu_1(s_0)$，当 $j<0$ 时 $\ell^{-j}\le\mathrm{size}(s)$。设 $\mathrm{spec}$ 是从一组普通行到对 $(s_0,j)$ 的单射，使得只要 $\mathrm{spec}(s,i) = (s_0,j)$，就有 $s_0,j,(s,i)$ 链接；该对称为该行的标签（label）。此处 $j$ 是整数，不是模 $d$ 的类：$(s_0,j)$ 与 $(s_0,j+d)$ 是同一个位点的不同标签。设每当 $s_0,j,(s,i)$ 链接且 $(s_0,j)$ 不是 $(s,i)$ 的标签时，标架满足

$$
v\!\left(\sum_q \xi(s_0,0,q)^{\ell^j}\xi(s,i,q)\right)\ge 1\ (j>0), \qquad v\!\left(\sum_q \xi(s_0,0,q)\,\xi(s,i,q)^{\ell^{-j}}\right)\ge 1\ (j<0). \tag{III.98}
$$

则 $v(P(\partial)\Theta(0))\ge B'$，其中 $B' = \sum_{s\in TT}\big(\mathrm{top}(s)-\gamma W(s)\big) + F(D) - \max_\kappa\sum_y\lambda(\kappa_y)$，最大值取在 $P$ 的单项式 $X^\kappa$ 上，求和取在变量 $y$ 上。这就是该证明给出的损失。由于 $\sum_y\lambda(\kappa_y)\le dN_0N_1(\log_\ell\bar a+1)$，有 $B'\ge B$，其中 $B$ 如 (III.82)，即 Lean 陈述的指数。对 $d=2$ 这在此证明；对 $d\ge 4$ 该证明使用引用的强对偶性。

*证明。* 由于 $P$ 有整系数，只需对 $P$ 的每个单项式 $X^\kappa$ 证明 $v(\kappa!\Theta_\kappa)\ge B'$。行列式对每一行是线性的。故 $X^\kappa$ 在行 $(s,i)$ 的各变量中的次数是满足 $\mathrm{len}(s,c)>i$ 的 $c$ 的个数。它对 $i=0$ 为 $\nu_1(s)$，对 $i\ge 1$ 至多为 $\nu_2(s)$。因此其次数在顶行为 $\nu_1(s)$，在普通行至多为 $\mathrm{cap}(s)$，而在 $s$ 处的所有普通行合起来为 $D(s)$；且每个 $\kappa_y\le\bar a$。

**半径。** 设 $\sigma$ 是 $D$ 的一个最优对偶，如上。对 $s\in TT$，令 $\omega(s)$ 由引理 6 给出，取 $A = \nu_1(s)$、$c_j = \mathrm{cap}(s+j)$、$J = d_{\mathrm{top}}(s)$（若 $d_{\mathrm{top}}(s) = \infty$ 则用其后的附注）。给顶行的变量以半径 $\omega(s)$。给普通行 $(s,i)$ 的变量以半径 $\sigma(s)$





<!-- p.88 -->

若该行无标签；若其标签为 $(s_0,j)$ 且 $j>0$，则为 $\max(\sigma(s),\,1-\ell^j\omega(s_0))$；若 $j<0$，则为 $\max(\sigma(s),\,\ell^{-|j|})$。（Lean：`rowRad`。）

**条件 (III.89)。** 由 $Z_{s,q,c} = \sum_i\xi(s,i,q)X_{s,i,c}$，一个单项式 $X_y^{\ell^\alpha}X_{y'}^{\ell^{\alpha'}}$（$y = (s,i,c)$，$y' = (s',i',c')$）在 $\mathcal{B}$ 中的系数，当 $c = c'$ 时为 $c_n\sum_q\xi(s,i,q)^{\ell^\alpha}\xi(s',i',q)^{\ell^{\alpha'}}$，否则为 $0$，其中 $c_n$ 是 $\beta$ 中 $X_s^{\ell^\alpha}X_{s'}^{\ell^{\alpha'}}$ 的系数（由 (B3)，若 $s$ 与 $s'$ 同奇偶则它为 $0$）。由 (III.88)，该条件只涉及 $s+\alpha = s'+\alpha'$ 且 $\alpha+\alpha'$ 为奇的情形，并且只当关于 $q$ 的和赋值 $<1$ 时才有内容。若两行都是普通行，它们的半径至少为 $\sigma(s),\sigma(s')$，于是 (III.96) 适用。若两行都是顶行，比如 $\alpha>\alpha'$，则 $d_{\mathrm{top}}(s)\le\alpha-\alpha'$，故 $\ell^\alpha\omega(s)\ge\ell^\alpha\ell^{-(\alpha-\alpha')}\ge 1$。剩下的是一个顶行与一个普通行的情形；由对称性设 $(s,0)$ 为顶行、$(s',i')$ 为普通行，$j = \alpha-\alpha'$，故 $s' = s+j$。设 $j>0$。由于该单项式整除 $X^\kappa$，有 $\ell^j\le\ell^\alpha\le\nu_1(s)$。若 $(s',i')$ 的标签为 $(s,j)$，则 $\ell^\alpha\omega(s)+\ell^{\alpha'}(1-\ell^j\omega(s)) = \ell^{\alpha'}\ge 1$。否则 (III.98) 成立，而 $\sum_q\big(\xi(s,0,q)^{\ell^j}\xi(s',i',q)\big)^{\ell^{\alpha'}} = \big(\sum_q\xi(s,0,q)^{\ell^j}\xi(s',i',q)\big)^{\ell^{\alpha'}}$ 模 $\ell$ 的赋值 $\ge 1$：该条件成为空条件。设 $j<0$。则 $\ell^{|j|}\le\ell^{\alpha'}\le\mathrm{size}(s')$。若标签为 $(s,j)$，则 $\ell^{\alpha'}\ell^{-|j|} = \ell^\alpha\ge 1$。否则 (III.98) 以同样方式适用。

**求和。** 由命题 5，剩下要证明 $\sum_y\kappa_y(\gamma-r_y)\ge\sum_{s\in TT}\big(\mathrm{top}(s)-\gamma W(s)\big)+F(D)$。用 $\max(\sigma,u)\le\sigma+u_+$。$\sigma$ 的项给出 $\sum_s D(s)(\gamma-\sigma(s)) = F(D)$。标签 $(s_0,j)$（$j>0$）每个至多耗费 $\mathrm{cap}(s_0+j)(1-\ell^j\omega(s_0))_+$，因为 $\mathrm{spec}$ 是单射且一行的次数至多为 $\mathrm{cap}$；与顶行一起，由 (III.93) 这给出 $\mathrm{top}(s_0)$。标签 $(s_0,j)$（$j<0$）每个至多耗费 $\mathrm{cap}(s_0-|j|)\ell^{-|j|}\le W(s_0)\ell^{-|j|}$，而 $\sum_{j\ \mathrm{odd}}\ell^{-j} = \gamma$。(III.90) 中的损失是 $\sum_y\lambda(\kappa_y)$，如同 $B'$ 中。它至多为 $dN_0N_1(\log_\ell\bar a+1)$，因为有 $dN_0N_1$ 个变量且每个 $\kappa_y\le\bar a$。$\square$

（Lean：单个 $\kappa$ 用 `ThmAJetA`，求和用 `ThmAAssembly`，条件用 `ThmARadii`，结果用 `ThmAOp`。Lean 陈述 `ThmAOp` 更一般：它允许在形成子式之前对普通行施加一个整线性算子。这种一般性在此未加证明。该和的不等式在 3000 个随机形状上做过检验。）

**附注。** 以下是对本节测试的观察。它们不加证明地记录，上文不依赖于它们。

(1) *域 $K_0$。* 域 $K_0$、假设 (B1) 与引理 2 未用于引理 3–4、命题 5 与定理 J，唯一的例外是按所写形式对引理 3 的证明。理由如下。该证明中级数 $E = \exp(\Delta)\circ L$ 在环面下不变，因为 $L$ 与它交换。因此 $E-1$ 的每个单项式次数 $j$ 都被 $\ell+1$ 整除，故 $j\ge\ell+1$，而它贡献一个落在 $\mathcal{W}(\rho,j\rho)\subset\mathcal{W}(\rho,(\ell+1)\rho) = \mathcal{W}\big(\rho,\,1/(\ell-1)\big)$ 中的级数。这就是引理 3 的结论。Lean 陈述 `BinomExtract` 也没有 $K_0$。

(2) *强对偶性。* 引自源码的强对偶性是线性规划的对偶定理连同两个初等化简。第一，用 $\min(\sigma,1)$ 替换 $\sigma$ 保持约束不变，且不增加 $\sum_s\sigma(s)D(s)$。第二，对奇 $i\ge d$，写 $i = i'+kd$，其中 $i'$ 奇且 $1\le i'<d$；于是 $\ell^{i'}\sigma(s)+\sigma(s+i)\ge\ell^{i'}\sigma(s)+\sigma(s+i')\ge 1$，故每个对偶对一切奇 $i\ge 1$ 满足这些不等式。等号在每个已计算的情形中得到确认（$d = 2,\dots,10$）。

(3) *素数 2。* $\ell$ 为奇这一点未用于本节的证明，且引理 1 对 $\ell = 2$ 成立。对 $\ell = 2$ 没有构造出满足 (B) 的级数，故引理 3–4 与定理 J 未对 $\ell = 2$ 做检验。

**一个例子。** 本节的测试为长度为二的轨道（$d=2$）构造了一个显式级数 $\beta$。设 $\ell\equiv 3 \bmod 4$。设 $E_c$ 是曲线 $Y^2 = X^3 - cX$，其中 $c\in\mathbb{Z}[i]$ 且 $c^{(\ell^2-1)/4}\equiv -1$ 模 $\ell$（$\ell=3$ 与 $11$ 时 $c=-i$，$\ell=7$ 时 $c=-1-i$）。它是双纽线曲线的扭转，即 §I.3 的双纽线正弦所对应的曲线。设 $\sigma_c$ 是 $E_c$ 的 Weierstrass $\sigma$-函数（$g_2 = 4c$，





<!-- p.89 -->

$g_3 = 0$），令 $t = -X/Y$，并置 $m(z) = \log\big(\sigma_c(z)/t(z)\big)$ 与 $\tilde\beta(z,w) = m(z+w)-m(z)-m(w)$。级数 $\beta(X_0,X_1)$ 是 $\tilde\beta$ 在 $(X_0,X_1)\mapsto(\zeta X_0,\,\zeta^{-\ell}X_1)$ 下不变的那一部分；该域为 $K_0 = \mathbb{Q}_\ell(i)$。假设 (B4) 以精确算术检验过：级数 $\exp(\Delta_1\beta)\circ L$ 的系数在 $\ell$ 处为整，直到总次数 $\ell=3$ 时 $84$、$\ell=7$ 时 $72$、$\ell=11$ 时 $144$。(B) 在一切次数成立未被证明；该测试有一个论证的梗概，未写成证明。对此 $\beta$，引理 3 与引理 4 检验到次数 $800$，且在例外单项式处 (III.88) 取等号：那里系数的赋值恰为 $1/(\ell-1)-|n|\rho-1$。故所检验的系数达到一个单位的损失。这表明项 $\mathrm{ex}(n)$ 对已核验的那部分有限级数是尖锐的；若 (B4) 对此例获证，则 (B) 下一切次数的尖锐性将随之成立。定理 J 在此 $\beta$ 上以精确算术对大小为 $1$ 的子式检验，$\ell=3,7,11,19$：该界成立，对 $B$ 与 $B'$ 都成立，在 $1\,041\,934$ 个比较的每一个中都成立，其中 $147\,296$ 个有 $B>0$，$266\,970$ 个有 $B'>0$。在一个位点处大小为 $2$ 的子式所计算的一切情形中也成立。这些检验使用了超出 (B4) 所核验次数的 $\beta$。

**与 §I.4.3 的比较。** 那里的描述是 (III.83)。权 $w_h$ 是 $\mathrm{cap}(s_0+h)$：在由 Frobenius 的 $h$ 次幂复合共轭所到达的位处的子式个数。它以两步进入。第一，$\beta$ 的一个例外单项式由 (III.88) 把 $s_0$ 处的顶行与 $s_0+h$ 处的某一行链接；由 (III.89)，只有这样的链接才强制出一个半径。第二，子式乘积的一个单项式在一行中的次数至多为 $\mathrm{cap}$；这就是 §I.4.3 中"一个子式在一个链接方向上吸收一个导数"的陈述。然后引理 6 把顶行的半径与各链接行的半径相平衡，在每个奇 $h$ 处得到 $(A/\ell^h-w_h)_+$。带 (III.98) 的标签表达出：在每个 $h$ 处，位 $s_0+h$ 上只有一行被链接。第二部分 §6.3 的同余是与 (III.98) 同类的陈述。源码在这一点上未按名称使用它：见 §6 (ii)。

## 6. 此处从源码采用的假设（Assumed here, from the source）

(i) *theta 核的形式 (III.80)，以及假设 (B)。* 在 Lean 中这是陈述 `Loc.AdmB`，在文件 `ProductZerothFirstParts.lean` 中。它说存在一个单位 $e$ 与一个级数 $\beta$，使该核在坐标 $e\cdot L$ 中等于 $U\cdot\exp(\pm\sum\beta)\circ L$，其中 $U$ 为整的（子句 B0；又有 `OrbitThetaExpansion`），系数在 Witt 环的分式域中 (B1)，环面不变性 (B2)，关于次数的条件 (B3)，以及整性 (B4)。最终定理的假设 `hServ.pdv`（`SelectionServed`）并不字面包含 `Loc.AdmB`：它给出 `BeOK`（对每个轨道代表元的 B1–B4）与 `ThetaExpansionAllPlaces`。这些如何给出 `Loc.AdmB` 未阅读。其中没有任何一部分在此得到证明。从 `Loc.AdmB` 到 `BHyp`（`tieB`）的过渡未阅读。

(ii) *标架。* 定理 J 需要一个标号与 (III.98)。在 Lean 中，一次处理所有标架的定理是 `ThmAGauss`：多项式 `frameJet` 在标架变量中的每个系数赋值 $\ge B$，若 $2\log_\ell\bar a+2\le N_0-1$。它的证明（`thmAGauss_of`）提到 `residuallyGenericExists`：存在各项为剩余独立的单位的标架（`IsGeneric`）。另有三个输入作为假设供给它，在 `thmAGauss` 中：假设在域之间的转移（`admissibleTransfer`，类型 `TransferB`）、标架多项式的求值（`FrameJetEval`、`GaussPow`），以及标签的存在性（`labelsExist_statement`，类型 `LabelsExist`）。陈述 `TransferB` 不含标架：它沿一个保范数的域同态搬运 `Unram`、`BHyp`、对数之逆 $g$ 与 $U$ 的整性。这些输入的证明未阅读。第二部分 §6.3 的同余 `key_minor_dvd` 在这一步中未按名称使用：`Formalism/GaussJetBounds` 下没有任何文件





<!-- p.90 -->

提到它。它唯一按名称的使用在它自己的文件中；该文件被 `CoarseMultiplicity` 目录中的 `Loc4ResOfLine` 与 `LiftSubstStart` 导入，而这些未阅读。

(iii) *从 Taylor 系数到所用陈述。* 把 $F(D)$ 与 $\mathrm{top}(s)$ 同构版权重相比较（`normCor7`；`split_bound_eleven_one`，以 `Loc.AdmB` 为条件）；阶乘计数 `StarArith` 与不等式 `BCore`，后者是第二部分 (6.1) 的形式；位点与位的等同以及 $\nu_1$ 与权的等同。然后是 (III.77) 的损失项 $\mathrm{lo}_G$、$\mathrm{fl}_G$；`LinkG_at` 的格（lattice）子句；`stLoss7`；`placesF_min'`。对 `stLoss7` 与 `placesF_min'` 只阅读了陈述。在已阅读的从 `LinkG` 到最终定理的路线上，关于核的赋值的子句是对零链（`linkG_without_kernels`）证明的；`ThmAOp` 如何进入最终定理未阅读。依赖计算表明 `thmAOp` 在最终定理所依赖的声明之中。按名称的出现情况，它经由 `thmAGauss`、`thmA_of`、`split_bound_eleven_one` 与 `sum_over_primes_service`，即经由 `SelectionServed`，到达最终定理。

(iv) *其余素数。* 对充分大的 $x$，类 `inertClass` 的素数至少有 $13$ 个（`thirteen_le`，它以 $x$ 充分大为假设，并使用对小素数的假定分裂 `split_small`）。其他类的素数，以及 $X''$ 以上的素数，由其他子句处理，此处不论。

**本节证明了什么，假定了什么。** 直接证明：引理 1（对数之逆）、引理 2（整性）、引理 6（顶行的最优化）、弱对偶性 (III.95)，以及长度为二的轨道的闭式 (III.97)。在假设 (B) 下有条件证明：引理 3 与引理 4、命题 5，以及 $d=2$ 的定理 J。以 (B) 及引自源码的强对偶性（`strongDuality`）为条件：$d\ge 4$ 的定理 J；此情形未经端到端测试。不加证明地取自源码：§1 中顶层不等式 `LinkG_at` 的转写；theta 核满足 (B)（第 (i) 项）；位点与位之间的词典；标架与标签（第 (ii) 项）；从射流到格的过渡（第 (iii) 项）；其余素数（第 (iv) 项）。定理 J 的证明没有 Lean 陈述 `ThmAOp` 所允许的对普通行的算子。

**与最终定理所依赖的声明的关系。** 由依赖计算，本节中命名或使用的下列声明在其中：`strongDuality`、`weightQuantization`、`lemmaS_of`、`thmAOp`、`binomial_coefficient_extraction`、`lpF_eq_Fnum`、`residuallyGenericExists`、`theorem_A_generic` 与 `gauss_sum_powers`。四个陈述 `TopRadius`、`top_radius_holds`、`LemmaR` 与 `ThmABound` 在档案中，但不被最终定理使用。因此引理 6 与单个 Taylor 系数的加权界（命题 5）在此独立于最终定理的路线得到证明，而最终定理改用声明 `asmA_top` 与 `lemma_R_log_loss`。它们的陈述与引理 6、命题 5 一致：对有限截断，以及对一切奇 $j<J$ 的集合，`asmA_top` 就是把 $\mathrm{top}(s)$ 移到另一边的 (III.93)，其证明取相同的半径（对无限截断它是引理 6 之后的附注；见 §III.6、§4），而命题 5 是这两种系数界中较强的一个。

**尚待撰写的内容。** 从本节的估计到格的过渡在 §III.6 中处理；下面条目中的一些在那里处理，正如该节所述。

(i) $d\ge 4$ 的强对偶性证明（在 Lean 中：紧性与一个分离定理）；见定理 J 之后的附注 (2)。




<!-- p.91 -->

(ii) 带一般行上算子的定理 J，以及关于所有标架的该陈述的推导（ThmA Gauss）；第二部分 §6.3 的同余式的作用。

(iii) 构造的中核（theta kernel）所满足的假设 (B)：一个惰性素数 (inert prime) 处的高度二形式群、级数 $\beta$，以及整性 (B4)。这是整节的算术输入。

(iv) 从定理 J 到 (III.79) 的过渡：上面的条目 (iii) 与 (iv)，连同各项损失。

(v) 对定理 J 之后的例子中的级数 $\beta$ 在所有次数下满足 (B) 的证明，以及一个 $d \ge 4$ 带有例外单项式的例子；据我们所知尚无人知晓。对于 $d \ge 4$，引理 3–4 与定理 J 仅在一个无例外单项式的级数上、以及在组合步骤上被检验过。

(vi) 后续，在源中，最终定理路径上关于单个 Taylor 系数的陈述 lemma_R_log_loss 如何被用来代替命题 5。（文章中的陈述 TopRadius、top_radius_holds、LemmaR 与 ThmA bound 未被它使用。）
