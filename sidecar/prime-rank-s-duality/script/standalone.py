"""Export the two articles and two notes as a self-contained, local review copy.

The archive contains an explicit, audited set of sources and documents. It has
no file-system owner, path from the build host, Git data, or auxiliary files.
"""

import argparse
from hashlib import sha256
from pathlib import Path, PurePosixPath
import re
from textwrap import dedent
import zipfile

ROOT = Path(__file__).resolve().parents[1]
FILES = (
    "README.md", "mapping.md", "version.md", "NOTICE.md",
    "script/build.sh", "script/example.py", "script/period.py", "script/cusp.py",
    "script/parallel.py", "script/review.py",
    "tex/paper.tex", "tex/significance.tex", "tex/style.tex", "tex/reference.tex",
    "output/pdf/SHA256SUMS",
)
DOCS = ("paper-en", "paper-zh", "significance-en", "significance-zh")
PACKAGE = "prime-rank-s-duality"


def contents(path):
    f = ROOT / path
    if f.is_symlink() or not f.resolve().is_relative_to(ROOT):
        raise ValueError(path)
    if path.suffix not in (".tex", ".md"):
        return f.read_bytes()
    text = f.read_text(encoding="utf-8")
    if path.name == "style.tex":
        # Use just the standard theorem environments in the portable tree.
        first = text.index(r"\IfFileExists{")
        begin = text.index("\n", first) + 1
        end = text.index("\n}\n\\ifZH", begin)
        plain = dedent(text[begin:end])
        if r"\usepackage{amsthm}" not in plain:
            raise ValueError("Missing standard theorem definitions")
        text = text[:first] + plain + text[end+2:]
    if path.name == "README.md":
        text = text.split("\n## 本地导出", 1)[0].rstrip() + "\n"
    if path.name == "version.md":
        text = text.split("\n## 归档记录", 1)[0].rstrip() + "\n"
    return text.encode("utf-8")


def inventory():
    files = [Path(name) for name in FILES]
    for doc in DOCS:
        files.extend([Path("tex", doc+".tex"), Path("output/pdf", doc+".pdf")])
    paper = (ROOT/"tex/paper.tex").read_text(encoding="utf-8")
    names = re.findall(r"^\\sect\{([a-z0-9]+)\}", paper, re.M)
    if len(names) != 15 or len(set(names)) != 15:
        raise ValueError("Incomplete section list")
    for lang in ("en", "zh"):
        files.extend(Path("tex", lang, name+".tex") for name in names)
    return {p: contents(p) for p in sorted(files)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name", nargs="?", default="review", help="review or review-<suffix>")
    name = parser.parse_args().name
    if not re.fullmatch(r"review(?:-[a-z0-9]+)?", name):
        parser.error("choose review or review-<suffix> with a lowercase alphanumeric suffix")
    output = ROOT / "output"
    dest = output / name
    bundle = output / (name+"-archive")
    if output.is_symlink() or any(p.exists() or p.is_symlink() for p in (dest, bundle)):
        parser.error("choose a fresh target")
    files = inventory()
    dest.mkdir()
    for path, body in files.items():
        target = dest / path
        target.parent.mkdir(exist_ok=True, parents=True)
        target.write_bytes(body)
    bundle.mkdir()
    archive = bundle / (PACKAGE + ".zip")
    with zipfile.ZipFile(archive, "x") as out:
        for path, body in files.items():
            record = zipfile.ZipInfo(str(PurePosixPath(PACKAGE)/path), (2026, 12, 12, 0, 0, 0))
            record.create_system = 3
            record.external_attr = 0o100644 << 16
            out.writestr(record, body, compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
    with zipfile.ZipFile(archive, "r") as check:
        if check.testzip() is not None or check.comment or len(check.namelist()) != len(files):
            raise ValueError("Damaged archive")
        for path, body in files.items():
            info = check.getinfo(str(PurePosixPath(PACKAGE)/path))
            if info.comment or info.extra or check.read(info) != body:
                raise ValueError(path)
    sha = sha256(archive.read_bytes()).hexdigest()
    (bundle/"SHA256SUMS").write_text(sha+"  "+archive.name+"\n", encoding="ascii")
    print(f"{len(files)} files in {dest.relative_to(ROOT)}")
    print(sha, archive.relative_to(ROOT))


if __name__ == "__main__":
    main()
