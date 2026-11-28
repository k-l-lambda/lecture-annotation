<!-- p.66 -->

因为 $u\delta_1$ 介于 $1$ 与 $1.01$ 之间。在 $M_0+1$ 个连续的瓦片中，至多有一个包含 $t$；其余的 $M_0$ 个互不相交，因而相互独立。其中没有任何一个被标记的概率至多为 $(1-10^{-(6r+1)})^{M_0} \le x^{-(5+8\varepsilon)}$。起始瓦片至多有 $n'$ 个。（这里以及在 (G1)、(G3) 中，需要 $L_2 \le n'$ 且 $G' = (M_0+5)\ell \le n'$，使得窗口与瓦片串不会绕回；当 $x$ 足够大时这成立，因为 $n' \ge x^{\varepsilon/4}$、$L_2 \le L_b$ 且 $\ell \le 2(6r+1)x^{\varepsilon/8}$。）

(G3) 仅当某个长度为 $G'$ 的窗口含有除 $t$ 之外的 $N_1$ 个点时才失效；此时它含有 $j = N_1 - 1$ 个这样的点。由于 $j \ge 6eG'\delta_1$，后一情形的概率至多为 $\binom{G'}{j}\delta_1^j \le (eG'\delta_1/j)^j \le 6^{-j}$，而它至多为 $x^{-(5+8\varepsilon)}$。窗口共有 $n'$ 个。

由于 $n' \le n \le 2x^{2+8\varepsilon}$，这三个界相加至多为 $C_b x^{-2}$。于是，对每个 $p$，使得 $W_p(t,T)$ 不好的 $t \in T$ 的期望个数至多为 $C_b x^{-2}\delta_1 n$。

*选取 (Choice)。* 我们可以假设 $\mathcal{P}$ 非空。令 $V = (|T|-\delta_1 n)^2/(2\delta_1 n)$，并令 $\mathcal{B}$ 为定理中不等式的左端除以其期望上界 $C_b x^{-2}\delta_1 n \sum_p \frac{\log p}{p}$ 的四倍。则 $\mathbb{E}(V) \le \frac12$ 且 $\mathbb{E}(\mathcal{B}) \le \frac14$。因此存在某个 $T$ 满足 $V+\mathcal{B} \le 1$。对它而言 $\mathcal{B} \le 1$，这就是第二个断言；同时 $||T|-\delta_1 n| \le \sqrt{2\delta_1 n} \le \frac12\delta_1 n$，这就给出了第一个断言。 $\square$

## III.4 θ核的大小（The size of the theta kernels；部分写出）

本节讨论映射大小的上界：第二部分的不等式 (6.5) 的第一行。本节仅部分写出。以下内容将在下文给出证明：单变量模型；多变量与多分块（带周期）的系数估计；单位球面上多项式的界；单个映射以及映射链的界；θ函数由其均方给出的界；以及钩积。有四段论述是条件性的：参考均方；提升的特征值；核次数与钩积的逐行比较；链末端配对的范数。最后两者是从原文献的输入推出的，这些输入在使用处会指明名称。从这些估计过渡到 (6.5) 的论证尚未写出。它需要本节末尾所列的算术命题，而这些命题在本页中均未获证明。所以 (6.5) 的第一行仍然只是引用。我们从单变量模型开始。它展示了该界两个特征从何而来：大小 $\sqrt{n!}$ 以及含周期项的符号。

**模型 (The model)。** *设 $F$ 为整函数，对所有 $z$ 满足 $|F(z)| \le S e^{|z|^2/2}$，其中 $S > 0$。则对 $n \ge 1$*

$$|F^{(n)}(0)| \le S\, n!\left(\frac{e}{n}\right)^{n/2}, \tag{III.34}$$

从而，若 $F^{(n)}(0) \ne 0$，则

$$\log|F^{(n)}(0)|^2 \le 2\log S + n\log n - n + O(\log(n+1)). \tag{III.35}$$

*证明 (Proof)。* 由圆周 $|z| = r$ 上的 Cauchy 公式，$|F^{(n)}(0)| \le n!\, S\, e^{r^2/2} r^{-n}$。取 $r = \sqrt{n}$。第二种形式由 Stirling 公式 $\log n! = n\log n - n + O(\log(n+1))$ 得出。 $\square$

于是，函数的 Gauss 界为其第 $n$ 阶导数的*平方*给出大小 $n\log n - n$：即 $\log n!$。与一个在有限距离处有极点的函数相比，例如 $1/(1-z)$：它在 $0$ 处的第 $n$ 阶导数为 $n!$，其平方的对数为 $2\log n!$。这正是 §I.3 中双纽线正弦的情形。θ函数满足这样的 Gauss 界。这就是 §I.4.2 的第 (i) 点。

*周期 (The period)。* 如果坐标按一个因子变换，$z = \lambda w$ 且 $|\lambda|^2 = 1/\Omega$，那么关于 $w$ 的第 $n$ 阶导数是关于 $z$ 的第 $n$ 阶导数的 $\lambda^n$ 倍，而关于对数的界

<!-- p.67 -->

其平方变为

$$n\log n - n - n\log\Omega + 2\log S + O(\log(n+1)). \tag{III.36}$$

这正是 (6.5) 的形状 $a(\log a - 1 - \log\Omega)$，符号也相符。那里相关的常数是 $\Omega_E$，而不是 §I.7 的椭圆 $\Omega$；两者相差因子 $r\mathrm{d}_E/\sqrt{d}$。

接下来的几段把该模型搬到证明的设定中：多个复变量，以取值于线性映射的多项式代替单个导数，若干个变量分块（每个位点一块），以及对格类的求和。直到并包括θ函数由其均方给出的界，以及钩积，这些内容按所述都是完整的；上文点名的四段则以原文献的输入为条件。其中第一段假设函数满足 Gauss 界 $S$，并假设多项式在单位球面上有界；随后这两个假设都在抽象设定中得到证明：对于第一个，在段首列出的输入 (I1)–(I5) 之下，一个参考θ函数的均方被界定。构造中实际的θ核与多项式是本设定的实例，这一点取自原文献：带 $v = r\mathrm{d}_E$ 的优函数引理（majorant lemma）的假设，常数 $S$ 及其因子 $\beta$ 与 $c$ 的形式，以及构造中的多项式 $P$ 与下文所述那类替换的等同。

**多变量：球面上的系数估计 (Several variables: a coefficient estimate on a sphere)。** 设 $F(z) = \sum_\alpha c_\alpha z^\alpha$ 在 $\mathbb{C}^d$ 上整，$d \ge 1$，且 $|F(z)| \le S\exp(\|z\|^2/2)$，其中 $\|z\|^2 = \sum_j |z_j|^2$。设 $\bar P(\bar z) = \sum_{|\alpha|=n} A_\alpha \bar z^\alpha$ 是齐次的，系数取自一个有限维赋范空间，例如一个线性映射空间。这里 $\alpha$ 是 $d$ 重非负整数，$|\alpha| = \sum_j \alpha_j$，$z^\alpha = \prod_j z_j^{\alpha_j}$，$\alpha! = \prod_j \alpha_j!$。假设对单位向量 $u$ 有下式成立，其中 $\nu_i = 0$ 的因子略去：

$$\|P(\bar u)\| \le \prod_i s_i(u)^{\nu_i}, \qquad s_i(u) \ge 0, \quad \sum_i s_i(u)^2 = 1, \quad \nu_i \ge 0, \quad \sum_i \nu_i = n. \tag{III.37}$$

令 $h(v) = v\log v - v$（$v > 0$）且 $h(0) = 0$。则

$$\left\|\sum_{|\alpha|=n} c_\alpha \alpha! A_\alpha\right\| \le S\, e^{1/2}(2n+2)^d \exp\left(\frac12\sum_i h(\nu_i)\right). \tag{III.38}$$

