# III.2 大尺度：Estimate C 的证明（The large scale: proof of Estimate C）



<!-- p.61 -->

本节从三个关于 Dirichlet $L$-函数的标准定理（我们引用它们）以及定理 III.1.1 的 (e) 部分证明 Estimate C。此处既不使用零点密度估计，也不使用对特征标的均值。在 Lean 开发中，这就是定理 QH.thinH 以及它所调用的引理。

*记号。* 对模 $N$ 的本原特征标 $\chi$（包含 $N = 1$、$\chi = 1$ 的情形），置

$$\psi_0(u,\chi) = \sum_{n \le u}\Lambda(n)\chi(n) - \begin{cases} u & \chi = 1 \\ 0 & \chi \neq 1. \end{cases} \tag{III.20}$$

对 $\chi \neq 1$ 令 $G_\chi$ 如 §III.1，并令 $G_1 = G$。零点 $\rho = \beta + i\gamma$ 按重数计。

**定理 III.2.1 (Theorem III.2.1)**（Estimate C；QH.thinH）。设 $B \ge 1$，$0 < \varepsilon < \frac{1}{52}$，$c' > 0$。存在 $x_0 = x_0(B,\varepsilon,c')$，使得对 $x \ge x_0$ 下述成立。设 $q \neq d$ 为奇素数，$Q$ 为与 $qd$ 互素、被 $8$ 整除、奇部至多为 $B$ 的正整数，且 $\log(Qqd) \le 2x^{\varepsilon/5}(\log x)^2$。假设对每个实本原特征标 $\chi \neq 1$，只要其导子整除 $Qqd$ 且被 $q$ 或 $d$ 整除，就有 $L(\beta,\chi) \neq 0$ 对实 $\beta > 1 - \frac{1}{400}$ 成立。则对每个导子整除 $Qqd$ 的本原特征标 $\chi$，

