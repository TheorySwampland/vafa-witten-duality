# 虚 Euler 数与秩二 Vafa–Witten 公式的水平贡献

*Virtual Euler numbers and the horizontal term of the rank-two Vafa–Witten formula*

| 匿名审阅稿 | 中文 | English |
| --- | --- | --- |
| 论文全文 · Article | [全文，44 页](output/pdf/paper-zh.pdf) · [TeX](tex/paper-zh.tex) | [Full text, 48 pages](output/pdf/paper-en.pdf) · [TeX](tex/paper-en.tex) |
| 重要性说明 · Significance | [说明，2 页](output/pdf/significance-zh.pdf) · [TeX](tex/significance-zh.tex) | [Note, 2 pages](output/pdf/significance-en.pdf) · [TeX](tex/significance-en.tex) |

[结论映射 · Evidence](mapping.md) · [版本与查重 · Sources](version.md) · [许可 · Notice](NOTICE.md) · [PDF SHA-256](output/pdf/SHA256SUMS)

## 审阅范围 · Scope

主定理 1.1 先计算秩二稳定层模空间的虚 Euler 数，再给出任意极化及严格半稳定荷的水平贡献。稳定部分可直接从 §3 起读，§2 处理双截面换壁和定向虚类。定理 5.5 证明相应的数值猜想在 Euler 特化下的全部整数参数情形。定理 6.1 和 6.2 给出代数通量与吹起公式。

非代数通量分两层处理。定义 7.1 的可达条件给出定理 7.2 和 8.1。其余情形的判据是式 (8.2)。附篇 A–C 在明确的扭曲 Donaldson 输入下作转移。附篇 D–G 提出检验该输入的独立论证，其中式 (F.2) 的高荷规范理论比较需单独审阅。本文没有把一般素数秩的在研证明当作前提。

Theorem 1.1 evaluates the stable virtual Euler number and the horizontal pair coefficient for arbitrary polarization. Sections 3–5 give the residue calculation, and §2 supplies the semistable comparison. The explicit formula covers every algebraic flux. Theorem 8.1 gives the transformation for accessible fluxes and an exact condition for the remaining Fourier sum. The unrestricted application in the appendix depends on the additional comparison (F.2). This manuscript is a rank-two paper for review. No Lean build or Comparator acceptance is claimed.

## 重现 · Reproduction

在本目录下执行以下命令。完整 TeX Live 2025、XeLaTeX 和 latexmk 4.87 已试用。中英文共用公式及文献，只需复制本目录的源文件，无须访问其他仓库。每次只编译一份，产物在 `tex/.aux/`，保留 `output/pdf/` 中的参考稿。

Run the following from this directory with a full TeX Live installation. The four entry points use XeLaTeX. Their common source selects language by paragraph and shares displayed mathematics and the bibliography. The build writes to `tex/.aux/` and leaves the reference copies untouched.

```sh
sh script/build.sh
```

To build only one document, use `sh script/build.sh <document>` with one of `paper-zh`, `paper-en`, `significance-zh` or `significance-en`. The standard theorem fallback was tested without a personal TeX tree or latexmk configuration. Different TeX installations can change page breaks and PDF object identifiers.

检查工具使用 Python 3.10 或以上版本的标准库。PDF 检查还需 Poppler 的 `pdfinfo`、`pdffonts`、`pdftotext`。以下三项依次核对参考稿、新编译稿及数学算例。

```sh
uv run --no-project python script/review.py
uv run --no-project python script/review.py --build
uv run --no-project python script/example.py
```

An existing Python 3.10+ interpreter can run the same scripts directly. The first command verifies the supplied PDF hashes and checks language, font embedding, links and metadata. The second checks the rebuilt PDFs, final logs, labels, section numbering and bibliography. Both compare inline formula tokens and reference keys within each bilingual passage. They do not determine whether a translation is mathematically correct.

算例对 K3 与五次曲面的系数、吹起乘子及例外矩作精确运算，另在小型抽象幺模格上数值检查 Fourier 相位。格算例无须存在相应曲面，不能验证几何识别、虚类比较或规范理论。所有这些检查都与论文中的纸笔证明分开。

The examples use integer arithmetic for product coefficients, blowup factors and exceptional determinants. The numerical transform test uses small synthetic lattices. It tests phases and normalization only.

## 独立副本 · Independent copy

在本目录执行 `uv run --no-project python script/standalone.py`，将在 `output/review/` 生成可单独审阅的目录。仅复制实际引用的 TeX、四份 PDF、复现脚本及说明。样式采用标准 `amsthm` 分支，副本省略个人配置、私有版本历史和编译中间文件。已有副本不会被覆盖。执行 `uv run --no-project python script/standalone.py review-<suffix>` 可另取小写字母数字后缀。

The export stays local. Its own README contains the complete reproduction commands. It includes the formulas and source digests, excludes the local theorem-package hook and private revision history, and does not use Git.
