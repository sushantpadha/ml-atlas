# Review

Make the chapter one a reader can trust and follow. This step makes judgements, and Check has already settled the facts. Start in a fresh session, and finish and commit each chapter before the next.

**Read:** every file in `docs/style/`, `book/notation.md`, `book/chapter-plans/<id>.md`, `book/chapters/<id>.mdx`, `book/exercises/<id>.yaml` if there is one, `checks/<id>.py` and `book/reviews/<id>.md`. Open the pack only to settle a doubt. The style docs are enough, so leave the model chapters, GitHub issues and general writing skills closed.

1. **Goal.** Does the chapter answer its question and serve the book's path? Then judge the text and its structure, then its links, questions and exercises.
2. **Voice.** Rewrite to `docs/style/writing.md`, including figures, captions, labels and questions. A chapter that already meets it stays as it is. Commit `Rewrite <id>`.
3. **Meaning.** Read the rewrite's diff and restore any dropped claim, condition or citation. Look at facts again only where the text changed after Check. A new claim needs a source or a line in the check script.

Keep section and chapter ids, correct equations, values, citations and code, figures, prediction prompts, hidden answers, and the tier's scope.

In `book/reviews/<id>.md`, change `CHECKED` on the first line to `PASS`, or to `FAIL` and why. Add a `## Review` section with what changed and where to look. Set the status to `reviewed` for `PASS` or `drafted` for `FAIL`. Run `npm run plans`.

**Return** the commits, the verdict and the main changes as `file:line`.

**Done when** the argument flows, the voice fits, the links and exercises help, and the branch checks in `AGENTS.md` pass.
