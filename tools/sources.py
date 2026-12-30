"""Turn books and papers into page-numbered text once, then search them.

    python3 tools/sources.py add <file.pdf> [more.pdf ...]
    python3 tools/sources.py find <regex> [name part] [--context N]
    python3 tools/sources.py page <name part> <first> [last]
    python3 tools/sources.py missing

`add` reads the text layer and runs OCR only on pages where that layer is
missing or garbled. Page numbers are PDF pages. Tesseract cannot read
equations, so look at the page image before quoting one from an OCR page.

`missing` lists the sources in book/sources.json that have no local copy, leaving
out web pages, blogs, docs, code and data. A book or note whose url is not a PDF
is a web page. A copy is any file in
library/papers/<id>/, or the path under library/ that the record's `file` names.
A .pdf that is not a PDF, such as a saved error page, is no copy.
"""

import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urlsplit

REPO = Path(__file__).resolve().parent.parent
ROOT = REPO / "library"
TEXT = ROOT / "text"
# Pages run in parallel, so each Tesseract process gets one thread.
os.environ["OMP_THREAD_LIMIT"] = "1"
COMMON = set("the of and a to in is that for we with as this by are on it be from".split())
# Tags of sources that are read online and need no copy.
ONLINE = {"web", "blog", "docs", "code", "data"}


def run(*args):
    done = subprocess.run([str(a) for a in args], capture_output=True, text=True, errors="replace")
    if done.returncode:
        sys.exit(f"{args[0]} failed: {done.stderr.strip()[-300:]}")
    return done.stdout


def readable(page):
    """English prose has many short common words. A broken font map has none."""
    words = re.findall(r"[A-Za-z]+", page)
    if len(words) < 40:
        return False
    return sum(w.lower() in COMMON for w in words) / len(words) > 0.08


def ocr(pdf, number):
    with tempfile.TemporaryDirectory() as folder:
        stem = Path(folder) / "page"
        run("pdftoppm", "-r", 200, "-gray", "-f", number, "-l", number, "-singlefile", "-png", pdf, stem)
        return run("tesseract", f"{stem}.png", "-", "--psm", 1)


def name_of(pdf):
    # Papers are saved as library/papers/<id>/paper.pdf, so the folder names them.
    raw = pdf.parent.name if pdf.stem == "paper" else pdf.stem
    return re.sub(r"[^\w.-]+", "-", raw).strip("-").lower()


def add(pdf):
    pdf = Path(pdf).resolve()
    out = TEXT / f"{name_of(pdf)}.txt"
    if out.exists() and out.stat().st_mtime > pdf.stat().st_mtime:
        print(f"{out.stem}: ready")
        return
    pages = run("pdftotext", "-layout", pdf, "-").split("\f")[:-1]
    count = int(re.search(r"^Pages:\s+(\d+)", run("pdfinfo", pdf), re.M).group(1))
    if len(pages) != count:
        # Some fonts map a glyph to a form feed, which would shift every later page number.
        with ThreadPoolExecutor(6) as pool:
            pages = [text.replace("\f", " ") for text in
                     pool.map(lambda i: run("pdftotext", "-layout", "-f", i, "-l", i, pdf, "-"), range(1, count + 1))]
    # A short page is OCRed only if its text is not simply a heading or a table.
    broken = [i for i, page in enumerate(pages) if not readable(page)
              and (len(page.split()) > 150 or not re.search(r"[A-Za-z]{3}", page))]
    with ThreadPoolExecutor(6) as pool:
        for i, text in zip(broken, pool.map(lambda i: ocr(pdf, i + 1), broken)):
            if len(text.split()) > 10:
                pages[i] = "[OCR]\n" + text
    TEXT.mkdir(parents=True, exist_ok=True)
    out.write_text("\f".join(pages))
    print(f"{out.stem}: {len(pages)} pages, {len(broken)} read with OCR")


def matching(part):
    files = [f for f in sorted(TEXT.glob("*.txt")) if part.lower() in f.stem]
    return files or sys.exit(f"No text matches {part!r}. Run `add` first.")


def find(pattern, part, context):
    rule = re.compile(pattern, re.I)
    for file in matching(part):
        for number, page in enumerate(file.read_text().split("\f"), 1):
            lines = page.splitlines()
            for i, line in enumerate(lines):
                if rule.search(line):
                    near = lines[max(0, i - context): i + context + 1]
                    print(f"{file.stem} p{number}: " + " / ".join(re.sub(r"\s+", " ", x).strip() for x in near if x.strip()))


def show(part, first, last):
    files = matching(part)
    exact = [f for f in files if f.stem == part.lower()]
    if len(exact or files) > 1:
        sys.exit("Several match: " + ", ".join(f.stem for f in files))
    file = (exact or files)[0]
    pages = file.read_text().split("\f")
    for number in range(first, min(last, len(pages)) + 1):
        print(f"== {file.stem} PDF p. {number}\n{pages[number - 1].strip()}\n")


def is_copy(path):
    return path.is_file() and (path.suffix != ".pdf" or b"%PDF" in path.open("rb").read(1024))


def has_copy(key, source):
    if "file" in source:
        return is_copy(ROOT / source["file"])
    return any(is_copy(p) for p in (ROOT / "papers" / key).rglob("*"))


def read_online(source):
    if source["tag"] in {"book", "notes"}:
        return not urlsplit(source["url"]).path.endswith(".pdf")
    return source["tag"] in ONLINE


def missing():
    sources = json.loads((REPO / "book/sources.json").read_text())
    gone = [key for key, source in sources.items()
            if not read_online(source) and not has_copy(key, source)]
    for key in sorted(gone):
        print(f"{key}: {sources[key]['title']} <{sources[key]['url']}>")
    print(f"{len(gone)} missing", file=sys.stderr)


parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
commands = parser.add_subparsers(dest="command", required=True)
c = commands.add_parser("add")
c.add_argument("pdf", nargs="+")
c = commands.add_parser("find")
c.add_argument("pattern")
c.add_argument("name", nargs="?", default="")
c.add_argument("--context", type=int, default=0)
c = commands.add_parser("page")
c.add_argument("name")
c.add_argument("first", type=int)
c.add_argument("last", type=int, nargs="?")
commands.add_parser("missing")
args = parser.parse_args()
if args.command == "add":
    failed = []
    for item in args.pdf:
        try:
            add(item)
        except SystemExit as problem:  # one damaged file must not stop the rest
            failed.append(f"{item}: {problem}")
    if failed:
        sys.exit("\n".join(failed))
elif args.command == "missing":
    missing()
elif args.command == "find":
    find(args.pattern, args.name, args.context)
else:
    show(args.name, args.first, args.last or args.first)
