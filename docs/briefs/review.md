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
- **Intuition.** The opening names what we want and what blocks it, and the key observation is stated in words before its formula. Several drafts go from the obstacle to a definition without that observation. `crd` opens with a "therefore" whose premise is missing.
- **Stories.** Find every analogy or invented scene that stands in for a technical object, and replace it with the direct statement, as `docs/STYLE.md` shows for `svm`. Check figures, captions, labels, questions and `src/revision.ts` too, since the story's names carry over.
- **Voice.** In the new chapters, the prose matches the approved example, with no personified candidates or hardware ("strangers", "the winner discards").
- **Figures.** Each is credited, explained and legible at 390 px.

Other models read the same chapters and write to `.sources/findings/*.md`. Before each batch, read the entries for its chapters, check each one yourself, and fix or reject it.

Separate workers add source figures on branches named in a message to you. Merge a branch between batches, look at its figures, and keep both the source figure and our computed one when each shows something different.

Fix what you find, and record it in the review note. Claude Sonnet subagents through `delegate_task` may look up sources, at most 3 at once. The verdict is yours.

After each batch, run `npm run check` and `npm run browser`, set chapters that pass to `done` in `docs/status.json`, run `npm run progress`, commit, and push to `atlas main`.

**Done when** every chapter listed is `done`, or its review note says exactly what blocks it.
