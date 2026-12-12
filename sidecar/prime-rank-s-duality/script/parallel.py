"""Compare the aligned TeX passages and displayed mathematics of both editions."""

from collections import Counter
from pathlib import Path
import re

TEX = Path(__file__).resolve().parents[1] / "tex"
TOKEN = re.compile(
    r"\$[^$]+\$|\\(?:ref|eqref|label|href|cite|paperref|begin|end)\{[^{}]+\}"
)
STRUCTURE = re.compile(r"\\(?:section|subsection|subsubsection|paragraph)\*?\{|\\item\b")
OPEN = re.compile(r"^\s*\\(?:\[|begin\{(?:equation|align)\*?\})")
CLOSE = re.compile(r"^\s*\\(?:\]|end\{(?:equation|align)\*?\})")
HANDLED_WORDS = (
    (r"\text{在 }\bZ/3\bZ\text{ 中成立。}", r"\text{in }\bZ/3\bZ."),
    (r"\text{常数}", r"\text{constant}"),
    (r"\text{相容}", r"\mathrm{compatible}"),
    (r"\text{ 对所有 }G\in\mathcal{V}\text{ 成立}", r"\text{ for every }G\in\mathcal{V}"),
    (r"L_{J}\text{ 处的权}", r"\text{weight at }L_{J}"),
    (r"\text{在 } H^", r"\text{in } H^"),
    (r"\text{ 中成立。}", "."),
    (r"\text{定义于 }", r"\text{on }"),
    (r"\text{在每个 }a_j\text{ 处正则}", r"\text{is regular at every }a_j"),
    (r"\text{带标架}", r"\mathrm{framed}"),
    (r"\text{无标架}", r"\mathrm{unframed}"),
)


def normalized_display(line):
    for chinese, english in HANDLED_WORDS:
        line = line.replace(chinese, english)
    return line.rstrip()


def tokens(line):
    # Citation locators can be translated. Compare their numbers separately.
    ids = re.findall(r"\\cite\[([^]]*)\]", line)
    numbers = re.findall(r"\b[A-Z]?\d+(?:\.\d+)*\b", " ".join(ids))
    line = re.sub(r"\\cite\[[^]]*\]", r"\\cite", line)
    return Counter(TOKEN.findall(line)), STRUCTURE.findall(line), numbers


def balanced(source, position):
    while position < len(source) and source[position].isspace():
        position += 1
    if source[position] != "{":
        raise ValueError("Expected a braced language argument")
    start, depth = position + 1, 1
    for i in range(start, len(source)):
        if source[i-1] == "\\":
            continue
        depth += (source[i] == "{") - (source[i] == "}")
        if depth == 0:
            return source[start:i], i + 1
    raise ValueError("Unbalanced language argument")


def shared(path):
    source = path.read_text(encoding="utf-8")
    count = 0
    for found in re.finditer(r"\\Bi(?=\{)", source):
        en, offset = balanced(source, found.end())
        zh, _ = balanced(source, offset)
        if tokens(en) != tokens(zh):
            raise ValueError((path.name, en[:40], tokens(en), tokens(zh)))
        count += 1
    return count


def check():
    sections = re.findall(r"^\\sect\{([a-z0-9]+)\}", (TEX/"paper.tex").read_text(), re.M)
    if len(sections) != 15 or len(set(sections)) != 15:
        raise ValueError("Expected 15 sections")
    for lang in ("en", "zh"):
        if {p.stem for p in (TEX/lang).glob("*.tex")} != set(sections):
            raise ValueError("Section inventory differs")
    lines = inline = displays = passages = 0
    for section in sections:
        name = section + ".tex"
        a, b = [(TEX/lang/name).read_text(encoding="utf-8").splitlines()
                for lang in ("en", "zh")]
        if len(a) != len(b):
            raise ValueError((section, len(a), len(b)))
        display = False
        for number, (en, zh) in enumerate(zip(a, b), start=1):
            lines += 1
            if OPEN.match(en):
                display = True
                displays += 1
            if display:
                if en.rstrip() != normalized_display(zh):
                    raise ValueError(("Display", name, number, en, zh))
            else:
                if tokens(en) != tokens(zh):
                    raise ValueError(("Passage", name, number, tokens(en), tokens(zh)))
                if bool(en.strip()) != bool(zh.strip()):
                    raise ValueError(("Paragraph break", name, number))
                if re.search("[\u3400-\u9fff]", zh):
                    passages += 1
                inline += len(re.findall(r"\$[^$]+\$", en))
            if CLOSE.match(en):
                display = False
        if display:
            raise ValueError(("Unclosed display", name))
    count = sum(shared(TEX/name) for name in ("paper.tex", "significance.tex", "style.tex"))
    print(f"{len(sections)} sections, {lines} aligned lines, {passages} Chinese text lines")
    print(f"{displays} display environments, {inline} inline formulas, {count} shared pairs")
    print("Mathematics, cross-references, citation keys and section structure agree")


if __name__ == "__main__":
    check()
