# 4. 主不等式 (M)（The main inequality (M)）



<!-- p.30 -->

## 4.1 数哪些素数幂？（Which prime powers are counted?）

固定一个区间以及如第 3 节中的素数 $q,d$。对奇素数幂 $r=p^h$（$p\ne q$），给它贴两个标签。第一个是行 $v(r)=(1+\chi_q(r))/2$，当 $r$ 是模 $q$ 的非零二次剩余时等于 $1$，否则为 $0$。第二个，选取 $n=2^e$，尺度为 $x^{2+8\varepsilon}\le n\le 2x^{2+8\varepsilon}$，并令 $N=4n$。写 $[r]=\{r,-r\}\bmod N$。这 $n$ 对奇剩余在乘法下构成群 $H$。它的元素将标记各列。固定选取 $t\in H$，把 $r$ 放入列 $t[r]$。

在 $r=p^h$ 处的系数（在插入权重之前）为

$$c(r) = (1-\chi_d(r))\log p. \tag{II.10}$$

若 $p\ne d$，则对模 $d$ 的非剩余奇素数幂它等于 $2\log p$，否则为零。当 $p=d$ 时对每个素数幂都是 $\log d$。两个被略去的素数 $2,q$ 有 $\chi_d(2)=\chi_d(q)=1$。确实 $d\equiv 7 \bmod 8$ 给出第一个恒等式。对第二个，$q\equiv 3 \bmod 4$ 且 $d\equiv -1 \bmod q$，因此二次互反给出 $(q/d)=-(d/q)=-(-1/q)=1$。于是 $c(r)$ 在 $2$ 与 $q$ 的每个素数幂处都为零；略去这些素数不会改变任何东西。

**一张小到可以写出的表 (A table small enough to write out)** 取 $q=3$、$d=23$、$N=16$、$t=[1]$。四列为 $[1],[3],[5],[7]$。例如 $[3]^2=[9]=[7]$ 且 $[3]^5=[5]$。模 $23$ 的非零二次剩余为 $1,2,3,4,6,8,9,12,13,16,18$。在下表的每个格子中，是系数非零、不超过 $61$ 的素数。破折号表示该范围内此格为空。

$$\begin{array}{c|cccc} v\backslash s & [1] & [3] & [5] & [7]\\ \hline 0 & 17 & - & 5,11,53 & 23\\ 1 & - & 19,61 & 37,43 & 7 \end{array} \tag{II.11}$$

在素数中，每格内的密度为 $1/16$，如第 5 节所示。要放置 $11$，注意 $11\equiv 2 \bmod 3$ 且 $[11]=[5]$。要放置更高的幂，对该幂重复两个检验。素数 $7$ 落入 $(1,[7])$ 且系数为 $2\log 7$。它的平方消失，因为 $\chi_{23}(7^2)=1$。它的立方具有与 $7$ 相同的行与列。在例外素数 $23$ 处，它的一次幂落入 $(0,[7])$，其平方落入 $(1,[1])$，两者系数均为 $\log 23$。这个例子只说明第 5 节的恒等式，它们对任意正权重都成立；它的参数不满足 (M) 的条件。





<!-- p.31 -->

## 4.2 权重如何决定一个截断（How a weight determines a cutoff）

令 $b=\exp(x^\varepsilon)$。构造给出 $H$ 的非空子集 $T,T_2$、一个整数 $a_t>0$ 对每个 $t\in T$ 满足 $|a_t/b-x|\le 1$，以及 $m$ 个初阶为 $k$ 的映射（6.2 节的 theta 提升链）；$m$ 与 $k$ 就是 (A) 中的参数。记 $|S|$ 为有限集 $S$ 的基数，$\delta=|T_2|/n$。对每个平移 $u\in H$ 与映射 $1\le j\le m$，有 $2n$ 个正权重 $w_{u,j}(v,s)$。在构造中它们是整数。被区分出的格子 (distinguished cells) 是 $(1,s)$ 且 $s\in uT_2$。它们的权重满足 $b\le w_{u,j}(1,s)\le b+O(b/(nx^2))$。在其他每个格子，比值 $a_t/w_{u,j}(v,s)$ 至少为 $\exp(x^{\varepsilon/3})/3$。因此同一张表在两个明显不同的尺度上检验素数。

固定 $u,t,j$，写 $a=a_t$、$w=w_{u,j}$。格 $i$ 中的每个素数幂 $r$ 贡献

$$c(r)(a/r-w_i)_+ = c(r)w_i(a/(rw_i)-1)_+, \qquad z_+ = \max(z,0). \tag{II.12}$$

贡献在 $r=a/w_i$ 处终止。把所有格子相加给出有限和

$$P_{u,t,j} = \sum_{\substack{p\ \text{奇素数}\\ p\ne q}}\ \sum_{h\ge 1}(1-\chi_d(p^h))\log p\,\bigl(a_t/p^h - w_{u,j}(v(p^h),t[p^h])\bigr)_+. \tag{4.1}$$

