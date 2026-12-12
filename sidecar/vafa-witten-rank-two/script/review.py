"""Review an anonymous copy using the standard library and Poppler."""

import argparse
import hashlib
from pathlib import Path
import re
import subprocess
import sys

sys.dont_write_bytecode = True
import parallel

ROOT = Path(__file__).resolve().parents[1]
TEX = ROOT / "tex"
AUX = TEX / ".aux"
PDF = ROOT / "output" / "pdf"
DOCS = ("paper-en", "paper-zh", "significance-en", "significance-zh")
ERRORS = re.compile(
    r"^!|Missing character:|Overfull \\[hv]box|Underfull \\[hv]box|"
    r"(?:LaTeX|Package \S+|Class \S+|Font) (?:Font )?(?:Error|Warning):|"
    r"undefined (?:references|citations)|multiply defined|Rerun to get",
    re.MULTILINE,
)


def check(value, context):
    if not value:
        raise ValueError(context)


def inspect(*args):
    return subprocess.check_output(args, cwd=ROOT, text=True, encoding="utf-8")


def forbidden(text):
    return any(fragment in text for fragment in (
        str(ROOT), str(Path.home()) + "/", "file://", "localhost", "127.0.0.1",
        "\ufffd", "??", "FIXME", "TODO",
    ))


def read_pdf(path):
    info = inspect("pdfinfo", path)
    data = dict(re.findall(r"^([\w ]+):[ \t]*(.*)$", info, re.M))
    check(not data.get("Author", "").strip(), (path.name, "author"))
    check("Vafa" in data["Title"] and "Witten" in data["Title"], "missing title")
    check(data["Encrypted"].startswith("no"), "encrypted")
    check(data["JavaScript"] == "no", "active content")
    check(data["Form"] == "none", "unexpected form")
    lang = path.stem.split("-")[-1]
    check(bool(re.search(r"[\u3400-\u9fff]", data["Title"])) == (lang == "zh"),
          (path.name, "title language"))
    pages = int(data["Pages"])
    short = path.stem.startswith("significance")
    check((pages == 2 if short else pages >= 30), (path.name, pages))
    fonts = inspect("pdffonts", path).splitlines()[2:]
    check(fonts and all(row.split()[-5:-3] == ["yes", "yes"] for row in fonts),
          (path.name, "expected embedded font subsets"))
    text = inspect("pdftotext", "-layout", path, "-")
    check(text.count("\f") == pages, (path.name, "page count"))
    check(all(len(part.strip()) > 100 for part in text.rstrip("\f").split("\f")),
          (path.name, "short or empty page"))
    urls = inspect("pdfinfo", "-url", path)
    links = set(re.findall(r"https?://\S+", urls))
    check(links and all(link.startswith("https://") for link in links),
          (path.name, "link"))
    check(not forbidden(info + urls + text), (path.name, "metadata, link, text or cross-reference"))
    raw = path.read_bytes()
    check(not any(token in raw for token in (b"/Launch", b"/EmbeddedFile", b"/JavaScript")),
          (path.name, "unexpected attachment or executable"))
    if not short:
        tokens = ("定理", "参考文献") if lang == "zh" else ("Theorem", "References")
        check(all(word in text for word in tokens), (path.name, tokens))
        check(re.search(r"9\.3\s+", text), (path.name, "missing example"))
    print(f"{path.name}   {pages} pages   {len(links)} distinct source links")
    return links


def read_build(name):
    log = (AUX / f"{name}.log").read_text(encoding="utf-8", errors="replace")
    error = ERRORS.search(log)
    check(not error, (name, log[error.start():error.start()+170]) if error else "")
    check("Output written on" in log, (name, "incomplete log"))
    aux = (AUX / f"{name}.aux").read_text(encoding="utf-8")
    labels = re.findall(r"^\\newlabel\{([^}]+)\}\{\{([^}]+)\}", aux, re.M)
    check(len(labels) == len(dict(labels)), "duplicate label")
    cited = set(re.findall(r"^\\citation\{([^}]*)\}", aux, re.M))
    bibliography = dict(re.findall(r"^\\bibcite\{([^}]+)\}\{(\d+)\}", aux, re.M))
    check(cited == set(bibliography), (name, "unused or unresolved", cited ^ set(bibliography)))
    if name.startswith("paper"):
        mapping = dict(labels)
        for key, number in {
            "thm:horizontal": "1.1", "pair:reduction": "2.1",
            "mom:numerical": "5.5", "thm:algebraic": "6.1", "thm:blowup": "6.2",
            "def:twisted": "7.2", "thm:duality": "8.1", "eq:coset": "8.2",
            "app:transfer": "A.2", "hec:recursion": "B.1", "exc:moment": "D.1",
            "dim:uniform": "E.1", "gau:identity": "F.2", "des:theorem": "G.1",
        }.items():
            check(mapping.get(key) == number, (name, key, number))
        check(len(cited) >= 30, (name, "incomplete reference list"))
    print(f"{name}   {len(labels)} labels   {len(cited)} cited works   clean log")
    sections = re.findall(r"\\contentsline\s*\{(section|subsection)\}\{\\numberline\s*\{([^}]+)\}", aux)
    if name.startswith("paper"):
        check(("subsection", "9.3") in sections, (name, "missing example"))
    return dict(labels), bibliography, sections


def verify_hashes():
    manifest = PDF / "SHA256SUMS"
    entries = manifest.read_text(encoding="ascii").splitlines()
    check(len(entries) == len(DOCS), "expected one checksum for each PDF")
    for name in DOCS:
        pdf = PDF / (name + ".pdf")
        digest = hashlib.sha256(pdf.read_bytes()).hexdigest()
        check(f"{digest}  {pdf.name}" in entries, (name, "checksum mismatch"))
    print("Reference PDF digests match")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build", action="store_true", help="use rebuilt PDFs, TeX logs and label data")
    args = parser.parse_args()
    check(not parallel.check(), "check the parallel passages")
    for path in sorted(TEX.glob("*.tex")):
        check(not forbidden(path.read_text(encoding="utf-8")), (path.name, "unexpected text"))
    if not args.build:
        verify_hashes()
    base = AUX if args.build else PDF
    urls = {doc: read_pdf(base / (doc + ".pdf")) for doc in DOCS}
    for stem in ("paper", "significance"):
        a, b = stem + "-en", stem + "-zh"
        check(urls[a] == urls[b], (stem, "language-specific links", urls[a] ^ urls[b]))
        if args.build:
            check(read_build(a) == read_build(b), (stem, "labels or bibliography differ"))
    check(urls["significance-en"] <= urls["paper-en"], "unmatched source in significance note")


if __name__ == "__main__":
    main()
