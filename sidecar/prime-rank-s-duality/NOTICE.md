# 引用与许可 · Attribution and permission

本目录供匿名数学审阅。中文和英文是同一原稿的两个版本，数学论证沿用原作者的工作。论文通过 [参考文献](tex/reference.tex) 及文内定位标出已有定理、物理预言和学者工作的适用范围。第 23 题的陈述按修订版重新叙述。没有随附私有题库、独立研究记录、第三方论文全文或第三方宏包源码。

These are two language editions of the same manuscript. Authorship of the original mathematical work is unchanged and withheld for anonymous review. The article is self-contained with respect to the question and cites external results in the text. The accompanying [evidence table](mapping.md) distinguishes the arguments submitted for review from earlier results. The package does not grant a public distribution license or authority to publish, upload or submit it on the author's behalf.

## 排版材料 · Typesetting

PDF 仅嵌入排版所用字体的子集。重编时使用 TeX 发行版自行提供的字体、宏包和工具。独立版通过标准 `amsthm` 环境排版定理。目录内没有独立的字体软件、可执行程序或第三方 Python 库。

* [STIX Two OpenType](https://ctan.org/pkg/stix2-otf), the fonts in the [STIX Two Type 1 distribution](https://ctan.org/pkg/stix2-type1) and [Libertinus](https://ctan.org/pkg/libertinus-fonts) use the [SIL Open Font License](https://openfontlicense.org/open-font-license-official-text/). See its [embedding guidance](https://openfontlicense.org/ofl-faq/).
* [Fandol](https://ctan.org/pkg/fandol) uses the GNU General Public License version 3 with the [font exception](https://www.gnu.org/licenses/gpl-faq.html#FontException).
* TeX Live, latexmk, XeLaTeX, Poppler, Python and pypdf are external dependencies for the indicated build or optional checks. Their distributions and licenses remain separate.

[重现 · Reproduction](README.md) · [版本 · Version](version.md)
