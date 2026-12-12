# 结论与证据 · Result and evidence

本页对照两种语言的共同编号。下表中的定理为匿名稿内的纸笔论证，尚待数学审稿。已有定理使用原作者与固定版本，完整书目见两版论文末尾。

Both editions use the same numbering. The new arguments in the manuscript are submitted for mathematical review. The bibliographies specify the versions of the external results used.

## 主线 · Main argument

| 结论 | Result and scope | 证明入口及依据 |
| --- | --- | --- |
| 定理 1.1 (1)，式 (1.5) | Virtual Euler number of the coarse moduli of rank-two torsion-free sheaves when all semistable sheaves of that charge are stable. | [稳定公式](tex/introduction.tex)。从 [§3](tex/residue.tex) 的 Göttsche–Kool 定理 2.3、注 2.4、2.7 及推论 3.4 直接出发，经 §§4–5 求值。无需半稳定推广。 |
| 引理 2.1，式 (2.1)–(2.6) | Comparison of a signed horizontal pair coefficient with the oriented semistable surface integral. The factor is $r$, specialized to two in the residue. | [§2](tex/pair.tex)。同一粗概形上的虚类比较、Mochizuki 命题 7.16 的插入、两端推前及定义 7.20 的归一化。严格半稳定时不假设粗层模空间有完美障碍理论。 |
| 定理 1.1 (2) | The horizontal coefficient at every algebraic determinant and polarization, including negative virtual dimension and strictly semistable charges. | 引理 2.1 后用 Mochizuki 定理 7.28。在 [§3](tex/residue.tex) 作随荷可变的大扭转，允许全体基本类，保留 $\chi(E)>0$ 的精确阈值。 |
| 引理 4.1、4.2，式 (4.2)–(4.3) | Elliptic test values and exceptional factors for arbitrary finite lists of exceptional coefficients. | [§4](tex/calibration.tex)。Yoshioka 定理 0.2、6.15 及 Kuhn–Leigh–Tanaka 的 Situation A、定理 1.4、推论 1.7。只在互素取样中使用吹起定理，逐个有限次数范围选择极化。 |
| 引理 5.1–5.4，式 (5.1)–(5.11) | Passage from the Laurent tail to the requested coefficient for every surface in the statement. | [§5](tex/moment.tex)。先证明 $(1-w^4)$ 乘偶次部分后为 Laurent 多项式，再在 $w=1$ 求值。由矩行列式、互补类的对称性和曲面分类控制次数。 |
| 定理 5.5，式 (5.12) | Euler specialization of Göttsche–Kool Conjecture 5.1 on all of its integer range, including $h<2$. | 由式 (5.2) 的 $G_0=w^{-4}$ 得到滤过内的 $G^{-1}$。只需 $k\geq h-3$、$x\equiv y\bmod 2$、$N<2h+(x-y)/2$，另两个整数参数任意。没有对精细化参数作推广。 |
| 定理 6.1、6.2 | All algebraic fluxes, independence of representatives and polarizations, holomorphy on the upper half-plane, and blowup with independently chosen polarizations. | [§6](tex/flux.tex)。水平公式配合 Arbesfeld–Kool–Laarakker 定理 1.1、注 1.2、推论 1.7 的垂直项。核对 $q^\alpha$、通量符号、垂直高度 $(-1/2)^h$ 与 $\mathrm{SU}(2)$ 外因子 $1/2$。 |
| 定义 7.1，定理 7.2 | Twisted virtual Euler numbers for an accessible nonalgebraic flux. Accessibility is an explicit hypothesis on a marked family. | [§7](tex/deformation.tex)。逐荷建立相对稳定空间的固有性与纤维虚类相容性，利用 Hodge 指标定理排除有限条等斜率墙。不把 van Bree 等的互素形变定理直接用于非互素情形。 |
| 引理 7.5、7.6 及 §9 | The period criterion, all smooth hypersurfaces of degree at least four in projective three-space, projective K3 surfaces and their iterated point blowups. | [周期判据](tex/deformation.tex) 和 [实例](tex/example.tex)。属一纤维化的例子单独计算代数水平项，不据此推断全部扭曲扇区。 |
| 定理 8.1，式 (8.1)–(8.6) | The analytic theta vector always transforms. For actual partition functions the stated S-law holds when every nonalgebraic flux is accessible. In general the exact test for all algebraic electric rows is (8.2). | [§8](tex/duality.tex)。Poisson 求和、半整数权对数分支和幺模格的 Gauss 和给出变换。对 $G/B^\perp$ 作反演，未要求未知扇区逐个收敛。 |