在上面的运行例子中取 $T=T_2=\{[1]\}$，一张表，$x=1000$，$b=10$，$a=10000$，$u=[1]$。这里 $\delta=1/4$。权重与截断按上面相同的列顺序为

$$\begin{array}{ccccc} w_i & [1] & [3] & [5] & [7]\\ \hline 0 & 0.05 & 0.05 & 0.05 & 0.05\\ 1 & 10 & 0.05 & 0.05 & 0.05 \end{array} \qquad \begin{array}{ccccc} a/w_i & [1] & [3] & [5] & [7]\\ \hline 0 & 200000 & 200000 & 200000 & 200000\\ 1 & 1000 & 200000 & 200000 & 200000 \end{array} \tag{II.13}$$

例如 $7$ 贡献 $2\log 7\,(10000/7-0.05)$，而 $23^2=529$ 贡献 $\log 23\,(10000/529-10)$。平移 $u=[7]$ 把第 $1$ 行中的权重 $10$ 移到列 $[7]$。现在被减去的权重在第 $1$ 行为 $10$，在 $529$ 处为 $0.05$。

对于一次可复现的有限计算，跑遍素数 $p\le 200000$ 及其相继的幂 $p,p^2,\dots\le 200000$。去掉 $2,3$，按上面的方式计算系数与格子，并加上其正部。这给出 $P_{[1],t,1}=95461.6156$，精确到四位小数。把第 5 节中的项换一种顺序分组会得到同一个数。





<!-- p.32 -->

## 4.3 算术构造必须证明什么（What the arithmetic construction must prove）

从 (4.1) 中要减去的量是

$$\langle\log w\rangle = \frac{1}{2n}\sum_i\log w_i, \qquad M_{u,t,j} = a_t(\log a_t - 1 - \gamma + c_{\chi_d} - \langle\log w\rangle). \tag{4.2}$$

第 5 节用通常的素数和逐项导出它。第 6 节解释对映射做算术估计为何给出同一表达式。与 $a_t$ 中线性的项相匹配是本质的。

每个平移有七个等于 $0.05$ 的权重和一个等于 $10$ 的权重。代入 (4.2) 给出

$$\begin{aligned} M = 10000\bigl(&\log 10000 - 1 - \gamma - 0.422120948038\dots \\ &- (\log 10 + 7\log 0.05)/8\bigr) = 95444.4636\dots. \end{aligned} \tag{II.14}$$

对 $u=[1]$，超额为 $17.1520$，精确到四位小数。其他三个超额为 $368.2081$、$-129.2546$ 与 $-204.6531$，均值为 $12.8631$。(M) 界定了它们对 $u$ 的平均、对标签 $t$ 求和、再对映射 $j$ 求和。

**主不等式 (M) (The main inequality (M))** 在所选的区间上，源用 $\delta\ge x^{-\varepsilon}$、$|T|/n\ge x^{-\varepsilon/8}/2$ 以及一个上误差 $\mathcal{E}\ge 0$ 构造了上述数据。（集合 $T_2,T$ 及这些密度在第三部分 §III.3 中构造。其余数据是引用的。）以 $B=|T|mb\delta/2$，它证明

$$\frac{1}{n}\sum_{u\in H}\sum_{t\in T}\sum_{j=1}^{m}(P_{u,t,j}-M_{u,t,j}) \le \mathcal{E}, \qquad \frac{\mathcal{E}}{B}\le x^{C\varepsilon}\left(\frac{x}{m}+\frac{xm}{k}+m+\frac{k}{n^2}\right). \tag{M}$$

这里 $C$ 是绝对的，且该不等式对 $x\ge x_0(\varepsilon)$ 断言。第一个不等式比较整的可除性与复的尺度。要得到第二个中的幂次，置 $h=|T|$、$h_2=|T_2|$，并令 $a_E$ 是源中的聚合尺度，$0\le a_E\le 2xb$。在 [6] 中陈述的一个未归一化误差估计（一个平行表述；见第三部分开头）为

$$\mathcal{E} \le x^{C\varepsilon}\left[ha_E(1+m^2/k) + m\left(2nmbx^\varepsilon + \frac{h_2kbx^\varepsilon}{n(nx^{-\varepsilon})}\right)\right] \tag{II.15}$$

其中 $C$ 绝对。于是 (M) 中 $\mathcal{E}/B$ 的界取自档案中最终定理并不以那种形式依赖的一个陈述（见第三部分开头）。除以 $B=hmb\delta/2$ 分别界定三个括号中的贡献

$$\frac{4}{\delta}\left(\frac{x}{m}+\frac{xm}{k}\right), \qquad \frac{4n}{h\delta}mx^\varepsilon, \qquad \frac{2}{h}\frac{k}{n^2}x^\varepsilon. \tag{II.16}$$

这里 $h_2=n\delta$。对 $n/h$ 与 $1/\delta$ 的界给出 (M)。此计算解释了重数为何重要。可除性中一次产生的代价，除以之后给出 $x/m$ 的代价，而格比较则产生 $m$ 阶的代价。二者的平衡发生在 $\sqrt{x}$ 处。[3, 5, 6]
