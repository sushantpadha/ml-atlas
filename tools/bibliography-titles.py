"""Fill in titles that `npm run bib` could only guess from the link.

Reads arXiv's API for arXiv links and the page's <title> for web pages.
PDFs are left alone. Run it by hand, since it needs the network.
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


def arxiv(entries):
    ids = {e["url"].split("/abs/")[1]: e for e in entries}
    keys = list(ids)
    for start in range(0, len(keys), 100):
        batch = keys[start : start + 100]
        url = "https://export.arxiv.org/api/query?max_results=100&id_list=" + ",".join(batch)
        feed = get(url, 5_000_000)[0].decode()
        for item in feed.split("<entry>")[1:]:
            key = re.search(r"/abs/(\d{4}\.\d{4,5})", item)
            title = re.search(r"<title>(.*?)</title>", item, re.S)
            if key and title and key[1] in ids:
                ids[key[1]]["title"] = clean(title[1])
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
    todo = [e for e in bib if guessed(e)]
    papers = [e for e in todo if re.match(r"https://arxiv\.org/abs/\d", e["url"])]
    arxiv(papers)
    with cf.ThreadPoolExecutor(12) as pool:
        list(pool.map(page, [e for e in todo if e not in papers]))
    with open(PATH, "w") as f:
        json.dump(bib, f, indent=1, ensure_ascii=False)
        f.write("\n")
    print(sum(map(guessed, bib)), "of", len(todo), "still untitled")


if __name__ == "__main__":
    main()
