# Working in the repo

- **One source per rule.** Your brief in `docs/briefs/` sets the task, and `docs/STYLE.md` sets the writing, figures and sources. Both win over `SPEC.md`, which describes the original build. Use `SPEC.md` for the app and the TinyCLIP facts.
- **Status.** Every chapter has exactly one of four mutually exclusive statuses:
  - `planned` (slate): no `.mdx` file yet (omitted from `docs/status.json`). The page shows the question, core idea, and starting sources.
  - `drafted` (amber): written chapter in `src/chapters/<id>.mdx` awaiting verification and review.
  - `reviewed` (blue): checks passed (`docs/reviews/<id>.md` starts with `PASS`), awaiting final sign-off or deep technical review.
  - `done` (green): reviewed, verified (`docs/reviews/<id>.md` starts with `PASS`), and signed off.
  `docs/status.json` is the single source of truth; Vite exposes it as `virtual:status` so the colored page badges, preview panel, outline dots, legend, and `docs/PROGRESS.md` stay in sync. Run `npm run progress` after changing `docs/status.json`. `checks/graph.ts` verifies every `.mdx` file has a status entry and every `reviewed` or `done` chapter has a `PASS` review file. For its `commit` field, a unique subject search such as `:/Draft the InfoNCE chapter` survives rebasing.
- **Checks.** `npm run check` after each batch. `npm run browser` (390 px and 1440 px) once per 5 to 10 chapters, or after adding an interactive figure.
- **Worktrees.** Run `npm ci` and set `AIML_VENV_PATH=/mnt/linuxdata/projects/00-courses/aiml/.venv`, since git carries neither.
- **Remotes.** The book lives on `atlas`. `origin` is the original T3 project, kept as it is. Commit on `main` and push normally. Force pushes and deployment need the owner.
- **Records.** Put a lasting decision in `docs/DECISIONS.md`. Put missing access, or a problem that survived three attempts, in `docs/BLOCKED.md`, then move on.
