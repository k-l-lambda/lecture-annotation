# I.11 文献说明（Notes on the literature）



<!-- p.22 -->

本文解释一个属于 Alpöge 与 Claude 的论证 [Alp26]。除此之外，它还用到或引用了许多数学家的结果。本节说明是哪些，以及用在哪里。应当区分两类使用。

## (a) 本文所给证明中使用的已发表结果（(a) Published results used in the proofs given in this paper）

- *Chebyshev 方法*（§I.0，§I.2）：Chebyshev [Che52]；带中间二项式系数的形式归功于 Erdős [Erd32]。$n!$ 中素数的指数归功于 Legendre [Leg08]。教科书叙述：[Apo70, 第 4 章]，[Dav00, 第 7 章]。

- *Landau 定理*，关于定号函数的 Mellin 变换（或 Dirichlet 级数）（§I.1）：Landau [Lan05]；见 [MV07, §15.1]。区间上的版本（第 II 部分，§1）在本文中完整证明，沿用 Lean 开发。

- *显式公式*以及值 $\sum_\rho \frac{1}{\rho(1-\rho)} = 2 + \gamma - \log 4\pi$（§I.1）：von Mangoldt；见 [Dav00, 第 12 与 17 章]。在显式公式中使用正性可追溯到 Weil [Wei52]。

- *算术级数中的素数定理*（对固定模）以及*级数中的 Mertens 定理*（§I.4.2，§I.6；第 II 部分，§5）：de la Vallée Poussin；见 [Dav00, 第 20 与 22 章]，[MV07, 第 11 章]。

- *第 III 部分用到的关于 Dirichlet $L$-函数的定理。* 对估计 B（§III.1）：至多有一个例外零点的无零点区域，Landau 与 Page [Pag35]，[Dav00, 第 14 章]；大模算术级数中的素数，Thorner 与 Zaman [TZ21]，在 Linnik 与 Gallagher [Gal70]、[Bom87] 之后；一个零点密度估计，Montgomery [Mon71]；Landau 对 $L'/L$ 在





<!-- p.23 -->

无零点区域中的界，[Tru86]，[MV07]。对估计 C（§III.2）：无零点区域、窗口内零点的计数以及截断显式公式，[Dav00, 第 14, 16, 19 章]，[MV07, 第 11, 12 章]。这些是被引用的，而非被证明的。关于辅助素数的均值是从算术级数中的素数而非从大筛法得到的；比较 [Bom65]，[DH66]，[HB95]。

- *不含三项等差数列的集合*（§I.9，步骤 11 与 19；第 III 部分，§III.3）：Behrend [Beh46]。该构造在 §III.3 中连同证明一起完成。

- *Stepanov 方法*（§I.2，§I.7；第 II 部分，§2），作为带重数计数的模型：Stepanov [Ste69]；见 Bombieri [Bom74]。

- *双纽线函数及其算术*（§I.3）：Hurwitz [Hur99]。*具有复乘法的形式群*，它们解释了惰性素数处的指数 $a\,p/(p^2 - 1)$：Lubin 与 Tate [LT65]，Honda [Hon70]。约化恰好在惰性素数处是这种类型：Deuring [Deu41]。§I.4.1 中格和的代数性：比较 Damerell [Dam70]。

- *多项式上的高斯内积*，$\||z^a|^2\| = a!$（§I.4.2；第 II 部分，§6.5）：Fock 空间，或 Bargmann 空间 [Bau61]。

- Hadamard 不等式、中国剩余定理与 Cauchy–Schwarz 不等式在第 II 部分，§6 中被使用，不再另行引用。

**(b) 被引用陈述背后的结果。** 标有 [quoted] 的陈述在 Lean 开发中被证明，后者包含其所需定理的自有证明。其背后的数学有以下来源。我们为经典陈述引用它们；我们未将形式化的陈述与已发表的陈述作详细比较。

- *作为核的 theta 级数* 以及支配它们的表示（§I.4.1，§I.7）：Weil [Wei64]；一对群上形式之间的对应：Howe [How79]。*翘翘板恒等式*：Kudla [Kud84]。theta 提升的*内积公式*：Rallis [Ral87]。*Bessel 周期* 以及它们所出现的限制问题：Gan、Gross 与 Prasad [GGP12]。

- *周期公式*（§I.7；第 II 部分，§6.6）。在所使用的形式中，它是 Kronecker 极限公式（见 [Wei70]）；通过 Gamma 值求值归功于 Lerch，以及 Chowla 与 Selberg [CS67]。

- *确定格的质量公式*（§I.7；第 II 部分，§6.6）：Siegel [Sie35]；对 Hermite 格，Shimura，另见 Gan、Hanke 与 Yu [GHY01]。*维数公式*：Weyl [Wey25]。

- *欧氏格的斜率与最大斜率*（§I.7；第 II 部分，§6.8，§6.10）：Stuhler [Stu76]，Grayson [Gra84]。格映射的*斜率不等式*：Bost [Bos90]。

- *相对迹公式*（§I.7，"Rank"）：Jacquet [Jac86]。

- *伽罗瓦上同调的界*（§I.7，"Denominators"；第 II 部分，§6.8）。公告把它描述为 Vandiver 猜想的一个弱化。根据我们对 Lean 开发的解读，其证明用到 Iwasawa $\mu$-不变量的消没（Ferrero 与 Washington [FW79]）；以该名称命名的一个陈述在该开发中被证明，且最终定理依赖于它。该开发还包含以 Kato 的 Euler 系统命名的陈述 [Kat04]；其中一些属于最终定理所依赖的声明，而我们测试过的一个则不是。该证明还用到模性提升定理。我们未找到以该名称陈述的 Iwasawa 理论主猜想（Mazur 与 Wiles [MW84]）。存在一个用带显式整数因子的 Bernoulli 数的赋值来表示的上同调长度的上界；它对应于主猜想的一个推论，我们未将两者作比较。关于每个素数处整个群 $H^2$ 的界也存在。





<!-- p.24 -->

这些群的有限性归功于 Soulé（[Sou79]，凭记忆）。Soulé [Sou03, 定理 2 与 3] 给出了远离小素数的一个定量界：对素数 $p \ge 4n' - 1$，$p \ge [L : \mathbb{Q}] + 2$，其中 $L$ 是该域，$n'$ 是扭结（Soulé 写作 $n$；它不是本文的 $n$）。这是由一位审稿人而非由我们与该文作比较的。我们未在完整的小素数范围内找到已发表的估计。第 III 部分，§III.9 描述了该陈述及其在开发中证明的结构，并说明各情形对应于哪些已发表定理；我们未检查形式化证明与已发表证明的贴近程度。

**什么是新的。** 本文所描述的组合，即作为重数来源的迭代 theta 提升、通过被带到关于阶为线性的项的格斜率来比较可除性与大小，以及由此得到的 $G(x)$ 的单边界，是 [Alp26] 的贡献。本论文中的阐述、算例与计算是我们做的。
