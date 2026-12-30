# Research

Collect everything the writer needs, so that Draft takes no research. One chapter per session. A chapter with a `coveredBy` edge skips this step and uses that survey's pack.

**Read:** `book/chapter-plans/<id>.md`, the old text `book/chapters/<id>.mdx` if there is one, `book/notation.md`, `docs/style/sources.md` and `docs/style/figures.md`. Part 8 chapters also have `book/packs/tinyclip.md`, and `book/packs/part-<n>-notes.md` may have a section for the chapter.

**Write:** `book/packs/<id>.md`, about 6,000 words, in the order of the plan's topics:

- corrections to the plan, where the sources disagree with it
- dated history with credit, including failed approaches that explain why the field changed direction
- for disputed results, what the evidence establishes, which explanations remain plausible and where their predictions differ
- definitions, theorems with conditions, and complete proofs or proof ideas, in the symbols of `book/notation.md`
- worked examples with computed numbers
- evidence for and against, with exact numbers, and variants with their costs and the conditions under which each is the right choice
- what must survive from the old text: section ids, interactive figures with their code, examples, and text that `book/exercises/<id>.yaml` or a browser test uses
- the source figures, each with a caption
- for each derivation of ours, whether a search found a published version
- sources that `book/sources.json` lacks, with links
- what could not be opened or verified

Give every fact a link and page. Mark material for the appendix. Set `pack: true` and `status: researched` in the plan and run `npm run plans`. Commit `Research <id>`.

**Return** a five-line summary.

**Done when** every topic has cited facts, each new source is saved as `docs/style/sources.md` says, and gaps are listed.
