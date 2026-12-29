# Working in the repo

- **One source per rule.** Your brief in `docs/briefs/` sets the task, and `docs/STYLE.md` sets the writing, figures and sources. `SPEC.md` covers the app and the TinyCLIP facts.
- **Status.** Every chapter has exactly one of four mutually exclusive statuses:
  - `planned` (slate): no `.mdx` file yet (omitted from `docs/status.json`). The page shows the question, core idea, and starting sources.
  - `drafted` (amber): written chapter in `src/chapters/<id>.mdx` awaiting verification and review.
  - `reviewed` (blue): checks passed (`docs/reviews/<id>.md` starts with `PASS`), awaiting final sign-off or deep technical review.
  - `done` (green): reviewed, verified (`docs/reviews/<id>.md` starts with `PASS`), and signed off.
  `docs/status.json` is the single source of truth; Vite exposes it as `virtual:status` so the colored page badges, preview panel, outline dots, legend, and `docs/PROGRESS.md` stay in sync. Run `npm run progress` after changing `docs/status.json`. `checks/graph.ts` verifies every `.mdx` file has a status entry and every `reviewed` or `done` chapter has a `PASS` review file. For its `commit` field, a unique subject search such as `:/Draft the InfoNCE chapter` survives rebasing.
- **Checks.** `npm run check` after each batch. `npm run browser` (390 px and 1440 px) once per 5 to 10 chapters, or after adding an interactive figure.
- **Worktrees.** Only agents that run in parallel get one. A lone session works on `main`.
  - Create it from the current `main` with `rtk git worktree add -b <branch> ~/.t3/worktrees/ml2/<branch> main`. The Agent tool's `isolation` may branch from the old `origin`.
  - Run `npm ci` there and set `AIML_VENV_PATH=/mnt/linuxdata/projects/00-courses/aiml/.venv`, since git carries neither.
  - Whoever merges the branch cleans up in the same session: `rtk git worktree remove ~/.t3/worktrees/ml2/<branch>`, then `rtk git branch -d <branch>`. If either refuses, work is uncommitted or unmerged. Save it or report it instead of forcing.
- **Remotes.** The book lives on `atlas`. `origin` is the original T3 project, kept as it is. Commit on `main` and push normally. Force pushes and deployment need the owner.
- **Records.** Put a lasting decision in `docs/DECISIONS.md`. Put missing access, or a problem that survived three attempts, in `docs/BLOCKED.md`, then move on.

## Chapter pipeline

Each stage has a brief or a file that owns its rules.

1. **Topic.** Pick a node in `src/graph.ts`, following `docs/PROGRESS.md` unless the owner says otherwise.
2. **Spine.** Frame the chapter's cluster into `docs/SPINE.md`: `docs/briefs/gather.md`, step 1.
3. **Research.** Find the most respected sources on the topic: standard textbooks, the original paper, a theory source and a later paper that tests or replaces it.
4. **Pack and draft.** Build the chapter's details in `.sources/packs/<id>.md`: `docs/briefs/gather.md`, step 2.
5. **Write.** `docs/briefs/write.md`.
6. **Review**, once per chapter. `docs/briefs/review.md`. A pass moves the chapter to `reviewed`.
7. **Deep technical review**, occasional, on a batch of related chapters with a strong model. Judge the high-level goal first: does the chapter answer its question and serve the book's path? Then the quality of the text and its structure, then the quality of the questions and exercises. Record findings in `docs/reviews/<id>.md`. The owner's sign-off moves a chapter to `done`.

`docs/briefs/practice.md` adds prompts and exercises when the owner asks.

## Bibliography

`src/bibliography.json` lists every source the book's tracked files mention, cited or not. The app shows it at `#/bibliography`.

- On `main`, the pre-commit hook runs `npm run bib` and stages the JSON. It dates new links and sets topics and tiers. `npm ci` enables the hook.
- Other branches leave the JSON alone. Run `npm run bib` and commit it after merging them, since merge commits skip the hook.
- The script sees only tracked or staged files.
- Run `python3 tools/bibliography-titles.py` to fill titles (needs the network), and read the titles it prints.
- The hook and `npm run check` fail on a removed source or a malformed entry. `npm run check` also fails on a stale list.
- Naming, tag, numbering, and voice rules live in `docs/briefs/references.md`.
