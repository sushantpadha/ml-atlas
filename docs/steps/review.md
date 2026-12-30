# Review

Make the chapter one a reader can trust and follow. This step makes judgements, and Check has already settled the facts. Start in a fresh session, and finish and commit each chapter before the next.

**Read:** every file in `docs/style/`, `src/notation.md`, `book/chapter-plans/<id>.md`, `src/chapters/<id>.mdx`, `book/exercises/<id>.yaml` if there is one, `checks/<id>.py` and `docs/reviews/<id>.md`. Open the pack only to settle a doubt. The style docs are enough, so leave the model chapters, GitHub issues and general writing skills closed.

1. **Goal.** Does the chapter answer its question and serve the book's path? Then judge the text and its structure, then its links, questions and exercises.
2. **Voice.** Rewrite to `docs/style/writing.md`, including figures, captions, labels and questions. A chapter that already meets it stays as it is. Commit `Rewrite <id>`.
3. **Meaning.** Read the rewrite's diff and restore any dropped claim, condition or citation. Look at facts again only where the text changed after Check. A new claim needs a source or a line in the check script.

Keep section and chapter ids, correct equations, values, citations and code, figures, prediction prompts, hidden answers, and the tier's scope.

Add a `## Review` section to `docs/reviews/<id>.md`, with `PASS` or `FAIL` and why, what changed, and where to look. The first line of the file covers both steps, so change it to `FAIL` if the chapter fails here.

**Return** the commits, the verdict and the main changes as `file:line`.

**Done when** the argument flows, the voice fits, the links and exercises help, and the branch checks in `AGENTS.md` pass.