*证明 (Proof)。* 令 $du$ 为 $\mathbb{C}^d$ 中单位球面上的概率测度。坐标的独立旋转表明，$u^\beta \bar u^\alpha$ 的均值在 $\alpha \ne \beta$ 时为零。当 $\alpha = \beta$ 时其值为 $\alpha!(d-1)!/(n+d-1)!$。事实上，将 $|z^\alpha|^2$ 对 $\pi^{-d}e^{-\|z\|^2}$ 积分，先在各个复坐标上分别积分，再取极坐标。所需两个径向矩为 $\int_0^\infty t^j e^{-t}\,dt = j!$，其中 $j = d-1,\ n+d-1$。于是对 $r > 0$，待界的和等于

$$\frac{(n+d-1)!}{(d-1)!\, r^n}\int F(ru)\overline{P(\bar u)}\,du. \tag{III.39}$$

逐项积分因球面上的均匀收敛而合法。对 $n > 0$，以权重 $\nu_i/n$ 的加权算术—几何平均不等式给出 $\prod_i s_i(u)^{\nu_i} \le \prod_{\nu_i>0}(\nu_i/n)^{\nu_i/2}$。取 $r = \sqrt{n}$。在除去 $S\exp\left(\frac12\sum_i h(\nu_i)\right)$ 之后，剩余因子为

$$n!(e/n)^n\binom{n+d-1}{d-1} \le e\,n(n+1)^{d-1} \le e^{1/2}(2n+2)^d. \tag{III.40}$$

第一个不等式来自把 $\sum_{j<n}\log j$ 与 $\int_1^n \log t\,dt$ 比较，并按前 $d-1$ 个分量对 $n$ 拆成 $d$ 部分的弱复合计数。当 $n = 0$ 时，估计直接由 $|F(0)| \le S$ 与 $\|A_0\| \le 1$ 得出。 $\square$

<!-- p.68 -->

**若干分块与周期 (Several blocks, and the period)。** 对若干分块，记 $z = (z_\tau)_\tau$。假设 $|F(z)| \le S e^{\|z\|^2/2}$，其中 $\|z\|^2 = \sum_\tau \|z_\tau\|^2$。取 $P$ 在每个分块中分别为 $n_\tau$ 次齐次，并假设前述各界的乘积在单位球面的乘积上对 $P$ 成立。在该乘积上积分，在每个正次数的分块中取半径 $\sqrt{n_\tau}$，并把 $F$ 的零次分块的变量取零。这给出所显示因子的乘积，其中 $S$ 出现一次。将 $F$ 的第 $\tau$ 块中所有坐标乘以标量 $\lambda_\tau$，会把所提取的和乘以 $\prod_\tau \lambda_\tau^{n_\tau}$。于是若 $|\lambda_\tau|^2 = \Omega_\tau^{-1}$，其平方范数就获得因子 $\prod_\tau \Omega_\tau^{-n_\tau}$。

该估计的第二个假设，即单位球面上的界 $\|P(\bar u)\| \le \prod_i s_i(u)^{\nu_i}$，将在接下来的两段中得到证明。一个分块的变量构成一个矩阵；$s_i(u)$ 是它的奇异值；而 $P(\bar u)$ 通过代入变量矩阵的一个倍数作用在多项式空间上。（Lean：fock_subst_le 与 blockBound。）

**多项式的界从何而来 (Where the bound for the polynomial comes from)。** 数 $s_i$ 是变量矩阵的奇异值。整数 $\nu_i$ 是它规定的列次数。我们直接由定义这些多项式的两条性质来证明该估计。设 $\nu_1 \ge \cdots \ge \nu_r \ge 0$ 为整数。用 $W_\nu$ 表示复 $r\times r$ 矩阵上的多项式 $f(X)$ 所成空间，这些多项式在第 $i$ 列的次数为 $\nu_i$（每个单项式都具有该次数），并且当一个较早列的倍数加到较晚的列上时保持不变。使用平方 Gauss 范数

$$\|f\|_G^2 = \pi^{-r^2}\int |f(X)|^2 e^{-\sum_{i,j}|X_{ij}|^2}\,dX. \tag{III.41}$$

这里以及下文，复矩阵空间上的积分都指对其元素实部与虚部的通常 Lebesgue 测度。同样的定义（每个元素带一个因子 $\pi^{-1}$）也适用于长方形矩阵。若 $A$ 是 $r\times b$ 矩阵，$b \ge r$，令 $s_1 \ge \cdots \ge s_r \ge 0$ 为其奇异值。对 $b\times r$ 的变量矩阵 $Y$，我们断言

$$\|f(AY)\|_G \le \left(\prod_{i=1}^r s_i^{\nu_i}\right)\|f\|_G, \qquad \sum_i s_i^2 = \sum_{i,j}|A_{ij}|^2. \tag{III.42}$$

指数为零的因子取作一。

先考虑 $f$ 中出现的一个单项式，令 $d_i$ 为它在第 $i$ 行中的次数。则

$$\sum_{i\le k} d_i \le \sum_{i\le k}\nu_i \quad (1 \le k < r), \qquad \sum_i d_i = \sum_i \nu_i. \tag{III.43}$$

为看清这一点，把 $X$ 的前 $k$ 行乘以一个不定元 $t$。在左上 $k\times k$ 子式可逆的稠密集上，从每个较晚的列中减去前 $k$ 列的组合，使其前 $k$ 个元素为零。这些运算与行缩放可交换，并保持 $f$ 不变。此时 $t$ 只出现在前 $k$ 列中，故所得的关于 $t$ 的多项式次数至多为 $\sum_{i\le k}\nu_i$。由多项式恒等，这对所有 $X$ 成立。当 $k = r$ 时等号即全齐次性。

用酉矩阵作行替换同时保持 Gauss 范数与 $W_\nu$ 的两条定义性质。因此 $A$ 的奇异值分解把该断言归结为按 $s_i$ 的对角行缩放，同时把 $Y$ 的未使用行积掉。对正的 $s_i$，用递减的数 $\log s_i$ 对次数不等式作部分求和，给出 $\sum_i d_i\log s_i \le \sum_i \nu_i \log s_i$。于是每个单项式的乘子至多为 $\prod_i s_i^{\nu_i}$。由坐标旋转，不同单项式在 Gauss 范数下正交。这就证明了该断言。零奇异值的情形由连续性得到，而它们平方之和是 $AA^*$ 的迹。

**范数因子为何抵消 (Why the norm factors cancel)。** 在应用中，输入次数向量是 $\mu$，而多项式在代入前乘以 $\det(X)^e$，其中整数 $e \ge 0$。这恰好给出

<!-- p.69 -->

$\nu_i = \mu_i + e$。对次数向量 $\mu$，令 $p_\mu$ 为前 $i$ 阶 $i\times i$ 子式的乘积的 $\mu_i - \mu_{i+1}$ 次幂，其中 $\mu_{r+1} = 0$。$W_\mu$ 上的范数为 $\|f\|_G/\|p_\mu\|_G$。在此范数下，乘以 $\det^e$ 是从 $W_\mu$ 到其在 $W_\nu$ 中的像的等距。

事实上，把一个非奇异 Gauss 矩阵按其各列作 Gram–Schmidt 分解写成 $X = QR$，其中 $Q$ 酉、$R$ 为上三角且对角元为正。定义性的列运算给出 $f(QR) = f(Q)\prod_i R_{ii}^{\nu_i}$。在计算 $\|f\|_G^2$ 时，我们可以先对酉 $U$ 按其不变概率测度平均 $|f(UX)|^2$，因为 $X$ 的 Gauss 测度不变。$|f(UQ)|^2$ 的平均就是 $|f(U)|^2$ 的平均。因此平方 Gauss 范数是 $|f(U)|^2$ 的酉平均乘以一个只依赖于 $\mu$ 的因子。奇异矩阵的测度为零。除以 $p_\mu$ 的同一公式便消去该因子。由于 $p_\nu = \det^e p_\mu$ 且 $|\det U| = 1$，正规化后的范数在该移位下不变。用零把 $\nu$ 补齐到长度 $b$ 保持 $p_\nu$ 的范数，因为此时它只依赖于左上 $r\times r$ 的变量。于是正规化后的替换范数至多为 $\prod_i s_i^{\nu_i}$。对独立的矩阵分块，这些映射构成张量积；其范数是各范数之积，这由奇异值分解可得。在每个单位球面上 $\sum_i s_i^2 = 1$。这就给出了系数估计中所用的多项式界。

