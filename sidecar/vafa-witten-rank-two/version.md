# 版本与相关工作 · Version and related work

核查日期为 2026-12-12 UTC。检索未定位到同范围的已公开证明，不能排除未收录、异名或稍后出现的工作。匿名稿不作优先权主张。

The checks below are dated 12 December 2026 UTC. They distinguish the wording of the question, published ingredients and arguments supplied in the manuscript. A negative search result does not establish priority.

## 题面 · Formulation

* [Theoretical Physics Research Atlas，第 23 题](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/problems/23-vafa-witten-s-duality.md) 固定于 `a722fedb9ed234a86b93970e30ffcc32a6a0c9f5`。核查时默认分支与该提交一致。题面 blob 为 `407f89fcdd9b6821e80a6e03fc02f40cbf5a82fa`，原文 SHA-256 为 `66a6bba2de299b321a9266be066622df404f7dafdaa0e598caa4d3833f448cc9`。
* [11 月 15 日修订说明](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/records/23-vafa-witten-s-duality-review-2026-11-15.md) 和 [11 月 16 日题意复核](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/records/23-vafa-witten-independent-review-2026-11-16.md) 修复了非代数扇区的真空因子，核对了任意极化、任意代数提升及解析条件。旧题面的四次 K3 反例不适用于此版本。题意复核并未验收本文的证明。
* In rank two, the vacuum shift is $\alpha=-h/4+K^2/12$ in every sector. The algebraic sector is twice the electric series. The twisted coefficient is a virtual Euler number with no additional sign. Only algebraic electric rows are required in the Fourier identity. The logarithm is real on the positive real axis of the right half-plane. See (6.1)–(6.4) and Theorem 8.1.

## 论证底本 · Mathematical source

下列短名标识据以改写的数学笔记。摘要可与原笔记核对，文章的阅读与编译均不要求访问这些笔记。已有公式、本文推导和条件输入的对应见 [结论映射](mapping.md)。

* 较早的第二份研究报告取 `e50213a6b563507437bebbc25a3991e8a6950371`，文件对象 `256d7b9a2c2fb1290a0db9f76afb8a260101c70e`。其中讨论了 K3、若干带截面椭圆曲面及其吹起。本文直接从留数求值，未把早期设想的广义吹起公式用作前提。
* 以 `1b11ce6b31be66cd0ba5405a0ef99ee061642d27` 的秩二论证为起点，比对 `b88b06e3e2ee77f9eb39296cebb309c0df535259` 及 `c0d18fadd3e9e0e15fdbf62bea166e5b5f87246d`。固定普通曲面的大荷依据采用 O’Grady。高荷比较区分一般度量与 Kähler 度量，详见附篇 F。
* `4c899172c6b5423ffd945f9e9127547c383b5ff6` 将逐个 Brauer 扇区的候选计算接入奇素秩。`153343f06232c53ef4b548ed2fbd492b736563f2` 另提秩二的两槽重建，`93d30335954bff4080b7828e0a9e0be8e5d7d90d` 和 `d885b7317d6f5b79f95d535f1f1f66ebf499ed45` 后续修改了相邻论证。这些方法共同依赖新的秩零虚类运输及分离论证。它们没有用作本文任何定理的输入。稿中关于一般非代数通量的额外路线为附篇 A–G，不据两条路线的一致性宣布全素数秩结论。
* The six source texts below were compared at the last revision in the previous item. The manuscript includes a check of the residue normalization, extension of the numerical formula using $G^{-1}$, the two strict dimension bounds, an exterior-power computation of the exceptional moments and a separate treatment of the odd exceptional insertion.

| 数学笔记 | SHA-256 | 稿内位置 |
| --- | --- | --- |
| strong-mochizuki.md | `2cc852885e73d24e0de6ee45eb1bc2db71c7b10047cc43c97a98b79a7c7e1f73` | §§1, 3–5 |
| horizontal-pair.md | `1ee52498770d611b27e8ff2cdb7782fae4ee9911976e710442736a140776640a` | §2 |
| rank-two.md | `c832b191ed1a707db5468c1e5ad76a84241405f2103b1e0b1cd28f28cf6f79a6` | §§6, 8 |
| comparison.md | `b565ef06a791af4f4f7887552d14969e3c6797b112a83b0c20b7eb694fb030d6` | §§7, 9 |
| twisted.md | `b4038ba8d7c4a7576c26aee0f905689407cb637bbccf7fba50b124a711309ec2` | B, D–G |
| transfer.md | `1279ad663f1aed2666e951496c8a2f231880f3f6f971826ee2db4f43ee11b18a` | A, C, F |

版本复核札记的 SHA-256 为 `45ecc0dcc2afc811333ff203bd39995e98e80b05c5d82b8b7bcc5562b5ee41a5`。将其中新增的通量分析与原秩二优先范围分开处理。形式化状态取第 23 题状态文件的修改版本 `37f446b976584f954213bc8a793dff03dc4862ef`，内容 SHA-256 为 `4ae09fee37991543cc20b1535c01ef040cde64b8d2260444cf639313b33eaa8e`，状态为 **Blocked**。早期关于给定 $E(n)$ 级数后的 Fourier 计算只提出可能的条件子题。

