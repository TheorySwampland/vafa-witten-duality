# /// script
# requires-python = ">=3.10"
# dependencies = ["pypdf==7.3.1"]
# ///
"""Check a reference or newly typeset edition. Needs Poppler and pypdf."""

from collections import Counter
from hashlib import sha256
from pathlib import Path
import argparse
import re
import subprocess
import sys
from urllib.parse import urlsplit

from pypdf import PdfReader

sys.dont_write_bytecode = True
import parallel

ROOT = Path(__file__).resolve().parents[1]
TEX = ROOT / "tex"
PDF = ROOT / "output" / "pdf"
AUX = TEX / ".aux"
DOCS = ("paper-en", "paper-zh", "significance-en", "significance-zh")
WARNING = re.compile(
    r"^!|Missing character:|(?:Over|Under)full \\[hv]box|"
    r"(?:LaTeX|Class \S+|Package \S+|Font) (?:Font )?(?:Warning|Error):|"
    r"undefined (?:citations|references)|multiply defined|Rerun to get",
    re.MULTILINE,
)


def require(ok, message):
    if not ok:
        raise ValueError(message)


def inspect(*args):
    return subprocess.check_output(args, cwd=ROOT, encoding="utf-8")


def check_text(text, key):
    bad = (str(Path.home()) + "/", str(ROOT) + "/", "file://", "localhost",
           ".local/", "127.0.0.1", "\ufffd", "??", "TODO", "FIXME")
    for part in bad:
        require(part not in text, (key, "unexpected text", part))
    require(not re.search(r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}", text),
            (key, "email address"))


def check_hashes():
    lines = (PDF / "SHA256SUMS").read_text(encoding="ascii").splitlines()
    names = [name + ".pdf" for name in DOCS]
    expected = [sha256((PDF / name).read_bytes()).hexdigest()+"  "+name for name in names]
    require(sorted(lines) == sorted(expected), "Reference PDF digest mismatch")
    print("Four reference PDF digests match")


def check_pdf(path):
    doc = PdfReader(path)
    info = inspect("pdfinfo", path)
    require(not doc.is_encrypted, (path.name, "encryption"))
    require(not (doc.metadata.author or "").strip(), (path.name, "author"))
    require(not doc.attachments, (path.name, "unexpected attachment"))
    require(re.search(r"^JavaScript:\s+no$", info, re.M), (path.name, "active content"))
    require(re.search(r"^Form:\s+none$", info, re.M), (path.name, "form"))
    lang = "zh-CN" if path.stem.endswith("-zh") else "en"
    require(doc.root_object.get("/Lang") == lang, (path.name, "language"))
    title = doc.metadata.title
    require("Vafa" in title and "Witten" in title, (path.name, "title"))
    require(bool(re.search(r"[\u3400-\u9fff]", title)) == (lang == "zh-CN"),
            (path.name, "title language"))
    check_text(info + str(doc.metadata), path.name)
    fonts = inspect("pdffonts", path).splitlines()[2:]
    require(fonts and all(line.split()[-5:-3] == ["yes", "yes"] for line in fonts),
            (path.name, "unembedded or unsubsetted font"))
    text = inspect("pdftotext", "-layout", path, "-")
    check_text(text, path.name)
    require(text.count("\f") == len(doc.pages), (path.name, "text extraction"))
    require(all(len(page.strip()) > 120 for page in text.rstrip("\f").split("\f")),
            (path.name, "empty page"))
    paper = path.stem.startswith("paper")
    require(len(doc.pages) >= 75 if paper else len(doc.pages) == 2,
            (path.name, "unexpected length"))
    require("558" in text and "a722fedb" in text, (path.name, "example or version"))
    require("Lean" in text and "Comparator" in text, (path.name, "scope"))
    destinations = doc.named_destinations
    if paper:
        require(doc.outline and all("section."+str(n) in destinations for n in range(1, 16)),
                (path.name, "outline"))
        require("参考文献" in text if lang == "zh-CN" else "References" in text,
                (path.name, "bibliography"))
    for target in destinations.values():
        number = doc.get_destination_page_number(target)
        require(number is not None and 0 <= number < len(doc.pages),
                (path.name, "bad destination"))
    internal = 0
    links = set()
    for page in doc.pages:
        for annot in page.get("/Annots", []):
            obj = annot.get_object()
            action = obj.get("/A", {})
            if action.get("/S") == "/GoTo":
                target = action["/D"]
                require(target in destinations, (path.name, "broken link", target))
                internal += 1
            else:
                require(action.get("/S") == "/URI", (path.name, "unexpected action"))
                url = str(action["/URI"])
                parts = urlsplit(url)
                require(parts.scheme == "https" and not parts.username and parts.hostname in {
                    "arxiv.org", "www.e-periodica.ch", "doi.org", "webhomes.maths.ed.ac.uk",
                    "archive.mpim-bonn.mpg.de", "people.math.harvard.edu",
                }, (path.name, "unrecognized source", url))
                if parts.hostname == "arxiv.org":
                    require(re.search(r"v[1-9]\d*$", parts.path), (path.name, "unpinned source", url))
                links.add(url)
    if paper:
        require(internal > 400 and len(links) >= 44, (path.name, "citation inventory"))
    print(f"{path.name}   {len(doc.pages)} pages, {internal} internal jumps, {len(links)} distinct source links")
    return links