**对类求和与映射的复合 (Sums over classes, and composing the maps)。** 固定数域 $K$，映射的矩阵即定义在其上。令 $v$ 遍历其阿基米德位点，每个共轭对取一个嵌入，并令 $s$ 为这些位点的个数。对 $0 \le j \le m$，令 $V_j$ 为 $K$ 上的有限维向量空间。在 $v$ 处其复化带有一个范数 $\|\cdot\|_{j,v}$。考虑 $K$-线性映射 $K_j : V_j \to V_{j+1}$（$0 \le j < m$）。我们用 $\|K_j\|_v$ 表示这两个范数下的算子范数。

以下是一条映射为链所需的确切信息。第 $j$ 步的类被分成 $a_j$ 组，每组至多含 $H_j$ 个类。记 $I_j$ 为它们的并，并给每个类 $p$ 一个权重 $0 < w_j(p) \le 1$。在每个位点，向量 $x$ 由一个复赋范空间中的元组 $f = (f_p)_{p\in I_j}$ 表示，且 $\|x\|_{j,v}^2 = \sum_p w_j(p)\|f_p\|^2$。假设 $K_j x$ 在第 $j+1$ 步相应的元组空间中由下式表示：

$$g_q = \sum_{p\in I_j} w_j(p)\epsilon_{pq}T_{pq}f_p \quad (q \in I_{j+1}), \qquad |\epsilon_{pq}| = 1, \quad \|T_{pq}\|^2 \le b_j(v). \tag{III.44}$$

相位与分块算子可以依赖于 $j$ 和 $v$。这里 $b_j(v) \ge 0$ 是一个平方界，由前面的系数估计提供。令 $D_j(v) = a_j a_{j+1}H_j H_{j+1}b_j(v)$。则 $\|K_j\|_v^2 \le D_j(v)$。事实上，Cauchy–Schwarz 给出

$$\|g_q\|^2 \le b_j(v)\left(\sum_p w_j(p)\right)\sum_p w_j(p)\|f_p\|^2. \tag{III.45}$$

乘以 $w_{j+1}(q)$ 并对 $q$ 求和。权重之和至多分别为 $|I_j| \le a_j H_j$ 与 $|I_{j+1}| \le a_{j+1}H_{j+1}$。这也证明了当表示向量的元组仅构成全部元组空间的子空间时的界。

令 $P = K_{m-1}\cdots K_0$。若 $P \ne 0$，用 $h(P) = s^{-1}\sum_v \log\|P\|_v^2$ 定义其阿基米德高度。在每个 $v$ 处，$P$ 的矩阵的非零元素在 $K$ 的嵌入下仍非零。因此每个 $K_j$ 在该处范数为正，$D_j(v)$ 的每个因子也为正。逐次应用算子范数给出

$$\log\|P\|_v^2 \le \sum_{j=0}^{m-1}\log\|K_j\|_v^2 \le \sum_{j=0}^{m-1}\log D_j(v). \tag{III.46}$$

<!-- p.70 -->

对 $v$ 取平均即得

$$h(P) \le \sum_{j=0}^{m-1}\left\{\frac1s\sum_v \log b_j(v) + \log H_j + \log H_{j+1} + \log a_j + \log a_{j+1}\right\}. \tag{III.47}$$

于是每个复位点的贡献可以在对对数取平均之前先作估计。把这一结果用于算术映射，要求所述元组表示在一个映射的输出与下一个映射的输入处范数相同。链末的周期配对在被接上链时，需要它自己的范数界。

**两者结合 (Combining the two)。** 取 $b_j(v)$ 为分块估计的平方，带周期：

$$\log b_j(v) \le 2\log S_{j,v} + \sum_\tau\left(\sum_i h(\nu_{\tau,i}) - n_\tau\log\Omega_\tau + 2d_\tau\log(2n_\tau+2) + 1\right), \tag{III.48}$$

其中 $d_\tau$ 是第 $\tau$ 块的变量个数。那么 $m$ 个映射的复合的高度至多是这些量对 $v$ 的平均对 $j$ 的求和，再加上各类的个数取对数。由于当 $\sum_i \nu_i = n$ 时 $\sum_i h(\nu_i) \le h(n) = n\log n - n$，只要常数 $S_{j,v}$ 与类的个数受到控制，并且周期 $\Omega_\tau$ 平均为 $\Omega_E$，它就具有 (6.5) 第一行的形状。

**Gauss 界从何而来 (Where the Gaussian bound comes from)。** 上文的第一个假设 $|F(z)| \le S e^{\|z\|^2/2}$ 对θ函数成立，因为它们拟周期，而常数 $S$ 由一个均方控制。设 $\mathcal{A}$ 是 $\mathbb{C}^g$ 中的格，基本域 $D$ 的体积为 $1$，并设 $v \ge 1$ 使每个非零 $x \in \mathcal{A}$ 满足 $\|x\|^2 \ge 1/v$。设 $G$ 在 $\mathbb{C}^g$ 上整，并假设 $N(z) = |G(z)|^2 e^{-\pi\|z\|^2}$ 在 $\mathcal{A}$ 的平移下不变。则对每个 $z$，

$$|G(z)|^2 e^{-\pi\|z\|^2} \le 3(2gv+1)^g\int_D N(w)\,dw. \tag{III.49}$$

*证明 (Proof)。* 令 $r^2 = 1/(4v)$，$B$ 为以 $z$ 为心、半径为 $r$ 的球。$B$ 由 $\mathcal{A}$ 的不同元素所作的平移互不相交，因为它们的中心距离至少为 $2r$。由于 $N$ 周期，$\int_B N \le \int_D N$。令 $\varphi(u) = G(u)\exp(-\pi\langle u-z,z\rangle)$，其中 $\langle u,z\rangle = \sum_j u_j\bar z_j$；它对 $u$ 整，且 $\varphi(z) = G(z)$。现在 $|\varphi(z)|^2$ 至多是 $|\varphi|^2$ 在 $B$ 上的平均：把 $\varphi$ 在 $z$ 处展成 Taylor 级数，并对每个以 $z$ 为心的球面积分 $|\varphi|^2$；交叉项积分为零，常数项贡献 $|\varphi(z)|^2$。$B$ 的体积为 $\pi^g r^{2g}/g!$。由 $\|u\|^2 = \|z\|^2 + 2\mathrm{Re}\langle u-z,z\rangle + \|u-z\|^2$ 得 $|\varphi(u)|^2 e^{-\pi\|z\|^2} = e^{\pi\|u-z\|^2}N(u) \le 3N(u)$ 在 $B$ 上成立，因为 $\pi r^2 \le \pi/4 < 1$。因此

$$|G(z)|^2 e^{-\pi\|z\|^2} \le 3\,g!\left(\frac{4v}{\pi}\right)^g\int_B N \le 3(2gv+1)^g\int_D N, \tag{III.50}$$

用到了 $g! \le g^g$ 与 $4/\pi < 2$。 $\square$

在变量替换 $z \mapsto z/\sqrt{\pi}$ 之后，这就是该估计的假设，其中 $S^2 = 3(2gv+1)^g\int_D N$。在原文献中（sup_le_mean_square、sup_translate_le）它被用于附在一对秩为 $N$、$N'$ 的格上的θ函数，取 $g = 2nNN'$，并以 $v$ 为 $E$ 的根判别式；故对这样一个θ函数有 $\log S^2 \le g\log(2g\,r\mathrm{d}_E+1) + \log 3 + \log\int_D N$。

应用中的常数更大。系数为代数整数的那个核并非单个这样的θ函数，而是参考θ函数的平移的有限组合。在原文献中，进入分块估计的常数为

