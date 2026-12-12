"""Make a review tree from an explicit list. The source tree is never modified."""

from pathlib import Path
from textwrap import dedent
import argparse
import re

ROOT = Path(__file__).resolve().parents[1]
FILES = (
    "README.md", "mapping.md", "version.md", "NOTICE.md",
    "script/build.sh", "script/parallel.py", "script/example.py", "script/review.py",
    "output/pdf/SHA256SUMS",
)
ENTRIES = ("paper-en", "paper-zh", "significance-en", "significance-zh")


def article_files():
    # Read only literal \input commands, including those of the shared layout.
    todo = list(ENTRIES)
    seen = set()
    while todo:
        name = todo.pop()
        if name in seen:
            continue
        seen.add(name)
        path = Path("tex", name + ".tex")
        yield path
        text = (ROOT / path).read_text(encoding="utf-8")
        todo.extend(re.findall(r"\\input\{([a-z-]+)\}", text))


def content(path):
    source = ROOT / path
    if source.is_symlink() or not source.resolve().is_relative_to(ROOT):
        raise ValueError(path)
    if path == Path("tex/style.tex"):
        text = source.read_text(encoding="utf-8")
        # Keep the standard amsthm branch, without the optional site package.
        first = text.index("\\IfFileExists{")
        begin = text.index("\n", first) + 1
        end = text.index("\n}\n\\ifZH", begin)
        plain = dedent(text[begin:end])
        if r"\usepackage{amsthm}" not in plain:
            raise ValueError("Cannot identify the standalone theorem definitions")
        return (text[:first] + plain + text[end+2:]).encode("utf-8")
    if path == Path("README.md"):
        return source.read_text(encoding="utf-8").split("\n## 独立副本", 1)[0].encode("utf-8")
    if path == Path("version.md"):
        # Public sources and proof digests suffice without the private revision history.
        text = source.read_text(encoding="utf-8")
        first = text.index("* 较早的第二份")
        end = text.index("| 数学笔记", first)
        text = text[:first] + text[end:]
        first = text.index("版本复核札记的")
        end = text.index("## 文献边界", first)
        return (text[:first] + text[end:]).encode("utf-8")
    return source.read_bytes()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name", nargs="?", default="review", help="new directory in output")
    args = parser.parse_args()
    if not re.fullmatch(r"review(?:-[a-z0-9]+)?", args.name):
        parser.error("use review or review-<suffix> with lowercase letters or digits")
    target = ROOT / "output" / args.name
    if target.exists() or target.is_symlink() or target.parent.is_symlink():
        parser.error("use a new review directory")
    paths = [Path(name) for name in FILES] + sorted(article_files())
    paths.extend(Path("output/pdf", name + ".pdf") for name in ENTRIES)
    data = {path: content(path) for path in paths}
    target.mkdir()
    for path, body in data.items():
        final = target / path
        final.parent.mkdir(exist_ok=True, parents=True)
        final.write_bytes(body)
    print(f"{len(data)} files in {target.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
