# Each unit

Use SPEC.md sections 2 through 5 and "Done means" as the acceptance checklist, with the lean overrides below from `docs/FEEDBACK.md`. Read and resolve new feedback first. Decide open questions in DECISIONS.md. Record three failed attempts or missing access in BLOCKED.md and move on. Keep unfinished chapters visible as unwritten.

## Draft-first, lean loop

- **Scope & isolation:** Touch only the files needed for the current chapter or batch (`src/chapters/<id>.mdx`, `checks/<id>.py`, `src/sources.json`, `src/revision.ts`, `docs/CHAPTERS.md`, `docs/status.json`, `docs/PROGRESS.md`, `docs/reviews/<id>.md`). Do **not** refactor unrelated app code, CSS, or already-finished chapters. Reuse existing SVG/TSX figure helpers instead of building bespoke simulators for every chapter.
- **Draft first, deepen later:** Aim for a clean, accurate, well-sourced draft across the priority spine (**Part 3 -> Part 7**, skipping Part 0 basic math, Part 1 classical ML, and Part 6 GPUs for now). Respect chapter tiers strictly: `short` chapters stay one tight page (one idea, one equation, one table or simple SVG); deepen chapters in a later pass if needed.
- **Bundle teaching extras:** Add primary-source citations, cross-links (`sameIdeaAs`/`leadsTo`), prediction prompts, and two linked revision bullets (`src/revision.ts`) inside the chapter unit rather than deferring to a separate pass.
- **Verify and review in batches:**
  - Open original sources and record claims, equations, and numbers.
  - Generate examples in `checks/<id>.py`, run code on tiny CPU inputs, and label untested GPU code. Verify sensitive derivations (`rope`, `mla`, `policy-gradients`, `dpo`, `grpo`, `linear-attention`) numerically.
  - Run `npm run check` at the end of each unit/batch.
  - Batch fresh reviewer subagents to check **5 chapters at once** (focus on math, numbers, and sources; findings with file/line numbers in <=300 words). Give single-chapter reviews only to hard derivations.
  - Run `npm run browser` (390 px and 1440 px) **once per batch of 5–10 chapters**, or when adding a brand-new complex interactive component.
- **Context hygiene:** Start a fresh thread every **4–6 chapters** so turns stay small; keep all state in `docs/PROGRESS.md`, `docs/FEEDBACK.md`, and `docs/status.json`.

## Commits and remotes

Update `status.json` (`drafted` when awaiting verification/review, `done` only after checks + review pass) and run `npm run progress`. Update `docs/DECISIONS.md`, `docs/FEEDBACK.md`, and `docs/STYLE.md` only when something actually changes. Use a stable git revision such as a unique commit subject search for the current unit. Check the working tree after each push. The private book remote is `atlas`. Preserve `origin`, the original T3 project. Never force push, publish or deploy.

Follow the phased plan in `docs/PROGRESS.md` and `docs/DECISIONS.md`: Parts 3 & 7 merged as drafts -> merge Part 6 (`duet/part6-gpus`) -> draft first-principles Part 1 (`duet/part1-classical`) -> one Opus UI cleanup pass (consult `~/.agents/skills/big-report-*` for planning ideas) -> Astra batch verification & whole-book spine/planner -> Parts 4, 5, and 8 -> on-demand deepening (`full` + flagged chapters). Keep remaining Part 0 and Part 2 deferred until requested. End each phase with a report and finish with a fresh clone check.
