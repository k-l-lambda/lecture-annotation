# I.2 切比雪夫的方法，以及它在何处停滞（Chebyshev's method, and where it stalls）



<!-- p.5 -->

**方法 (The method).** 令 $N = \binom{2n}{n}$。每个满足 $n < p \le 2n$ 的素数 $p$ 整除 $(2n)!$ 而不整除 $(n!)^2$，所以它整除 $N$。又 $N \le (1+1)^{2n} = 4^n$。被互不相同的素数整除的正整数至少是它们的乘积，所以

$$\sum_{n < p \le 2n} \log p \le \log N \le 2n\log 2. \tag{I.5}$$

一般地：若 $\Delta$ 是一个非零整数，且对某个集合中的每个素数 $p$，$p^{\varepsilon_p}$ 整除 $\Delta$，则

$$\sum_p \varepsilon_p \log p \le \log|\Delta|. \tag{I.6}$$

整除性是关于每个素数各自的一个陈述；大小是关于实数的一个陈述。不等式 (I.6) 是桥，而且它总是指向同一个方向：它从*上方*界定素数。由第一步，那正是我们所需的方向。这是 Stepanov 计带重数零点的算术类比；见第二部分 §2。





<!-- p.6 -->

**最好的古典整数 (The best classical integer).** 对 $\Delta = n!$ 两边都精确已知。Legendre 公式 [Leg08] 说 $p$ 在 $n!$ 中的指数是 $\sum_{h\ge1} \lfloor n/p^h \rfloor$。因此

$$\log n! = \sum_{r \le n} \Lambda(r)\left\lfloor \frac{n}{r} \right\rfloor. \tag{I.7}$$

由 Stirling 公式，左边是 $n\log n - n + O(\log n)$。如果没有下取整，右边会是 $n\sum_{r\le n}\Lambda(r)/r$，即 $S(n) + \psi(n)$：本质上就是我们的统计量。

**在哪里停滞 (Where it stalls).** 下取整就在那里。写 $\lfloor n/r \rfloor = n/r - \{n/r\}$，则小数部分贡献 $\sum_{r\le n}\Lambda(r)\{n/r\}$，其大小为 $n$：与左边的 $-n$ 项一样大。关于 $\psi(n) - n$ 的一切信息都藏在小数部分里，而 (I.7) 无法把它分离出来。这就是为何切比雪夫的方法只给出 $c_1 n \le \psi(n) \le c_2 n$ 而别无更多。

**需要什么 (What would be needed).** 一个非零"整数" $\Delta$，使得：

(W1) $p^k$ 在 $\Delta$ 中的指数是 $p^k$ 的一个*光滑*函数，像斜坡 $(x/p^k - 1)_+$ 那样，没有下取整函数，或者其舍入可以忽略；

(W2) $\log|\Delta|$ 已知，其误差远小于它的线性项，事实上小一个约 $x^{-1/2}$ 的因子，其中 $x$ 是检验素数所用的尺度（§I.1）；

(W3) 出现的素数是全部素数，或者是某个我们能联系到全部素数的素数集合。

证明的其余部分构造这样一个对象。没有单个整数能同时做到这三点；最终的对象是格之间的一个线性映射，而 (I.6) 变成格指数与映射范数之间的一个不等式。
