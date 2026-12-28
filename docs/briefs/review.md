# Review

**Goal.** Make each chapter one you would trust and recommend. A chapter passes when its claims are true, its derivations hold, and a reader could rebuild the idea at a whiteboard from its motivation.

Read first: `docs/STYLE.md`. For each chapter, read the chapter, its `docs/SPINE.md` entry, its `docs/reviews/<id>.md` note and the sources it cites.

## Order

1. One at a time: `infonce`, `temperature`, `t-squared`, `rope`, `mla`, `linear-attention`, `policy-gradients`, `ppo`, `dpo`, `grpo`, `flashattention`, `flashattention-backward`.
2. The rest of Parts 4, 8 and 5, in batches of 5.

The other older chapters wait for the rewrite in issue #4. In the nine older chapters above, correct errors and leave the voice for that rewrite.

## Look for

- **Truth.** Work through the math yourself. Compare quoted numbers and equations with the PDF. Settle every double-check item in the review note.
- **Argument.** The motivation comes first, each step follows, and conditions sit beside the claims they limit. An omitted part is fine when the idea does not need it.
- **Voice.** In the new chapters, the prose matches the approved example.
- **Figures.** Each is credited, explained and legible at 390 px.

Fix what you find, and record it in the review note. Claude Sonnet subagents through `delegate_task` may look up sources, at most 3 at once. The verdict is yours.

After each batch, run `npm run check` and `npm run browser`, set chapters that pass to `done` in `docs/status.json`, run `npm run progress`, commit, and push to `atlas main`.

**Done when** every chapter listed is `done`, or its review note says exactly what blocks it.
