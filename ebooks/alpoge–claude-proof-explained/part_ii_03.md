# 3. 归约到单个素数求和（The reduction to one prime sum）



<!-- p.29 -->

对奇素数 $D$，令 $\chi_D(r)$ 在 $D\mid r$ 时为 $0$，当 $r$ 是非零二次剩余模 $D$ 时为 $1$，否则为 $-1$。对非主 Dirichlet 特征 $\chi$ 令

$$c_\chi = \frac{L'}{L}(1,\chi), \qquad G_\chi(x) = \sum_{r\le x}\Lambda(r)\chi(r)(x/r-1) + c_\chi x. \tag{II.6}$$

Dirichlet 特征是从模某整数的可逆类到非零复数群的同态，并以零延拓到其他类。若它在可逆类上取到不为 $1$ 的值，则称其非主。函数 $L(s,\chi)$ 是 $\sum_{r\ge 1}\chi(r)r^{-s}$ 在 $\operatorname{Re}s>1$ 之外的延拓，而撇号表示对 $s$ 求导。

对不同奇素数 $q,d$，记 $\eta=\chi_q\chi_d$ 为逐点乘积。考虑单个素数求和

$$S_{q,d}(x) = \sum_{r\le x}\Lambda(r)(1+\chi_q(r))(1-\chi_d(r))(x/r-1). \tag{II.7}$$

远离 $q,d$ 时，平滑之前 $\Lambda(r)$ 的系数，当 $r$ 是模 $q$ 的二次剩余且是模 $d$ 的非剩余时为 $4$，否则为零。把两个因子展开得到的确切恒等式为

$$\begin{aligned} R_{q,d}(x) &= S_{q,d}(x) - x\log x + (1+\gamma+c_{\chi_q}-c_{\chi_d}-c_\eta)x \\ &= G(x) + G_{\chi_q}(x) - G_{\chi_d}(x) - G_\eta(x). \end{aligned} \tag{II.8}$$

于是 $R_{q,d}$ 的单侧界与三个二次特征和式的绝对界就足够了。

**归约 (The reduction)** 固定 $0<\varepsilon<1/52$。根据第三部分的定理 III.1.1 与 III.2.1，对每个足够大的 $Y$ 都存在满足 $q\equiv 3 \bmod 8$、$d\equiv 7 \bmod 16$ 且 $q\mid d+1$ 的素数 $q,d$，使得下列陈述 2（等价于估计 B）以及公式 (5.6)（估计 C）在 $Y\le x\le Y^{3/2}$ 时成立。陈述 1（等价于估计 A）随后由第 4 节与第 5 节、从主不等式 (M) 连同估计 B 与 C 推出。

**1. 剩余和 (The residue sum)** 存在依赖于 $x$ 的正整数 $m,k,n$，使得

$$R_{q,d}(x) \le C_\varepsilon x^{C\varepsilon}\left(\frac{x}{m}+\frac{xm}{k}+m+\frac{k}{n^2}\right). \tag{A}$$

这里 $C$ 是绝对的，而 $C_\varepsilon$ 只依赖于 $\varepsilon$。各阶分别为 $m=x^{1/2+O(\varepsilon)}$、$k=x^{9/2+O(\varepsilon)}$、$n=x^{2+O(\varepsilon)}$。第 4 与第 5 节从 (M) 推出这些。

**2. 三个扭结 (The three twists)** 对 $\chi=\chi_q,\chi_d,\eta$，选取给出 $|G_\chi(x)|\le x^{1/2+\varepsilon}$。要看出所估计的是什么，置 $\Psi_\chi(t)=\sum_{r\le t}\Lambda(r)\chi(r)$。分部求和与 $\sum_{r\ge 1}\Lambda(r)\chi(r)/r=-c_\chi$ 给出

$$G_\chi(x) = -x\int_x^\infty\Psi_\chi(t)\,\frac{dt}{t^2}. \tag{II.9}$$

这里的收敛性来自固定非主特征下的素数定理。该证明以均方估计界定坏选择的所占比例，先对 $q$、再对 $d$，对每个好的 $q$；这在整段区间上给出一个公共对。它写在第三部分 §III.1 中，指数为 $\frac{1}{2}+\frac{\varepsilon}{2}$；Lean 证明见 [9, 10, 29]。

**结论 (Conclusion)** 在所述的各阶下，项 $x/m$ 与 $m$ 在 $\sqrt{x}$ 处平衡，且 $k/n^2=x^{1/2+O(\varepsilon)}$ 而 $xm/k$ 更小。由以上恒等式，对某个绝对 $C'$，在这些区间上有 $G(x)\le C'_\varepsilon x^{1/2+\varepsilon}$。给定 $1/2<\theta<1$，取 $\varepsilon$ 使 $1/2+C'\varepsilon<\theta$。则在所有足够大的所选区间上有 $G(x)\le x^\theta$。第 1 节排除了 $\theta$ 右侧的每个零点。取 $\theta$ 从 $1$ 减小到 $1/2$，并利用函数方程中的对称性 $\rho\mapsto 1-\rho$，便由 (M) 及估计 B、C 证明了黎曼猜想 (Riemann hypothesis)。[1, 6, 12]
