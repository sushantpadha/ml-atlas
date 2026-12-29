# Review

Make each listed chapter one a reader can trust and follow. Read `docs/STYLE.md`, then only the current chapter's files: `src/chapters/<id>.mdx`, `checks/<id>.py`, `docs/reviews/<id>.md` and `.sources/packs/<id>.md` if present. Get its graph entry with `rtk grep '"<id>"' src/graph.ts`. Never read `graph.ts`, `sources.json`, `revision.ts` or `SPINE.md` whole. Do not open the model chapters, GitHub issues or writing skills.

Finish and commit each chapter before the next:

1. **Facts.** Rederive equations, recompute numbers and check each cited claim and threshold (extracted source texts exist only in the main checkout, so search them with `python3 /home/dietcoke/.t3/projects/ml2/tools/sources.py find <regex> <name>` and read matching pages only). Fix what is wrong. Remove or weaken what you cannot support, and record it. Run the check script. Commit `Check <id>`.
2. **Voice.** Rewrite to `docs/STYLE.md`, including figures, captions, labels and questions. A chapter that already meets it stays as it is. Commit `Rewrite <id>`.
3. **Meaning.** Read the rewrite's diff and restore any dropped claim, condition or citation. A new claim needs a source or a line in the check script.

Leave `src/bibliography.json` to the coordinator.

Keep section and chapter ids, correct equations, values, citations and code, figures, prediction prompts, hidden answers, unsolved A0, A1 and Data exercises, and the tier's scope.

Replace `docs/reviews/<id>.md`. The first line starts with `PASS` if every remaining claim is supported or listed as minor and unverified, else `FAIL` and why. Then, briefly: checked, fixed, added claims, unverified, where to look.

Return under 300 words: commit SHAs, verdicts, main fixes as `file:line`, and exact entries for `src/sources.json`, `src/graph.ts` and `src/revision.ts`. Do not edit those or `docs/status.json`. Do not push.
