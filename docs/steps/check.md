# Check

Answer the questions that have a right answer. Start in a fresh session, and finish and commit each chapter before the next.

**Read:** `book/chapter-plans/<id>.md`, `book/chapters/<id>.mdx`, `book/packs/<id>.md` (or its survey's), `book/reviews/<id>.md` if there is one, `book/notation.md`, `docs/style/sources.md`, `docs/style/figures.md` and `docs/style/glossary.md`. Before you change code or a citation in the text, read `docs/style/mdx.md`.

**Write:** `checks/<id>.py`, corrections in the text, and `book/reviews/<id>.md`.

1. **Structure.** The text covers the planned topics in an order where each follows from the last. It repeats nothing that another chapter owns. If this fails, record `FAIL` and send the chapter back to Draft before checking anything below.
2. **Math.** Rederive every equation. Verify the chapter's own calculations in `checks/<id>.py` with an `assert` for each result. The script runs on a CPU, and each `~~~python` sample in the text is an exact copy of lines in it that also runs alone.
3. **Sources.** Look up the facts that Draft listed as missing. Open each cited page and confirm that it supports its claim or threshold. Every number, date and benchmark has a citation or comes from the script. Check reported results against the cited source and attribute them to the authors. Leave experiment reruns out of Check. Propose an entry for each cited source that `book/sources.json` lacks.
4. **Figures.** Each one shows what the text uses it for, and is credited.
5. **Terms.** Run `npm run glossary -- <id>` for the candidates, and read the abstract, core statement and bold definitions. Each term is already in the glossary, proposed as a new entry or alias, or rejected. New symbols follow the notation.

Fix what is wrong. Remove or weaken what you cannot support, and record it.

Replace `book/reviews/<id>.md` with:

- a first line that starts with `CHECKED` if every remaining claim is supported or listed as minor and unverified, else `FAIL` and why. Review changes it to `PASS`.
- briefly: checked, fixed, added claims, unverified, where to look
- **Proposed entries**: exact glossary, notation and source entries, for Publish to apply

Set the status to `checked` for `CHECKED` or `drafted` for `FAIL`. Run `npm run plans` and commit `Check <id>`.

**Return** the commit, the verdict and the main fixes as `file:line`.

**Done when** all five checks pass, `checks/<id>.py` runs and the branch checks in `AGENTS.md` pass.
