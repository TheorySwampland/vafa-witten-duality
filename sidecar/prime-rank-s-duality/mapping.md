# 结论与证据 · Results and evidence

**全文为待审的数学证明。** 两版的定理、引理和公式使用相同编号。下表中“稿内论证”标出由这份手稿承担的步骤，论文末尾的 44 条文献给出已有定理的出处和所用版本。查阅时应按编号定位，页码只用于快速导航。

The manuscript proposes a proof in the full stated range. A check of an input or a special case does not certify the conclusions that depend on it. The table separates the published ingredients from the arguments offered here for review.

## 问题与结论 · Formulation

设 $X$ 光滑、连通、复射影，$H_1(X,\mathbb Z)=0$ 且 $p_g(X)>0$，$H$ 为任意充沛线丛，$r$ 为任意素数。记 $h=\chi(\mathcal O_X)$，$e=12h-K^2$，$q=e^{2\pi i\tau}$，$u=e^{\pi i\tau/r}$。对通量 $w$ 的整数提升 $c$，定义

$$
v=2rN-(r-1)c^2-(r^2-1)h,\qquad
a=-h/(2r)+rK^2/24 .
$$

* **定理 1.2 / Sector formula.** 式 (1.13) 为 $z_w=\mathsf V_w+q^a\Pi_w\mathsf F_w$。投影 $\Pi_w$ 在乘真空因子之前按 $u$ 的指数模 $2r$ 筛选维数。$\mathsf V_w$ 已含真空因子。代数扇区的系数为 $(-1)^v\mathrm{VW}(c,N)$，非代数扇区为题定的扭曲虚 Euler 数，后者无额外符号，且 $\mathsf V_w=0$。
* **定理 1.1 / Transformation.** 对任意代数类 $c$，$U_c=z_{c\bmod r}/r$，$P_c=\sum_w e^{2\pi i cw/r}z_w$，各代数通量的提升分别任选。式 (1.2) 给出全向量的变换，电荷行即 $U_c(-1/\tau)=(-1)^{(r-1)h}(r\tau/i)^{-e/2}P_c(\tau)$。在某个高半平面绝对收敛，单值亚纯延拓至上半平面。对数取右半平面上在正实轴实值的分支。
* **适用边界 / Limits.** The argument uses the prime-rank split and the minimal rank of a sheaf with nontrivial Brauer class. It treats the cohomological specialization. It makes no assertion for composite ranks, for arbitrary torsion in integral first homology, for $p_g=0$, or for general refined invariants.

## 证明索引 · Proof index

