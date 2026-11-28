# III.3 列的集合 $T_2$ 与 $T$（The sets of columns $T_2$ and $T$）



<!-- p.64 -->

§I.5 的表有 $n$ 列，由 §I.5 的群 $H$ 作指标。它循环、阶为 $n$；固定一个与 $A = \mathbb{Z}/n\mathbb{Z}$ 的同构并按加法书写，于是第二部分的平移 $uT_2$ 变成 $u_0 + T_2$。该构造挑出两个列的集合。二者都只需通过此处证明的组合性质来使用；(M) 如何使用它们属于尚未写出的部分。全文中 $x$ 充分大，$0 < \varepsilon < \frac{1}{52}$，且 $x^{2+8\varepsilon} \le n \le 2x^{2+8\varepsilon}$。

## 集合 $T_2$：Behrend 的一个构造（The set $T_2$: a construction of Behrend）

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

## 集合 $T$：随机选取（The set $T$: a random choice）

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




<!-- p.66 -->

因为 $u\delta_1$ 介于 $1$ 与 $1.01$ 之间。在 $M_0+1$ 个连续的瓦片中，至多有一个包含 $t$；其余的 $M_0$ 个互不相交，因而相互独立。其中没有任何一个被标记的概率至多为 $(1-10^{-(6r+1)})^{M_0} \le x^{-(5+8\varepsilon)}$。起始瓦片至多有 $n'$ 个。（这里以及在 (G1)、(G3) 中，需要 $L_2 \le n'$ 且 $G' = (M_0+5)\ell \le n'$，使得窗口与瓦片串不会绕回；当 $x$ 足够大时这成立，因为 $n' \ge x^{\varepsilon/4}$、$L_2 \le L_b$ 且 $\ell \le 2(6r+1)x^{\varepsilon/8}$。）

(G3) 仅当某个长度为 $G'$ 的窗口含有除 $t$ 之外的 $N_1$ 个点时才失效；此时它含有 $j = N_1 - 1$ 个这样的点。由于 $j \ge 6eG'\delta_1$，后一情形的概率至多为 $\binom{G'}{j}\delta_1^j \le (eG'\delta_1/j)^j \le 6^{-j}$，而它至多为 $x^{-(5+8\varepsilon)}$。窗口共有 $n'$ 个。

由于 $n' \le n \le 2x^{2+8\varepsilon}$，这三个界相加至多为 $C_b x^{-2}$。于是，对每个 $p$，使得 $W_p(t,T)$ 不好的 $t \in T$ 的期望个数至多为 $C_b x^{-2}\delta_1 n$。

*选取 (Choice)。* 我们可以假设 $\mathcal{P}$ 非空。令 $V = (|T|-\delta_1 n)^2/(2\delta_1 n)$，并令 $\mathcal{B}$ 为定理中不等式的左端除以其期望上界 $C_b x^{-2}\delta_1 n \sum_p \frac{\log p}{p}$ 的四倍。则 $\mathbb{E}(V) \le \frac12$ 且 $\mathbb{E}(\mathcal{B}) \le \frac14$。因此存在某个 $T$ 满足 $V+\mathcal{B} \le 1$。对它而言 $\mathcal{B} \le 1$，这就是第二个断言；同时 $||T|-\delta_1 n| \le \sqrt{2\delta_1 n} \le \frac12\delta_1 n$，这就给出了第一个断言。 $\square$
