# Working in the repo

- **One source per rule.** Your brief in `docs/briefs/` sets the task, and `docs/STYLE.md` sets the writing, figures and sources. Both win over `SPEC.md`, which describes the original build. Use `SPEC.md` for the app and the TinyCLIP facts.
- **Status.** `docs/status.json` holds `drafted` for a chapter awaiting review and `done` for one that passed it. Run `npm run progress` after changing it. For its `commit` field, a unique subject search such as `:/Draft the InfoNCE chapter` survives rebasing.
- **Checks.** `npm run check` after each batch. `npm run browser` (390 px and 1440 px) once per 5 to 10 chapters, or after adding an interactive figure.
- **Worktrees.** Run `npm ci` and set `AIML_VENV_PATH=/mnt/linuxdata/projects/00-courses/aiml/.venv`, since git carries neither.
- **Remotes.** The book lives on `atlas`. `origin` is the original T3 project, kept as it is. Commit on `main` and push normally. Force pushes and deployment need the owner.
- **Records.** Put a lasting decision in `docs/DECISIONS.md`. Put missing access, or a problem that survived three attempts, in `docs/BLOCKED.md`, then move on.
