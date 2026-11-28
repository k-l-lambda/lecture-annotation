<!-- p.40 -->

### 6.3 一个真正的局部例子与一个初等的子式计算（A genuine local example and an elementary minor calculation）

设 $s(z)$ 是 $t\mapsto \int_0^t(1-u^4)^{-1/2}\,du$ 在 $0$ 附近的逆函数，并令 $A_j=s^{(j)}(0)$。双纽线曲线 $y^2=1-x^4$ 具有对称 $(x,y)\mapsto(ix,y)$，它固定原点 $(0,1)$。这给出 $\mathbb{Z}[i]$ 的复乘。对逆函数求导给出

$$s(0)=0,\qquad s'(0)=1,\qquad (s')^2=1-s^4,\qquad s''=-2s^3. \tag{II.32}$$

乘积法则给出一个整数递推，其中 $A_0=0$，$A_1=1$，

$$A_{j+2}=-2\sum_{a+b+c=j}\frac{j!}{a!\,b!\,c!}A_aA_bA_c. \tag{II.33}$$

当 $j=3$ 时，只有 $(1,1,1)$ 有贡献，给出 $A_5=-12$。当 $j=7$ 时，$(5,1,1)$ 有三个排列，给出 $A_9=-2\cdot 3\cdot 42\cdot(-12)=3024$。级数解的唯一性给出 $s(iz)=is(z)$，所以只有指标 $j\equiv 1\bmod 4$ 能有贡献。精确计算给出

$$A_{17}=21224560896=2^8\,3^6\,7^2\cdot 11\cdot 211. \tag{II.34}$$

素数 $3,7,11$ 在 $\mathbb{Z}[i]$ 中仍为素数。它们的指数分别为 $6,2,1$；第 2 节的模型预测相应的首项为 $17\cdot 3/8$、$17\cdot 7/48$、$17\cdot 11/120$。在分裂素数 $5,13$ 处，这里的指数为零。当 $j=201$ 时，在 $3,7$ 处算得的赋值分别为 $75,29$。这些赋值是计算出来的，并未一般地证明；第 2 节只对其模型级数证明该界。

这个例子与 (4.1) 之间存在数量上的差距。当 $j=101$ 时，来自不超过 $j$ 的惰性素数对 $\log|A_j|$ 的贡献至多为 $167.67$，而总和为 $306.77$。当 $j=121$ 时，它是 $388.67$ 中的 $203.58$。密度计算解释了这一尺度：$\sum_{p\le j,\ p\equiv 3\bmod 4}(\log p)/p\sim\frac12\log j$，所以这些素数处的模型指数 $j/p$ 给出约 $\frac12j\log j$。主不等式 (M) 要求连正比于 $j$ 的那一项也吻合。因此这些数 $A_j$ 不能用于 (M)：它们在首项上大了 $2$ 倍（§I.3 的缺陷 (D3)）。

**来自源码的一个局部计算（A local calculation from the source）。** 设 $A$ 是一个交换环，带有满足 $\pi_0^2=p$ 的元素 $\pi_0$，其中 $p$ 为素数。对整数 $e\ge 0$ 令 $P=p^e$。设 $M,N'$ 为方阵，满足 $N'^e_{ke}\equiv M^{f_e}_{ke}\bmod p$。假设行向量 $u,u'$ 除第零个坐标外都可被 $\pi_0$ 整除。记 $X=uM$，$Y=u'N'$。[15] 中所用的子式满足

$$\pi_0\mid Y_cX_0^P-Y_0X_c^P. \tag{II.35}$$

确实，模 $\pi_0$ 有 $X_c=u_0M_{0c}$ 与 $Y_c=u'_0M_{0c}^P$。代入后两个乘积相等。对 $p=3$，$\pi_0=\sqrt3$，取 $P=3$，$M=N'=\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)$，$u=(1,\pi_0)$，$u'=(1,0)$。$c=1$ 的子式为 $1-(1+\pi_0)^3=-3\pi_0-3\pi_0^2-\pi_0^3$，它显然可被 $\pi_0$ 整除。对完整提升的估计需要许多这样的同余式以及它们在求导下的行为。

<!-- p.41 -->

### 6.4 权如何削减局部指数（How the weight cuts down the local exponent）

这里是一个计算，它解释了 (4.1) 中正的那一部分。多项式 $Q$ 的一个方向 Hasse 导数（Hasse derivative）是 $Q(X+\sum_j b_jZ_j)$ 中 $Z^\beta$ 的系数，其中 $b_j$ 是向量，$Z_j$ 是未定元，而 $\beta$ 是一列非负指数。它没有阶乘分母。对乘积 $\prod_cQ_c$，该系数是各分解 $\beta=\sum_c\beta_c$ 上乘积之和。若对某个给定的方向集合 $S$，只要 $\sum_{j\in S}(\beta_c)_j>m_c$，$Q_c$ 的该系数就为零，则只要 $\sum_{j\in S}\beta_j>\sum_cm_c$，整个乘积的系数就为零：每一项都超出某个因子的许可额度。这就是 [21] 中的乘积消没引理（product-vanishing lemma）。

对行列式而言，许可额度有一个简单的来源。在 $\det(X+sb,Y+tb)$ 中，$X,Y,b$ 是长度为二的列，$st$ 的系数为 $\det(b,b)=0$，并且没有 $s^2$ 或 $t^2$ 的项。每个子式至多承受一次这样的命中。$C$ 个子式的乘积至多承受 $C$ 次。当若干个方向被限制在指定的列中时，可用列的数目又给出另一个上界。这些都是对非消没项的约束，且在任何素数估计作出之前就已成立。

对惰性素数 $p$，记 $\gamma_p=p/(p^2-1)=\sum_{h\ge 1,\ h\ \text{odd}}p^{-h}$。假设阶为 $a$ 的导数的局部展开给出赋值下界 $\gamma_pa-\sum_hi_h-D_0$，其中 $D_0$ 是一项损失，并且非消没项满足

$$0\le i_h\le \min(a/p^h,\,w_h)\qquad (h\ \text{odd}). \tag{II.36}$$

那么对这些项计费之后的增益至少为

$$\sum_{h\ \text{odd}}\left(a/p^h-\min(a/p^h,w_h)\right)-D_0=\sum_{h\ \text{odd}}(a/p^h-w_h)_+-D_0. \tag{6.1}$$

