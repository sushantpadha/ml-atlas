"""Move the untracked .sources/ into library/. Run once in the main checkout.

    python3 docs/migration/move-library.py [--dry-run] [--root <checkout>]

.sources/<id>/ goes to library/papers/<id>/, .sources/text/ to library/text/ and
the rest to library/other/. Known bad copies go to library/other/bad/. Every move
is a rename, so nothing is deleted or copied. When a target file exists, the
incoming one is kept beside it as name~1.ext and reported.
"""

import argparse
import json
import os
import subprocess
import sys
from collections import Counter
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
# HTML pages saved as PDFs, the wrong paper, and another edition than the one cited.
BAD = [
    ".sources/esl",
    ".sources/rhul",
    ".sources/minderer21",
    ".sources/text/minderer21.txt",
    "library/books/islp_website.pdf",
]


def known_ids():
    """Source ids, and the folder names that matching found under another name."""
    ids = set(json.loads((REPO / "book/sources.json").read_text()))
    matches = json.loads((REPO / "docs/migration/library-matches.json").read_text())
    ids.update(Path(m["path"]).parent.name for m in matches.values() if m["path"])
    return ids - {"text", "books"}


def is_paper(folder, ids):
    if not folder.is_dir() or folder.is_symlink():
        return False
    # Besides ids, a folder holding one saved source counts.
    saved = ("paper.*", "page.*", "*.html", "code.py.txt", "notes.md", f"{folder.name}.pdf")
    return folder.name in ids or any(any(folder.glob(p)) for p in saved)


def free_name(target):
    n = 1
    while True:
        candidate = target.with_name(f"{target.stem}~{n}{target.suffix}")
        if not os.path.lexists(candidate):
            return candidate
        n += 1


def move(source, target, root, dry, counts):
    show = lambda p: p.relative_to(root)
    if os.path.lexists(target):
        if all(p.is_dir() and not p.is_symlink() for p in (source, target)):
            print(f"merge: {show(source)} into existing {show(target)}")
            for child in sorted(source.iterdir()):
                move(child, target / child.name, root, dry, counts)
            return
        kept = free_name(target)
        print(f"kept both: {show(target)} exists, {show(source)} goes to {show(kept)}")
        counts["kept both"] += 1
        target = kept
    if dry:
        print(f"{show(source)} -> {show(target)}")
    else:
        target.parent.mkdir(parents=True, exist_ok=True)
        os.rename(source, target)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--root", type=Path, default=REPO)
    args = parser.parse_args()
    root = args.root.resolve()
    old, library = root / ".sources", root / "library"
    dry = args.dry_run

    tracked = subprocess.run(
        ["git", "-C", str(root), "ls-files", ".sources"], capture_output=True, text=True
    ).stdout.split()
    if tracked and not dry:
        sys.exit(f"git still tracks {len(tracked)} files under .sources/. Merge the move first.")

    counts = Counter({k: 0 for k in ("set aside", "papers", "text", "other", "kept both")})
    set_aside = set()
    for name in BAD:
        source = root / name
        if not os.path.lexists(source):
            continue
        set_aside.add(source)
        counts["set aside"] += 1
        rest = Path(name).relative_to(".sources" if name.startswith(".sources/") else "library")
        move(source, library / "other/bad" / rest, root, dry, counts)

    ids = known_ids()
    text = old / "text"
    if text.is_dir():
        for child in sorted(text.iterdir()):
            if child not in set_aside:
                counts["text"] += 1
                move(child, library / "text" / child.name, root, dry, counts)
    if old.is_dir():
        for child in sorted(old.iterdir()):
            if child == text or child in set_aside:
                continue
            kind = "papers" if is_paper(child, ids) else "other"
            counts[kind] += 1
            move(child, library / kind / child.name, root, dry, counts)

    print(("Would move: " if dry else "Moved: ") + ", ".join(f"{k} {v}" for k, v in counts.items()))


if __name__ == "__main__":
    main()
