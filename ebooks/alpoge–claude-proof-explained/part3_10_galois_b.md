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

### 6. 此处假定，取自源码（Assumed here, from the source）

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

## 计算（Computations）

本文中的数值陈述用以下脚本（Python，带 `mpmath` 与 `sympy`）计算；每个脚本打印所引用的数字。

| 脚本 | 内容 |
|---|---|
| `e1_running_example.py` | $G$、$G_v$、$G_{v'}$、$d$，表 $q = 3$、$d = 23$、$P$ 与 $M$（第 I 部分 §I.1、I.5、I.6；第 II 部分 §4.1–4.3、§5.2–5.3、§6.7） |
| `e1b_check_cells.py` | 八个格常数，用第二种方法（第 II 部分 §5.2） |
| `e2_lemniscate.py`、`e2b_size.py` | 数 $A_n$；整除性与尺度（第 I 部分 §I.3；第 II 部分 §6.3） |
| `e4_sigma.py` | Weierstrass $\sigma$ 函数：不带整除性的 Gaussian 尺度（第 II 部分 §6.5） |
| `e5_kronecker.py` | lemniscatic 格的二变量函数 $\sigma(z+w)/(\sigma(z)\sigma(w))$：在惰性素数处的整除性及其某些混合导数的尺度（一个实验；其数字未在正文中引用） |
| `e6_hecke_theta.py` | $T_n$、周期、有理数 $r_k$（第 I 部分 §I.4.1） |

## 参考文献（References）

[Alp26] L. Alpöge, *Remark on a proof of the Riemann hypothesis*, with a formal proof in Lean 4, 20 November 2026. https://alpo.ge/remark.pdf.

<!-- p.162 -->

[Apo76] T. M. Apostol, *Introduction to Analytic Number Theory*, Springer, 1976.

[Bar61] V. Bargmann, On a Hilbert space of analytic functions and an associated integral transform, *Comm. Pure Appl. Math.* 14 (1961), 187–214.

[BC04] J. Bellaïche and G. Chenevier, Formes non tempérées pour $U(3)$ et conjectures de Bloch-Kato, *Ann. Sci. École Norm. Sup.* 37 (2004), 611–662.

[Beh46] F. A. Behrend, On sets of integers which contain no three terms in arithmetical progression, *Proc. Nat. Acad. Sci. U.S.A.* 32 (1946), 331–332.

[Bom65] E. Bombieri, On the large sieve, *Mathematika* 12 (1965), 201–225.

[Bom74] E. Bombieri, Counting points on curves over finite fields (d'après S. A. Stepanov), Séminaire Bourbaki, exp. 430 (1973), Lecture Notes in Math. 383, Springer, 1974.

[Bom87] E. Bombieri, *Le grand crible dans la théorie analytique des nombres*, 2nd ed., Astérisque 18, Soc. Math. France, 1987.

[Bos96] J.-B. Bost, Périodes et isogénies des variétés abéliennes sur les corps de nombres (d'après D. Masser et G. Wüstholz), Séminaire Bourbaki, exp. 795, *Astérisque* 237 (1996), 115–161.

[BS23] B. Bhatt and P. Scholze, Prismatic $F$-crystals and crystalline Galois representations, *Camb. J. Math.* 11 (2023), 507–562.

[Car12] A. Caraiani, Local-global compatibility and the action of monodromy on nearby cycles, *Duke Math. J.* 161 (2012), 2311–2413.

[Car14] A. Caraiani, Monodromy and local-global compatibility for $l = p$, *Algebra Number Theory* 8 (2014), 1597–1646.

[CH13] G. Chenevier and M. Harris, Construction of automorphic Galois representations, II, *Camb. J. Math.* 1 (2013), 53–73.

[Che52] P. L. Tchebichef, Mémoire sur les nombres premiers, *J. Math. Pures Appl.* 17 (1852), 366–390.

[CS67] S. Chowla and A. Selberg, On Epstein's zeta-function, *J. reine angew. Math.* 227 (1967), 86–110.

[Dav00] H. Davenport, *Multiplicative Number Theory*, 3rd ed., revised by H. L. Montgomery, Springer, 2000.

[Dam70] R. M. Damerell, $L$-functions of elliptic curves with complex multiplication. I, *Acta Arith.* 17 (1970), 287–301.

[Deu41] M. Deuring, Die Typen der Multiplikatorenringe elliptischer Funktionenkörper, *Abh. Math. Sem. Hansischen Univ.* 14 (1941), 197–272.

[DH66] H. Davenport and H. Halberstam, The values of a trigonometrical polynomial at well spaced points, *Mathematika* 13 (1966), 91–96.

[Erd32] P. Erdős, Beweis eines Satzes von Tschebyschef, *Acta Litt. Sci. Szeged* 5 (1932), 194–198.

[FW79] B. Ferrero and L. C. Washington, The Iwasawa invariant $\mu_p$ vanishes for abelian number fields, *Ann. of Math.* 109 (1979), 377–395.

[Gal70] P. X. Gallagher, A large sieve density estimate near $\sigma = 1$, *Invent. Math.* 11 (1970), 329–339.

[GGP12] W. T. Gan, B. H. Gross and D. Prasad, Symplectic local root numbers, central critical $L$-values, and restriction problems in the representation theory of classical groups, *Astérisque* 346 (2012), 1–109.

<!-- p.163 -->

[GHY01] W. T. Gan, J. P. Hanke and J.-K. Yu, On an exact mass formula of Shimura, *Duke Math. J.* 107 (2001), 103–133.

[Gra84] D. R. Grayson, Reduction theory using semistability, *Comment. Math. Helv.* 59 (1984), 600–634.

[HB95] D. R. Heath-Brown, A mean value estimate for real character sums, *Acta Arith.* 72 (1995), 235–275.

[Hon70] T. Honda, On the theory of commutative formal groups, *J. Math. Soc. Japan* 22 (1970), 213–246.

[How79] R. Howe, $\theta$-series and invariant theory, in *Automorphic Forms, Representations and $L$-functions*, Proc. Sympos. Pure Math. 33, part 1, Amer. Math. Soc., 1979, 275–285.

[Hur99] A. Hurwitz, Über die Entwicklungskoeffizienten der lemniskatischen Funktionen, *Math. Ann.* 51 (1899), 196–226.

[Jac86] H. Jacquet, Sur un résultat de Waldspurger, *Ann. Sci. École Norm. Sup.* 19 (1986), 185–229.

[Kat04] K. Kato, $p$-adic Hodge theory and values of zeta functions of modular forms, *Astérisque* 295 (2004), 117–290.

[Kud84] S. S. Kudla, Seesaw dual reductive pairs, in *Automorphic Forms of Several Variables* (Katata, 1983), Progr. Math. 46, Birkhäuser, 1984.

[Kur92] M. Kurihara, Some remarks on conjectures about cyclotomic fields and $K$-groups of $\mathbb{Z}$, *Compositio Math.* 81 (1992), 223–236.

[Lan05] E. Landau, Über einen Satz von Tschebyschef, *Math. Ann.* 61 (1905), 527–550.

[Leg08] A.-M. Legendre, *Essai sur la théorie des nombres*, 2nd ed., Paris, 1808.

[LT65] J. Lubin and J. Tate, Formal complex multiplication in local fields, *Ann. of Math.* 81 (1965), 380–387.

[Mon71] H. L. Montgomery, *Topics in Multiplicative Number Theory*, Lecture Notes in Math. 227, Springer, 1971.

[MV07] H. L. Montgomery and R. C. Vaughan, *Multiplicative Number Theory I. Classical Theory*, Cambridge Univ. Press, 2007.

[MW84] B. Mazur and A. Wiles, Class fields of abelian extensions of $\mathbb{Q}$, *Invent. Math.* 76 (1984), 179–330.

[Neu99] J. Neukirch, *Algebraic Number Theory*, Grundlehren Math. Wiss. 322, Springer, 1999.

[NSW00] J. Neukirch, A. Schmidt and K. Wingberg, *Cohomology of Number Fields*, 1st ed., Grundlehren Math. Wiss. 323, Springer, 2000.

[Pag35] A. Page, On the number of primes in an arithmetic progression, *Proc. London Math. Soc.* 39 (1935), 116–141.

[Pal87] S. Rallis, *$L$-functions and the Oscillator Representation*, Lecture Notes in Math. 1245, Springer, 1987.

[Rub00] K. Rubin, *Euler Systems*, Ann. of Math. Studies 147, Princeton Univ. Press, 2000.

[Sie35] C. L. Siegel, Über die analytische Theorie der quadratischen Formen, *Ann. of Math.* 36 (1935), 527–606.

[Sou03] C. Soulé, A bound for the torsion in the $K$-theory of algebraic integers, *Doc. Math.* Extra Vol. Kato (2003), 761–788.

<!-- p.164 -->

[Sou79] C. Soulé, $K$-théorie des anneaux d'entiers de corps de nombres et cohomologie étale, *Invent. Math.* 55 (1979), 251–295.

[Ste69] S. A. Stepanov, On the number of points of a hyperelliptic curve over a finite prime field, *Izv. Akad. Nauk SSSR Ser. Mat.* 33 (1969), 1171–1181.

[Stu76] U. Stuhler, Eine Bemerkung zur Reduktionstheorie quadratischer Formen, *Arch. Math.* 27 (1976), 604–610.

[Tit86] E. C. Titchmarsh, *The Theory of the Riemann Zeta-function*, 2nd ed., revised by D. R. Heath-Brown, Oxford University Press, 1986.

[TZ21] J. Thorner and A. Zaman, Refinements to the prime number theorem for arithmetic progressions, *Math. Z.* 306 (2024), article 54; arXiv:2108.10878.

[Was82] L. C. Washington, *Introduction to Cyclotomic Fields*, Graduate Texts in Math. 83, Springer, 1982.

[Wei52] A. Weil, Sur les "formules explicites" de la théorie des nombres premiers, *Comm. Sém. Math. Univ. Lund*, tome supplémentaire (1952), 252–265.

[Wei64] A. Weil, Sur certains groupes d'opérateurs unitaires, *Acta Math.* 111 (1964), 143–211.

[Wei76] A. Weil, *Elliptic Functions according to Eisenstein and Kronecker*, Springer, 1976.

[Wey25] H. Weyl, Theorie der Darstellung kontinuierlicher halb-einfacher Gruppen durch lineare Transformationen. I, *Math. Z.* 23 (1925), 271–309.
