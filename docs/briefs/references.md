# References

Naming, tag, and voice rules for `src/bibliography.json` and `#/bibliography`. `checks/bibliography.ts` and `tools/bibliography-titles.py` follow these rules.

## Entry line

Format: `<number>  <tag>  <title> · <authors or publisher>, <year>`

Example: `1.1.7  paper  Random features for large-scale kernel machines · Rahimi & Recht, 2007`

- **Title:** use the document's real title. On display, long titles are cut at the subtitle (`:` or `—` when the main part is long enough). Never use a filename, URL slug, or bot-check message.
- **Authors:** one author (`Tibshirani`), two authors joined by `&` (`Rahimi & Recht`), three or more as first surname plus `et al.` (`Zhang et al.`). Use surnames only.
- **Web pages and docs:** use the publisher name instead of authors (for example, `torch.matmul · PyTorch`).
- **Year:** four-digit publication year.
- **Unknown values:** omit any author or year that cannot be verified from `src/sources.json`, the arXiv API, the PDF's first page, or the citation text next to the link in the repo. Never guess from memory.

## Arrows

Each cited entry links to the chapter sections that cite it. A starting source that only appears in a chapter's Sources list links to that chapter.

## Numbers

`checks/bibliography.ts` assigns each entry a number `month.tier.entry`. Tier `1` is core (cited 3+ times in one chapter or by 3+ chapters) and `2` is supporting. Numbers never shift. An entry that changes tier gets a new number, and the old one goes in `retired` and is never reused.

## Tags

Every entry has one tag. `checks/bibliography.ts` guesses it from the URL when missing; a hand-set value in `src/bibliography.json` is kept.

| Tag | Use for |
| --- | --- |
| `paper` | Journal, conference, workshop, or preprint papers (arXiv, NeurIPS, PMLR, ACL, JMLR, OpenReview, PDFs of papers) |
| `book` | Textbooks, monographs, and book chapters |
| `notes` | Lecture notes, course handouts, tutorials, Distill/interactive notes, and guides |
| `docs` | Official library, API, or hardware documentation |
| `code` | Source repositories and software packages |
| `blog` | Blog posts, essays, and engineering write-ups |
| `data` | Datasets and benchmarks |
| `web` | Anything else |

## Voice

- Citation lines are strictly formal.
- Headings, blurbs, and totals are short, plain, and practical, with no forced casual tone.
- Do not add horizontal rules between entries or sections; separate items with spacing and type hierarchy.
