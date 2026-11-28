<!-- p.101 -->

该平移来自记录与映射 $j$。假设 fills 说 $\mathrm{wPart}(j,t,p,i) = \mathrm{wt}_j(\mathrm{cell}(p,t,i))$。置

$$
\mathcal{V}_\infty(j,t,p) = \sum_{i\ \text{odd}} \left( \frac{a_t}{p^i} - \mathrm{wt}_j(\mathrm{cell}(p,t,i)) \right)_+, \tag{III.120}
$$

求和遍历所有奇 $i \ge 1$。(III.76) 中的和 $V(j,t,p)$ 有相同的项，但只取那些 $p^{i-1} \le a_t$ 的项。若所有权重都 $\ge 1$，则 $\mathcal{V}_\infty = V$：$p^i > a_t$ 的项为零，而 (III.76) 包含每个满足 $p^i \le a_t$ 的 $i$。在源中出现的权重都 $\ge 1$（§III.5，§1）。没有这一假设，两个和可能不同；见下面的例子。

**引理 L6（素数上的和）(Lemma L6 (the prime sum))。** 设权重为任意正数。对这些权重，第二部分 (4.1) 中的和为

$$
P_{u,t,j} = \sum_{\substack{p\ \text{signal}\\ \text{或 inertClass}}} 2\log p\ \mathcal{V}_\infty(j,t,p) \;+\; \log d \sum_{i\ge 1}\left(\frac{a_t}{d^i} - \mathrm{wt}_j(\mathrm{cell}(d,t,i))\right)_+. \tag{III.121}
$$

*证明。* 在 (4.1) 中 $p^i$ 的系数是 $(1-\chi_d(p^i))\log p$。对 $p \ne d$，当 $\chi_d(p) = -1$ 且 $i$ 为奇数时它是 $2\log p$，否则为 0。$p^i$ 的行与列就是 (III.119) 的行与列。素数 $d$ 给出最后一项，对每个 $i$ 系数为 $\log d$。素数 2 与 $q$ 不出现，而分裂素数 (split prime) 的系数为 0。$\square$

在第二部分 §4.2 的算例（$q = 3$，$d = 23$，$n = 4$，$a_t = 10000$）中，权重为 0.05 与 10。计算 (III.121) 的右端，对平移 [1] 给出 95461.6156，即第二部分的值，而四个平移的四个值与 (4.1) 一致到 $10^{-10}$。该例用的是 $\mathcal{V}_\infty$ 而非 $V$：其权重 0.05 低于 1，若以 $V$ 代替 $\mathcal{V}_\infty$，则 (III.121) 的右端对平移 [1] 减小 0.309064（失去幂 $5^7$ 与 $11^5$）。权重取 10 与 1 时差为 0。类 inertClass 的素数对每个平移贡献 51234.4133：它们的奇次幂落在行 0，而行 0 不含任何被区分的胞腔 (distinguished cell)。类 signal 的素数对平移 [1] 贡献 42833.7633。被区分的权重携带关于零点的信息。在非分歧素数 (unramified prime) 中，只有 signal 素数采样到一个被区分的权重；这一名称的由来即在于此。$d$ 的幂贡献引理 L6 中单独的最后一项，而该项确实依赖于平移。这里 $23^2 \equiv 1$ 模 3 且模 16，故 $23^2$ 对列 $t$ 的胞腔为 $(1,t)$，位于行 1，且 $10000/23^2 > 10$。最后一项对平移 [1] 为 1393.4390，对平移 [3]、[5]、[7] 为 1424.6372。差为 $(10-0.05)\log 23$。

**增益的公式 (The formulas for the gain)。** 从此往后权重都 $\ge 1$，与源中一样，于是 $\mathcal{V}_\infty = V$。设 $p$ 为 signal 或 inertClass。由 $h_p$（若 $p$ 为 signal 则由 $2h_p$）生成的群以平移方式作用于 $H$。对一个轨道 $\mathcal{Q}$，记 $\mathcal{T}(\mathcal{Q}) = \mathcal{T} \cap \mathcal{Q}$。（Lean 在每个轨道上固定一个基点，reps。）置 $\mathrm{ka}_j = \frac12(k + (2j-1)(t_0+1))$，其中 $t_0$ 是 §III.5 的整数参数。在源中有 $0 \le \mathrm{ka}_j \le \mathrm{Sc}$ 对 $1 \le j \le m$（下界为 kaJ_nonneg，上界为 kaJ_le）。对一个轨道 $\mathcal{Q}$ 置

$$
\mathrm{gain}^{\mathrm{plain}}(j,\mathcal{Q}) = \sum_{t\in\mathcal{T}(\mathcal{Q})}\ \sum_{\substack{i\ \text{odd}\\ i\le \mathrm{Ex}(p,t)}} \left(\frac{a_t - 8\mathrm{Sc}}{p^i} - \mathrm{wt}_j(\mathrm{cell}(p,t,i)) + \mathrm{ka}_j - 4\mathrm{Sc}\right)_+ - \mathrm{dl}(\mathcal{Q}), \tag{III.122}
$$

$$
\mathrm{dl}(\mathcal{Q}) = C_1\,n(\mathcal{Q})\,N_m^2\log_p(2a) + C_2\,|\mathcal{T}(\mathcal{Q})|\,(\log_p(2a))^2. \tag{III.123}
$$

这里 $n(\mathcal{Q})$ 是轨道的位点 (site) 个数。对一个 inertClass 素数，位点就是轨道的点，且 $n(\mathcal{Q}) = n_p$。对一个 signal 素数，一个位点是由一个指数 $i \ge 0$ 的奇偶性与列 $t + i h_p$ 组成的一对，其中 $t \in \mathcal{Q}$；奇偶性有两种，而对每一种，列数等于 $\mathcal{Q}$ 的点数，故 $n(\mathcal{Q})$ 是 $2h_p$ 的阶的两倍。（Lean：位点是 partner 的取值，

<!-- p.102 -->

