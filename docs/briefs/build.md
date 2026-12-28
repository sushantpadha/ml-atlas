# Build

**Goal.** Turn the spine into 48 chapters, Parts 4, 8 and 5, that meet the goal at the top of `docs/STYLE.md`. You are the editor: workers draft, and you make each chapter correct, motivated and worth reading.

Read first: `docs/STYLE.md` and `docs/SPINE.md`. Follow the spine's batch order.

## Each batch

1. Give each batch to one Claude Sonnet worker through `delegate_task`: `claude-sonnet-5-6`, medium effort, own worktree, at most 3 at once. It commits on its branch, and you merge the branch and delete it. Point it to `docs/STYLE.md`, its chapters' entries in `docs/SPINE.md`, `src/notation.md` and one existing chapter for the MDX components.
2. The worker opens the named resources, extracts the figures, writes the chapter, and does the final edit. It writes `src/chapters/<id>.mdx`, `checks/<id>.py`, `public/figures/<id>/` and `docs/reviews/<id>.md`, and returns its entries for the shared files. The review note lists the sources opened, figure licences, the final edit and any claims to double-check.
3. Read each chapter as its reader. Does the motivation come first? Does each derivation follow? Is every part needed? Fix small problems, and return a chapter that misses its core.
4. Add the shared entries yourself: `src/sources.json`, `src/graph.ts`, `docs/CHAPTERS.md` and `docs/status.json` with status `drafted`. Then run `npm run progress` and `npm run check`, look at the figures, commit, and push to `atlas main`.

After the first batch, compare it with the approved example in `docs/STYLE.md` and improve your worker instructions before you continue.

Add the hidden self-check questions that `npm run check` requires. Prediction prompts, extra connections and exercises come in a later pass. TinyCLIP results have not been measured here, so "Read the results" teaches how to read them.

**Done when** all 48 chapters are `drafted` on `atlas main` and `npm run check` passes.
