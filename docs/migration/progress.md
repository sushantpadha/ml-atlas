# Migration progress

Read this first when resuming, then issue #12. Update it after every step.

## State

- The book thread finished at `36b0435`. That commit is pushed and tagged `pre-migration`, which is the backup.
- `library/` has 10 linked books and 83 downloaded papers. Matches are in `library-matches.json`.
- #13 is merged. #14 (plans script) and #15 (docs) are being built at the same time, each in its own worktree.
- For #27: `.sources/esl/esl.pdf` and `.sources/rhul/rhul.pdf` are HTML pages, and `.sources/minderer21/` holds the wrong paper (the right one is in `library/papers/`). `isl` is a different edition in the vault. Set these aside instead of deleting them.

## Next

Issues in this order: #14 with #15, #16, #27, sources (6b), #17 with #18 to #26, #8, #28.

## How to work

- Sonnet builds, Opus takes hard reasoning only, Sol reviews once Codex is back (about 16:15 IST, 30 Dec 2026). If Codex is out, a fresh Sonnet high reviews.
- Use one branch and worktree per issue. Merge and push after each review, then comment on the issue and update this file.
- Each builder commits as it goes, so a stopped session loses little.
