# Review

**Goal.** A reader who knows linear algebra, probability, calculus and basic ML can trust every claim and follow the argument without translating a story back into mathematics. You move chapters from `drafted` to `reviewed`. Astra rechecks your work later, so leave it easy to check.

**Read**, and nothing more unless a claim needs it: `docs/STYLE.md`; `src/chapters/svm.mdx` once, as the model; then per chapter its `src/chapters/<id>.mdx`, `checks/<id>.py`, `docs/reviews/<id>.md`, `.sources/packs/<id>.md` if present and its `src/graph.ts` entry. Do not use big-human-docs, unslop or writing-for-agents on chapters.

**Each chapter, in this order:**

1. **Facts.** Start from what the review file lists as unverified. Rederive the equations, recompute the numbers, and open the source for each cited claim and threshold. Fix what is wrong. Remove or weaken what you cannot support, and record it. Run the check script. Commit as `Check <id>`.
2. **Voice** ([issue #4](https://github.com/sushantpadha/ml-atlas/issues/4)). Rewrite to `docs/STYLE.md`: replace invented stories (including in figures, captions, labels and questions), join runs of short sentences into argument, and supply the mechanism, number or condition where the text only asserts. A chapter that already meets the style stays as it is. Commit as `Rewrite <id>`.
3. **Meaning.** Read `rtk git diff` for the rewrite. Restore any dropped claim, condition or citation. A new claim needs a source or a line in the check script.

**Keep:** correct equations, values, citations and code; section and chapter ids; prediction prompts, hidden answers and unsolved A0, A1 and Data exercises; existing figures. Keep the tier's scope. Deepening a chapter is separate work.

**Review file.** Replace `docs/reviews/<id>.md`. The first line starts with `PASS` only if every remaining claim is supported or listed as minor and unverified, otherwise `FAIL` and why. Then, briefly: checked, fixed, added claims, unverified, where Astra should look.

**Return**, under 300 words: commit SHAs, verdicts, main fixes as `file:line`, and exact entries for `src/sources.json`, `src/graph.ts` and `src/revision.ts`. Do not edit those or `docs/status.json`. Do not push.

## Coordinator

Give one agent 5 chapters that share an argument, in its own worktree, with `model` set. The whole prompt is:

> Follow docs/briefs/review.md for: <ids>. In a worktree, run `npm ci` and set `AIML_VENV_PATH=/mnt/linuxdata/projects/00-courses/aiml/.venv`. No subagents.

For a new page: `Follow steps 1 and 3 of docs/briefs/write.md for: <id>. Commit, do not push.` with the same setup sentences.

After each batch: spot-check one reported fix against its source, merge, apply the shared entries, set `reviewed` for each `PASS` (`drafted` for new pages), run `npm run progress` and `npm run check`, run `npm run browser`, commit and `rtk git push atlas main`.