第一个界 $p^hi_h\le a$ 是一个次数界。第二个界由平移后的权数据中的列容量与子式容量提供。例如 $p=3$，$a=81$，$w_h=2$ 在 $h=1$ 处给出 $25$，在 $h=3$ 处给出 $1$，此后为零。把这些界一并得到，就是（这一节的）算术内容。在源码中，多项式代换里的阶乘赋值给出初始下界，其余各项必须付出代价，此外还必须减去一个局部格指标。[19, 21]

**阶乘计数，附证明（The factorial count, with proof）。** 上一段中的初始下界来自阶乘的赋值。以下是源码的完整陈述，附一个初等证明。设 $p$ 为素数，令 $\rho_p=1/(p^2-1)$，于是 $\gamma_p+\rho_p=1/(p-1)$。对整数 $n\ge 0$，令 $\lambda(n)$ 为 $n$ 在 $p$ 进制下的位数，且 $\lambda(0)=0$。设 $S$ 为有限集，$S_0\subset S$。假设给定如下非负整数：

(i) 对 $s\in S$，给定 $\alpha_s$ 与 $\ell_s$，且在 $S_0$ 之外 $\alpha_s=0$；

(ii) 列表 $e_{s,1},\dots,e_{s,r_1}$，其和为 $\alpha_s$；

(iii) 列表 $a_{s,1},\dots,a_{s,r_0r_1}$，其和至多为 $\ell_s$；

(iv) 对某个有限非负整数集中的 $h$，给定 $i_{s,h}$，在 $S_0$ 之外为零，且 $p^{2h+1}i_{s,h}\le\alpha_s$；

(v) 记 $A=\sum_s\alpha_s$，$\Lambda=\sum_s\ell_s$，有 $\sum_s\sum_ja_{s,j}+\sum_{s,h}i_{s,h}=\Lambda$。

令 $V$ 为所有 $e_{s,j},a_{s,j},i_{s,h}$ 上 $v_p(n!)$ 之和。那么对每个满足 $p\,i_2\le\Lambda$ 的整数 $i_2$，有

$$V\ \ge\ \gamma_pA+\rho_p(A+\Lambda)+i_2-\Delta,\qquad \Delta=\sum_{s\in S}\left(r_1\lambda(\alpha_s)+r_0r_1\lambda(\ell_s)\right)+\sum_{s\in S_0}\lambda(\alpha_s)^2. \tag{6.1a}$$

*证明.* Legendre 公式为 $v_p(n!)=(n-\sigma_p(n))/(p-1)$，其中 $\sigma_p(n)$ 是 $n$ 在 $p$ 进制下各位数字之和。每位数字至多为 $p-1$，故 $v_p(n!)\ge n/(p-1)-\lambda(n)$。由关于求和的两个假设，这三族整数加起来等于 $A+\Lambda$。因此 $V\ge(A+\Lambda)/(p-1)-\sum\lambda(n)$。

<!-- p.42 -->

现在来数位数。每个 $e_{s,j}$ 至多为 $\alpha_s$，而它们有 $r_1$ 个：至多 $r_1\lambda(\alpha_s)$。每个 $a_{s,j}$ 至多为 $\ell_s$，而它们有 $r_0r_1$ 个：至多 $r_0r_1\lambda(\ell_s)$。若 $i_{s,h}\ge 1$，则 $p^{2h+1}\le\alpha_s$，故 $h<\lambda(\alpha_s)$，于是至多有 $\lambda(\alpha_s)$ 个 $h$ 值出现；每个这样的 $i_{s,h}$ 至多为 $\alpha_s$。这些至多贡献 $\lambda(\alpha_s)^2$，且只对 $s\in S_0$ 贡献。于是 $\sum\lambda(n)\le\Delta$。最后 $(A+\Lambda)/(p-1)=\gamma_pA+\gamma_p\Lambda+\rho_p(A+\Lambda)$，且 $\gamma_p\Lambda\ge\Lambda/p\ge i_2$。$\square$

在 (6.1a) 中，项 $\gamma_pA$ 就是第 2 节的模型增益 $A(1/p+1/p^3+\cdots)$。项 $\rho_p(A+\Lambda)$ 恰好支付逆级数中在那里遇到的每单位次数对应的分母 $1/(p^2-1)$，而 $i_2$ 支付再一次除法。损失 $\Delta$ 很小：对每个指标 $s$，它至多为 $(r_1+r_0r_1+\lambda)\lambda$，其中 $\lambda$ 是位数 $\lambda(\alpha_s),\lambda(\ell_s)$ 中较大的那个。例如取 $p=3$，一个指标 $s$，$r_0=r_1=1$，$\alpha=81$，$\ell=0$ 且没有 $i_{s,h}$：则 $V=v_3(81!)=40$，而 $\gamma_3A+\rho_3A=81/2=40.5$，$\Delta=\lambda(81)+\lambda(81)^2=30$。不等式 $40\ge 40.5-30$ 成立且还有余量；主要项相差不超过一。这个引理给出各阶乘的赋值。它并不指明哪些阶乘出现在 theta 系数中，那是所引用的局部定理的一部分。[21]

**系数 $2\log p$（The coefficient $2\log p$）。** 对系数域 $L_0$ 以及 $p$ 上方的一个素理想 $\mathfrak p$，记 $e_{\mathfrak p},f_{\mathfrak p}$ 为分歧指数与剩余次数。归一化的局部权为 $\lambda_{\mathfrak p}=\log\operatorname{Norm}(\mathfrak p)/[L_0:\mathbb{Q}]$。源码以 $2\lambda_{\mathfrak p}e_{\mathfrak p}y$ 为单位度量一个局部增益 $y$。由于 $\operatorname{Norm}(\mathfrak p)=p^{f_{\mathfrak p}}$ 且 $\sum_{\mathfrak p\mid p}e_{\mathfrak p}f_{\mathfrak p}=[L_0:\mathbb{Q}]$，在 $p$ 上方每一处的一个单位加起来为 $2\log p$。例如在 $\mathbb{Q}(i)$ 中 $3$ 上方，$e=1$，$f=2$，且 $\lambda=(\log 9)/2=\log 3$。因子 $2$ 是 §I.4.2(ii) 的平方范数归一化。在分歧素数 $d$ 处，分裂条件只有一半的权，给出 $\log d$。这些就是第 4.1 节的系数 $c(r)$；第 5.2 节核验了特征展开能重现它们。[3, 22]

