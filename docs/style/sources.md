# Sources

## Which to use

- When the pack lacks a fact, prefer the original paper, official code or documentation, then textbooks, then respected explainers. Open a source before citing it.
- If you cannot access the original paper, verify the result in a reliable secondary source and cite that source directly. Leave out claims about who was first unless the evidence supports them.
- Use the books for standard names, the usual derivation, alternatives and history.
- Take equations and numbers from the PDF, since web fetch summaries misquote them.

## Find and read a source

`book/sources.json` lists every source once, under an id such as `adamw`. Plans, the library, the Bibliography page and BibTeX all use that id. Search the file for a title or id, since it is too long to read whole. Documentation and web pages need only their record there.

The copies exist only in the main checkout, `/home/dietcoke/.t3/projects/ml2`, because git ignores them:

| Path there | Holds |
| --- | --- |
| `library/papers/<source-id>/paper.pdf` | Downloaded papers. Save new ones here. |
| `library/books/` | Links to book PDFs |
| `library/text/` | Extracted text with page numbers |
| `library/other/` | Everything else that was saved, with bad copies in `bad/` |

A record's `file` names a copy kept anywhere else under `library/`, such as `books/bishop.pdf`.

Books are in `/mnt/data/vault/books/`, read-only. Already extracted: `bishop`, `pml-book` (Murphy), `islp_website`, `understanding-machine-learning-theory-algorithms`, `bv_cvxbook` and `caqa-6e` (Hennessy and Patterson).

Read PDFs as text with `python3 /home/dietcoke/.t3/projects/ml2/tools/sources.py`:

- `find <regex> [name]` searches everything added. Search first, then read only the pages that match.
- `page <name> <first> [last]` prints pages. Page numbers count PDF pages from 1.
- `add <pdf>` extracts one with page numbers and runs OCR only on garbled pages.
- `missing` lists the sources that need a copy and have none. Web pages and documentation need none.

View a page image only for a figure, or for an equation on a page marked `[OCR]`.

If a source is missing, look for a free copy, save it and `add` it. If there is none, list it in `docs/next.md` for the owner to look up in the institute library. [Sources without a local copy](../owner/library-missing.md) lists the ones already known.

## Source notes for Parts 4, 5 and 8

- Page references in the plans count PDF pages from 1. A name in backticks after a source can name its extracted text.
- "Ours" marks a derivation or computation made for the notes. "Not opened" marks a source named from memory.
- Use the source ids `simclr`, `facenet`, `cpc`, `moco`, `clip`, `scan`, `debiased`, `siglip`, `llava`, `tiny`, `clipkd`, `vit` and `mixed` for the papers. Hinton's distillation paper uses `kd`. The Transformer paper uses `transformer`.
- TinyCLIP code paths refer to [commit ad981bf](https://github.com/wkcn/TinyCLIP/tree/ad981bf308f007c4a47c1b34786cc90bbfd2c43c). The source notes report results from the cited works.

## Propose a source

A chapter branch leaves `book/sources.json` as it is. Check writes the exact entry in the chapter's review file, and Publish adds it on `main`. Until then, cite the source by its link. The key is a short new id of lower case letters, digits and hyphens, also used for the paper's folder.

```json
"mikolov10": {
  "title": "Recurrent neural network based language model",
  "authors": "Mikolov et al.",
  "year": 2010,
  "url": "https://www.isca-archive.org/interspeech_2010/mikolov10_interspeech.pdf",
  "tag": "paper",
  "opened": "2026-12-30",
  "bestFor": "Section 2 for the recurrent state in place of a fixed input window"
}
```

- **Title:** the document's real title. Never use a filename, URL slug, or bot-check message.
- **Authors:** surnames only. One author (`Tibshirani`), two joined by `&` (`Rahimi & Recht`), three or more as the first surname plus `et al.` (`Zhang et al.`). Web pages and docs use the publisher name.
- **Year:** four-digit publication year.
- **Links:** one record for each work. `url` is its main address and the optional list `also` holds its others, such as a mirror or the arXiv page. A URL appears only once in the file. A different edition, a version with different content and a different section each get their own record.
- **Sections:** the record of a section has a `#` part in its link, such as `#page=91`. A chapter link with a `#` part cites the record with that part, or else the record of the whole document. The check fails when a document has only records of other sections.
- **Tag:** `paper`, `book`, `notes` (lectures, tutorials, guides), `docs`, `code`, `blog`, `data` (datasets, benchmarks) or `web` (anything else). `missing` skips `docs`, `code`, `blog`, `data` and `web`, and a `book` or `notes` record whose link is not a PDF.
- **Unknown values:** omit any author or year that cannot be verified from `book/sources.json`, the arXiv API, the PDF's first page, or the citation text next to the link in the repo. Never guess from memory.
