# Map

The book is planned at three levels: the whole book, a part, and a chapter. We edit only chapter-plans. `npm run plans` builds the other two from them.

- `book/` is what the atlas says.
- `docs/` is how we write it.
- `src/` is the app that shows it.
- `library/` holds the papers and books it cites. Git ignores it, so it exists only in the main checkout.

## Names

| Name | Means |
| --- | --- |
| **book-plan** | Every chapter on one line, grouped by part, with its status and what exists. Generated. |
| **part-plan** | Every chapter of one part, with its essence, the glossary terms it teaches and its graph-edges in both directions. Generated. |
| **chapter-plan** | One chapter's question, essence, topics, research pointers, graph-edges and status. It names each topic and leaves the details to the pack and the text. |
| **graph-edges** | The links between chapters: `needs`, `coveredBy`, `sameIdea`, `fixes`, `generalises`, `specialCaseOf`, `tradesOff`, `replaced` and `makesPractical`. |
| **coveredBy** | The edge from a chapter to the survey that holds its shared argument and proof. We call that chapter a satellite of the survey. |
| **pack** | The research for one chapter, with facts, proofs and figures ready for the writer. |
| **glossary** | Every term the book defines, in one shared list. An entry's first key chapter teaches the term. The build finds where else it occurs. |
| **exercises** | `prediction` (guess what comes next), `recall` (restate a result) and `apply` (use it in a new setting). |

## Find something in the book

Start at the top and stop at the first level that answers the question. Use the chapter id, such as `clip`, to find its plan and text.

| To see | Open | Size |
| --- | --- | --- |
| The whole book, and what is missing | `book/book-plan.md` | about 15 KB |
| What sits near a chapter | `book/part-plans/part-<n>.md` | 2 to 15 KB |
| What a chapter covers and requires | `book/chapter-plans/<id>.md`. Read `graph-edges.needs` for prerequisites. | about 1 KB |
| Which chapter proves a shared result | Read `graph-edges.coveredBy` in the chapter-plan and see [the ownership rule](docs/style/graph-edges.md#which-chapter-owns-a-shared-fact). | |
| Its research | Start with the chapter-plan's `research` field. Packs live at `book/packs/<id>.md`. If the plan has `coveredBy`, see the survey's pack. Part 8 shares `tinyclip.md`. The `attention` and `infonce` packs have a `pilot-` prefix. See `part-<n>-notes.md` for notes. | about 38 KB |
| Its text | `book/chapters/<id>.mdx` | |
| Its exercises | `book/exercises/<id>.yaml`. `apply` is in the text, under Check yourself. | |
| Its last check and review | `book/reviews/<id>.md` | |
| The script behind its numbers | `checks/<id>.py` | |
| Its figures | `public/figures/<id>/` | |

`rg <word> book/chapter-plans` searches every plan. After editing one, run `npm run plans`.

`book/order.yaml` sets the order of chapters. Shared lists sit in `book/`: `sources.json`, `glossary.json` and `notation.md`. Only Publish edits them. `npm run glossary -- --hits <entry id>` shows where a term occurs.

## Find a source

`book/sources.json` lists every source once, under an id such as `adamw`. The build works out which chapters cite it. `library/` holds our copies.

| Path | Holds |
| --- | --- |
| `library/books/` | Links to the PDFs in `/mnt/data/vault/books/` |
| `library/papers/<id>/paper.pdf` | Downloaded papers |
| `library/text/<name>.txt` | Extracted text with page numbers |

Search the text with `python3 tools/sources.py find <regex> [name]`, then read the pages that match. `python3 tools/sources.py missing` lists sources with no copy.

## Do something

| Task | Read |
| --- | --- |
| Plan a field before choosing chapters | [Planning a field](docs/fields.md) |
| Add, write or review a chapter | `docs/workflow.md`, then the file for your step |
| Choose what to do next | `docs/next.md` |
| Continue a drafted chapter | [Chapter status](docs/workflow.md#status) |
| Find or read a source, or handle a missing one | `docs/style/sources.md` |
| Change the app | `docs/app.md` |
| Find an app colour | `src/theme/theme.css` |
| Learn why something is the way it is | `docs/decisions.md` |

`checks/` holds the script behind each chapter's numbers. `tools/` holds the scripts that generate and check the book.