$$S = \beta c^{2[E:\mathbb{Q}]NN'}\sqrt{3(2g\,r\mathrm{d}_E+1)^g}\;\Theta_0^{1/2}, \tag{III.51}$$

<!-- p.71 -->

其中 $c$ 是一个模，$\beta$ 界定该组合的系数，$\Theta_0$ 是参考θ函数在给定嵌入处的均方。平方根前的因子界定各系数绝对值之和。对 $\Theta_0$ 连同其算术正规化的界，是下一段的主题。（本节点名的所有 Lean 声明，按依赖计算，都是最终定理所依赖的声明之一：sup_le_mean_square、sup_translate_le、fock_subst_le、blockBound、blockBound_of_fockJet、gaussianCoeffIntegral、chain_coupled_bound、divClausesR_of；在「逐行」一段中：weights_rows、nu_eq_originRow、aPlus_eq_originBig、origin_rewrite、origin_interlace、originRow、originBig、RowsOriginOff、RowsOriginTop、Sw；在「链末的配对」一段中：brStd、brConst、brAt、BranchMap、sum_pair_le。）

**参考均方 $\Theta_0$ (The reference mean square)。** 本段以如下输入为条件，这些输入在此不予证明。记号在列表之后说明。

(I1) 奇异模 $j$ 是代数整数（经典结论）。

(I2) 一条具有 $\mathcal{O}_K$ 复乘的曲线的各个共轭，等频地遍历 $K$ 的理想类。

(I3) 类平均周期公式：$\langle\log A_\rho\rangle = \log\pi + \gamma + \log(2\pi/\sqrt{d}) - c_d$。（它由 Kronecker 极限公式 [Wei76, Ch. VIII, §8] 应用于 $\mathbb{Q}(\sqrt{-d})$ 的 zeta 函数按理想类的分解而得。）

(I4) 秩为 $N$、$N'$ 的正规化参考截面的张量幂描述；其平方范数为 $\Theta_{0,\rho} = H_\rho^{fNN'}$。

(I5) $\rho$ 处的参考截面是 $\theta/\theta(0)$，取零点为被标记的半周期的特征，度量取坐标 $z = u+v\tau$ 下的 $e^{-2\pi yv^2}$。

*结论 (Conclusion)。* 在 (I1)–(I5) 之下，

$$\langle\log\Theta_{0,\rho}\rangle \le \frac{fNN'}{2}\left(\log\sqrt{d} - \gamma + c_d\right). \tag{III.52}$$

设 $K = \mathbb{Q}(\sqrt{-d})$ 的判别式为 $-d$，其中 $d$ 为素数且 $d \equiv 7 \pmod 8$（这些是应用的假设；下面的计算并不使用它们）。记 $\chi_d$ 为其二次特征，并令 $c_d = L'(1,\chi_d)/L(1,\chi_d)$。设 $M$ 为具有 $\mathcal{O}_K$ 复乘的椭圆曲线及其二阶标记点的定义数域，必要时可予扩大。对所有 $[M:\mathbb{Q}]$ 个嵌入 $\rho : M \hookrightarrow \mathbb{C}$ 取平均，并用尖括号记此平均。（映射链定义在一个包含 $M$ 的域上，且 $H_{\bar\rho} = H_\rho$；因此，对该域的阿基米德位点取平均——如复合的界中那样——与这里这个平均相同。）$\rho$ 处的周期构成格 $\Lambda = \omega(\mathbb{Z}+\tau\mathbb{Z})$，$y = \Im\tau > 0$。微分经过缩放，使 Weierstrass 不变量满足 $g_2^3 - 27g_3^2 = 1$。于是 $A_\rho = |\omega|^2 y$ 就是这个特定格的面积。标记点及其共轭决定了三个偶θ函数中用哪一个。

在环面上的坐标 $z = u+v\tau$ 中，令

$$\theta(z) = \sum_{m\in\mathbb{Z}+\alpha} e^{\pi i m^2\tau + 2\pi i m(z+\beta)}, \qquad (\alpha,\beta) \in \{(0,0), (0,\tfrac12), (\tfrac12,0)\}. \tag{III.53}$$

选取在这些坐标下零点为被标记的半周期的特征。记 $T = |\theta(0)| > 0$。原点的截面正规化就是除以 $\theta(0)$；这就是输入 (I5)。在 Jacobi 坐标下，其平方范数（在总质量为 $1$ 的环面上平均）为

$$H_\rho = \int_0^1\!\!\int_0^1 \frac{|\theta(u+v\tau)|^2}{T^2}e^{-2\pi yv^2}\,du\,dv = \frac{1}{\sqrt{2y}\,T^2}. \tag{III.54}$$

<!-- p.72 -->

事实上，对 $u$ 的积分消去了混合 Fourier 项。剩下的 $e^{-2\pi y(m+v)^2}$ 的积分铺满实轴。在闭平行四边形上的绝对收敛使逐项积分合法。

**算术正规化 (The arithmetic normalisation)。** 在曲线 $Y^2 = 4x^3 - g_2x - g_3$ 上，令 $e$ 为标记点的 $x$ 坐标，$e'$、$e''$ 为三次方程的另外两个根。令 $a = e-e'$，$b = e-e''$，$P = ab = 3e^2 - g_2/4$，$X = P^{-3} \in M$。三个根互不相同。判别式恒等式给出 $16P^2(a-b)^2 = 1$，而根之和给出 $g_2 = \frac43((a-b)^2+P)$。把这些恒等式代入 $j = 1728g_2^3$ 得

$$(X+16)^3 - jX = 0. \tag{III.55}$$

由复乘，奇异模 $j$ 是代数整数。所显示的首一方程于是使 $X$ 成为非零代数整数。这是这里所需的唯一整性计算。

为清楚起见，用来恢复 $X$ 的绝对值的经典 Jacobi 恒等式如下。三个半周期差（差一个符号）等于 $\pi^2\omega^{-2}$ 乘以三个偶θ常数的四次幂。经过 $e$ 的两个差使用另外两个常数。三个常数之积为 $2\eta(\tau)^3$，其中 $\eta(\tau) = e^{\pi i\tau/12}\prod_{n\ge1}(1-e^{2\pi i n\tau})$。最后，判别式恒等式 $1 = (2\pi/\omega)^{12}\eta(\tau)^{24}$ 给出 $|\omega| = 2\pi|\eta(\tau)|^2$。因此在每个嵌入处

$$|\rho X| = (T/|\eta(\tau)|)^{12}, \qquad A_\rho = 4\pi^2 y|\eta(\tau)|^4, \qquad \log H_\rho = \tfrac12\log(2\pi^2) - \tfrac12\log A_\rho - \tfrac16\log|\rho X|. \tag{III.56}$$

这里同一个代数数 $X$ 在每个嵌入处都适用，因为它的公式只用到标记坐标 $e$ 与 $g_2$。

具有 $\mathcal{O}_K$ 复乘的曲线的各个共轭，等频地遍历 $K$ 的理想类（输入 (I2)）。由 §I.7 中判别式为一的尺度下的类平均周期公式（输入 (I3)），$\langle\log A_\rho\rangle = \log\pi + \gamma + \log(2\pi/\sqrt{d}) - c_d$，其中 $\gamma$ 为 Euler 常数。由于 $|N_{M/\mathbb{Q}}X|$ 是正整数，取平均给出

$$\langle\log H_\rho\rangle = \tfrac12\left(\log\sqrt{d} - \gamma + c_d\right) - \frac{\log|N_{M/\mathbb{Q}}X|}{6[M:\mathbb{Q}]} \le \tfrac12\left(\log\sqrt{d} - \gamma + c_d\right). \tag{III.57}$$

秩为 $N$、$N'$ 的参考截面的平方范数为 $\Theta_{0,\rho} = H_\rho^{fNN'}$，其中 $f = 2n$ 是权位点的个数（$n$ 如第二部分）。最后这个恒等式使用正规化参考截面的张量幂描述；在独立椭圆坐标上的乘积之积分可以分解。于是其平均对数至多为所显示界的 $fNN'$ 倍。这就是本段开头所述的结论。

*用到 $L_{sc}$ 的一步 (The step that uses $L_{sc}$)。* 这一步与上面的结论彼此独立。在应用中 $|c_d| \le 4\log x$，由定理 III.1.1(d) 取 $M = 1$、$\chi = \chi_d$ 得到。令 $v_{\mathrm{host}} = r\mathrm{d}_E/2$，$L_{sc}$ 为 Lean 开发中的对数尺度；它在原文献中定义。在链的参数中有 $\log\sqrt{d} - \gamma \le \log v_{\mathrm{host}}$（不等式 $\sqrt{d} \le v_{\mathrm{host}}$ 本身对 $N \ge 8$ 成立，但对 $N = 4$、$q = 3$ 不成立）以及 $\log v_{\mathrm{host}} + |c_d| \le 2L_{sc}$；两个不等式都取自原文献。于是贡献至多为 $fNN'L_{sc}$。

