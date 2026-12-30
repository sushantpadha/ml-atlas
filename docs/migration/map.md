<!-- Draft. Becomes MAP.md at the repo root, linked from AGENTS.md. Describes the repo after the move. -->
# Map

The book is planned at three levels: the whole book, a part, and a chapter. We edit only chapter-plans. A script builds the other two from them.

- `book/` is what the atlas says.
- `library/` holds the papers and books it cites. Git ignores it, so it exists only in the main checkout.
- `docs/` is how we write it.
- `src/` is the app that shows it.

## Names

| Name | Means |
| --- | --- |
| **book-plan** | Every chapter on one line, grouped by part, with its status and what exists. Generated. |
| **part-plan** | Every chapter of one part, with its essence, the glossary terms it teaches and its graph-edges in both directions. Generated. |
| **chapter-plan** | One chapter's question, essence, topics, research pointers, graph-edges and status. It names each topic and leaves the details to the pack and the text. |
| **graph-edges** | The links between chapters: `needs`, `coveredBy`, `sameIdea`, `fixes`, `generalises`, `specialCaseOf`, `tradesOff`, `replaced` and `makesPractical`. |
| **coveredBy** | The edge from a chapter to the survey that holds its shared argument and proof. |
| **pack** | The research for one chapter, with facts, proofs and figures ready for the writer. |
| **glossary** | Every term the book defines, in one shared list. An entry's first key chapter teaches the term. The build finds where else it occurs. |
| **exercises** | `prediction` (guess what comes next), `recall` (restate a result) and `apply` (use it in a new setting). |

## Find something in the book

Start at the top and stop at the first level that answers the question. A chapter's id, such as `clip`, names its file at every level.

| To see | Open | Size |
| --- | --- | --- |
| The whole book, and what is missing | `book/book-plan.md` | 14 KB |
| What sits near a chapter | `book/part-plans/part-<n>.md` | 2 to 13 KB |
| What a chapter covers | `book/chapter-plans/<id>.md` | about 1 KB |
| Its research | `book/packs/<id>.md` | about 38 KB |
| Its text | `book/chapters/<id>.mdx` | |
| Its exercises | `book/exercises/<id>.yaml`. `apply` is in the text, under Check yourself. | |
| Its last check and review | `book/reviews/<id>.md` | |
| The script behind its numbers | `checks/<id>.py` | |
| Its figures | `public/figures/<id>/` | |

`rg <word> book/chapter-plans` searches every plan. After editing one, run `npm run plans`.

Shared lists sit in `book/`: `sources.json`, `glossary.json` and `notation.md`. Only Publish edits them. `npm run glossary -- --hits <term>` shows where a term occurs.

## Find a source

`book/sources.json` lists every source once. Its id, such as `adamw`, is the only name we use for it: in plans, in the library, on the bibliography page and in BibTeX. The build finds which chapters cite it. `library/` holds our copies, named by that id.

| Path | Holds |
| --- | --- |
| `library/books/<id>.pdf` | Links to the PDFs in `/mnt/data/vault/books/` |
| `library/papers/<id>/paper.pdf` | Downloaded papers |
| `library/text/<id>.txt` | Extracted text with page numbers |

Search the text with `python3 tools/sources.py find <regex> [name]`, then read the pages that match. `python3 tools/sources.py missing` lists sources with no copy. Documentation and web pages need only their link in `book/sources.json`. If a source is missing and has no free copy, add it to `docs/next.md` for the owner to look up in the institute library.

## Do something

| Task | Read |
| --- | --- |
| Add, write or review a chapter | `docs/workflow.md`, then the file for your step |
| Choose what to do next | `docs/next.md` |
| Change the app | `docs/app.md` |
| Learn why something is the way it is | `docs/decisions.md` |

## The app

| Folder | Holds |
| --- | --- |
| `src/core/` | Loading the book, routes, search and saved progress |
| `src/theme/` | Colors, fonts, light and dark. No other folder contains a color value. |
| `src/views/` | One folder per page, with its CSS |
| `src/figures/` | Interactive figures that chapters import |

`tools/` holds the scripts that generate and check all of this.
