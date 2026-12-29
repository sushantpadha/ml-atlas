# Coordinate review and writing

Read `docs/WORK.md`. Do no reviewing or writing yourself. Give one `reviewer` agent 3 chapters that share an argument, in graph order unless the owner says otherwise.

For each agent, create a worktree from the current `main` with `rtk git worktree add -b <branch> ~/.t3/worktrees/ml2/<branch> main`. Do not use the Agent tool's `isolation`, which may branch from the old `origin`. The whole prompt is:

> Follow docs/briefs/review.md for: <ids>. Work in <worktree>. First run `npm ci` there and set `AIML_VENV_PATH=/mnt/linuxdata/projects/00-courses/aiml/.venv`. No subagents.

For new pages the first sentence is `Follow steps 1 and 3 of docs/briefs/write.md for: <ids>. Commit.`

After each batch: spot-check one reported fix against its source, merge, apply the shared entries with targeted edits, set `reviewed` for each `PASS` (`drafted` for new pages), run `npm run progress`, `npm run bib`, `npm run check` and `npm run browser`, commit and `rtk git push atlas main`. Leave other people's untracked files alone.