**钩积 (The hook product)。** 钩积作为一个精确的 Gauss 积分出现。给定整数 $\lambda_1 \ge \cdots \ge \lambda_s \ge 0$，作一个图，第 $i$ 行有 $\lambda_i$ 个方格，左对齐。一个方格的钩长等于一加上它同一行右侧的方格数与同一列下方的方格数。令 $H(\lambda)$ 为所有钩长之积，空积取一。对 $s$ 阶复方阵 $X$，令

$$p_\lambda(X) = \prod_{i=1}^s \det(X_{1\le i,1\le \lambda_i})^{\lambda_i-\lambda_{i+1}}, \qquad \lambda_{s+1} = 0. \tag{III.58}$$

<!-- p.73 -->

用上文的高斯概率范数，$\|p_\lambda\|_G^2 = H(\lambda)$。

这里给出一个通过删除整列所作的证明。如同多项式估计的证明那样写 $X = QR$。在给定前面各列的条件下，$R_{ii}^2$ 是 $s-i+1$ 维标准复高斯向量的平方长度。由极坐标积分，其密度在 $t > 0$ 处为 $t^{s-i}e^{-t}/(s-i)!$。该条件分布为常数，故各 $R_{ii}^2$ 相互独立。如上面那样先对左乘的酉矩阵取平均，给出

$$\|p_\lambda\|_G^2 = \left(\int_{U(s)}|p_\lambda(U)|^2\,dU\right)\prod_{i=1}^s\frac{(\lambda_i+s-i)!}{(s-i)!}, \tag{III.59}$$

其中 $dU$ 的总质量为 $1$。令 $a = \lambda_s$，$\mu_i = \lambda_i - a$。则 $p_\lambda = (\det X)^a p_\mu$，故 $\lambda$ 与 $\mu$ 的酉积分相同。于是它们平方 Gauss 范数之比为

$$\prod_{i=1}^s\frac{(\lambda_i+s-i)!}{(\lambda_i-a+s-i)!}. \tag{III.60}$$

这恰好是前 $a$ 列中的钩长，因为那里 $(i,j)$ 处的钩长为 $\lambda_i - j + 1 + s - i$。删去这些列不改变其余所有钩长。此时最后一行是空的，而 $p_\mu$ 只依赖于左上 $(s-1)\times(s-1)$ 矩阵。对 $s$ 归纳即证得该公式，包括 $a = 0$ 的情形。

**提升的特征值：内积公式贡献了什么 (The eigenvalues of a lift: what the inner-product formula contributes)。** 本段以如下假设为条件，它们取自原文献，在此不予证明。记号在列表之后说明。

(E1) 在每个权位点，θ提升中的多项式是形如 $p_\lambda$ 的两个多项式在互不相交的变量集上的乘积。

(E2) 在目标的每个非空同时赫克分量上，Rallis 内积公式以所选局部检验函数求值后给出 $TT^* = \lambda I$，其中标量 $\lambda$ 具有下文所示的形式；其中 $D_0 \ge 1$，且水平指数乘以有限检验函数的平方范数等于 $1/D_S$。

(E3) 参数条件：$1 \le f \le \varrho$，$1 \le r \le \varrho/2$，$t \ge r+5$，$\varrho \ge 8$，$L \ge 5.5$，$\log\varrho \le L$，并且 $\log(d_\rho+2) \le 2L$。

(E4) 质量 $M_0$ 的界、正规化因子 $D_S$、$D_{S^c}$ 的界，以及 $J_\rho$ 的形式次数估计，如下文所示。

(E5) 非分歧 Euler 因子的参数满足局部参数界 $|x| \le (N\mathfrak{p})^{(r-t-2)/2}$。

(E6) 在指定嵌入处所用的提升为 $S = PT$，其中 $P$ 是目标上的正交投影，且赫克分量张成目标。

(E7) 在其余嵌入处，结论的下界同样成立。

*结论 (Conclusion)。* 在 (E1)–(E7) 之下，$SS^*$ 的每个正特征值至少为

$$\exp\left(\sum_\rho \log H(A_\rho^+) - 8f\varrho^2 L\right). \tag{III.61}$$

这些特征值的下界是本节末尾所列输入之一。固定链中的一步。在 $f = 2n$ 个权位点 $\rho$ 的每一个处，θ提升中的多项式是

<!-- p.74 -->

形如 $p_\lambda$ 的两个多项式在互不相交变量集上的乘积（由 (E1)）。记它们的图为 $A_\rho^+$ 与 $A_\rho^-$；其行长为两个子式乘积的列次数，按递减顺序排列。在角子式中反转行或列，在相应的变量变换之后不改变其绝对值。互不相交坐标上的 Gauss 积分可分解，给出平方范数 $\prod_\rho H(A_\rho^+)H(A_\rho^-)$。

令 $T$ 为其有限维复内积空间之间的完整θ提升。在目标的每个非空同时赫克分量上，Rallis 内积公式以所选局部检验函数求值后给出 $TT^* = \lambda I$（由 (E2)）。在原文献的正规化下，其标量具有形式

$$\lambda = D_0 M_0 \frac{E_0}{D_S D_{S^c}}\prod_\rho H(A_\rho^+)H(A_\rho^-)J_\rho. \tag{III.62}$$

这里 $D_0 \ge 1$ 是表示维数之积，$M_0$ 是质量（稳定化子阶数倒数之和），$E_0$ 是非分歧 Euler 积的绝对值，而 $D_S$、$D_{S^c}$ 是例外有限位点及其补集处的正正规化因子。水平指数乘以有限检验函数的平方范数等于 $1/D_S$。因子 $J_\rho$ 是单位向量的矩阵系数在 $\rho$ 处实酉群上的平方绝对值的积分，按公式所用的测度；它在原文献中定义。

以下是对这些因子的充分界。这里 $k$、$m$、$t$ 是构造的参数（在第二部分 §6.2 中：初始秩 $k$、提升的数目 $m$，以及那里记作 $\tau_0$ 的奇参数），$f = 2n$ 是权位点的个数。记 $r = k+m-1$，$\varrho = r+t$ 为秩参数，$g_0$、$g_1$ 为两个水平素数，$b$ 为权界，$L = \log(b\,r\mathrm{d}_E g_0 g_1 \varrho)$。（在第二部分 §6.6 中，字母 $h$ 表示 $k+m-1$，即这里的 $r$。）由 (E3)，参数条件给出 $1 \le f \le \varrho$，$1 \le r \le \varrho/2$，$t \ge r+5$，$\varrho \ge 8$，$L \ge 5.5$ 以及 $\log\varrho \le L$。原文献所用的质量界、有限 Euler 因子估计与形式次数估计给出

$$M_0 \ge \frac{1}{(8f^2)^{\varrho}\,\varrho!}, \qquad E_0 \ge e^{-2rf}, \qquad D_S, D_{S^c} \le e^{4rf}, \qquad -\log J_\rho \le 2 + r^2\log\left(2\sqrt2\,r^2\varrho(d_\rho+2)\right), \tag{III.63}$$

其中 $d_\rho = |A_\rho^+| + |A_\rho^-|$ 计算它们的方格数，且 $\log(d_\rho+2) \le 2L$。$M_0$、$D_S$、$D_{S^c}$ 与 $J_\rho$ 的界即 (E4)。$E_0$ 的界由 (E5) 得到：$E_0$ 的因子是 $|1-x|^{-1}$，在 $E$ 的每个非分歧素理想 $\mathfrak{p}$ 处有 $r$ 个参数。由局部参数界与 $t \ge r+5$，其绝对值满足 $|x| \le (N\mathfrak{p})^{(r-t-2)/2} \le (N\mathfrak{p})^{-2}$。任一有理素数 $p$ 上至多有 $[E:\mathbb{Q}] = 2f$ 个素理想，而每个范数至少为 $p$，故 $\sum_\mathfrak{p}(N\mathfrak{p})^{-2} \le 2f\sum_p p^{-2} \le 2f$，最后一个和对有理素数取。取对数并用 $\log|1-x| \le |x|$ 即得所述的 $E_0$ 界。对数损失至多为：来自质量的 $4\varrho L$、来自有限因子的 $10rf$、以及来自实积分的 $f(2+6r^2L)$。由前述不等式，其和至多为 $8f\varrho^2 L$。由于每个钩长至少为一，这给出

