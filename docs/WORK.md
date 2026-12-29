# Working in the repo

- **One source per rule.** Your brief in `docs/briefs/` sets the task, and `docs/STYLE.md` sets the writing, figures and sources. `SPEC.md` covers the app and the TinyCLIP facts.
- **Status.** `docs/status.json` holds each chapter's status. The app and the table in `docs/PROGRESS.md` read it, so run `npm run progress` after a change.
  - `planned`: no `.mdx` file and no entry in `docs/status.json`.
  - `drafted`: written, awaiting `docs/briefs/review.md`.
  - `reviewed`: `docs/reviews/<id>.md` starts with `PASS`.
  - `done`: the owner signed it off.

  In its `commit` field, a unique subject search such as `:/Draft the InfoNCE chapter` survives rebasing.
- **Models.** Sonnet or Sol writes, reviews and makes simple structural changes. Helium does light style review. Astra does heavy research and deep technical review only. Codex usage is scarce and shared by Astra and Sol, so a Codex session does one task from a prepared context, uses plain `rtk` commands and starts no subagents.
- **Checks.** Run `npm run check` after each batch. Run `npm run browser` (390 px and 1440 px) once per 5 to 10 chapters, or after adding an interactive figure.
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
3. **Pack.** Build the chapter's details in `.sources/packs/<id>.md`: `docs/briefs/gather.md`, step 2.
4. **Write.** `docs/briefs/write.md`.
5. **Integrate**, as below.
6. **Review**, once per chapter: `docs/briefs/review.md`.
7. **Deep technical review**, occasional, on a batch of related chapters. Judge the high-level goal first: does the chapter answer its question and serve the book's path? Then the quality of the text and its structure, then the quality of the questions and exercises. Record findings in `docs/reviews/<id>.md`.

`docs/briefs/practice.md` adds prompts and exercises when the owner asks.

## Integrate a batch

Only the coordinator edits the shared files.

1. Merge the branches.
2. Apply the proposed entries to `src/sources.json`, `src/graph.ts` and `src/revision.ts` with targeted edits. In `docs/status.json`, set new pages to `drafted` and each `PASS` to `reviewed`.
3. Run `npm run progress`, `npm run bib` and the checks above.
4. Commit, run `rtk git push atlas main`, and remove the merged worktrees and branches. Leave other people's untracked files alone.

## Bibliography

`src/bibliography.json` lists every source the book's tracked files mention, cited or not. The app shows it at `#/bibliography`.

- On `main`, the pre-commit hook runs `npm run bib` and stages the JSON. It dates new links and sets topics and tiers. `npm ci` enables the hook.
- Other branches leave the JSON alone. Run `npm run bib` and commit it after merging them, since merge commits skip the hook.
- The script sees only tracked or staged files.
- Run `python3 tools/bibliography-titles.py` to fill titles (needs the network), and read the titles it prints.
- The hook and `npm run check` fail on a removed source or a malformed entry. `npm run check` also fails on a stale list.
- Naming, tag, numbering, and voice rules live in `docs/briefs/references.md`.
