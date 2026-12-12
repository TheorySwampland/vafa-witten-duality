# 版本与归属 · Version and attribution

核查于 2026 年 12 月 12 日 UTC。下列版本用于区分题面、已知数学输入和待审推导。本文是同一作者稿的双语合订修订版。署名暂隐，未主张优先权。

The reference point is Theoretical Physics Research Atlas, Problem 23, *Vafa–Witten S-duality on specified surfaces at all prime ranks*, revised on 15 November 2026. The question is restated and all counting conventions are supplied in [Section 1](tex/en/formula.tex). The paper requires no access to the question bank.

## 题面 · Statement

| 核对项 | 固定值 |
| --- | --- |
| 题号与修订 | 23，2026-11-15。数学修订合并对象为 `822aebc5a38bb3c197d8d8ae617ead2f53d97028`。 |
| 所读版本 | `a722fedb9ed234a86b93970e30ffcc32a6a0c9f5`。核查时与默认分支一致。 |
| 题面文件对象 | `407f89fcdd9b6821e80a6e03fc02f40cbf5a82fa` |
| 题面 SHA-256 | `66a6bba2de299b321a9266be066622df404f7dafdaa0e598caa4d3833f448cc9` |

* 11 月 15 日修订和 11 月 16 日题意复核处理的是问题定义。在 [van Bree 等，v2 第 5.2 节](https://arxiv.org/abs/2308.02288v2) 所列非代数扇区的展示式中，缺失的真空因子须恢复。修订题面和本文使用 $a=-h/(2r)+rK^2/24$，所有扇区同乘 $q^a$。旧版四次 K3 上的归一化反例不再适用。
* 另一个幂次问题见 [Jiang–Kool，v2](https://arxiv.org/abs/2006.10368v2) 式 (17)。K3 的全通量向量用 $r^{-11}$，电配分函数再除以 $r$。§1.5 在权因子两边比较 $q^{-r}$ 的极项，得到 $r^{-12}\tau^{-12}$。这与前一项遗漏属于不同位置。
* The quantifiers include arbitrary ample polarization, each algebraic electric class, any independent choices of algebraic flux representatives, and all primes. The convergence, continuation and transformation clauses are conclusions. The logarithm for the weight is real on the positive real axis in the right half-plane.

## 学术归属 · Scholarly context

| 输入 | 已有范围与本稿用法 |
| --- | --- |
| [Vafa–Witten](https://arxiv.org/abs/hep-th/9408074v2) 和 [Dijkgraaf–Park–Schroers](https://arxiv.org/abs/hep-th/9801066v2) | 物理预言及 Kähler 曲面的分析。题设的几何定义取自 [Jiang–Kool](https://arxiv.org/abs/2006.10368v2) 的猜想 1.1、1.2 所在框架。K3 上素数秩结果和 [Jiang–Tseng](https://arxiv.org/abs/2003.09562v2) 的 gerbe 计算均为先前成果。 |
| [Tanaka–Thomas II](https://arxiv.org/abs/1702.08488v4)、[Liu](https://arxiv.org/abs/2309.03673v3)、[Kuhn–Liu–Thimm](https://arxiv.org/abs/2512.23012v1) | 前两者给出半稳定计数与大扭转约定。后者定理 1.4.14 和推论 1.4.15 处理总不变量的稳定性变化。本稿分别求水平和垂直贡献。 |
| [Mochizuki，MPIM 2006-86](https://archive.mpim-bonn.mpg.de/id/eprint/3313/1/preprint_2006_86.pdf)、[Göttsche–Kool 综述](https://arxiv.org/abs/2007.12730v2)、[Göttsche–Kool–Laarakker](https://arxiv.org/abs/2108.13413v2) | 定向积分、换壁以及有腔室条件的高秩留数。§2 核对预印本第 6 页与第 177 页的记号，§7 用后两文的定理 6.1、A.4。[Kool–Manschot–Thomas](https://arxiv.org/abs/2612.15810v1) 的定理 12.14 和推论 12.18 另加强互素条件下的秩二留数，仍需区分留数约化和求出级数。 |
| [Kuhn–Leigh–Tanaka，v2](https://arxiv.org/abs/2205.12953v2) 及[刊本](https://doi.org/10.14231/AG-2026-023) | §4 用带标架公式和不动点权。本文的半稳定点修改及带插入的下降需另证。稳定秩二的虚 Euler 形式与 [Göttsche–Kool](https://arxiv.org/abs/1703.07196v4) 猜想 5.7 的 Euler 特化相接。 |
| [van Bree–Gholampour–Jiang–Kool](https://arxiv.org/abs/2308.02288v2) | 定理 5.4 在附加条件下比较扭曲与普通积分。这里把该定理用于 §11 的互素辅助族。对原曲面逐一计算非代数通量所依赖的 §8–10、§12 仍属稿内论证。 |
| [Porta](https://arxiv.org/abs/1506.09042v3)、[Lieblich–Olsson](https://arxiv.org/abs/2104.12736v2) 和 [Aranha 等](https://arxiv.org/abs/2207.01652v3) | 分别提供固有导出解析化、提升障碍的比较和导出虚局部化。对支撑邻域张量的应用、锥重数及一次总迹约化的相容性由正文证明。 |
| [Laarakker](https://arxiv.org/abs/1906.01264v1) 和 [Arbesfeld–Kool–Laarakker，v2](https://arxiv.org/abs/2602.07898v2) | 前者给出垂直普适理论，后者给出带标架方法、吹起和式与秩二推论 1.7。奇素数秩逐子集的周期求值和两尖点比较是第 13–14 节的工作。 |

The text retains the scope of each cited theorem. The geometric comparisons, the recovery of moments in the presence of nilpotents and the analytic identification of both expansions are put forward for independent review. See the [proof index](mapping.md) and the [full bibliography](tex/reference.tex).

## 查重说明 · Public search

以下公开资料按 2026 年 12 月 12 日 UTC 核对。三个公开仓的默认分支与所列对象一致。检索只说明这些来源在核查时的覆盖情况。

| 来源 | 核对内容 |
| --- | --- |
| OpenAI | [数学目录](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/CONTENTS.md) 和 [形式化清单](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/formalization.yaml)。相关的 Donaldson 问题和 Gromov–Witten 后裔工作与这里的扭曲虚计数分属不同问题。 |
| Anthropic | [formal-math](https://github.com/anthropics/formal-math/blob/6bb031d7ecd6f25331359cd20e5d4333f389da9b/README.md) 与[黑洞物理工作](https://www.anthropic.com/research/claude-black-hole-physics)。后者涉及相变与模自举。 |
| Google DeepMind | [Formal Papers](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/README.md) 和[开放题录](https://google-deepmind.github.io/formal-papers/data/catalog/opensource.json)。使用 2026-12-11 23:24:31 UTC 生成的 24,807 项题名记录，题录 SHA-256 为 `9f8288bb507473d32736367b105bdf1bc7916148b3a0947ced42a9aaeee74cec`。 |
| Hexagon | [作品检索](https://hexagonmath.org/api/v1/works?q=Vafa)。`Vafa`、`Vafa-Witten`、`twisted sheaves`、`virtual Euler`、`Donaldson invariants` 和 `instanton counting` 各为零项。`S-duality` 的一项及 `Mochizuki` 的三项均在其他主题。 |

Related searches covered arXiv and scholarly sources for prime-rank S-duality, twisted sheaves, Vafa–Witten invariants, surface Euler numbers, residues and framed wall crossing. No proof of the same full statement was identified in this search. Indexing, terminology and access vary. There is no priority claim.

[审阅范围 · Evidence](mapping.md) · [引用与许可 · Notice](NOTICE.md)

## 归档记录 · Archival record

下列记录仅供原始底稿核对。独立副本保留上方的题面标识、文献和查重说明。阅读、重编或复算无须访问任何私有链接。

* 旧研究稿 `e50213a6b563507437bebbc25a3991e8a6950371` 及秩二审阅版 `cae8787c88a6a5dcb1dee426425cfa912654e975` 保持原样。后者的规范比较 (F.2) 不在本次主证明中。两条秩二论证有共同来源。
* 数学底本为 `6b1ef36a2323e100eb27f96ac4b9448af7b1e676`，输出目录树对象 `eaa7904784c169b0e2a58c411ee9860bd69df87e`。所读合订英文 PDF 共 100 页，SHA-256 为 `62b0e92ead7d783a14708fdf00bb6abc32b2e5d00ab9db5dca32cc70d2f4ab0b`。交接 `f5dfa937962b7e1c26341b02829500663a9c1c8b` 仅更新审读记录，SHA-256 为 `043a8c0991b6abb8ab6fe0e5079230ac1f7e8eb80e261db4c5244fbb31c55a2f`。
* 早期 `d885b7317d6f5b79f95d535f1f1f66ebf499ed45` 修补秩零运输，相关数学笔记 SHA-256 为 `d48fb91343eb90ff73088f9952580b6162fa0abadc3e1262715651d37a28b27a`。通量复核札记 SHA-256 为 `45ecc0dcc2afc811333ff203bd39995e98e80b05c5d82b8b7bcc5562b5ee41a5`。几何复核初稿的摘要为 `8e2dbaf4ddc80f711f71b39fa13d20d1fb8d99553645e71bf840c296c6de07bc`，增补复核后所读版本为 `c03030565f628d12a73f005494049df94bd18fd51877125a80dbec8a43f00dc0`。后者核对引理 8.6–8.8、直接用途和 K3 极项，补证与主稿同源，不能计作两次独立认证。
* 形式化状态文件的最后修改对象为 `37f446b976584f954213bc8a793dff03dc4862ef`，SHA-256 为 `4ae09fee37991543cc20b1535c01ef040cde64b8d2260444cf639313b33eaa8e`，状态为 **Blocked**。所读比对题面 SHA-256 为 `2b68ff401b9482cfd53b5a8ed7cbd3a90ee9309648de928eb194af1b8f62432c`。忽略 Markdown 链接目的地后，与固定题面正文一致。
* 本版复用 15 节证明，保留原定理和公式标签。另补独立定义、已有工作的定位、§1.6 算例、§2 归一化、§5 测试极化、§8 障碍元比较中的右正合性、§9 墙上对象、§10 负平方整向量、§11 首墙选择、§13 数值除子空间和 §14 余类最低项的说明。中英文是同一篇论文的两个版本。