def check_build(name):
    log = (AUX / (name + ".log")).read_text(encoding="utf-8", errors="replace")
    match = WARNING.search(log)
    if match:
        raise ValueError((name, log[match.start():match.start()+185]))
    require("Output written on" in log, (name, "incomplete log"))
    aux = (AUX / (name + ".aux")).read_text(encoding="utf-8")
    entries = re.findall(r"^\\newlabel\{([^}]+)\}\{\{([^}]+)\}", aux, re.M)
    labels = dict(entries)
    require(len(entries) == len(labels), (name, "duplicate labels"))
    calls = Counter(key for group in re.findall(r"^\\citation\{([^}]+)\}", aux, re.M)
                    for key in group.split(","))
    refs = dict(re.findall(r"^\\bibcite\{([^}]+)\}\{(\d+)\}", aux, re.M))
    require(set(calls) == set(refs), (name, "unused or missing references", set(calls)^set(refs)))
    sections = []
    if name.startswith("paper"):
        toc = (AUX / (name + ".toc")).read_text(encoding="utf-8")
        sections = re.findall(r"\\contentsline\s*\{(\w+)\}\{\\numberline\s*\{([^}]+)\}", toc)
        for key, expected in {
            "formula:main": "1.1", "formula:sector": "1.2", "formula:law": "1.2",
            "formula:answer": "1.13", "formula:quintic": "1.6", "surface:horizontal": "2.1",
            "hecke:rule": "3.1", "operator:theorem": "4.1", "haar:theorem": "6.1",
            "transport:main": "8.2", "transport:thickening": "8.6", "transport:cone": "8.7",
            "transport:bm": "8.8", "wall:split": "9.2", "brauer:source": "10.1",
            "test:comparison": "11.2", "reconstruction:theorem": "12.1",
            "reconstruction:application": "12.13", "vertical:theorem": "13.1",
            "sec:continuation": "14", "sec:duality": "15",
        }.items():
            require(labels.get(key) == expected, (name, key, "numbering"))
        require(len(refs) == 44 and len(sections) > 80, (name, "incomplete source"))
    print(f"{name}   clean log, {len(labels)} labels, {len(refs)} cited works")
    return labels, refs, calls, sections


def main():
    options = argparse.ArgumentParser(description=__doc__)
    options.add_argument("--build", action="store_true", help="inspect new PDFs, logs and auxiliaries")
    args = options.parse_args()
    parallel.check()
    for file in TEX.rglob("*.tex"):
        if AUX not in file.parents:
            check_text(file.read_text(encoding="utf-8"), file.name)
    if not args.build:
        check_hashes()
    directory = AUX if args.build else PDF
    links = {name: check_pdf(directory/(name+".pdf")) for name in DOCS}
    for prefix in ("paper", "significance"):
        en, zh = prefix+"-en", prefix+"-zh"
        require(links[en] == links[zh], (prefix, "different sources"))
        if args.build:
            require(check_build(en) == check_build(zh), (prefix, "edition mismatch"))
    require(links["significance-en"] <= links["paper-en"], "missing article source")


if __name__ == "__main__":
    main()