具体的子式、Hasse 乘积法则以及 (6.1) 是局部论证的三个初等成分。把它们应用到所有归一化的 theta 核上、选取可用的位置、并在求和之后估计损失，需要源码的局部整除性定理。在该定理的陈述中，左边是那些奇素数幂表达式之和减去轨道损失与取整损失。右边是 $m$ 个映射上的实际局部增益之和减去局部格修正。[19] 惰性素数处的整除性写在第三部分 §III.5 中，条件是 theta 核在高度为二的对数的坐标下具有整性（假设 (B)），该条件取自 Lean 开发；在该假设下 §III.5 证明了（对长度为二的 Frobenius 轨道；对更长的轨道它还用到一条引自 Lean 的对偶陈述）把（若干）子式的乘积作用于这样一个函数的赋值下界，用的是 (6.1) 的正部，并且它在无假设的情况下证明了第 2 节关于多变量对数之逆的估计；它不证明向格的过渡，第 6.3 节的同余式在那里也没有用到。向格的过渡在第三部分 §III.6 中处理：关于格的引理与素数和的拆分在那里得到证明，关于粘合格的定理则以源码的两条陈述为条件，而损失之和的界是引用的。

<!-- p.43 -->

### 6.5 被求导的是哪个 theta 函数？（Which theta function is differentiated?）

在第 $j$ 步，令 $N_j=k+j(\tau_0+1)$ 为定酉群的秩，其中 $\tau_0$ 为奇秩参数。全纯 theta 函数的坐标，对相邻两个阶段的一对格类 $L,L'$ 以及系数域的一个复嵌入而言，是每个权位置处一个长方矩阵的元素：

$$z=(z_{\tau,\alpha,\beta}),\qquad 1\le\alpha\le N_j,\quad 1\le\beta\le N_{j+1}. \tag{II.37}$$