## 文献边界 · Scope of prior work

* [Vafa–Witten](https://arxiv.org/abs/hep-th/9408074v2) (5.38) 与 [Dijkgraaf–Park–Schroers](https://arxiv.org/abs/hep-th/9801066v2) (6.1) 是物理预言的来源。[Göttsche–Kool](https://arxiv.org/abs/1703.07196v4) 给出精细化猜想、留数约化和七个通用函数。本文求值限于 Euler 特化。定理 1.1 使用 $H_1(S,\mathbb Z)=0$，不声称处理仅有 $b_1=0$ 而一阶同调有挠的全部情形。
* [Mochizuki 的 MPIM 2006-86 版](https://archive.mpim-bonn.mpg.de/id/eprint/3313/1/preprint_2006_86.pdf) 提供换壁命题和定向积分。其第 6 页及第 177 页的 $N_L$ 记号有差别，§2 用两个射影推前和定义 7.20 的极限处理。[Kool–Manschot–Thomas](https://arxiv.org/abs/2612.15810v1) 定理 12.14、式 (12.17) 和推论 12.18 给出互素情形的强留数公式。这里的取样只需原腔室条件。
* [Tanaka–Thomas II](https://arxiv.org/abs/1702.08488v4) 及 [Liu](https://arxiv.org/abs/2309.03673v3) 支持大截面定义。[Kuhn–Liu–Thimm](https://arxiv.org/abs/2512.23012v1) 定理 1.4.14 及推论 1.4.15 涉及总不变量的稳定性变化。[Kuhn–Leigh–Tanaka 刊本](https://doi.org/10.14231/AG-2026-023) 的 Situation A、定理 1.4 及推论 1.7 与 [预印本 v2](https://arxiv.org/abs/2205.12953v2) 的取样假设对照过。对任意极化的吹起结论在这里由水平公式推出。
* [Jiang–Kool](https://arxiv.org/abs/2006.10368v2) 给出素秩 K3 结果。使用其 (14) 的真空平移及引言的归一化，不依赖 (17) 中的幂次排印。[Jiang–Tseng](https://arxiv.org/abs/2003.09562v2) 另有 gerbe 表述。[van Bree 等](https://arxiv.org/abs/2308.02288v2) 的定理 4.13、5.4 有互素假设。§7 使用 [van Bree 学位论文](https://doi.org/10.33540/2399) 的相对模空间及障碍理论，逐荷排壁。
* [Arbesfeld–Kool–Laarakker](https://arxiv.org/abs/2602.07898v2) 的推论 1.7 确定秩二垂直项。[Alexandrov–Chattopadhyaya](https://arxiv.org/abs/2608.25007v1) 研究 Hirzebruch 曲面的精细化情形，曲面范围不同。附篇的光滑规范理论文献、导出投影和虚拉回的定位随论证列出。

The numerical theta expression was already conjectured. The strong residue formula, the known vertical evaluation and polarization independence supply different ingredients. The arguments under review concern the extraction, the semistable comparison and their geometric applications.

## 查重范围 · Public search

| 来源 | 固定版本与核查范围 |
| --- | --- |
| OpenAI | [数学目录](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/CONTENTS.md) 及 [形式化清单](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/formalization.yaml)。Donaldson 的超辛形变、驯服与相容猜想，以及 Gromov–Witten 后裔理论均非本文的虚 Euler 计算。 |
| Anthropic | [formal-math 清单](https://github.com/anthropics/formal-math/blob/6bb031d7ecd6f25331359cd20e5d4333f389da9b/README.md) 及 [黑洞物理工作](https://www.anthropic.com/research/claude-black-hole-physics)。后者涉及黑洞相变和模自举。 |
| Google DeepMind | [Formal Papers](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/README.md) 及 [开放题录](https://google-deepmind.github.io/formal-papers/data/catalog/opensource.json)。题名扫描覆盖 24,807 项，清单生成于 2026-12-11 23:24:31 UTC，题录 SHA-256 为 `9f8288bb507473d32736367b105bdf1bc7916148b3a0947ced42a9aaeee74cec`。 |
| Hexagon | [作品 API](https://hexagonmath.org/api/v1/works?q=Vafa)。检索 Vafa、Vafa-Witten、twisted sheaves、virtual Euler、Donaldson invariants、instanton counting 均为零项。S-duality 的一项与 Mochizuki 的三项未涉及本文求值。[Sen 猜想相关稿](https://hexagonmath.org/2610.00564v2) 的题目也不同。 |

The three repository heads agreed with the linked revisions at inspection. Searches also covered arXiv and indexed scholarly sources for Vafa–Witten, virtual Euler numbers, instanton terms, Mochizuki residues, rank two and twisted sheaves. The dates and coverage delimit the comparison. No outside review service received this manuscript.