| 编号及中文 / English 起页 | 已有依据与条件 | 稿内论证和复核重点 |
| --- | --- | --- |
| [§1](tex/zh/formula.tex) · [Formula](tex/en/formula.tex) · 3 / 3 | Tanaka–Thomas、Liu、Jiang–Kool、van Bree 等给出几何对象与约定。 | 补全量词，区分真空平移与电配分函数的归一化。K3 极项校验及 §1.6 的五次曲面例子见下。 |
| [§2](tex/zh/surface.tex) · [Surface integral](tex/en/surface.tex) · 8 / 8 | Seiberg–Witten 除子约定，Thomas 的消失、Laarakker 的垂直理论、Mochizuki 命题 6.45、7.16 和定义 7.20、Siebert 定理 4.6。 | 引理 2.1 在同一射影对概形上比较虚类，以两条截面直线的换壁消去高于虚秩的陈类项。定向 gerbe 的次数为 $1/r$。 |
| [§3](tex/zh/hecke.tex) · [Point modification](tex/en/hecke.tex) · 10 / 11 | 导出行列式、虚拉回、Flenner 限制定理、余截面消失及虚局部化。 | 引理 3.1 的两个推前来自同一三角。非互素时用全旗、点商和两条直线处理稳定性改变，排除 Quot 边界并证明混合固定虚类消失。 |
| [§4](tex/zh/operator.tex) · [Blowup](tex/en/operator.tex) · 14 / 15 | Kuhn–Tanaka 及 Kuhn–Leigh–Tanaka 的大扭转、带标架定点与无插入吹起公式。 | 定理 4.1 由相对 Grassmann 簇和带标架三角递推确定带标记的算子。普通非互素底面这里只用 $k=1$ 及所列提升。极化逐荷选择。 |
| [§5](tex/zh/k3.tex) · [K3](tex/en/k3.tex) · 19 / 20 | 本原向量模空间、Oberdieck 的 Markman 算子及 Göttsche 乘积。 | 引理 5.1–5.4 先合并全部偶维数余类，再由点递推和外叶逆函数得到式 (5.5)。单个行列式仍须投影。 |
| [§6](tex/zh/haar.tex) · [Amplitudes](tex/en/haar.tex) · 21 / 23 | Bump–Gamburd 定理 4、Weyl 积分公式。 | 定理 6.1 将例外留数转为辛群积分。在固定标记次数上稳定，保留相位后再取多项式常数项。引理 6.4–6.5 确定两个振幅比及符号。 |
| [§7](tex/zh/ordinary.tex) · [Ordinary sheaves](tex/en/ordinary.tex) · 31 / 33 | Ellingsrud–Göttsche–Lehn 的方法，Göttsche–Kool–Laarakker 定理 A.4 及证明，Göttsche–Kool 综述定理 6.1、注 6.2。 | 式 (7.1)–(7.4) 在互素且满足腔室条件时使用留数，有限次比较前作大扭转。对数关于四次特征数线性。 |
| [§8](tex/zh/transport.tex) · [Transport](tex/en/transport.tex) · 33 / 36 | Porta 定理 7.1、7.2 和命题 8.2，Lieblich–Olsson 命题 9.12，Behrend–Fantechi 的内在法锥。 | 定理 8.2 运输无标架旗的有理 Borel–Moore 虚类及相应拓扑插入。约化比较限于指定开集及紧支撑配对。引理 8.6–8.8 是关键。 |
| [§9](tex/zh/wall.tex) · [Source separation](tex/en/wall.tex) · 43 / 47 | Lin 的对模空间、相对 Hilbert–Mumford 判据、导出虚局部化。 | 引理 9.1、定理 9.2 对乘积只去一次总迹。用同一变量的有限极点比较实现源分离。源只在有理拓扑 K 理论中分解。 |
| [§10](tex/zh/brauer.tex) · [Brauer classes](tex/en/brauer.tex) · 49 / 53 | 最小扭曲秩、曲面上的纯一维层对偶和秩一关联积分。 | 引理 10.1 和式 (10.2)–(10.18) 用全纯二形式的高次插入选出约化因子。支撑切片需避开迹不满部分。幂次 $t$ 取自极小曲面，统一用于两边的有限计算。 |
| [§11](tex/zh/test.tex) · [Elliptic test](tex/en/test.tex) · 54 / 59 | Yoshioka 定理 0.2、6.15，van Bree 等命题 5.3、定理 5.4。 | 引理 11.1–11.2 在带截面测试族中验证互素性与变动周期。原曲面无须能特化为代数提升，属一纤维化也无须有截面。 |
| [§12](tex/zh/reconstruction.tex) · [Reconstruction](tex/en/reconstruction.tex) · 57 / 62 | §§2–11 的普通及扭曲积分、Grassmann 簇交数、K3 与椭圆测试值。 | 定理 12.1 对普通层要求 $(r,cH)=1$，对非零 Brauer 像不要求该条件。引理 12.2–12.5 保留幂零元，推出 $\rho^r=q$。引理 12.7–12.13 控制反演、对称下降、两行列式和 Laurent 截断。 |
| [§13](tex/zh/vertical.tex) · [Vertical series](tex/en/vertical.tex) · 72 / 78 | Arbesfeld–Kool–Laarakker 给出普适表达式及吹起和式，秩二可用其推论 1.7。 | 奇素数秩定理 13.1 求出各个子集权。引理 13.2–13.7 从局部极点到多项式曲线，引理 13.8–13.12 用一阶与不同间隙的混合周期变分求值。 |
| [§14](tex/zh/continuation.tex) · [Continuation](tex/en/continuation.tex) · 85 / 92 | theta 变换、Poisson 求和和有限二次和。 | 成对切换保留余类与子集奇偶性。各余类和的唯一最低项固定平方根符号，下降的是垂直向量。引理 14.1 识别第二尖点的函数芽。 |
| [§15](tex/zh/duality.tex) · [Fourier law](tex/en/duality.tex) · 89 / 96 | 前述两支求值、eta 变换、Milgram 公式及根格 Poisson 公式。 | §15.1 通过一次吹起消去非零乘子 $D_1$，处理任意极化的水平项。奇素数秩用式 (15.4) 的有限和得到维数投影。秩二直接处理奇格相位。§15.4 完成解析结论。 |

