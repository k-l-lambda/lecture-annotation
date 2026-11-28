# 1. 零点迫使了什么（What a zero forces）



<!-- p.26 -->

对于 $\operatorname{Re}s>1$，逐项积分给出

$$F(s) = \int_1^\infty G(x)x^{-s-1}\,dx = -\frac{\zeta'(s)}{s(s-1)\zeta(s)} - \frac{1}{(s-1)^2} + \frac{1+\gamma}{s-1}. \tag{II.1}$$

确实，$(x/n-1)_+$ 的变换是 $n^{-s}/[s(s-1)]$，其中 $v_+ = \max(v,0)$。$\zeta$ 在 $1$ 处的 Laurent 展开把主项部分中的两个项都消掉了。临界带中一个重数为 $\nu$ 的零点 $\rho$ 使 $F$ 得到留数 $-\nu/[\rho(\rho-1)]$ 的单极点。$s=0$ 处的极点和平凡零点 $-2,-4,\dots$ 都位于所用的半平面 $\operatorname{Re}s>\theta$ 之外。临界带中的极点不是实数，因为交错 zeta 级数在 $0<\sigma<1$ 时给出 $\zeta(\sigma)<0$。

对每个大 $x$ 都成立的界会使 Landau 的通常振荡论证成立。而我们只知道在某些区间上的界。为了利用这样一个区间，我们把变换微分许多次。它的新权重集中在该区间上，而邻近的极点迫使大的导数值。

**引理（区间上的单侧判别；§I.1）(Lemma (the one-sided criterion on intervals; §I.1))** 设 $0<\theta<1$。若对任意足够大的 $Y$，$G(x)\le x^\theta$ 都在 $[Y,Y^3/2]$ 上成立，则 $\zeta$ 在 $\operatorname{Re}s>\theta$ 中没有零点。

记 $u=\log x$、$g(u)=G(e^u)$，并对每个整数 $j\ge 0$ 令 $A_j(s)=(-1)^jF^{(j)}(s)/j!$ 表示第 $j$ 个带符号的 Taylor 系数。令 $\eta = \max(0.8e^{0.2}, 1.2e^{-0.2}) = 0.9825\dots$，且 $c=0.008$，它小于 $\log((1+\eta)/(2\eta)) = 0.00887\dots$；这些都是绝对常数。固定 $\sigma>2$，使 $(\sigma-\theta)/(\sigma-2)\le e^c$。在这些常数高于此界的情形下，该式对 $\sigma\ge 252$ 以及每个 $\theta\in(0,1)$ 都成立。对 Mellin 积分求导给出

$$A_j(\sigma+it) = \int_0^\infty g(u)e^{-itu}K_j(u)\,du, \qquad K_j(u) = u^j e^{-\sigma u}/j!. \tag{II.2}$$





<!-- p.27 -->

在满足引理之界的每个区间上，取 $U=\log Y$，并选取最接近 $\frac{7}{5}(\sigma-2)U$ 的 $j$。于是

$$|A_j(\sigma+it)| + A_j(\sigma) \le 2\int_0^\infty \max(g(u),0)K_j(u)\,du \ll (\sigma-\theta)^{-j}, \tag{1.1}$$

对实 $t$ 一致成立。第一个不等式来自三角不等式以及 $|g|+g = 2\max(g,0)$。在 $[U,3U/2]$ 上对 $e^{\theta u}K_j(u)$ 积分。

在窗口之外，利用 $|g(u)|\ll e^{2u}$，由 Chebyshev 的部分求和给出 $\sum_{n\le x}\Lambda(n)\ll x$，于是 $\sum_{n\le x}\Lambda(n)/n\ll\log x$，从而对 $x\ge 2$ 有 $|G(x)|\ll x\log x$。密度正比于 $u^je^{-(\sigma-2)u}$，集中在 $j/(\sigma-2)\sim 5U/4$ 附近。

**断言 (Claim)** 对大的 $U$ 以及接近 $\frac{7}{5}(\sigma-2)U$ 的 $j$，$\int_0^\infty u^je^{-(\sigma-2)u}\,du$ 落在 $[U,3U/2]$ 之外的部分最多是整体的 $C_0e^{-cj}$ 倍，其中 $C_0$ 与 $U$ 无关。确实，令 $v=(\sigma-2)u/j$ 后，密度正比于 $(ve^{1-v})^j$，而窗口变成 $v$ 中的一个区间，其端点当 $U\to\infty$ 时趋于 $4/5$ 与 $6/5$。函数 $ve^{1-v}$ 在 $v=1$ 处有唯一最大值。在窗口之外它被一个趋于 $\eta$ 的数 $\eta'<1$ 所界（当 $U\to\infty$ 时 $\eta'\to\eta$），因此尾部积分最多为 $\eta'^{j-1}\int_0^\infty ve^{1-v}\,dv$。围绕 $1$ 的固定小区间至少有 $(1+\eta')/2$ 的密度。于是该区间之外的分数为 $O((2\eta'/(1+\eta'))^j)$，当 $U$ 大时它是 $O(e^{-cj})$，因为 $c<\log((1+\eta)/(2\eta))$。因此尾部为 $O(e^{-cj}(\sigma-2)^{-j-1}) = O((\sigma-\theta)^{-j})$，这是由 $\sigma$ 的选取（沿某个序列 $j\to\infty$）以及 (1.1) 得到的。

现在假设有一个极点位于 $\theta$ 的右侧。令 $R$ 为 $\sigma-\theta$ 与从 $\sigma$ 到 $\operatorname{Re}s>0$ 中最近极点之距离这两者中的较小者。某个极点到直线 $\operatorname{Re}s=\sigma$ 的水平距离严格小于 $R$。若 $R=\sigma-\theta$，则由假设可推出结论。否则取距离 $\sigma$ 最近的极点并利用其非零虚部。令 $t_0=\operatorname{Im}\rho$ 为该极点 $\rho$ 的虚部；则最接近 $\sigma+it_0$ 的极点距离小于 $R$。只有有限多个极点落在 $R+1$ 之内，而每对极点都距直线 $\operatorname{Re}s=\sigma$ 的某一点等距（两点都在其左侧）。因此当 $t$ 接近 $t_0$ 时可以取到 $z=\sigma+it$ 具有唯一最近极点，且距离 $d<R$。

取 $d<r<R$，使以 $z$ 为心、半径 $r$ 的圆盘只包含该极点。减去主项部分并应用 Cauchy 估计，得到 $|A_j(z)|\ge c_1d^{-j} - O(r^{-j})$，其中 $c_1>0$（主项部分 $c/(s-\rho)$ 对 $A_j(z)$ 恰好贡献 $c(z-\rho)^{-j-1}$）。在实心 $\sigma$ 处同样的估计给出 $|A_j(\sigma)|\ll r^{-j}$。这与 (1.1) 对大的 $j$ 矛盾，因为 $d<r<\sigma-\theta$。此证明只用到两个有界圆盘内的极点。Lean 证明 [1] 通过一条略有不同的路线得到同一陈述。
