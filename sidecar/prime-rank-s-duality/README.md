# 射影曲面上素数秩的 Vafa–Witten S 对偶

*Vafa–Witten S-duality in prime rank on projective surfaces*

**匿名审阅稿 · Manuscript for review**
Theoretical Physics Research Atlas 第 23 题，2026 年 11 月 15 日修订，版本 `a722fedb`。全文给出覆盖所列全部素数秩和通量的候选证明。完整论证尚待独立数学审查，未经 Lean 形式化或 Comparator 验收。

| 文件 | 中文 | English |
| --- | --- | --- |
| 论文 · Article | [全文，93 页](output/pdf/paper-zh.pdf) · [TeX](tex/paper-zh.tex) | [Full text, 100 pages](output/pdf/paper-en.pdf) · [TeX](tex/paper-en.tex) |
| 重要性说明 · Significance | [说明，2 页](output/pdf/significance-zh.pdf) · [TeX](tex/significance-zh.tex) | [Note, 2 pages](output/pdf/significance-en.pdf) · [TeX](tex/significance-en.tex) |

[结论与证据 · Evidence](mapping.md) · [版本与相关工作 · Sources](version.md) · [引用与许可 · Notice](NOTICE.md) · [PDF SHA-256](output/pdf/SHA256SUMS)

## 阅读顺序 · Reading guide

* 第 1 节给出独立的几何定义、量词和归一化。定理 1.1 是变换律，定理 1.2 是逐通量公式。第 1.6 节用同一五次曲面上的两个秩三通量说明计数的含义。
* 普通层的半稳定比较、点修改和带标记吹起在第 2–4 节。非零 Brauer 类的几何比较从第 8 节开始。引理 8.6–8.8 依次处理提升障碍元、法锥及同调类。第 12 节的重建同时用于普通和扭曲情形。第 13–15 节完成垂直求值、亚纯延拓和 Fourier 变换。
* 本稿保留 $H_1(X,\mathbb Z)=0$、$p_g>0$、复射影光滑连通及素数秩假设。极化无须一般。各代数提升可独立选取。主证明在秩二也不依赖大荷规范理论比较。未讨论合数秩或一般精细化参数。

This is a proposed proof in the stated cohomological theory. The two language editions have identical mathematical numbering. Section 1 contains the full problem and formula. Theorems 4.1 and 8.2 address the two main geometric comparisons. Theorem 9.2 separates the source. Theorem 12.1 evaluates the horizontal integral with point insertions in its precise range. Section 15 removes the coprimality restriction for the horizontal count and proves the transformation using the vertical calculation of Sections 13–14. A full independent assessment is pending.

## 重现 · Reproduction

在本目录运行下列命令。测试环境为 TeX Live 2025、XeLaTeX 和 latexmk 4.87。脚本逐份编译，把新文件写到 `tex/.aux/`，保留 `output/pdf/` 下的参考件。参考 PDF 取自使用标准定理环境的独立构建。若所在环境有共享的 macOS TeX 编译锁，在调用脚本之前把 `TEX_LOCK` 设为现有锁文件的路径。脚本会对每份文件分别调用 `lockf` 和 `nice -n 12`，外层无需再加锁。

Run the following in this directory with a full TeX Live installation. The four builds run sequentially. The source needs no other repository or account. The common layout and bibliography are [style.tex](tex/style.tex) and [reference.tex](tex/reference.tex). The complete article sections are in [en](tex/en/) and [zh](tex/zh/).

```sh
sh script/build.sh
```

For a single entry, run `sh script/build.sh <document>` with `paper-zh`, `paper-en`, `significance-zh` or `significance-en`. A standard installation can leave `TEX_LOCK` unset. The reference PDFs were built with the standard theorem environments in the independent configuration. Typefaces, spacing, hyphenation and PDF object identifiers may vary by installation.

## 检查 · Checks

以下前四项仅用 Python 3.10 或以上版本的标准库，可将 `uv run --no-project python` 换成现有的 `python3`。后两项需 Poppler 的 `pdfinfo`、`pdffonts`、`pdftotext` 以及 `pypdf==7.3.1`。脚本声明了该依赖，已有本地缓存时可以给 `uv run` 加上 `--offline`。排版无须安装这些检查工具。

```sh
uv run --no-project python script/parallel.py
uv run --no-project python script/example.py
uv run --no-project python script/period.py
uv run --no-project python script/cusp.py
uv run script/review.py
uv run script/review.py --build
```

The first check compares the two versions, including all display mathematics. It allows only specified changes of text inside displays and compares the formula and reference tokens within each pair of aligned lines. The next two checks use exact arithmetic. The fourth checks the two cusp expressions numerically with ordinary floating-point arithmetic. The last two commands check the reference files and the newly compiled edition respectively. The latter reads the final logs and compares labels, citations and section numbers. With Poppler and the pinned Python library installed, the review script also runs directly under Python. None of these tests certifies the mathematical arguments or a translation.

## 本地导出 · Local export

执行 `uv run --no-project python script/standalone.py` 生成 `output/review/` 与 `output/review-archive/prime-rank-s-duality.zip`。已有目录不会覆盖。另取版本时用 `uv run --no-project python script/standalone.py review-<suffix>`，后缀为小写字母或数字。脚本仅复制明列的稿件、参考 PDF、复现脚本及说明，去掉可选的本机定理样式入口和归档记录。输出仅保存在本地。

The archive contains one directory. Its README is sufficient to repeat the build and the checks. The exported version uses standard `amsthm` environments, retains the problem identifier and public references, and excludes private revision history and build files.
