# Rewrite

**Goal.** Turn each chapter into the lecture a professor would give a keen undergraduate: where the idea came from, why it had to exist, its main result proved, what it explains, and where it stops. You are the author. Rebuild the argument, and take from the old chapter only what is right and useful.

Read first: `docs/STYLE.md`, all of it. Its example passages for `svm` and `fitnets` set the depth and voice.

## Order

1. **Pilot:** `svm`, `attention`, `infonce`. Stop there and wait for the owner's approval.
2. **Wave 1, the core ideas:** `gradients`, `recipe`, `linear`, `logistic`, `softmax`, `kernels`, `generalisation`, `embeddings`, `positions`, `scaling`, `heads`, `transformer-mlp`, `block`, `gpt`, `representation`, `temperature`, `clip`, `soft-labels`, `families`, `fitnets`. Stop for the owner again.
3. **Wave 2:** the other 38 `full` chapters.
4. **Wave 3:** the `standard` and `short` chapters, landmark methods first.

## Each chapter

1. **Dossier.** A Claude Sonnet worker opens the original paper, the earlier work it builds on, one theory source and one later paper that tests or replaces the idea. It writes `.sources/dossiers/<id>.md`: dated claims about origins, key equations and results, each with an exact page. It marks what it could not open. At most 3 workers at once.
2. **Plan.** Decide the main result and which depth moves apply. Read the chapter's entries in `.sources/findings/` and the list of stories in issue #4.
3. **Write** the chapter yourself. Check every derivation and number in `checks/<id>.py`.
4. **Figures.** Draw our own, in our notation. Replace source images as you go (issue #5).
5. **Edit** as the Final edit section says.
6. **Independent check.** Claude Opus, in a fresh `delegate_task`, rederives the main result, checks each claim about origins against the dossier's sources, and compares the new chapter with the old one for lost or changed claims. It returns findings. Settle each one yourself and record the outcome in `docs/reviews/<id>.md`.

Keep section and chapter ids. Update `src/revision.ts` where a question refers to a story that is gone. Leave A0, A1 and Data unsolved.

After every 5 chapters, run `npm run check` and `npm run browser`, look at the figures at 390 px and 1440 px, commit and push to `atlas main`.

**Done when** every chapter in the wave makes the depth moves its tier requires, has verified origins, and has passed the independent check.
