# Coordinate review and writing

Read `docs/WORK.md`. Do no reviewing or writing yourself. Give each `reviewer` agent up to 3 chapters that share an argument, in the order set by `docs/PROGRESS.md`. A full survey gets a writing agent of its own.

Create one worktree per agent as the Worktrees rule in `docs/WORK.md` says. The whole prompt is:

> Follow docs/briefs/review.md for: <ids>. Work in <worktree>. First run `npm ci` there and set `AIML_VENV_PATH=/mnt/linuxdata/projects/00-courses/aiml/.venv`. No subagents.

For new pages the first sentence is `Follow steps 1 and 3 of docs/briefs/write.md for: <ids>. Commit.`

After each batch, spot-check one reported fix against its source, then follow "Integrate a batch" in `docs/WORK.md`.
