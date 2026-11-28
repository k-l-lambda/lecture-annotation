<!-- p.54 -->

# 第三部分 所引用命题的证明（Part III. Proofs of the quoted statements）

第一、二部分从标记为 [quoted]（引用）的命题推出黎曼猜想。第三部分意在用同样的经典语言证明这些命题，使三部分合起来构成一个完整的证明。它正在分阶段撰写，下表记录了已完成的工作。

| 第一、二部分的命题 | 在第三部分中的状态 |
| --- | --- |
| Estimate B（估计 B）：辅助素数 $q$、$d$（§III.1） | 已证，依据四个引用的定理 (Q1)–(Q4) |
| Estimate C（估计 C）：大尺度下 $E$ 的特征标（§III.2） | 已证，依据三个引用的定理 (Z1)–(Z3) 与定理 III.1.1(e) |
| 列的集合 $T_2$ 与 $T$（§III.3） | 已构造并给出证明（初等）；它们在 (M) 中的用法尚未写出 |
| 不等式 (M)、theta 核的大小（§I.7 第 2 项；§III.4） | 对一个块、一个映射和一条链的解析估计已在一个抽象的框架中证明；构造中的映射是它的实例一事是引用的（§III.4 中列表的第 (vi) 项）；有四处段落是条件性的（参照均方、一个提升的特征值、逐行比较、链末的配对）；本节末尾列出的算术输入未证明 |
| 不等式 (M)、惰性素数处的可除性（§I.7 第 1 项；§III.5） | 写于 §III.5，以 theta 核在二阶对数（height-two logarithm）坐标中的整性（假设 (B)）为条件，该假设取自 Lean 开发（Lean development）。在 (B) 之下，对幂级数的局部估计对长度为二的轨道已获证明；对更长的轨道还要用到一条引自 Lean 的对偶性（duality）陈述。theta 核满足 (B)、标架与标号、以及其余素数这些事项均未证明 |
| 不等式 (M)、从导数到格（§III.6） | 已证：关于格的斜率的引理、素数和的形状及其按素数类的拆分、数字损失、在一个素数类处的不等式，以及素数和的若干项的界。引用：十一个损失和及其总和的界。以来源的两条陈述（关于赋值与关于格）为条件：粘合格上的定理。仅一个模型情形：两侧的比较。引用：关于赋值的陈述本身 |
| 不等式 (M)、大小界的算术输入（§III.7） | 已证：大小不等式 (III.75) 由十一个具名输入推出；一个经过指标修正的周期平均值等于 $\log\Omega_E$，在彼处所述的关于周期与域的假设之下（它与输入 (S4) 的周期的等同，依赖于来源的另外两条陈述，以及一条在彼处已证的陈述）。这十一个输入是引用的，其中包括内积公式、余体积与局部指标界 |
| 不等式 (M)、迹公式估计（§III.8） | 已证：第二部分 §6.9 的维数界由来源的三条陈述（关于迹、秩与配对）以及推论 T2 的大小条件与子空间条件推出；迹估计的一个有限模型。这三条陈述，以及它们背后的定理，是引用的 |

<!-- p.55 -->

| 第一、二部分的命题 | 在第三部分中的状态 |
| --- | --- |
| 不等式 (M)、伽罗瓦上同调的界（§III.9） | 已证：从该界到分母之界的步骤，以及在 $\mathbb{Q}$ 上某些情形中的消没，来自引用的定理。该界本身是引用的，并附有来源中关于其证明的说明 |
| 不等式 (M)、其余部分：映射与权重的构造；§III.4–III.9 的抽象对象与构造中相应对象的等同；以及 (M) 的装配 | 尚未开始；引用 |

因此目前第一至第三部分从不等式 (M) 以及所引用的定理推出黎曼猜想，而 (M) 是引用的。在 (M) 所需的内容中，§III.4–III.9 证明了表中所述的各部分，其条件性一如表中所述。

下面的陈述译自公告的 Lean 开发。在第三部分中，"来源"（the source）始终指这一 Lean 开发。对 §III.1–III.3 而言，每一条都是最终定理实际依赖的陈述（§III.4–III.9 见各节的评注）：我们计算了 Lean 定理 riemannHypothesis 所依赖的全部声明的集合，并核验了这些陈述属于该集合。

对 §III.1–III.3，同样的核验也对这些节所沿用的 Lean 证明中的引理做了（例如 QH.thinH、twistK、meanSqK、bad_share、tailK、count_bad、hostThickExists、topsChoiceH）；它们全都属于最终定理所依赖的声明。

*对第二部分来源引用的一处更正（A correction to the source references of Part II）。* 同样的计算表明，第二部分中引用的若干陈述存在于档案库（archive）中，但并不在 riemannHypothesis 所依赖的 1,478,198 条声明之内：[23] 的 Fock 范数与 jet 定义；[14] 的陈述 ChainInt、[20] 的 FrameLA 与 FrameLast、以及 [17] 的 CountIdentity（所使用的是别处同名的陈述）；[17] 中关于 Behrend 集的定义；以及 [6] 中按所引用形式的不等式。这些是平行的或更早的表述。对 [13] 的线性性陈述也同样如此。第二部分的数学并不依赖它们，因为第二部分所证明的东西是它直接证明的；但对这些条目，"来源的陈述"一语应读作"档案库中的一条陈述"。所用到的陈述包括：区间上的 Landau 引理 [1]，辅助素数 [9, 29]，加权和 ASK 与 MAIN [3]，映射的高度 [25]，Chowla–Selberg 周期 [16]，子式同余 [15]，数字不等式 StarArith [21]，层饼公式（layer-cake formula）、Bessel 恒等式与 [19] 的局部比较，[28] 的每个平移的界 each_unit_bound_statement 连同 [7] 中定义的假设（[7] 的平均化陈述 MeanBoundSecondForm 未被使用），以及伽罗瓦上同调的界 [8]。

## III.1 辅助素数：Estimate B 的证明（The auxiliary primes: proof of Estimate B）

对本原 Dirichlet 特征标（character）$\chi \neq 1$，如第一部分那样置