而 $n(\mathcal{Q})$ 是 nP。位点不是 $p$ 的各次幂的胞腔 (III.119)：两者只在奇 $i$ 时一致。）数 $C_1, C_2 \ge 0$ 是常数，而 $\mathrm{Ex}(p,t)$ 是奇 $i$ 的集合，对这些 $i$ 有 $\mathrm{cell}(p,t,i) = (0, t')$，其中 $t' \in \mathcal{T}$、$t' \ne t$，且 $i$ 是对 $t'$ 具有该性质的最小正指数。（Lean：gO、dI、Exc1、aI、capI、kaJ；数 $4\mathrm{Sc}$ 是 cG。）增益为

$$
\begin{aligned}
\mathrm{gain}(j,p) = &\sum_{\mathcal{Q}\subseteq\mathrm{Srv}(p)} \max\left(\mathrm{gain}^{\mathrm{Srv}}(j,\mathcal{Q}) - \mathrm{Pr}(j,\mathcal{Q}),\ \mathrm{gain}^{\mathrm{plain}}(j,\mathcal{Q}),\ 0\right)\\
&+ \sum_{\mathcal{Q}\not\subseteq\mathrm{Srv}(p)} \max\left(\mathrm{gain}^{\mathrm{plain}}(j,\mathcal{Q}),\ 0\right)
\end{aligned}\tag{III.124}
$$

对 $p \le X''$，而对 $p > X''$ 以及 $h_p = 0$ 的 inertClass 素数有 $\mathrm{gain}(j,p) = 0$。这里 $\mathrm{Srv}(p)$ 是*已服务* (served) 轨道的集合，定义于 §5；除 $p$ 为 inertClass 且 $p < X'$ 外它是空的。数 $\mathrm{gain}^{\mathrm{Srv}}$ 与 $\mathrm{Pr}$ 是进一步给出的显式表达式（Lean：gU、Pr）：由第二部分的恒等式 (6.1)，$\mathrm{gain}^{\mathrm{Srv}}$ 就是去掉对 Ex 的排除、并在轨道上处于偶数位置的各点 $t$ 处取完整的 $(a_t - 8\mathrm{Sc})p/(p^2-1)$ 的 (III.122)。由 fills，$\mathrm{gain}(j,w) = \mathrm{gain}(j,p_w)$，且 $\tau(w)$ 只依赖于 $p_w$；我们把它记为 $\tau(p)$。

**与定理 J 的比较 (Comparison with Theorem J)。** §III.5 的定理 J 被应用于单个轨道：位点就是刚才定义的轨道的位点，顶部位点 (top site) 是其列落在 $\mathcal{T}(\mathcal{Q})$ 中的位点（对 signal 素数：其中偶奇偶性的那些），数 $a_t - 8\mathrm{Sc}$ 起顶部位点 $t$ 处首行长度的作用，而 $\mathrm{wt}_j - \mathrm{ka}_j + 4\mathrm{Sc}$ 起一个位点处容量的作用。(III.82) 的 top 项具有 (III.122) 中二重和的形式，而 (III.82) 的最后一项具有 (III.123) 首项的形式（引理 L8）。这一词典、对例外指数的处理、(III.82) 的其他各项，以及从一个函数到源中链的各个格的过渡（依次为 normCor7、split_bound_eleven_one、orbit_entry_bounds_hold、lift_bounds_of_essential，然后 WeilJacquetShalikaLaw.Proof.stmt_proved）；这些在此处都是被假设的。

**陈述 asmA_top。** 最终定理把这一陈述用于顶行（在依赖计算的第七次运行中它被标记为已使用）。我们读取了它并与 §III.5 的引理 6 作了比较。本段中 $s$ 是一个位点，$\ell$ 是素数，而 $\nu_1$、cap、top、$d_{\mathrm{top}}$ 与 §III.5、§1 中相同；$i$ 是一个奇整数。Lean 陈述是：对每个位点 $s$ 与每个有限的奇整数集 $i \ge 1$，存在实数 $\omega \ge 0$，当 $d_{\mathrm{top}}(s)$ 有限时满足 $\omega \ge \ell^{-d_{\mathrm{top}}(s)}$，使得

$$
\mathrm{top}(s) + \nu_1(s)\,\omega + \sum_{i\ \text{in the set}} \mathrm{cap}(s+i)\,\left(1 - \ell^i\omega\right)_+ \;\le\; \nu_1(s)\,\frac{\ell}{\ell^2-1}. \tag{III.125}
$$

它与 §III.5 的引理 6 的关系如下。

(a) *若 $d_{\mathrm{top}}(s)$ 有限*，取所有奇 $i < d_{\mathrm{top}}(s)$ 构成的集合。则 (III.125) 就是该引理的 (III.93)，其中 $A = \nu_1(s)$、$c_i = \mathrm{cap}(s+i)$，并以 $d_{\mathrm{top}}(s)$ 作为该引理的奇界 $J$：完全相同的陈述。这里 $\mathrm{top}(s)$ 是 (III.82) 第二行的整体；对奇 $h < d_{\mathrm{top}}(s)$ 的和与对奇 $h > d_{\mathrm{top}}(s)$ 的 $\nu_1(s)/\ell^h$ 之和（Lean 的 topTerm 兼有两者）。它就是 (III.93) 的右端，而 $\nu_1(s)\ell/(\ell^2-1) = \gamma A$，其中 $\gamma = \ell/(\ell^2-1)$，如 §III.5 中那样。所以 (III.125) 就是把 $\mathrm{top}(s)$ 移到左边的 (III.93)。两者都只断言存在某个 $\omega$；并非对每个 $\omega \ge \ell^{-d_{\mathrm{top}}(s)}$ 都成立。例如对 $\nu_1(s) = 9$、$\ell = 3$、$d_{\mathrm{top}}(s) = 1$，有 $\mathrm{top}(s) = \frac83$ 与 $\gamma A = \frac{27}{8}$；两者在 $\omega = \frac13$ 处取等号成立，而在 $\omega = \frac38$ 处都不成立。更大的集合给不出更多东西，因为当 $\omega \ge \ell^{-d_{\mathrm{top}}(s)}$ 时 $i \ge d_{\mathrm{top}}(s)$ 的项为零。Lean 的证明取与该引理的证明相同的半径：$\omega = \ell^{-i_0}$，其中 $i_0$ 是使 $\mathrm{cap}(s+i) \ge \nu_1(s)/\ell^i$ 的最小奇 $i < d_{\mathrm{top}}(s)$；若不存在这样的 $i$，则 $i_0 = d_{\mathrm{top}}(s)$。

(b) *若 $d_{\mathrm{top}}(s) = \infty$*，Lean 陈述不是引理 6，后者的界是有限的。它是引理 6 之后的注。Lean 允许任意的奇 $i$ 的有限集；那则注有约束 $\ell^i \le \nu_1(s)$，而 Lean 没有。

<!-- p.103 -->

(c) Lean 中 $\ell$ 为任意整数 $\ge 2$，而 $\nu_1$、cap 为自然数。

（检验：对 (a) 有 25600 个精确算例，对半径有 30000 个；另有 40000 个精确算例，在其中于引理所取的半径处与在任意 $\omega$ 处分别按定义计算两个不等式，结果一致。）

**陈述 lemma_R_log_loss。** 最终定理也使用这一陈述（第七次运行）。它是路径上单个 Taylor 系数的界。它与命题 5 的比较见 §III.5 中关于最终定理所依赖的声明的段落：命题 5 是两个系数界中较强的一个。形式陈述（LemmaRA，位于文件 gaussJetBounds/StatementG.lean）针对一个各分量都不超过整数 $a \ge 1$ 的多重指标，并假设在该多重指标以下的纯单项式上有一个检验。其指数带有显式损失 $|\iota|(\log_\ell a + 1)$，其中 $\iota$ 是变量的有限指标集，$\ell$ 是素数。（本句中 $a$ 是 Lean 陈述的界。）

下面我们证明属于初等的部分：三次损失的比较，然后是 signal 素数处一个形如 (III.79) 的不等式。

**引理 L7（平移的正部）(Lemma L7 (shifted positive parts))。** 设 $p \ge 2$，$A \ge 0$，$c \ge 0$，且对每个奇 $i \ge 1$，$\psi_i \ge 1$ 与 $c_i \ge 0$ 为实数。设 $\mathrm{odd}_p(A)$ 是满足 $p^i \le A$ 的奇 $i \ge 1$ 的个数。则

$$
\sum_{i\ \text{odd}} \left(\frac{A - 2c}{p^i} - \psi_i + c_i - c\right)_+ \;\ge\; \sum_{i\ \text{odd}} \left(\frac{A}{p^i} - \psi_i\right)_+ - c\left(1 + \frac{2}{p}\right)\mathrm{odd}_p(A). \tag{III.126}
$$

左端可能为 $+\infty$。若 $A \ge 1$，则 $\mathrm{odd}_p(A) \le \frac12(\log_p A + 1)$。

*证明。* 对每个 $i$，有 $\frac{A-2c}{p^i} - \psi_i + c_i - c \ge \frac{A}{p^i} - \psi_i - c(1 + \frac{2}{p})$。正部是递增的，而减去一个 $\ge 0$ 的数使正部下降至多该数。若 $p^i > A$，则 $A/p^i - \psi_i < 0$，故右端该项为 0，没有任何损失。满足 $p^i \le A$ 的奇 $i$ 就是满足 $1 \le i \le \log_p A$ 的奇 $i$；对 $A \ge 1$，其个数至多 $\frac12(\log_p A + 1)$。$\square$

$\mathrm{odd}_p(A)$ 的界需要 $A \ge 1$：对 $0 < A < 1/p$ 计数为 0，而 $\frac12(\log_p A + 1)$ 为负。在下文的使用中 $A = a_t \ge 1$。若对所有充分大的 $i$ 有 $c_i \le c + \psi_i$，则 (III.126) 的左端有限；下文中使用时即是如此。

**引理 L8（三次数字损失，一个界）(Lemma L8 (three digit losses, one bound))。** 设 $p$ 为素数，$\bar a \ge p$ 为整数。则 $\mathrm{dig}_p(\bar a) \le \log_p\bar a + 1 \le 2\log_p\bar a$，且：

(i)（§III.5 的损失）$\mathrm{dig}_p$ 在 $[0,\bar a]$ 中任意 $n_{\mathrm{var}}$ 个整数上的和至多 $n_{\mathrm{var}}\mathrm{dig}_p(\bar a)$；在 (III.82) 的最后一项中，变量数 $n_{\mathrm{var}}$ 是位点数 $n_{\mathrm{st}}$ 乘以 §III.5 中的两个数 $N_0, N_1$；

(ii)（第二部分 (6.1a) 的损失 $\Delta$）若该处的指标集有 $n_{\mathrm{st}}$ 个元素，其子集有 $n_{\mathrm{top}}$ 个元素，该处的重数为 $r_0, r_1$，且所有被计数字的整数都 $\le \bar a$，则 $\Delta \le n_{\mathrm{st}}(r_1 + r_0r_1)\mathrm{dig}_p(\bar a) + n_{\mathrm{top}}\mathrm{dig}_p(\bar a)^2$；

(iii)（Lean 的损失）若 $N_0, N_1, r_0, r_1 \le N_m$，则两个界都至多 $2n_{\mathrm{st}}N_m^2\mathrm{dig}_p(\bar a) + n_{\mathrm{top}}\mathrm{dig}_p(\bar a)^2$。取 $n_{\mathrm{st}} = n(\mathcal{Q})$、$n_{\mathrm{top}} = |\mathcal{T}(\mathcal{Q})|$ 且 $\bar a \le 2a$，这至多是取 $C_1 = 4$、$C_2 = 4$ 的 (III.123)。

*证明。* $\mathrm{dig}_p$ 递增，且 $\mathrm{dig}_p(\bar a) = \lfloor\log_p\bar a\rfloor + 1$。(i) 与 (ii) 都是逐项的界；对 (ii) 注意 $\Delta$ 是在指标集上对 $r_1$ 个数字计数与 $r_0r_1$ 个数字计数求和，再加上在子集上对数字计数的平方求和。(iii) $N_0N_1 \le N_m^2$、$r_1 + r_0r_1 \le 1 + 2N_m^2$ 且 $\mathrm{dig}_p(\bar a) \le 2\log_p(2a)$。$\square$

本文有三处数字损失：每个变量一次数字计数（§III.5）；每个阶乘一次，顶部位点处带平方（第二部分 (6.1a)；Lean：StarArith，以及 gainA 中的损失）；以及每个轨道一个闭形式

<!-- p.104 -->

(III.123)。它们是三个不同的量。该引理只说明 (III.123) 是前两者的上界。例如取 $p = 3$、$\bar a = 80$、两个位点、$N_0 = N_1 = 2$ 且 $r_0 = r_1 = 1$，第一处损失的最大值为 32，而第二处（当两个位点都在子集中时）为 48。

**引理 L9（轨道上的和）(Lemma L9 (the sum over the orbits))。** 对每个类为 signal 或 inertClass 的素数 $p$，$\sum_{\mathcal{Q}} n(\mathcal{Q}) \le f$ 且 $\sum_{\mathcal{Q}}|\mathcal{T}(\mathcal{Q})| = |\mathcal{T}|$，求和遍历轨道。因此

$$
\sum_{\mathcal{Q}}\mathrm{dl}(\mathcal{Q}) \;\le\; C_1\,f\,N_m^2\log_p(2a) + C_2\,|\mathcal{T}|(\log_p(2a))^2. \tag{III.127}
$$

*证明。* 这些轨道构成 $H$ 的划分。对 inertClass，轨道有 $n_p$ 个点且 $n(\mathcal{Q}) = n_p$，故和为 $n = f/2$。对 signal，轨道是由 $2h_p$ 生成的群的陪集，而 $n(\mathcal{Q})$ 是其长度的两倍，故和为 $2n = f$。$\square$

(III.127) 的右端就是 (III.77) 的项 $\mathrm{fl}_G(p)$，相差一个常数与 $\log_p(2a) \le 2\log_p a$（当 $a \ge 2$ 时成立），因为 $|\mathcal{T}| \le n = f/2$。这就是为什么 $\mathrm{fl}_G$ 在 (III.79) 中对 $m$ 个映射各减去一次，而不是对每个 $t$ 各一次。

**命题 L10（signal 素数处 (III.79) 的形状）(Proposition L10 (the shape of (III.79) at a signal prime))。** 设 $p \le X''$ 的类为 signal，权重 $\ge 1$，且 $\mathrm{gain}(j,p)$ 由 (III.124) 给出，其中 $0 \le \mathrm{ka}_j \le \mathrm{Sc}$。则 $\mathrm{Srv}(p) = \emptyset$，且对 $1 \le j \le m$ 有

$$
\mathrm{gain}(j,p) \;\ge\; \sum_{t\in\mathcal{T}} \left(V(j,t,p) - 4\mathrm{Sc}\left(1 + \frac{2}{p}\right)\mathrm{odd}_p(a_t)\right) - C_1\,f\,N_m^2\log_p(2a) - C_2\,|\mathcal{T}|(\log_p(2a))^2, \tag{III.128}
$$

且 $0 \le \mathrm{gain}(j,p) \le \frac43\sum_{t\in\mathcal{T}} a_t/p \le 4|\mathcal{T}|a/p$。对 $j$ 求和 (III.128)，在 $p$ 之上的各位 $w$ 处得到

$$
\sum_{j=1}^{m}\sum_{t\in\mathcal{T}} \left(V(j,t,p) - \mathrm{lo}'(p)\right) - m\,\mathrm{fl}'(p) \;\le\; \sum_{j=1}^{m}\mathrm{gain}(j,w) - \tau(w), \tag{III.129}
$$

其中 $\tau(w) = 0$、$\mathrm{lo}'(p) = 2\mathrm{Sc}\,(1 + \frac{2}{p})(\log_p(2a) + 1)$、$\mathrm{fl}'(p) = C_1fN_m^2\log_p(2a) + C_2|\mathcal{T}|(\log_p(2a))^2$。这就是取 $T_w = \mathcal{T}$ 并以 $\mathrm{lo}'$、$\mathrm{fl}'$ 代替 $\mathrm{lo}_G$、$\mathrm{fl}_G$ 的 (III.79)。若进一步有

$$
C \ge \frac{20}{p}, \qquad C \ge 2C_1, \qquad C \ge 2C_2, \qquad a \ge 2, \qquad \eta \ge 0, \qquad p \le 2a, \tag{III.130}
$$

则 $\mathrm{lo}'(p) \le \mathrm{lo}_G(p)$ 且 $\mathrm{fl}'(p) \le \mathrm{fl}_G(p)$，(III.79) 本身在 $p$ 之上的各位处成立。

*证明。* 已服务的轨道只对 inertClass 素数存在，故 $\mathrm{Srv}(p) = \emptyset$，且 $\mathrm{gain}(j,p) = \sum_{\mathcal{Q}}\max(\mathrm{gain}^{\mathrm{plain}}(j,\mathcal{Q}), 0) \ge \sum_{\mathcal{Q}}\mathrm{gain}^{\mathrm{plain}}(j,\mathcal{Q})$。对 signal 素数，$\mathrm{cell}(p,t,i)$ 在奇 $i$ 时落在行 1，故 $\mathrm{Ex}(p,t)$ 为空。取 $A = a_t$、$c = 4\mathrm{Sc}$、$\psi_i = \mathrm{wt}_j(\mathrm{cell}(p,t,i))$、$c_i = \mathrm{ka}_j$ 应用引理 L7，对 $t \in \mathcal{T}(\mathcal{Q})$ 与轨道 $\mathcal{Q}$ 求和，并用引理 L9。由于权重 $\ge 1$，(III.126) 右端的和就是 $V(j,t,p)$。这给出 (III.128)。对上界，$\mathrm{wt}_j - \mathrm{ka}_j + 4\mathrm{Sc} \ge 0$，故 (III.122) 的每个内和至多 $\sum_{i\ \text{odd}} a_t/p^i = a_tp/(p^2-1) \le \frac34 a_t/p$，且 $a_t \le 2a$，$\frac43 \le 4$。对 (III.129)：当 $\mathrm{Srv}(p) = \emptyset$ 时 $\tau(w) = 0$（tauP 的定义），且因为 $1 \le a_t \le 2a$ 有 $\mathrm{odd}_p(a_t) \le \frac12(\log_p(2a) + 1)$。对最后的断言，signal 素数是奇素数，故 $1 + \frac2p \le \frac53$，而 $p \le 2a$，故 $\log_p(2a) + 1 \le 2\log_p(2a)$。因此 $\mathrm{lo}'(p) \le \frac{20}{3}\mathrm{Sc}\log_p(2a) \le C(\mathrm{Sc} + k + \eta)\log_p(2a) = \mathrm{lo}_G(p)$，因为 $\mathrm{Sc}, k, \eta \ge 0$ 且 (III.78) 的项 pr、or 在 signal 素数处为零。对 $a \ge 2$，$\log_p(2a) \le 2\log_p a$。所以 $C_1fN_m^2\log_p(2a) \le 2C_1fN_m^2\log_p a$，且 $C_2|\mathcal{T}|(\log_p(2a))^2 \le 4C_2|\mathcal{T}|(\log_p a)^2 \le 2C_2f(\log_p a)^2$，因为 $|\mathcal{T}| \le n = f/2$。$\square$

该命题并不表明源的常数满足 (III.130)。在 Lean 中损失的比较是 lo_le_log 与 fl_le_flG。它们说：对每个实数 $C_*$，以常数 $C_*$ 计

<!-- p.105 -->

的 Lean 自己的损失 lo 与 fl 至多分别为以常数 $4|C_*| + 1$ 计的 loG 与 flG。这就是源中条件 (III.130) 的版本。（(III.122) 中的和是有限的，因为容量 $\ge 0$。命题 L10 在 3000 个随机玩具数据上检验过，其中 $H$ 为 8、16、32 阶循环群，又在 30170 个精确算例上检验：无违背，且下界可取到；去掉损失项，该不等式在几乎全部算例中失效。）对 inertClass 类的素数，同样的计算适用于未被服务的轨道，但那里 $\mathrm{Ex}(p,t)$ 不空，且这些轨道上的标签不属于 $T_w$。在已服务的轨道上源使用 $\mathrm{gain}^{\mathrm{Srv}} - \mathrm{Pr}$ 并支付 $\tau(w)$；这些轨道满足 §III.3 的条件 (G1)-(G3)。该情形是被假设的（AuxBlock8.Pf.stmtF、linkG_at_core）。(III.78) 的项 $\mathrm{pr}(p)$ 或 $\mathrm{or}(p)$ 只在此处出现。

### 5. 素数上的和（The sum over the primes）

本小节中权重 $\ge 1$，记录及其平移 $u$ 固定，而 $\mathrm{gain}(j,w)$ 与 $\tau(w)$ 只依赖于 $p_w$。(III.79) 的集合 $T_w$ 也只依赖于 $p_w$。以下把它写作 $\mathcal{T}_p$，其中 $p = p_w$。

**命题 L11（拆分）(Proposition L11 (splitting))。** 设 $\Xi$ 是一个由类为 signal 或 inertClass 的素数组成的有限集。设对所有 $j, t$ 以及这两类中所有 $p \notin \Xi$ 的素数有 $V(j,t,p) = 0$，并且

$$
\mathrm{gain}(j,w) = 0\ \ (1 \le j \le m) \qquad\text{且}\qquad \tau(w) = 0 \quad \text{在每个满足 } p_w \notin \Xi \text{ 的位 } w \text{ 处}. \tag{III.131}
$$

置 $\mathrm{def}(p) = \sum_j\sum_{t\in\mathcal{T}}V(j,t,p) - \left(\sum_j\mathrm{gain}(j,p) - \tau(p)\right)$。则

$$
\sum_{t\in\mathcal{T}}\sum_{j=1}^{m}P_{u,t,j} - G_{\mathrm{top}} = \sum_{p\in\Xi}2\log p\,\mathrm{def}(p) + \sum_{t\in\mathcal{T}}\sum_{j=1}^{m}\log d\sum_{i\ge 1}\left(\frac{a_t}{d^i} - \mathrm{wt}_j(\mathrm{cell}(d,t,i))\right)_+. \tag{III.132}
$$

设 $\Xi_s \subset \Xi$ 是一组素数，在其上 (III.79) 以某个集合 $\mathcal{T}_p \subset \mathcal{T}$ 成立，并设对 $p \in \Xi \smallsetminus \Xi_s$ 有 $\mathrm{gain}(j,p) = \tau(p) = 0$。则

$$
\begin{aligned}
\mathrm{def}(p) &\le \sum_j\sum_{t\in\mathcal{T}\smallsetminus\mathcal{T}_p}V(j,t,p) + m\,|\mathcal{T}_p|\,\mathrm{lo}_G(p) + m\,\mathrm{fl}_G(p) && (p\in\Xi_s),\\
\mathrm{def}(p) &= \sum_j\sum_{t\in\mathcal{T}}V(j,t,p) && (p\in\Xi\smallsetminus\Xi_s).
\end{aligned}\tag{III.133}
$$

*证明。* 由 (III.131)，只有 $\Xi$ 中素数之上的位对 $G_{\mathrm{top}}$ 有贡献，而由 (III.99)，$G_{\mathrm{top}} = \sum_{p\in\Xi}2\log p\left(\sum_j\mathrm{gain}(j,p) - \tau(p)\right)$。由引理 L6 与 $\mathcal{V}_\infty = V$，这就是 (III.132)。对 $p \in \Xi_s$，把 $\sum_{t\in\mathcal{T}}$ 拆成 $\mathcal{T}_p$ 及其补集并代入 (III.79)。$\square$

假设 (III.131) 是必需的：$G_{\mathrm{top}}$ 是遍历所有位的和，而 $\Xi$ 只含这两类的素数。在源中它在上文各分裂素数、2、$q$、$d$、$g_0$、$g_1$ 以及各水平之上的位处成立。Lean 的域 not_inert 给出：在每个其素数不属于这两类的位处相应量为零。各水平素数（其中有 $g_0$ 与 $g_1$）属于类 splitK，这是另一个域（level_split）。在 $g_0$、$g_1$ 处增益还由域 gain_g 为零。没有它，(III.132) 失效：在一个分裂素数之上某位处增益为 1 会改变左端而不改变右端。（Lean：SplitEq、SplitClasses。在 15000 个满足 (III.131) 的随机数据上检验：无失败。没有它，(III.132) 在全部 15000 例中失效。若忘掉 $\mathcal{T}_p$ 之外的标签，(III.133) 失效。）于是素数和对 $G_{\mathrm{top}}$ 的超出由四类项构成：使用 (III.79) 的素数处的损失 $\mathrm{lo}_G$、$\mathrm{fl}_G$；这些素数处未被服务的标签；其他素数处 $V$ 的整体；以及素数 $d$。

**引理 L12（一个素数）(Lemma L12 (one prime))。** 对 $p \ge 2$，$V(j,t,p) \le a_tp/(p^2-1) \le \frac34 a_t/p$。*证明。* $\sum_{i\ \text{odd}}p^{-i} = p/(p^2-1)$，且 $p^2/(p^2-1) \le \frac43$。$\square$

<!-- p.106 -->

**和中素数的类别 (The classes of primes in the sum)。** 源把类为 signal 或 inertClass 的素数分类如下（clAt、NoGain）。称素数 $p$ *在一个带中* (in a band)，若 $p \ge p_0$ 且某个幂 $p^i$ 落在 $X'$ 的 $1 \pm \mathrm{bw}$ 倍之内，其中 $\mathrm{bw} > 0$ 是源的一个小数。下文 $C_r$ 是源的另一个常数（Lean：Cr；它不是 (III.77) 的常数 $C$）。一个*候选* (candidate) 是满足 $p < X'$、其类 $h_p$ 的阶 $n_p \ge x^{\varepsilon/4}$、且不在任何带中的 inertClass 素数。对一个候选置 $\mathrm{Sig}(p) = m\sum_{\mathcal{Q}}\kappa(\mathcal{Q})$，求和遍历*好*轨道 $\mathcal{Q}$，即 $\mathcal{T}$ 在其上以该处的参数满足 §III.3 的 (G1)-(G3) 的那些轨道；$\kappa(\mathcal{Q}) \ge 0$ 是附着于轨道的一个数（kapv）。候选的已服务轨道集 $\mathrm{Srv}(p)$ 在 $\mathrm{Sig}(p) \le x^{-\varepsilon}$ 时是全部好轨道，否则为空；对所有其他素数 $\mathrm{Srv}(p) = \emptyset$。已服务的标签集为

$$
\mathcal{T}_p = \mathcal{T}\ \text{若 } p \text{ 为 signal 或 } p \ge X', \qquad \mathcal{T}_p = \{t \in \mathcal{T} :\ \text{the orbit of } t \text{ is in } \mathrm{Srv}(p)\}\ \text{否则}. \tag{III.134}
$$

共有四类。一个素数属于下列表中最先满足条件的那一类；按此顺序读，该表是一个划分。（作为条件，"high" 与 "first" 有重叠。）

1. *high*：$p > X''$。增益为 0。所有权重至少为 $a/X''$（Lean：结构 Inst 的域 off_thin，此处 $a/X'' = w''$；其他胞腔的权重更大，由 off_top 与 off_thick 给出）。又因 $a_t \le a(1 + 1/(kx^{13}))$，除非 $p \le X''(1 + 1/(kx^{13}))$，$V$ 为零：一个短区间。

2. *second*：满足 $\mathrm{Sig}(p) > x^{-\varepsilon}$ 的候选。增益置为 0。

3. *first*：inertClass，$p < X'(1 + C_r\mathrm{bw})$，且 $n_p < x^{\varepsilon/4}$ 或 $p$ 在一个带中；以及 $n_p$ 为奇数且 $n_p > 1$ 的 inertClass。增益置为 0。

4. *served*：所有其他。那里 (III.79) 以 (III.134) 的 $\mathcal{T}_p$ 成立。

类 "served" 包含 $h_p = 0$ 且 $p \ge X'(1 + C_r\mathrm{bw})$ 的 inertClass 素数。由 (III.124) 其增益为 0，且那里 $V$ 为零，因为 $a_t/p$ 低于胞腔 $(0,t)$（$t \in \mathcal{T}$）的权重。这些权重大于 $b' = a/X'$（Lean：标签处为 SizeData₂ 的域 bT_ge，权重其余部分为 Inst 的 off_top，后者至少为 $b'/x$）。类 high、second 与 first 的素数就是 §2 的"被丢弃" (dropped) 素数。其他素数无需增益：分裂素数在 (4.1) 中系数为 0，2 与 $q$ 亦然。直到 $x^{\varepsilon/(5C_o)}$ 的每个奇素数都分裂，其中 $C_o$ 是源中出现在定理 III.3.2 之后的常数（Lean：split_small，关于 $d$ 的一个被假设的性质，配以 three_le_split；Lean 把指数写作 ez/5，而 ez 是 $\varepsilon$ 除以尺度的一个常数 J，故 $C_o$ 就是 J）。定理 III.3.2 之后的段落写有 $C_o \ge 2$。尺度的 Lean 结构只有 $1 \le$ J（one_le_J）。路径上是否有 J $\ge 2$ 未作判定；这些素数分裂这一陈述不依赖于它。于是求和从该界之上开始。在分裂素数处、在 $g_0$、$g_1$ 处以及各水平处，数 gain、$\tau$、io 都为 0，只有 $\phi$ 与 err 出现。诸截断有如下含义：$X' = a/b'$ 是 $a/p$ 降到胞腔 $(0,t)$（$t \in \mathcal{T}$）的权重之下的位置；$X''$ 是它降到最小权重之下的位置；在 $p_0$ 之下源使用另一种局部论证。

**引理 L13（未被服务的标签落在坏轨道上）(Lemma L13 (a label that is not served lies on a bad orbit))。** 设 $p$ 为 served 素数，$t \in \mathcal{T} \smallsetminus \mathcal{T}_p$。则 $p$ 的类为 inertClass，$p < X'$，$n_p \ge x^{\varepsilon/4}$，且 $t$ 在 $h_p$ 下的轨道不是好的。

*证明。* 由 (III.134)，$p$ 为 inertClass 且 $p < X'$。既然 $p$ 既非 first 也非 second，有 $n_p \ge x^{\varepsilon/4}$、$p$ 不在带中，且 $\mathrm{Sig}(p) \le x^{-\varepsilon}$。故 $p$ 是候选，而 $\mathrm{Srv}(p)$ 是好轨道的集合。$\square$

（Lean：unserved_bad，最终定理在依赖计算的第七次运行中使用它。）条件 (G1)-(G3) 正是在这里用于素数上的和。由于已服务轨道按定义是好的，在已服务轨道上 (III.79) 的证明中这些条件也可用（§4）；该证明未被阅读。

<!-- p.107 -->

**引理 L14（三个小和）(Lemma L14 (the three small sums))。** 设 $\Xi_1$ 是满足 $p < X'$ 且 $n_p \ge x^{\varepsilon/4}$ 的 inertClass 素数的集合。

(i) 设 $L_b$、$C_b$、$x_0$ 与 $L_2$ 如定理 III.3.2 中，且 $L_2 \le L_b$，并设 $x \ge x_0$。令 $\mathcal{T}$ 为该定理中对应素数集合 $\Xi_1$ 的集合 $T$。若 $x^{2\varepsilon/3} \ge 16C_b$ 且 $\sum_{p<X'}\frac{\log p}{p} \le 2x^{\varepsilon/3}$，则

$$
\sum_{p\in\Xi_1}\frac{\log p}{p}\,\#\{t \in \mathcal{T} :\ \text{the orbit of } t \text{ under } h_p \text{ is not good}\} \;\le\; |\mathcal{T}|\,x^{-2+\varepsilon}. \tag{III.135}
$$

(ii) *因此未被服务的标签所费至多* $\sum_{p\ \text{served}}2\log p\sum_j\sum_{t\in\mathcal{T}_p}V(j,t,p) \le \frac83 m\,a'\,|\mathcal{T}|x^{-2+\varepsilon}$，*其中* $a' = \max_t a_t$。

(iii) *设 $\theta > 0$，且在一个由素数组成的有限集 $\Xi_c$ 上有 $\mathrm{Sig}(p) \ge 0$。则*

$$
2\sum_{\substack{p\in\Xi_c\\ \mathrm{Sig}(p) > \theta}}\frac{\log p}{p} \;\le\; \sum_{p\in\Xi_c}\frac{\log p}{p}\Big(2\cdot[\mathrm{Sig}(p) > \theta] + 4\mathrm{Sig}(p)\Big) \;\le\; \left(\frac{2}{\theta} + 4\right)\sum_{p\in\Xi_c}\frac{\log p}{p}\,\mathrm{Sig}(p). \tag{III.136}
$$

*这里 $[\cdot]$ 在条件成立时为 1，否则为 0。于是，若中间那个和至多 $x^{-9}$，则第二类的素数所费至多 $\frac83 m a'\,|\mathcal{T}|x^{-9}$。*

*证明。* (i) 定理 III.3.2 把左端界以 $4C_bx^{-2}\delta_1n\cdot 2x^{\varepsilon/3}$，而 $\delta_1n \le 2|\mathcal{T}|$。故它至多 $16C_bx^{-2+\varepsilon/3}|\mathcal{T}| \le x^{-2+\varepsilon}|\mathcal{T}|$。(ii) 由引理 L12，每个 $V$ 至多 $\frac34 a'/p$；由引理 L13，被计数的标签正是 (III.135) 中的那些。(iii) 第一个不等式是显然的。对第二个，$[\mathrm{Sig}(p) > \theta] \le \mathrm{Sig}(p)/\theta$。第二类的代价由引理 L12 至多 $\frac83 ma'|\mathcal{T}|\sum_{\mathrm{second}}\frac{\log p}{p}$。$\square$

（Lean：ChBad_at 是定理 III.3.2 的那个不等式；ChBadp_at 是 (III.135)；OutD 是 (ii)；lhsW、ChW_at、term_le、SecondD 是 (iii)。对 $Y \ge 1$ 的界 $\sum_{p\le Y}\frac{\log p}{p} \le 2\log Y$ 是 Lean 的 mertens；它是 Mertens 第一定理的一种形式，并被引用。按依赖计算的第七次运行，最终定理使用 ChBadp_at。）由于 $a' \le 2xb$，两处代价至多 $6\,m\,|\mathcal{T}|\,b\,x^{-1+\varepsilon}$ 与 $6\,m\,|\mathcal{T}|\,b\,x^{-8}$。令 $B = |\mathcal{T}|\,m\,b\delta/2$ 为 (M) 的单位，其中 $\delta = |T_2|/n$ 如第二部分 §4.2 中那样；这个 $\delta$ 不是尺度的 $\delta_1$。由于 $\delta \ge x^{-\varepsilon}$，两处代价除以 $B$ 后分别至多 $12\,x^{-1+\varepsilon}$ 与 $12\,x^{-8+\varepsilon}$。在 $\varepsilon < \frac1{52}$ 下，这些只对大的 $x$ 才小：在 $x = 10$ 时第一个界为 1.31。

**(iii) 的假设从何而来 (Where the hypothesis of (iii) comes from)。** 在短区间中数 $a_t$ 与各权重仍是自由的。LinkG_at 的子句 (5) 以 $|\mathcal{T}(\mathcal{Q})|x^{-12}$ 界定 $\kappa(\mathcal{Q})$ 在这些选择上的均值。于是对每个候选 $p$，$\mathrm{Sig}(p)$ 的均值至多 $m|\mathcal{T}|x^{-12}$；而取 $\theta = x^{-\varepsilon}$ 时 (III.136) 右端的均值至多 $(2x^\varepsilon + 4)\,m\,|\mathcal{T}|\,x^{-12}\cdot 2x^{\varepsilon/3}$。若

$$
m \le x^{1/2+\varepsilon/100}, \qquad |\mathcal{T}| \le 2x^{2+9\varepsilon}, \qquad x \ge 10^5, \tag{III.137}
$$

则这至多 $x^{-9}$。确实，此时乘积至多 $24\,x^{-9.5+10.35\varepsilon} \le 24\,x^{-9.3}$。(III.137) 的前两个界来自源的三个陈述：$m \le x^{\varepsilon/100}\sqrt{x\delta_1}$（SizeM）、$|\mathcal{T}| \le 2n\delta_1$（SizeTT）以及 $n \le x^{2+8\varepsilon+7/100}$（SizeN），其中 $\delta_1 = x^{-\varepsilon/8}$。它们是必需的，而若没有对 $m|\mathcal{T}|$ 的界，该不等式为假。权重的某种选择至少与均值一样好。（Lean：chosenW_of、size_alt_alt。后者把这三个陈述作为假设，并假设 $24 \le x^{1/4}$，而 (III.137) 中为 $x \ge 10^5$；此处所陈述的不等式以 (III.137) 的条件即足够。$\kappa$ 均值的界是 LinkG 的一部分，并被假设。）

**其余各项与总和 (The other terms, and the total)。** 尚余：已服务素数处的损失 $m|\mathcal{T}_p|\mathrm{lo}_G(p)$ 与 $m\,\mathrm{fl}_G(p)$；第一类；high 类；以及素数 $d$。对 $\mathrm{lo}_G$、$\mathrm{fl}_G$ 中含 $\log_p$ 的项，对 $Y \ge 2$ 有 $\sum_{p\le Y}\log p\cdot\log_p(2a) = \#\{p \le Y\}\cdot\log(2a)$，以及 $\sum_{p\le Y}\log p(\log_p a)^2 \le \#\{p \le$

<!-- p.108 -->

$Y\}\cdot(\log a)^2/\log 2$。取 $Y = X''$，并利用源的界 $\mathrm{Sc}, \eta \le \exp(x^{\varepsilon/4})$，这些在大的 $x$ 下相对 $b = \exp(x^\varepsilon)$ 可忽略。$\mathrm{pr}(p)$ 的项 $b'/x$ 以权 $2\log p$ 在 $p < X'$ 上求和，对每对 $(j,t)$ 给出 $2(b'/x)\sum_{p<X'}\log p \le 2\log 4\cdot(b'/x)X' = 2\log 4\cdot b$，这是由 Chebyshev 界 $\sum_{p\le Y}\log p \le Y\log 4$（被引用）得到的：一个常数乘上单位 $|\mathcal{T}|mb$。所以仅这一项就与下文 (III.138) 右端同阶。完整的陈述取自源：*取 (III.77) 的常数 $C \ge 0$ 与 $C' = 1$，对大的 $x$ 有*

$$
\sum_{t\in\mathcal{T}}\sum_{j=1}^{m}P_{u,t,j} - G_{\mathrm{top}} \;\le\; (3C + 13)\,|\mathcal{T}|\,m\,b, \qquad \sum_w\lambda_we_w\,\mathrm{io}(w) \;\le\; C'|\mathcal{T}|\,m\,b. \tag{III.138}
$$

（Lean：常数 $3C + 13$ 与 $C' = 1$ 是 joint_discriminant_eventually（ExcessAndPrimeLogSumUnitBounds）中的那些，它包含十一个和的界；其证明未被阅读。那里 $C$ 是 LinkG 的常数 $C_G$ 的 $\max(C_G, 0)$。路径上的陈述是 stLoss7。它从 LinkG、$\mathcal{T}$ 的大小、(III.135) 以及引理 L14 (iii) 的假设证明指数为 0 的 Loss_at。它对 (III.138) 的两个不等式用同一个常数，即 $3(1 + |C_G| + C_{\mathrm{ord}}) + 13$，其中 $C_{\mathrm{ord}} \ge 0$ 是 joint_discriminant_eventually 的一个常数。这至少为 $3C + 13$，也至少为 1，故是较弱的陈述。Lean 中左端写成一个和 ASK；它等于 $\sum P_{u,t,j}$ 是引理 L6 连同陈述 askIsF，后者未被阅读。按依赖计算的第七次运行，最终定理使用 stLoss7。）不等式 (III.138) 在此处未被证明：十一个和的估计及其总界是引用的。命题 L11 与引理 L12 至 L14 拆分了该和，并界定了其中点名的项，仅此而已。特别是定理 III.3.2 给出 (III.135)，即 stLoss7 的一个输入；*单凭它*给不出 (III.138)。

### 6. 一个模型计算：各项将如何相消（A model computation: how the terms would cancel）

本小节并不证明 (M) 的素数一侧，无论是对源还是对单个成员。它证明一个在假设之下的不等式，该假设下文称为 (a)，它在源中不成立。其目的是显示前面各小节的哪一项与第二部分 §6.7 的哪一项相遇。

**命题 L15（一个模型；假设 (a) 在源中不成立）(Proposition L15 (a model; hypothesis (a) does not hold in the source))。** 固定一个平移为 $u$ 的纪录的一个成员 $\alpha$。假设定理 L4 的结论 (i) 与 (iii)、(III.138) 的第一个不等式，以及：

(a)（模型）配对给出一个单射 $\mathrm{Per}_\alpha : U_\alpha \to \mathrm{Hom}_{L_0}(U', L_0)$，且 $\dim U_\alpha = \dim U'$；$U_\alpha \otimes \mathbb{R}$ 上与 $\mathrm{Hom}_{L_0}(U', L_0)\otimes\mathbb{R}$ 上的测度来自在 $L_0$ 的 $n_0/2$ 个复位上的正交和的欧几里得范数；而 $\mathrm{ht}_\alpha$ 是这些位处 $\mathrm{Per}_\alpha$ 的算子范数之平方的对数在这些位上的平均。*该假设在源中不成立。* 那里 $\Lambda_\alpha^{\mathrm{src}}$ 的秩小于 $\mathcal{R}$ 的秩，成员很多，而关于单个成员的不等式并不存在：源只有一个关于纪录各成员之均值的不等式（Lean：Frame_at），而该不等式还有进一步的误差项（成员数的对数、斜率散布的一项、由二阶矩乘以斜率范围得出的两个误差项，以及一个接近 1 的因子）；

(b)（尺寸）$\mu(\mathcal{R}^\vee) + \mathrm{ht}_\alpha - F_0 \le \sum_{t\in\mathcal{T}}\left(m(a_t\log a_t - a_t - a_t\log\Omega_E) - a_t\log L_\alpha\right) + E_{\mathrm{size}}$；

(c)（水平）$|E_{\mathrm{err}}(\alpha) - m\log(g_0g_1)\sum_t a_t| \le E_{\mathrm{lev}}$；

(d)（计数）$\log L_\alpha \ge \sum_j\left((\log\mathrm{wt}_j) + \log(\mathrm{rd}_E/2) - \log\pi\right) + m\log(g_0g_1) - E_{\mathrm{cnt}}$；

(e)（源格）$\mu(\Lambda_\alpha^{\mathrm{src}}) \ge -E_{\mathrm{src}}$。

<!-- p.109 -->

这里 $\Omega_E$、$\mathrm{rd}_E$ 如第二部分 (6.3) 中，$g_0, g_1$ 是第二部分 §6.7 的水平素数，$\pi = 3.14159\ldots$，$\gamma$ 是 Euler 常数，而 $\langle\log\mathrm{wt}_j\rangle$ 是 $\log\mathrm{wt}_j$ 在 $2n$ 个胞腔上的均值。于是，取 $M_{u,t,j} = a_t(\log a_t - 1 - \gamma + c_{\chi_d} - \langle\log\mathrm{wt}_j\rangle)$ 如第二部分 (4.2) 中，

$$
\sum_{t\in\mathcal{T}}\sum_{j=1}^{m}\left(P_{u,t,j} - M_{u,t,j}\right) \;\le\; (3C + 13)|\mathcal{T}|mb + \mathrm{Lo}(\alpha) + E_{\mathrm{size}} + E_{\mathrm{lev}} + E_{\mathrm{cnt}}\sum_t a_t + E_{\mathrm{src}}. \tag{III.139}
$$

*这不是 (M)。* 不等式 (M) 是关于平移 $u$ 的均值；一个纪录只有一个平移，而成员 $\alpha$ 不是平移。

*证明。* 由定理 L4 (i)，$\mathrm{Per}_\alpha(\Lambda_G^{\mathrm{gl}}) \subset \mathcal{R}^\vee$，而由 (a) 两者都是 $\mathrm{Hom}_{L_0}(U', L_0)$ 中同秩的格，秩记为 $rk$。在每个复位处该空间实维数为 $2rk$，故该映射在那里至多把体积乘以算子范数的 $2rk$ 次幂。在 $n_0/2$ 个位上作乘积，$\mathrm{Per}_\alpha(\Lambda_G^{\mathrm{gl}})$ 的余体积至多是 $\Lambda_G^{\mathrm{gl}}$ 的 $\exp(\frac12 n_0\,rk\,\mathrm{ht}_\alpha)$ 倍。由 (III.100)，这就是 $\mu(\Lambda_G^{\mathrm{gl}}) \le \mu(\mathrm{Per}_\alpha(\Lambda_G^{\mathrm{gl}})) + \mathrm{ht}_\alpha \le \mu(\mathcal{R}^\vee) + \mathrm{ht}_\alpha$：第二部分 §6.8 第一个不等式在平方归一化下的形式，继之以引理 L1。于是

$$
G_{\mathrm{top}} \le \mu(\Lambda_\alpha^{\mathrm{gl}}) - \mu(\Lambda_\alpha^{\mathrm{src}}) - F_0 + E_{\mathrm{err}}(\alpha) + \mathrm{Lo}(\alpha) \;\le\; \left(\mu(\mathcal{R}^\vee) + \mathrm{ht}_\alpha - F_0\right) + E_{\mathrm{src}} + E_{\mathrm{err}}(\alpha) + \mathrm{Lo}(\alpha) \tag{III.140}
$$

由 (III.111) 与 (e) 得到。项 $F_0$ 与 (b) 中的 $F_0$ 相消。代入 (b)，再代入 (c) 与 (d)：项 $m\log(g_0g_1)\sum_t a_t$ 相消，而映射 $j$ 的 $a_t$ 的系数是 $\log a_t - 1 - \log\Omega_E - \langle\log\mathrm{wt}_j\rangle - \log(\mathrm{rd}_E/2) + \log\pi$，由第二部分 (6.3) 它等于 $\log a_t - 1 - \gamma + c_{\chi_d} - \langle\log\mathrm{wt}_j\rangle$。故 $G_{\mathrm{top}} \le \sum_{t,j}M_{u,t,j} + E_{\mathrm{size}} + E_{\mathrm{lev}} + E_{\mathrm{cnt}}\sum_t a_t + E_{\mathrm{src}} + \mathrm{Lo}(\alpha)$。再加上 (III.138) 的第一个不等式。$\square$

这就是第二部分 §6.7 的计算，只是把各格显式写出。它与源有四处不同。(1) 假设 (a)；在源中一个映射只控制目标的一个子格的最大斜率（第二部分 §6.8），而不等式 $\mu(\Lambda_G^{\mathrm{gl}}) \le \mu(\mathcal{R}^\vee) + \mathrm{ht}_\alpha$ 被第二部分 §6.9-6.10 的均值斜率论证代替，后者一次作用于所有成员。(2) 该论证的误差与输入（二阶矩、按斜率的滤过）在 (III.139) 中没有对应物。(3) (III.139) 针对一个成员与一个平移，而 (M) 是关于平移的均值。(4) 输入 (b)-(e) 是仿照 Lean 陈述建模的，但并不是那些陈述；(b) 与 (c) 仿照 LinkDiv_at 的子句 7 与 8，(d) 仿照 Count_at。对 (e)，Lean 陈述 SlopesM_at 界定链中第一个格的斜率 $\mu_\alpha$，而不是 $\mu(\Lambda_\alpha^{\mathrm{src}})$；两者相差 §2 (d) 的项 $f(\log L_\alpha - 1)/(L_\alpha - 2)$。该命题表明本节每个格陈述的用处：定理 L4 (i) 让映射的大小界定 $\Lambda_\alpha^{\mathrm{gl}}$ 的斜率；(III.111) 把它转成 $G_{\mathrm{top}}$ 的界；(III.138) 把 $G_{\mathrm{top}}$ 转成素数和。(该算术在 25000 个满足假设的随机数据上检验：无违背；当所有假设取等号时取等号；在三个地方以错误的符号失效。)

### 7. 此处取自源的假设（Assumed here, from the source）

(i) *赋值陈述* (Val)。在 Lean 中它依托三个假设：LocalQuadraticParts.adm2，针对同时落在格 $\bar M(\mu_w)$ 与 $V_0(\mu_w)$ 中的元素（最终定理依赖于它）；va12A11AtRF 的假设 ColBrf.Tied 与 CutUp；以及结构域 11b。最终定理依赖 va12A11AtRF（依赖计算的第七次运行）。该定理的第三个假设，即到 $\Lambda_\alpha^{\mathrm{div}}$ 的包含，由 nu_into 提供。Tied、CutUp 与 11b 是否在最终定理的路径上被消解，未作判定。局部像生成 $\mathcal{R}_w$ 是一个定义 (RR) 连同定理 latticeGlue，不是假设。陈述 adm2 在源中由 admissible_level_two 从以下各项证明：关于链的复合的陈述 Conclusion1

<!-- p.110 -->

（§3(c)），它是 ServF 的一部分；链的整性与在未声明增益的位处周期的整性（MemberChainIntegral、TwistedPointIntegral、PeriodClassSumWeyl、TwistedPeriodAdmissible）；在 $L_\alpha$、$g_0$、$g_1$ 之上的位处的分别陈述；以及假设 fills。这些在此处都未证明。

(ii) *由定理 J 得 ServF。* sum_over_primes_service 从 split_bound_eleven_one（它依托 thmAp，即 §III.5，并以 Loc.AddM 为条件）以及其假设 SumOverPrimesHypotheses 的域 twU、pdv 推出 ServF：域 pdv 含核的假设 (B)（EvenConditionsInert、JetIntegralityBis、ThetaKernelShapeAtD、Shape）。中间的各个步骤（orbit_entry_bounds_hold、lift_bounds_of_essential、four_orbit_conditions_of_proof、stmt_proved）未被阅读。特别是 §4 中定理 J 与 (III.122) 之间的词典在此处未证明：标架、标签、轨道位点与位的等同，以及首行的长度。

(iii) *格陈述* (Lat)，连同 $\tau$ 的整性（LinkG_at 第一子句的前两部分；NuDef 的最后子句，针对因子 $e_w$；exists_tau_eq_natCast 连同 fills），以及定义 (III.107)（NprimeDef）。从 (III.111) 到 Lean 陈述 (III.117) 的过渡需要：秩公式、水平之上的位处的界、与链的第一个格的比较（adm26）、HypLow2 的不等式、界 $\sum_ws_w(\tau(w)) \le b^2$（ta_le），以及舍入项的界。最后一项是 places_at_of 的假设 NprimeMuR；源用 linMu 从 ZeroAbove、从直到 $X''$ 的 Chebyshev 界、以及从 $\log L_\alpha$、$\log g_0$、$\log g_1$、$\log d$ 与 $\log D_\alpha$ 的界（§2(c)）证明它，并用到粘合格有限生成及其秩为正（MuFG、MuRank）。水平之上 $\tau(w) = 0$ 是 places_at_of 的假设 htauT。档案中还有一个陈述 RoundingTheta；它未被纳入依赖计算。

(iv) *inertClass 素数处的不等式 (III.79)*，以及 $\kappa(\mathcal{Q})$ 均值的界（LinkG_at 的子句 3 与 5；linkG_at_core、AuxBlock8.Pf.stmtF）。假设 fills，它把数据与 §4 的公式等同起来，以及界 kaJ_nonneg、kaJ_le。在 signal 素数处：源的常数满足 (III.130)，或 Lean 自己的比较 lo_le_log、fl_le_flG。

(v) *素数上的和*：十一个损失和的估计及其总界 (III.138)（stLoss7、joint_discriminant_eventually）；各尺寸 (III.137)（SizeM、SizeTT、SizeN）；零化 (III.131)（not_inert，配以 level_split 与 gain_g）；§5 中引用的两个经典估计。

(vi) *关于许多映射的斜率不等式*（第二部分 §6.9-6.10；Frame_at），源以它代替命题 L15 的假设 (a)，以及该命题的输入 (b)-(e) 所仿照的 Lean 陈述。不等式 (b) 是 §III.4 的主题。

(vii) *$d$ 的性质*：直到 $x^{\varepsilon/(5C_o)}$ 的每个奇素数都分裂（split_small），其中 $C_o$ 是 Lean 的 J，而 Lean 只有 $1 \le$ J。

(viii) *各平移。* 不同平移 $u$ 的纪录如何进入 (M) 中关于 $u$ 的均值，未被考察。

**本节证明了什么、又假设了什么 (What this section proves, and what it assumes)。** *直接证明的：* 引理 L1、L2、L3 与 L5（格）；引理 L6（素数和作为单素数上求和）；引理 L7、L8、L9（损失）；命题 L10（在 signal 素数处一个形如 (III.79) 的不等式，对源的公式且带显式损失项；在 (III.130) 下它就是 (III.79)）；命题 L11、引理 L12……
