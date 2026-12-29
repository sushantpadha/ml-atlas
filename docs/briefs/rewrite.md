# Rewrite

**Goal.** Rewrite every chapter as the survey paper that `docs/STYLE.md` describes. You are the author: rebuild the argument, and take from the old chapter only what is right and useful.

Read first: `docs/STYLE.md`, all of it.

## Order

1. **Pilot:** `svm`, `attention`, `infonce`. Stop and wait for the owner's approval.
2. **Wave 1, the core ideas:** `gradients`, `recipe`, `linear`, `logistic`, `softmax`, `kernels`, `generalisation`, `embeddings`, `positions`, `scaling`, `heads`, `transformer-mlp`, `block`, `gpt`, `representation`, `temperature`, `clip`, `soft-labels`, `families`, `fitnets`. Stop for the owner again.
3. **Wave 2:** the other 38 `full` chapters.
4. **Wave 3:** the `standard` and `short` chapters, landmark methods first.

## Each chapter

1. **Dossier.** A Claude Sonnet worker (`delegate_task`, at most 3 at once) opens the original paper, the earlier work it builds on, a theory source, a later paper that tests or replaces the idea, and the main variants. It writes `.sources/dossiers/<id>.md`: dated historical claims, key equations and results, and candidate figures, each with an exact page. It marks what it could not open.
2. **Plan.** Write the section outline, the main result and the depth moves that apply. Read the chapter's entries in `.sources/findings/` and the list of stories in issue #4.
3. **Write** the chapter yourself, then extract and place the source figures.
4. **Final edit.**
5. **Independent check.** Claude Opus, in a fresh `delegate_task`, rederives the main result, checks each historical claim and quoted number against the source, and compares the new chapter with the old one for lost or changed claims. It returns findings. Settle each one yourself and record the outcome in `docs/reviews/<id>.md`.
6. **Follow through.** Update `src/revision.ts`, figure labels and search entries that refer to text that is gone.

After the pilot, and then after every 5 chapters, run `npm run check` and `npm run browser`, look at the pages at 390 px and 1440 px, commit and push to `atlas main`.

**Done when** every chapter in the wave has the form, length and depth its tier requires and has passed the independent check. Report each chapter's word count, main result, figures and open doubts.
