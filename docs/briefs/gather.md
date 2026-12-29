# Gather

**Goal.** Collect everything a cheap model needs to write an excellent chapter, so that writing takes no research and no decisions about scope. Two steps, for the anchor chapters in `docs/SPINE.md`.

## 1. Frame (Opus or Astra, one cluster per session)

Chapters that share an argument are framed together, so that each fact has one home. For each anchor, write an entry:

- **Essence.** The idea in one or two exact sentences, which can become the chapter's core statement.
- **Question.** What the student cannot do before this chapter.
- **Main result.** The statement with its conditions, and the proof idea.
- **Sections.** Technical titles in order, each with a line on what it establishes and why it follows from the last. Include introduction and history, variants, evidence and limits.
- **Appendix.** What a first reading can skip.
- **Neighbours.** What other chapters own, and which satellites this one covers.
- **Sources.** Two textbooks where they cover the topic, the original paper, a theory source, and a later paper that tests, explains or replaces it, with sections or pages. Say what each is for.
- **Open points.** Claims to verify, disputes over credit, likely mistakes.

Think first about what the idea is really about and which result deserves the centre. Use the books to check the framing. Leave the detailed reading to the pack. Write to `.sources/frames/<cluster>.md`, and the coordinator merges it into `docs/SPINE.md`.

## 2. Pack (Sonnet, one chapter per session, at most 3 at once)

Read the chapter's entry in `docs/SPINE.md`, its old text and its links in `src/graph.ts`. Write `.sources/packs/<id>.md`, about 6,000 words, in the order of the entry's sections:

- the entry itself, corrected where the sources disagree with it
- dated history with credit
- definitions, theorems with conditions, and complete proofs or proof ideas, in the symbols of `src/notation.md`
- worked examples with computed numbers
- evidence for and against, with exact numbers, and variants with their costs and the conditions under which each is the right choice
- what must survive from the old chapter: section ids, interactive figures with their code, examples, and text that `src/revision.ts` or a browser test uses
- four to six source figures, cropped into `public/figures/<id>/` as `.webp` under 300 KB and legible at 390 px, each with a caption
- what could not be opened or verified

Give every fact a link and page. Mark material for the appendix. Return a five-line summary.

## Sources

- Read PDFs as text with `python3 tools/sources.py`. `add <pdf>` extracts one with page numbers and runs OCR only on garbled pages. `find <regex> [name]` searches everything added. `page <name> <first> [last]` prints pages. Search first, then read only the pages that match. View a page image only for a figure, or for an equation on a page marked `[OCR]`.
- Books are in `/mnt/data/vault/books/`, read-only. Already added: `bishop`, `pml-book` (Murphy), `islp_website`, `understanding-machine-learning-theory-algorithms`, `bv_cvxbook` and `caqa-6e` (Hennessy and Patterson). Use them for standard names, the usual derivation, alternatives and history.
- Prefer the original paper, the authors' code, vendor documentation or a lab's report, then textbooks, then respected explainers. Save downloads as `/home/dietcoke/.t3/projects/ml2/.sources/<source-id>/paper.pdf`.
- Take equations and numbers from the PDF, since web fetch summaries misquote them.