$$G_\chi(y) = \sum_{n \le y} \Lambda(n)\chi(n)\left(\frac{y}{n}-1\right) + y\frac{L'}{L}(1,\chi). \tag{III.1}$$

对奇素数 $p$，用 $\chi_p$ 表示模 $p$ 的 Legendre 符号。

<!-- p.56 -->

**定理 III.1.1 (Theorem III.1.1)**（辅助素数；[9] 中的 QH.pairEx，[29] 中的陈述）。设 $M \ge 1$ 为整数，$0 < \varepsilon < \frac{1}{52}$，$A \ge 1$。存在 $Y_1$，使得对每个 $Y \ge Y_1$ 都存在素数 $q$ 与 $d$，具有以下性质。

(a) $q \equiv 3 \bmod 8$ 且 $\frac{1}{2}Y^{\varepsilon/5} < \log q \le Y^{\varepsilon/5}$。

(b) $d \equiv 7 \bmod 16$ 且 $\frac{1}{2}Y^{\varepsilon/5}(\log Y)^2 < \log d \le Y^{\varepsilon/5}(\log Y)^2$。

(c) $q$ 整除 $d+1$，且每个奇素数 $p \le Y^{\varepsilon/5}$ 也整除 $d+1$。$q$ 与 $d$ 都不整除 $M$。

(d) 设 $\xi$ 是模 $M$ 的 Dirichlet 特征标，$(i,j) \in \{0,1\}^2$，$(i,j) \neq (0,0)$。设 $\chi$ 是诱导出 $\xi\chi_q^i\chi_d^j$ 的本原特征标。则对所有满足 $Y \le y \le Y^A$ 的 $y$，

$$|G_\chi(y)| \le y^{1/2+\varepsilon/2} \qquad \text{and} \qquad \left|\frac{L'}{L}(1,\chi)\right| \le 4\log y. \tag{III.2}$$

(e) 设 $\rho$ 是实本原特征标，其导子（conductor）整除 $8M$，设 $(i,j) \neq (0,0)$，并设 $\chi$ 是诱导出 $\rho\chi_q^i\chi_d^j$ 的本原特征标。则在区域

$$\operatorname{Re} s > 1 - \frac{1}{400}, \qquad |\operatorname{Im} s| \le 8M \exp\left(Y^{\varepsilon/5}\right)\exp\left(y\,Y^{\varepsilon/5}(\log Y)^2\right) \tag{III.3}$$

中 $L(s,\chi) \neq 0$。

*评注。*（1）对 $\zeta$ 取 $M = 1$ 与 $A \ge \frac{3}{2}$。此时 (d) 给出第一部分的 Estimate B，其中 $x = y$，区间 $[Y, Y^{3/2}]$ 含于 $[Y, Y^A]$，指数 $\frac{1}{2}+\frac{\varepsilon}{2}$ 取代了 $\frac{1}{2}+\varepsilon$。

（2）导子远大于 $y$：$\log q$ 是 $Y$ 的一个幂。所以 (d) 不可能是关于某个固定特征标、当 $y \to \infty$ 时的陈述。它是关于精心选取的 $q$ 与 $d$ 的陈述。

（3）条件 (c) 有一个在第一部分中看不见的推论。若 $p$ 是满足 $p \le Y^{\varepsilon/5}$ 的奇素数，则 $d \equiv -1 \bmod p$，又因 $d \equiv 3 \bmod 4$，二次互反律给出 $\chi_d(p) = \left(\frac{-1}{p}\right)(-1)^{(p-1)/2} = 1$。又 $\chi_d(2) = 1$。所以直到 $Y^{\varepsilon/5}$ 的每个素数都在 $\mathbb{Q}(\sqrt{-d})$ 中分裂；承载第一部分论证的惰性素数（inert prime）全都超过 $Y^{\varepsilon/5}$。

（4）(e) 部分用于 Estimate C：它排除导子被 $q$ 或 $d$ 整除的实特征标的例外实零点（exceptional real zero）。

### 定理 III.1.1 的证明

证明从一个素数集合中随机选取 $q$，再从第二个集合中随机选取 $d$，并说明大多数选法都可行。对所选的素数必须有两件事成立：一个对 $n \le Z$ 的求和必须很小（这来自对素数的均方），一个尾部 $n > Z$ 必须很小（这来自一个无零点盒，由零点密度定理它对除少数素数之外的所有素数成立）。全文中 $\tau = \varepsilon/2$，

$$Z = Y^{400A}, \qquad z = Y^{\varepsilon/5}, \qquad z' = Y^{\varepsilon/5}(\log Y)^2, \tag{III.4}$$

而 $Y$ 相对于 $M$、$\varepsilon$、$A$ 充分大。常数 $C$、$c$ 是绝对的，或只依赖于 $A$，除非另有说明。

**引用的定理。**

(Q1) 带唯一性的无零点区域（Landau, Page；[Dav00, 第 14 章]，[Pag35]；此处这种显式形式见 [TZ21, §1]）。令 $c_1 = \frac{1}{13}$。对每个模 $m \ge 2$，函数 $L(s,\chi)$（$\chi$ 模 $m$）在 $\beta \ge 1 - c_1/\log(m(|\gamma|+3))$ 中没有零点，至多有一个实非主特征标 $\chi_1$ 的一个单实零点 $\beta_1$ 例外。此外 $\beta_1 \le 1 - c/m$；这由 [TZ21, §1] 中记录的界 $\beta_1 \le 1 - c'm^{-1/2}$ 推出。这就是 (Q2) 所指的例外零点。

<!-- p.57 -->

(Q2) 大模数等差数列中的素数（Thorner 与 Zaman [TZ21, 推论 1.4]；这类结果可追溯到 Linnik 与 Gallagher [Gal70]，另见 [Bom87]）。存在绝对常数 $c_3 > 0$，使得对互素的 $m \ge 2$ 与 $b$，以及 $t \ge m^{12}$，

$$\sum_{p \le t,\ p \equiv b\ (m)} \log p = \Lambda_b(t)\left(1 + O(\kappa(t))\right), \qquad \Lambda_b(t) = \frac{1}{\varphi(m)}\left(t - \chi_1(b)\frac{t^{\beta_1}}{\beta_1}\right), \tag{III.5}$$

其中 $\kappa(t) = \exp(-c_3\log t/\log m) + \exp\left(-c_3(\log t)^{3/5}(\log\log t)^{-1/5}\right)$。含 $\chi_1$ 的项只当 (Q1) 的例外零点对模 $m$ 存在时才出现。

(Q3) 零点密度（Montgomery [Mon71, 定理 12.2]）。导子至多为 $Q$、且使 $L(s,\chi)$ 有满足 $\beta > 1 - \frac{1}{400}$、$|\gamma| \le Q$ 的零点的本原特征标 $\chi$ 的个数至多为 $CQ^{1/4}$。

(Q4) 无零点盒中的对数导数（Landau 引理 [Tit86, §3.9]、[MV07, 引理 6.3] 以及 $L(s,\chi)$ 的凸性界的一个标准推论）。设 $\chi \neq 1$ 为本原特征标、导子至多为 $Q$，并设 $L(s,\chi) \neq 0$ 于 $\operatorname{Re} s > 1 - \frac{1}{400}$、$|\operatorname{Im} s| \le Q$。则对每个 $\delta > 0$ 存在 $K_\delta$，使 $\left|\frac{L'}{L}(s,\chi)\right| \le K_\delta\log Q$ 对 $\operatorname{Re} s \ge 1 - \frac{1}{400} + \delta$、$|\operatorname{Im} s| \le Q-1$ 成立。

*(Q2) 所使用的形式。* 设 $U \ge m^{24}$，并记 $\pi^*(U;m,b)$ 为满足 $U^{1/2} < p \le U$ 的素数 $p \equiv b \bmod m$ 的个数。则

$$\left|\pi^*(U;m,b) - \mathcal{M}_b\right| \le k\,\mathcal{M}_b, \qquad \mathcal{M}_b = \frac{1}{\varphi(m)}\int_{U^{1/2}}^{U}\left(1 - \chi_1(b)t^{\beta_1-1}\right)\frac{dt}{\log t}, \tag{III.6}$$

其中 $k = A_0\left(e^{-c_4\log U/\log m} + e^{-c_4\sqrt{\log U}}\right)$。*证明。* 在 $[U^{1/2}, U]$ 上 $t \ge m^{12}$，且 $(\log t)^{3/5}(\log\log t)^{-1/5} \ge \frac{1}{2}\sqrt{\log U}$，因此 (Q2) 中的相对误差连同其隐含常数，对适当的 $A_0$、$c_4$ 至多为 $k/20$。记 $\theta(t)$ 为 (Q2) 中的和。由部分求和，$\pi^* = \theta(U)/\log U - \theta(U^{1/2})/\log U^{1/2} + \int_{U^{1/2}}^{U}\theta(t)\,dt/(t\log^2 t)$。把 $\theta$ 换成 $\Lambda_b$ 恰好给出 $\mathcal{M}_b$，因为 $\Lambda_b'(t) = (1-\chi_1(b)t^{\beta_1-1})/\varphi(m)$。函数 $\Lambda_b$ 为正且递增，故误差至多为 $\frac{k}{20}\Lambda_b(U)\left(\frac{1}{\log U} + \frac{2}{\log U} + \frac{2}{\log^2 U}\right)$。最后 $\Lambda_b(U) \le 4\int_{U^{1/2}}^{U}\Lambda_b' \le 4\log U\cdot\mathcal{M}_b$：若 $\chi_1(b) = 1$，导数 $\Lambda_b'$ 递增，否则它介于 $1/\varphi(m)$ 与 $2/\varphi(m)$ 之间。$\square$

Lean 开发把四者全部证明。对 (Q2) 与 (Q3) 它有自己的证明：(Q2) 来自零点密度估计与 Deuring–Heilbronn 现象，(Q3) 借助一个 mollifier 与 Halász–Montgomery 不等式。就 (Q3) 而言，已发表的定理远强于所用到的部分。

*素数的集合。* 设 $m_0$ 为被 $8$ 整除的正整数，$a_0$ 为与 $m_0$ 互素的整数，$U > 1$。置

$$P = P(m_0,a_0,U) = \{q \text{ 素数} : U^{1/2} < q \le U,\ q \equiv a_0 \bmod m_0\}. \tag{III.7}$$

称 $(m_0,a_0,U)$ **可容许**（admissible），若

$$\tfrac{1}{4}(\log Y)^2\log m_0 \le \log U, \qquad Y^{\varepsilon/6} \le \log U \le Y^{\varepsilon/4}, \tag{III.8}$$

且 $m_0$ 的每个素因子要么至多为 $Y^{1/4}$，要么大于 $Z^2$。

*第 1 步：$P$ 的素数上的特征标。* 设 $(m_0,a_0,U)$ 可容许，$B > 0$，且 $Y$ 也相对于 $B$ 充分大。则 $|P| \ge U^{9/10}$。此外，在满足 $1 < s \le Z^2$ 与 $(s,m_0)=1$ 的奇平方自由数 $s$ 中，至多有一个不满足下述界；若存在，称之为 $n^*$：

$$\left|\sum_{q\in P}\left(\frac{q}{s}\right)\right| \le Y^{-B}|P|. \tag{III.9}$$

<!-- p.58 -->

*证明。* 用模 $m = m_0s$ 的 (III.6)。由 (III.8)，$\log m \le \log m_0 + 800A\log Y$ 且 $\log U/\log m \ge c(\log Y)^2$（若 $\log m_0 \le \log Y$，用 $\log U \ge Y^{\varepsilon/6}$）。于是 $U \ge m^{24}$ 且 $k \le Y^{-B-1}$。每个 $q \in P$ 都超过 $Z^2 \ge s$，因为 $\log q > \frac{1}{2}Y^{\varepsilon/6}$，故 $q \nmid s$。把 $P$ 按模 $m_0s$ 的剩余类 $b$ 拆分，其中 $b \equiv a_0 \bmod m_0$，$(b,s)=1$；符号 $\left(\frac{b}{s}\right)$ 在每个类上为常数，而该类含有 $P$ 的 $\pi^*(U;m,b)$ 个元素。于是

$$\sum_{q\in P}\left(\frac{q}{s}\right) = \sum_b \left(\frac{b}{s}\right)\mathcal{M}_b + O\left(k\sum_b \mathcal{M}_b\right). \tag{III.10}$$

*误差项。* 因 $k \le \frac{1}{2}$，(III.6) 给出 $\mathcal{M}_b \le 2\pi^*(U;m,b)$，故 $\sum_b \mathcal{M}_b \le 2|P|$。（这正是需要相对误差的原因：若模 $m_0$ 自身有例外零点，$P$ 可能很小。）

*主项。* $\mathcal{M}_b$ 中不含 $\chi_1$ 的部分对所有 $b$ 相同，而 $b \mapsto \left(\frac{b}{s}\right)$ 是类 $b \equiv a_0 \bmod m_0$ 上的非主特征标（$s$ 平方自由、为奇、与 $m_0$ 互素且大于 1）。故这些部分相互抵消。含 $\chi_1$ 的部分同样抵消，除非 $\chi_1(b)\left(\frac{b}{s}\right)$ 在这些类上为常数。在后一情形，若还有 $\beta_1 > 1 - \frac{c_1}{3\log(m_0Z^2)}$，则称 $s$ 为**坏的**（bad）。

*至多有一个 $s$ 是坏的。* 若 $s_1, s_2$ 都是坏的，对模 $m_0s_1s_2$ 应用 (Q1)；由于 $3\log(m_0s_1s_2) \le 3\log(m_0Z^2)$，两个例外零点都落在其区域内，故这两个例外特征标由同一个特征标诱导。于是对与 $s_1s_2$ 互素的 $u \equiv 1 \bmod m_0$ 有 $\left(\frac{u}{s_1}\right) = \left(\frac{u}{s_2}\right)$，从而 $s_1 = s_2$。所以至多有一个 $s = n^*$ 是坏的。

*其余的 $s$。* 若 $s$ 不是坏的，且含 $\chi_1$ 的部分不抵消，则在积分范围上 $t^{\beta_1-1} \le U^{-(1-\beta_1)/2} \le U^{-c_1/(6\log(m_0Z^2))} \le Y^{-B-1}$，故含 $\chi_1$ 的部分至多是不含它那部分的 $Y^{-B-1}$ 倍，因而至多为 $2Y^{-B-1}\mathcal{M}_b$。合起来 $\left|\sum_{q\in P}\left(\frac{q}{s}\right)\right| \le (2k + 4Y^{-B-1})|P| \le Y^{-B}|P|$。

*$P$ 的大小。* 用 $m = m_0$、$b = a_0$ 的 (III.6)：$|P| \ge \frac{1}{2}\mathcal{M}_{a_0}$。由 (Q1)，$1 - \beta_1 \ge c/m_0$，故对 $t \ge U/2$ 有 $1 - t^{\beta_1-1} \ge c'/m_0$，且 $\mathcal{M}_{a_0} \ge c'U/(2m_0^2\log U)$。因 $\log m_0 \le 4\log U/(\log Y)^2$，这超过 $2U^{9/10}$。$\square$

*第 2 步：均方。* 对 $y \ge 1$、奇素数 $q$ 以及满足 $|\kappa(n)| \le 1$ 的函数 $\kappa$，置

$$S(y,q,\kappa) = \sum_{n \le Z} \Lambda(n)\min\left(1,\frac{y}{n}\right)\kappa(n)\left(\frac{n}{q}\right). \tag{III.11}$$

设 $(m_0,a_0,U)$ 可容许。则对 $Y \le y \le Y^A$ 及每个这样的 $\kappa$，

$$\sum_{q\in P}|S(y,q,\kappa)|^2 \le Cy\log y\,|P|. \tag{III.12}$$

*证明。* 记 $c_n = \Lambda(n)\min(1,y/n)$。展开平方得

$$\sum_{q\in P}|S|^2 \le \sum_{n,n'\le Z} c_n c_{n'}\left|\sum_{q\in P}\left(\frac{nn'}{q}\right)\right|. \tag{III.13}$$

每个 $q \in P$ 都超过 $Z^2 \ge nn'$，因为 $\log q > \frac{1}{2}Y^{\varepsilon/6}$。设 $s$ 为不整除 $m_0$ 且在 $nn'$ 中出现奇次幂的素数之积。所有 $q \in P$ 都在模 $m_0$ 的同一个剩余类中，且 $8 \mid m_0$；故由二次互反律及其补充定律，$\left(\frac{nn'}{q}\right) = \pm\left(\frac{s}{q}\right)$，符号不依赖 $q$。由第 1 步，内和至多为 $Y^{-A-1}|P|$，除非 $s = 1$ 或 $s = n^*$，此时以 $|P|$ 为其界。

各项 $n, n'$ 是素数幂。置 $\sigma(p) = \sum_{p^j \le Z} c_{p^j}$。可验证 $\sigma(p) \le 3\log y$，且对 $p > y$ 有 $\sigma(p) \le 2y\log p/p$，由 Chebyshev 的界得 $\sum_p \sigma(p)^2 \le Cy\log y$。称 $n$ 为**中性的**（neutral），若它是某个素数的偶次幂，或整除 $m_0$ 的某个素数的幂；记 $R$ 为 $c_n$ 在

<!-- p.59 -->

$n \le Z$ 上对此类 $n$ 的和。偶次幂至多贡献 $C\sqrt{y}$。整除 $m_0$ 且不超过 $Z$ 的素数至多有 $Y^{1/4}$ 个，故此类素数至多有 $Y^{1/4}$ 个，每个贡献至多 $3\log y$。于是 $R \le C\sqrt{y}$。

*$s = 1$ 的数对。* 或者 $n, n'$ 是同一素数的幂，或者二者都是中性的。它们的贡献至多为 $\left(\sum_p \sigma(p)^2 + R^2\right)|P| \le Cy\log y\,|P|$。

*$s = n^*$ 的数对。* 由于 $n, n'$ 是素数幂，这样的数对只当 $n^*$ 是一个素数或两个素数之积时才存在；此时 $n, n'$ 中之一是某个固定素数的幂，另一个是第二个固定素数的幂或中性的。贡献至多为 $(2\cdot 9\log^2 y + 6\log y\cdot R)|P| \le Cy|P|$。

*所有其他数对。* 因 $\sum_{n\le Z} c_n \le y\sum_{n\le Z}\Lambda(n)/n \le Cy\log Z$，它们至多贡献 $Y^{-A-1}(Cy\cdot 400A\log Y)^2|P| \le Cy|P|$，因为 $y \le Y^A$。$\square$

*第 3 步：一次性处理所有 $y$。* 设 $(m_0,a_0,U)$ 可容许，$\kappa$ 如前。使得对某个 $y \in [Y, Y^A]$ 有 $|S(y,q,\kappa)| > \frac{1}{2}y^{1/2+\tau}$ 的 $q \in P$ 的个数至多为 $C_\tau Y^{-\tau}|P|$。

*证明。* 作为 $y$ 的函数，$S$ 连续且分段线性，导数 $D(y) = \sum_{y < n \le Z}\Lambda(n)\kappa(n)\left(\frac{n}{q}\right)/n$。要点在于 $yD(y) = S(y,q,\kappa_y)$，其中 $\kappa_y$ 是 $\kappa$ 限制到 $n > y$ 上。（III.12）关于 $\kappa$ 是一致的，故也给出 $\sum_{q\in P}|D(y)|^2 \le C\log y\,|P|/y$。在块 $I = [W, \min(2W, Y^A)]$（$Y \le W$）上，由 Cauchy–Schwarz 不等式 $|S(y)|^2 \le 2|S(W)|^2 + 2W\int_I|D|^2$，故 $\sum_q \max_{y\in I}|S(y)|^2 \le CW\log W\,|P|$。由 Chebyshev 不等式，块上满足 $\max|S| > \frac{1}{2}W^{1/2+\tau}$ 的 $q$ 的个数至多为 $CW^{-2\tau}\log W\,|P| \le (C/\tau)W^{-\tau}|P|$。对块 $W = 2^jY$ 求和。$\square$

*第 4 步：尾部。* 对本原特征标 $\chi \neq 1$ 与 $w \ge 1$，置

$$t_\chi(w) = -\frac{L'}{L}(1,\chi) - \sum_{n \le w}\frac{\Lambda(n)\chi(n)}{n}, \tag{III.14}$$

即 $-\frac{L'}{L}(1,\chi)$ 之级数的尾部。设 $\chi$ 的导子至多为 $Q$，并设 $L(s,\chi) \neq 0$ 于 $\operatorname{Re} s > 1 - \frac{1}{400}$、$|\operatorname{Im} s| \le Q$。则对 $Q \ge 2$、$w \ge 2$、$0 < \eta \le 1$ 与 $0 < \delta \le \frac{1}{800}$，

$$|t_\chi(w)| \le K'_\delta\left((\log Q)^2 w^{-1/400+\delta} + \frac{w\log Q}{\eta Q}\right) + \frac{2(w\eta+1)\log(2w)}{w}. \tag{III.15}$$

*证明。* 沿用上面的 $G_\chi$。对 $h = w\eta$，由定义直接得到

$$G_\chi(w+h) - G_\chi(w) = -h\,t_\chi(w) + \sum_{w < n \le w+h}\Lambda(n)\chi(n)\left(\frac{w+h}{n}-1\right), \tag{III.16}$$

而最后这个和按绝对值至多为 $h(h+1)\log(2w)/w$。另一方面，由核为 $y^s/(s(s-1))$ 的 Perron 公式，

$$G_\chi(y) - y\frac{L'}{L}(1,\chi) = \frac{1}{2\pi i}\int_{\operatorname{Re} s = 2} -\frac{L'}{L}(s,\chi)\frac{y^s}{s(s-1)}\,ds. \tag{III.17}$$

把围道中 $|\operatorname{Im} s| \le Q/2$ 的部分移到直线 $\operatorname{Re} s = \sigma_1 = 1 - \frac{1}{400} + \delta$ 上。没有零点被跨过。$s = 1$ 处的极点的留数为 $-y\frac{L'}{L}(1,\chi)$，它抵消了左边的项。于是 $G_\chi(y)$ 是沿新围道的积分。取 $y = w+h$ 与 $y = w$ 处的差。在直线 $\operatorname{Re} s = \sigma_1$ 上，$|(w+h)^s - w^s| \le 4\eta|s|w^{\sigma_1}$，这抵消掉一个因子 $|s|$，而 (Q4) 给出对数导数的界；此部分至多为 $K_\delta\log Q\cdot\eta w^{\sigma_1}\log Q$。水平线段以及直线 $\operatorname{Re} s = 2$ 的其余部分至多贡献 $K_\delta\log Q\cdot w^2/Q$。除以 $h = w\eta$。$\square$

*两个推论。* 设 $\chi$ 如第 4 步，且 $Y^{\varepsilon/6} \le \log Q \le Y^{\varepsilon/4}$。

<!-- p.60 -->

(a) $Y^A|t_\chi(Z)| \le Y^\varepsilon$。在 (III.15) 中取 $w = Z = Y^{400A}$，$\eta = Y^{-2A}$，$\delta = \varepsilon/(1600A)$。第一项给出 $Y^A\cdot Y^{\varepsilon/2}\cdot Y^{-A+\varepsilon/4}$；第二项至多为 $Y^{404A}e^{-Y^{\varepsilon/6}}$；第三项至多为 $801A\,Y^{-A}\log Y$。这正是数字 $400$ 与 $\frac{1}{1600}$ 相配之处：$Z^{-1/400} = Y^{-A}$ 偿付因子 $y \le Y^A$。

(b) 若 $\log Q \le 3z'$ 且 $\varepsilon < \frac{1}{52}$，则 $\left|\frac{L'}{L}(1,\chi)\right| \le 4\log Y$。取 $w = (\log Q)^{1000}$，$\eta = (\log Q)^{-5}$，$\delta = \frac{1}{4000}$，于是 $(\log Q)^2w^{-1/400+\delta} = (\log Q)^{-1/4}$；此时 (III.15) 给出 $|t_\chi(w)| \le C$，且 $\left|\sum_{n\le w}\Lambda(n)\chi(n)/n\right| \le \log w + C = 1000\log\log Q + C$。现在 $\log\log Q \le \frac{\varepsilon}{5}\log Y + 2\log\log Y + \log 3$。所以 $\left|\frac{L'}{L}(1,\chi)\right| \le 200\varepsilon\log Y + 2000\log\log Y + C$，而 $200\varepsilon < \frac{50}{13}$。这一步需要 $\varepsilon < \frac{1}{50}$；它是最接近用到假设 $\varepsilon < \frac{1}{52}$ 的一步。

*第 5 步：从 $S$ 与尾部到 $G_\chi$。* 对 $y \le Z$，且当 $n \le Z$ 时 $\chi(n) = \kappa(n)\left(\frac{n}{q}\right)$，

$$G_\chi(y) = -S(y,q,\kappa) - y\,t_\chi(Z). \tag{III.18}$$

事实上

$$-S = -\sum_{n\le y}\Lambda(n)\chi(n) - y\sum_{y < n \le Z}\frac{\Lambda(n)\chi(n)}{n}, \qquad -y\,t_\chi(Z) = y\frac{L'}{L}(1,\chi) + y\sum_{n\le Z}\frac{\Lambda(n)\chi(n)}{n}. \tag{III.19}$$

*第 6 步：$P$ 的多数素数是好的。* 设 $(m_0,a_0,U)$ 可容许，$1 \le F \le U^{1/2}$ 且 $\log(FU) \le Y^{\varepsilon/4}$，并设 $\Xi$ 是一个至多含 $R$ 个导子不超过 $F$ 的本原特征标的集合。则 $P$ 非空，且对 $P$ 中除至多 $\frac{1}{2}|P|$ 个元素之外的所有 $q$（当 $Y$ 相对于 $R$ 充分大时），每个 $\xi \in \Xi$ 都具有以下性质。特征标 $\chi = \xi\chi_q$ 是本原且非主的，导子至多为 $FU$；$L(s,\chi) \neq 0$ 于 $\operatorname{Re} s > 1 - \frac{1}{400}$、$|\operatorname{Im} s| \le FU$；并且 $|G_\chi(y)| \le y^{1/2+\tau}$ 对 $Y \le y \le Y^A$ 成立。

*证明。* 因 $q > U^{1/2} \ge F$，素数 $q$ 不整除 $\xi$ 的导子，故 $\xi\chi_q$ 本原，且 $q$ 由它唯一确定。于是由 (Q3)，使得某个形如 $\xi'\chi_q$（$\xi'$ 的导子至多为 $F$）的本原特征标在高度为 $FU$ 的盒中有零点的 $q \in P$ 的个数至多为 $C(FU)^{1/4} \le CU^{3/8}$，而它至多为 $\frac{1}{4}U^{9/10} \le \frac{1}{4}|P|$。由对每个 $\xi \in \Xi$ 施用的、取 $\kappa = \xi$ 的第 3 步，使得对某个 $y$ 与某个 $\xi$ 有 $|S(y,q,\xi)| > \frac{1}{2}y^{1/2+\tau}$ 的 $q$ 的个数至多为 $RC_\tau Y^{-\tau}|P| \le \frac{1}{4}|P|$。对剩下的 $q$，(III.18) 以及取 $Q = FU$ 的第 4 步推论 (a) 给出 $|G_\chi(y)| \le \frac{1}{2}y^{1/2+\tau} + Y^\varepsilon \le y^{1/2+\tau}$。$\square$

*第 7 步：$q$ 与 $d$ 的选取。*

*素数 $q$。* 取 $m_0 = 8$，$a_0 = 3$，$U = e^z$。这可容许。取 $F = 8M$，并取 $\Xi$ 为导子整除 $8M$ 的全部本原特征标，包含主特征标。第 6 步给出一个素数 $q \equiv 3 \bmod 8$，满足 $\frac{z}{2} < \log q \le z$，使得每个 $\xi\chi_q$ 都具有那三条性质，盒高为 $8Me^z$。

*素数 $d$。* 现在取 $m_0 = 16\,q\prod_{3 \le p \le z}p$，并令 $a_0$ 为满足 $a_0 \equiv 7 \bmod 16$、$a_0 \equiv -1$ 模 $q$ 以及模每个奇素数 $p \le z$ 的剩余类。取 $U = e^{z'}$。则 $\log m_0 \le 4z = 4z'/(\log Y)^2$，且 $m_0$ 的素因子至多为 $z \le Y^{1/4}$，或等于 $q$，而 $q$ 超过 $Z^2$。故 $(m_0,a_0,U)$ 可容许。取 $F = 8Me^z \le U^{1/2}$，$\Xi = \{\xi\chi_q^a\}$，其中 $\xi$ 如前、$a \in \{0,1\}$。第 6 步给出一个素数 $d \equiv 7 \bmod 16$，满足 $\frac{z'}{2} < \log d \le z'$，且 $d \equiv -1$ 模 $q$ 以及模直到 $z$ 的每个奇素数，使得每个 $\xi\chi_q^a\chi_d$ 都具有那三条性质，盒高为 $8Me^{z+z'}$。

*验证。* (a)–(c) 各部分的成立由构造给出；$q, d > 8M$。对 (d)：模 $M$ 的特征标 $\xi$ 由某个导子整除 $M$ 的本原特征标诱导，故诱导出 $\xi\chi_q^i\chi_d^j$ 的本原特征标正是所处理的那些之一，且在 $[Y, Y^A]$ 上有 $|G_\chi(y)| \le y^{1/2+\varepsilon/2}$。界 $\left|\frac{L'}{L}(1,\chi)\right| \le 4\log Y \le 4\log y$ 是第 4 步的推论 (b)，其中 $\log Q \le \log(8M) + z + z' \le 3z'$。(e) 部分则是无零点盒。$\square$

<!-- p.61 -->

*评注。*（1）不存在循环论证。对特征标 $\chi$ 并未假定任何具有黎曼猜想强度的东西。界 $y^{1/2+\tau}$ 是长度固定为 $Z = Y^{400A}$ 的一个和在素数族 $q$（$\log q \ge \frac{1}{2}Y^{\varepsilon/6}$，远远超过该长度）上的均方大小。当 $q$ 变化时，符号 $\left(\frac{n}{q}\right)$（$n \le Z$）表现得像独立符号；互反律把该陈述转化为关于素数 $q$ 落在远小于 $q$ 的模 $m_0s$ 的等差数列中的陈述，而在那里 (Q2) 适用。无零点盒是同一类的弱性质，并且由 (Q3) 它对除少数 $q$ 之外的所有 $q$ 都得证。

（2）(e) 部分对每个导子整除 $8M$ 的本原 $\rho$ 都证明，无论实与非实。

（3）均值 (III.12) 的获得不用大筛不等式。了解 Heath-Brown 关于实特征标的大筛 [HB95] 的读者会认出这一陈述；上面的路线则使用等差数列中的素数。

## III.2 大尺度：Estimate C 的证明（The large scale: proof of Estimate C）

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

<!-- p.64 -->

## III.3 列的集合 $T_2$ 与 $T$（The sets of columns $T_2$ and $T$）

§I.5 的表有 $n$ 列，由 §I.5 的群 $H$ 作指标。它循环、阶为 $n$；固定一个与 $A = \mathbb{Z}/n\mathbb{Z}$ 的同构并按加法书写，于是第二部分的平移 $uT_2$ 变成 $u_0 + T_2$。该构造挑出两个列的集合。二者都只需通过此处证明的组合性质来使用；(M) 如何使用它们属于尚未写出的部分。全文中 $x$ 充分大，$0 < \varepsilon < \frac{1}{52}$，且 $x^{2+8\varepsilon} \le n \le 2x^{2+8\varepsilon}$。

### 集合 $T_2$：Behrend 的一个构造（The set $T_2$: a construction of Behrend）

**定理 III.3.1 (Theorem III.3.1)**（[27] 中的 hostThickExists；hostThickOrbit、thickFrame2）。设 $L \ge 2$ 为满足 $L \le C_L\log x$ 的整数。对相对于 $\varepsilon$ 与 $C_L$ 充分大的 $x$，存在由正整数组成的集合 $T_2$，具有以下性质。

(a) 对每个 $s \in T_2$ 有 $4Ls < n$，且 $|T_2| \ge x^{-\varepsilon}n$。

(b) 无关系。若 $s_1, s_2, s_3 \in T_2$ 互不相同，$i, j$ 为整数且 $0 < |i|, |j| \le L$，$i \neq j$，则 $j(s_2 - s_1) \neq i(s_3 - s_1)$。

(c) 等差数列与 $T_2$ 的平移很少相交。设 $u_0, t, h \in \mathbb{Z}/n\mathbb{Z}$。若 $h$ 的加法阶超过 $4L$，则在任意 $L$ 个连续项 $t+ih$ 中至多有两个落在 $u_0 + T_2$ 中。若 $h$ 的阶至多为 $4L$，则该等差数列上 $\mathbb{Z}/n\mathbb{Z}$ 的元素至多有一个落在 $u_0 + T_2$ 中。

取 $i = 1$、$j = 2$，性质 (b) 就是说 $T_2$ 不含三项等差数列。证明是 Behrend 的 [Beh46]：球面上的点，写成大进制。

*证明。* *一个球面。* 设 $S, D \ge 2$ 为整数。$D^S$ 个向量 $v \in \{0,\ldots,D-1\}^S$ 满足 $|v|^2 < SD^2$，故某个球面 $|v|^2 = k$ 至少含有其中 $D^{S-2}/S$ 个。称此集合为 $\Sigma$。球面上的三点永不共线。更精确地说：若 $v_1, v_2, v_3 \in \Sigma$ 且 $j(v_2 - v_1) = i(v_3 - v_1)$，其中 $i, j \neq 0$，$i \neq j$，则 $v_2 = v_1$。事实上置 $b = v_2 - v_1$，$c = v_3 - v_1$。由 $|v_1+b|^2 = |v_1|^2$ 得 $2v_1\cdot b + |b|^2 = 0$，对 $c$ 同理。在第一个关系式中代入 $b = \frac{j}{i}c$ 并乘以 $j^2/i$：这给出 $2j\,v_1\cdot c + i|c|^2 = 0$。减去第二个关系式的 $j$ 倍：$(i-j)|c|^2 = 0$。故 $c = 0$，从而 $b = 0$。

*进制 $B = 4LD$。* 映射 $v \mapsto s(v) = \sum_m v_mB^m$，并令 $T$ 为 $\Sigma$ 的像。设 $j(s(v_2)-s(v_1)) = i(s(v_3)-s(v_1))$，其中 $i, j$ 如 (b)。数字 $c_m = j(v_{2,m}-v_{1,m}) - i(v_{3,m}-v_{1,m})$ 满足 $|c_m| \le 2L(D-1) < B$ 且 $\sum_m c_mB^m = 0$；故每个 $c_m = 0$（考察模 $B$ 的最低非零数字）。由关于球面的论断得 $v_2 = v_1$。这就是 $T$ 的 (b)。

*参数。* 置 $u = \sqrt{\log n\log L}$，$S = \lfloor u/\log L\rfloor$，$a = (\log n - \log L - 3)/S$，$D = \lfloor e^a/(4L)\rfloor$。对充分大的 $x$ 有 $S \ge 32$，$a \ge 7 + \log L$，从而 $D \ge e^a/(8L) \ge 2$，且 $a \le 2u$。则 $B^S \le e^{Sa} < n/(4L)$，故在 $T$ 上 $4Ls < n$，并且

$$|T| \ge \frac{D^{S-2}}{S} \ge \frac{n}{L}\exp\left(-32\sqrt{\log n\log L}\right). \tag{III.30}$$

因 $\log L \le \log\log x + O(1)$，对充分大的 $x$ 右端超过 $4x^{-\varepsilon}n$。从 $T$ 中删去 $0$ 得 $T_2$。这就证明了 (a) 与 (b)。

*性质 (c)。* 设 $h$ 的阶超过 $4L$，并设 $t+ah$、$t+bh$、$t+ch$ 落在 $u_0+T_2$ 中，其中 $a < b < c < a+L$：它们分别等于 $u_0+s_a$、$u_0+s_b$、$u_0+s_c$。这些 $s$ 互不相同，因为 $(b-a)h$、$(c-a)h$、$(c-b)h \neq 0$。消去 $h$ 得

$$X = (c-a)(s_b - s_a) - (b-a)(s_c - s_a) \equiv 0 \bmod n. \tag{III.31}$$

<!-- p.65 -->

但 $|X| < n$，因为对每个 $s$ 都有 $4Ls < n$。故 $X = 0$，与 (b) 矛盾。若 $h$ 的阶 $m$ 至多为 $4L$，而等差数列中有两点为 $u_0+s_1$、$u_0+s_2$，则 $n \mid m(s_1-s_2)$ 且 $|m(s_1-s_2)| < n$，故 $s_1 = s_2$。$\square$

### 集合 $T$：随机选取（The set $T$: a random choice）

令 $\delta_1 = x^{-\varepsilon/8}$。集合 $T \subset A$ 的选取使得 $|T|$ 约为 $\delta_1 n$，并且使得对多数素数 $p$ 与多数 $t \in T$，$T$ 在 $t$ 关于 $p$ 的 Frobenius 的轨道上的点是均匀分布的。确切的含义如下。

*好的轨道。* 设 $n' \ge 1$，$W \subset \{0,\ldots,n'-1\}$，按循环方式理解。固定整数 $L_2, K, r \ge 1$，并置 $u = \lceil 1/\delta_1\rceil$，$\ell = (6r+1)u$，$M_0 = \lceil(5+8\varepsilon)10^{6r+1}\log x\rceil$，$G' = (M_0+5)\ell$，$N_1 = \lceil\max(6e^{G'}\delta_1, (5+8\varepsilon)\log_2 x)\rceil + 1$。把 $\{0,\ldots,n'-1\}$ 切成 $\lfloor n'/\ell\rfloor$ 个长度 $\ell$ 的连续**瓦片**（tile）（短于 $\ell$ 的余项被忽略，瓦片按循环编号），再把每个瓦片切成 $6r+1$ 个长度 $u$ 的**单元**（cell），编号 $1,\ldots,6r+1$。若一个瓦片的奇数编号单元不含 $W$ 的点，且每个偶数编号单元恰含 $W$ 的一个点、位置为偶数，则称该瓦片是**被标记的**（marked）。称 $W$ 为**好的**（good），若

(G1) 每个长度为 $L_2$ 的循环窗口至多含 $W$ 的 $K$ 个点；

(G2) 任意 $M_0+1$ 个连续瓦片（按循环）中至少有一个被标记；

(G3) 每个长度为 $G'$ 的循环窗口至多含 $W$ 的 $N_1$ 个点。

**定理 III.3.2 (Theorem III.3.2)**（topsGroup、topsChoiceH）。设 $L_b > 0$，$K = \lceil 8(4+8\varepsilon)/\varepsilon\rceil$，$r = K+1$。存在 $C_b$ 与 $x_0$，使得对 $x \ge x_0$ 下述成立。设 $L_2 \le L_b$。设 $\mathcal{P}$ 为有限素数集，并对 $p \in \mathcal{P}$ 设 $h_p \in A$ 的阶 $n_p \ge x^{1/4}$。对每个 $p$ 与 $\langle h_p\rangle$ 的每个陪集，在其上固定一个基点 $b$；对 $t \in A$ 置 $W_p(t,T) = \{0 \le i < n_p : b + ih_p \in T\}$，其中 $b$ 是 $t$ 所在陪集的基点。则存在 $T \subset A$，使得

$$\tfrac{1}{2}\delta_1 n \le |T| \le 2\delta_1 n \qquad \text{且} \qquad \sum_{p\in\mathcal{P}}\frac{\log p}{p}\#\{t \in T : W_p(t,T) \text{ 不是好的}\} \le 4C_b x^{-2}\delta_1 n\sum_{p\in\mathcal{P}}\frac{\log p}{p}. \tag{III.32}$$

在应用中，$\mathcal{P}$ 由低于 $\exp(x^{\varepsilon/3})$、且其 Frobenius 在 $A$ 中的阶至少为 $x^{1/4}$ 的惰性素数组成，而 $L_2$ 被一个只依赖于 $\varepsilon$ 的常数所界（来源对素数 $p > x^{\varepsilon/(5C_o)}$ 给出 $2(620C_o/\varepsilon + 1)$，其中常数 $C_o \ge 2$ 在来源中有定义）。$L_2$ 有界这一点用到 §III.1 的评注 (3)：每个惰性素数都超过 $Y^{\varepsilon/5}$。

*证明。* 随机选取 $T$：$A$ 的每个元素以概率 $\delta_1$ 独立地属于 $T$。（对非主 Dirichlet 特征标，来源在不同的陪集上使用两个不同的概率 $\delta_1$ 与 $\frac{3}{4}\delta_1$。对 $\zeta$ 只有一个陪集。）

*大小。* $|T|$ 的均值为 $\delta_1 n$，方差至多为 $\delta_1 n$。

*一个轨道。* 固定 $p$ 与 $t$，记 $n' = n_p$，并对 $t \in T$ 取条件。轨道的其余点仍相互独立。我们估计 $W = W_p(t,T)$ 不是好的这一事件的概率。

(G1) 失效只可能是某个长度为 $L_2$ 的窗口含 $K$ 个除 $t$ 之外的点。对一个窗口，这一概率至多为 $\binom{L_2}{K}\delta_1^K \le L_2^K x^{-K\varepsilon/8} \le L_2^K x^{-(4+8\varepsilon)}$。共有 $n'$ 个窗口。

(G2)。一个不含 $t$ 的给定瓦片被标记的概率至少为

$$\left((1-\delta_1)^u\right)^{3r+1}\left(\lfloor\tfrac{u}{2}\rfloor\delta_1(1-\delta_1)^{u-1}\right)^{3r} \ge 10^{-(6r+1)}, \tag{III.33}$$