把它在零点的 Taylor 级数写成 $\Theta_{L,L'}(z)=\sum_\nu c_\nu z^\nu$，使用多重指标 $\nu=(\nu_g)$，其中 $g=(\tau,\alpha,\beta)$，且 $\nu!=\prod_g\nu_g!$。对相邻形式空间中的向量，存在一个由它们的权与配对决定的多项式 $P(z)=\sum_\nu P_\nu z^\nu$。在 [23] 的表述中（存档中的一个陈述；见第三部分的开头），矩阵元素中的局部表达式为

$$P(\partial)\Theta_{L,L'}(0)=\sum_\nu P_\nu\,\nu!\,c_\nu. \tag{6.2}$$

这解释了为什么多项式子式与阶乘会一起出现。在每个位置，$P$ 中单项式的总次数是预先指定的。全局矩阵系数把上述表达式在先前各类上按稳定化子的倒数权求和。源码还在有限位置以代数坐标描述 theta 函数，使得同一个归一化配对具有局部整除性。那一有理结构的等同是构造的一个定理。最终定理所用的元素具有 (6.2) 的形式，这一点是引用的。[23]

在复侧，该多项式具有平方高斯范数

$$\|P\|_{\mathrm F}^2=\sum_\nu|P_\nu|^2\nu!. \tag{II.38}$$

下面是其最简单情形的证明。在复平面上给面积以密度 $\pi^{-1}e^{-|z|^2}$。对角度积分使不同幂次互相正交，而 $z^a$ 的平方范数为

$$2\int_0^\infty r^{2a+1}e^{-r^2}\,dr=\int_0^\infty t^ae^{-t}\,dt=a!. \tag{II.39}$$

最后一个积分由 $a$ 次分部积分得到。对若干个独立变量，这些积分相乘。对正的宽度 $\Omega$，密度 $(\pi\Omega)^{-1}\exp(-|z|^2/\Omega)$ 给出单项式的平方范数 $a!\Omega^a$。在对偶系数估计中，尺度以逆幂次出现。带权的 Cauchy–Schwarz 给出存档 [23] 中陈述的不等式

$$|P(\partial)\Theta(0)|^2\le\|P\|_{\mathrm F}^2\sum_{\nu\in\operatorname{supp}P}\nu!|c_\nu|^2, \tag{II.40}$$

其中 $\operatorname{supp}P$ 由 $P$ 的系数非零的单项式组成。对两个列表 $P_\nu\sqrt{\nu!}$ 与 $c_\nu\sqrt{\nu!}$ 应用 Cauchy–Schwarz。

这些解析估计用 theta 函数在基本域上的高斯加权范数来界定系数因子。多项式因子由诸权的钩因子之积乘以两个输入向量的平方范数来界定。在长度为 $a$ 的一行中，钩因子恰为 $a!$。完整的算子界还包含周期、水平、重数以及 theta 质量。[23, 24] 这两个因子的估计在第三部分 §III.4 中得到证明，除该节开头列出的四处有条件段落之外。

**与第 6.3 节的比较（Comparison with section 6.3）。** 在格比较中，阿基米德映射高度是对无穷位置 $v$ 的平均 $\log\|T_v\|_{\mathrm{op}}^2$，其中算子范数使用两个选定的 Hermite

<!-- p.44 -->

度量。于是当在所有 $p$ 上方的位置度量时，被 $p^e$ 整除贡献 $2e\log p$，而一个次数为 $a$ 的单项式在平方高斯范数中贡献 $\log(a!)=a\log a-a+O(\log(a+1))$。与第 6.3 节的差别在 $A_a=a![z^a]s(z)$ 中可见，其中 $[z^a]$ 表示 $z^a$ 的系数。$s$ 的最近极点在有限正距离 $R$ 处；半径公式给出 $\limsup_a|[z^a]s|^{1/a}=1/R$。因此沿一个子列有 $\log|A_a|^2=2\log(a!)+O(a)$，而平方高斯范数只贡献一个阶乘。[24, 25]

<!-- p.45 -->

**一个自然的问题（A natural question）。** 为什么不直接对一个经典整 theta 函数求导呢？它本身就已具有高斯尺度。对双纽线格，$y^2=4x^3-4x$ 的 Weierstrass 函数 $\sigma$ 具有整数导数 $\sigma^{(n)}(0)$；除非 $n\equiv 1\bmod 4$，它们为零，而非零的那些满足 $\log|\sigma^{(n)}(0)|\le\frac12n\log n+O(n)$，这是由 $\sigma$ 的高斯增长与 Cauchy 公式得到的。对 $n\le 241$ 的精确计算表明，它们在惰性素数处的整除性远达不到模型：$3$ 的指数在 $n=101$ 时为 $13$，在 $n=241$ 时为 $28$，而模型给出 $3n/8=37.9$ 与 $90.4$。所以高斯尺度本身并不能带来整除性。源码的局部定理为它的 theta 核同时建立这两个性质，所用坐标正是为此选定的，这里对此只是引用。该计算见列在 Computations 下的文件 e4_sigma.py。[21, 23]

### 6.6 一个导数的大小、它的周期与形式的数目（Size of a derivative, its period, and the count of forms）

导数大小的模型如下。设 $f$ 为整函数，对所有 $z$ 满足 $|f(z)|\le Se^{|z|^2/2}$，其中 $S>0$。Cauchy 公式在圆 $|z|=\sqrt a$ 上给出 $|f^{(a)}(0)|\le Sa!(e/a)^{a/2}$，对 $a\ge 1$。由 Stirling 公式，若 $f^{(a)}(0)\ne 0$，则 $\log|f^{(a)}(0)|^2\le a\log a-a+2\log S+O(\log(a+1))$：平方带来一个阶乘。以周期对变量作重标度加上 $-a\log\Omega_E$，其中 $\Omega_E$ 如下定义。这就是第三部分开头 §III.4 的模型。它确定了 (6.5) 中的阶乘项与尺度项。对实际复合映射的范数的界还需要额外的估计。

下面是比较中出现的精确周期归一化。它是域 $E$ 的归一化，也就是源码所用的那一个。令 $\mathrm{rd}_E=|\operatorname{disc}E|^{1/[E:\mathbb{Q}]}$ 为 $E$ 的根判别式，并置 $v=\mathrm{rd}_E/2$。归一化周期 $\Omega_E$ 是满足下式的正数：

$$\log\Omega_E=\gamma+\log\pi-\log v-c_{\chi_d}=\gamma+\log(2\pi/\mathrm{rd}_E)-c_{\chi_d}. \tag{6.3}$$

这就是所用形式的 Chowla–Selberg 恒等式。周期 $\Omega_E$ 度量的是平方大小。在 [16] 中周期并非由某条具体的曲线构造：那里的陈述是，存在一条曲线与一个归一化使 (6.3) 成立。这里重要的是使用哪一个周期归一化。对微分作重标度会改变线性项。[16]

**注记（Remark）。** 就椭圆曲线本身而言，带有 $\mathbb{Q}(\sqrt{-d})$ 的复乘，同一恒等式成立，其中 $v=\sqrt d/2$，即二次格参数 $(1+i\sqrt d)/2$ 的虚部，并用曲线的周期 $\Omega$：$\log\Omega=\gamma+\log(2\pi/\sqrt d)-c_{\chi_d}=\gamma+\log\pi-\log v-c_{\chi_d}$。在这个形式下，该恒等式就是 Kronecker 极限公式，而 $\Omega$ 是 $\mathbb{Q}(\sqrt{-d})$ 的理想类上的几何平均。对 $\mathbb{Q}(i)$，把 $d$ 换成 $4$，对同一表达式取指数给出 $\Omega=2\pi(\varpi/\pi)^2$，其中 $\varpi$ 为双纽线常数。对 $d=23$，该公式给出 $\log\Omega=\gamma+\log(2\pi/\sqrt{23})+0.422120948038\dots$。两个归一化相差 $\log\Omega-\log\Omega_E=\log(\mathrm{rd}_E/\sqrt d)$，而周期的对数与 $\log v$ 之和在两者中相同：$\log\Omega_E+\log(\mathrm{rd}_E/2)=\log\Omega+\log(\sqrt d/2)$。只有这个和进入 (6.6)。所以 (6.6) 在任一种归一化下都相同，第 6.7 节的数值核验可以用其中任一种。(6.5) 的两行若分开看，则只在 $\Omega_E$ 与 $v=\mathrm{rd}_E/2$ 下成立。

线性项的另一来源是形式的计数。定亏格的质量是其各格类上稳定化子阶的倒数之和，如第 6.1 节所述。具有严格递减的平移整权 $z_1,\dots,z_r$ 的表示的维数为

$$D_r(z)=\frac{V_r(z)}{\prod_{j=0}^{r-1}j!},\qquad V_r(z)=\prod_{1\le i<j\le r}(z_i-z_j). \tag{II.41}$$

归一化质量中的尺度因子按质量公式从秩 $r-1$ 变到 $r$。记 $f=2n$ 为权位置的数目。在 [17] 中陈述的代数恒等式里（[17] 的这一陈述并未被最终定理使用；存档中别处有一个同名的陈述），$M_r$ 表示质量，$\kappa_r>0$ 收集额外的局部因子：

$$\frac{M_r}{M_{r-1}}=\left((r-1)!(v/\pi)^r\right)^f(2v)^{-f/2}\kappa_r. \tag{II.42}$$

<!-- p.46 -->

这里 $v=\mathrm{rd}_E/2$，如 (6.3) 中那样，而 $M_r$ 与被减去的主项 $M_{u,t,j}$ 无关。对两个秩 $r_0<r_1$（例如第 6.2 节链中两个相邻的秩 $N_j,N_{j+1}$），令 $u_\rho,w_\rho$ 为它们在 $f$ 个位置 $\rho$ 各自的递减权列表。把质量比与 $f$ 个维数比相乘，恰好给出

$$\frac{M_{r_1}\prod_\rho D_{r_1}(w_\rho)}{M_{r_0}\prod_\rho D_{r_0}(u_\rho)}=\prod_\rho\frac{V_{r_1}(w_\rho)}{V_{r_0}(u_\rho)}(v/\pi)^{f\sum_{r=r_0+1}^{r_1}r}(2v)^{-(r_1-r_0)f/2}\prod_{r=r_0+1}^{r_1}\kappa_r. \tag{6.4}$$

确实，质量中多出的 $(r-1)!$ 消去了每个维数分母中多出的 $(r-1)!$。取对数就是有序权上的计数恒等式。作数值代数核验时可取一个位置，$r_0=2$，$r_1=3$，以及 $u=(3,1)$，$w=(5,3,0)$。两个维数为 $2$ 与 $15$。维数之比为 $15/2$。来自质量的阶乘为 $2$，剩下 $15=V_3(w)/V_2(u)=30/2$，这是扣掉尺度与局部因子之前的。方程 (6.4) 直接由所显示的 mass 递推推出。提供该递推的自守质量公式是引用的。从计数恒等式 (6.4) 到下面 (6.5) 第二行（水平 $\mathcal T$ 的定义、因子 $\kappa_r$、误差 $E_{\mathrm{cnt}}$）的过渡也是引用的。

<!-- p.47 -->

### 6.7 为什么线性项恰好具有所需的符号（Why the linear term has precisely the required sign）

记 $\mathcal T$ 为附着于格数据某一选法的正辅助水平。它不同于导数标号集合 $T$。令 $\ell_g=\log(g_0g_1)$，对应两个辅助水平素数 $g_0,g_1$。大小与计数的界 [7, 19] 在固定平移处具有如下形式，其中 $\Omega_E$ 与 $v=\mathrm{rd}_E/2$ 如 (6.3)。这里 $h_B$ 表示三个在显示式之后定义的量之组合 $\mu_{\mathrm{CC}}+h-F_0$，而 $E_{\mathrm{size}},E_{\mathrm{cnt}}$ 为各自的误差容许量：

$$\begin{aligned}
h_B&\le\sum_{t\in T}\sum_{j=1}^ma_t(\log a_t-1-\log\Omega_E)-\sum_{t\in T}a_t\log\mathcal T+E_{\mathrm{size}},\\[2pt]
\log\mathcal T&\ge\sum_{j=1}^m\left(\langle\log w_{u,j}\rangle+\log v-\log\pi\right)+m\ell_g-E_{\mathrm{cnt}}.
\end{aligned} \tag{6.5}$$

$h_B=\mu_{\mathrm{CC}}+h-F_0$ 中的这三个量是这样的。第一，$h$ 是配对映射高度的一个上界，即平方算子范数（第 6.5 节）的对数在阿基米德位置上的平均。第二，$\mu_{\mathrm{CC}}$ 是所有配对映射取值于其中的那个公共格的平均斜率。第三，$F_0$ 是局部整除性中来自最高权之外那些位置的部分。

两处偏移都不会留下来。项 $F_0$ 也以相反的符号出现在源格粘合后的斜率中（第 6.8 节），两者相消。项 $\mu_{\mathrm{CC}}$ 是第 6.10 节不等式中目标的斜率，它在不等式两边都出现。所以可以把 (6.5) 读作仅对高度 $h$ 的界，如同第一部分那样。更早的一个表述 [18] 对单一的量写出了同一对不等式。

局部整除性的比较用 $h_B+m\ell_g\sum_ta_t$ 加上各项损失来界定素数和；第二项是一个水平修正。把 $\log\mathcal T$ 的*下*界代入 (6.5) 的第一行。由于每个 $a_t$ 为正，这给出一个上界。各项 $m\ell_g\sum_ta_t$ 相消，于是第 $j$ 步中 $a_t$ 的系数为

$$\begin{aligned}
&\log a_t-1-\log\Omega_E-\langle\log w_{u,j}\rangle-\log v+\log\pi\\
&\qquad=\log a_t-1-\gamma+c_{\chi_d}-\langle\log w_{u,j}\rangle.
\end{aligned} \tag{6.6}$$

该等式就是 (6.3)。于是存活下来的项之和恰为 $\sum_{t,j}M_{u,t,j}$。这一代入中的两个误差是 $E_{\mathrm{size}}+E_{\mathrm{cnt}}\sum_ta_t$。其他局部损失与格损失还必须加到它们之上。主项 $M$ 需要这三者全部：Stirling 公式 $(\log a-1)$、周期 (6.3) $(-\gamma+c_{\chi_d})$，以及计数 $(-\langle\log w\rangle)$。

在有限的表中，即使没有为该表构造任何水平或格，也可以核验这一相消。取 $a=10000$，把 (6.6) 第一行的单步表达式乘以 $a$，并使用椭圆曲线的归一化（第 6.6 节的注记）：置 $v=\sqrt{23}/2$。周期组合 $-\log\Omega-\log v+\log\pi$，它与 $-\log\Omega_E-\log(\mathrm{rd}_E/2)+\log\pi$ 相同，等于 $-\gamma-0.422120948038\dots$。余下两项是 $\log 10000-1$ 与 $-(\log 10+7\log 0.05)/8$。这就是独立地由素数和算出的 $95444.4636$。(6.6) 中一个未相消的常数项（每个导数）在乘以 $a_t\asymp bx$ 之后仍会留存；除以 $B$ 会留下至少 $x$ 阶的误差。

**在这个比较中哪些是引用的（What is quoted in this comparison）。** 周期公式 (6.3)、质量公式、辅助水平的构造与计数、以及局部水平修正，是算术输入；它们是引用的。解析范数界在第三部分 §III.4 中被证明。阶乘相消 (6.4) 与 (6.6) 中所有符号都是上面已证明的代数推论。下一次比较解释了为什么这一整除性可以同时应用于足够多的独立向量。

<!-- p.48 -->

### 6.8 从一个行列式到格（From one determinant to lattices）

欧氏空间中秩为 $r$ 的格 $L$ 是 $r$ 个无关向量的整线性张成。它的余体积，在其张成空间中度量，是基于一个基的平行体的体积。置 $\mu(L)=-\log(\operatorname{covol}L)/r$。设 $T$ 为一个单射线性映射，满足 $T(L)\subset M$，并令 $\|T\|$ 为其欧氏算子范数。（本节使用朴素的归一化 $\mu$ 与 $\log\|T\|$。在 (6.5)–(6.6) 中，高度 $h$ 是平方范数的对数，而 $\mu_{\mathrm{CC}}$ 被归一化以与之匹配，所以它是本节意义下斜率的两倍，只差一个仅依赖域的加性常数。两种归一化决不可混用。）$T(L)$ 的体积至多为 $L$ 的体积的 $\|T\|^r$ 倍，用张成空间的一个标准正交基与 Hadamard 不等式即可看出。取对数得

$$\mu(L)\le\mu(T(L))+\log\|T\|. \tag{II.43}$$

先设 $M$ 具有相同的秩 $r$。则 $T(L)$ 在 $M$ 中指数有限，且 $\operatorname{covol}T(L)=[M:T(L)]\operatorname{covol}M$，故

$$\mu(L)+\frac1r\log[M:T(L)]\le\mu(M)+\log\|T\|. \tag{II.44}$$

这就是「整除性由大小界定」这一原理的精确形式：指数在左边，范数在右边。对 $T=\operatorname{diag}(6,10)$ 与 $L=M=\mathbb{Z}^2$，指数为 $60$，两个斜率都为零，$\|T\|=10$。该不等式读作 $\frac12\log 60\le\log 10$，即 $60\le 100$。指数的因子 $2,3,5$ 与两个列长度指的是同一个映射。

若 $L$ 的秩小于 $M$，像 $T(L)$ 只是一个秩更小的子格，第一个不等式给出

$$\mu(L)\le\mu_{\max}(M)+\log\|T\|, \tag{II.45}$$

其中 $\mu_{\max}$ 是非零子格的斜率的上确界。因此单个小秩映射只能控制其目标的最大斜率。第 6.9 与 6.10 节把许多映射合起来使用，以便达到平均斜率 $\mu(M)$。

有理矩阵带来另一个问题：局部整除性可能在不同的基下适用于不同的素数。源码利用周期配对在中间扭转变化下的相等性，把各个局部格放进同一个有理向量空间。然后可以在每个素数处选一个合宜的格，并把这些选择拼合起来。

在 $\mathbb{Q}$ 上，最后这一步有一个简短的证明。设 $L_p$ 为 $\mathbb{Q}_p^r$ 内 $\mathbb{Z}_p$ 上的一个完整格，在一个有限集之外等于 $\mathbb{Z}_p^r$。这里 $\mathbb{Q}_p$ 是 $\mathbb{Q}$ 对 $p$ 进绝对值的完备化，$\mathbb{Z}_p$ 是其整数环。选一个正整数 $D$，使在所有素数处有 $D\mathbb{Z}_p^r\subseteq L_p\subseteq D^{-1}\mathbb{Z}_p^r$。令 $L$ 为 $D^{-1}\mathbb{Z}^r$ 中那些 $x$ 的集合，使得对每个 $p\mid D$，$x$ 在 $D^{-1}\mathbb{Z}_p^r/D\mathbb{Z}_p^r$ 中的像落在 $L_p/D\mathbb{Z}_p^r$ 中。乘以 $D$ 之后应用中国剩余定理，把环境有限商同构于 $(\mathbb{Z}/D^2\mathbb{Z})^r$，即其各素数部分之积。所得的格在每个素数处具有指定的局部化。例如允许第一个坐标只在 $2$ 处有分母 $2$，第二个坐标只在 $3$ 处有分母 $3$。结果为 $\frac12\mathbb{Z}\oplus\frac13\mathbb{Z}$。其余体积为 $1/6$。这就证明了 $\mathbb{Q}$ 上的粘合步骤。源码使用数域上相应的构造，并带上其局部选定的特征扭转。

**剩下的分母（The denominators that remain）。** 对素数 $\ell$ 与正扭转指标 $a$，相关的有限群由 $E$ 上取值于 $\mathbb{Q}_\ell/\mathbb{Z}_\ell(-a)$ 的一阶伽罗瓦上同调类组成，在 $\ell$ 之外非分歧且在 $\ell$ 上方为零。扭转意味着伽罗瓦通过其在 $\ell$ 幂次单位根上的作用的 $a$ 次幂之逆来作用。一个阶为 $\ell^h$ 的有限群在对数指标中花费 $h\log\ell$。记 $h_{\ell,a}$ 为该群作为 $\mathbb{Z}_\ell$-模的长度。在选定的窗口上，所提供的界在换算到工作尺度后为：对 $1\le a<\lfloor x^{400}\rfloor$ 有 $h_{\ell,a}<\infty$（所用扭转的数目至多为 $x^{400}$；见第三部分 §III.9），并且

$$\sum_{\ell\in S}(\log\ell)\sum_{1\le a<\lfloor x^{400}\rfloor}h_{\ell,a}\le\sqrt b \tag{II.46}$$

<!-- p.49 -->

对每个有限素数集 $S$ 成立。这就是这里所需的统一断言。（在 [8] 中该界对 $a<x^{401}$ 陈述，尺度略有不同；上面所用的形式才是实际使用的形式。）即便对 $\zeta$，该界也需要在域 $E$ 上而非在 $\mathbb{Q}$ 上。关于这些扩张群的陈述、把它们的长度与实际格指标相联系的局部估计、以及归一化整体周期的无关性，都是引用的。[8, 19] 本节所证明的斜率不等式是初等情形；链中所用的最小斜率形式是引用的（第 6.10 节）。

<!-- p.50 -->

### 6.9 为什么许多独立像能改进估计（Why many independent images improve the estimate）

一个映射的大范数可能集中在某一个方向上。二阶矩可以区分这种可能性。对大小为 $D$ 的正 Hermite 矩阵 $Q$，在其非零特征值上应用 Cauchy–Schwarz 给出

$$\operatorname{rank}Q\ge(\operatorname{tr}Q)^2/\operatorname{tr}(Q^2)\qquad(Q\ne 0). \tag{II.47}$$

两个像为 $\mathbb{C}^2$ 中坐标轴的映射，把它们的正交投影相加得到 $Q=I$。该界给出秩二。两个映到同一坐标轴上的映射给出 $Q=\operatorname{diag}(2,0)$，迹同为 $2$ 但二阶矩为 $4$，该界给出秩一。

下面是当某些源方向已被丢弃时所需的版本。设 $B_i:V_i\to H$ 为有限维复内积空间之间的映射，其中 $D=\dim H>0$，$S=\sum_i\dim V_i>0$，权 $c_i>0$。上标 $\dagger$ 表示伴随。置 $K_i=c_iB_i^\dagger B_i$ 与 $Q=\sum_ic_iB_iB_i^\dagger$。设 $U_i$ 为 $V_i$ 的子空间，满足 $\sum_i(\dim V_i-\dim U_i)\le\alpha S$，并假设

$$\sum_i\|K_i-I\|_{\mathrm{HS}}^2\le eS,\qquad 0\le e\le 1/4,\qquad \operatorname{tr}(Q^2)\le(1+\eta)(\operatorname{tr}Q)^2/D. \tag{II.48}$$

这里 $\|A\|_{\mathrm{HS}}^2=\operatorname{tr}(A^\dagger A)$。**引理（Lemma）。** *在这些假设下，$\sum_iB_iU_i$ 在 $H$ 中的余维满足*

$$\operatorname{codim}\Big(\sum_iB_iU_i\Big)\le(2\eta+4\alpha+4\sqrt e)D. \tag{II.49}$$

（下面的证明给出把 $\eta$ 换成 $2\eta$ 的更锐界。所用的形式是带 $\eta$ 的那个：第 6.10 节中关于源码的链，以及第三部分 §III.8 的引理 T1(d)。）把 $\eta$ 换成 $2\eta$ 后，该显示式就是 [20] 中陈述的有限维断言 FrameLA（存档中的一个陈述，最终定理未使用；链中使用的是一个变体 FrameLA1，它对子空间陈述并把 $\eta$ 换成 $2\eta$；见第三部分 §III.8, §2）。

**证明.** 可以取 $0\le\alpha\le1$，因为丢掉整个空间会使界自动成立。令 $P$ 投影到缺失的目标空间上，其维数为 $zD$。于是 $PB_i$ 在 $U_i$ 上为零。因此 $\operatorname{tr}(PQ)$ 至多为被略去的源方向上 $K_i$ 的迹之和，因为 $c_iB_i^\dagger B_iP\le K_i$ 且它在 $U_i$ 上为零。写 $K_i=I+(K_i-I)$ 并在那里应用 Cauchy–Schwarz。也把它应用到总迹上：

$$\operatorname{tr}(PQ)\le(\alpha+\sqrt{\alpha e})S,\qquad \operatorname{tr}Q\ge(1-\sqrt e)S\ge S/2. \tag{II.50}$$

记 $\bar q=\operatorname{tr}Q/D$，二阶矩假设给出 $\|Q-\bar qI\|_{\mathrm{HS}}^2\le\eta(\operatorname{tr}Q)^2/D$。与 $P$ 配对得到

$$z\le\operatorname{tr}(PQ)/\operatorname{tr}Q+\sqrt{\eta z}\le2\alpha+2\sqrt e+(\eta+z)/2. \tag{II.51}$$

这甚至证明了 $z\le\eta+4\alpha+4\sqrt e$。向实际映射的特殊化需要其周期配对的（一个）一阶矩下界与二阶矩上界；后者来自一个相对迹公式。迹公式把一个函数基上的和与一个几何积分之和相等，在这里它控制不同映射之像之间的相关。这些自守估计是引用的。[7, 19, 20] 在源码中，指标 $i$ 是一个字：由 $k-2$ 个二值字母组成的串，它在每个权位置处从交错了 $k-1$ 个变量的群中某个固定权的一组权里选出一个；每个字还有自己的水平素数。空间 $V_i$ 附着于该字，而 $H$ 对所有字公共。第 6.8 节的特征扭转是另一种指标（每个位置一个扭转），不属于这一族。第 4 节的每个平移 $u$ 都有这样一个族；权 $w_{u,j}$ 依赖平移而不依赖字。见第三部分 §III.8。

<!-- p.51 -->

### 6.10 从秩界到 (M)（From the rank bound to (M)）

剩下的问题是看清为什么方向的计数可以控制平均斜率。本节中 $H$ 是高度的界，$u$ 是斜率的散布范围；它们不是第 6.9 节的目标空间 $H$，也不是第 4 节的平移 $u$。设 $d_1,\dots,d_D$ 为实斜率，$a$ 为一个参考值，并假设 $d_j\ge a-H$，$H\ge0$。置 $N(t)=\#\{j:d_j<a-t\}$。对每个亏量的指示函数积分给出

$$\frac1D\sum_jd_j\ge a-\frac1D\sum_j(a-d_j)_+=a-\int_0^H\frac{N(t)}{D}\,dt. \tag{6.7}$$

例如斜率 $2,3,5$ 与 $a=4$ 给出：在 $0<t<1$ 上 $N(t)=2$，在 $1<t<2$ 上为 $1$，此后为 $0$。平均亏量为 $(2+1)/3=1$。下界 $3$ 低于真实均值 $10/3$，因为最大斜率超过了 $4$。这就是分层蛋糕公式；最终定理所用的形式在 [19]。

下面说明 [20] 中如何得到一个可积的计数。若 $R$ 个斜率 $y_j$ 的均值至少为 $s$，且全部至多为 $s+u$，$u>0$，则低于 $s-t$ 的比例至多为 $u/(u+t)$。确实，若低于该值的比例为 $z$，则它们的均值至多为 $z(s-t)+(1-z)(s+u)$。在丢弃那些方向之后应用第 6.9 节的秩界；于是在第 6.9 节的引理中 $\alpha=u/(u+t)$，由此给出下面的项 $4u/(u+t)$。

（从对缺失方向的界过渡到目标斜率低于给定水平的计数，要用到映射之像的最小斜率的不等式，以及格按斜率过滤的性质。这些在 [25] 中；它们在此是引用的，而不是第 6.8 节所证明的那个不等式。）

用 [20] 的记号，对数 $s,h,L,u,H,\eta,e$，其中 $u>0$ 且 $L,H,\eta,e\ge0$，这些假设取如下形式

$$d_j\ge s-h-H,\qquad \frac{\#\{j:d_j<s-h-L-t\}}{D}\le2\eta+\frac{4u}{u+t}+4\sqrt e\quad(0\le t\le H). \tag{II.52}$$

在 (6.7) 中置 $a=s-h-L$ 并积分，给出的误差至多为 $(2\eta+4\sqrt e)H+4u\log(1+H/u)$。特别地，它证明了 [20] 中陈述的较松的界（源码的链使用它的一个变体，该变体是 [7] 中的一个假设，并对 [28] 中的每个平移应用；见下）

$$\frac1D\sum_jd_j\ge s-h-L-u\left(1+8\log(1+H/u)\right)-(4\eta+8\sqrt e)H. \tag{II.53}$$

迹估计使 $\sqrt e$ 在所选的区间上指数地小：$e=2e_0$，且 $\sqrt{e_0}\le\exp(-x^{\varepsilon}/8)$，其中 $e_0$ 是对角 Gram 块的界（第三部分 §III.8）中的常数。对 $\eta$，源码取 $\eta=5x^{-C_H}+3\sqrt{\alpha_{\mathrm{ram}}}$。这里 $\alpha_{\mathrm{ram}}$ 是水平素数处丢失的源方向比例的界（它不是上面的 $\alpha=u/(u+t)$），源码取 $\sqrt{\alpha_{\mathrm{ram}}}=\exp(-x^{\varepsilon}/8)$，而 $C_H$ 是界 $H\le x^{C_H}b$ 中的指数。对所有充分大的 $x$ 有 $(3+4\sqrt2)\exp(-x^{\varepsilon}/8)x^{C_H}\le1$。由于 $\eta=5x^{-C_H}+3\sqrt{\alpha_{\mathrm{ram}}}$ 且 $e=2e_0$，这给出 $(\eta+4\sqrt e)x^{C_H}\le6$，从而 $(\eta+4\sqrt e)H\le6b$。所以 $\eta$ 只被 $x$ 的某个负幂次所界，该幂次被选来与 $H$ 匹配。$x$ 的幂来自映射的数目 $\lceil3\mathsf G^2x^{C_H}\rceil$，其中 $\mathsf G=\exp(C_{\mathsf G}m^5f\,x^{\varepsilon})$ 是 Gram 块的引用界中的常数，$C_{\mathsf G}>0$（第三部分 §III.8）。在链所用的变体中，误差

<!-- p.52 -->

项被 $4u\log(1+H/u)+(\eta+4\sqrt e)H$ 取代，其中 $\eta$ 而非 $2\eta$。它再乘以 $1/(1-\delta_\rho)$，其中 $\delta_\rho$ 是目标未被其格张成的比例（指数地小，引用）。较低的界还另带一项 $-\log|\mathsf W|$，这一项不会被该因子乘上。这里 $\mathsf W$ 是字的集合，$\log|\mathsf W|\le(k-3)\log2$，可以忽略；$H$ 与 $E_{\mathrm{cnt}}$ 的大小是所引用陈述的一部分，这里不推导。散布 $u$ 的界与 $L$ 的算术控制也是需要的。这一论证使用目标的平均斜率，而仅靠第 6.8 节的初等不等式只能控制最大斜率。

**组装（Assembly）。** 局部导数界把素数和放进各整格中。周期恒等式使得可以在同一个空间里比较不同的局部选择。高度与计数的比较 (6.5)–(6.6) 给出素数和的（那个）主项。最后，平均斜率界解释了来自必须丢弃的指标与方向的损失。源码比较的精确输出是这样的：对每个平移，所需的整除性和至多是其主项加上一个聚合误差 [28]。该陈述的假设在 [7] 中定义。存档中还有在平移上取平均的形式，在 [7] 中；最终定理不使用它。大小估计用第 4.3 节的未归一化表达式来界定误差。这些就是在 (M) 处所用的输入 [5, 7, 19, 28]。

一旦这些引用的估计得到承认，第 4 与第 5 节给出 (A)，第 3 节则通过平衡 $x/m$ 与 $m$ 作结论。若代价是 $m^2$，则相应不等式在其他误差受控的情况下会给出 $m=x^{1/3}$ 与指数 $2/3$。

> **第二部分第 6 节中已证明的（Proved in Part II, section 6）。** 有限链整性、子式同余、Hasse 乘积法则、归约 (6.1)、阶乘计数 (6.1a)、第 6.5 节的高斯范数与 Cauchy–Schwarz 界、计数恒等式 (6.4) 与相消 (6.6)、初等斜率不等式、有理格粘合、秩界及其积分。（在给定 (M) 与估计 B、C 的前提下，第 1–5 节已被完整证明。）
>
> **引自 Lean 源码（Quoted from the Lean source）。** 归一化 theta 映射与周期恒等式、它们同时的局部整除性与损失、周期与质量公式、水平界、以及范数界（除第三部分 §III.4 的解析估计之外）；分母估计；以及这一族的两个矩。第三部分 §III.6–III.9 从源码的具名陈述推出其中一部分，那些陈述仍是引用的；见第三部分开头的表格。

<!-- p.53 -->

## 文献来源（Sources）

Alpöge 把 Lean 源码作为一个档案 lean.tar.gz 发布，拆成十四个下载部分放在 alpo.ge（列在他公告的脚注 1 中）。解包后有 175,187 个 Lean 文件。合并后档案的 SHA-256 摘要为 9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc。下面编号的参考文献都是该档案中的文件；除 [4] 之外本文都引用了。每条都按其从档案根目录起的路径给出。

[1] lean/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/landauWindow.lean
[2] lean/src/Formalism/ProductFormula/StatementOCCM.lean
[3] lean/src/Formalism/SizeWindowBrackets/FirstPrimeNeSecondPrime.lean
[4] lean/src/Formalism/StatementCM.lean（论证较早形式的定义；见第 2 节关于 [2] 的注记）
[5] lean/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChTop.lean
[6] lean/src/Formalism/SizeWindowBrackets/GrowthBoundGivesRiemannHypothesis.lean
[7] lean/src/Formalism/RankGapBounds/MeanBoundSecondForm.lean
[8] lean/src/Development/AutomorphicArithmetic/CharacterBoxes/ExistsPageN.lean
[9] lean/src/Development/AutomorphicArithmetic/MeanSquareBounds/pairEx.lean
[10] lean/src/Development/AutomorphicArithmetic/CharacterBoxes/WinPairs.lean
[11] lean/src/Development/AutomorphicArithmetic/PrimitiveCosets/CoreGm.lean
[12] lean/src/Supplements/Kernels/MainTheorems.lean
[13] lean/src/Development/AutomorphicArithmetic/AdelicQuotients/ThetaLiftLinear.lean
[14] lean/src/Formalism/ThetaLiftIndependence/Statement.lean
[15] lean/src/Formalism/SharpRestriction/GrowthBounds/CoarseMultiplicity/KeyMinorDvd.lean
[16] lean/src/Development/AutomorphicSpectrum/Proofs/GeometryProofs/ChowlaSelbergPeriodStatement.lean
[17] lean/src/Formalism/BehrendSets/StatementE.lean
[18] lean/src/Formalism/ThickAverageLoss/PartnersToFactorsAt.lean
[19] lean/src/Formalism/SharpRestriction/GlobalTheoremInputs.lean
[20] lean/src/Formalism/CokernelShare/StatementFR.lean
[21] lean/src/Formalism/ThetaLogCoordinates/UniformThetaSubstitution/StatementAB.lean
[22] lean/src/Formalism/LocalRingCardinality/DataParams₂.lean（文件名含有下标字符 U+2082）
[23] lean/src/Formalism/SharpRestriction/GlobalSchurBounds/FlipTwoThree.lean
[24] lean/src/Formalism/SharpRestriction/GlobalSchurBounds/IntegrableOfContinuousCircleMeasure.lean
[25] lean/src/Formalism/HarderNarasimhan/StatementPl.lean
[26] lean/src/Formalism/LocalRingCardinality/Params.lean
[27] lean/src/Formalism/FrobeniusOrbits/FrobeniusOrbitsProofs/ThickExists.lean
[28] lean/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/LevelOfCongruence.lean
[29] lean/src/Development/AutomorphicArithmetic/CharacterBoxes/PairGood.lean