## 附篇 · Additional comparison

主文结论不依赖附篇。对于不能用定义 7.1 处理的非代数通量，先读定理 A.2 的条件，再单独审读附篇 F 的比较。扭曲规范比较是稿内提出的论证，表中的既有文献不直接提供公式 (F.2)。

The main argument is independent of the appendix. For a flux not covered by the deformation hypothesis, the transfer theorem is conditional on (A.1). The appendix supplies a proposed verification via (F.2), to be assessed separately. Agreement of the analytic expression with a different proposed route would not establish that comparison.

| 项目 | Precise dependence | 复核重点 |
| --- | --- | --- |
| [A](tex/extension.tex)–[C](tex/transfer.tex) | Theorem A.2 assumes the twisted Donaldson formula at all charges, with the full rational $H^2$. | [B](tex/hecke.tex) 的同一导出三角形栈、定向和标记点的 gerbe 次数、相对虚维 $1,-3$ 及式 (B.4)。完全交曲面的四条直线与例外子集反演只要求式 (C.2) 的对称化误差为零。 |
| [D](tex/exceptional.tex) | Lemma D.1 uses the point relation (B.7) at minimal twisted rank. | 统一大扭转只对一个目标荷选取。式 (D.5) 的行列式与外幂配对分别给出四次和一次例外插入系数 $-2,-1$。 |
| [E](tex/dimension.tex) | Lemma E.1 requires bounds uniform in the number of extra blowups. | Lieblich 处理固定最优 gerbe，O’Grady 处理固定普通曲面。有限增厚上的标架比较与 Nakajima–Yoshioka 中心纤维界使新增局部参数至多为 $3l$。 |
| [F](tex/comparison.tex) | The additional analytic argument is Theorem F.1, identity (F.2) under both strict dimension bounds (F.1). | 双对偶联络在缺陷外的连续性、支承类的修正、横截、冒泡及取向。一般度量先切出紧二维循环，Kähler 度量同时施加全部条件。奇例外类使用 $4\mu(E)$ 的线丛并赋权 $1/4$。 |
| [G](tex/descent.tex) | Theorem G.1 specifies the two uses of (F.2). | 先在固定曲面校准普通代数提升，应用 Muñoz 定理 6 和定理 2 换到任意光滑提升，再按 (G.3) 约去 $-(-2)^m$。从 (A.1) 到实际通量的最后一步是定理 A.2。 |

## 核验状态 · Verification status

| 范围 | Lean 形式化 | Lean 编译 | Comparator |
| --- | --- | --- | --- |
| 正文及附篇的几何计数、系数求值与变换律 | 未形式化 | 无可归属的编译结果 | 无接受记录 |
| 给定椭圆曲面通量级数后的有限 Fourier 运算 | 仅有条件性纸笔分析 | 无可归属的编译结果 | 无接受记录 |

The formal statement review records missing constructions of both generalized Higgs-pair counts and twisted virtual Euler numbers. No Lean or Comparator run is part of this package. A TeX build, a check of parallel formulas and the arithmetic examples are separate checks of the exposition. They cannot certify a virtual-class comparison.

[版本与查重](version.md) · [独立复现](README.md) · [许可与引用](NOTICE.md)
