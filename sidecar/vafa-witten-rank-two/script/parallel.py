"""Compare the two readings of the TeX source without expanding TeX macros."""

from collections import Counter
from pathlib import Path
import re
import sys

TEX = Path(__file__).resolve().parents[1] / "tex"
BILINGUAL = re.compile(r"\\Bi\s*(?=\{)")
INLINE = re.compile(r"(?<!\\)\$([^$]*)\$")
LABEL = re.compile(r"\\(?:ref|eqref|Theorem|Lemma)\{([^}]+)\}")
CITE = re.compile(r"\\cite(?:\[[^]]*\])?\{([^}]+)\}")


def group(text, pos):
    while pos < len(text) and text[pos].isspace():
        pos += 1
    if text[pos] != "{":
        raise ValueError(f"expected an argument at {pos}")
    first = pos + 1
    depth = 1
    pos += 1
    while pos < len(text):
        if text[pos] == "\\":
            pos += 2
            continue
        if text[pos] == "{":
            depth += 1
        if text[pos] == "}":
            depth -= 1
            if depth == 0:
                return text[first:pos], pos + 1
        pos += 1
    raise ValueError(f"unterminated argument at {first}")


def pairs(text):
    pos = 0
    while match := BILINGUAL.search(text, pos):
        en, pos = group(text, match.end())
        zh, pos = group(text, pos)
        yield text.count("\n", 0, match.start()) + 1, en, zh


def math_tokens(text):
    for part in INLINE.findall(text):
        part = re.sub(r"\\text\{[^{}]*\}", "", part)
        yield re.sub(r"\s+|\\[,;! ]", "", part)


def check():
    count = 0
    bad = 0
    for path in sorted(TEX.glob("*.tex")):
        text = path.read_text(encoding="utf-8")
        for line, en, zh in pairs(text):
            count += 1
            if not en.strip() or not zh.strip() or re.search(r"[\u3400-\u9fff]", en):
                print(path.name, line, "language", en[:60], zh[:30])
                bad += 1
            for label, extract in (
                ("math", math_tokens),
                ("reference", LABEL.findall),
                ("citation", CITE.findall),
            ):
                a, b = Counter(extract(en)), Counter(extract(zh))
                if a != b:
                    print(path.name, line, label, list((a-b).elements()), list((b-a).elements()))
                    bad += 1
    print(f"{count} bilingual passages, {bad} differences in inline math, keys or language markers")
    return bad


if __name__ == "__main__":
    sys.exit(bool(check()))
