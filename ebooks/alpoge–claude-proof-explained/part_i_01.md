# I.1 从零点到素数之和（From zeros to a sum over primes）



<!-- p.4 -->

**统计量 (The statistic).** 若 $n = p^h$ 是素数幂则令 $\Lambda(n) = \log p$，否则为 $0$。定义

$$S(x) = \sum_{n \le x} \Lambda(n)\left(\frac{x}{n} - 1\right), \qquad G(x) = S(x) - x\log x + (1+\gamma)x, \tag{I.2}$$

其中 $\gamma$ 是欧拉常数。等价地 $S(x) = \sum_n \Lambda(n)(x/n - 1)_+$，其中 $v_+ = \max(v, 0)$：有了正部之后，和号下的条件 $n \le x$ 便可省略。与切比雪夫的 $\psi(x) = \sum_{n \le x} \Lambda(n)$ 相比，和 $S$ 以*斜坡 (ramp)* $(x/n - 1)_+$ 作为 $n$ 的权重：作为 $n$ 的函数它在 $n$ 小时大，递减，在 $n = x$ 处取 $0$，并在 $n > x$ 时为 $0$。又 $S(x) = x \int_1^x \psi(t)\,dt/t^2$。被减去的两项是 $S$ 的主项，所以 $G$ 是一个余项。

**为什么用这个统计量 (Why this statistic).** 斜坡的 Mellin 变换很简单：对 $\operatorname{Re}s > 1$ 有 $\int_1^\infty (x/n - 1)_+ x^{-s-1}\,dx = n^{-s}/(s(s-1))$。用权重 $\Lambda(n)$ 对 $n$ 求和，

$$F(s) = \int_1^\infty G(x)\,x^{-s-1}\,dx = -\frac{\zeta'(s)}{\zeta(s)}\cdot\frac{1}{s(s-1)} - \frac{1}{(s-1)^2} + \frac{1+\gamma}{s-1}. \tag{I.3}$$

最后两项抵消了 $s = 1$ 处的极点（其主部的两项）。剩下的是 $F$ 在 $\zeta$ 的零点 $\rho$ 处的单极点，在单零点处的留数为 $-1/(\rho(\rho-1))$，以及 $s = 0$ 处的一个极点。（平凡零点 $-2, -4, \dots$ 也给出极点；它们产生下面的 $O(x^{-2})$ 项。）在逆变换中平移围道就得到显式公式（与 [Dav00, Ch. 17] 比较）

$$G(x) = \log 2\pi - \sum_\rho \frac{x^\rho}{\rho(\rho-1)} + O(x^{-2}), \tag{I.4}$$

和跑过非平凡零点。它绝对收敛，因为有因子 $\rho(\rho-1)$；这正是光滑化带来的好处。有 $\sum_\rho \frac{1}{\rho(\rho-1)} = 2 + \gamma - \log 4\pi = 0.0461\dots$。若每个零点的实部都是 $\tfrac12$ 则 $|\rho(\rho-1)| = \rho(1-\rho)$，因此对大的 $x$ 有 $|G(x) - \log 2\pi| \le 0.0462\sqrt{x}$。实部 $\beta > \tfrac12$ 的零点会贡献一个大小为 $x^\beta$ 的项。





<!-- p.5 -->

*对真实素数的一个健全性检查.* 对直到 $2\cdot 10^6$ 的素数幂求和给出 $G(10^4) = 1.749$、$G(10^5) = 3.671$、$G(10^6) = 11.040$、$G(2\cdot 10^6) = -12.268$，可与 $\log 2\pi = 1.838$ 和 $0.0462\sqrt{10^6} = 46.2$ 相比较。

**单边就够了 (One side is enough).** 一个不在线上的零点的各项与其复共轭的各项合起来构成 $x$ 的一个实函数，它振荡且取两种符号。因此人们预期实部为 $\beta$ 的零点会使 $G(x)$ 在某些任意大的 $x$ 处超过 $+cx^\beta$。于是 $G$ 的一个*上*界就应当足以排除它。上界足够这一点由一个关于单向函数 Mellin 变换的 Landau 定理推出 [Lan05]；见 [MV07, §15.1]。

**引理 (Lemma, one-sided criterion).** *设 $0 < \theta < 1$。若对所有大的 $x$ 都有 $G(x) \le x^\theta$，则对 $\operatorname{Re}s > \theta$ 有 $\zeta(s) \ne 0$。*

*证明.* 积分 $H(s) = \int_1^\infty (x^\theta - G(x))\,x^{-s-1}\,dx$ 等于 $1/(s-\theta) - F(s)$，并且对大 $x$ 其被积函数非负。Landau 定理说一个最终非负函数的 Mellin 变换在其收敛横坐标的实点处有奇点。但由 (I.3)，函数 $H$ 在每个实 $s > \theta$ 处正则：$F$ 在 $s > 0$ 中仅有的实奇点会来自 $\zeta$ 在 $(0, 1)$ 中的实零点，而这样的零点不存在。因此横坐标至多为 $\theta$，积分对 $\operatorname{Re}s > \theta$ 收敛，$F$ 在该处全纯。$\zeta$ 在那半平面中的零点会是 $F$ 的极点。$\square$

下面的算术论证只在某些长区间内为 $x$ 产生上界。该引理经得起这一削弱。

**引理 (Lemma, the same, on intervals).** *设 $0 < \theta < 1$。若存在任意大的 $Y$，使得对所有 $x \in [Y, Y^{3/2}]$ 都有 $G(x) \le x^\theta$，则对 $\operatorname{Re}s > \theta$ 有 $\zeta(s) \ne 0$。*

证明用一个对 $F$ 的高阶导数的估计来取代 Landau 定理，这类估计一次只看一个区间；它只有一页，完整给出于第二部分 §1。

**第一步的结论 (Conclusion of step 1).** 要证明黎曼猜想，只需证明：对每个 $\varepsilon > 0$，存在任意大的 $Y$，使得在整个 $[Y, Y^{3/2}]$ 上都有 $G(x) \le x^{1/2+\varepsilon}$。（零点成对出现 $\rho$、$1-\rho$，所以直线右边没有零点就意味着左边也没有。）*从现在起，目标是一个素数之和的上界。*
