# Spine

**Goal.** Write `docs/SPINE.md`, the plan that lets a cheaper model write an excellent chapter without having to decide what matters. Your judgement is the product: what each idea is really about, what motivates it, how it connects, and which sources show it best.

## Scope

Plan the 48 unwritten chapters of Parts 4, 8 and 5, in that order. Give every other part one or two lines per chapter on scope, overlaps and gaps, using only `docs/CHAPTERS.md` and `src/graph.ts`. Edit `docs/SPINE.md`, and the phase list in `docs/PROGRESS.md`.

Read first: `docs/STYLE.md`, `src/graph.ts`, and `src/sources.json`. For Part 8, also read the TinyCLIP facts in `SPEC.md`.

## Each entry

- **Core.** The motivation, the key observation and the result, in two or three sentences.
- **Form.** Light or heavy, and the parts this idea needs.
- **Math.** The definitions, claims and derivation steps, with their conditions.
- **Resources.** Official first: source id, URL or local path, exact sections, pages, equations and tables, and what to take from each.
- **Figures.** What to extract, with figure number, page or timestamp and licence, or what to draw.
- **Boundaries.** What other chapters cover, unwritten prerequisites to recall briefly, and the likely mistake.

An example of the detail wanted, to be checked against the PDF like any other entry:

> **t-squared.** Core: raising the temperature softens the teacher's targets, and it also shrinks the gradient they produce. At high T the soft-loss gradient scales as 1/T^2, so multiplying the loss by T^2 keeps the balance with the hard-label loss when T changes. Form: light. One derivation and a small table of gradient norms against T. Math: the gradient (q_i - p_i)/T, then a first-order expansion for T large against the logits, with zero-mean logits. Resources: Hinton et al. 2015, sections 2 and 2.1, equations 2 to 4. Boundaries: `soft-labels` motivates soft targets. Likely mistake: calling the scaling exact at every T.

Group the entries into batches of 4 to 6 in dependency order.

## Working

Give the legwork to Claude subagents through `delegate_task`, at most 3 at once: `claude-haiku-5-5` to download, `claude-sonnet-5-6` at medium effort to read sources and return exact locations. They write only in `.sources/`. Keep the judgement, and spot-check key equations and page numbers yourself. Download what is openly available and mark what you could not open.

Commit and push to `atlas main` after each part.

**Done when** all 48 entries have every field, each cited location was opened or is marked unopened, every other chapter has its line, and `npm run check` passes.