$$\log\lambda \ge \sum_\rho \log H(A_\rho^+) - 8f\varrho^2 L. \tag{III.64}$$

这一推导使用了所述的检验函数算术与解析估计。

最后，由 (E6)，在指定嵌入处所用的提升为 $S = PT$，其中 $P$ 是目标上的正交投影，且赫克分量张成目标。由于 $TT^*$ 自伴，这些分量上的标量界给出 $TT^* \ge cI$，其中 $c$ 是最后一个下界的指数。在 $P$ 的值域上有 $\langle SS^*x,x\rangle = \|T^*x\|^2 \ge c\|x\|^2$。这界定了 $SS^*$ 的每个正特征值。在其余嵌入处，同样的界取自 Lean 开发；这就是 (E7)。

<!-- p.75 -->

**逐行：为何只有第一行存活 (Row by row: why only the first row survives)。** 本段是条件性的：它是从原文献所取的输入所作的推导，这些输入列于下方。它把分块估计的项 $\sum_i h(\nu_i)$ 与上一段的钩积逐行比较。固定链中的一步 $1 \le j \le m$（这里步数从 $1$ 开始编号，与原文献一致）以及一个权位点 $\rho$。令 $k$ 与 $t$ 为上一段的参数，$k \ge 2$。所用的各项如下。

- *核次数 (kernel degrees)* 是该步的核的多项式在此位点分块中的列次数。我们假设（作为取自原文献的输入 (o)），这些就是施加分块估计的次数 $\nu_i$（每个权位点一块）；在 Lean 开发中确实如此：送入分块估计的次数被等同于这些数（weights_rows、nu_eq_originRow）。我们也称它们为核行的长度。它们至少有 $k$ 个。
- $A_\rho^+$ 是上一段的正署名图，$H(A_\rho^+)$ 是其钩积。
- 该步的权移位 $w$、该位点处定义域的权参数 $u_1,\ldots,u_k$，以及正署名行的参数 $v_1,\ldots,v_{k-1}$，均如原文献（Lean：origin_rewrite、origin_interlace，公式 originRow、originBig）。我们在此不定义它们。
- 一个权位点或为*寻常的 (ordinary)*，或为*指定的 (distinguished)*，如原文献（Lean：两种情形 RowsOriginOff 与 RowsOriginTop）。在指定位置（我们用 t 记之），有两个整数 $a_t \ge 0$ 与 $b_t \ge 0$；$a_t$ 就是本节末尾不等式中出现的数 $a_t$。指标 t 不是参数 $t$。
- $\Delta$ 是权区间的宽度（原文献中为 Sw）。
- $B$ 是除前 $k$ 个之外的核次数之和的界。
- $L_a = \log(a\,r\mathrm{d}_E)$，其中 $a$ 如本节末尾的不等式。

令

$$\varsigma = \frac{k+(2j-1)(t+1)}{2}, \qquad W = w-\varsigma, \qquad \delta = (j-1)t, \tag{III.65}$$

$$x_i = u_i - \frac{k+1-2i}{2}, \qquad y_i = v_i - \frac{k-2i}{2}. \tag{III.66}$$

以下假设取自原文献：

(a) *次数公式 (The degree formulas)。* $W \ge 0$，前 $k$ 个核次数由下面 $\nu_i$ 的公式给出，且 $A_\rho^+$ 的 $k-1$ 行具有下面的长度 $R_i$：

$$\nu_i = W + x_i \quad (1 \le i \le k), \qquad R_i = W + y_i + \delta \quad (1 \le i < k). \tag{III.67}$$

两侧可能还有更多的行。（Lean：nu_eq_originRow、aPlus_eq_originBig。）

(b) *严格交错 (Strict interlacing)。* 当 $i < k$ 时 $u_i > v_i > u_{i+1}$。

(c) *整性与奇偶性 (Integrality and parity)。* 次数 $\nu_i$ 与 $R_i$ 是非负整数；$k \ge 2$ 为偶数，$t \ge 1$ 为奇数，且权 $w$ 是整数。于是 $\varsigma$、$x_i$ 与 $y_i$ 为整数。（下文论证只用到 $x_i - y_i = \nu_i - R_i + \delta$ 与 $y_i - x_{i+1} = R_i - \delta - \nu_{i+1}$ 为整数，而这由 $\nu_i$、$R_i$ 与 $\delta$ 的整性得出。）

(d) *端点界 (The endpoint bounds)。* 在寻常位置，$x_1 \le \Delta$ 且 $x_k \ge 0$。在指定位置，$x_1 = a_t$，$x_k = -b_t$，$y_{k-1} \ge 0$ 且 $y_1 \le \Delta$。

<!-- p.76 -->

(e) *额外次数与大小 (The extra degrees and the sizes)。* 除前 $k$ 个之外的核次数之和至多为 $B$，且 $B \le a\,r\mathrm{d}_E$；在寻常位置 $w+\Delta \le a\,r\mathrm{d}_E$，在指定位置 $w+a_t \le a\,r\mathrm{d}_E$。原文献的大小假设允许 $B = m(t+1)\eta$，其中 $\eta$ 是那里对额外行所用的界。

(a)–(e) 均不在本页中证明。

*行的比较 (The comparison of rows)。* 严格交错与整性给出 $x_i \ge y_i \ge x_{i+1}$，因为两个差都是大于 $-1/2$ 的整数。于是

$$R_i \ge \nu_{i+1} \quad (1 \le i < k). \tag{III.68}$$

特别地，前 $k$ 个核行中除第一个之外的每一行，在 $A_\rho^+$ 中都有自己的一行长度不小于它。

回忆 $h(v) = v\log v - v$（$v > 0$）且 $h(0) = 0$。对整数 $d \ge 0$，由对 $\log x$ 积分得 $h(d) \le \log(d!)$。长度为 $R$ 的一行上的钩至少为 $R, R-1, \ldots, 1$。因此 $\log H(A_\rho^+) \ge \sum_{i<k}\log(R_i!) \ge \sum_{i=2}^k h(\nu_i)$。每个剩余的核次数 $d$ 满足 $h(d) \le dL_a$（由 (e)，因为 $d \le B$），故

$$\sum_{\text{all kernel rows}} h(\nu_i) - \log H(A_\rho^+) \le h(\nu_1) + B L_a. \tag{III.69}$$

在寻常位置 $x_1 \le \Delta$ 且 $w+\Delta \le a\,r\mathrm{d}_E$。因此右端至多为 $(w+\Delta+B)L_a$。在指定位置 $x_1 = a_t$ 且 $w+a_t \le a\,r\mathrm{d}_E$。对 $h'(v) = \log v$ 积分给出 $h(a_t+W) \le h(a_t) + WL_a$，$a_t = 0$ 时亦然。于是右端至多为 $h(a_t) + (w+B)L_a$。这解释了每个指定位置处留下的那一个大的阶乘项。

*乘以周期的次数 (The degree that multiplies the period)。* 同样的比较也解释了周期项。在寻常位置 $0 \le x_k \le x_1 \le \Delta$。这里下界 $x_k \ge 0$ 是 (d) 中的假设；它不能由 $\nu_k \ge 0$ 推出，而没有它下面的界就不成立。在指定位置，内权满足 $0 \le y_{k-1} \le y_1 \le \Delta$，从而对 $1 < i < k$ 有 $0 \le x_i \le \Delta$；最后的端点是 $x_k = -b_t$，其中 $0 \le b_t \le W$，因为 $\nu_k \ge 0$。在指定位置记 $a_* = a_t$，否则 $a_* = 0$。对各行长求和给出

