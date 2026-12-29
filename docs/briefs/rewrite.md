# Rewrite

**Goal.** Rewrite every chapter as the survey paper that `docs/STYLE.md` describes. Rebuild the argument, and take from the old chapter only what is right and useful.

## Order

1. **Pilot:** `svm` (approved), `attention` and `infonce`, drafted by Astra. Then `kernels` by Sonnet and `clip` by Sol. Stop for the owner, who decides who writes the later waves.
2. **Wave 1, the core ideas:** `gradients`, `recipe`, `linear`, `logistic`, `softmax`, `generalisation`, `embeddings`, `positions`, `scaling`, `heads`, `transformer-mlp`, `block`, `gpt`, `representation`, `temperature`, `soft-labels`, `families`, `fitnets`. Stop for the owner again.
3. **Wave 2:** the other 38 `full` chapters.
4. **Wave 3:** the `standard` and `short` chapters, landmark methods first.

## Who does what

Codex usage is scarce, and Astra and Sol share it. The first pilot spent most of it on rereading: one session wrote three chapters over 104 turns, its context grew to 187k tokens, and an approval reviewer on the same limit checked nearly every shell command. So the writer only writes, and Claude workers do the rest.

**One chapter, one context.** Every worker below handles a single chapter in a fresh session, which keeps the argument grounded in its own sources. The coordinator is a Claude thread, and starts every worker with `delegate_task`.

1. **Pack** (Claude Sonnet, at most 3 at once). Writes `.sources/packs/<id>.md`, the only source file the writer opens, in at most 6,000 words:
   - the chapter's entry in `docs/SPINE.md`, its tier, its links in `src/graph.ts`, and what neighbouring chapters already cover
   - what in the old chapter must survive: section ids, interactive figures with their code, computed examples, text that `src/revision.ts` or a browser test depends on
   - dated history with credit, including who published each argument first
   - key equations and theorems with their conditions and proof ideas, in the symbols of `src/notation.md`
   - evidence for and against, with exact numbers
   - variants, limits and open questions
   - four to six source figures, already cropped into `public/figures/<id>/`, each with a description of what it shows and a ready caption

   Every fact carries a link and page, read in the PDF through `tools/sources.py` (see Sources in `docs/STYLE.md`). It covers the textbooks' treatment, the original paper, the work it builds on, a theory source, a later paper that tests or replaces the idea, and the main variants. It lists what it could not open.
2. **Write** (Sonnet or Sol, high effort). Astra takes over a chapter only when their draft falls short of `svm`. Reads `docs/STYLE.md`, the pack and `src/chapters/svm.mdx` as the model, and writes `src/chapters/<id>.mdx`. Returns the section outline, the main result, the numbers and derivations to check, and any fact it needed that the pack lacks.
3. **Finish** (Claude Sonnet). Writes `checks/<id>.py` for the listed numbers and derivations. Updates `src/sources.json`, `src/graph.ts`, `src/revision.ts` and `docs/reviews/<id>.md`. Runs `npm run check`. Changes no prose.
4. **Independent check** (Claude Opus). Rederives the main result, checks each historical claim and quoted number at the source, looks for contrary evidence and for published work presented as ours, and compares the new chapter with the old one. Returns findings with file:line, in at most 350 words.
5. **Settle** (coordinator). Judges each finding, fixes facts and wording directly, and sends the writer only findings that need a new argument or section, as one message. Marks the chapter `done`, commits and pushes to `atlas main`. Runs `npm run browser` once per batch. The owner looks at the pages, so take a screenshot only to settle a specific doubt.

**Done when** every chapter in the wave has the form, length and depth its tier requires and has passed the independent check.
