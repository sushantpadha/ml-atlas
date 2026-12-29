"""Fill in missing titles, authors and years in src/bibliography.json.

Reads arXiv's API for arXiv links (title, authors, year) and the page's
<title> for untitled web pages. PDFs are left alone. Follows the naming
rules in docs/briefs/references.md. Run it by hand, since it needs the network.
"""

import concurrent.futures as cf
import html
import json
import re
import time
import urllib.parse
import urllib.request

PATH = "src/bibliography.json"
# Titles of bot checks, error pages and placeholders.
BLOCKED = r"(?i)just a moment|not a bot|robot|not found|access denied|forbidden|redirect|client challenge|sign in|^dspace$"
AGENT = {"User-Agent": "Mozilla/5.0 bibliography-titles"}
PARTICLES = {"van", "von", "de", "del", "della", "di", "du", "la", "le", "ter", "ten", "den", "da", "dos", "das"}


def get(url, limit=400_000):
    with urllib.request.urlopen(urllib.request.Request(url, headers=AGENT), timeout=30) as r:
        return r.read(limit), r.headers.get_content_type()


def guessed(entry):
    parts = urllib.parse.urlsplit(entry["url"])
    host = parts.hostname
    last = [p for p in parts.path.split("/") if p]
    return entry["title"] in (host, f"{last[-1]} ({host})" if last else host)


def clean(text):
    return " ".join(html.unescape(text).split())


def surname(name):
    tokens = clean(name).split()
    if not tokens:
        return ""
    last = tokens[-1]
    if len(tokens) >= 2 and tokens[-2].lower() in PARTICLES:
        # Keep short lowercase surname prefixes like "van den Oord"
        start = len(tokens) - 2
        while start > 0 and tokens[start - 1].lower() in PARTICLES:
            start -= 1
        return " ".join(tokens[start:])
    return last


def format_arxiv_authors(names):
    surnames = [surname(n) for n in names if surname(n)]
    if not surnames:
        return None
    if len(surnames) == 1:
        return surnames[0]
    if len(surnames) == 2:
        return f"{surnames[0]} & {surnames[1]}"
    return f"{surnames[0]} et al."


def arxiv(entries):
    ids = {e["url"].split("/abs/")[1]: e for e in entries}
    keys = list(ids)
    for start in range(0, len(keys), 100):
        batch = keys[start : start + 100]
        url = "https://export.arxiv.org/api/query?max_results=100&id_list=" + ",".join(batch)
        feed = get(url, 5_000_000)[0].decode()
        for item in feed.split("<entry>")[1:]:
            key = re.search(r"/abs/(\d{4}\.\d{4,5})", item)
            if not key or key[1] not in ids:
                continue
            entry = ids[key[1]]
            title = re.search(r"<title>(.*?)</title>", item, re.S)
            if title and guessed(entry):
                t = clean(title[1])
                print(t[:200], "<-", entry["url"])
                entry["title"] = t
            if not entry.get("authors"):
                names = re.findall(r"<author>\s*<name>(.*?)</name>", item, re.S)
                fmt = format_arxiv_authors(names)
                if fmt:
                    entry["authors"] = fmt
            if entry.get("year") is None:
                pub = re.search(r"<published>(\d{4})-", item)
                if pub:
                    entry["year"] = int(pub[1])
        time.sleep(3)


def page(entry):
    try:
        body, kind = get(entry["url"])
    except Exception:
        return
    found = re.search(rb"<title[^>]*>(.*?)</title>", body, re.S | re.I)
    if kind == "text/html" and found:
        title = clean(found[1].decode("utf-8", "replace"))
        if len(title) > 5 and not re.search(BLOCKED, title):
            # A dead domain can be reused by a spam site, so check each new title.
            print(title[:200], "<-", entry["url"])
            entry["title"] = title[:200]


def main():
    with open(PATH) as f:
        bib = json.load(f)
    todo_titles = [e for e in bib if guessed(e)]
    papers = [
        e
        for e in bib
        if re.match(r"https://arxiv\.org/abs/\d", e["url"])
        and (guessed(e) or not e.get("authors") or e.get("year") is None)
    ]
    if papers:
        arxiv(papers)
    web_todo = [
        e
        for e in todo_titles
        if not re.match(r"https://arxiv\.org/abs/\d", e["url"])
    ]
    with cf.ThreadPoolExecutor(12) as pool:
        list(pool.map(page, web_todo))
    with open(PATH, "w") as f:
        json.dump(bib, f, indent=1, ensure_ascii=False)
        f.write("\n")
    print(
        sum(map(guessed, bib)),
        "of",
        len(todo_titles),
        "still untitled;",
        sum(1 for e in bib if e.get("authors")),
        "with authors;",
        sum(1 for e in bib if e.get("year") is not None),
        "with year",
    )


if __name__ == "__main__":
    main()