$$\left|\sum_{\text{all kernel rows}} \nu_i - kw - a_*\right| \le k(\varsigma+\Delta) + w + B. \tag{III.70}$$

于是乘以 $-\log\Omega_E$ 的次数，在指定位置为 $kw + a_t$，在寻常位置为 $kw$，直到所显示的误差。$kw$ 这部分只能通过周期的比较——本节末尾列表的第 (iii) 项——才能消去。这里没有任何东西把分块的周期与余体积中的周期等同起来。

*这证明了什么，假设了什么 (What this proves, and what it assumes)：* 由 (a)–(e) 它证明：前 $k$ 个核行中除第一个之外的每一行，都被 $A_\rho^+$ 中长度不小于它的一行所匹配；项 $\sum_i h(\nu_i)$ 超出 $\log H(A_\rho^+)$ 的量，在寻常位置至多为 $(w+\Delta+B)L_a$，在指定位置至多为 $h(a_t)+(w+B)L_a$；总次数为 $kw+a_*$，直到 $k(\varsigma+\Delta)+w+B$ 的误差。它假设 (o) 与 (a)–(e)，这些是关于构造权重的陈述，取自原文献而未在此证明。

**链末的配对 (The pairing at the end of the chain)。** 本段是条件性的：最后映射的形式、其水平因子以及最终泛函的形式是取自原文献的输入，下面会标记出来。这里秩从 $\Psi = \psi+1$ 降到 $\psi$，$\psi \ge 1$。链的最后一个映射从 $\Psi\times\Psi$ 矩阵上的权 $\lambda$ 多项式（空间 $W_{\lambda'}$，按上文 $W_\nu$ 的记号）到 $\psi\times\psi$ 矩阵上的权 $\sigma$ 多项式（空间 $W_{\sigma'}$）；$\mathcal{T}$ 是第二部分 §6.7 的水平。我们

<!-- p.77 -->

在一个位点处给出计算。设 $\lambda_1 \ge \cdots \ge \lambda_\Psi$ 与 $\sigma_1 \ge \cdots \ge \sigma_\psi$ 为整数权，满足 $\lambda_i \ge \sigma_i \ge \lambda_{i+1}$ 且 $\lambda_\Psi = \sigma_\psi$。减去它们共同的最末项，得到多项式次数 $\lambda'_i$、$\sigma'_i$。在上文所用的多项式空间中，把每个 Gauss 范数除以其相应最高多项式 $p_{\lambda'}$ 或 $p_{\sigma'}$ 的 Gauss 范数。令

$$a_i = \sigma_i - \lambda_{i+1}, \quad b_i = \lambda_i - \sigma_i, \quad d_0 = \sum_{i=1}^{\psi} a_i, \quad \ell = \sum_{i=1}^{\Psi}\lambda_i - \sum_{i=1}^{\psi}\sigma_i = \lambda_1 - d_0. \tag{III.71}$$

指数 $\ell$ 使用的是原来的整数权。

把变量矩阵写成其前 $\psi$ 行加上最后一行为 $(z_1,\ldots,z_\psi)$，并略去其最后一列，该列次数为零。令 $C$ 提取 $z_1^{b_1}\cdots z_\psi^{b_\psi}$ 的系数，并将其正交投影到目标权空间上。令 $D_i$ 为左上 $i$ 阶 $i\times i$ 子式，$D_i'$ 为该子式把第 $i$ 行替换为最后一行后所得。令

$$\xi = \prod_{i=1}^{\psi} D_i^{a_i}(D_i')^{b_i}, \qquad \kappa = \frac{\|\xi\|_G^2}{\|p_{\lambda'}\|_G^2}. \tag{III.72}$$

则 $C\xi = p_{\sigma'}$。事实上，指数 $b_\psi$ 迫使每个因子 $D_\psi'$ 使用 $z_\psi$。递降归纳迫使每个 $D_i'$ 贡献 $z_iD_{i-1}$，其中 $D_0 = 1$。剩余之积即 $p_{\sigma'}$。

下一个恒等式是 $C$ 的范数所需的：$C^*p_{\sigma'} = \xi/\kappa$。算子 $C$ 在前 $\psi$ 行上的酉替换下不变，其伴随亦然。这样的 intertwiner 在复可逆行替换下也不变：在酉群上求导并取复线性组合，因为斜 Hermite 矩阵张成 $\mathbb{C}$ 上所有矩阵。因此 $C^*p_{\sigma'}$ 在前 $\psi$ 行中的行次数为 $\sigma'_i$，并且在把它们中较早的一行加到较晚的一行之下不变。（这里指的是行，而 $W_\nu$ 的定义用的是列：这一步用到 $p_{\sigma'}$ 的行次数为 $\sigma'_i$，并在把较早的一行加到较晚的一行时不变，以及列的相应性质。）在定义域的权空间中，这样的多项式至多相差一个标量。事实上，在主子式非零处，这些行运算与允许的列运算把上 $\psi\times\psi$ 矩阵化为对角矩阵。在该切片上，行次数与列次数迫使单项式唯一，即 $\prod_i X_{ii}^{\sigma'_i}z_\psi^{b_\psi}$。由多项式恒等，唯一性推广到所有矩阵。多项式 $\xi$ 具有这些性质，与 $\xi$ 配对即给出所声称的标量。$p_{\sigma'}$ 的酉行平移张成目标。为看清这一点，任何非零的不变正交补都会在其对角环面权中含有一个字典序行次数最大的向量。把较早的一行加到较晚的一行会固定该向量，因为替换的每个非常数项都会提高该权。如上化简为对角矩阵，就把该向量等同于 $p_{\sigma'}$ 的一个倍数。它不可能落在补中。由等变性可得 $CC^* = 1/\kappa$ 在目标上成立。

*整性正规化是取自原文献的输入 (The integral normalisation is an input from the source)。* 那里映射为 $\vartheta\kappa C$（Lean：brStd，常数为 brConst），其中 $\vartheta$ 是如下非零整数。对每个 $i \le \psi$，取从 $\lambda_{i+1}$ 到 $\min(\lambda_i, \lambda_{i+1}+d_0)$ 的所有整数 $v$，略去 $\sigma_i$。把这些 $i$、$v$ 以及 $1 \le j \le \psi$ 上的 $v - i - (\sigma_j - j)$ 相乘。交错性给出，当 $i < j$ 时 $v - i > \sigma_j - j$，当 $i > j$ 时反向不等式成立。略去 $\sigma_i$ 在 $i = j$ 时排除了零。令 $\Gamma = \lambda_1 - \lambda_\Psi + \Psi$，$d_1 = \sum_{i=1}^{\psi}\min(\lambda_i - \lambda_{i+1}, d_0)$。每个因子的绝对值至多为 $\Gamma$，共有 $\psi d_1$ 个。原文献证明为整的，是转置映射 $\vartheta\kappa C^*$（Lean：BranchMap）；映射 $\vartheta\kappa C$ 本身可以有分母。映射与其伴随范数相同，故这里关于范数的陈述不受影响。由 $CC^* = 1/\kappa$，任一映射的平方范数为 $\vartheta^2\kappa$。