$$|G_\chi(y)| \le y\exp\left(-c'x^{\varepsilon/8}\right) \qquad \text{对所有 } y \ge \tfrac{1}{3}\exp\left(x^{\varepsilon/3}\right). \tag{III.21}$$

在应用中，$Q$ 是等于 $4n$ 的 $2$ 的幂（对 $\zeta$），特征标是域 $E$ 的特征标，而 $q$、$d$ 是定理 III.1.1 中满足 $Y \le x \le Y^{3/2}$ 的素数；此时由该定理的 (a)、(b) 部分得 $\log(Qqd) \le 2x^{\varepsilon/5}(\log x)^2$，而关于实零点的假设则是它的 (e) 部分取 $M = 1$（见第 6 步；对一般的 $Q$ 取 $M$ 被 $Q$ 的奇部整除）。在第一部分以及第二部分的公式 (5.6) 中，常数 $c'$ 称为 $\kappa$。

*三个引用的定理。* 证明见 Davenport [Dav00, 第 14、16、19 章] 与 Montgomery–Vaughan [MV07]：(Z1) 见定理 11.3，(Z2) 见定理 10.17，而 (Z3) 见定理 12.5 与 12.10 连同推论 12.11 之后的讨论（那里以略有不同的形式陈述）。Lean 开发把这三者全部证明。

(Z1) 无零点区域（de la Vallée Poussin、Gronwall、Landau、Titchmarsh）。存在绝对常数 $c_1 > 0$，使得对每个 $N \ge 1$ 与每个模 $N$ 的特征标 $\chi$，若 $L(\rho,\chi) = 0$ 且 $\beta \ge 1 - c_1/\log(N(|\gamma|+2))$，则 $\chi$ 为实且非主，且 $\rho$ 为实。（对 $N = 1$，这就是说 $\zeta$ 在该区域中无零点。）

(Z2) 窗口中的零点。存在绝对常数 $C_1$，使得对每个模 $N$ 的本原 $\chi$ 与每个实数 $t$，满足 $0 < \beta < 1$ 且 $|\gamma - t| \le 1$ 的零点个数至多为 $C_1\log(N(|t|+2))$。





<!-- p.62 -->

(Z3) 截断的显式公式。存在绝对常数 $C_2$，使得对每个模 $N$ 的本原 $\chi$ 与 $2 \le T \le u$，

$$\left|\psi_0(u,\chi) + \sum_{|\gamma| < T}\frac{u^\rho}{\rho}\right| \le C_2\left(\frac{u\log^2(NuT)}{T} + \log(Nu) + \sum_{|\gamma|<1}\frac{1}{|\rho|}\right), \tag{III.22}$$

其中的和取遍满足 $0 < \beta < 1$ 的零点。

我们还用到函数方程，形式为：若 $\chi$ 本原且 $0 < \beta < 1$，则 $1-\rho$ 是 $L(s,\bar\chi)$ 的零点；并用到 Dirichlet 定理 $L(1,\chi) \neq 0$。

*第 1 步：$G_\chi$ 的一个积分表示。* 对本原 $\chi$ 与 $y \ge 1$，

$$G_\chi(y) = -y\int_y^\infty \psi_0(u,\chi)\frac{du}{u^2}. \tag{III.23}$$

*证明。* 令 $\delta = 1$（若 $\chi = 1$）、$\delta = 0$（否则），于是 $\psi_0(u,\chi) = \psi(u,\chi) - \delta u$，其中 $\psi(u,\chi) = \sum_{n\le u}\Lambda(n)\chi(n)$。对实 $s > 1$，逐项积分 Dirichlet 级数得

$$H(s) = \int_1^\infty \psi_0(u,\chi)u^{-s-1}du = -\frac{1}{s}\frac{L'}{L}(s,\chi) - \frac{\delta}{s-1}. \tag{III.24}$$

由下面的第 4 步（它不使用本步），$|\psi_0(u,\chi)|u^{-2}$ 可积；为此，对实 $\chi$ 只需某个无零点的区间 $(1-c_\chi,1)$，而它因 $L(1,\chi) \neq 0$ 而存在。故可在积分号下取 $s \to 1^+$。对 $\chi \neq 1$ 这给出 $H(1) = -\frac{L'}{L}(1,\chi)$，对 $\chi = 1$ 则给出 $H(1) = -1-\gamma$，后者来自展开 $-\frac{\zeta'}{\zeta}(s) = \frac{1}{s-1} - \gamma + O(s-1)$。另一方面，由部分求和，

$$y\int_1^y \psi(u,\chi)\frac{du}{u^2} = \sum_{n\le y}\Lambda(n)\chi(n)\left(\frac{y}{n}-1\right). \tag{III.25}$$

于是 $y\int_1^y \psi_0 u^{-2}du$ 等于此和减去 $\delta y\log y$。减去 $yH(1)$ 得 $-y\int_y^\infty \psi_0 u^{-2}du = \sum_{n\le y}\Lambda(n)\chi(n)(y/n-1) - \delta y\log y - yH(1)$，它在两种情形下都是 $G_\chi(y)$。$G$ 的定义中的常数 $1+\gamma$ 也正源于此。$\square$

*第 2 步：如所用形式的无零点区域。* 设 $c_0 > 0$，$c = \min(c_1,c_0)$。设 $\chi$ 为模 $N$ 的特征标，$\lambda \ge \max(1,\log N)$。若 $\chi$ 为实且非主，再假设 $L(\beta,\chi) \neq 0$ 对 $1-c_0 < \beta < 1$ 成立。则每个满足 $\beta < 1$ 的零点 $\rho$ 都有

$$\beta \le 1 - \frac{c}{\lambda + \log(|\gamma|+3)}. \tag{III.26}$$

*证明。* 否则 $\beta > 1 - c_1/\log(N(|\gamma|+2))$，故由 (Z1)，$\chi$ 为实且非主，$\rho = \beta$ 为实。但此时 $\beta > 1 - c/(\lambda+\log 3) \ge 1 - c_0$，因为 $c \le c_0$ 且 $\lambda \ge 1$；这与假设矛盾。$\square$

*零点不靠近 $0$。* 若还有 $\chi$ 本原，则满足 $0 < \beta < 1$ 且 $|\gamma| \le 2$ 的零点有 $\beta \ge c/(3\lambda)$。事实上 $1-\rho$ 是 $L(s,\bar\chi)$ 的零点，而 (III.26) 适用于 $\bar\chi$（若 $\bar\chi$ 为实则它等于 $\chi$）；故 $1-\beta \le 1 - c/(\lambda+\log 5)$，而 $\log 5 \le 2\lambda$。

*第 3 步：$1/|\rho|$ 之和。* 在第 2 步的假设下（$\chi$ 本原），对 $T \ge 1$，

$$\sum_{|\gamma|<T}\frac{1}{|\rho|} \le C_3(\lambda + \log T)^2, \qquad C_3 = 6C_1\left(\frac{9}{c}+4\right). \tag{III.27}$$

*证明。* 按 $i = \lfloor|\gamma|\rfloor$、$0 \le i \le T$ 把零点分组。对以 $\pm i$ 为中心的两个窗口应用 (Z2)，每组至多有 $2C_1\log(N(i+2)) \le 6C_1(\lambda+\log T)$ 个零点。对 $i \le 1$（即 $|\gamma| < 2$）用





<!-- p.63 -->

$1/|\rho| \le 1/\beta \le 3\lambda/c$；对 $i \ge 2$ 用 $1/|\rho| \le 1/i$。因 $\sum_{i \le T} 1/i \le 1 + \log T$，该和至多为 $6C_1(\lambda+\log T)(6\lambda/c + 1 + \log T)$。$\square$

*第 4 步：$\psi_0$ 的界。* 在同样的假设下，存在仅依赖于 $c_0$ 的 $C_4$ 与 $c_2 > 0$，使得对 $u \ge e$（记 $v = \log u$），

$$|\psi_0(u,\chi)| \le C_4\,u\,(v+\lambda)^2\exp\left(-\frac{c_2 v}{\lambda + \sqrt{v}}\right). \tag{III.28}$$

*证明。* 在 (Z3) 中取 $T = \exp(\sqrt{v})$；则 $2 \le T \le u$。取 $c_2 = \min(c/3,1)$，并令 $\mathcal{E} = \exp(-c_2 v/(\lambda+\sqrt{v}))$。对 $|\gamma| < T$ 有 $\log(|\gamma|+3) \le \sqrt{v}+2$，故由 (III.26)，$\beta \le 1 - c/(\lambda+\sqrt{v}+2) \le 1 - c_2/(\lambda+\sqrt{v})$，且 $|u^\rho| \le u\mathcal{E}$。由第 3 步，$\sum_{|\gamma|<T}|u^\rho/\rho| \le C_3(\lambda+\sqrt{v})^2u\mathcal{E}$。(Z3) 的误差项：$1/T = e^{-\sqrt{v}} \le \mathcal{E}$，因为 $c_2 v/(\lambda+\sqrt{v}) \le \sqrt{v}$；且 $\log(NuT) \le 2(v+\lambda)$，故第一项至多为 $4(v+\lambda)^2u\mathcal{E}$。因 $u\mathcal{E} \ge 1$，第二项至多为 $(v+\lambda)^2u\mathcal{E}$，第三项至多为 $C_3\lambda^2u\mathcal{E}$。$\square$

*第 5 步：积分。* 设 $A > 0$，$c' > 0$。对充分大的 $x$，若 $y \ge \frac{1}{3}\exp(x^{\varepsilon/3})$，$1 \le \lambda \le Ax^{\varepsilon/5}(\log x)^2$，且 (III.28) 对 $u \ge y$ 成立，则 $y\int_y^\infty|\psi_0(u,\chi)|u^{-2}du \le y\exp(-c'x^{\varepsilon/8})$。

*证明。* 作代换 $u = e^v$。该积分至多为 $C_4\int_V^\infty (v+\lambda)^2\exp(-c_2 v/(\lambda+\sqrt{v}))\,dv$，其中 $V = \log y \ge \frac{1}{2}x^{\varepsilon/3}$。对 $v \ge \frac{1}{2}x^{\varepsilon/3}$ 与充分大的 $x$ 有 $\lambda \le v^{61/100}$，因为 $v^{61/100} \ge 2^{-1}x^{\varepsilon/5}x^{\varepsilon/300}$，而 $2A(\log x)^2 \le x^{\varepsilon/300}$。又有 $\sqrt{v} \le v^{61/100}$ 且 $\lambda \le v$。因此指数至少为 $\frac{c_2}{2}v^{39/100}$，且 $(v+\lambda)^2 \le 4v^2$。现在 $v^{39/100} \ge \frac{1}{2}x^{13\varepsilon/100}$，故

$$\exp\left(-\frac{c_2}{2}v^{39/100}\right) \le \exp\left(-\frac{c_2}{8}x^{13\varepsilon/100}\right)\exp\left(-\frac{c_2}{4}v^{39/100}\right), \tag{III.29}$$

而 $\int_0^\infty v^2\exp\left(-\frac{c_2}{4}v^{39/100}\right)dv$ 是有限常数。所以该积分至多是一个常数乘 $\exp\left(-\frac{c_2}{8}x^{13\varepsilon/100}\right)$。因 $\frac{13}{100} > \frac{1}{8}$，对充分大的 $x$ 它至多为 $\exp(-c'x^{\varepsilon/8})$。$\square$

*指数从哪里来。* 经典的节省是 $\exp(-c\log y/(\log N + \sqrt{\log y}))$。此处 $\log N$ 约为 $x^{\varepsilon/5}$，$\log y$ 约为 $x^{\varepsilon/3}$，故节省为 $\exp(-x^{\varepsilon/3-\varepsilon/5-o(1)})$，而 $\frac{1}{3}-\frac{1}{5} = \frac{2}{15} > \frac{1}{8}$。

*第 6 步：例外零点。* 剩下要给出仅依赖于 $B$ 的 $c_0 > 0$，使得每个导子 $N \mid Qqd$ 的实本原特征标 $\chi \neq 1$ 在 $(1-c_0,1)$ 中无零点。

(i) $N$ 被 $q$ 或 $d$ 整除。这就是定理的假设，其中常数为 $\frac{1}{400}$。

(ii) $N$ 与 $qd$ 互素。此时 $N \mid Q$。实本原特征标的导子不被 $16$ 整除，也不被奇素数的平方整除。（若 $p^2 \mid N$ 而 $p$ 为奇，则每个 $u \equiv 1 \bmod N/p$ 都是模 $N$ 的平方：$1 + \frac{N}{p}t \equiv \left(1 + \frac{N}{p}\cdot\frac{t(p+1)}{2}\right)^2$。于是 $\chi(u) = 1$，$\chi$ 可定义于模 $N/p$。类似地，当 $16 \mid N$ 时 $1 + \frac{N}{2}t \equiv \left(1+\frac{N}{4}t\right)^2$。）所以 $N$ 整除 $8$ 乘以 $Q$ 的奇部，且 $N \le 8B$。导子至多为 $8B$ 的特征标只有有限个。对每一个，$L(1,\chi) \neq 0$ 且 $L(s,\chi)$ 连续，故 $L(\beta,\chi) \neq 0$ 于某个区间 $(1-c_\chi,1]$ 上。令 $c_0$ 为这些 $c_\chi$ 与 $\frac{1}{400}$ 中的最小者。（对 $\zeta$ 只出现导子为 $4$ 与 $8$ 的实特征标。该常数可用 §III.1 的 (Q1) 显式地表为 $B$ 的函数：导子 $N \le 8B$ 的特征标的实零点 $\beta$ 满足 $1-\beta \ge \min(c_1/\log(3N), c/N)$。）

*定理 III.1.1 的 (e) 部分如何给出 (i)。* 导子 $N \mid Qqd$ 且被 $q$ 或 $d$ 整除的实本原特征标 $\chi$ 分解为 $\rho\chi_q^i\chi_d^j$，其中 $(i,j) \neq (0,0)$，$\rho$ 是导子整除 $8$ 乘以 $Q$ 的奇部的实本原特征标。(e) 部分在实轴上说 $L(\beta,\chi) \neq 0$ 对 $\beta > 1 - \frac{1}{400}$ 成立。

*结论。* 设 $\chi$ 为本原特征标、导子 $N \mid Qqd$，且 $\lambda = \max(1,\log N) \le 3x^{\varepsilon/5}(\log x)^2$。由第 6 步，第 2 步的假设以 $c_0$ 成立。故 (III.28) 对所有 $u \ge e$ 成立，而第 1 步与第 5 步给出定理。$\square$

*评注。* Lean 证明从 Siegel–Walfisz 定理获得第 1 步中的极限以及积分的收敛性。上面的论证对所说的那一个特征标只用到 (III.28)。