## 三处边界 · Points for review

1. **曲线支撑与障碍元。** 只将线丛代数化到有限增厚可能改变二阶 Ext。引理 8.6 在完整固有曲面上使用相对导出 Artin 测试。真正比较的是普通 Artin 环的平方零扩张。全纯张量等价作用在零导子和分类导子两边。用 Artin–Rees、张量积的右正合性和 Krull 交回到余法模。引理 8.7 比较锥概形和重数，引理 8.8 处理连续参数。此处没有断言得到 Chow 群同构。
2. **分离和重建。** 有序乘积只约化一次，源权重在分离后才可消去。所需的三个额外行见式 (12.7)。对单个行列式不能直接代入 $\rho=u^2$，合并 K3 扇区给出的标量计算须经反演和维数投影才可用于目标曲面。
3. **解析上的识别。** 水平幂级数的几何求值、垂直权的求值及另一尖点的匹配是三步。论文不以猜测的模变换定义扭曲扇区，也不假设每个带标号的根可单值延拓。秩二和奇素数秩共用曲线虚类比较，不能互相充当这一比较的独立验算。

The local review of the obstruction argument concerns the actual lifting class, including nilpotents. The equivalence transports unframed factors, with one simultaneous trace reduction on the specified open locus. The transfer of the remaining moment identities and the identification of the two analytic expansions are additional arguments. Neither a deformation of the original flux nor a high-charge gauge comparison is an assumption in this version.

## 检查与形式化 · Checks and formalization

| 范围 | 结果 | 限度 |
| --- | --- | --- |
| [双语互校](script/parallel.py) | 15 节逐行对应，展示公式、行内数学、标签、引文及共用段落检查。 | 数学符号一致不能保证全部语义正确。 |
| [五次曲面与相位](script/example.py) | §1.6 的交数和系数 558、186。秩 2、3、5、7、11 上的维数同余、单瞬子符号和 1,834 个双曲平面 Fourier 和。 | 算例按公式计算，没有另作模空间虚积分。 |
| [周期和余类](script/period.py) | 以有理数独立展开至多两个方格的局部配分函数和第一尖点方程。秩 3、5、7 的 34 个间隙导数与 15 个余类和核对至相对 $q^2$ 阶。 | 只检验有限阶，不能推出全阶周期恒等式。 |
| [两个尖点](script/cusp.py) | 分别在两个实参数区间求根，直接核对式 (14.6)。秩 3、5、7、11 各取三个纯虚参数，检查 3,324 个子集权等式。每个秩在三点上共用一个成对切换置换。 | 在本次双精度计算中，最大对数误差约为 $4.5\times10^{-14}$。没有严格误差界，此项不能证明解析延拓。 |
| [文档](script/review.py) | 检查 PDF 摘要、字体、元数据、跳转、最终日志、标签与参考文献。 | 只审查排版和文档结构。 |

| 对象 | Lean 形式化 | Lean 编译 | Comparator |
| --- | --- | --- | --- |
| 广义 Higgs 对与扭曲层的几何计数、虚类运输和 S 对偶 | 未形式化 | 无可归属的结果 | 无接受记录 |
| 有限 Fourier 计算和有限阶级数例子 | 仅有纸笔推导与 Python 算例 | 无可归属的结果 | 无接受记录 |

The formal statement review records missing constructions for the geometric counts. There was no Lean build or Comparator replay for this edition. The mathematical manuscript, the finite arithmetic checks and the typesetting checks have separate scopes.

[复现 · Reproduction](README.md) · [来源与归属 · Sources](version.md) · [许可 · Notice](NOTICE.md)