也可以用上面的 Gauss 计算来界定 $\kappa$。其比值中的两个多项式 $\xi$ 与 $p_{\lambda'}$ 具有相同的列次数，且当较早列的倍数加到较晚的列上时都不变。

<!-- p.78 -->

因此两者都落在 $W_{\lambda'}$ 中，$X = QR$ 的论证对两者都适用，它们的径向因子相消。仅列次数相同还不够。酉矩阵的每个子式绝对值至多为一。此外，Gauss 钩公式与径向矩给出

$$\kappa \le \left(\int_{U(\Psi)}|p_{\lambda'}(U)|^2\,dU\right)^{-1} = \frac{1}{H(\lambda')}\prod_{i=1}^{\Psi}\frac{(\lambda'_i+\Psi-i)!}{(\Psi-i)!} \le \prod_{i=1}^{\Psi}(\lambda'_i+\Psi-i) \le \Gamma^{\Psi(\Psi-1)/2}. \tag{III.73}$$

中间的界使用 $H(\lambda')$ 的行阶乘下界。

*水平因子取自原文献，不在此推导 (The level factor is taken from the source, not derived here)（Lean：brAt）。* 在水平 $\mathcal{T}$，该映射在正交坐标下带有额外的标量 $\varpi^{-\ell}$，其中 $|\varpi|^2 = \mathcal{T}$。于是其平方范数为 $\mathcal{T}^{-\ell}\vartheta^2\kappa$。独立位点处的因子相乘。取对数，完整的界为

$$-\sum_\rho \ell_\rho\log\mathcal{T} + \sum_\rho\left(2\psi d_{1,\rho} + \Psi(\Psi-1)/2\right)\log\Gamma_\rho. \tag{III.74}$$

最终泛函通过按格类的加权和把这些像与目标配对，权重为稳定化子阶数的倒数。它具有这种形式是取自原文献的输入。对此有限和用 Cauchy–Schwarz，恰好给出单位向量上平方配对的同一界。这里单位向量是按类编号的元组，在「对类求和」一段的加权类范数 $\sum_p w(p)\|f_p\|^2$ 下范数为一，其中 $w(p)$ 是稳定化子阶数的倒数；而平方配对是如下的平方绝对值：对各类 $p$ 求和，$w(p)$ 乘以 $f_p$ 的像与第二个元组第 $p$ 个元素的内积（Lean：sum_pair_le）。

*这证明了什么，假设了什么 (What this proves, and what it assumes)：* 它证明在正规化范数下 $CC^* = 1/\kappa$，从而 $\vartheta\kappa C$ 及其伴随的平方范数为 $\vartheta^2\kappa$；$|\vartheta| \le \Gamma^{\psi d_1}$ 且 $\kappa \le \Gamma^{\Psi(\Psi-1)/2}$；以及所显示的平方配对的界。它假设两个权以共同的最末项交错，构造的最后映射在水平因子之外就是 $\vartheta\kappa C$，该因子为 $\varpi^{-\ell}$，并且最终泛函是按类的加权和；它并未把实际的权代入 $\ell$ 与 $d_1$。

**与 Lean 证明的关系 (Relation to the Lean proof)。** 一个分块的估计，其常数为 $e^{1/2}(2n+2)^d\exp\left(\frac12\sum_i h(\nu_i)\right)$、因子为 $\Omega_\tau^{-n_\tau}$，正是最终定理所依赖的 Lean 开发中的陈述（blockBound_of_fockJet，连同 gaussianCoeffIntegral）；Lean 的陈述是针对范数的平方，这就是为什么周期以 $\Omega_\tau^{-n_\tau}$ 进入；带上来自对类求和的因子 $|I|/|J|$，它就成为单个提升的界。原文献通过对 $\mathbb{C}^d$ 上关于 Gauss 测度的积分来证明它；上面的证明改用球面。对 $m$ 个提升组成的链，原文献在每个阿基米德位点以这种方式界定每个映射的范数，把各界的相乘（复合的范数至多为各范数之积），并对各位点取对数的平均（chain_coupled_bound）。钩积与提升特征值的下界作为每个映射减去的一项进入这一装配：在原文献中，高度的界具有形式 $h_A + \sum_j(h_{B,j} - h_{X,j})$，其中 $h_{B,j}$ 来自分块估计，$h_{X,j}$ 来自特征值界。

**尚待写出者 (What remains to be written)。** 在 Lean 开发中，从这一估计过渡到 (6.5) 第一行的工作，是把下列进一步陈述装配起来（divClausesR_of），其中每一条都在该开发的别处得到证明。装配本身在 §III.7 中完成，那里证明了 (6.5) 的第一行可由一串此类陈述推出，并证明了关于周期的一条陈述。这些陈述本身不在本页中证明。在它们得到证明之前，(6.5) 的第一行仍只是被引用的陈述。

(i) *上文参考均方的输入 (I1)–(I5)：* 奇异模的整性（经典），曲线的共轭等频地遍历理想类，$\log A_\rho$ 在各类上的均值公式

<!-- p.79 -->

（类平均周期公式），参考截面作为张量幂的描述，以及 $\rho$ 处参考截面与 $\theta/\theta(0)$ 及其度量的等同。还有：映射链定义在一个包含 $M$ 的域上，且 $H_{\bar\rho} = H_\rho$；那里最后一步所用的关于 $v_{\mathrm{host}}$ 与 $L_{sc}$ 的两个不等式；以及常数 $S$ 中 $\beta$ 与 $c$ 的界。

(ii) *链末的配对，以及提升的特征值 (The pairing at the end of the chain, and the eigenvalues of a lift)。* 链末配对的范数以及逐行比较已在上文证明，以那里点名的输入为条件。尚余：最后映射的整性实现及其水平因子；把构造的实际权代入（代入配对的 $\ell$ 与 $d_1$，以及代入比较的输入 (o) 与 (a)–(e)）；以及，对提升特征值的下界，上文条件段中的假设 (E1)–(E7)：每个权位点处多项式的形式 (E1)；带所选检验函数的 Rallis 内积公式及其标量的形式 (E2)；参数条件 (E3)；质量界、正规化因子的界与形式次数估计 (E4)；局部参数界 (E5)；提升的形式 $S = PT$ 以及赫克分量的张成性 (E6)；以及在其余嵌入处的界 (E7)。

(iii) *周期 (The periods)：* $\log\Omega_\tau$ 在阿基米德位点上的平均是 §I.7 的常数 $\log\Omega_E$（这里相关的常数是 $\Omega_E$，不是椭圆 $\Omega$；两者相差因子 $r\mathrm{d}_E/\sqrt{d}$），并且同一常数出现在格的余体积中。这正是使用 Chowla–Selberg 公式之处，也是 $\log\Omega$ 的两次出现相消到一个小误差之处。

(iv) *局部指数界 (Local index bounds)*，在有限位点处，包括第二部分 §6.7 的项 $F_0$，它由可除性陈述（§I.7 的第 1 项）提供。

(v) *层间的过渡 (The passage between levels)*，以及类数与核的常数的界。

(vi) *构造的核与多项式是抽象设定的实例 (That the kernels and polynomials of the construction are instances of the abstract setting)：* 带 $v = r\mathrm{d}_E$ 的格假设、$S$ 的形式 (III.51)、$P$ 与一个替换的等同，以及每个映射具有相配范数的元组表示。

所得的不等式，用第二部分 §6.7 的记号，为

$$\mu_{CC} + h - F_0 \le \sum_{t\in T}\Big(m\big(a_t\log a_t - a_t - a_t\log\Omega_E\big) - a_t\log\mathcal{T}\Big) + C|T|aL_a + Cm(B_0+N_c)x^{2\varepsilon}, \tag{III.75}$$

其中 $a = xb$（并不假设各阶 $a_t$ 至多为 $a$；第二部分允许 $a_t$ 达到 $(x+1)b$），$L_a = \log(a\,r\mathrm{d}_E)$，$B_0 = 2n\,m\,b\,x^\varepsilon$，$N_c = |T_2|\,k\,b\,x^{2\varepsilon}/n^2$。（在 Lean 记录 RecNums.rhs 中，最后的因子是 $x^\varepsilon$ 乘一个常数，上面的形式更弱；最终的 Lean 陈述带有因子 $x^{C_{\mathrm{abs}}\varepsilon}$，其中 $C_{\mathrm{abs}}$ 是自由常数，上面的形式是 $C_{\mathrm{abs}} = 2$ 的情形。$N_c$ 的值就是 Lean 文件 DataArith.lean 中所固定的那个。）这里 $h$ 是配对映射高度的一个上界，$\mu_{CC}$ 是配对映射取值所在格的均斜率（在原文献中它是某个固定格的对偶），按平方范数的正规化，如第二部分 §6.7；$F_0$ 如第二部分 §6.7。除以 $|T|mb\delta/2$（其中 $\delta = |T_2|/n$）后，项 $C|T|aL_a$ 给出 (M) 的误差 $x/m$，含 $B_0$ 的项给出 $m$，含 $N_c$ 的项给出 $k/n^2$（各自相差一个因子 $x^{O(\varepsilon)}$）；第四个误差 $xm/k$ 并非来自这个不等式。
